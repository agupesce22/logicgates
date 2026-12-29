module fir_folded (
    input  logic              clk,
    input  logic              rst_n,
    input  logic signed [7:0] x_in,
    output logic signed [7:0] y_out
);

    localparam logic signed [9:0] H0 = 10'sd3;
    localparam logic signed [9:0] H1 = -10'sd7;
    localparam logic signed [9:0] H2 = -10'sd26;
    localparam logic signed [9:0] H3 = 10'sd133;
    localparam logic signed [9:0] H4 = 10'sd305;

    logic signed [7:0]  x0, x1, x2, x3, x4, x5, x6, x7, x8;
    logic signed [8:0]  pre0, pre1, pre2, pre3;
    logic signed [18:0] p0, p1, p2, p3;
    logic signed [17:0] p4;
    logic signed [17:0] acc;
    logic signed [17:0] acc_rnd;
    logic signed [8:0]  y_shift;
    logic signed [7:0]  y_low;
    logic signed [7:0]  y_sat;

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            x0 <= '0;
            x1 <= '0;
            x2 <= '0;
            x3 <= '0;
            x4 <= '0;
            x5 <= '0;
            x6 <= '0;
            x7 <= '0;
            x8 <= '0;
        end else begin
            x0 <= x_in;
            x1 <= x0;
            x2 <= x1;
            x3 <= x2;
            x4 <= x3;
            x5 <= x4;
            x6 <= x5;
            x7 <= x6;
            x8 <= x7;
        end
    end

    assign pre0 = 9'(x0) + 9'(x8);
    assign pre1 = 9'(x1) + 9'(x7);
    assign pre2 = 9'(x2) + 9'(x6);
    assign pre3 = 9'(x3) + 9'(x5);

    assign p0 = pre0 * H0;
    assign p1 = pre1 * H1;
    assign p2 = pre2 * H2;
    assign p3 = pre3 * H3;
    assign p4 = x4   * H4;

    assign acc = 18'(p0) + 18'(p1) + 18'(p2) + 18'(p3) + p4;

    assign acc_rnd = acc + 18'sd256;
    assign y_shift = 9'(acc_rnd >>> 9);
    assign y_low   = y_shift[7:0];

    always_comb begin
        if (y_shift > 9'sd127) begin
            y_sat = 8'sd127;
        end else if (y_shift < -9'sd128) begin
            y_sat = -8'sd128;
        end else begin
            y_sat = y_low;
        end
    end

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            y_out <= '0;
        end else begin
            y_out <= y_sat;
        end
    end

endmodule
