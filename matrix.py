"""Architecture and design
Run every configured C machine against every workload. Stream evidence to an
atomic local snapshot. The watcher launches a fresh interpreter after edits.
"""
import argparse
from collections import Counter
import fcntl
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from c_search import UnsupportedWordWidth, cycle_cost, generate, lower, timing_profiles
from control32 import MASK, PORT, compile_program, run
import alba_suite
import compact
import discrete
import stream_loop
import native_probe
import processor
from addressing import experiments as address_experiments
from hardware import qualify, stream_hardware
from report import render

ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "files" / "matrix" / "latest.jsonl.gz"
BOUND_OPS = ("MBIND", "MGET", "MPUT", "MADD", "MFLUSH")


def load(path):
    return json.loads(path.read_text())


def fingerprint(root):
    digest = hashlib.sha256()
    sources = []
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in {".git", "files", "__pycache__"}]
        for name in names:
            path = Path(folder) / name
            if path.suffix in {".py", ".json", ".c", ".h", ".sv"}:
                sources.append(path)
    for path in sorted(sources):
        digest.update(str(path.relative_to(root)).encode() + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def width_candidates(grid, widths, blocked):
    for width in widths:
        try:
            yield from generate(dict(grid, word_bits=width))
        except UnsupportedWordWidth as exc:
            blocked[width] = str(exc)


def plan(root, blocked=None):
    widths = processor.word_widths(load(root / "parameters.json"))
    if blocked is None:
        blocked = {}
    config = load(root / "matrix.json")
    machines, workloads, profiles = {}, {}, {}
    for grid_path in config["grids"]:
        grid = load(root / grid_path)
        models, _ = timing_profiles(grid)
        for name, costs in models.items():
            if name in profiles and profiles[name] != costs:
                raise ValueError(f"Conflicting definitions for clock model {name}")
            profiles[name] = costs
        grid["writable_registers"] = sorted(set(grid["writable_registers"] + config["additional_writable_registers"]))
        grid["candidate_limit"] = config["candidate_limit"]
        for base in width_candidates(grid, widths, blocked):
            for strategy in config["operand_strategies"]:
                extra = {"register": (), "direct": ("ADDM",), "address": BOUND_OPS, "retained": BOUND_OPS}[strategy]
                isa = base["isa"] + tuple(op for op in extra if op not in base["isa"])
                for ram in config["ram_bytes"]:
                    if type(ram) is not int or not 4 <= ram <= PORT or ram % 4:
                        raise ValueError("RAM size must be word aligned and below the device window")
                    # The implemented bound-operand RTL has eight-bit RAM-word tags.
                    if extra == BOUND_OPS and ram > 1024:
                        raise ValueError("Bound-operand RTL supports up to 1024 RAM bytes")
                    identity = (base["word_bits"], isa, base["io"], base["writable_registers"], ram, strategy)
                    suffix = {"register": "", "direct": "-Elena", "address": "-Lucia", "retained": "-Clara"}[strategy]
                    name = base["id"].split("i-", 1)[1] + suffix
                    label = f'{base["word_bits"]}b-{base["writable_registers"]}r-{len(isa)}i-{name}'
                    key = f"{grid_path}/{ram}/{strategy}/{label}"
                    machines.setdefault(identity, dict(base, id=label, key=key, isa=isa, strategy=strategy,
                                                         ram_bytes=ram, retained=strategy == "retained"))
                    if len(machines) > config["candidate_limit"]:
                        raise ValueError("Full matrix exceeds matrix.json candidate_limit")
        for w in grid["workloads"]:
            register_workload(workloads, w)
    for w in config["workloads"]:
        register_workload(workloads, w)
    registered = {w["source"] for w in workloads.values()}
    missing = {str(p.relative_to(root)) for p in (root / "examples").rglob("*.c")} - registered
    if missing:
        raise ValueError(f"Add oracle cases to matrix.json for {sorted(missing)}")
    if not workloads or (not machines and not blocked):
        raise ValueError("The matrix must contain machines and workloads")
    for name, changes in config.get("clock_models", {}).items():
        profiles[name] = dict(profiles.get(name, {}), **changes)
    timing_profiles({"clock_models": profiles})
    if len({cpu["key"] for cpu in machines.values()}) != len(machines):
        raise ValueError("Candidate keys collide across configured grids")
    return list(machines.values()), workloads, profiles


def register_workload(workloads, w):
    name = w.get("id", w["source"])
    spec = {k: v for k, v in w.items() if k != "cases"}
    row = workloads.setdefault(name, dict(spec, cases=[]))
    if spec != {k: v for k, v in row.items() if k != "cases"}:
        raise ValueError(f"Conflicting workload variants: {name}")
    if not w["cases"]:
        raise ValueError(f"Missing test cases: {name}")
    for case in w["cases"]:
        if len(case) != 3 or any(type(x) is not int or not 0 <= x <= MASK for x in case):
            raise ValueError(f"Invalid two-input unsigned oracle: {name}")
        if any(c[:2] == case[:2] and c[2] != case[2] for c in row["cases"]):
            raise ValueError(f"Conflicting expected output for {name}: {case[:2]}")
        if case not in row["cases"]:
            row["cases"].append(case)


def boolean_workloads(root, temp, workloads):
    suite = load(root / "suite.json")
    for index, (name, sig) in enumerate(suite["targets"].items()):
        # The generated C computes the requested truth table bit by bit in parallel.
        terms = [f"({'a' if i & 1 else '~a'} & {'b' if i & 2 else '~b'})" for i in range(4) if sig & (1 << i)]
        expression = " | ".join(terms) or "0u"
        body = f"""#include <stdint.h>
static uint32_t compute(uint32_t a, uint32_t b) {{ return {expression}; }}
#ifdef EXPLICIT_PORT_IO
extern uint32_t input_word(uint32_t);
extern void output_word(uint32_t, uint32_t);
void power_ports(void) {{ uint32_t a=input_word(0), b=input_word(1); output_word(2,compute(a,b)); }}
#else
void power_device(volatile uint32_t *p) {{ uint32_t a=p[0], b=p[1]; p[2]=compute(a,b); }}
#endif
"""
        src = temp / f"truth{index}.c"
        src.write_text(body)
        register_workload(workloads, dict(id="boolean/" + name, source=str(src),
            cases=[[a,b,processor.apply(sig,a,b,MASK)] for a,b in suite["examples"]]))


def evaluate(cpu, name, w, root, profiles, frontend):
    strategy = cpu["strategy"] if w.get("strategy_sensitive") else "register"
    key = (w["source"], cpu["io"], w.get("pin_to_ram", False), strategy, w.get("eight_lanes", False))
    if key not in frontend:
        try:
            frontend[key] = compile_program(root / key[0], key[1], pin_to_ram=key[2],
                                             operand_strategy=key[3], eight_lanes=key[4])
        except (ValueError, KeyError, subprocess.CalledProcessError) as exc:
            frontend[key] = str(exc)
    row = {"workload": name, "planned": len(w["cases"])}
    try:
        if isinstance(frontend[key], str):
            raise ValueError(frontend[key])
        image = lower(frontend[key], cpu)
    except (KeyError, ValueError) as exc:
        return dict(row, status="compile_rejected", error=str(exc)), None
    results = []
    addr = (PORT, PORT+4, PORT+8) if cpu["io"] == "mmio" else (0,1,2)
    for a,b,expected in w["cases"]:
        ops, traffic, bound = Counter(), Counter(), Counter()
        try:
            events, steps = run(image,a,b,100000,isa=cpu["isa"],writable_registers=cpu["writable_registers"],
                                ram_bytes=cpu["ram_bytes"],retain_words=cpu["retained"],
                                instruction_counts=ops,ram_accesses=traffic,bound_costs=bound)
        except ValueError as exc:
            results.append({"ok": False, "error": str(exc)})
            continue
        ok = events == [("read",addr[0],a),("read",addr[1],b),("write",addr[2],expected)]
        clocks = {}
        for profile, model in profiles.items():
            extra = sum(count * max(0, reads * model.get("LW", 1) + writes * model.get("SW", 1) - 1) for (reads, writes), count in bound.items())
            clocks[profile] = cycle_cost(ops,len(events),model) + extra
        result = dict(ok=ok, steps=steps, ram=traffic, cycles=clocks)
        if not ok:
            result["events"] = events
        results.append(result)
    return dict(row, cases=results, status="passed" if all(c["ok"] for c in results) else "execution_rejected"), image


def sweep(root, output):
    before = fingerprint(root)
    blocked_widths = {}
    machines, workloads, profiles = plan(root, blocked_widths)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as scratch:
        temp = Path(scratch)
        boolean_workloads(root,temp,workloads)
        count = len(machines) * len(workloads)
        cases = len(machines) * sum(len(w["cases"]) for w in workloads.values())
        print(f"Starting {len(machines)} C machines, {count} compilations, {cases} possible executions",flush=True)
        qualifiers, programs = [], {}
        frontend, images, ranks = {}, set(), {p: [] for p in profiles}
        summary = Counter(machines=len(machines), planned_workloads=count, planned_cases=cases,
                          executed_cases=0, compile_blocked_cases=0)
        with gzip.open(temp/"run.gz","wt",compresslevel=1) as stream:
            def emit(record):
                stream.write(json.dumps(record,separators=(",",":"))+"\n")
            catalog = {}
            for name,w in workloads.items():
                catalog[name] = dict(w)
                if Path(w["source"]).parent == temp:
                    catalog[name].update(source=name, generated_c=Path(w["source"]).read_text())
            emit(dict(type="manifest",fingerprint=before,workloads=catalog,clock_models=profiles,
                      c_width_rejections=blocked_widths))
            config = load(root/"matrix.json")
            for row in address_experiments(processor.word_widths(load(root/"parameters.json")),
                                           config["ram_bytes"], config["addressing"]):
                emit(row)
                summary["address_configurations"] += 1
            if "native_probe" in config:
                for row in native_probe.experiments(root/config["native_probe"], processor.word_widths(load(root/"parameters.json")),
                                                    config["ram_bytes"], config["addressing"]):
                    emit(row)
                    summary["native_probe_configurations"] += 1
            if "loop_probe" in config:
                fetch_rows = []
                for row in stream_loop.experiments(root/config["loop_probe"], processor.word_widths(load(root/"parameters.json")),
                                                   config["ram_bytes"], config["addressing"]):
                    emit(row)
                    summary["loop_probe_configurations"] += 1
                    summary["loop_probe_cases"] += len(row["cases"])
                    fetch_rows.append(row)
                implementations = []
                for implementation in stream_hardware(fetch_rows, temp, ROOT):
                    emit(implementation)
                    summary["stream_hardware_variants"] += 1
                    implementations.append(implementation)
                if "discrete" in config:
                    for record in discrete.experiments(config["discrete"], fetch_rows, implementations, temp, ROOT):
                        emit(record)
                        summary[record["type"]] += 1
            if "compact" in config:
                for record in compact.trials(config["compact"],root/config["loop_probe"],temp,ROOT):
                    emit(record)
                    summary["compact_variants"] += 1
            if config.get("alba_suite") and 8 in processor.word_widths(load(root/"parameters.json")):
                alba = alba_suite.qualify(workloads,root,temp/"alba-suite")
                emit(alba)
                summary["alba_suite_passed_cases"] = sum(p["case_count"] for p in alba["programs"])
            for cpu in machines:
                outcomes = []
                for name,w in workloads.items():
                    row,image = evaluate(cpu,name,w,root,profiles,frontend)
                    if image is not None:
                        binary = json.dumps(image,separators=(",",":")).encode()
                        ref = hashlib.sha256(binary).hexdigest()
                        if ref not in images:
                            emit(dict(type="program",id=ref,code=image[0],entry=image[1],io=image[2]))
                            images.add(ref)
                            programs[ref] = dict(code=image[0],entry=image[1],io=image[2])
                        row["program"] = ref
                    summary[row["status"]] += 1
                    summary["executed_cases"] += len(row.get("cases",[]))
                    summary["compile_blocked_cases"] += row["planned"] if image is None else 0
                    outcomes.append(row)
                eligible = all(r["status"]=="passed" for r in outcomes)
                if eligible:
                    qualifiers.append((cpu,outcomes))
                    summary["qualified"] += 1
                    for p in profiles:
                        cycles = sum(c["cycles"][p] for r in outcomes for c in r["cases"])
                        ranks[p].append((cycles,cpu["key"]))
                emit(dict(type="candidate",cpu=cpu,eligible=eligible,outcomes=outcomes))
            if qualifiers:
                for implementation in qualify(temp,qualifiers,programs,workloads,load(root/"matrix.json")["hardware"],root):
                    parts = discrete.estimate_parts(implementation["cells"], "mosfet", {"mosfet":0,"resistor":0})
                    emit(dict(type="hardware", transistors=parts["transistors"], **implementation))
                    summary["hardware_variants"] += 1
            boolean_machines = list(map(processor.build, processor.combine(load(root/"parameters.json"))))
            boolean = processor.test(boolean_machines, load(root/"suite.json"))
            for machine in boolean_machines:
                emit(dict(type="boolean_c_gate", id=machine["id"], status="compile_rejected",
                          workloads=list(workloads), reason="word-logic-v1 has no C backend or peripheral interface"))
            emit(dict(type="boolean_screen",report=boolean, c_compiler="unsupported by word-logic-v1"))
            summary["boolean_machines"] = boolean["checked"]
            assert summary["executed_cases"] + summary["compile_blocked_cases"] == cases
            emit(dict(type="summary",counts=summary,rankings={p:sorted(v) for p,v in ranks.items()}))
        render(temp/"run.gz", temp/"RESULTS.md")
        if fingerprint(root) != before:
            raise RuntimeError("Inputs changed during execution; rerun the full matrix")
        documentation = root / "docs" / "RESULTS.md"
        documentation.parent.mkdir(exist_ok=True)
        os.replace(temp/"RESULTS.md", documentation)
        os.replace(temp/"run.gz",output)
    print(json.dumps(summary,sort_keys=True),flush=True)


def full_before_focus():
    """Legacy CLI reports may be requested, but each experiment also runs the full gate."""
    subprocess.run([sys.executable, "-B", str(ROOT / "matrix.py")], check=True, stdout=sys.stderr)


def watch(root, output):
    # A new interpreter per sweep also reloads edited compiler and simulator code.
    last = None
    if output.exists() and (root/"docs/RESULTS.md").exists():
        try:
            with gzip.open(output,"rt") as f:
                last = json.loads(f.readline())["fingerprint"]
        except (OSError, EOFError, ValueError, KeyError):
            pass
    while True:
        current = fingerprint(root)
        if current != last:
            time.sleep(1)
            if fingerprint(root) != current:
                continue
            result = subprocess.run([sys.executable,"-B",str(root/"matrix.py"),"--output",str(output)])
            if result.returncode:
                print("Sweep failed; previous complete report preserved. Monitoring for a correction.",flush=True)
            last = current
        time.sleep(2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watch",action="store_true")
    parser.add_argument("--output",type=Path,default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    output = args.output.resolve()
    output.parent.mkdir(parents=True,exist_ok=True)
    if args.watch:
        watch(ROOT, output)
    else:
        with output.with_suffix(".lock").open("a") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            sweep(ROOT,output)
