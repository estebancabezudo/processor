"""Architecture and design: small independent checks of the three public stages."""
import unittest
from processor import build, check_payload, combine, execute, synthesize, test as evaluate

class PipelineTests(unittest.TestCase):
    def test_native_width_range(self):
        grid = dict(word_bits={"first":4, "last":64}, registers=[1], instruction_counts=[2],
                    operations=[6], candidate_limit=61)
        machines = list(map(build,combine(grid)))
        self.assertEqual([m["word_bits"] for m in machines], list(range(4,65)))
        for cpu in machines:
            high = 1 << (cpu["word_bits"]-1)
            self.assertEqual(execute(cpu, [(1,0,0,1),(0,0,4,0)], 3*high, 1), high|1)
        with self.assertRaises(ValueError):
            list(combine(dict(grid, word_bits={"first":9,"last":4})))

    def test_fixed_payload_retains_bits_above_native_register(self):
        cpu = build(dict(word_bits=5, registers=1, operations=[6]))
        programs = {6: [(1,0,0,1),(0,0,4,0)]}
        self.assertEqual(check_payload(cpu, programs, 32, [(0x80000000, 31)]), 14)
        self.assertEqual(check_payload(cpu, programs, 5, [(31, 16)]), 2)

    def test_byte_bus_and_five_bit_memory(self):
        from addressing import experiments
        config = {"address_formation":["dedicated","multiword"],"memory_word":["byte","native"]}
        rows = list(experiments([5,8],[256],config))
        self.assertEqual(len(rows),8)
        by = {(r["native_bits"],r["formation"],r["memory_word"]):r for r in rows}
        narrow = by[5,"multiword","byte"]
        self.assertEqual(narrow["general_registers"],2)
        self.assertEqual(narrow["scan"]["reads"],256)
        self.assertGreater(narrow["scan"]["address_commands"],by[5,"dedicated","byte"]["scan"]["address_commands"])
        native = by[5,"dedicated","native"]
        self.assertEqual(native["packed_scan"]["accesses"],409)
        self.assertEqual(native["packed_scan"]["reads"],409)
        self.assertGreater(narrow["packed_scan"]["reads"],409)
        self.assertEqual(native["physical_words"],410)
        self.assertEqual(native["padding_bits"],2)
        self.assertGreater(native["scan"]["reads"],256)
        self.assertEqual(by[8,"dedicated","byte"]["scatter"],by[8,"dedicated","native"]["scatter"])

    def test_combinations(self):
        grid = dict(word_bits=[8,16], registers=[0,1], instruction_counts=[1,3],
                    operations=[6,7,8], candidate_limit=16)
        configs=list(combine(grid))
        self.assertEqual(len(configs),16)
        self.assertEqual(len({build(c)['id'] for c in configs}),16)
        with self.assertRaises(ValueError):
            list(combine(dict(grid,candidate_limit=15)))

    def test_semantics(self):
        cpu=build(dict(word_bits=8,registers=1,operations=[6,8]))
        programs,limited=synthesize(cpu,{6,8,14},5,128)
        self.assertFalse(limited)
        self.assertEqual([len(programs[k]) for k in (6,8,14)],[2,2,4])
        for a in range(16):
            for b in range(16):
                self.assertEqual(execute(cpu,programs[14],a,b),a|b)

    def test_no_registers_and_no_solution(self):
        cpu=build(dict(word_bits=4,registers=0,operations=[7]))
        suite=dict(name='basic',targets={'A':10,'NAND':7},max_operations=4,
                   state_budget=8,examples=[[2,3]])
        row=evaluate([cpu],suite)['cases'][0]
        self.assertEqual(row['best_tasks_solved'],1)
        self.assertFalse(row['ranking'][0]['eligible'])

    def test_budget(self):
        cpu=build(dict(word_bits=4,registers=2,operations=[7]))
        programs,limited=synthesize(cpu,{6},8,1)
        self.assertTrue(limited)
        self.assertFalse(programs)
