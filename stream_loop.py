"""Architecture and design
Lower two-pass counted C stream loops from Clang's typed syntax tree. Specialize
the sequential byte access by alignment while keeping the trip count in native
registers. Both probes share the memory-field layout and instruction executor.
"""
from collections import Counter
from itertools import product
import json
from math import gcd
import re
import subprocess

from native_probe import byte_fields, decode, encode, execute, link_bytes


def children(node):
    return node.get("inner", [])


def strip_cast(node):
    while node["kind"] == "ImplicitCastExpr":
        node, = children(node)
    return node


def reference(node):
    value = strip_cast(node)
    if value["kind"] != "DeclRefExpr":
        raise ValueError("Expected a declared variable or peripheral operation")
    return value["referencedDecl"]["id"]


def literal(node):
    value = strip_cast(node)
    if value["kind"] != "IntegerLiteral":
        raise ValueError("Expected integer initializer")
    return int(value["value"])


def frontend(source):
    tree = json.loads(subprocess.check_output(
        ["clang-19", "--target=riscv32", "-ffreestanding", "-Xclang", "-ast-dump=json",
         "-fsyntax-only", str(source)], text=True))
    functions = {n["name"]: n for n in children(tree) if n["kind"] == "FunctionDecl"}
    operations = []
    array = None
    sizes = {}

    def check_call(node, name):
        if node["kind"] != "CallExpr" or reference(children(node)[0]) != functions[name]["id"]:
            raise ValueError(f"Expected peripheral call to {name}")

    for statement in children(children(functions["sample_sum"])[-1]):
        kind = statement["kind"]
        if kind == "DeclStmt":
            decl, = children(statement)
            type_name = decl["type"]["qualType"]
            match = re.fullmatch(r"volatile uint8_t\[(\d+)\]", type_name)
            if match and array is None:
                array = decl["id"]
                operations.append(("buffer", int(match[1])))
                continue
            bits = {"uint8_t": 8, "uint16_t": 16}[type_name]
            init, = children(decl)
            sizes[decl["id"]] = bits
            if init["kind"] == "CallExpr" and bits == 8:
                check_call(init, "input_sample")
                operations.append(("input", decl["id"]))
            else:
                operations.append(("constant", decl["id"], bits, literal(init)))
        elif kind == "ForStmt":
            init, condition_var, test, inc, body = children(statement)
            var, = children(init)
            lhs, rhs = children(test)
            limit = reference(rhs)
            if (condition_var or var["type"]["qualType"] != "uint8_t" or literal(children(var)[0]) != 0
                    or test.get("opcode") != "<" or reference(lhs) != var["id"] or sizes[limit] != 8
                    or inc.get("opcode") != "++" or reference(children(inc)[0]) != var["id"]):
                raise ValueError("Unsupported loop induction or bound")
            lhs, rhs = children(body)
            if body.get("opcode") == "=":
                check_call(rhs, "input_sample")
                subscript, action = lhs, ("store", limit)
            elif body.get("opcode") == "+=" and sizes[reference(lhs)] == 16:
                subscript, action = strip_cast(rhs), ("sum", limit, reference(lhs))
            else:
                raise ValueError("Unsupported loop body")
            if (subscript["kind"] != "ArraySubscriptExpr" or reference(children(subscript)[0]) != array
                    or reference(children(subscript)[1]) != var["id"]):
                raise ValueError("Expected sequential byte access")
            operations.append(action)
        elif kind == "CallExpr":
            check_call(statement, "output_sum")
            value = reference(children(statement)[1])
            if sizes[value] != 16:
                raise ValueError("Expected a 16-bit output")
            operations.append(("output", value))
        else:
            raise ValueError(f"Unsupported stream statement: {kind}")
    return operations


