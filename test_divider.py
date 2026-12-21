"""Architecture and design
Run directed unsigned division programs through the complete generated core.
The matrix bench checks I/O and retirement. Expected values use integer arithmetic.
"""
import random
import subprocess
import tempfile
import unittest
from pathlib import Path

from hardware import core, prepare_vectors, tool


class DividerTest(unittest.TestCase):
    def test_aliasing_back_to_back_and_zero(self):
        root = Path(__file__).parent.resolve()
        compiler, runner = (tool(name, root) for name in ("iverilog", "vvp"))
        isa = ["IN", "OUT", "JREG", "ADDI", "DIVU", "REMU"]
        cpu = dict(isa=isa, writable_registers=8, io="ports", ram_bytes=256, retained=False)
        inputs = [(0,0),(0xffffffff,0),(0,1),(1,1),(1,2),(0xffffffff,1),
                  (0xffffffff,0x80000000),(0x80000000,0xffffffff),(0xffffffff,0xffffffff)]
        rng = random.Random(21)
        inputs.extend((rng.getrandbits(32),rng.getrandbits(32)) for _ in range(50))
        images,workloads,outcomes = {},{},[]
        for name,operations in (("quotient",[4]),("remainder",[5]),("both",[4,5])):
            code = [[0,4,0],[3,5,0,1],[0,5,5]] + [[op,4,4,5] for op in operations]
            code.extend([[3,6,0,2],[1,4,6],[2,1]])
            images[name] = dict(code=code,entry=0,io="ports")
            cases = []
            for a,b in inputs:
                value = a
                for op in operations:
                    if op == 4:
                        value = value//b if b else 0xffffffff
                    else:
                        value = value%b if b else value
                cases.append((a,b,value))
            workloads[name] = dict(cases=cases)
            outcomes.append(dict(program=name,workload=name,cases=[dict(steps=len(code))]*len(cases)))
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            rom,writes,cases = prepare_vectors(cpu,outcomes,images,workloads,folder)
            for divider in ("combinational","iterative32"):
                build = folder/divider
                build.mkdir()
                (build/"core.sv").write_text(core(cpu,32,True,divider))
                cmd = [compiler]
                local = compiler.parent.parent/"lib/x86_64-linux-gnu/ivl"
                if local.exists():
                    cmd.extend(["-B",local])
                cmd.extend(["-g2012","-s","bench",f"-DROM_SIZE={rom}",f"-DWRITE_SIZE={writes}",
                            f"-DCASES={cases}","-DRAM_WORDS=64","-DPORTS=1","-o","sim","core.sv",root/"hardware_tb.sv"])
                subprocess.run(cmd,cwd=build,capture_output=True,check=True,timeout=30)
                result = subprocess.check_output([runner,"sim"],cwd=build,text=True,timeout=30)
                actual = [int(line.split()[1]) for line in result.splitlines() if line.startswith("CYCLES ")]
                expected = []
                for image in images.values():
                    instructions = image["code"]
                    extra = 31*sum(w[0] in (4,5) for w in instructions) if divider=="iterative32" else 0
                    expected.extend([len(instructions)+extra]*len(inputs))
                self.assertEqual(actual,expected)
