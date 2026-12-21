"""Architecture and design
Compile freestanding C via Clang's register allocation and instruction selection.
Translate a small assembly subset to Control32 logical instructions. Execute
only the resulting candidate program against a separate memory and device bus.
"""
from collections import Counter
import argparse
from bound_words import BoundWords
from pathlib import Path
import re
import subprocess

MASK = (1 << 32) - 1
PORT = 0x1000
STACK_BYTES = 256
REGISTERS = ("zero", "ra", "sp", "s0", "a0", "a1", "a2", "a3", "a4",
             "__tmp0", "__tmp1", "__tmp2", "a5", "a6", "a7", "t0", "t1", "t2", "t3", "t4", "t5", "t6",
             "s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10")
DEFAULT_SOURCE = Path(__file__).with_name("examples") / "power.c"


def compile_program(source, mode="mmio", *, pin_to_ram=False, operand_strategy="register", eight_lanes=False):
    if mode not in ("mmio", "ports"):
        raise ValueError(f"Unknown I/O mode: {mode}")
    command = ["clang-19", "--target=riscv32", "-march=rv32im", "-mabi=ilp32",
               "-std=c11", "-O1", "-fno-inline", "-fno-optimize-sibling-calls", "-ffreestanding", "-S", str(source), "-o", "-"]
    define = {"register": None, "direct": "DIRECT", "address": "BOUND", "retained": "BOUND"}[operand_strategy]
    if operand_strategy == "retained":
        command.insert(1, "-DRETAIN_WORDS")
    if eight_lanes:
        command.insert(1, "-DEIGHT_LANES")
    if define:
        command.insert(1, "-D" + define)
    if pin_to_ram:
        command.insert(1, "-DPIN_TO_RAM")
    if mode == "ports":
        command.insert(1, "-DEXPLICIT_PORT_IO")
    assembly = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True).stdout
    helpers = {"divdi3", "floatunsisf", "divsf3", "extendsfdf2", "adddf3", "fixunsdfsi"}
    calls = set(re.findall(r"^\s*call\s+__(\w+)", assembly, re.MULTILINE))
    defined = set(re.findall(r"^__(\w+):", assembly, re.MULTILINE))
    needed = sorted((calls - defined) & helpers)
    if needed:
        runtime = Path(__file__).with_name("numeric_runtime.c")
        build = ["clang-19", "--target=riscv32", "-march=rv32im", "-mabi=ilp32", "-std=c11",
                 "-Os", "-ffreestanding", "-fno-jump-tables", "-S", str(runtime), "-o", "-"]
        build.extend("-DUSE_" + name for name in needed)
        support = subprocess.run(build, check=True, capture_output=True, text=True).stdout
        assembly += support.replace(".L", ".Lruntime_")
    code, labels = assemble(assembly, mode)
    return code, labels["power_ports" if mode == "ports" else "power_device"], mode


def expand(op, args):
    # Expand before resolving labels, so each emitted instruction is addressable
    # and charged. Compiler-private scratch registers are part of the budget.
    temp, mask = "__tmp0", "__tmp1"
    if op in ("beq", "bne", "bltu"):
        a, b, label = args
        compare = "sltu" if op == "bltu" else "xor"
        branch = "beqz" if op == "beq" else "bnez"
        return [(compare, [temp, a, b]), (branch, [temp, label])]
    if op in ("bltz", "bgez", "blez"):
        a, label = args
        if op == "blez":
            return [("beqz", [a, label]), ("srli", [temp, a, "31"]), ("bnez", [temp, label])]
        branch = "beqz" if op == "bgez" else "bnez"
        return [("srli", [temp, a, "31"]), (branch, [temp, label])]
    if op in ("slti", "sltiu"):
        d, a, n = args
        if op == "sltiu":
            return [("li", [temp, n]), ("sltu", [d, a, temp])]
        return [("xori", [mask, a, str(1 << 31)]),
                ("li", [temp, str(int(n, 0) ^ (1 << 31))]), ("sltu", [d, mask, temp])]
    if op == "srai":
        d, a, n = args
        shift = int(n, 0)
        if not shift:
            return [("mv", [d, a])]
        return [("srli", [temp, a, "31"]), ("neg", [temp, temp]),
                ("slli", [temp, temp, str(32 - shift)]), ("srli", [d, a, n]),
                ("or", [d, d, temp])]
    return [(op, args)]


