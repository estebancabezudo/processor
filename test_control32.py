"""Architecture and design
Check each compiled image against modular arithmetic and the device contract.
"""
import random
import unittest

from control32 import DEFAULT_SOURCE, MASK, PORT, compile_program, run


class PeripheralProgramTest(unittest.TestCase):
    def test_compiled_programs(self):
        rng = random.Random(103)
        cases = [(3, 5), (0, 0), (0, 5), (2, 32), (MASK, MASK)]
        cases.extend((rng.getrandbits(32), rng.getrandbits(32)) for _ in range(1000))
        for mode in ("mmio", "ports"):
            image = compile_program(DEFAULT_SOURCE, mode)
            addresses = (PORT, PORT + 4, PORT + 8) if mode == "mmio" else (0, 1, 2)
            for base, exponent in cases:
                with self.subTest(mode=mode, base=base, exponent=exponent):
                    events, steps = run(image, base, exponent)
                    self.assertEqual(events, [
                        ("read", addresses[0], base),
                        ("read", addresses[1], exponent),
                        ("write", addresses[2], pow(base, exponent, 1 << 32)),
                    ])
                    self.assertGreater(steps, 0)


class GeneratedProcessorTest(unittest.TestCase):
    def test_grid_and_software_multiply(self):
        from c_search import search
        report = search(DEFAULT_SOURCE.parent.parent / "c-search-power.json")
        rows = {r["id"]: r for r in report["candidates"]}
        self.assertEqual(len(rows), 16)
        self.assertEqual(len(report["ranking"]), 10)
        self.assertEqual(set(report["ranking"]), {key for key, row in rows.items() if row["eligible"]})
        by_design = {r["design_key"]: r for r in rows.values()}
        soft = by_design["w32-r11-mmio-ADD"]
        self.assertTrue(soft["eligible"])
        self.assertNotIn("MUL", soft["isa"])
        self.assertFalse(by_design["w32-r8-mmio-ADD"]["eligible"])
        program, = soft["programs"]
        rng = random.Random(104)
        for _ in range(50):
            a, b = rng.getrandbits(32), rng.getrandbits(32)
            events, _ = run((program["code"], program["entry"], "mmio"), a, b,
                            step_limit=100000, isa=soft["isa"], writable_registers=11)
            self.assertEqual(events[-1], ("write", PORT + 8, pow(a, b, 1 << 32)))


class ExpandedSearchTest(unittest.TestCase):
    def test_operator_coverage_and_mandatory_numeric_gate(self):
        from c_search import search
        from hardwired import decoder

        report = search(DEFAULT_SOURCE.parent.parent / "c-search.json")
        rows = report["candidates"]
        self.assertEqual(len(rows), 384)
        self.assertEqual(len(report["ranking"]), 4)
        self.assertEqual(len({row["id"] for row in rows}), len(rows))
        for row in rows:
            prefix = f"{row['word_bits']}b-{row['writable_registers']}r-{len(row['isa'])}i-"
            self.assertTrue(row["id"].startswith(prefix))
            self.assertRegex(row["id"][len(prefix):], r"^[A-Z][a-z]+(?:-[A-Z][a-z]+)*$")
            self.assertIn("always_comb", decoder(row))
            for sample in row["measurements"]:
                self.assertEqual(sample["cycles"]["single_cycle"], sum(sample["instructions"].values()))
        self.assertTrue(any("examples/operators.c" in row["passed_workloads"] for row in rows))
        for name, ranked in report["rankings"].items():
            self.assertEqual(set(ranked), {r["id"] for r in rows if r["eligible"]})
            self.assertTrue(all(len(r["passed_workloads"]) == 3 for r in rows if r["id"] in ranked))
        self.assertTrue(all("reason" in r for r in rows if not r["eligible"]))

    def test_latency_reverses_ranking(self):
        import json
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from c_search import search

        grid = json.loads((DEFAULT_SOURCE.parent.parent / "c-search-power.json").read_text())
        grid.update(writable_registers=[11], io=["mmio"], primary_clock_model="slow",
                    clock_models={"short": {}, "slow": {"MUL": 33, "LW": 2, "SW": 2, "io_wait": 2}})
        grid["workloads"][0]["source"] = str(DEFAULT_SOURCE)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "grid.json"
            path.write_text(json.dumps(grid))
            report = search(path)
        rows = {r["id"]: r for r in report["candidates"]}
        self.assertIn("MUL", rows[report["rankings"]["short"][0]]["isa"])
        self.assertNotIn("MUL", rows[report["ranking"][0]]["isa"])
        by_design = {r["design_key"]: r for r in rows.values()}
        soft = by_design["w32-r11-mmio-ADD"]
        native = by_design["w32-r11-mmio-MUL"]
        self.assertEqual((native["cycles"]["slow"], soft["cycles"]["slow"]), (1474, 1452))

    def test_numeric_runtime_against_native_c(self):
        import ctypes
        import json
        import subprocess
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from c_search import generate, lower

        source = DEFAULT_SOURCE.with_name("numeric.c")
        grid = json.loads((source.parent.parent / "c-search.json").read_text())
        rng = random.Random(109)
        cases = [(rng.getrandbits(32), rng.getrandbits(32)) for _ in range(64)]
        cases += [(32768, 0), (32767, 65535), (65535, 0), (255, 15)]
        with TemporaryDirectory() as directory:
            library = Path(directory) / "oracle.so"
            subprocess.run(["clang-19", "-O2", "-shared", "-fPIC", str(source),
                            "-o", str(library)], check=True)
            oracle = ctypes.CDLL(str(library)).power_device
            oracle.argtypes = [ctypes.POINTER(ctypes.c_uint32)]
            oracle.restype = None
            for mode in grid["io"]:
                ir = compile_program(source, mode)
                addresses = [PORT, PORT + 4, PORT + 8] if mode == "mmio" else [0, 1, 2]
                candidates = [cpu for cpu in generate(grid) if cpu["writable_registers"] == 32
                              and cpu["io"] == mode
                              and {"ADD", "DIVU", "REMU", "MULH"}.issubset(cpu["isa"])]
                for cpu in candidates:
                    image = lower(ir, cpu)
                    for a, b in cases:
                        port = (ctypes.c_uint32 * 3)(a, b, 0)
                        oracle(port)
                        events, _ = run(image, a, b, isa=cpu["isa"], writable_registers=32,
                                        step_limit=100000)
                        self.assertEqual(events, [("read", addresses[0], a),
                                                  ("read", addresses[1], b),
                                                  ("write", addresses[2], port[2])])


