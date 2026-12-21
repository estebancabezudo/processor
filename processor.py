"""Architecture and design: independent JSON stages for bounded logical ISA experiments."""
import argparse
from collections import deque
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
import sys


def integer(value, low, high, name):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{name} must be an integer in {low}..{high}")
    return value


def choices(values, low, high, name):
    if not isinstance(values, list) or not values:
        raise ValueError(f"{name} must be a nonempty list")
    checked = [integer(v, low, high, name) for v in values]
    if len(set(checked)) != len(checked):
        raise ValueError(f"duplicate value in {name}")
    return sorted(checked)


def word_widths(params):
    spec = params["word_bits"]
    if isinstance(spec, dict):
        if set(spec) != {"first", "last"}:
            raise ValueError("word_bits range needs first and last")
        first = integer(spec["first"], 1, 64, "first word width")
        last = integer(spec["last"], first, 64, "last word width")
        return list(range(first, last + 1))
    return choices(spec, 1, 64, "word_bits")


def combine(params):
    widths = word_widths(params)
    registers = choices(params["registers"], 0, 32, "registers")
    pool = choices(params["operations"], 0, 15, "operations")
    counts = choices(params["instruction_counts"], 1, len(pool) + 1, "instruction_counts")
    total = len(widths) * len(registers) * sum(comb(len(pool), n-1) for n in counts)
    if total > integer(params["candidate_limit"], 1, 10**8, "candidate_limit"):
        raise ValueError(f"grid has {total} candidates; narrow the ranges or raise candidate_limit")
    for width, regs, count in product(widths, registers, counts):
        for ops in combinations(pool, count-1):
            yield {"word_bits": width, "registers": regs, "operations": list(ops)}


def build(config):
    width = integer(config["word_bits"], 1, 64, "word_bits")
    regs = integer(config["registers"], 0, 32, "registers")
    ops = config["operations"]
    if ops != []:
        ops = choices(ops, 0, 15, "operations")
    isa = [{"opcode": 0, "name": "STOP"}]
    for opcode, sig in enumerate(ops, 1):
        isa.append({"opcode": opcode, "name": f"OP_{sig:02d}", "truth": sig})
    return {"model": "word-logic-v1", "id": f"w{width}-r{regs}-" + ".".join(map(str, ops)),
            "word_bits": width, "registers": regs, "isa": isa}


def apply(sig, a, b, mask):
    # Bit i selects truth-table row (a_bit + 2*b_bit).
    terms = (~a & ~b, a & ~b, ~a & b, a & b)
    result = 0
    for row, term in enumerate(terms):
        if sig & (1 << row):
            result |= term
    return result & mask


def execute(cpu, program, a, b):
    mask = (1 << cpu["word_bits"]) - 1
    sources = [a & mask, b & mask, 0, mask] + [0]*cpu["registers"]
    for opcode, dst, left, right in program:
        if opcode == 0:
            return sources[left]
        sources[4+dst] = apply(cpu["isa"][opcode]["truth"], sources[left], sources[right], mask)
    raise ValueError("program ended without STOP")


def synthesize(cpu, targets, depth, budget):
    # BFS explores semantic register states for all four input rows at once.
    start = (0,)*cpu["registers"]
    queue = deque([(start, 0)])
    parent = {start: None}
    solutions = {}
    limited = False
    while queue:
        state, steps = queue.popleft()
        sources = (10, 12, 0, 15) + state
        for target in targets.difference(solutions):
            if target in sources:
                code = [(0, 0, sources.index(target), 0)]
                back = state
                while parent[back] is not None:
                    back, instruction = parent[back]
                    code.append(instruction)
                solutions[target] = list(reversed(code))
        if len(solutions) == len(targets):
            break
        if steps == depth:
            continue
        for ins in cpu["isa"][1:]:
            for left, right in product(range(len(sources)), repeat=2):
                value = apply(ins["truth"], sources[left], sources[right], 15)
                for dst in range(len(state)):
                    successor = state[:dst] + (value,) + state[dst+1:]
                    if successor in parent:
                        continue
                    if len(parent) >= budget:
                        limited = True
                        continue
                    parent[successor] = state, (ins["opcode"], dst, left, right)
                    queue.append((successor, steps+1))
    return solutions, limited


def payload_cases(bits, examples):
    mask = (1 << bits) - 1
    high = 1 << (bits - 1)
    pairs = {(a & mask, b & mask) for a,b in examples}
    pairs.update([(high, high), (high, mask ^ high), (mask, 0), (mask, mask)])
    return sorted(pairs)


def check_payload(cpu, programs, bits, pairs):
    """Run the same useful data on every width, charging each program invocation."""
    width = cpu["word_bits"]
    mask = (1 << bits) - 1
    instructions = 0
    for sig, code in programs.items():
        for a,b in pairs:
            result = 0
            for shift in range(0, bits, width):
                result |= execute(cpu, code, a >> shift, b >> shift) << shift
                instructions += len(code)
            expected = sum(((sig >> (((a >> i) & 1) + 2*((b >> i) & 1))) & 1) << i for i in range(bits))
            if result & mask != expected:
                raise RuntimeError(f"Payload mismatch for {cpu['id']} on {bits} bits")
    return instructions