def assemble(assembly, mode):
    labels = {}
    instructions = []
    for raw in assembly.splitlines():
        line = raw.strip()
        if line.startswith("# candidate "):
            line = line.removeprefix("# candidate ")
        else:
            line = line.partition("#")[0].strip()
        if not line:
            continue
        if line.endswith(":"):
            label = line[:-1]
            if label in labels:
                raise ValueError(f"Duplicate label: {label}")
            labels[label] = len(instructions)
            continue
        op, *args = line.replace(",", " ").split()
        if op in {".text", ".attribute", ".file", ".globl", ".p2align", ".type",
                  ".size", ".ident", ".addrsig"} or line.startswith('.section\t".note.GNU-stack"'):
            continue
        instructions.extend(expand(op, args))

    def reg(name):
        return REGISTERS.index(name)

    code = []
    for op, args in instructions:
        match op, args:
            case ("mbind" | "mput" | "mget" | "madd"), [slot, r]:
                word = (op.upper(), int(slot), reg(r))
            case "mflush", [slot]:
                word = ("MFLUSH", int(slot))
            case "addm", [r, base, offset]:
                word = ("ADDM", reg(r), reg(base), int(offset))
            case "lui", [d, n]:
                word = ("ADDI", reg(d), 0, (int(n, 0) << 12) & MASK)
            case "li", [d, n]:
                word = ("ADDI", reg(d), 0, int(n, 0))
            case "mv", [d, a]:
                word = ("ADDI", reg(d), reg(a), 0)
            case ("addi" | "andi" | "srli"), [d, a, n]:
                word = (op.upper(), reg(d), reg(a), int(n, 0))
            case ("seqz" | "snez"), [d, a]:
                word = (op.upper(), reg(d), reg(a), 0)
            case "neg", [d, a]:
                word = ("SUB", reg(d), 0, reg(a))
            case "not", [d, a]:
                word = ("XORI", reg(d), reg(a), -1)
            case ("slli" | "ori" | "xori"), [d, a, n]:
                word = (op.upper(), reg(d), reg(a), int(n, 0))
            case ("add" | "mul" | "mulh" | "sub" | "xor" | "or" | "and" | "sll" | "srl" |
                  "sltu" | "divu" | "remu"), [d, a, b]:
                word = (op.upper(), reg(d), reg(a), reg(b))
            case ("beqz" | "bnez"), [a, label]:
                word = ("BR", reg(a), int(op == "bnez"), labels[label])
            case "call", ["input_word"] if mode == "ports":
                word = ("IN", reg("a0"), reg("a0"))
            case "call", ["output_word"] if mode == "ports":
                word = ("OUT", reg("a1"), reg("a0"))
            case "call", [label] if label not in labels:
                raise ValueError(f"Unlinked target function: {label}")
            case ("j" | "call"), [label]:
                word = ("LINK", int(op == "call"), labels[label])
            case "ret", []:
                word = ("JREG", reg("ra"))
            case ("lw" | "sw"), [r, address]:
                match_address = re.fullmatch(r"(-?\d+)\((\w+)\)", address)
                if not match_address:
                    raise ValueError(f"Unsupported address: {address}")
                offset, base = match_address.groups()
                word = (op.upper(), reg(r), reg(base), int(offset))
            case _:
                raise ValueError(f"Unsupported compiler output: {op} {args}")
        code.append(word)
    return code, labels


