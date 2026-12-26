"""Architecture and design
Render the completed matrix snapshot into one replaceable Markdown catalogue.
Each listing is shared only when both its numeric image and decoded operations agree.
"""
from collections import Counter, defaultdict
import gzip
import json

from alba_suite import OPS as ALBA_OPS
from compact import ISA as COMPACT_ISA, ARGUMENT as COMPACT_ARGUMENT, listing as compact_listing
from native_probe import FORMAT, encode, fetch, link_bytes
from hardware import pareto_scores, stream_key, stream_score


def stream_label(row):
    return (f"{row['width']}b-{row['registers']}r-{len(FORMAT)}i-Iris · "
            f"{row['capacity']} B · {row['memory']} · {row['mode']}")


def competition_ranks(values):
    result = {}
    for index, value in enumerate(sorted(values), 1):
        result.setdefault(value, index)
    return result


def fabrication_ranking(loops, hardware, technologies):
    machines = {stream_key(r): r for r in loops}
    scores = {k: stream_score(r) for k,r in machines.items()}
    frontier = pareto_scores(scores.values())
    places = [competition_ranks(s[i] for s in scores.values()) for i in range(3)]
    selected = {stream_key(r):r for r in hardware}
    anchors = {key:f"fabrication-{i}" for i,key in enumerate(sorted(selected),1)}
    def link(key):
        name = stream_label(machines[key])
        return f"[{name}](#{anchors[key]})" if key in anchors else name

    result = ["## Fabrication candidate ranking", "",
              f"{len(loops)} configurations ran the same [C stream workload](../benchmarks/stream_loop.c) and passed all nine input lengths. "
              "This ranking compares the 100-sample case (sum 1,527). "
              "General-purpose C qualification has a [separate ranking](#ranking).", "",
              "| Objective | Minimum | Configurations tied |", "|---|---:|---:|"]
    for i, title in enumerate(("Execution ticks", "Linked program bytes", "Data RAM transfers")):
        best = min(places[i])
        result.append(f"| {title} | {best:,} | {sum(s[i] == best for s in scores.values())} |")
    survivors = [k for k,s in scores.items() if s in frontier]
    result.extend(["", f"**Logical frontier ({len(survivors)} configurations).** "
                   "A design is dominated if another is at least as good on all three objectives and better on at least one. "
                   "Identical scores retain every configuration.", ""])
    result.extend(f"- {link(k)}" for k in sorted(survivors))
    trials = []
    for r in technologies:
        if r["budget_ns"] is not None:
            us = next(c["scenario_us"] for c in r["cases"] if c["length"] == 100)
            trials.append((r, us))
    if trials:
        fastest = min(us for _,us in trials)
        smallest = min(r["parts"] for r,_ in trials)
        cheapest = min(r["logic_usd"] for r,_ in trials)
        result.extend(["", "### Fabrication estimates", "",
                       f"Fastest timing scenario: **{fastest/1000:.3f} ms**. Fewest estimated logic components: **{smallest:,}**. "
                       f"Lowest estimated logic parts subtotal: **USD {cheapest:,.2f}**. "
                       "These extrema cover the synthesized frontier members and engineering controls only. "
                       "Extra time is relative to the fastest of these scenarios. "
                       "See the [component mapping, price assumptions and exclusions](../README.md#fabrication-ranking).", "",
                       "| Processor and program | Role | Technology | Transistors | Resistors | Total parts | Logic USD | Scenario ms | Extra time |",
                       "|---|---|---|---:|---:|---:|---:|---:|---:|"])
        for r,us in sorted(trials,key=lambda trial:(trial[0]["logic_usd"],trial[1],stream_key(trial[0]))):
            key = stream_key(r)
            role = "Frontier" if key in survivors else "Control"
            result.append(f"| {link(key)} | {role} | {r['technology']} | {r['transistors']:,} | "
                          f"{r['pullups']+r['base_resistors']:,} | {r['parts']:,} | {r['logic_usd']:,.2f} | "
                          f"{us/1000:.3f} | {(us/fastest-1)*100:.2f}% |")

    result.extend(["", "<details><summary>All logical candidates and their independent ranks</summary>", "",
                   "Equal values share a place in each column. Transfers include data reads and writes. Program fetches count toward ticks.",
                   "", "| Processor | Ticks (place) | Program bytes (place) | Transfers (place) | Frontier |",
                   "|---|---:|---:|---:|---|"])
    for k,s in sorted(scores.items(),key=lambda item:(item[1],item[0])):
        metrics = " | ".join(f"{value:,} ({places[i][value]})" for i,value in enumerate(s))
        result.append(f"| {link(k)} | {metrics} | {'Yes' if s in frontier else ''} |")
    result.extend(["", "</details>", "", "### Inspected processors", "",
                   "Each image starts at byte address zero. Entries show byte address, hexadecimal bytes and decoded operands. "
                   "The common [instruction effects](../README.md#native-stream-probe) and "
                   "[loop control and register allocation](../README.md#runtime-count-stream-loops) apply to every candidate. "
                   "Local opcodes in decimal order: " + ", ".join(f"{i} {op}" for i,(op,_) in enumerate(FORMAT)) + "."])
    listings = {}
    for k in sorted(selected):
        row = machines[k]
        binary = link_bytes(row['code'])
        result.extend(["", f'<a id="{anchors[k]}"></a>', f"#### {stream_label(row)}", "",
                       f"Native register width {row['width']} bits; {row['registers']} writable registers including "
                       f"{row['pointer']} pointer registers. Data RAM has {row['capacity']} usable bytes and a "
                       f"{row['bus']}-bit interface. Hardwired control reads the length and samples and writes a 16-bit sum. "
                       f"The [compiled C program](../benchmarks/stream_loop.c) has {len(binary)} linked bytes."])
        if binary in listings:
            result.append(f"[Identical program listing](#{listings[binary]}).")
            continue
        anchor = f"{anchors[k]}-code"
        listings[binary] = anchor
        result.extend(["",f'<a id="{anchor}"></a>',"<details><summary>Complete linked image</summary>", "", "```text"])
        pc = 0
        while pc < len(binary):
            name, operands, end = fetch(binary,pc)
            result.append(f"{pc:4d}  {binary[pc:end].hex(' '):22} {name} " + " ".join(map(str,operands)))
            result[-1] = result[-1].rstrip()
            pc = end
        result.extend(["```", "", "</details>"])
    return result


