"""Architecture and design
Eight word-address bindings for ordinary aligned RAM. A retained word has one
dirty owner per address. Aliases and ordinary CPU loads see the latest value.
"""
class BoundWords:
    def __init__(self, ram, retain, traffic):
        self.ram = ram
        self.retain = retain
        self.traffic = traffic
        self.addresses = [None] * 8
        self.values = [None] * 8

    def owner(self, address):
        for slot, tag in enumerate(self.addresses):
            if tag == address and self.values[slot] is not None:
                return slot
        return None

    def read(self, address):
        owner = self.owner(address)
        if owner is not None:
            return self.values[owner]
        self.traffic["reads"] += 1
        return self.ram[address // 4]

    def write(self, address, value):
        owner = self.owner(address)
        if owner is not None:
            self.values[owner] = None
        self.traffic["writes"] += 1
        self.ram[address // 4] = value

    def execute(self, op, slot, value):
        if not 0 <= slot < 8:
            raise ValueError("Memory operand must be M0 through M7")
        address = self.addresses[slot]
        if op == "MBIND":
            if value % 4 or not 0 <= value < 4 * len(self.ram):
                raise ValueError("Binding requires an aligned RAM word")
            if self.values[slot] is not None:
                self.write(address, self.values[slot])
            self.addresses[slot] = value
            return
        if address is None:
            raise ValueError("Unbound memory operand")
        if op == "MFLUSH":
            owner = self.owner(address)
            if owner is not None:
                self.write(address, self.values[owner])
            return
        if op == "MGET":
            return self.read(address)
        if op == "MADD":
            value = (self.read(address) + value) & 0xffffffff
        elif op != "MPUT":
            raise ValueError(f"Unknown bound operation: {op}")
        if self.retain:
            owner = self.owner(address)
            if owner is not None:
                self.values[owner] = None
            self.values[slot] = value
        else:
            self.write(address, value)


def experiment(path):
    from collections import Counter
    import json
    from c_search import generate, lower, cycle_cost
    from control32 import MASK, PORT, compile_program, run

    grid = json.loads(path.read_text())
    base = next(cpu for cpu in generate(grid) if cpu["writable_registers"] == 32
                and cpu["io"] == "mmio" and set(grid["optional_operations"]).issubset(cpu["isa"]))
    profiles = {"normal": dict(grid["clock_models"]["sequential"], ADDM=4),
                "slow": dict(grid["clock_models"]["sequential"], LW=4, SW=4, ADDM=8)}
    cases = []
    for streaming in (0, 1):
        for seed in (1, 7, MASK):
            cells = list(range(100 if streaming else 1))
            value = seed
            for i in range(100):
                slot = i if streaming else 0
                cells[slot] = (cells[slot] + value) & MASK
                value = (value ^ (value << 1)) & MASK
            cases.append((seed, streaming, sum((i + 1) * v for i, v in enumerate(cells)) & MASK))
    workloads = [*grid["workloads"], {"source": "examples/bound_words.c", "cases": cases}]
    lanes = []
    for seed, rounds in ((7, 1), (7, 10), (7, 100), (MASK, 11)):
        words = [(seed + i) & MASK for i in range(8)]
        term = seed
        for _ in range(rounds):
            words = [(word + term) & MASK for word in words]
            term = (term ^ (term << 1)) & MASK
        lanes.append((seed, rounds, sum((i + 1) * v for i, v in enumerate(words)) & MASK))
    workloads.append({"source": "examples/bound_words.c", "eight": True, "cases": lanes})
    frontend = {}
    rows = []
    for strategy, name, registers, extra_bits in (
            ("register", "Virginia", 32, 0), ("direct", "Elena", 32, 33),
            ("address", "Lucia", 32, 105), ("retained", "Clara", 32, 336),
            ("direct", "Elena", 30, 33), ("address", "Lucia", 28, 105), ("retained", "Clara", 21, 336)):
        isa = base["isa"]
        if strategy == "direct":
            isa += ("ADDM",)
        if strategy in ("address", "retained"):
            isa += ("MBIND", "MGET", "MPUT", "MADD", "MFLUSH")
        cpu = dict(base, isa=isa, writable_registers=registers,
                   id=f"32b-{registers}r-{len(isa)}i-{name}", design_key=base["design_key"] + f"/{strategy}/r{registers}")
        row = dict(cpu, strategy=strategy, retained=strategy == "retained", ram_bytes=1024,
                   storage_bits=32 * registers + extra_bits, programs=[], qualified=False, failures=[])
        rows.append(row)
        for w in workloads:
            variant = "register"
            if w["source"] == "examples/bound_words.c":
                variant = strategy
            eight = w.get("eight", False)
            key = (w["source"], variant, eight)
            if key not in frontend:
                frontend[key] = compile_program(path.parent / w["source"], operand_strategy=variant, eight_lanes=eight)
            try:
                code, entry, mode = lower(frontend[key], cpu)
            except ValueError as err:
                row["failures"].append({"source": w["source"], "error": str(err)})
                continue
            program = dict(source=w["source"], code=code, entry=entry, eight_lanes=eight, cases=[])
            row["programs"].append(program)
            for a, b, expected in w["cases"]:
                instructions, traffic, transfers = Counter(), Counter(), Counter()
                events, steps = run((code, entry, mode), a, b, 100000, isa=isa,
                                    writable_registers=registers, ram_bytes=1024, retain_words=row["retained"],
                                    instruction_counts=instructions, ram_accesses=traffic, bound_costs=transfers)
                if events != [("read", PORT, a), ("read", PORT+4, b), ("write", PORT+8, expected)]:
                    raise RuntimeError(f"Incorrect execution on {cpu['id']} for {key} with {a}, {b}")
                cycles = {}
                for profile, settings in profiles.items():
                    # Bound operations already cost one issue tick. Replace that
                    # tick by the bus service time when transfers take longer.
                    extra = sum(count * max(0, reads * settings.get("LW", 1) + writes * settings.get("SW", 1) - 1) for (reads, writes), count in transfers.items())
                    cycles[profile] = cycle_cost(instructions, len(events), settings) + extra
                program["cases"].append(dict(inputs=[a,b], result=expected, steps=steps,
                                             opcodes=dict(instructions), ram=dict(traffic), cycles=cycles))
        row["qualified"] = not row["failures"]
        if row["qualified"]:
            row["cycles"] = {profile: sum(sample["cycles"][profile]
                                         for program in row["programs"] for sample in program["cases"])
                             for profile in profiles}
    rankings = {}
    for group in ("32_writable_registers", "1024_bit_ceiling"):
        eligible = [r for r in rows if r["qualified"] and
                    (r["writable_registers"] == 32 if group == "32_writable_registers" else r["storage_bits"] <= 1024)]
        rankings[group] = {profile: [r["id"] for r in sorted(eligible, key=lambda r: r["cycles"][profile])]
                           for profile in profiles}
    return dict(profiles=profiles, rankings=rankings, candidates=rows)


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path
    parser = argparse.ArgumentParser(description="Compare preloaded memory operands on matched C workloads")
    parser.add_argument("grid", type=Path)
    args = parser.parse_args()
    from matrix import full_before_focus
    full_before_focus()
    print(json.dumps(experiment(args.grid), indent=2))
