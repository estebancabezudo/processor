"""Architecture and design
Statically lower the existing Clang intermediate program to a byte accumulator
ISA. Compiler temporaries live in separately costed external scratch RAM.
All arithmetic loops and calls are ordinary program words in external ROM.
"""
from pathlib import Path
import re
import subprocess

from control32 import compile_program, run
from discrete import estimate_parts
from hardware import execute, tool

# Numeric opcode order is shared with alba_suite.sv.
OPS = ("STOP", "LDI", "LD", "ST", "ADD", "SUB", "AND", "OR", "XOR", "CLC",
       "SEC", "ROL", "ROR", "JMP", "JZ", "JNZ", "JC", "ADDRL", "ADDRH",
       "GET", "PUT", "JLOW", "IJMP", "FAULT")
# Virtual register zero is never written. Consecutive scratch bytes are little endian.
T, U, V, H, COUNT, K = 132, 136, 140, 144, 148, 152


def link(code, entry):
    words, labels = [], {}

    def emit(op, arg=0):
        words.append((op, arg))

    def label(key):
        labels[key] = len(words)

    def literal(dst, value):
        for i in range(4):
            emit("LDI", (value >> (8*i)) & 255)
            emit("ST", dst+i)

    def copy(dst, src):
        for i in range(4):
            emit("LD", src+i)
            emit("ST", dst+i)

    def arithmetic(op, dst, left, right):
        if op in ("ADD", "SUB"):
            emit("CLC" if op == "ADD" else "SEC")
        for i in range(4):
            emit("LD", left+i)
            emit(op, right+i)
            emit("ST", dst+i)

    def shift(dst, left, clear=True):
        if clear:
            emit("CLC")
        for i in (range(4) if left else reversed(range(4))):
            emit("LD", dst+i)
            emit("ROL" if left else "ROR")
            emit("ST", dst+i)

    def nonzero(src):
        emit("LD", src)
        for i in (1, 2, 3):
            emit("OR", src+i)

    def repeat_start(n):
        emit("LDI", n)
        emit("ST", COUNT)
        label((pc,"loop"))

    def repeat_end():
        emit("SEC")
        emit("LD", COUNT)
        emit("SUB", K)
        emit("ST", COUNT)
        emit("JNZ", (pc,"loop"))

    # Real startup instructions initialize the ABI and compiler constants.
    emit("JMP","startup")
    for target in range(len(code)):
        emit("JMP",target)
    label("startup")
    literal(0,0)
    literal(4,0xffffffff)
    literal(8,1024)
    literal(16,4096)
    literal(K,1)
    emit("JMP",entry)
    for pc,(op,*args) in enumerate(code):
        label(pc)
        d=4*args[0]
        a=4*args[1] if len(args)>1 else 0
        n=args[2] if len(args)>2 else 0
        b=4*n
        if op == "LINK":
            if d:
                literal(d,pc+1)
            emit("JMP",args[1])
        elif op == "JREG":
            emit("LD",d)
            emit("JLOW")
            emit("LD",d+1)
            emit("IJMP")
        elif op == "BR":
            nonzero(d)
            emit("JNZ" if args[1] else "JZ",n)
        elif op in ("LW","SW"):
            literal(T,n)
            arithmetic("ADD",T,a,T)
            emit("LD",T+2)
            emit("OR",T+3)
            emit("JNZ","fault")
            emit("LD",T)
            emit("ADDRL")
            emit("LD",T+1)
            emit("ADDRH")
            for i in range(4):
                if op=="LW":
                    emit("GET",i)
                    if d: emit("ST",d+i)
                else:
                    emit("LD",d+i)
                    emit("PUT",i)
        elif not d:
            continue
        elif op in ("ADD","SUB","AND","OR","XOR","ADDI","ANDI","ORI","XORI"):
            if op.endswith("I"):
                literal(T,n)
                b=T
            arithmetic(op.removesuffix("I"),d,a,b)
        elif op in ("SNEZ","SEQZ","SLTU"):
            if op=="SLTU":
                arithmetic("SUB",T,a,b)
                emit("JC",(pc,"false"))
            else:
                nonzero(a)
                emit("JZ" if op=="SNEZ" else "JNZ",(pc,"false"))
            emit("LDI",1)
            emit("JMP",(pc,"save"))
            label((pc,"false"))
            emit("LDI",0)
            label((pc,"save"))
            emit("ST",d)
            emit("LDI",0)
            for i in (1,2,3): emit("ST",d+i)
        elif op in ("SLLI","SRLI","SLL","SRL"):
            if op.endswith("I"):
                emit("LDI",n & 31)
            else:
                emit("LDI",31)
                emit("AND",b)
            emit("ST",COUNT)
            copy(d,a)
            emit("LD",COUNT)
            emit("JZ",(pc,"end"))
            label((pc,"loop"))
            shift(d,op.startswith("SLL"))
            repeat_end()
            label((pc,"end"))
        elif op in ("MUL","MULH"):
            copy(T,a)
            copy(U,b)
            literal(V,0)
            literal(H,0)
            # H:V accumulates the full unsigned product by right shifting.
            repeat_start(32)
            emit("LDI",1)
            emit("AND",U)
            emit("JZ",(pc,"skip"))
            arithmetic("ADD",H,H,T)
            emit("JMP",(pc,"rotate"))
            label((pc,"skip"))
            emit("CLC")
            label((pc,"rotate"))
            shift(H,False,False)
            shift(V,False,False)
            shift(U,False)
            repeat_end()
            if op=="MULH":
                for src,other in ((a,b),(b,a)):
                    emit("LDI",128)
                    emit("AND",src+3)
                    dest=len(words)
                    emit("JZ",("sign",dest))
                    arithmetic("SUB",H,H,other)
                    label(("sign",dest))
            copy(d,H if op=="MULH" else V)
        elif op in ("DIVU","REMU"):
            copy(T,a)
            copy(U,b)
            literal(V,0)
            repeat_start(32)
            shift(T,True)
            shift(V,True,False)
            arithmetic("SUB",H,V,U)
            emit("JC",(pc,"take"))
            emit("JMP",(pc,"next"))
            label((pc,"take"))
            copy(V,H)
            emit("LDI",1)
            emit("OR",T)
            emit("ST",T)
            label((pc,"next"))
            repeat_end()
            copy(d,T if op=="DIVU" else V)
        else:
            raise ValueError(f"Unsupported intermediate operator {op}")
    label("fault")
    emit("FAULT")
    if len(words)>=65535:
        raise ValueError("Program exceeds Alba code space")
    result=[]
    for op,arg in words:
        if op in ("JMP","JZ","JNZ","JC"):
            arg=labels[arg]
        result.append(OPS.index(op)<<16 | arg)
    return result


