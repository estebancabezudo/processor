"""Architecture and design: small independent checks of the three public stages."""
import unittest
from processor import build, combine, execute, synthesize, test as evaluate

class PipelineTests(unittest.TestCase):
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