def compile_image(operations, width, capacity, bus, mode):
    locations = (capacity * 8 + bus - 1) // bus
    parts = max(1, ((locations - 1).bit_length() + width - 1) // width)
    pointer = parts if mode == "multiword" else 0
    count = pointer
    code = []
    values = {}
    labels = {}

    def allocate(bits):
        nonlocal count
        start = count
        count += (bits + width - 1) // width
        return range(start, count)

    def emit(*op):
        code.append(op)

    def initialize(regs, value):
        for i, reg in enumerate(regs):
            emit("LI", reg, (value >> (i*width)) & ((1 << width)-1))

    def input_byte(regs):
        emit("IN")
        for i, reg in enumerate(regs):
            emit("GET", reg, i*width, min(width, 8-i*width))

    def increment(regs):
        for i, reg in enumerate(regs):
            emit("INCC" if i else "INC", reg)

    def advance():
        if pointer:
            increment(range(parts))
        else:
            emit("AINC")

    def loop(store, limit, accumulator, serial):
        for i in range(parts):
            emit("LI" if pointer else "ASET", i, 0)
        initialize(index, 0)
        period = bus // gcd(bus, 8)
        phases = [f"{serial}.phase.{i}" for i in range(period)]
        end = f"{serial}.end"

        def branch_if_remaining(target):
            # Starting at zero and incrementing by one reaches every byte-sized limit.
            for a, b in zip(index, limit, strict=True):
                emit("BNE", a, b, target)
            emit("JMP", end)

        branch_if_remaining(phases[0])
        for phase, label in enumerate(phases):
            labels[label] = len(code)
            if store:
                input_byte(sample)
            else:
                initialize(sample, 0)
            current = phase*8 // bus
            for address, length, fields in byte_fields(phase, width, bus):
                if address != current:
                    advance()
                    current = address
                if not store or length < bus:
                    emit("READ")
                for limb, pos, start, size in fields:
                    emit("INSERT" if store else "EXTRACT", sample[limb], pos, start, size)
                if store:
                    emit("WRITE")
            if not store:
                for i, reg in enumerate(accumulator):
                    emit("ADC" if i else "ADD", reg, reg, sample[i] if i < len(sample) else zero)
                if 16 % width:
                    emit("AND", accumulator[-1], (1 << (16 % width))-1)
            if (phase+1)*8 // bus != current:
                advance()
            increment(index)
            branch_if_remaining(phases[(phase+1) % period])
        labels[end] = len(code)

    index, sample = allocate(8), allocate(8)
    zero, = allocate(1)
    initialize([zero], 0)
    for serial, (op, *args) in enumerate(operations):
        if op == "buffer":
            if not 255 <= args[0] <= capacity:
                raise ValueError("RAM must hold the entire runtime-indexed C array")
        elif op == "input":
            values[args[0]] = allocate(8)
            input_byte(values[args[0]])
        elif op == "constant":
            key, bits, value = args
            values[key] = allocate(bits)
            initialize(values[key], value % (1 << bits))
        elif op in ("store", "sum"):
            loop(op == "store", values[args[0]], values[args[1]] if op == "sum" else (), serial)
        elif op == "output":
            for i, reg in enumerate(values[args[0]]):
                emit("PUT", reg, i*width, min(width, 16-i*width))
            emit("OUT")
        else:
            raise ValueError(op)
    emit("STOP")
    return [(*op[:-1], labels[op[-1]]) if op[0] in ("JMP", "BNE") else op for op in code], count, pointer


def experiments(source, widths, capacities, options):
    ops = frontend(source)
    for width, capacity, memory, mode in product(widths, capacities, options["memory_word"],
                                                 options["address_formation"]):
        bus = 8 if memory == "byte" else width
        image = compile_image(ops, width, capacity, bus, mode)
        binary = b"".join(map(encode, image[0]))
        decoded = decode(binary)
        if decoded != image[0]:
            raise ValueError("Native program did not survive encoding")
        image = decoded, image[1], image[2]
        rom = link_bytes(decoded)
        cases = []
        for length in (0, 1, 16, 31, 32, 99, 100, 101, 255):
            samples = [(i*13 + i//7) % 32 for i in range(length)]
            stream = [length, *samples]
            counts = Counter()
            events, ram, steps = execute(image, width, capacity, bus, stream, counts=counts)
            packed = sum(word << (i*bus) for i, word in enumerate(ram))
            if (packed != int.from_bytes(bytes(samples), "little")
                    or events != [("read", v) for v in stream] + [("write", sum(samples))]):
                raise ValueError(f"Loop probe mismatch: {width}, {memory}, {mode}, {length}")
            transfers = Counter()
            actual = execute((rom, image[1], image[2]), width, capacity, bus, stream, counts=transfers)
            reads = transfers.pop("rom_reads")
            if actual != (events, ram, steps) or transfers != counts:
                raise ValueError("Byte-addressed execution diverged from the instruction-index oracle")
            cases.append(dict(rom_reads=reads, total_cycles=reads+steps, length=length, output=events[-1][1], steps=steps, reads=counts["READ"],
                              writes=counts["WRITE"]))
        yield dict(type="loop_probe", width=width, capacity=capacity, bus=bus, memory=memory,
                   mode=mode, rom_bytes=len(rom), encoded_bytes=len(binary), registers=image[1], pointer=image[2], code=image[0], cases=cases)
