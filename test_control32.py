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
        report = search(DEFAULT_SOURCE.parent.parent / "c-search.json")
        rows = {r["id"]: r for r in report["candidates"]}
        self.assertEqual(len(rows), 16)
        self.assertEqual(len(report["ranking"]), 10)
        self.assertEqual(set(report["ranking"]), {key for key, row in rows.items() if row["eligible"]})
        soft = rows["w32-r11-mmio-ADD"]
        self.assertTrue(soft["eligible"])
        self.assertNotIn("MUL", soft["isa"])
        self.assertFalse(rows["w32-r8-mmio-ADD"]["eligible"])
        program, = soft["programs"]
        rng = random.Random(104)
        for _ in range(50):
            a, b = rng.getrandbits(32), rng.getrandbits(32)
            events, _ = run((program["code"], program["entry"], "mmio"), a, b,
                            step_limit=100000, isa=soft["isa"], writable_registers=11)
            self.assertEqual(events[-1], ("write", PORT + 8, pow(a, b, 1 << 32)))
