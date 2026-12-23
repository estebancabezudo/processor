// Architecture and design
// Exercise the external program and RAM ports. Compare each case's clock and
// transaction counts, complete RAM contents, input consumption and sole output.
module bench #(parameter W=16,B=8,R=5,P=0,A=8,PC_BITS=7,ROM=83,CAP=256);
    localparam WORDS=(CAP*8+B-1)/B;
    reg clk=0,reset;
    wire [PC_BITS-1:0] pc;
    wire [A-1:0] addr;
    wire [B-1:0] data;
    wire [15:0] result;
    wire fetching,retiring,done,fault,rd,wr,iread,owrite;
    reg [7:0] rom[0:ROM-1];
    reg [B-1:0] ram[0:WORDS-1];
    reg [8*CAP-1:0] expected_ram;
    integer length,expected,cycles,reads,steps,rr,rw,n,outputs,i,t,f,s;
    integer observed_reads,observed_steps,observed_rr,observed_rw;
    wire [7:0] incoming=n==0 ? length : (13*(n-1)+(n-1)/7)%32;
    stream_cpu #(W,B,R,P,A,PC_BITS) dut(clk,reset,pc,rom[pc],fetching,retiring,done,fault,
        addr,rd,wr,ram[addr],data,iread,owrite,incoming,result);
    task tick; begin #1; clk=1; #1; clk=0; end endtask
    initial begin
        $readmemh("rom.hex",rom);
        f=$fopen("cases","r");
        while (!$feof(f)) begin
            s=$fscanf(f,"%d %d %d %d %d %d %d\n",length,expected,cycles,reads,steps,rr,rw);
            if (s!=7) $fatal(1,"Invalid case");
            expected_ram=0;
            for (i=0;i<length;i=i+1) expected_ram[8*i+:8]=(13*i+i/7)%32;
            for (i=0;i<WORDS;i=i+1) ram[i]=0;
            n=0; outputs=0; observed_reads=0; observed_steps=0; observed_rr=0; observed_rw=0;
            reset=1; tick; reset=0;
            for (t=0;t<cycles;t=t+1) begin
                #1;
                if (done || fault || (fetching && pc>=ROM)) $fatal(1,"Invalid fetch or premature stop");
                if (rd || wr) if (addr>=WORDS) $fatal(1,"Invalid RAM access");
                if (fetching) observed_reads=observed_reads+1;
                if (retiring) observed_steps=observed_steps+1;
                if (rd) observed_rr=observed_rr+1;
                if (wr) begin ram[addr]=data; observed_rw=observed_rw+1; end
                if (owrite) begin
                    if (n!=length+1 || result!==expected || outputs!=0) $fatal(1,"Invalid output");
                    outputs=outputs+1;
                end
                if (iread) begin
                    if (n>length) $fatal(1,"Unexpected input");
                    tick; n=n+1;
                end else tick;
            end
            if (!done || outputs!=1 || observed_reads!=reads || observed_steps!=steps ||
                observed_rr!=rr || observed_rw!=rw) $fatal(1,"Retirement or traffic mismatch");
            for (i=0;i<WORDS;i=i+1)
                if (ram[i]!==B'(expected_ram >> (B*i))) $fatal(1,"RAM mismatch");
            $display("PASS %0d",length);
        end
        $finish;
    end
endmodule
