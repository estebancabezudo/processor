"""Architecture and design
Exercise cross-product completeness and independent execution after failures.
"""
from collections import Counter
import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import matrix


class MatrixTests(unittest.TestCase):
    def test_full_cartesian_product(self):
        rows, workloads, profiles = matrix.plan(matrix.ROOT)
        self.assertEqual(len(rows), 4352)
        self.assertEqual(len({r["key"] for r in rows}), len(rows))
        self.assertEqual({r["ram_bytes"] for r in rows}, {256, 1024})
        self.assertEqual({r["strategy"] for r in rows}, {"register","direct","address","retained"})
        self.assertEqual(len(workloads), 7)
        self.assertIn("slow_ram", profiles)

    def test_failed_compile_and_case_do_not_hide_later_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"matrix.json").write_text(json.dumps(dict(ram_bytes=[16],addressing={
                "address_formation":["dedicated","multiword"], "memory_word":["byte","native"]})))
            (root/"parameters.json").write_text((matrix.ROOT/"parameters.json").read_text())
            (root/"suite.json").write_text((matrix.ROOT/"suite.json").read_text())
            cpu = dict(id="test", key="test", isa=("LINK",), io="mmio", retained=False,
                       strategy="register", writable_registers=8, ram_bytes=256)
            workloads = {"first": dict(source="first.c", cases=[[1,2,3]]),
                         "later": dict(source="later.c", cases=[[1,2,99],[1,2,3],[2,3,5]])}
            def compile_one(source, *args, **kwargs):
                if source.name == "first.c":
                    raise ValueError("unsupported operation")
                return [], 0, "mmio"

            def execute(image, a, b, *args, **kwargs):
                if b == 3:
                    raise ValueError("bad address")
                return [("read",matrix.PORT,a),("read",matrix.PORT+4,b),("write",matrix.PORT+8,a+b)], 3

            output = root/"files/latest.gz"
            with patch.object(matrix,"plan",return_value=([cpu],workloads,{"single":{}})), \
                 patch.object(matrix,"boolean_workloads"), patch.object(matrix,"compile_program",side_effect=compile_one), \
                 patch.object(matrix,"lower",side_effect=lambda ir,cpu:ir), patch.object(matrix,"run",side_effect=execute):
                matrix.sweep(root,output)
            with gzip.open(output,"rt") as stream:
                records = [json.loads(line) for line in stream]
            row = next(r for r in records if r["type"]=="candidate")
            self.assertFalse(row["eligible"])
            self.assertEqual(row["outcomes"][0]["status"], "compile_rejected")
            self.assertEqual([c["ok"] for c in row["outcomes"][1]["cases"]], [False,True,False])
            self.assertEqual(records[-1]["counts"]["executed_cases"], 3)
            self.assertEqual(records[-1]["rankings"]["single"], [])

    def test_only_unsupported_c_width_still_reports_native_results(self):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("matrix.json","suite.json","c-search.json","c-search-power.json"):
                shutil.copy(matrix.ROOT/name, root/name)
            shutil.copytree(matrix.ROOT/"benchmarks", root/"benchmarks")
            params = matrix.load(matrix.ROOT/"parameters.json")
            (root/"parameters.json").write_text(json.dumps(dict(params, word_bits=[5])))
            matrix.sweep(root,root/"files/run.gz")
            self.assertIn("| 5 | 42 |", (root/"docs/RESULTS.md").read_text())
            self.assertIn("requires 32-bit words", (root/"docs/RESULTS.md").read_text())

    def test_edit_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            before = matrix.fingerprint(root)
            (root/"cases.json").write_text("{}")
            self.assertNotEqual(before,matrix.fingerprint(root))
            before = matrix.fingerprint(root)
            (root/"files").mkdir()
            (root/"files/output.json").write_text("{}")
            self.assertEqual(before,matrix.fingerprint(root))

