"""Architecture and design
Specialize one synthesizable core for each qualified ISA and adder arrangement.
Use the existing decoder and memory operand bank. External instruction and data
memories have identical zero-wait timing in every comparison.
"""
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from control32 import run
from hardwired import decoder


def core(cpu, width, shared, divider="combinational"):
    isa = cpu["isa"]
    def matches(names):
        return " || ".join(f"opcode == {isa.index(n)}" for n in names if n in isa) or "1'b0"
    bank = "MBIND" in isa
    if divider not in ("combinational", "iterative32"):
        raise ValueError(f"Unknown divider implementation: {divider}")
    iterative = divider == "iterative32" and bool({"DIVU", "REMU"}.intersection(isa))
    source = decoder(cpu, iterative_division=iterative)
    # The command-facing register reads remain stable until an instruction retires.
    source = source.replace("input logic [31:0] opcode, pc", "input logic [31:0] data_sum, effective_address, opcode, pc")
    source = source.replace("result = a + immediate;", "result = data_sum;").replace("result = a + b;", "result = data_sum;")
    source = source.replace("a + immediate", "effective_address")
    regcount = cpu["writable_registers"]
    sequential = bank or "ADDM" in isa
    decoder_clock = ".clk(clk), .reset(reset)," if sequential else ""
    slot = ".slot(rd[2:0])," if bank else ""
    # Disable state changes inside the decoder while the outer adder is busy.
    idle = len(isa)
    adder_busy = "adder_busy" if iterative else "busy"
    partial = ""
    result = "left + right"
    if width < 32:
        steps = 32 // width
        partial = f"""
  reg [$clog2({steps})-1:0] phase;
  reg [31:0] collected;
  reg carry;
  wire [4:0] shift_by = phase * {width};
  wire [{width-1}:0] left_chunk = left >> shift_by, right_chunk = right >> shift_by;
  wire [{width}:0] chunk = {{1'b0,left_chunk}} + {{1'b0,right_chunk}} + carry;
  wire [31:0] combined = (phase == 0 ? 32'd0 : collected) | ({{{32-width}'b0,chunk[{width-1}:0]}} << shift_by);
  assign {adder_busy} = use_slice && phase != {steps-1};
  always @(posedge clk) begin
    if (reset || retire) begin phase <= 0; carry <= 0; end
    else if ({adder_busy}) begin phase <= phase + 1'b1; collected <= combined; carry <= chunk[{width}]; end
  end
"""
        result = "combined"
    else:
        partial = f"assign {adder_busy} = 0;"
    division_logic = ""
    division_port = ""
    if iterative:
        division_port = ".division_result(division_result),"
        division_logic = f"""
  wire adder_busy;
  wire dividing = {matches(("DIVU", "REMU"))};
  reg [4:0] digit;
  reg [31:0] quotient, remainder;
  wire [31:0] work = digit == 0 ? a : quotient;
  // Consume the dividend MSB first; the low end of work accumulates quotient bits.
  wire [31:0] shifted = {{(digit == 0 ? 31'd0 : remainder[30:0]), work[31]}};
  wire [32:0] difference = {{1'b0,shifted}} - {{1'b0,b}};
  wire [31:0] next_remainder = difference[32] ? shifted : difference[31:0];
  wire [31:0] next_quotient = {{work[30:0], !difference[32]}};
  wire [31:0] division_result = ({matches(("REMU",))}) ? next_remainder : next_quotient;
  assign busy = adder_busy || (dividing && digit != 31);
  always @(posedge clk) begin
    if (reset) digit <= 0;
    else if (dividing) begin
      digit <= digit + 1'b1;
      if (digit != 31) begin quotient <= next_quotient; remainder <= next_remainder; end
    end
  end
"""
    return source + f"""
module cpu(input clk,reset, input [31:0] entry, opcode, rd, rs, field, bus_data,
           output reg [31:0] pc, output [31:0] address, store_data,
           output read_bus,write_bus,port_space,illegal,retire);
  reg [31:0] regs [1:{regcount}];
  wire [31:0] d = rd == 0 ? 0 : regs[rd];
  wire [31:0] a = rs == 0 ? 0 : regs[rs];
  wire [31:0] b = field == 0 ? 0 : regs[field];
  wire memory_op = {matches(("LW","SW","ADDM"))};
  wire add_op = {matches(("ADD","ADDI"))};
  wire use_slice = add_op || ({int(shared)} && memory_op);
  wire [31:0] left = a, right = ({matches(("ADD",))}) ? b : field;
  wire busy;
  {division_logic}
  {partial}
  wire [31:0] sum = {result};
  wire [31:0] effective_address = {"sum" if shared else "a + field"};
  wire [31:0] decoded_pc, value;
  wire wrreg, rd_bus, wr_bus, fault;
  wire [31:0] active_opcode = busy ? {idle} : opcode;
  control dispatch({decoder_clock} {slot} {division_port}
    .opcode(active_opcode), .pc(pc), .d(d), .a(a), .b(b), .data_sum(sum), .effective_address(effective_address),
    .immediate(field), .target(({matches(("LINK",))}) ? rs : field), .selector(rs[0]),
    .bus_data(bus_data), .next_pc(decoded_pc), .result(value), .address(address), .store_data(store_data),
    .write_reg(wrreg), .read_bus(rd_bus), .write_bus(wr_bus), .port_space(port_space), .illegal(fault));
  assign read_bus = !reset && !busy && rd_bus;
  assign write_bus = !reset && !busy && wr_bus;
  assign illegal = !busy && fault;
  // Decoder replay is used only for memory operations. A branch may jump to itself.
  assign retire = !busy && !(decoded_pc == pc && (memory_op || ({matches(("MADD",))})));
  wire [31:0] dest = ({matches(("MGET",))}) ? rs : rd;
  integer i;
  always @(posedge clk) begin
    if (reset) begin
      pc <= entry;
      for (i=1; i<={regcount}; i=i+1)
        regs[i] <= i==1 ? 32'hffffffff : i==2 ? {cpu["ram_bytes"]} : i==4 ? {4096 if cpu["io"]=="mmio" else 0} : 0;
    end else if (!busy) begin
      pc <= decoded_pc;
      if (wrreg && dest != 0) regs[dest] <= value;
    end
  end
endmodule
"""


