// Architecture and design
// Single byte-wide accumulator and a selectable digit-serial adder. An external
// byte ROM supplies ordinary opcodes and operands. During multi-tick addition
// PC holds the operand address stable. Indexed RAM and direct scratch are separate pages.
`ifndef COMPACT_NETLIST
module compact #(parameter W=1,F=0,B=8,P=8)(
    input clk,reset,input [B-1:0] rom,input [7:0] ram_in,peripheral_in,
    output reg [P-1:0] pc,output [8:0] addr,output [7:0] ram_out,
    output rd,wr,iread,owrite,output [15:0] result,output reg done,fault
);
    localparam STOP=0,INP=1,SAVE_LOW=2,OUTP=3,LDI=4,LOAD=5,STORE=6,
        LOAD_X=7,STORE_X=8,SET_X=9,GET_X=10,CLC=11,ADC=12,ADCI=13,
        XOR_OP=14,JZ=15,JNZ=16,INC_X=17;
    reg [7:0] acc,index_reg,output_low;
    reg carry,operand;
    reg [4:0] saved;
    reg [2:0] offset;
    wire [4:0] op=(B==8 && operand)?saved:rom[4:0];
    wire arg_op=op==LDI || op==LOAD || op==STORE || op==ADC || op==ADCI || op==XOR_OP || op==JZ || op==JNZ;
    wire use_arg=B==16 ? arg_op:operand;
    wire [7:0] literal=B==16 ? rom >> 8:rom;
    wire valid=(B==8 && operand) || rom[7:0]<=(F ? INC_X:JNZ);
    wire active=!reset && !done && !fault && valid;
    wire indexed=(op==LOAD_X || op==STORE_X);
    assign addr=indexed?{1'b0,index_reg}:{1'b1,literal};
    assign ram_out=acc;
    assign rd=active && ((use_arg && (op==LOAD || op==XOR_OP || op==ADC)) || op==LOAD_X);
    assign wr=active && ((use_arg && op==STORE) || op==STORE_X);
    assign iread=active && op==INP;
    assign owrite=active && op==OUTP;
    assign result={acc,output_low};
    wire [7:0] right=op==ADCI ? literal:ram_in;
    wire [W-1:0] digit=right >> offset;
    wire [W:0] addition={1'b0,acc[W-1:0]}+{1'b0,digit}+carry;
    wire [7:0] rotated=({addition[W-1:0],acc} >> W);
    always @(posedge clk) begin
        if (reset) begin
            pc<=0;
            acc<=0; index_reg<=0; output_low<=0; carry<=0; saved<=0;
            operand<=0; offset<=0; done<=0; fault<=0;
        end else if (!done && !fault) begin
            pc<=pc+1'b1;
            if (!valid) fault<=1;
            else if (!use_arg) begin
                case (op)
                    STOP: done<=1;
                    INP: acc<=peripheral_in;
                    SAVE_LOW: output_low<=acc;
                    OUTP,STORE_X: begin end
                    LOAD_X: acc<=ram_in;
                    SET_X: index_reg<=acc;
                    GET_X: acc<=index_reg;
                    CLC: carry<=0;
                    INC_X: index_reg<=index_reg+1'b1;
                    default: begin operand<=1; saved<=op; offset<=0; end
                endcase
            end else begin
                operand<=0;
                case (op)
                    LDI: acc<=literal;
                    LOAD: acc<=ram_in;
                    STORE: begin end
                    ADC,ADCI: begin
                        offset<=0;
                        acc<=rotated; carry<=addition[W];
                        if (offset!=8-W) begin offset<=offset+W; pc<=pc; operand<=1; end
                    end
                    XOR_OP: acc<=acc ^ ram_in;
                    JZ: if (acc==0) pc<=literal;
                    JNZ: if (acc!=0) pc<=literal;
                    default: fault<=1;
                endcase
            end
        end
    end
endmodule
`endif

`ifdef COMPACT_TEST
module bench #(parameter W=1,F=0,SIZE=100,B=8,P=8);
    reg clk=0, reset;
    reg [B-1:0] rom[0:SIZE-1];
    reg [7:0] ram[0:511];
    wire [P-1:0] pc;
    wire [7:0] data;
    wire [8:0] addr;
    wire [15:0] result;
    wire rd,wr,iread,owrite,done,fault;
    integer length,received,replies,stored,loaded,expected,cycles,i,k,reads,writes;
    function integer sample(input integer position);
        sample=(13*position+position/7)%32;
    endfunction
    wire [7:0] peripheral_in=received==0?length:sample(received-1);
`ifdef COMPACT_NETLIST
    compact cpu
`else
    compact #(W,F,B,P) cpu
`endif
    (clk,reset,rom[pc],ram[addr],peripheral_in,pc,addr,data,rd,wr,iread,owrite,result,done,fault);
    task tick; begin #1; clk=1; #1; clk=0; end endtask
    initial begin
        $readmemh("rom.hex",rom);
        for (k=0;k<9;k=k+1) begin
            case (k)
                0:length=0; 1:length=1; 2:length=16; 3:length=31; 4:length=32;
                5:length=99; 6:length=100; 7:length=101; 8:length=255;
            endcase
            received=0; replies=0; stored=0; loaded=0; expected=0; cycles=0;reads=0;writes=0;
            for(i=0;i<512;i=i+1) ram[i]=8'ha5;
            for(i=0;i<length;i=i+1) expected=expected+sample(i);
            reset=1; tick; reset=0;
            while(!done) begin
                #1;
                if (fault || pc>=SIZE || cycles>=100000) $fatal(1,"Compact execution failed");
                if (wr) begin
                    if (addr<256) begin
                        if (addr!==stored || stored>=length || data!==sample(stored)) $fatal(1,"Array store mismatch");
                        stored=stored+1;
                    end
                    ram[addr]=data;writes=writes+1;
                end
                if (rd) begin
                    reads=reads+1;
                    if (addr<256) begin
                        if (stored!=length || addr!==loaded || loaded>=length) $fatal(1,"Array load mismatch");
                        loaded=loaded+1;
                    end
                end
                if (owrite) begin
                    if (received!=length+1 || loaded!=length || replies!=0 || result!==expected) $fatal(1,"Output mismatch");
                    replies=replies+1;
                end
                if (iread) begin
                    if (received>length || replies!=0) $fatal(1,"Input mismatch");
                    tick; received=received+1;
                end else tick;
                cycles=cycles+1;
            end
            if (fault || received!=length+1 || replies!=1 || loaded!=length || stored!=length) $fatal(1,"Incomplete program");
            for (i=0;i<256;i=i+1)
                if (ram[i] !== (i<length ? sample(i):8'ha5)) $fatal(1,"Array contents mismatch");
            $display("PASS %0d %0d %0d %0d %0d",length,cycles,reads,writes,expected);
        end
        $finish;
    end
endmodule
`endif
