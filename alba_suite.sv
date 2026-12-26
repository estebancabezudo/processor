// Architecture and design
// An eight-bit accumulator executes one external program word per tick.
// Application and compiler scratch share one external byte RAM port.
// A 24-bit latch and the accumulator make one atomic 32-bit device transfer.
`ifndef ALBA_NETLIST
module alba(input clk,reset,input [20:0] instruction,input [7:0] ram_in,
            input [31:0] device_in,output reg [15:0] pc,output [10:0] address,
            output [7:0] ram_out,output ram_write,device_read,device_write,
            output [1:0] port_id,output [31:0] device_out,output reg done,fault);
    wire [4:0] op=instruction[20:16];
    wire [15:0] arg=instruction[15:0];
    reg [7:0] acc,jump_low;
    reg carry;
    reg [15:0] ptr;
    reg [23:0] transfer;
    wire external_byte=op==19 || op==20;
    wire device=ptr==4096 || ptr==4100 || ptr==4104;
    wire valid_pointer=ptr[1:0]==0 && (ptr<1024 || (device && (op==19 ? ptr!=4104 : ptr==4104)));
    wire active=!reset && !done && !fault;
    assign address=external_byte ? {1'b0,ptr[9:2],arg[1:0]} : {3'b100,arg[7:0]};
    assign ram_out=acc;
    assign ram_write=active && (op==3 || (op==20 && valid_pointer && !device));
    assign device_read=active && op==19 && valid_pointer && device && arg[1:0]==0;
    assign device_write=active && op==20 && ptr==4104 && arg[1:0]==3;
    assign port_id=ptr[3:2];
    assign device_out={acc,transfer};
    wire [7:0] operand=op==5 ? ~ram_in : ram_in;
    wire [8:0] sum={1'b0,acc}+{1'b0,operand}+carry;
    always @(posedge clk) begin
        if(reset) begin
            pc<=0; acc<=0; carry<=0; ptr<=0; transfer<=0; jump_low<=0; done<=0; fault<=0;
        end else if(active) begin
            pc<=pc+1'b1;
            case(op)
                0:done<=1;
                1:acc<=arg[7:0];
                2:acc<=ram_in;
                3:begin end
                4,5:{carry,acc}<=sum;
                6:acc<=acc & ram_in;
                7:acc<=acc | ram_in;
                8:acc<=acc ^ ram_in;
                9:carry<=0;
                10:carry<=1;
                11:{carry,acc}<={acc,carry};
                12:{acc,carry}<={carry,acc};
                13:pc<=arg;
                14:if(acc==0)pc<=arg;
                15:if(acc!=0)pc<=arg;
                16:if(carry)pc<=arg;
                17:ptr[7:0]<=acc;
                18:ptr[15:8]<=acc;
                19:if(!valid_pointer) fault<=1;
                   else if(!device) acc<=ram_in;
                   else case(arg[1:0])
                       0:begin transfer<=device_in[31:8]; acc<=device_in[7:0]; end
                       1:acc<=transfer[7:0];
                       2:acc<=transfer[15:8];
                       3:acc<=transfer[23:16];
                   endcase
                20:if(!valid_pointer) fault<=1;
                   else if(device) case(arg[1:0])
                       0:transfer[7:0]<=acc;
                       1:transfer[15:8]<=acc;
                       2:transfer[23:16]<=acc;
                       default:begin end
                   endcase
                21:jump_low<=acc;
                22:if({acc,jump_low}==16'hffff) done<=1;
                   else pc<={acc,jump_low}+16'd1;
                default:fault<=1;
            endcase
        end
    end
endmodule
`endif

`ifdef ALBA_TEST
module bench;
    reg clk=0,reset;
    wire [15:0] pc;
    wire [10:0] addr;
    wire [7:0] data;
    wire wr,iread,owrite,done,fault;
    wire [1:0] port_id;
    wire [31:0] result;
    reg [20:0] rom[0:`ROM_WORDS-1];
    reg [7:0] ram[0:1279];
    reg [63:0] writes[0:`WRITE_COUNT-1];
    integer base,size,a,b,expected,start,nwrites,cases,fd,ticks,events,stored,i,rc;
    alba cpu(clk,reset,rom[base+pc],ram[addr],port_id==0?a:b,pc,addr,data,wr,iread,owrite,port_id,result,done,fault);
    task tick; begin #1;clk=1;#1;clk=0;end endtask
    initial begin
        $readmemh("rom.hex",rom); $readmemh("writes.hex",writes);
        fd=$fopen("cases","r");
        for(cases=0;cases<`CASES;cases=cases+1) begin
            rc=$fscanf(fd,"%h %h %h %h %h %h %h",base,size,a,b,expected,start,nwrites);
            if(rc!=7)$fatal(1,"Invalid test vector");
            for(i=0;i<1280;i=i+1)ram[i]=0;
            reset=1;tick;reset=0;events=0;stored=0;ticks=0;
            while(done!==1)begin
                #1;
                if(fault!==0 || pc>=size || ticks>=5000000)$fatal(1,"Execution failed case=%d pc=%h",cases,pc);
                if(iread || owrite)begin
                    if(port_id!==events || (events<2 ? !iread || owrite : events!=2 || !owrite || iread || result!==expected))
                        $fatal(1,"Device mismatch case=%d value=%h expected=%h",cases,result,expected);
                    events=events+1;
                end
                if(wr)begin
                    if(addr<1024)begin
                        if(stored>=4*nwrites || addr!==writes[start+stored/4][63:32]+stored%4 ||
                           data!==((writes[start+stored/4]>>(8*(stored%4))) & 255))
                            $fatal(1,"Application write mismatch case=%d byte=%d addr=%h data=%h",cases,stored,addr,data);
                        stored=stored+1;
                    end
                    ram[addr]<=data;
                end
                tick;ticks=ticks+1;
            end
            if(fault!==0 || events!=3 || stored!=4*nwrites)$fatal(1,"Incomplete trace");
            $display("PASS %0d %0d",cases,ticks);
        end
        $finish;
    end
endmodule
`endif
