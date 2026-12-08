module adder4_registered (
    input wire clk, reset,
    input wire [3:0] a, b,
    output reg [4:0] q
);
    wire [4:0] sum5 = {1'b0, a} + {1'b0, b};
    wire [4:0] sample_d = sum5;

    always @(posedge clk)
        if (reset)
            q <= 5'd0;
        else
            q <= sample_d;
endmodule
