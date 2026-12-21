"""Architecture and design
Enumerate concrete instruction sets, lower compiled C into each opcode table,
and rank only candidates that execute the complete workload contract.
"""
import argparse
from collections import Counter
from itertools import combinations, product
import json
import subprocess
from pathlib import Path

from control32 import MASK, PORT, compile_program, run

BASE = ("ADDI", "ANDI", "SRLI", "BR", "LINK", "JREG", "LW", "SW")


# Positions are stable so filtering the experiment does not rename a design.
OPTION_ORDER = ("ADD", "MUL", "MULH", "DIVU", "REMU", "SUB", "AND", "OR", "XOR", "XORI",
                "ORI", "SLL", "SRL", "SLLI", "SLTU", "SEQZ", "SNEZ")
EXTENSIONS = set(OPTION_ORDER)
NAMES = (
    "Ana Alba Alicia Alma Amalia Amelia Andrea Angela Aurora Beatriz Blanca Camila "
    "Carla Carmen Carolina Cecilia Clara Claudia Cristina Daniela Diana Elena Elisa Emma "
    "Eva Flora Gabriela Gloria Ines Irene Isabel Julia Laura Leonor Lidia Lola Lucia Luisa "
    "Luna Mara Maria Marina Marta Maya Natalia Nora Olga Paula Pilar Raquel Renata Rita "
    "Rosa Sara Silvia Sofia Sonia Teresa Valeria Vera Victoria Violeta Virginia Zoe"
).split()


def candidate_name(subset, mode):
    index = sum(1 << OPTION_ORDER.index(op) for op in subset) * 2 + int(mode == "ports")
    parts = []
    while True:
        index, digit = divmod(index, len(NAMES))
        parts.append(NAMES[digit])
        if not index:
            return "-".join(reversed(parts))
        index -= 1


REGISTER_BINARY = {"ADD", "MUL", "MULH", "SUB", "AND", "OR", "XOR", "SLL", "SRL", "SLTU", "DIVU", "REMU"}


def generate(grid):
    registers = grid["writable_registers"]
    options = grid["optional_operations"]
    modes = grid["io"]
    fixed = grid.get("fixed_extensions", [])
    if grid.get("control", "hardwired") != "hardwired":
        raise ValueError("Only hardwired control is admitted")
    if grid["word_bits"] != 32:
        raise ValueError("The current C ABI requires 32-bit words")
    for values in (registers, options, modes, fixed):
        if len(values) != len(set(values)):
            raise ValueError("Duplicate search parameter")
    if not registers or any(type(n) is not int or not 0 < n <= 32 for n in registers):
        raise ValueError("Specify writable register counts from 1 to 32")
    if (set(options) | set(fixed)) - EXTENSIONS or set(options) & set(fixed) or not modes or set(modes) - {"mmio", "ports"}:
        raise ValueError("Unsupported optional operation or I/O interface")
    count = len(registers) * len(modes) * 2**len(options)
    if count > grid["candidate_limit"]:
        raise ValueError(f"Grid of {count} exceeds the candidate limit")
    profile = "-" + ".".join(fixed) if fixed else ""
    for size in range(len(options) + 1):
        for subset, n, mode in product(combinations(options, size), registers, modes):
            isa = BASE + tuple(fixed) + subset + (("IN", "OUT") if mode == "ports" else ())
            yield {"id": f"{grid['word_bits']}b-{n}r-{len(isa)}i-{candidate_name(subset, mode)}",
                   "design_key": f"w32-r{n}-{mode}-{'-'.join(subset) or 'base'}{profile}",
                   "control": "hardwired", "word_bits": 32, "writable_registers": n, "io": mode, "isa": isa}


def lower(intermediate, cpu):
    code, entry, mode = intermediate
    isa = cpu["isa"]
    registers = cpu["writable_registers"]
    if mode != cpu["io"]:
        raise ValueError("I/O ABI mismatch")
    # LLVM's intermediate register allocation uses this fixed ABI window.
    if registers < 8:
        raise ValueError("This compiler ABI requires eight writable registers")
    result = []
    offsets = []
    patches = []
    for word in code:
        offsets.append(len(result))
        op, *args = word
        if op in REGISTER_BINARY:
            used = args
        elif op in ("LINK", "JREG", "BR"):
            used = args[:1]
        else:
            used = args[:2]
        if max(used) > registers:
            raise ValueError(f"{op} requires R{max(used)}, exceeding budget R{registers}")
        if op in ("BR", "LINK"):
            patches.append((len(result), args[-1]))
        if op in isa:
            result.append(word)
        elif op == "MUL" and "ADD" in isa and registers >= 11:
            # Save both operands before overwriting the destination (aliases allowed).
            d, a, b = args
            start = len(result)
            result.extend([
                ("ADDI", 9, a, 0), ("ADDI", 10, b, 0), ("ADDI", d, 0, 0),
                ("BR", 10, 0, start + 10), ("ANDI", 11, 10, 1),
                ("BR", 11, 0, start + 7), ("ADD", d, d, 9),
                ("ADD", 9, 9, 9), ("SRLI", 10, 10, 1), ("LINK", 0, start + 3),
            ])
        else:
            raise ValueError(f"No lowering for {op} with this ISA and register budget")
    for index, target in patches:
        result[index] = (*result[index][:-1], offsets[target])
    encoded = [(isa.index(op), *args) for op, *args in result]
    return encoded, offsets[entry], mode


