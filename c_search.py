"""Architecture and design
Enumerate concrete instruction sets, lower compiled C into each opcode table,
and rank only candidates that execute the complete workload contract.
"""
import argparse
from itertools import combinations, product
import json
import subprocess
from pathlib import Path

from control32 import MASK, PORT, compile_program, run

BASE = ("ADDI", "ANDI", "SRLI", "BR", "LINK", "JREG", "LW", "SW")


def generate(grid):
    registers = grid["writable_registers"]
    options = grid["optional_operations"]
    modes = grid["io"]
    if grid["word_bits"] != 32:
        raise ValueError("The current C ABI requires 32-bit words")
    for values in (registers, options, modes):
        if len(values) != len(set(values)):
            raise ValueError("Duplicate search parameter")
    if not registers or any(type(n) is not int or not 0 < n <= 32 for n in registers):
        raise ValueError("Specify writable register counts from 1 to 32")
    if set(options) - {"ADD", "MUL"} or not modes or set(modes) - {"mmio", "ports"}:
        raise ValueError("Unsupported optional operation or I/O interface")
    count = len(registers) * len(modes) * 2**len(options)
    if count > grid["candidate_limit"]:
        raise ValueError(f"Grid of {count} exceeds the candidate limit")
    for size in range(len(options) + 1):
        for subset, n, mode in product(combinations(options, size), registers, modes):
            isa = BASE + subset + (("IN", "OUT") if mode == "ports" else ())
            yield {"id": f"w32-r{n}-{mode}-{'-'.join(subset) or 'base'}",
                   "word_bits": 32, "writable_registers": n, "io": mode, "isa": isa}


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


def search(path):
    grid = json.loads(path.read_text())
    workloads = grid["workloads"]
    if not workloads or any(not w["cases"] for w in workloads):
        raise ValueError("Each search requires C sources and nonempty oracle cases")
    for workload in workloads:
        for case in workload["cases"]:
            if len(case) != 3 or any(type(v) is not int or not 0 <= v <= MASK for v in case):
                raise ValueError("Each case needs two unsigned 32-bit inputs and an expected output")
    rows = []
    for cpu in generate(grid):
        row = dict(cpu, eligible=False, programs=[], executed=0, program_words=0)
        rows.append(row)
        for workload in workloads:
            source = path.parent / workload["source"]
            try:
                image = lower(compile_program(source, cpu["io"]), cpu)
            except (ValueError, KeyError, subprocess.CalledProcessError) as error:
                row["reason"] = f"Compilation rejected: {error}"
                break
            code, entry, mode = image
            addresses = (PORT, PORT + 4, PORT + 8) if mode == "mmio" else (0, 1, 2)
            row["programs"].append({"source": workload["source"], "entry": entry, "code": code})
            row["program_words"] += len(code)
            for a, b, expected in workload["cases"]:
                try:
                    events, steps = run(image, a, b, step_limit=100000, isa=cpu["isa"],
                                        writable_registers=cpu["writable_registers"])
                except ValueError as error:
                    row["reason"] = f"Execution rejected: {error}"
                    break
                if events != [("read", addresses[0], a), ("read", addresses[1], b),
                              ("write", addresses[2], expected)]:
                    row["reason"] = f"Incorrect peripheral transaction for inputs {a}, {b}"
                    break
                row["executed"] += steps
            if "reason" in row:
                break
        else:
            row["eligible"] = True
    qualified = sorted((r for r in rows if r["eligible"]),
                       key=lambda r: (r["executed"], r["program_words"], r["id"]))
    return {"ranking": [r["id"] for r in qualified], "candidates": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare generated machines on compiled C")
    parser.add_argument("grid", type=Path)
    args = parser.parse_args()
    print(json.dumps(search(args.grid), indent=2))
