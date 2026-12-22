"""Compile straight-line Clang IR to a native limb machine with explicit bus operations."""
from collections import Counter
from itertools import product
import re
import subprocess


def frontend(source):
    ir = subprocess.check_output(["clang-19", "--target=riscv32", "-ffreestanding", "-Os",
                                  "-S", "-emit-llvm", str(source), "-o", "-"], text=True)
    body = re.search(r"^define [^\n]*@sample_sum\(\)[^{]*\{(.*?)^}", ir, re.M | re.S)
    if not body:
        raise ValueError("Missing sample_sum entry")
    return [line.strip() for line in body[1].splitlines() if line.strip()]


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
        bit = 0
        while bit < 8:
            address, start = divmod(offset * 8 + bit, bus)
            length = min(bus - start, 8 - bit)
            select(address)
            if not store or length < bus:
                emit("READ")
            done = 0
            while done < length:
                limb, pos = divmod(bit + done, width)
                size = min(width - pos, length - done)
                emit("INSERT" if store else "EXTRACT", regs[limb], pos, start + done, size)
                done += size
            if store:
                emit("WRITE")
            bit += length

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


def execute(image, width, capacity, bus, samples):
    code, count, pointer = image
    regs = [0] * count
    mask = (1 << width) - 1
    ram = [0] * ((capacity * 8 + bus - 1) // bus)
    address = carry = latch = incoming = outgoing = 0
    events = []
    for pc, (op, *args) in enumerate(code):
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
        elif op == "INC":
            regs[args[0]] = (regs[args[0]] + 1) & mask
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
            return events, ram, pc + 1
        else:
            raise ValueError(op)
    raise ValueError("Missing STOP")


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
    parser.add_argument("--snapshot", type=Path, default=Path(__file__).parent/"files/matrix/latest.jsonl.gz")
    args = parser.parse_args()
    with gzip.open(args.snapshot, "rt") as stream:
        for line in stream:
            row = json.loads(line)
            if row["type"] == "native_probe" and all(row[k] == getattr(args, k) for k in ("width","capacity","memory","mode")):
                for pc, instruction in enumerate(row["code"]):
                    print(pc, *instruction)
                break
        else:
            parser.error("Configuration absent from this snapshot")