def timing_profiles(grid):
    profiles = grid.get("clock_models", {"single_cycle": {}})
    if not isinstance(profiles, dict) or not profiles:
        raise ValueError("Specify at least one clock model")
    for name, profile in profiles.items():
        if not isinstance(profile, dict):
            raise ValueError(f"Invalid clock model: {name}")
        for op, clocks in profile.items():
            if op not in set(BASE) | EXTENSIONS | {"IN", "OUT", "io_wait"}:
                raise ValueError(f"Unknown timing parameter: {op}")
            if type(clocks) is not int or clocks < (0 if op == "io_wait" else 1):
                raise ValueError(f"Invalid cycle cost for {op}")
    primary = grid.get("primary_clock_model", next(iter(profiles)))
    if primary not in profiles:
        raise ValueError("Primary clock model must name a configured profile")
    return profiles, primary


def cycle_cost(histogram, transfers, profile):
    return (sum(count * profile.get(op, 1) for op, count in histogram.items())
            + transfers * profile.get("io_wait", 0))


def search(path):
    grid = json.loads(path.read_text())
    workloads = grid["workloads"]
    profiles, primary = timing_profiles(grid)
    if not workloads or any(not w["cases"] for w in workloads):
        raise ValueError("Each search requires C sources and nonempty oracle cases")
    for workload in workloads:
        for case in workload["cases"]:
            if len(case) != 3 or any(type(v) is not int or not 0 <= v <= MASK for v in case):
                raise ValueError("Each case needs two unsigned 32-bit inputs and an expected output")
    rows = []
    frontend = {}
    for cpu in generate(grid):
        row = dict(cpu, measurements=[], cycles=dict.fromkeys(profiles, 0), passed_workloads=[], eligible=False, programs=[], executed=0, program_words=0)
        rows.append(row)
        for workload in workloads:
            source = path.parent / workload["source"]
            key = (source, cpu["io"])
            row["failed_workload"] = workload["source"]
            if key not in frontend:
                try:
                    frontend[key] = compile_program(*key)
                except (ValueError, KeyError, subprocess.CalledProcessError) as error:
                    frontend[key] = str(error)
            try:
                if isinstance(frontend[key], str):
                    raise ValueError(frontend[key])
                image = lower(frontend[key], cpu)
            except (ValueError, KeyError) as error:
                row["reason"] = f"Compilation rejected: {error}"
                break
            code, entry, mode = image
            addresses = (PORT, PORT + 4, PORT + 8) if mode == "mmio" else (0, 1, 2)
            row["programs"].append({"source": workload["source"], "entry": entry, "code": code})
            row["program_words"] += len(code)
            histogram = Counter()
            transfers = 0
            for a, b, expected in workload["cases"]:
                try:
                    events, steps = run(image, a, b, step_limit=100000, isa=cpu["isa"],
                                        writable_registers=cpu["writable_registers"], instruction_counts=histogram)
                except ValueError as error:
                    row["reason"] = f"Execution rejected: {error}"
                    break
                if events != [("read", addresses[0], a), ("read", addresses[1], b),
                              ("write", addresses[2], expected)]:
                    row["reason"] = f"Incorrect peripheral transaction for inputs {a}, {b}"
                    break
                row["executed"] += steps
                transfers += len(events)
            if "reason" in row:
                break
            clocks = {name: cycle_cost(histogram, transfers, model) for name, model in profiles.items()}
            for name, value in clocks.items():
                row["cycles"][name] += value
            row["measurements"].append({"source": workload["source"], "instructions": dict(histogram),
                                        "io_transfers": transfers, "cycles": clocks})
            row["passed_workloads"].append(workload["source"])
        else:
            del row["failed_workload"]
            row["eligible"] = True
    qualified = [r for r in rows if r["eligible"]]
    rankings = {name: [r["id"] for r in sorted(qualified, key=lambda r: (
        r["cycles"][name], r["program_words"], r["design_key"]))] for name in profiles}
    return {"primary_clock_model": primary, "clock_models": profiles, "rankings": rankings,
            "ranking": rankings[primary], "candidates": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare generated machines on compiled C")
    parser.add_argument("grid", type=Path)
    args = parser.parse_args()
    print(json.dumps(search(args.grid), indent=2))
