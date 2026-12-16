`timescale 1ns/1ps
`default_nettype none

// -----------------------------------------------------------------------------
// Hidden/exotic parameter verification testbench for conv_accel (P_OC=1).
// Self-contained; drives only the public DUT interface and prints one line
// per delivered output beat so a Python golden model can check every value.
//
// Deterministic data formula (implemented identically in golden.py):
//   val(idx, seed) = ((idx*37 + seed*11) % 251) - 125
//   X[i] = gen_val(i, SEED_X), W[i] = gen_val(i, SEED_W)
//   load order: weights 0..NUM_W-1, then inputs 0..NUM_X-1.
//
// Parameterization via preprocessor macros (defaults = public C03 dims):
//   P_IN_H P_IN_W P_IN_C P_OUT_C P_K_H P_K_W P_STRIDE P_PAD
//   P_SEED_X P_SEED_W
// Plusarg +bp enables periodic out_ready backpressure (2 stall cycles out of
// every 5); default is out_ready=1 throughout.
// -----------------------------------------------------------------------------

`ifndef P_IN_H
  `define P_IN_H 5
`endif
`ifndef P_IN_W
  `define P_IN_W 6
`endif
`ifndef P_IN_C
  `define P_IN_C 2
`endif
`ifndef P_OUT_C
  `define P_OUT_C 3
`endif
`ifndef P_K_H
  `define P_K_H 3
`endif
`ifndef P_K_W
  `define P_K_W 3
`endif
`ifndef P_STRIDE
  `define P_STRIDE 1
`endif
`ifndef P_PAD
  `define P_PAD 1
`endif
`ifndef P_SEED_X
  `define P_SEED_X 3
`endif
`ifndef P_SEED_W
  `define P_SEED_W 7
`endif