class NativeProbeTests(unittest.TestCase):
    def test_compiler_rejects_unknown_ir(self):
        with self.assertRaisesRegex(ValueError, "Unsupported native IR"):
            matrix.native_probe.compile_image(["%1 = mul i16 %2, %3"], 5, 256, 8, "dedicated")

    def test_high_inputs_and_neighbor_preservation(self):
        probe = matrix.native_probe
        lines = probe.frontend(matrix.ROOT/"benchmarks/sample_sum.c")
        samples = [(255-i) for i in range(100)]
        for width in (4, 5, 8, 37, 64):
            for bus in {width, 8}:
                for mode in ("dedicated", "multiword"):
                    image = probe.compile_image(lines, width, 256, bus, mode)
                    events, ram, steps = probe.execute(image, width, 256, bus, samples)
                    self.assertEqual(events, [("read", x) for x in samples] + [("write", sum(samples))])
                    self.assertEqual(sum(x << (bus*i) for i,x in enumerate(ram)), int.from_bytes(bytes(samples),"little"))
                    self.assertEqual(steps, len(image[0]))

    def test_runtime_control_and_c_semantics(self):
        import shutil
        from collections import Counter
        import stream_loop
        source = matrix.ROOT/"benchmarks/stream_loop.c"
        with tempfile.TemporaryDirectory() as tmp:
            variant = Path(tmp)/source.name
            shutil.copy(source, variant)
            variant.write_text(variant.read_text().replace("total = 0", "total = 65530"))
            ops = stream_loop.frontend(variant)
        for width, bus, mode in ((4, 4, "multiword"), (5, 8, "dedicated"), (37, 37, "multiword")):
            image = stream_loop.compile_image(ops, width, 256, bus, mode)
            self.assertTrue(any(op[0] == "BNE" and op[-1] < pc for pc, op in enumerate(image[0])))
            for length in (0, 1, 100, 255):
                counts = Counter()
                events, ram, steps = matrix.native_probe.execute(image, width, 256, bus, [length]+[255]*length, counts=counts)
                self.assertEqual(events, [("read", length)]+[("read", 255)]*length+[("write", (65530+255*length) % 65536)])
                self.assertEqual(sum(w << (bus*i) for i,w in enumerate(ram)), (1 << (8*length))-1)
                self.assertEqual(steps, sum(counts.values()))
                if length == 100:
                    self.assertGreater(steps, len(image[0]))

    def test_native_branch_budget_and_encoding(self):
        probe = matrix.native_probe
        code = [("JMP", 300), ("BNE", 3, 5, 512), ("STOP",)]
        self.assertEqual(probe.decode(b"".join(map(probe.encode, code))), code)
        with self.assertRaisesRegex(ValueError, "Truncated"):
            probe.decode(bytes([probe.OPCODES["JMP"], 128]))
        with self.assertRaisesRegex(ValueError, "budget"):
            probe.execute(([("JMP", 0)], 0, 0), 5, 256, 8, [], step_limit=8)

    def test_byte_linker_and_runtime_fetch(self):
        probe = matrix.native_probe
        # A forward target crosses a base-128 boundary; the jump itself widens.
        code = [("JMP",130)] + [("STOP",)]*129 + [("LI",0,511),("STOP",)]
        binary = probe.link_bytes(code)
        _, (target,), end = probe.fetch(binary,0)
        self.assertEqual((target,end), (132,3))
        counts = Counter()
        _, _, steps = probe.execute((binary,1,0),16,256,8,[],counts=counts)
        self.assertEqual((steps,counts["rom_reads"]), (3,8))
        with self.assertRaisesRegex(ValueError,"Branch label"):
            probe.link_bytes([("JMP",1)])

    def test_technology_selection_and_coverage(self):
        from discrete import experiments, families
        config = matrix.load(matrix.ROOT/"matrix.json")["discrete"]
        row = dict(width=5,capacity=256,memory="native",bus=5,mode="dedicated",
                   cases=[dict(length=100,total_cycles=50)])
        with tempfile.TemporaryDirectory() as tmp:
            for selection in (["mosfet"], ["bipolar"], ["bipolar","mosfet"]):
                records = list(experiments(dict(config,technologies=selection),[row],[],Path(tmp),matrix.ROOT))
                candidates = [r for r in records if r["type"]=="discrete_candidate"]
                self.assertEqual([r["technology"] for r in candidates],selection)
                self.assertTrue(all(r["cases"][0]["scenario_us"] is None for r in candidates))
        for bad in ([], ["mosfet","mosfet"], ["unknown"]):
            with self.assertRaises(ValueError):
                families(dict(config,technologies=bad))

    def test_frontier_and_ties(self):
        from hardware import pareto_scores
        from report import competition_ranks
        scores = [(1,4,2), (1,4,2), (2,2,2), (2,4,2)]
        self.assertEqual(pareto_scores(scores), {(1,4,2),(2,2,2)})
        self.assertEqual(competition_ranks([1,1,3,5]), {1:1,3:3,5:4})

    def test_discrete_component_mapping(self):
        from discrete import estimate_parts
        prices = {"mosfet":1,"bipolar":1,"resistor":0.5}
        for tech,parts in (("mosfet",11),("bipolar",18)):
            result = estimate_parts({"$_MUX_":1}, tech, prices)
            self.assertEqual(result["transistors"],7)
            self.assertEqual(result["parts"],parts)
        with self.assertRaisesRegex(ValueError,"Missing discrete"):
            estimate_parts({"$_UNKNOWN_":1},"mosfet",prices)

    def test_compact_branch_relocation_and_c_initializers(self):
        from compact import compile_rom, rom_words, ISA
        operations = [("buffer",255),("input","n"),("constant","v",16,0x1234),
                      ("store","n"),("sum","n","v"),("output","v")]
        for inc in (False, True):
            image,scratch = compile_rom(operations,inc)
            self.assertEqual(scratch,3)
            self.assertIn(bytes([ISA.index("LDI"),0x34]),image)
            self.assertIn(bytes([ISA.index("LDI"),0x12]),image)
            words = rom_words(image,16)
            self.assertEqual(words[-1],ISA.index("STOP"))
            targets = [w>>8 for w in words if w&255==ISA.index("JNZ")]
            self.assertEqual([words[t]&255 for t in targets],[ISA.index("IN"),ISA.index("LOAD_X")])
            self.assertEqual(any(w&255==ISA.index("INC_X") for w in words),inc)

    def test_alba_suite_link_uses_native_jumps_and_ram_scratch(self):
        from alba_suite import link, OPS
        code=[("ADDI",4,0,42),("LINK",1,3),("JREG",1),("JREG",1)]
        words=link(code,0)
        self.assertTrue(all(word < (1<<21) for word in words))
        self.assertEqual([OPS[word>>16] for word in words[:5]], ["JMP"]*5)
        self.assertEqual(len({word & 65535 for word in words[1:5]}),4)
        with self.assertRaisesRegex(ValueError,"Unsupported intermediate"):
            link([("ABSENT",4,0,0)],0)
