"""Architecture and design
Compile the fixed probe and execute native word instructions with explicit bus transfers.
"""
from collections import Counter
from itertools import product
import re
import subprocess


# The index is the opcode byte. All operands are unsigned base-128 integers.
FORMAT = (("LI", 2), ("MOV", 2), ("ASET", 2), ("AINC", 0), ("INC", 1),
          ("READ", 0), ("WRITE", 0), ("INSERT", 4), ("EXTRACT", 4), ("IN", 0),
          ("GET", 3), ("ADD", 3), ("ADC", 3), ("AND", 2), ("PUT", 3), ("OUT", 0),
          ("STOP", 0), ("INCC", 1), ("BNE", 3), ("JMP", 1))
OPCODES = {name: i for i, (name, _) in enumerate(FORMAT)}


def encode(instruction):
    name, *operands = instruction
    opcode = OPCODES[name]
    if len(operands) != FORMAT[opcode][1] or any(value < 0 for value in operands):
        raise ValueError("Invalid native instruction operands")
    result = bytearray([opcode])
    for value in operands:
        while value >= 128:
            result.append(128 | (value & 127))
            value >>= 7
        result.append(value)
    return bytes(result)


def decode(binary):
    result = []
    source = iter(binary)
    for opcode in source:
        if opcode >= len(FORMAT):
            raise ValueError("Unknown native opcode")
        name, arity = FORMAT[opcode]
        instruction = [name]
        for _ in range(arity):
            value = shift = 0
            while True:
                digit = next(source, None)
                if digit is None:
                    raise ValueError("Truncated native operand")
                value |= (digit & 127) << shift
                if digit < 128:
                    break
                shift += 7
            instruction.append(value)
        result.append(tuple(instruction))
    return result


def link_bytes(code):
    """Replace instruction-index branch labels with absolute ROM byte addresses."""
    targets = {i: op[-1] for i, op in enumerate(code) if op[0] in ("BNE", "JMP")}
    if any(t < 0 or t >= len(code) for t in targets.values()):
        raise ValueError("Branch label outside program")
    # Start with one-byte relocations. Each widening can only move labels forward.
    linked = [(*op[:-1], 0) if i in targets else op for i, op in enumerate(code)]
    while True:
        offsets = []
        binary = bytearray()
        for op in linked:
            offsets.append(len(binary))
            binary.extend(encode(op))
        changed = False
        for i, target in targets.items():
            if linked[i][-1] != offsets[target]:
                linked[i] = (*code[i][:-1], offsets[target])
                changed = True
        if not changed:
            return bytes(binary)


def fetch(binary, pc):
    """Read one instruction directly from its byte address, including each operand digit."""
    opcode = binary[pc]
    if opcode >= len(FORMAT):
        raise ValueError("Unknown native opcode")
    name, arity = FORMAT[opcode]
    pc += 1
    args = []
    for _ in range(arity):
        value = shift = 0
        while True:
            if pc >= len(binary):
                raise ValueError("Truncated native operand")
            digit = binary[pc]
            pc += 1
            value |= (digit & 127) << shift
            if digit < 128:
                break
            shift += 7
        args.append(value)
    return name, args, pc


def frontend(source):
    ir = subprocess.check_output(["clang-19", "--target=riscv32", "-ffreestanding", "-Os",
                                  "-S", "-emit-llvm", str(source), "-o", "-"], text=True)
    body = re.search(r"^define [^\n]*@sample_sum\(\)[^{]*\{(.*?)^}", ir, re.M | re.S)
    if not body:
        raise ValueError("Missing sample_sum entry")
    return [line.strip() for line in body[1].splitlines() if line.strip()]


def byte_fields(offset, width, bus):
    """Split a C byte into physical words and native register fields, low bits first."""
    bit = 0
    while bit < 8:
        address, start = divmod(offset * 8 + bit, bus)
        length = min(bus - start, 8 - bit)
        fields = []
        done = 0
        while done < length:
            limb, pos = divmod(bit + done, width)
            size = min(width - pos, length - done)
            fields.append((limb, pos, start + done, size))
            done += size
        yield address, length, fields
        bit += length


