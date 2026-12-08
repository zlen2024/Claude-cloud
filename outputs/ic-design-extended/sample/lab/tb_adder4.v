`timescale 1ns/1ps
module tb_adder4;
    reg clk = 0, reset = 1;
    reg [3:0] a = 0, b = 0;
    wire [4:0] q;
    integer i, j;
    adder4_registered dut(clk, reset, a, b, q);
    always #5 clk = ~clk;

    task check;
        input integer left_val, right_val;
        integer expected_int;
        reg [4:0] expected, previous;
        begin
            expected_int = left_val + right_val;
            expected = expected_int;
            @(negedge clk);
            previous = q;
            reset = 0;
            a = left_val;
            b = right_val;
            #1;
            if (q !== previous)
                $fatal(1, "FAIL: Q berubah sebelum tepi menaik");
            @(posedge clk);
            #1;
            if (q !== expected)
                $fatal(1, "FAIL t=%0t expected=%05b got=%05b A=%04b B=%04b",
                       $time, expected, q, a, b);
            else if (!$test$plusargs("SEMUA") || (left_val == 15 && right_val == 1))
                $display("PASS t=%0t A=%04b B=%04b Q=%05b", $time, a, b, q);
        end
    endtask

    initial begin
        $timeformat(-9, 0, " ns", 0);
        if ($test$plusargs("GAGAL"))
            $dumpfile("gagal.vcd");
        else
            $dumpfile("lulus.vcd");
        $dumpvars(0, tb_adder4);
        @(posedge clk);
        #1;
        if (q !== 0) $fatal(1, "FAIL: reset awal");
        check(5, 3);
        check(15, 1);

        // Reset while the stored result and combinational input are nonzero.
        @(negedge clk);
        reset = 1;
        a = 4'd7;
        b = 4'd1;
        #1;
        if (q !== 5'b10000)
            $fatal(1, "FAIL reset t=%0t Q berubah tanpa tepi: %05b", $time, q);
        @(posedge clk);
        #1;
        if (q !== 5'b00000)
            $fatal(1, "FAIL reset t=%0t expected=00000 got=%05b", $time, q);
        $display("PASS reset: Q tahan pada 31 ns, kosong selepas tepi 35 ns");
        if ($test$plusargs("SEMUA")) begin
            for (i = 0; i < 16; i = i + 1)
                for (j = 0; j < 16; j = j + 1)
                    check(i, j);
            $display("PASS: 256 pasangan");
        end
        $finish;
    end
endmodule