class MemoryArithmeticTest(unittest.TestCase):
    def test_paired_experiment(self):
        from c_search import memory_grid, search

        path = DEFAULT_SOURCE.parent.parent / "c-search.json"
        report = search(path, memory_grid(path))
        register, memory = report["candidates"]
        self.assertEqual(len(report["ranking"]), 2)
        free, pinned = memory["measurements"][-2:]
        baseline = register["measurements"][-1]
        self.assertEqual(free["ram_accesses"], {"reads": 10, "writes": 10})
        self.assertEqual(pinned["ram_accesses"], {"reads": 186, "writes": 186})
        self.assertEqual(pinned["ram_accesses"], baseline["ram_accesses"])
        self.assertEqual(pinned["instructions"]["ADDM"], 171)
        self.assertEqual(free, register["measurements"][-2])
        self.assertEqual(baseline["cycles"]["sequential"] - pinned["cycles"]["sequential"], 171)

    def test_fusion_guards(self):
        from c_search import memory_additions

        code = [("LW", 6, 2, 12), ("ADD", 6, 6, 4), ("SW", 6, 2, 12), ("SLLI", 6, 4, 1)]
        self.assertTrue(memory_additions(code, 0))
        self.assertFalse(memory_additions(code, 1))
        self.assertFalse(memory_additions(code + [("BR", 4, 1, 2)], 0))
        self.assertFalse(memory_additions(code[:3] + [("SLLI", 6, 6, 1)], 0))
        self.assertFalse(memory_additions([("LW", 6, 4, 12)] + code[1:], 0))


class BoundOperandTest(unittest.TestCase):
    def test_aliases_rebinding_and_visibility(self):
        from collections import Counter
        from bound_words import BoundWords

        for retain in (False, True):
            ram = [0] * 256
            bank = BoundWords(ram, retain, Counter())
            for slot in range(8):
                bank.execute("MBIND", slot, slot * 4)
                bank.execute("MPUT", slot, slot + 10)
            bank.execute("MBIND", 7, 0)
            self.assertEqual(ram[7], 17)
            bank.execute("MADD", 7, MASK)
            self.assertEqual(bank.execute("MGET", 0, 0), 9)
            self.assertEqual(bank.read(0), 9)
            bank.execute("MFLUSH", 0, 0)
            self.assertEqual(ram[0], 9)
            bank.execute("MPUT", 7, 123)
            bank.write(0, 5)
            self.assertEqual(bank.execute("MGET", 7, 0), 5)
            for invalid in (1, 1024, PORT):
                with self.assertRaises(ValueError):
                    bank.execute("MBIND", 0, invalid)
            self.assertEqual(bank.execute("MGET", 0, 0), 5)

    def test_bound_workloads_and_register_budget(self):
        from bound_words import experiment

        rows = experiment(DEFAULT_SOURCE.parent.parent / "c-search.json")["candidates"]
        self.assertEqual(len({r["id"] for r in rows}), 7)
        self.assertEqual(sum(r["qualified"] for r in rows), 6)
        by_mode = {r["strategy"]: r for r in rows if r["writable_registers"] == 32}
        cached = by_mode["retained"]["programs"][-1]["cases"][2]
        direct = by_mode["address"]["programs"][-1]["cases"][2]
        self.assertEqual(cached["opcodes"]["MBIND"], 8)
        self.assertEqual(cached["opcodes"]["MFLUSH"], 8)
        self.assertEqual(cached["opcodes"]["MADD"], 800)
        self.assertEqual(cached["ram"], {"reads": 18, "writes": 18})
        self.assertEqual(direct["ram"], {"reads": 810, "writes": 810})
        self.assertEqual(cached["result"], direct["result"])
        self.assertEqual(rows[-1]["failures"][0]["source"], "examples/numeric.c")