def compile_image(lines, width, capacity, bus, mode):
    mask = (1 << width) - 1
    locations = (capacity * 8 + bus - 1) // bus
    parts = ((locations - 1).bit_length() + width - 1) // width
    pointer = parts if mode == "multiword" else 0
    peak = pointer
    free = []
    values, slots, code = {}, {}, []
    uses = Counter(v for line in lines for v in re.findall(r"%\d+", line.split(" = ")[-1]))
    previous = None

    def emit(*instruction):
        code.append(instruction)

    def allocate(bits):
        nonlocal peak
        result = []
        for _ in range((bits + width - 1) // width):
            if free:
                result.append(free.pop())
            else:
                result.append(peak)
                peak += 1
        return result

    def select(address):
        nonlocal previous
        if address == previous:
            return
        if previous is not None and address == previous + 1:
            if pointer:
                for i in range(parts):
                    emit("INC", i)
                    if (address >> (i * width)) & mask:
                        break
            else:
                emit("AINC")
        else:
            for i in range(parts):
                emit("LI" if pointer else "ASET", i, (address >> (i * width)) & mask)
        previous = address

    def transfer(offset, regs, store):
        for address, length, fields in byte_fields(offset, width, bus):
            select(address)
            if not store or length < bus:
                emit("READ")
            for limb, pos, start, size in fields:
                emit("INSERT" if store else "EXTRACT", regs[limb], pos, start, size)
            if store:
                emit("WRITE")

    for line in lines:
        dest, sep, rhs = line.partition(" = ")
        if not sep:
            rhs = dest
        operands = re.findall(r"%\d+", rhs)
        if rhs == "alloca i8, align 1":
            if len(slots) >= capacity:
                raise ValueError("Local allocation exceeds RAM")
            slots[dest] = len(slots)
        elif re.fullmatch(r"(?:tail )?call zeroext i8 @input_sample\(\)(?: #\d+)?", rhs):
            values[dest] = regs = allocate(8)
            emit("IN")
            for i, reg in enumerate(regs):
                emit("GET", reg, i * width, min(width, 8 - i * width))
        elif rhs.startswith("store volatile i8 "):
            transfer(slots[operands[1]], values[operands[0]], True)
        elif rhs.startswith("load volatile i8,"):
            values[dest] = regs = allocate(8)
            for reg in regs:
                emit("LI", reg, 0)
            transfer(slots[operands[0]], regs, False)
        elif re.fullmatch(r"zext i8 %\d+ to i16", rhs):
            values[dest] = regs = allocate(16)
            src = values[operands[0]]
            for i, reg in enumerate(regs):
                emit("MOV", reg, src[i]) if i < len(src) else emit("LI", reg, 0)
        elif re.fullmatch(r"add (?:nuw |nsw )*i16 %\d+, %\d+", rhs):
            values[dest] = regs = allocate(16)
            for i, reg in enumerate(regs):
                emit("ADC" if i else "ADD", reg, values[operands[0]][i], values[operands[1]][i])
            if 16 % width:
                emit("AND", regs[-1], (1 << (16 % width)) - 1)
        elif re.fullmatch(r"(?:tail )?call void @output_sum\(i16 [^)]*%\d+\)(?: #\d+)?", rhs):
            for i, reg in enumerate(values[operands[0]]):
                emit("PUT", reg, i * width, min(width, 16 - i * width))
            emit("OUT")
        elif rhs.startswith("call void @llvm.lifetime."):
            pass
        elif rhs == "ret void":
            emit("STOP")
        else:
            raise ValueError(f"Unsupported native IR: {rhs}")
        for operand in operands:
            uses[operand] -= 1
            if not uses[operand] and operand in values:
                free.extend(values.pop(operand))
    return code, peak, pointer


def execute(image, width, capacity, bus, samples, *, counts=None, step_limit=100000):
    code, count, pointer = image
    regs = [0] * count
    mask = (1 << width) - 1
    ram = [0] * ((capacity * 8 + bus - 1) // bus)
    address = carry = latch = incoming = outgoing = 0
    events = []
    pc = 0
    from_rom = isinstance(code, bytes)
    for steps in range(1, step_limit + 1):
        if not 0 <= pc < len(code):
            raise ValueError("Program counter outside image")
        if from_rom:
            start = pc
            op, args, pc = fetch(code, pc)
            if counts is not None:
                counts["rom_reads"] += pc - start
        else:
            op, *args = code[pc]
            pc += 1
        if counts is not None:
            counts[op] += 1
        if op in ("READ", "WRITE"):
            index = sum(regs[i] << (width*i) for i in range(pointer)) if pointer else address
            if op == "READ":
                latch = ram[index]
            else:
                ram[index] = latch
        elif op == "ASET":
            i, chunk = args
            address = (address & ~(mask << (i*width))) | (chunk << (i*width))
        elif op == "AINC":
            address += 1
        elif op in ("INC", "INCC"):
            value = regs[args[0]] + (1 if op == "INC" else carry)
            regs[args[0]], carry = value & mask, value >> width
        elif op == "BNE":
            a, b, target = args
            if regs[a] != regs[b]:
                pc = target
        elif op == "JMP":
            pc = args[0]
        elif op == "IN":
            incoming = samples[len(events)]
            events.append(("read", incoming))
        elif op == "OUT":
            events.append(("write", outgoing))
        elif op == "GET":
            r, shift, bits = args
            regs[r] = (incoming >> shift) & ((1 << bits) - 1)
        elif op == "PUT":
            r, shift, bits = args
            field = (1 << bits) - 1
            outgoing = (outgoing & ~(field << shift)) | ((regs[r] & field) << shift)
        elif op in ("INSERT", "EXTRACT"):
            r, offset, start, size = args
            field = (1 << size) - 1
            if op == "INSERT":
                latch = (latch & ~(field << start)) | (((regs[r] >> offset) & field) << start)
            else:
                regs[r] = (regs[r] & ~(field << offset)) | (((latch >> start) & field) << offset)
        elif op in ("ADD", "ADC"):
            r, a, b = args
            value = regs[a] + regs[b] + (carry if op == "ADC" else 0)
            regs[r], carry = value & mask, value >> width
        elif op == "LI":
            regs[args[0]] = args[1]
        elif op == "MOV":
            regs[args[0]] = regs[args[1]]
        elif op == "AND":
            regs[args[0]] &= args[1]
        elif op == "STOP":
            return events, ram, steps
        else:
            raise ValueError(op)
    raise ValueError("Native instruction budget exhausted")


def experiments(source, widths, capacities, options):
    ir = frontend(source)
    vectors = [[0]*100, [31]*100, [(i*13 + i//7) % 32 for i in range(100)]]
    for width, capacity, memory, mode in product(widths, capacities, options["memory_word"],
                                                 options["address_formation"]):
        bus = 8 if memory == "byte" else width
        image = compile_image(ir, width, capacity, bus, mode)
        counts = Counter(op[0] for op in image[0])
        outputs = []
        for samples in vectors:
            events, ram, steps = execute(image, width, capacity, bus, samples)
            packed = sum(word << (bus*i) for i, word in enumerate(ram))
            if (packed != int.from_bytes(bytes(samples), "little") or
                    events != [("read", x) for x in samples] + [("write", sum(samples))]):
                raise ValueError(f"Native probe mismatch: {width}, {capacity}, {memory}, {mode}")
            outputs.append(events[-1][1])
        yield dict(type="native_probe", width=width, capacity=capacity, memory=memory, bus=bus,
                   mode=mode, registers=image[1], pointer=image[2], steps=steps, reads=counts["READ"],
                   writes=counts["WRITE"], outputs=outputs, code=image[0])


if __name__ == "__main__":
    import argparse
    import gzip
    import json
    from pathlib import Path
    parser = argparse.ArgumentParser(description="Print a verified native image from the current matrix snapshot.")
    parser.add_argument("width", type=int)
    parser.add_argument("capacity", type=int)
    parser.add_argument("memory", choices=["native", "byte"])
    parser.add_argument("mode", choices=["multiword", "dedicated"])
    parser.add_argument("--rom", action="store_true", help="List linked program bytes at physical byte addresses")
    parser.add_argument("--encoded", action="store_true", help="Include instruction bytes in hexadecimal")
    parser.add_argument("--loop", action="store_true", help="Select the runtime-count program")
    parser.add_argument("--snapshot", type=Path, default=Path(__file__).parent/"files/matrix/latest.jsonl.gz")
    args = parser.parse_args()
    with gzip.open(args.snapshot, "rt") as stream:
        for line in stream:
            row = json.loads(line)
            if row["type"] == ("loop_probe" if args.loop else "native_probe") and all(row[k] == getattr(args, k) for k in ("width","capacity","memory","mode")):
                if args.rom:
                    binary = link_bytes(row["code"])
                    pc = 0
                    while pc < len(binary):
                        name, operands, end = fetch(binary, pc)
                        print(pc, binary[pc:end].hex(" "), "|", name, *operands)
                        pc = end
                    break
                for pc, instruction in enumerate(row["code"]):
                    if args.encoded:
                        print(pc, encode(instruction).hex(" "), "|", *instruction)
                    else:
                        print(pc, *instruction)
                break
        else:
            parser.error("Configuration absent from this snapshot")
