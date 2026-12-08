`timescale 1ns/1ps
module tb_adder4;
    parameter WIDTH = 4;
    parameter DEMO_TRUNCATE = 0;
    localparam LIMIT = 1 << WIDTH;
    reg clk = 0, reset = 1;
    reg [WIDTH-1:0] a = 0, b = 0;
    wire [WIDTH:0] q;
    reg [WIDTH:0] previous;
    integer i, j;
`ifdef POST_SYNTH
    adder4_registered dut(.clk(clk), .reset(reset), .a(a), .b(b), .q(q));
`else
    adder4_registered #(.WIDTH(WIDTH), .DEMO_TRUNCATE(DEMO_TRUNCATE))
        dut(.clk(clk), .reset(reset), .a(a), .b(b), .q(q));
`endif

    always #5 clk = ~clk;

    task check_sum;
        input integer value_a, value_b;
        reg [WIDTH:0] expected;
        begin
            @(negedge clk);
            previous = q;
            reset = 0;
            a = value_a;
            b = value_b;
            expected = value_a + value_b;
            #1;
            if (q !== previous)
                $fatal(1, "Q berubah sebelum tepi menaik");
            @(posedge clk);
            #1;
            if (q !== expected)
                $fatal(1, "A=%0d B=%0d expected=%0d got=%0d",
                       a, b, expected, q);
        end
    endtask

    initial begin
        $dumpfile("gelombang.vcd");
        $dumpvars(0, tb_adder4);
        @(posedge clk);
        #1;
        if (q !== 0) $fatal(1, "Reset awal gagal");
        check_sum(LIMIT-1, 1);
        for (i = 0; i < LIMIT; i = i+1)
            for (j = 0; j < LIMIT; j = j+1)
                check_sum(i, j);
        @(negedge clk);
        previous = q;
        reset = 1;
        #1;
        if (q !== previous) $fatal(1, "Reset bukan segerak");
        @(posedge clk);
        #1;
        if (q !== 0) $fatal(1, "Reset akhir gagal");
        $display("PASS: %0d pasangan", LIMIT*LIMIT);
        $finish;
    end
endmodule
