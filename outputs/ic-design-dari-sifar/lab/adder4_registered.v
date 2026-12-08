module adder4_registered #(
    parameter WIDTH = 4,
    parameter DEMO_TRUNCATE = 0
)(
    input wire clk, reset,
    input wire [WIDTH-1:0] a, b,
    output reg [WIDTH:0] q
);

    wire [WIDTH:0] full_sum = {1'b0, a} + {1'b0, b};
    wire [WIDTH-1:0] narrow_sum = a + b;

    always @(posedge clk) begin
        if (reset)
            q <= 0;
        else if (DEMO_TRUNCATE)
            q <= {1'b0, narrow_sum};
        else
            q <= full_sum;
    end
endmodule