def transistor_ranking(compact_rows, hardware, eligible, ids, technologies):
    budgets = compact_rows[0]["budgets"]
    smallest = min(r["transistors"] for r in compact_rows)
    stream_controls = [r["transistors"] for r in technologies if "transistors" in r]
    result = ["## Minimum transistor search", "",
              "Eligibility requires executing a complete compiled C program through its terminal instruction and checking peripheral transactions. "
              "The two workload contracts below have independent rankings. Counts estimate transistors inside the processor, using the "
              "[same structural mapping](../README.md#fabrication-ranking). External instruction and data memories are listed separately.", "",
              "### Complete buffered stream and peripheral I/O", "",
              f"{len(compact_rows)} compact implementations passed the nine lengths of the [stream C program](../benchmarks/stream_loop.c) "
              "in both RTL and mapped logic simulation. The oracle checks byte count, sample order, every volatile array access, "
              "final array contents, exactly one 16-bit sum, and halt. "
              f"Minimum compact estimate: **{smallest:,} transistors**. "
              + (f"The smallest previously synthesized stream control estimates {min(stream_controls):,}." if stream_controls else ""), "",
              "| Core budget | Qualified compact implementations at or below budget |","|---:|---:|"]
    for budget in budgets:
        result.append(f"| {budget:,} | {sum(r['transistors']<=budget for r in compact_rows)} |")
    result.extend(["", "All variants use an eight-bit accumulator and index, an output-low latch, carry and control state. "
                   "Program words are 8 or 16 bits. Data RAM has 512 addressable bytes. "
                   "The compiler uses a 255-byte volatile array and three scalar bytes for the supplied source. "
                   "Ticks and transfers refer to the 100-sample case returning 1,527. "
                   "[Instruction effects, register roles and counting rules](../README.md#compact-processor-search).", "",
                   "| Place | Processor · adder / ROM bus / mapping | Transistors | PC bits | ROM bytes | Ticks | RAM reads / writes |",
                   "|---:|---|---:|---:|---:|---:|---|"])
    positions = competition_ranks(r["transistors"] for r in compact_rows)
    listings = {}
    for r in sorted(compact_rows,key=lambda x:(x["transistors"],x["adder_bits"])):
        feature = r["index_increment"]
        key = (feature,r["program_bus_bits"])
        listings[key] = r
        c = next(c for c in r["cases"] if c["length"]==100)
        name = f"8b-2r-{len(COMPACT_ISA)-int(not feature)}i-Alba"
        result.append(f"| {positions[r['transistors']]} | [{name}](#alba-{int(feature)}-{r['program_bus_bits']}) · "
                      f"{r['adder_bits']} / {r['program_bus_bits']} / {r['mapping']} | {r['transistors']:,} | {r['pc_bits']} | "
                      f"{len(r['rom_words'])*r['program_bus_bits']//8} | {c['ticks']:,} | {c['ram_reads']:,} / {c['ram_writes']:,} |")
    for (feature,bus),r in sorted(listings.items()):
        result.extend(["",f'<a id="alba-{int(feature)}-{bus}"></a>',
                       f"<details><summary>Alba compiled C · {bus}-bit ROM · index increment {feature}</summary>", "",
                       "Entry address zero. Encoded words use hexadecimal; branch targets use physical program-word addresses.", "", "```text"])
        if bus==8:
            result.extend(compact_listing(bytes.fromhex(r["rom"])))
        else:
            for pc,word in enumerate(r["rom_words"]):
                op=COMPACT_ISA[word & 255]
                result.append(f"{pc:02x}  {word:04x}  {op}" + (f" {word>>8}" if op in COMPACT_ARGUMENT else ""))
        result.extend(["```","","</details>"])
    if hardware:
        minimum = min(r["transistors"] for r in hardware)
        result.extend(["","### Full Control32 C suite ordered by transistors","",
                       f"{len(hardware)} synthesized implementations of {len(eligible)} qualified processors passed every "
                       "required C workload, peripheral trace, RAM write sequence and instruction retirement check. "
                       f"The smallest estimate is **{minimum:,} core transistors**. Control32 uses external four-field instruction records "
                       "and a separate data bus. The compact stream compiler covers a narrower C subset.", "",
                       "| Place | Processor / RAM / operand strategy / I/O | Adder bits / address adder / divider | Transistors | Total suite ticks |",
                       "|---:|---|---|---:|---:|"])
        positions = competition_ranks(r["transistors"] for r in hardware)
        for r in sorted(hardware,key=lambda h:(h["transistors"],h["cycles"],h["key"])):
            k=r["key"]; cpu=eligible[k]["cpu"]
            result.append(f"| {positions[r['transistors']]} | [{cpu['id']}](#cpu-{ids[k]}) / {cpu['ram_bytes']} / "
                          f"{cpu['strategy']} / {cpu['io']} | {r['width']} / {'shared' if r['shared'] else 'dedicated'} / "
                          f"{r['divider']} | {r['transistors']:,} | {r['cycles']:,} |")
    return result


