`timescale 1ns/1ps
module tb_adder4;
    reg clk = 0, reset = 1;
    reg [3:0] a = 0, b = 0;
    wire [4:0] q;
    adder4_registered dut(clk, reset, a, b, q);
    always #5 clk = ~clk;

    initial begin
        $timeformat(-9, 0, " ns", 0);
        $dumpfile("banding.vcd");
        $dumpvars(0, tb_adder4);
        @(negedge clk);
        reset = 0;
        a = 4'd5;
        b = 4'd3;
        @(posedge clk);
        #1;
        if (q !== 5'b01000)
            $fatal(1, "FAIL t=%0t expected=01000 got=%05b", $time, q);
        $display("PASS t=%0t A=%04b B=%04b Q=%05b", $time, a, b, q);

        @(negedge clk);
        a = 4'd15;
        b = 4'd1;
        @(posedge clk);
        #1;
        if (q !== 5'b10000)
            $fatal(1, "FAIL t=%0t expected=10000 got=%05b A=%04b B=%04b", $time, q, a, b);
        $display("PASS t=%0t A=%04b B=%04b Q=%05b", $time, a, b, q);
        $finish;
    end
endmodule
