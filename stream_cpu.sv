// Architecture and design
// Hardwired byte-ROM stream processor. Each fetch tick consumes one byte;
// each execution tick retires one instruction, including a branch or STOP.
// Both memory ports have combinational reads and synchronous writes.
module stream_cpu #(
    parameter W=16, B=8, R=5, P=0, A=8, PC_BITS=7
)(
    input clk, reset,
    output reg [PC_BITS-1:0] pc,
    input [7:0] rom_data,
    output fetching, retiring, done, fault,
    output [A-1:0] data_addr,
    output ram_read, ram_write,
    input [B-1:0] ram_in,
    output reg [B-1:0] ram_out,
    output input_read, output_write,
    input [7:0] input_data,
    output reg [15:0] output_data
);
    localparam OP=0, ARG=1, EXEC=2, HALT=3, ERROR=4;
    localparam DATA_BITS = W>B ? W:B;
    localparam FIELD_BITS = DATA_BITS>16 ? DATA_BITS:16;
    localparam K = FIELD_BITS>PC_BITS ? FIELD_BITS:PC_BITS;
    localparam RI = R>1 ? $clog2(R):1;
    reg [2:0] state, arity;
    reg [4:0] opcode;
    reg [1:0] arg_index;
    reg [$clog2(K+7)-1:0] shift;
    reg [K-1:0] args[0:3];
    reg [W-1:0] regs[0:R-1];
    reg [A-1:0] dedicated;
    reg carry;
    reg [7:0] incoming;
    wire [RI-1:0] rd=args[0], rs=args[1], rt=args[2];
    wire [FIELD_BITS-1:0] ones={FIELD_BITS{1'b1}};
    function [FIELD_BITS-1:0] field_mask(input [K-1:0] size);
        field_mask = ~(ones << size);
    endfunction
    if (P==0) assign data_addr=dedicated;
    else begin
        genvar bit_index;
        for (bit_index=0;bit_index<A;bit_index=bit_index+1)
            assign data_addr[bit_index]=regs[bit_index/W][bit_index%W];
    end
    assign fetching=state==OP || state==ARG;
    assign retiring=state==EXEC;
    assign done=state==HALT;
    assign fault=state==ERROR;
    assign ram_read=retiring && opcode==5;
    assign ram_write=retiring && opcode==6;
    assign input_read=retiring && opcode==9;
    assign output_write=retiring && opcode==15;
    reg [2:0] next_arity;
    always @* begin
        case (rom_data)
            3,5,6,9,15,16: next_arity=0;
            4,17,19: next_arity=1;
            0,1,2,13: next_arity=2;
            10,11,12,14,18: next_arity=3;
            7,8: next_arity=4;
            default: next_arity=7;
        endcase
    end
    integer i;
    always @(posedge clk) begin
        if (reset) begin
            pc<=0; state<=OP; carry<=0; dedicated<=0;
            incoming<=0; output_data<=0; ram_out<=0;
            for (i=0;i<R;i=i+1) regs[i]<=0;
        end else case (state)
            OP: begin
                pc<=pc+1'b1;
                opcode<=rom_data;
                arity<=next_arity;
                arg_index<=0; shift<=0;
                for (i=0;i<4;i=i+1) args[i]<=0;
                if (next_arity==7) state<=ERROR;
                else state<=next_arity==0 ? EXEC:ARG;
            end
            ARG: begin
                pc<=pc+1'b1;
                args[arg_index]<=args[arg_index] | ({{(K-7){1'b0}},rom_data[6:0]} << shift);
                if (rom_data[7]) shift<=shift+7;
                else begin
                    shift<=0;
                    if (arg_index==arity-1) state<=EXEC;
                    arg_index<=arg_index+1'b1;
                end
            end
            EXEC: begin
                state<=OP;
                case (opcode)
                    0: regs[rd]<=args[1];
                    1: regs[rd]<=regs[rs];
                    2: dedicated<=(dedicated & ~({W{1'b1}} << (args[0]*W))) | (args[1] << (args[0]*W));
                    3: dedicated<=dedicated+1'b1;
                    4,17: {carry,regs[rd]}<=regs[rd]+(opcode==4 || carry);
                    5: ram_out<=ram_in;
                    6,15: begin end
                    7: ram_out<=(ram_out & ~(field_mask(args[3]) << args[2])) |
                               (((regs[rd] >> args[1]) & field_mask(args[3])) << args[2]);
                    8: regs[rd]<=(regs[rd] & ~(field_mask(args[3]) << args[1])) |
                                (((ram_out >> args[2]) & field_mask(args[3])) << args[1]);
                    9: incoming<=input_data;
                    10: regs[rd]<=(incoming >> args[1]) & field_mask(args[2]);
                    11,12: {carry,regs[rd]}<=regs[rs]+regs[rt]+(opcode==12 && carry);
                    13: regs[rd]<=regs[rd] & args[1];
                    14: output_data<=(output_data & ~(field_mask(args[2]) << args[1])) |
                                    ((regs[rd] & field_mask(args[2])) << args[1]);
                    16: state<=HALT;
                    18: if (regs[rd]!=regs[rs]) pc<=args[2];
                    19: pc<=args[0];
                    default: state<=ERROR;
                endcase
            end
        endcase
    end
endmodule