def qualify(workloads, root, folder):
    folder.mkdir()
    rom, stores, cases, programs = [], [], [], []
    rejected = {}
    for name, spec in workloads.items():
        try:
            intermediate, entry, mode = compile_program(root/spec["source"], "mmio",
                    pin_to_ram=spec.get("pin_to_ram",False), eight_lanes=spec.get("eight_lanes",False))
            words = link(intermediate,entry)
        except (ValueError, KeyError, subprocess.CalledProcessError) as exc:
            rejected[name] = str(exc)
            continue
        for first,second,expected in spec["cases"]:
            trace=[]
            events,_=run((intermediate,entry,mode),first,second,100000,writable_registers=32,
                         ram_bytes=1024,memory_writes=trace)
            if events != [("read",4096,first),("read",4100,second),("write",4104,expected)]:
                raise ValueError(f"Reference trace failed for {name}")
            cases.append((len(rom),len(words),first,second,expected,len(stores),len(trace)))
            stores.extend((addr<<32)|value for addr,value in trace)
        rom.extend(words)
        programs.append(dict(name=name,words=words,case_count=len(spec["cases"])))
    if not cases:
        return dict(type="alba_suite",programs=[],rejected=rejected,costs={})
    for name,values,width in (("rom",rom,6),("writes",stores or [0],16)):
        (folder/f"{name}.hex").write_text("".join(f"{v:0{width}x}\n" for v in values))
    (folder/"cases").write_text("".join(" ".join(f"{v:x}" for v in row)+"\n" for row in cases))
    design=Path(__file__).with_suffix(".sv")
    compiler=tool("iverilog",root)
    cmd=[compiler,"-g2012","-DALBA_TEST",f"-DROM_WORDS={len(rom)}",f"-DCASES={len(cases)}",
         f"-DWRITE_COUNT={max(1,len(stores))}","-s","bench","-o","sim"]
    library=compiler.parent.parent/"lib/x86_64-linux-gnu/ivl"
    if library.exists(): cmd+=["-B",library]
    execute(cmd+[design],folder)
    output=execute([tool("vvp",root),"sim"],folder)
    rows=[(int(i),int(n)) for i,n in re.findall(r"^PASS (\d+) (\d+)$",output,re.M)]
    if [i for i,_ in rows]!=list(range(len(cases))):
        raise ValueError("Incomplete Alba suite")
    start=0
    for program in programs:
        end=start+program["case_count"]
        program["cycles"]=[ticks for _,ticks in rows[start:end]]
        start=end
    costs={}
    for mapping in ("generic","nor"):
        script=f'read_verilog -sv "{design}"; synth -top alba -flatten -noabc; '
        if mapping=="nor":script+=f'abc -exe "{tool("yosys-abc",root)}" -g NOR; clean; '
        stats=execute([tool("yosys",root),"-Q","-T","-p",script+"stat; write_verilog -noattr mapped.v"],folder).rsplit("=== alba ===",1)[-1]
        cells={k:int(n) for k,n in re.findall(r"^\s*(\$_\w+_)\s+(\d+)\s*$",stats,re.M)}
        if not cells:raise ValueError("Missing Alba synthesis statistics")
        costs[mapping]=dict(cells=cells,transistors=estimate_parts(cells,"mosfet",{"mosfet":0,"resistor":0})["transistors"])
        execute([tool("verilator",root),"--binary","--timing","-Wno-fatal","-j","2",
                 "--top-module","bench","-DALBA_TEST","-DALBA_NETLIST",
                 f"-DROM_WORDS={len(rom)}",f"-DCASES={len(cases)}",
                 f"-DWRITE_COUNT={max(1,len(stores))}","mapped.v",design],folder)
        mapped=execute([folder/"obj_dir"/"Vbench"],folder)
        if re.findall(r"^PASS .+$",mapped,re.M)!=re.findall(r"^PASS .+$",output,re.M):
            raise ValueError(f"Alba {mapping} netlist diverged from RTL")
    return dict(type="alba_suite",programs=programs,rejected=rejected,costs=costs)
