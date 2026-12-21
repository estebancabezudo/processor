// Architecture and design
// Drive candidate instruction records directly. Compare bus traffic with
// independent emulator write vectors and workload peripheral expectations.
module bench;
  reg clk=0, reset=1;
  reg [31:0] entry, first, length, input_a, input_b, expected, steps, start, nwrites;
  wire [31:0] pc,address,store_data;
  wire read_bus,write_bus,port_space,illegal,retire;
  reg [127:0] rom [0:`ROM_SIZE-1];
  reg [63:0] writes [0:`WRITE_SIZE-1];
  reg [31:0] ram [0:`RAM_WORDS-1];
  wire [127:0] instruction = rom[first+pc];
  wire device = port_space || address >= `RAM_WORDS*4;
  wire [31:0] port_id = port_space ? address : (address-4096)>>2;
  wire [31:0] bus_data = device ? (port_id==0 ? input_a : input_b) : ram[address>>2];
  cpu core(.clk(clk),.reset(reset),.entry(entry),.opcode(instruction[127:96]),.rd(instruction[95:64]),
           .rs(instruction[63:32]),.field(instruction[31:0]),.bus_data(bus_data),.pc(pc),
           .address(address),.store_data(store_data),.read_bus(read_bus),.write_bus(write_bus),
           .port_space(port_space),.illegal(illegal),.retire(retire));
  integer fd,c,j,cycles,retired,events,stores;
  initial begin
    $readmemh("../rom",rom); $readmemh("../writes",writes);
    fd=$fopen("../cases","r");
    for(c=0;c<`CASES;c=c+1) begin
      if ($fscanf(fd,"%h %h %h %h %h %h %h %h %h",first,length,entry,input_a,input_b,expected,steps,start,nwrites)!=9)
        $fatal(1,"invalid input vector");
      for(j=0;j<`RAM_WORDS;j=j+1) ram[j]=0;
      reset=1; #1; clk=1; #1; clk=0; reset=0;
      cycles=0; retired=0; events=0; stores=0;
      while(pc !== 32'hffffffff) begin
        #1;
        if (pc>=length || illegal!==0 || cycles>=steps*34) $fatal(1,"invalid instruction or timeout case=%d pc=%h",c,pc);
        if (read_bus || write_bus) begin
          if (device) begin
            if (port_space !== `PORTS || (!port_space && (address<4096 || address>4104 || address[1:0]!=0)) ||
                port_id !== events || (events<2 ? !read_bus || write_bus : events!=2 || !write_bus || read_bus || store_data!==expected))
              $fatal(1,"device mismatch case=%d pc=%h",c,pc);
            events=events+1;
          end else begin
            if(address[1:0]!==0) $fatal(1,"unaligned access");
            if(write_bus) begin
              if(stores>=nwrites || {address,store_data} !== writes[start+stores]) $fatal(1,"RAM write mismatch case=%d pc=%h",c,pc);
              ram[address>>2] <= store_data; stores=stores+1;
            end
          end
        end
        if(retire) retired=retired+1;
        cycles=cycles+1; clk=1; #1; clk=0;
      end
      if(events!=3 || retired!=steps || stores!=nwrites) $fatal(1,"incomplete trace case=%d",c);
      $display("CYCLES %0d",cycles);
    end
    $finish;
  end
endmodule
