`timescale 1ns/1ps
module tb_counter4;

    reg        clk;
    reg        rst_n;
    reg        en;
    wire [3:0] q;

    integer errors;
    integer checks;

    counter4 dut (
        .clk   (clk),
        .rst_n (rst_n),
        .en    (en),
        .q     (q)
    );

    initial clk = 1'b0;
    always #5 clk = ~clk;

    task check;
        input [3:0] exp;
        input [8*16-1:0] name;
        begin
            checks = checks + 1;
            if (q !== exp) begin
                errors = errors + 1;
                $display("FAIL  [%0s] @%0t: q=%b expected=%b", name, $time, q, exp);
            end else begin
                $display("pass  [%0s] @%0t: q=%b", name, $time, q);
            end
        end
    endtask

    initial begin
        errors = 0;
        checks = 0;

        rst_n = 1'b0;
        en    = 1'b0;
        #12;
        check(4'h0, "reset");
        rst_n = 1'b1;

        repeat (3) @(negedge clk);
        check(4'h0, "hold_en0");

        en = 1'b1;
        @(negedge clk); check(4'h1, "count1");
        @(negedge clk); check(4'h2, "count2");
        @(negedge clk); check(4'h3, "count3");

        en = 1'b0;
        @(negedge clk); check(4'h3, "pause");

        en = 1'b1;
        @(negedge clk); check(4'h4, "count4");
        repeat (11) @(negedge clk);
        check(4'hF, "countF");
        @(negedge clk); check(4'h0, "wrap0");
        @(negedge clk); check(4'h1, "wrap1");

        @(negedge clk);
        #2 rst_n = 1'b0;
        #1 check(4'h0, "async_rst");
        rst_n = 1'b1;

        $display("----------------------------------");
        if (errors == 0)
            $display("RESULT: PASS (%0d checks)", checks);
        else
            $display("RESULT: FAIL (%0d errors / %0d checks)", errors, checks);
        $display("----------------------------------");
        $finish;
    end
endmodule
