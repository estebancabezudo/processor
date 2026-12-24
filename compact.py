"""Architecture and design
Lower the supported counted-loop C frontend into executable byte instructions.
The scratch page holds C scalars and the indexed page holds volatile array bytes.
Each qualified configuration runs the same ROM against an independent RTL oracle.
"""
from itertools import product
from pathlib import Path
import re

from hardware import execute, tool
from stream_loop import frontend

ISA = ("STOP", "IN", "SAVE_LOW", "OUT", "LDI", "LOAD", "STORE", "LOAD_X", "STORE_X",
       "SET_X", "GET_X", "CLC", "ADC", "ADCI", "XOR", "JZ", "JNZ", "INC_X")
ARGUMENT = {"LDI", "LOAD", "STORE", "ADC", "ADCI", "XOR", "JZ", "JNZ"}


def compile_rom(operations, index_increment):
    image = bytearray()
    variables = {}
    used = 0
    def emit(name, operand=None):
        image.append(ISA.index(name))
        if name in ARGUMENT:
            image.append(operand)
    for op, *args in operations:
        if op == "buffer":
            if args != [255]:
                raise ValueError("Compact buffered stream requires a 255-byte array")
        elif op in ("constant", "input"):
            width = args[1] if op == "constant" else 8
            variables[args[0]] = used
            for i in range(width//8):
                if op == "constant":
                    emit("LDI", (args[2] >> (8*i)) & 255)
                else:
                    emit("IN")
                emit("STORE", used)
                used += 1
        elif op in ("sum", "store"):
            limit = variables[args[0]]
            emit("LDI", 0)
            emit("SET_X")
            emit("LOAD", limit)
            emit("JZ", 0)
            patch = len(image)-1
            start = len(image)
            if op == "store":
                emit("IN")
                emit("STORE_X")
            else:
                dest = variables[args[1]]
                emit("LOAD_X")
                emit("CLC")
                emit("ADC", dest)
                emit("STORE", dest)
                emit("LDI", 0)
                emit("ADC", dest+1)
                emit("STORE", dest+1)
            if index_increment:
                emit("INC_X")
            else:
                emit("GET_X")
                emit("CLC")
                emit("ADCI", 1)
                emit("SET_X")
            emit("GET_X")
            emit("XOR", limit)
            emit("JNZ", start)
            image[patch] = len(image)
        elif op == "output":
            source = variables[args[0]]
            emit("LOAD", source)
            emit("SAVE_LOW")
            emit("LOAD", source+1)
            emit("OUT")
        else:
            raise ValueError(f"Unsupported compact C operation: {op}")
    emit("STOP")
    if len(image)>256 or used>256:
        raise ValueError("Compact address space exceeded")
    return image, used


def listing(image):
    pc = 0
    while pc < len(image):
        name = ISA[image[pc]]
        size = 2 if name in ARGUMENT else 1
        yield f"{pc:02x}  {image[pc:pc+size].hex(' '):5}  {name}" + (f" {image[pc+1]}" if size==2 else "")
        pc += size


def rom_words(image, bus_bits):
    if bus_bits == 8:
        return list(image)
    pcs = []
    pc = 0
    while pc < len(image):
        pcs.append(pc)
        pc += 2 if ISA[image[pc]] in ARGUMENT else 1
    addresses = {pc:index for index,pc in enumerate(pcs)}
    words = []
    for pc in pcs:
        op = ISA[image[pc]]
        arg = image[pc+1] if op in ARGUMENT else 0
        if op in ("JZ", "JNZ"):
            arg = addresses[arg]
        words.append((arg << 8) | image[pc])
    return words


def trials(config, source, scratch, root):
    from discrete import estimate_parts
    operations = frontend(source)
    widths, increments = config["adder_bits"], config["index_increment"]
    if not widths or len(set(widths))!=len(widths) or set(widths)-{1,2,4,8}:
        raise ValueError("Select distinct compact adder widths from 1, 2, 4 and 8")
    if not increments or any(type(x)!=bool for x in increments) or len(set(increments))!=len(increments):
        raise ValueError("Select distinct Boolean index_increment options")
    design = Path(__file__).with_name("compact.sv")
    compiler = tool("iverilog",root)
    library = compiler.parent.parent/"lib/x86_64-linux-gnu/ivl"
    buses = config["program_bus_bits"]
    if not buses or len(set(buses))!=len(buses) or set(buses)-{8,16}:
        raise ValueError("Select distinct program bus widths from 8 and 16")
    for width, feature, bus in product(widths,increments,buses):
        image, scratch_bytes = compile_rom(operations,feature)
        words = rom_words(image,bus)
        pc_bits = max(1,(len(words)-1).bit_length())
        folder = scratch/f"compact-{width}-{int(feature)}-{bus}"
        folder.mkdir()
        (folder/"rom.hex").write_text("".join(f"{word:0{bus//4}x}\n" for word in words))
        cmd = [compiler,"-g2012","-DCOMPACT_TEST","-s","bench",f"-Pbench.W={width}",f"-Pbench.F={int(feature)}",
               f"-Pbench.SIZE={len(words)}",f"-Pbench.B={bus}",f"-Pbench.P={pc_bits}","-o","sim"]
        if library.exists():
            cmd.extend(["-B",library])
        execute(cmd+[design],folder)
        log = execute([tool("vvp",root),"sim"],folder)
        cases = [dict(length=int(n),ticks=int(t),ram_reads=int(rd),ram_writes=int(wr),output=int(out))
                 for n,t,rd,wr,out in re.findall(r"^PASS (\d+) (\d+) (\d+) (\d+) (\d+)$",log,re.M)]
        if [c["length"] for c in cases] != [0,1,16,31,32,99,100,101,255]:
            raise RuntimeError("Incomplete compact RTL qualification")
        for mapping in config["logic_mappings"]:
            synthesis = f'read_verilog -sv "{design}"; chparam -set W {width} -set F {int(feature)} -set B {bus} -set P {pc_bits} compact; synth -top compact -flatten -noabc; '
            if mapping == "nor":
                synthesis += f'abc -exe "{tool("yosys-abc",root)}" -g NOR; clean; '
            elif mapping != "generic":
                raise ValueError(f"Unknown logic mapping {mapping}")
            log = execute([tool("yosys",root),"-Q","-T","-p",synthesis+"stat; write_verilog -noattr mapped.v"],folder)
            stats = log.rsplit("=== compact ===",1)[-1]
            cells = {k:int(n) for k,n in re.findall(r"^\s*(\$_\w+_)\s+(\d+)\s*$",stats,re.M)}
            if not cells:
                raise ValueError("Missing compact synthesis statistics")
            execute(cmd+["-DCOMPACT_NETLIST",folder/"mapped.v",design],folder)
            mapped_log = execute([tool("vvp",root),"sim"],folder)
            if re.findall(r"^PASS .+$",mapped_log,re.M) != [
                    f"PASS {c['length']} {c['ticks']} {c['ram_reads']} {c['ram_writes']} {c['output']}" for c in cases]:
                raise ValueError("Compact gate-level execution diverged")
            parts = estimate_parts(cells,"mosfet",{"mosfet":0,"resistor":0})
            yield dict(type="compact", adder_bits=width, index_increment=feature, mapping=mapping, program_bus_bits=bus,
                       pc_bits=pc_bits, rom_words=words, rom=image.hex(), scratch_bytes=scratch_bytes, cases=cases, cells=cells,
                       transistors=parts["transistors"], budgets=config["transistor_budgets"])
