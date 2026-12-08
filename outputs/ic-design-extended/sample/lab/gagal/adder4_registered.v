module adder4_registered (
    input wire clk, reset,
    input wire [3:0] a, b,
    output reg [4:0] q
);
    wire [3:0] sum4 = a + b;
    wire [4:0] sample_d = {1'b0, sum4};

    always @(posedge clk)
        if (reset)
            q <= 5'd0;
        else
            q <= sample_d;
endmodule