def tool(name, root):
    installed = shutil.which(name)
    if installed:
        return Path(installed)
    local = root/"files/tools/usr/bin"/name
    if local.is_file():
        return local
    raise RuntimeError(f"Install {name} or place its Debian package under files/tools")


def prepare_vectors(cpu, outcomes, images, workloads, folder):
    lines = []
    words = []
    cases = []
    addresses = []
    for trial in outcomes:
        image = images[trial["program"]]
        base = len(words)
        for word in image["code"]:
            fields = list(word) + [0]*(4-len(word))
            words.append("".join(f"{n & 0xffffffff:08x}" for n in fields))
        for inputs, sample in zip(workloads[trial["workload"]]["cases"], trial["cases"], strict=True):
            a,b,expected = inputs
            writes = []
            run((image["code"],image["entry"],image["io"]), a,b,100000, isa=cpu["isa"],
                writable_registers=cpu["writable_registers"], ram_bytes=cpu["ram_bytes"],
                retain_words=cpu["retained"], memory_writes=writes)
            start = len(addresses)
            addresses.extend(f"{addr:08x}{value:08x}" for addr,value in writes)
            cases.append((base,len(image["code"]),image["entry"],a,b,expected,sample["steps"],start,len(writes)))
    for name, records in [("rom",words),("writes",addresses or ["0"])]:
        (folder/name).write_text("\n".join(records)+"\n")
    for case in cases:
        lines.append(" ".join(f"{x:x}" for x in case))
    (folder/"cases").write_text("\n".join(lines)+"\n")
    return len(words),max(1,len(addresses)),len(cases)