def run(image, base, exponent, step_limit=10000, *, isa=None, writable_registers=8, instruction_counts=None, ram_accesses=None,
        ram_bytes=STACK_BYTES, retain_words=False, bound_costs=None, memory_writes=None):
    code, pc, mode = image
    regs = [0] * (1 + writable_registers)
    regs[1:3] = [MASK, ram_bytes]
    if mode == "mmio":
        regs[4] = PORT
    ram = [0] * (ram_bytes // 4)
    if memory_writes is not None:
        class TracedRam(list):
            def __setitem__(self, index, value):
                memory_writes.append((4 * index, value))
                super().__setitem__(index, value)
        ram = TracedRam(ram)
    traffic = ram_accesses if ram_accesses is not None else Counter()
    bound = BoundWords(ram, retain_words, traffic) if isa and "MBIND" in isa else None
    inputs = (base & MASK, exponent & MASK)
    events = []
    for steps in range(1, step_limit + 1):
        if not 0 <= pc < len(code):
            raise ValueError(f"Invalid instruction address: {pc}")
        op, *args = code[pc]
        if isa is not None:
            if type(op) is not int or not 0 <= op < len(isa):
                raise ValueError(f"Invalid candidate opcode: {op}")
            op = isa[op]
        if instruction_counts is not None:
            instruction_counts[op] = instruction_counts.get(op, 0) + 1
        pc += 1
        d = args[0]
        if op in ("MBIND", "MADD", "MGET", "MPUT", "MFLUSH"):
            if bound is None:
                raise ValueError("No memory operand bank")
            reads_before, writes_before = traffic["reads"], traffic["writes"]
            value = bound.execute(op, d, regs[args[1]] if len(args) > 1 else 0)
            if op == "MGET":
                regs[args[1]] = value
            if bound_costs is not None:
                bound_costs[traffic["reads"] - reads_before, traffic["writes"] - writes_before] += 1
        elif op == "JREG":
            pc = regs[d]
            if pc == MASK:
                if bound and any(v is not None for v in bound.values):
                    raise ValueError("Return with unflushed memory operands")
                return events, steps
        elif op in ("IN", "OUT") and mode == "ports":
            port = regs[args[1]]
            if op == "IN" and port in (0, 1):
                regs[d] = inputs[port]
                events.append(("read", port, regs[d]))
            elif op == "OUT" and port == 2:
                events.append(("write", port, regs[d]))
            else:
                raise ValueError(f"Invalid port access: {op} at {port}")
        elif op == "LINK":
            regs[d], pc = pc, args[1]
        elif op == "BR":
            if bool(regs[d]) == bool(args[1]):
                pc = args[2]
        else:
            a, n = regs[args[1]], args[2]
            if op == "ADDI":
                regs[d] = (a + n) & MASK
            elif op == "ANDI":
                regs[d] = a & n
            elif op == "SRLI":
                regs[d] = a >> n
            elif op == "ADD":
                regs[d] = (a + regs[n]) & MASK
            elif op == "SUB":
                regs[d] = (a - regs[n]) & MASK
            elif op == "SEQZ":
                regs[d] = int(a == 0)
            elif op == "SNEZ":
                regs[d] = int(a != 0)
            elif op == "SLTU":
                regs[d] = int(a < regs[n])
            elif op == "SLL":
                regs[d] = (a << (regs[n] & 31)) & MASK
            elif op == "SRL":
                regs[d] = a >> (regs[n] & 31)
            elif op == "SLLI":
                regs[d] = (a << n) & MASK
            elif op == "XOR":
                regs[d] = a ^ regs[n]
            elif op == "OR":
                regs[d] = a | regs[n]
            elif op == "AND":
                regs[d] = a & regs[n]
            elif op == "XORI":
                regs[d] = (a ^ n) & MASK
            elif op == "ORI":
                regs[d] = (a | n) & MASK
            elif op == "DIVU":
                regs[d] = a // regs[n] if regs[n] else MASK
            elif op == "REMU":
                regs[d] = a % regs[n] if regs[n] else a
            elif op == "MULH":
                left = (a ^ 0x80000000) - 0x80000000
                right = (regs[n] ^ 0x80000000) - 0x80000000
                regs[d] = (left * right >> 32) & MASK
            elif op == "MUL":
                regs[d] = (a * regs[n]) & MASK
            elif op in ("LW", "SW", "ADDM"):
                address = (a + n) & MASK
                if address < ram_bytes and address % 4 == 0:
                    if bound:
                        if op == "LW":
                            regs[d] = bound.read(address)
                        elif op == "SW":
                            bound.write(address, regs[d])
                        else:
                            bound.write(address, (bound.read(address) + regs[d]) & MASK)
                        regs[0] = 0
                        continue
                    if ram_accesses is not None:
                        if op in ("LW", "ADDM"):
                            ram_accesses["reads"] += 1
                        if op in ("SW", "ADDM"):
                            ram_accesses["writes"] += 1
                    if op == "ADDM":
                        ram[address // 4] = (ram[address // 4] + regs[d]) & MASK
                    elif op == "LW":
                        regs[d] = ram[address // 4]
                    else:
                        ram[address // 4] = regs[d]
                elif mode == "mmio" and op == "LW" and address in (PORT, PORT + 4):
                    regs[d] = inputs[(address - PORT) // 4]
                    events.append(("read", address, regs[d]))
                elif mode == "mmio" and op == "SW" and address == PORT + 8:
                    events.append(("write", address, regs[d]))
                else:
                    raise ValueError(f"Invalid bus access: {op} at {address:#x}")
            else:
                raise ValueError(f"Unknown Control32 instruction: {op}")
        regs[0] = 0
    raise ValueError("Program exceeded the instruction limit")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile and run a Control32 peripheral program")
    parser.add_argument("base", type=int)
    parser.add_argument("exponent", type=int)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--listing", action="store_true")
    parser.add_argument("--io", choices=("mmio", "ports"), default="mmio")
    options = parser.parse_args()
    image = compile_program(options.source, options.io)
    if options.listing:
        for index, instruction in enumerate(image[0]):
            print(index, *instruction)
    events, steps = run(image, options.base, options.exponent)
    print(f"{len(image[0])} program words, {steps} executed instructions")
    for action, address, value in events:
        print(f"{action:5} {address:#06x} {value}")