def alba_comparison(alba, hardware, eligible, ids):
    programs = alba["programs"]
    lines = ["## Alba and Valeria on the same C suite", "",
             "Both cores execute the original 32-bit computations and publish one atomic 32-bit result after two ordered peripheral reads. "
             "Cycle counts sum simulated rising clock edges from entry through return. The hardware model assumes zero-wait external memory. "
             "Transistor estimates cover the core and its device interface. See the [native ISA, scratch RAM and ROM contract](../README.md#alba-full-suite).", ""]
    if alba["rejected"]:
        lines.append("Alba excluded from ranking. Compilation failures: " + ", ".join(alba["rejected"]) + ".")
        return lines
    totals = sum(sum(p["cycles"]) for p in programs)
    lines.extend([f"{len(programs)} compiled workloads, {sum(p['case_count'] for p in programs)} input cases. "
                  "Alba passed in register-transfer simulation and both synthesized logic mappings. "
                  "All application RAM writes matched the independent intermediate-machine trace byte for byte.", "",
                  "| Processor | Logic mapping | Estimated core transistors | Suite clock ticks |", "|---|---|---:|---:|"])
    for mapping, cost in alba["costs"].items():
        lines.append(f"| [8b-1r-24i-Alba](../README.md#alba-full-suite) | {mapping} | {cost['transistors']:,} | {totals:,} |")
    if hardware:
        best=min(hardware,key=lambda h:(h["transistors"],h["cycles"]))
        cpu=eligible[best["key"]]["cpu"]
        lines.append(f"| [{cpu['id']}](#cpu-{ids[best['key']]}) | generic | {best['transistors']:,} | {best['cycles']:,} |")
    lines.extend(["", "Each Alba clock tick executes one native instruction, including startup, arithmetic loops, dispatch jumps and return. "
                  "Program bytes assume each 21-bit word occupies three external bytes, fetched together. "
                  "Entry address is zero for every independently loaded image.", "",
                  "| Compiled C workload | Cases | Program words | ROM bytes | Executed instructions / cycles |",
                  "|---|---:|---:|---:|---:|"])
    for i,p in enumerate(programs):
        lines.append(f"| [{p['name']}](#alba-suite-{i}) | {p['case_count']} | {len(p['words']):,} | {3*len(p['words']):,} | {sum(p['cycles']):,} |")
    for i,p in enumerate(programs):
        lines.extend(["",f'<a id="alba-suite-{i}"></a>',f"<details><summary>{p['name']} · full native listing</summary>", "",
                      "Hexadecimal address, encoded word, mnemonic and operand. [Opcode effects and operand units](../README.md#alba-full-suite).", "", "```text"])
        for pc,word in enumerate(p["words"]):
            lines.append(f"{pc:04x} {word:06x} {ALBA_OPS[word>>16]} {word&65535}")
        lines.extend(["```","","</details>"])
    return lines