def execute(command, folder):
    result = subprocess.run(command, cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300)
    if result.returncode:
        raise RuntimeError(f"{command[0]} failed: {result.stdout[-1800:]}")
    return result.stdout


def trial(job):
    cpu, width, shared, divider, folder, dimensions, tools, bench = job
    folder.mkdir()
    (folder/"core.sv").write_text(core(cpu,width,shared,divider))
    rom,writes,cases = dimensions
    compiler,runner,synthesis = tools
    cmd = [compiler]
    library = compiler.parent.parent/"lib/x86_64-linux-gnu/ivl"
    if library.exists():
        cmd.extend(["-B",library])
    cmd.extend(["-g2012","-s","bench",f"-DROM_SIZE={rom}",f"-DWRITE_SIZE={writes}",f"-DCASES={cases}",
                f"-DRAM_WORDS={cpu['ram_bytes']//4}",f"-DPORTS={int(cpu['io']=='ports')}","-o","sim","core.sv",bench])
    execute(cmd,folder)
    output = execute([runner,"sim"],folder)
    samples = [int(value) for value in re.findall(r"^CYCLES (\d+)$",output,re.M)]
    if len(samples)!=cases:
        raise RuntimeError("Incomplete circuit simulation")
    log = execute([synthesis,"-Q","-T","-p",
                   "read_verilog -sv core.sv; synth -top cpu -flatten -noabc; stat; ltp -noff"],folder)
    stats = log.rsplit("=== cpu ===",1)[-1]
    cells = {name:int(n) for name,n in re.findall(r"^\s*(\$_\w+_)\s+(\d+)\s*$",stats,re.M)}
    depth = re.search(r"Longest topological path in cpu \(length=(\d+)\)",stats)
    if not cells or not depth:
        raise RuntimeError("Unrecognized synthesis statistics: "+stats[:1500])
    return dict(key=cpu["key"],width=width,shared=shared,divider=divider,cycles=sum(samples),case_cycles=samples,cells=cells,
                depth=int(depth[1]))