module tb_hidden;

    localparam integer IN_H   = `P_IN_H;
    localparam integer IN_W   = `P_IN_W;
    localparam integer IN_C   = `P_IN_C;
    localparam integer OUT_C  = `P_OUT_C;
    localparam integer K_H    = `P_K_H;
    localparam integer K_W    = `P_K_W;
    localparam integer STRIDE = `P_STRIDE;
    localparam integer PAD    = `P_PAD;
    localparam integer P_OC   = 1;
    localparam integer SEED_X = `P_SEED_X;
    localparam integer SEED_W = `P_SEED_W;

    localparam integer OUT_H = (IN_H + 2*PAD - K_H)/STRIDE + 1;
    localparam integer OUT_W = (IN_W + 2*PAD - K_W)/STRIDE + 1;
    localparam integer NUM_X = IN_H*IN_W*IN_C;
    localparam integer NUM_W = OUT_C*K_H*K_W*IN_C;
    localparam integer NUM_OUT = OUT_H*OUT_W*OUT_C;
    localparam integer MAX_CYCLES = 100000;

    reg clk;
    initial clk = 1'b0;
    always #5 clk = ~clk;

    reg rst_n, load_we, load_sel, start, out_ready;
    reg [15:0] load_addr;
    reg signed [7:0] load_data;
    wire busy, done, out_valid;
    wire signed [31:0] out_data;

    conv_accel #(
        .IN_H(IN_H), .IN_W(IN_W), .IN_C(IN_C), .OUT_C(OUT_C),
        .K_H(K_H), .K_W(K_W), .STRIDE(STRIDE), .PAD(PAD), .P_OC(P_OC)
    ) dut (
        .clk(clk), .rst_n(rst_n), .load_we(load_we), .load_sel(load_sel),
        .load_addr(load_addr), .load_data(load_data), .start(start),
        .busy(busy), .done(done), .out_valid(out_valid),
        .out_ready(out_ready), .out_data(out_data)
    );

    integer errors;
    integer bp_mode;
    reg signed [31:0] held_data;

    function automatic integer gen_val(input integer idx, input integer seed);
        integer t;
        begin
            t = (idx*37 + seed*11) % 251;
            gen_val = t - 125;
        end
    endfunction

    task automatic fail(input string msg);
        begin
            errors = errors + 1;
            $display("[ERROR] t=%0t %0s", $time, msg);
        end
    endtask

    task automatic check_idle(input string where);
        begin
            if (busy !== 1'b0 || done !== 1'b0 || out_valid !== 1'b0)
                fail($sformatf("%0s: expected idle busy=0 done=0 out_valid=0, got busy=%b done=%b out_valid=%b",
                               where, busy, done, out_valid));
        end
    endtask

    task automatic load_word(input integer sel, input integer addr, input integer value);
        begin
            @(negedge clk);
            start = 1'b0;
            load_we = 1'b1;
            load_sel = sel[0];
            load_addr = addr[15:0];
            load_data = value[7:0];
            @(posedge clk);
            #1;
            check_idle($sformatf("after load sel=%0d addr=%0d", sel, addr));
        end
    endtask

    integer i;
    integer cycle;
    integer received;
    integer stalls;
    reg last_beat;
    reg was_stalled;
    reg frame_done;

    initial begin
        errors       = 0;
        bp_mode      = $test$plusargs("bp") ? 1 : 0;
        rst_n        = 1'b0;
        load_we      = 1'b0;
        load_sel     = 1'b0;
        load_addr    = 16'd0;
        load_data    = 8'sd0;
        start        = 1'b0;
        out_ready    = 1'b0;
        held_data    = 32'sd0;
        was_stalled  = 1'b0;
        last_beat    = 1'b0;
        frame_done   = 1'b0;
        received     = 0;
        stalls       = 0;
        cycle        = 0;

        $display("[CASE] IN_H=%0d IN_W=%0d IN_C=%0d OUT_C=%0d K_H=%0d K_W=%0d STRIDE=%0d PAD=%0d P_OC=%0d OUT_H=%0d OUT_W=%0d NUM_X=%0d NUM_W=%0d NUM_OUT=%0d SEED_X=%0d SEED_W=%0d BP=%0d",
                 IN_H, IN_W, IN_C, OUT_C, K_H, K_W, STRIDE, PAD, P_OC,
                 OUT_H, OUT_W, NUM_X, NUM_W, NUM_OUT, SEED_X, SEED_W, bp_mode);

        // Reset: two rising edges with rst_n=0.
        repeat (2) begin
            @(posedge clk);
            #1;
            check_idle("during reset");
        end
        @(negedge clk);
        rst_n = 1'b1;

        // Load full tensors in natural address order.
        for (i = 0; i < NUM_W; i = i + 1)
            load_word(1, i, gen_val(i, SEED_W));
        for (i = 0; i < NUM_X; i = i + 1)
            load_word(0, i, gen_val(i, SEED_X));

        // Start pulse (one cycle).
        @(negedge clk);
        start = 1'b1;
        load_we = 1'b0;
        out_ready = 1'b0;
        #4;
        check_idle("before start edge");
        @(posedge clk);
        #1;
        if (busy !== 1'b1 || done !== 1'b0 || out_valid !== 1'b0)
            fail($sformatf("start not accepted: busy=%b done=%b out_valid=%b (expected 1 0 0)",
                           busy, done, out_valid));

        // Collect all output beats in order.
        for (cycle = 0; cycle < MAX_CYCLES && !frame_done && errors < 20; cycle = cycle + 1) begin
            @(negedge clk);
            start = 1'b0;
            load_we = 1'b0;
            if (bp_mode)
                out_ready = ((cycle % 5) >= 2);  // 2 stall cycles, 3 ready cycles
            else
                out_ready = 1'b1;
            #4;
            if (busy !== 1'b1 || done !== 1'b0)
                fail($sformatf("cycle %0d pre-edge: busy=%b done=%b (received %0d/%0d)",
                               cycle, busy, done, received, NUM_OUT));
            if (out_valid !== 1'b0 && out_valid !== 1'b1)
                fail($sformatf("cycle %0d out_valid=%b is X/Z", cycle, out_valid));
            if (was_stalled && (out_valid !== 1'b1 || out_data !== held_data))
                fail($sformatf("cycle %0d stall violated: out_valid=%b out_data=%0d held=%0d",
                               cycle, out_valid, $signed(out_data), held_data));
            if (out_valid === 1'b1) begin
                if (received >= NUM_OUT)
                    fail($sformatf("cycle %0d extra out_valid beat beyond NUM_OUT=%0d",
                                   cycle, NUM_OUT));
                if (out_ready === 1'b1) begin
                    // Actual handshake: one [BEAT] line per transferred result.
                    $display("[BEAT] idx=%0d val=%0d hex=%08h", received, $signed(out_data), out_data);
                    received = received + 1;
                    last_beat = (received == NUM_OUT);
                    frame_done = last_beat;
                end else begin
                    held_data = out_data;
                    stalls = stalls + 1;
                    $display("[STALL] idx=%0d val=%0d", received, $signed(out_data));
                end
            end
            was_stalled = (out_valid === 1'b1) && (out_ready === 1'b0);
            @(posedge clk);
            #1;
            if (last_beat) begin
                if (busy !== 1'b0 || done !== 1'b1 || out_valid !== 1'b0)
                    fail($sformatf("after last transfer: busy=%b done=%b out_valid=%b (expected 0 1 0)",
                                   busy, done, out_valid));
            end else begin
                if (busy !== 1'b1 || done !== 1'b0)
                    fail($sformatf("cycle %0d post-edge: busy=%b done=%b (expected 1 0, received %0d/%0d)",
                                   cycle, busy, done, received, NUM_OUT));
            end
        end

        if (!frame_done) begin
            fail($sformatf("frame did not finish within %0d cycles: received %0d/%0d outputs",
                           MAX_CYCLES, received, NUM_OUT));
        end else begin
            // done must be a one-cycle pulse: it clears on the next rising edge.
            @(negedge clk);
            start = 1'b0;
            load_we = 1'b0;
            out_ready = 1'b1;
            @(posedge clk);
            #1;
            check_idle("after done pulse");
            // Stay idle one more cycle.
            @(negedge clk);
            start = 1'b0;
            load_we = 1'b0;
            out_ready = 1'b1;
            @(posedge clk);
            #1;
            check_idle("idle after frame");
        end

        $display("[SUMMARY] received=%0d expected=%0d stalls=%0d cycles=%0d errors=%0d",
                 received, NUM_OUT, stalls, cycle, errors);
        if (errors == 0 && received == NUM_OUT && frame_done)
            $display("[RESULT] PASS");
        else
            $display("[RESULT] FAIL");
        $finish;
    end

endmodule

`default_nettype wire
