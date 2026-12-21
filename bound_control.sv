// Architecture and design
// Operand bank for a 1 KiB aligned RAM and ready single-transfer bus.
// cmd: idle, bind, get, put, add, flush, ordinary load, ordinary store.
module bound_control #(parameter bit RETAIN = 0, parameter int RAM_BYTES = 1024) (
    input logic clk, reset,
    input logic [2:0] cmd, slot,
    input logic [31:0] operand, ordinary_address, bus_data,
    output logic [31:0] address, data_out, result,
    output logic rd, wr, stall, illegal
);
    logic [7:0] valid, dirty;
    logic [7:0] tag [8];
    logic [31:0] saved [8];
    logic [2:0] owner;
    logic hit, second_phase;
    logic [31:0] pending;
    wire ordinary = cmd >= 6;
    wire [31:0] selected = ordinary ? ordinary_address : {22'b0, tag[slot], 2'b0};

    always_comb begin
        hit = 0;
        owner = 0;
        for (int i = 0; i < 8; ++i)
            if (RETAIN && dirty[i] && valid[i] && selected == {22'b0, tag[i], 2'b0}) begin
                hit = 1;
                owner = i[2:0];
            end
    end

    always_comb begin
        rd = 0; wr = 0; stall = 0; illegal = 0;
        address = selected; data_out = operand; result = hit ? saved[owner] : bus_data;
        if (!reset && cmd != 0) begin
            if (cmd == 1) begin
                if (operand >= RAM_BYTES || operand[1:0] != 0) illegal = 1;
                else if (RETAIN && dirty[slot]) begin wr = 1; data_out = saved[slot]; end
            end else if (!ordinary && !valid[slot]) illegal = 1;
            else case (cmd)
                2, 6: rd = !hit;
                3: wr = !RETAIN;
                4: if (RETAIN) rd = !hit;
                   else if (!second_phase) begin rd = 1; stall = 1; end
                   else begin wr = 1; data_out = pending; end
                5: if (hit) begin wr = 1; data_out = saved[owner]; end
                7: wr = 1;
                default: illegal = 1;
            endcase
        end
    end

    always_ff @(posedge clk) begin
        if (reset) begin valid <= 0; dirty <= 0; second_phase <= 0; end
        else if (!illegal) begin
            if (cmd == 1) begin
                valid[slot] <= 1; tag[slot] <= operand[9:2]; dirty[slot] <= 0;
            end
            if (RETAIN && (cmd == 3 || cmd == 4)) begin
                if (hit && owner != slot) dirty[owner] <= 0;
                dirty[slot] <= 1;
                saved[slot] <= cmd == 3 ? operand : result + operand;
            end
            if (hit && (cmd == 5 || cmd == 7)) dirty[owner] <= 0;
            if (!RETAIN && cmd == 4) begin
                second_phase <= !second_phase;
                if (!second_phase) pending <= bus_data + operand;
            end
        end
    end
endmodule