def qualify(scratch, machines, images, workloads, config, root):
    widths = config["adder_bits"]
    modes = config["address_adder"]
    if not widths or len(set(widths))!=len(widths) or any(w not in (1,2,4,8,16,32) for w in widths):
        raise ValueError("adder_bits must contain distinct power-of-two widths from 1 through 32")
    if not modes or len(set(modes))!=len(modes) or set(modes)-{"shared","dedicated"}:
        raise ValueError("address_adder must contain distinct shared or dedicated choices")
    dividers = config.get("divider", ["combinational"])
    if not dividers or len(set(dividers)) != len(dividers) or set(dividers) - {"combinational", "iterative32"}:
        raise ValueError("divider must contain distinct combinational or iterative32 choices")
    tools = [tool(n,root) for n in ("iverilog","vvp","yosys")]
    jobs = []
    for index,(cpu,outcomes) in enumerate(machines):
        folder = scratch/f"cpu{index}"
        folder.mkdir()
        dimensions = prepare_vectors(cpu,outcomes,images,workloads,folder)
        for width in widths:
            for mode in modes:
                for divider in dividers if {"DIVU","REMU"}.intersection(cpu["isa"]) else ["combinational"]:
                    jobs.append((cpu,width,mode=="shared",divider,folder/f"{width}-{mode}-{divider}",dimensions,
                                 tools,Path(__file__).with_name("hardware_tb.sv")))
    print(f"Starting {len(jobs)} RTL simulations and syntheses",flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        yield from pool.map(trial,jobs)


def stream_key(row):
    return row["width"], row["capacity"], row["memory"], row["mode"]


def stream_score(row):
    case = next(c for c in row["cases"] if c["length"] == 100)
    return case["total_cycles"], row["rom_bytes"], case["reads"] + case["writes"]


def pareto_scores(scores):
    unique = set(scores)
    return {point for point in unique if not any(
        other != point and all(a <= b for a, b in zip(other, point, strict=True))
        for other in unique)}


def stream_hardware(rows, scratch, root):
    """Verify every global frontier member, plus the per-memory engineering controls."""
    from native_probe import link_bytes
    selected = {}
    for memory in sorted({r["memory"] for r in rows}):
        group = [r for r in rows if r["memory"] == memory]
        trials = [(r, next(c for c in r["cases"] if c["length"] == 100)) for r in group]
        for metric in ("cycles", "storage", "traffic"):
            def score(item):
                r, c = item
                cost = {"cycles": c["total_cycles"], "storage": r["rom_bytes"],
                        "traffic": c["reads"] + c["writes"]}[metric]
                return cost, r["width"], r["capacity"], r["mode"]
            row, _ = min(trials, key=score)
            key = (row["width"], row["capacity"], memory, row["mode"])
            selected.setdefault(key, (row, []))[1].append(metric)
    frontier = pareto_scores(map(stream_score, rows))
    for row in rows:
        if stream_score(row) in frontier:
            selected.setdefault(stream_key(row), (row, []))[1].append("frontier")
    for index, (row, reasons) in enumerate(selected.values()):
        folder = scratch/f"stream-{index}"
        folder.mkdir()
        rom = link_bytes(row["code"])
        (folder/"rom.hex").write_text("".join(f"{b:02x}\n" for b in rom))
        fields = ("length", "output", "total_cycles", "rom_reads", "steps", "reads", "writes")
        (folder/"cases").write_text("".join(" ".join(str(c[k]) for k in fields)+"\n" for c in row["cases"]))
        words = (row["capacity"]*8 + row["bus"]-1)//row["bus"]
        params = dict(W=row["width"], B=row["bus"], R=row["registers"], P=row["pointer"],
                      A=max(1,(words-1).bit_length()), PC_BITS=max(1,(len(rom)-1).bit_length()))
        compiler = tool("iverilog", root)
        library = compiler.parent.parent/"lib/x86_64-linux-gnu/ivl"
        cmd = [compiler, "-g2012", "-s", "bench"]
        if library.exists():
            cmd.extend(["-B", library])
        design = Path(__file__).with_name("stream_cpu.sv")
        bench = design.with_name("stream_fetch_tb.sv")
        settings = dict(params, ROM=len(rom), CAP=row["capacity"])
        execute(cmd + [f"-Pbench.{k}={v}" for k,v in settings.items()] + ["-o","sim",design,bench], folder)
        output = execute([tool("vvp",root),"sim"], folder)
        if [int(x) for x in re.findall(r"^PASS (\d+)$",output,re.M)] != [c["length"] for c in row["cases"]]:
            raise ValueError("Incomplete native fetch RTL verification")
        changes = " ".join(f"-set {k} {v}" for k,v in params.items())
        script = (f'read_verilog -sv "{design}"; chparam {changes} stream_cpu; '
                  'synth -top stream_cpu -flatten -noabc; stat; ltp -noff')
        log = execute([tool("yosys",root),"-Q","-T","-p",script], folder)
        stats = log.rsplit("=== stream_cpu ===",1)[-1]
        cells = {k:int(n) for k,n in re.findall(r"^\s*(\$_\w+_)\s+(\d+)\s*$",stats,re.M)}
        depth = re.search(r"Longest topological path in stream_cpu \(length=(\d+)\)",stats)
        if not cells or not depth:
            raise ValueError("Unrecognized native fetch synthesis statistics")
        yield dict(type="stream_hardware", width=row["width"], capacity=row["capacity"], memory=row["memory"],
                   bus=row["bus"], mode=row["mode"], reasons=reasons, cells=cells, depth=int(depth[1]),
                   pc_bits=params["PC_BITS"], rtl_cases=len(row["cases"]))