def test(machines, suite):
    names = suite["targets"]
    if not isinstance(names, dict) or not names:
        raise ValueError("targets must contain at least one named truth signature")
    targets = {integer(v, 0, 15, "target") for v in names.values()}
    depth = integer(suite["max_operations"], 0, 64, "max_operations")
    budget = integer(suite["state_budget"], 1, 1000000, "state_budget")
    examples = suite["examples"]
    if not examples or any(len(pair)!=2 or any(type(x) is not int for x in pair) for pair in examples):
        raise ValueError("examples must contain integer input pairs")
    payloads = {bits:payload_cases(bits, examples) for bits in
                choices(suite["comparison_payload_bits"], 1, 64, "comparison payload bits")} if "comparison_payload_bits" in suite else {}
    payload_results = {}
    groups = {}
    checked = 0
    for cpu in machines:
        canonical = build({"word_bits": cpu["word_bits"], "registers": cpu["registers"],
                           "operations": [op["truth"] for op in cpu["isa"][1:]]})
        if canonical != cpu:
            raise ValueError("invalid generated processor description")
        programs, limited = synthesize(cpu, targets, depth, budget)
        width = cpu["word_bits"]
        high = 1 << (width - 1)
        mask = 2 * high - 1
        probes = [(high, high), (high, 0), (0, high), (mask, mask ^ high)]
        for sig, code in programs.items():
            for a,b in [*examples, *probes]:
                expected = sum(((sig >> (((a>>bit)&1) + 2*((b>>bit)&1))) & 1) << bit for bit in range(width))
                if execute(cpu, code, a, b) != expected:
                    raise RuntimeError(f"emulation mismatch: {cpu['id']}")
        solved = [name for name, sig in names.items() if sig in programs]
        if len(solved) == len(names):
            for bits, pairs in payloads.items():
                steps = check_payload(cpu, programs, bits, pairs)
                key = (width, bits)
                row = payload_results.setdefault(key, {"word_bits":width, "payload_bits":bits,
                    "cases_per_target":len(pairs), "qualified":0, "min_instructions":steps})
                row["qualified"] += 1
                row["min_instructions"] = min(row["min_instructions"], steps)
        instructions = sum(len(programs[names[name]]) for name in solved)
        key = (width, cpu["registers"], len(cpu["isa"]))
        group = groups.setdefault(key, {"checked": 0, "qualified": 0, "budget_limited": 0,
                                        "best_score": None, "winners": [], "ranking": []})
        group["checked"] += 1
        group["qualified"] += len(solved)==len(names)
        group["budget_limited"] += limited
        group["ranking"].append({"id":cpu["id"], "solved":len(solved), "executed_words":instructions,
                                 "eligible":len(solved)==len(names), "budget_limited":limited})
        score = (len(solved), -instructions)
        if group["best_score"] is None or score > group["best_score"]:
            group.update(best_score=score, winners=[])
        if score == group["best_score"]:
            group["winners"].append({"processor": cpu, "solved": solved,
                                     "programs": {n: programs[names[n]] for n in solved}})
        checked += 1
    if checked == 0:
        raise ValueError("empty processor set")
    cases = []
    for (width,regs,count), group in sorted(groups.items()):
        group["ranking"].sort(key=lambda r:(-r["solved"], r["executed_words"], r["id"]))
        solved, negative_length = group.pop("best_score")
        cases.append({"word_bits":width, "registers":regs, "instruction_count":count,
                      "best_tasks_solved":solved, "best_executed_words":-negative_length, **group})
    return {"suite":suite, "checked":checked, "cases":cases, "payload_results":list(payload_results.values())}


def records(path):
    # A configuration or processor stream has one complete JSON object per line.
    with path.open() as stream:
        for line in stream:
            if line.strip():
                yield json.loads(line)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="stage", required=True)
    for name in ("combine", "build", "test"):
        cmd = commands.add_parser(name)
        cmd.add_argument("input", type=Path)
        if name == "test":
            cmd.add_argument("suite", type=Path)
        cmd.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.stage == "combine":
        rows = combine(json.loads(args.input.read_text()))
    elif args.stage == "build":
        rows = map(build, records(args.input))
    else:
        from matrix import full_before_focus
        full_before_focus()
        rows = [test(records(args.input), json.loads(args.suite.read_text()))]
    # Stage intermediate files beside the destination; never publish partial output.
    from tempfile import NamedTemporaryFile
    import os
    with NamedTemporaryFile(mode="w", dir=args.output.parent, delete=False) as temp:
        try:
            for row in rows:
                print(json.dumps(row), file=temp)
            temp.close()
            os.link(temp.name, args.output)
        finally:
            Path(temp.name).unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Experiment failed: {exc}")