def render(snapshot, destination):
    alba = None
    compact_rows = []
    implementations = []
    probes = []
    loops = []
    fetch_hardware = []
    discrete_rows = []
    fixtures = []
    address_rows = []
    payloads = {}
    native_widths = defaultdict(Counter)
    c_widths = Counter()
    programs, eligible, coverage, reasons = {}, {}, defaultdict(Counter), Counter()
    with gzip.open(snapshot, "rt") as source:
        for line in source:
            row = json.loads(line)
            if row["type"] == "manifest":
                manifest = row
            elif row["type"] == "program":
                programs[row["id"]] = row
            elif row["type"] == "candidate":
                if "word_bits" in row["cpu"]:
                    c_widths[row["cpu"]["word_bits"]] += 1
                for trial in row["outcomes"]:
                    coverage[trial["workload"]][trial["status"]] += 1
                    if "error" in trial:
                        reasons[trial["error"]] += 1
                    for case in trial.get("cases", []):
                        if not case["ok"]:
                            reasons[case.get("error", "Unexpected peripheral transactions")] += 1
                if row["eligible"]:
                    eligible[row["cpu"]["key"]] = row
            elif row["type"] == "native_probe":
                row["encoded_bytes"] = sum(len(encode(op)) for op in row.pop("code"))
                probes.append(row)
            elif row["type"] == "discrete_candidate":
                discrete_rows.append(row)
            elif row["type"] == "discrete_fixture":
                fixtures.append(row)
            elif row["type"] == "stream_hardware":
                fetch_hardware.append(row)
            elif row["type"] == "loop_probe":
                row["stored"] = len(row["code"])
                loops.append(row)
            elif row["type"] == "address_experiment":
                address_rows.append(row)
            elif row["type"] == "boolean_screen":
                payloads = {(r["word_bits"], r["payload_bits"]):r for r in row["report"].get("payload_results", [])}
                for group in row["report"]["cases"]:
                    native_widths[group["word_bits"]].update(
                        checked=group["checked"], passed=group["qualified"])
            elif row["type"] == "alba_suite":
                alba = row
            elif row["type"] == "compact":
                compact_rows.append(row)
            elif row["type"] == "hardware":
                implementations.append(row)
            elif row["type"] == "summary":
                summary = row
    counts = summary["counts"]
    workloads = manifest["workloads"]
    profiles = list(manifest["clock_models"])
    primary = "sequential" if "sequential" in profiles else profiles[0]
    rank = summary["rankings"][primary]
    ids = {key: i for i, (_, key) in enumerate(rank, 1)}
    sections = ["# Current processor results", "",
                f"{len(rank):,} of {counts['machines']:,} C processors passed every workload. "
                f"Of {counts['planned_cases']:,} input cases, {counts['executed_cases']:,} ran and "
                f"{counts['compile_blocked_cases']:,} could not run because compilation failed. "
                f"The {counts['boolean_machines']} Boolean-only machines lack a C backend and device interface.", "",
                "[Generation parameters](../matrix.json) · [Reading guide and register roles](../README.md#reading-the-results) · "
                "[Instruction definitions](instructions.md)", "", "## Workloads", "",
                "| Program and inputs | Cases per machine | Passed | Compile failure | Execution failure |",
                "|---|---:|---:|---:|---:|"]
    if loops:
        sections[2:2] = fabrication_ranking(loops, fetch_hardware, discrete_rows) + [""]
    if compact_rows:
        sections[2:2] = transistor_ranking(compact_rows, implementations, eligible, ids, discrete_rows) + [""]
    if alba:
        sections[2:2] = alba_comparison(alba, implementations, eligible, ids) + [""]
    for i, (name, data) in enumerate(workloads.items()):
        c = coverage[name]
        sections.append(f"| [{name}](#work-{i}) | {len(data['cases'])} | {c['passed']} | "
                        f"{c['compile_rejected']} | {c['execution_rejected']} |")
    if native_widths:
        bits_tested = sorted({bits for _,bits in payloads})
        payload_header = "".join(f" Best steps for {bits}-bit data |" for bits in bits_tested)
        sections.extend(["", "## Native word widths", "",
                         "The [configured range](../parameters.json) applies to the Boolean generator and the C backend eligibility check. "
                         "A Boolean pass means the machine solved all logic targets and matched the scalar oracle on the input probes, "
                         "including the highest native bit. C machines count designs admitted to compilation; full C qualification also requires execution.",
                         "", "| Native bits | Boolean machines tested | Boolean passes | C machines tested | C backend |" + payload_header,
                         "|---:|---:|---:|---:|---|" + "---:|"*len(bits_tested)])
        for width, totals in sorted(native_widths.items()):
            reason = manifest.get("c_width_rejections", {}).get(str(width))
            status = reason or ("Available" if c_widths[width] else "No C machines tested")
            scores = "".join(f" {payloads.get((width,bits), {}).get('min_instructions', '—')} |" for bits in bits_tested)
            sections.append(f"| {width} | {totals['checked']} | {totals['passed']} | {c_widths[width]} | {status} |" + scores)
        if payloads:
            sections.extend(["", "Best steps counts the fewest native instructions, including STOP, across the complete "
                             "set of Boolean targets and all input pairs at the stated payload size. A driver splits and rejoins "
                             "wide inputs. Driver, memory and peripheral costs are excluded. These counts do not measure energy."])
            for bits in bits_tested:
                sample = next(v for (_,b),v in payloads.items() if b == bits)
                sections.append(f"- {bits}-bit application data: {sample['cases_per_target']} identical pairs per target at every native width.")
    if probes:
        sections.extend(["", "## Compiled native sample sum", "",
                         f"{len(probes)} configurations executed the same [C program](../benchmarks/sample_sum.c). "
                         "Each reads 100 five-bit values, stores each as a C byte, reloads them and sends one 16-bit sum. "
                         f"Zero, maximum and mixed inputs returned {probes[0]['outputs']} respectively. "
                         "Every input event, output event and final RAM byte was checked. "
                         "See the [machine, registers, instruction effects and listing command](../README.md#native-stream-probe). "
                         "The Control32 qualification suite above uses a separate backend.", "",
                         "| Core bits | RAM bytes | Memory (bits) | Pointer | Registers (pointer subset) | Instructions / cycles per case | RAM reads | RAM writes |",
                         "|---:|---:|---|---|---|---:|---:|---:|"])
        for r in probes:
            sections.append(f"| {r['width']} | {r['capacity']} | {r['memory']} ({r['bus']}) | {r['mode']} | "
                            f"{r['registers']} ({r['pointer']}) | {r['steps']} | {r['reads']} | {r['writes']} |")
    if loops:
        def identity(row):
            return row["width"], row["capacity"], row["memory"], row["mode"]
        fixed = {identity(r): r for r in probes}
        sections.extend(["", "## Runtime-count stream loops", "",
                         f"{len(loops)} images executed {sum(len(r['cases']) for r in loops):,} cases of the "
                         "[runtime-count C program](../benchmarks/stream_loop.c). "
                         "The first peripheral byte specifies how many samples follow. "
                         "Input events, the returned sum, every RAM byte and padding were checked for every case. "
                         "For each length, sample i equals (13 × i + floor(i / 7)) modulo 32. "
                         "Length → verified output: " + ", ".join(f"{c['length']} → {c['output']}" for c in loops[0]["cases"]) + ".",
                         "", "Each row compares the fixed program and runtime loop on the same 100 samples. "
                         "The loop additionally reads one length byte. Stored instructions and encoded bytes describe program storage. "
                         "Cycles count executed instructions at one assumed tick each. R/W counts external RAM word reads/writes. "
                         "See the [ISA, register roles, encoding and listing command](../README.md#runtime-count-stream-loops).",
                         "", "| Core bits | RAM bytes | Memory (bits) | Pointer | Loop registers (pointer subset) | Stored instructions fixed / loop | Encoded bytes fixed / loop | Cycles fixed / loop | Loop R/W |",
                         "|---:|---:|---|---|---|---|---|---|---|"])
        for r in loops:
            baseline = fixed[identity(r)]
            c = next(c for c in r["cases"] if c["length"] == 100)
            sections.append(f"| {r['width']} | {r['capacity']} | {r['memory']} ({r['bus']}) | {r['mode']} | "
                            f"{r['registers']} ({r['pointer']}) | {baseline['steps']} / {r['stored']} | "
                            f"{baseline['encoded_bytes']} / {r['encoded_bytes']} | {baseline['steps']} / {c['steps']} | "
                            f"{c['reads']} / {c['writes']} |")
    if loops:
        sections.extend(["", "## Byte-addressed instruction fetch", "",
                         "The [byte-fetch model and hardwired core](../README.md#byte-addressed-instruction-fetch) run the "
                         "[runtime-count C program](../benchmarks/stream_loop.c) from linked bytes. All nine lengths per machine "
                         "matched the instruction-index oracle, including the complete RAM and peripheral trace. "
                         "Below, each row covers one 100-sample execution. Total ticks = program byte reads + retired instructions. "
                         "Each data read/write occurs during its instruction retirement tick.", "",
                         "| Core bits | RAM bytes | Data memory (bits) | Pointer | Linked bytes | Program byte reads | Instructions | Total ticks | Data reads | Data writes |",
                         "|---:|---:|---|---|---:|---:|---:|---:|---:|---:|"])
        for r in loops:
            c = next(c for c in r["cases"] if c["length"] == 100)
            sections.append(f"| {r['width']} | {r['capacity']} | {r['memory']} ({r['bus']}) | {r['mode']} | "
                            f"{r['rom_bytes']} | {c['rom_reads']} | {c['steps']} | {c['total_cycles']} | {c['reads']} | {c['writes']} |")
        sections.extend(["", "### Hardwired byte-fetch implementations", "",
                         "We synthesize all global frontier configurations plus a reference per memory choice minimizing total ticks, "
                         "linked image bytes or combined data transfers. Ties select the smallest core width, then capacity and pointer mode in alphabetical order. "
                         "Each row passed all nine input lengths in Icarus Verilog. Yosys generic cells cover the core and decoder; "
                         "both memories are external. Depth counts logic elements along the longest combinational path.", "",
                         "| Core bits | RAM bytes | Data memory (bits) | Pointer | Selected for | Program counter bits | Generic cells | Logic depth |",
                         "|---:|---:|---|---|---|---:|---:|---:|"])
        for r in fetch_hardware:
            sections.append(f"| {r['width']} | {r['capacity']} | {r['memory']} ({r['bus']}) | {r['mode']} | "
                            f"{', '.join(r['reasons'])} | {r['pc_bits']} | {sum(r['cells'].values())} | {r['depth']} |")
    if discrete_rows:
        sections.extend(["", "## Discrete transistor technologies", "",
                         f"{len(discrete_rows)} physical configurations share the verified native traces. "
                         "Each configuration crosses a processor and memory organization with one "
                         "[technology and electrical fixture](../README.md#discrete-technology-comparison). "
                         "The same nine workload lengths apply to each technology. "
                         "Timing scenarios are available only for configurations with synthesized depth.", "",
                         "| Technology | Inverters in series | Input rising delay (ns) | Input falling delay (ns) | Output low / high (V) |",
                         "|---|---:|---:|---:|---|"])
        for f in fixtures:
            sections.append(f"| {f['technology']} | {f['depth']} | {f['input_rise_ns']:.2f} | {f['input_fall_ns']:.2f} | "
                            f"{f['low_v']:.2f} / {f['high_v']:.2f} |")
        sections.extend(["", "Estimates below use a synthetic inverter chain plus the assumed memory access budget. "
                         "The 100-sample duration uses the observed tick count. Actual processor clock periods remain uncharacterized.", "",
                         "| Core bits | RAM bytes | Data memory (bits) | Pointer | Technology | Proxy tick (ns) | 100-sample scenario (µs) |",
                         "|---:|---:|---|---|---|---:|---:|"])
        for r in discrete_rows:
            if r["budget_ns"] is not None:
                c = next(c for c in r["cases"] if c["length"] == 100)
                sections.append(f"| {r['width']} | {r['capacity']} | {r['memory']} ({r['bus']}) | {r['mode']} | "
                                f"{r['technology']} | {r['budget_ns']:.2f} | {c['scenario_us']:.2f} |")
    if address_rows:
        sections.extend(["", "## Address and memory organizations", "",
                         f"{len(address_rows)} configurations passed a full byte scan, sparse byte updates and a packed sample scan. "
                         "Each row holds usable capacity fixed. See the [interface contract](../README.md#address-and-memory-organizations). "
                         "A/D means address commands for scan/update. R/W means external word reads/writes for sparse updates. "
                         "GPR counts native data registers occupied by one pointer. Packed reads counts external transfers for all complete samples in RAM, without inter-sample buffering.",
                         "", "| Core bits | Usable bytes | Memory choice (bits) | Physical words | Padding bits | Address formation | Dedicated bits | GPR | A/D | Byte scan reads | Update R/W | Packed sample bits | Samples | Packed reads |",
                         "|---:|---:|---|---:|---:|---|---:|---:|---|---:|---|---:|---:|---:|"])
        for r in address_rows:
            scan, update = r["scan"],r["scatter"]
            sections.append(f"| {r['native_bits']} | {r['ram_bytes']} | {r['memory_word']} ({r['memory_bits']}) | "
                            f"{r['physical_words']} | {r['padding_bits']} | {r['formation']} | {r['dedicated_bits']} | "
                            f"{r['general_registers']} | {scan['address_commands']}/{update['address_commands']} | "
                            f"{scan['reads']} | {update['reads']}/{update['writes']} | {r['sample_bits']} | "
                            f"{r['packed_scan']['accesses']} | {r['packed_scan']['reads']} |")
    sections.extend(["", "## Ranking", "",
                     f"Ordered by total [modeled clock cycles](../README.md#reading-the-results) in the {primary} model. "
                     "Equal totals tie. Each row links to its exact implementation and programs.", "",
                     "| Place | Processor | RAM bytes | Operands | Device | " + " | ".join(profiles) + " |",
                     "|---:|---|---:|---|---|" + "---:|" * len(profiles)])
    scores = {p: {k:v for v,k in summary["rankings"][p]} for p in profiles}
    prior = None
    for position, (score,key) in enumerate(rank, 1):
        cpu = eligible[key]["cpu"]
        if prior != score:
            place, prior = position, score
        sections.append(f"| {place} | [{cpu['id']}](#cpu-{position}) | {cpu['ram_bytes']} | "
                        f"{cpu['strategy']} | {cpu['io']} | " + " | ".join(f"{scores[p][key]:,}" for p in profiles) + " |")
    if implementations:
        sections.extend(["", "## Hardware comparison", "",
            f"{len(implementations)} complete processor circuits ran the compiled inputs. Every row passed "
            "the peripheral trace, RAM write sequence and retired instruction count for every input.",
            "", "Sorted by cycles × depth, a relative time estimate assuming one delay unit per generic logic cell. "
            "Register setup, wiring and external zero-wait instruction/data memory delays are excluded. "
            "Cells count synthesized logic and flip-flops equally. Physical area, nanoseconds and transistor count are unmeasured.",
            "", "| Processor | Address adder | Data adder bits | [Divider](../README.md#divider-implementations) | Simulated cycles | Generic cells | Flip-flops included | Logic depth | Cycles × depth |",
            "|---|---|---:|---|---:|---:|---:|---:|---:|"])
        for h in sorted(implementations,key=lambda h:(h["cycles"]*h["depth"],sum(h["cells"].values()),h["key"])):
            key = h["key"]
            cpu = eligible[key]["cpu"]
            sections.append(f"| [{cpu['id']} · {cpu['ram_bytes']} B](#cpu-{ids[key]}) | "
                            f"{'shared' if h['shared'] else 'dedicated'} | {h['width']} | {h.get('divider','combinational')} | {h['cycles']:,} | "
                            f"{sum(h['cells'].values()):,} | {sum(n for k,n in h['cells'].items() if 'DFF' in k):,} | "
                            f"{h['depth']} | {h['cycles']*h['depth']:,} |")
    sections.extend(["", "## Timing assumptions", "",
                     "One tick per unspecified opcode. Device waits are charged per transfer. Bound-word transfers use "
                     "the configured load and store latencies. All counts assume serial issue.", ""])
    for name, model in manifest["clock_models"].items():
        sections.append(f"- {name}: `{json.dumps(model, sort_keys=True)}`")
    sections.extend(["", "## Rejection reasons", "", "Counts below refer to failed compilations or individual failed executions.", ""])
    for reason, count in reasons.most_common():
        sections.append(f"- {count:,} × `{' '.join(reason.splitlines())}`")
    for i,(name,w) in enumerate(workloads.items()):
        sections.extend(["", f'<a id="work-{i}"></a>', f"### {name}", ""])
        if "generated_c" in w:
            sections.extend(["```c",w["generated_c"].rstrip(),"```"])
        else:
            sections.append(f"[C source](../{w['source']})")
        sections.extend(["", "Peripheral input pairs and required output, in execution order:", "",
                         "```text", *(" ".join(map(str,c)) for c in w["cases"]), "```"])
    listings = {}
    for key,row in eligible.items():
        cpu = row["cpu"]
        sections.extend(["", f'<a id="cpu-{ids[key]}"></a>', f"### {cpu['id']} · {cpu['ram_bytes']} bytes · {cpu['strategy']}",
                         "", f"{cpu['writable_registers']} writable [registers plus R0 and PC](../README.md#reading-the-results). "
                         f"Device interface: {cpu['io']}. Hardwired control. Local opcodes in decimal:", "",
                         ", ".join(f"{i} [{op}](instructions.md#op-{op.lower()})" for i,op in enumerate(cpu["isa"])), "",
                         "| Program | Entry PC | Stored words | Executed instructions | " + " | ".join(profiles) + " |",
                         "|---|---:|---:|---:|" + "---:|"*len(profiles)])
        total_words = total_steps = 0
        for trial in row["outcomes"]:
            image = programs[trial["program"]]
            decoded = tuple(cpu["isa"][word[0]] for word in image["code"])
            listing = listings.setdefault((trial["program"],decoded),len(listings)+1)
            cases = trial["cases"]
            steps = sum(s["steps"] for s in cases)
            total_words += len(decoded)
            total_steps += steps
            sections.append(f"| [{trial['workload']}](#listing-{listing}) | {image['entry']} | {len(decoded)} | {steps:,} | "
                            + " | ".join(f"{sum(s['cycles'][p] for s in cases):,}" for p in profiles) + " |")
        sections.append(f"| All programs | — | {total_words:,} | {total_steps:,} | "
                        + " | ".join(f"{scores[p][key]:,}" for p in profiles) + " |")
        first = row["outcomes"][0]
        case = workloads[first["workload"]]["cases"][0]
        sections.extend(["",f"Example: {first['workload']} reads {case[0]} and {case[1]}, writes {case[2]}, "
                         f"and executes {first['cases'][0]['steps']} instructions."])
    for (image_id,decoded), number in listings.items():
        sections.extend(["",f'<a id="listing-{number}"></a>',f"### Compiled listing {number}","",
                         "Address | encoded fields | decoded instruction and operands", "", "```text"])
        for pc,(word,op) in enumerate(zip(programs[image_id]["code"],decoded)):
            sections.append(f"{pc:4}  {str(word):24} {op} " + ", ".join(map(str,word[1:])))
        sections.append("```")
    destination.write_text("\n".join(sections) + "\n")
