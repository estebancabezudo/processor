"""Architecture and design
Emit candidate-specific combinational control for one logical instruction.
Instruction fetching, the register file and the ready memory bus are external.
"""
import argparse
import json
from pathlib import Path

from c_search import generate, memory_grid


ALU = {
    "ADDI": "a + immediate", "ANDI": "a & immediate", "SRLI": "a >> immediate[4:0]",
    "ADD": "a + b", "SUB": "a - b", "MUL": "a * b", "AND": "a & b", "OR": "a | b",
    "XOR": "a ^ b", "XORI": "a ^ immediate", "ORI": "a | immediate",
    "SLL": "a << b[4:0]", "SRL": "a >> b[4:0]", "SLLI": "a << immediate[4:0]",
    "SEQZ": "{31'b0, a == 0}", "SNEZ": "{31'b0, a != 0}", "SLTU": "{31'b0, a < b}",
    "MULH": "signed_product[63:32]",
    "DIVU": "b == 0 ? '1 : a / b", "REMU": "b == 0 ? a : a % b",
}


def decoder(cpu, *, iterative_division=False):
    bank = "MBIND" in cpu["isa"]
    commands = {"MBIND": 1, "MGET": 2, "MPUT": 3, "MADD": 4, "MFLUSH": 5, "LW": 6, "SW": 7}
    arms = []
    for index, op in enumerate(cpu["isa"]):
        if op in ALU:
            expression = "division_result" if iterative_division and op in ("DIVU", "REMU") else ALU[op]
            action = f"write_reg = 1; result = {expression};"
        elif op == "BR":
            action = "if ((d != 0) == selector) next_pc = target;"
        elif op == "LINK":
            action = "write_reg = 1; result = pc + 1; next_pc = target;"
        elif op == "JREG":
            action = "next_pc = d;"
        elif bank and op in commands:
            action = ("address = bank_addr; store_data = bank_data; result = bank_result; "
                      "illegal = bank_illegal; read_bus = bank_rd; write_bus = bank_wr; "
                      "if (bank_stall || reset) next_pc = pc;")
            if op in ("MGET", "LW"):
                action += " write_reg = !reset && !bank_illegal;"
        elif op == "ADDM":
            action = """address = a + immediate;
        if (address >= RAM_BYTES || address[1:0] != 0) illegal = 1;
        else if (reset) next_pc = pc;
        else if (write_phase) begin write_bus = 1; store_data = pending_sum; end
        else begin read_bus = 1; next_pc = pc; end"""
        elif op in ("LW", "SW", "IN", "OUT"):
            address = "a" if op in ("IN", "OUT") else "a + immediate"
            lines = [f"address = {address};"]
            if op in ("IN", "OUT"):
                lines.append("port_space = 1;")
            if op in ("LW", "IN"):
                lines.append("read_bus = 1; write_reg = 1; result = bus_data;")
            else:
                lines.append("write_bus = 1;")
            action = " ".join(lines)
        else:
            raise ValueError(f"Missing hardwired decode for {op}")
        arms.append(f"      {index}: begin {action} end // {op}")
    extra_ports = ""
    sequencer = ""
    if "ADDM" in cpu["isa"]:
        extra_ports = "    input logic clk, reset,\n"
        sequencer = f"""
  logic write_phase;
  logic [31:0] pending_sum;
  always_ff @(posedge clk) begin
    if (reset || write_phase) write_phase <= 0;
    else if (opcode == {cpu['isa'].index("ADDM")} && read_bus) begin
      pending_sum <= bus_data + d;
      write_phase <= 1;
    end
  end
"""
    if bank:
        extra_ports = "    input logic clk, reset, input logic [2:0] slot,\n"
        expr = "".join(f"(opcode == {cpu['isa'].index(op)}) ? 3'd{cmd} : " for op, cmd in commands.items())
        sequencer = f"""
  wire [2:0] command = {expr}3'd0;
  wire [31:0] bank_addr, bank_data, bank_result;
  wire bank_rd, bank_wr, bank_stall, bank_illegal;
  bound_control #(.RETAIN(1'b{int(cpu["retained"])}), .RAM_BYTES({cpu.get("ram_bytes", 1024)})) bank (
    .clk(clk), .reset(reset), .cmd(command), .slot(slot),
    .operand(command == 7 ? d : a), .ordinary_address(a + immediate), .bus_data(bus_data),
    .address(bank_addr), .data_out(bank_data), .result(bank_result),
    .rd(bank_rd), .wr(bank_wr), .stall(bank_stall), .illegal(bank_illegal));
"""
    prefix = Path(__file__).with_name("bound_control.sv").read_text() if bank else ""
    if iterative_division:
        extra_ports += "    input logic [31:0] division_result,\n"
    return prefix + "module control(\n" + extra_ports + """
    input logic [31:0] opcode, pc, d, a, b, immediate, target, bus_data,
    input logic selector,
    output logic [31:0] next_pc, result, address, store_data,
    output logic write_reg, read_bus, write_bus, port_space, illegal
);
""" + f"  localparam int RAM_BYTES = {cpu.get('ram_bytes', 256)};\n" + sequencer + """  wire signed [63:0] signed_product = $signed(a) * $signed(b);
  always_comb begin
    next_pc = pc + 1; result = 0; address = 0; store_data = d;
    write_reg = 0; read_bus = 0; write_bus = 0; port_space = 0; illegal = 0;
    case (opcode)
""" + "\n".join(arms) + """
      default: illegal = 1;
    endcase
  end
endmodule
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Print hardwired SystemVerilog for a generated ISA")
    parser.add_argument("grid", type=Path)
    parser.add_argument("candidate")
    parser.add_argument("--compare-memory", action="store_true")
    args = parser.parse_args()
    grid = memory_grid(args.grid) if args.compare_memory else json.loads(args.grid.read_text())
    candidates = grid["candidates"] if "candidates" in grid else generate(grid)
    cpu = next((c for c in candidates if args.candidate in (c["id"], c["design_key"])), None)
    if cpu is None:
        parser.error("Unknown candidate ID")
    print(decoder(cpu), end="")
