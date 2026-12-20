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
