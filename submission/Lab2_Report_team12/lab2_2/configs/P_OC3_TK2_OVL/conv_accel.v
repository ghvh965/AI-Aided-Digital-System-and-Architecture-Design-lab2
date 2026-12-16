`timescale 1ns/1ps
`default_nettype none

// Lab 2.2: parameterized 2D convolution (cross-correlation) accelerator.
// Architecture variant P_OC3_TK2_OVL: output-stationary with P_OC output-channel
// parallelism and P_K kernel-tap parallelism, PLUS double-buffered (ping-pong)
// accumulator banks so that EMIT of result group g overlaps CALC of group g+1.
//
// Structure:
//   - CALC engine: iterates result groups in [oy][ox][oc_base] order. Group k is
//     accumulated into bank (k mod 2). A bank is busy from the cycle its group's
//     CALC completes until the final output handshake of that group's EMIT.
//     If the target bank is still busy (downstream backpressure stalled EMIT),
//     CALC freezes (counters and accumulators hold, no accumulation happens).
//   - EMIT engine: emits the oldest completed group from bank (emit_bank) in
//     order emit_p = 0..active-1, holding out_valid/out_data while out_ready=0.
//   - Ordering: groups are computed in order and banks alternate in the same
//     order, so EMIT always delivers results strictly in [oy][ox][oc] order.
//   - Shortcut: when CALC completes a group into the bank that is next to emit
//     and EMIT is idle, EMIT starts on the following cycle with no bubble.
module conv_accel #(
    parameter integer IN_H   = 5,
    parameter integer IN_W   = 6,
    parameter integer IN_C   = 2,
    parameter integer OUT_C  = 3,
    parameter integer K_H    = 3,
    parameter integer K_W    = 3,
    parameter integer STRIDE = 1,
    parameter integer PAD    = 1,
    parameter integer P_OC   = 3,
    parameter integer P_K    = 2
) (
    input  wire               clk,
    input  wire               rst_n,      // Synchronous, active-low reset

    input  wire               load_we,
    input  wire               load_sel,   // 0: input [y][x][ic]; 1: weight [oc][ky][kx][ic]
    input  wire        [15:0] load_addr,
    input  wire signed  [7:0] load_data,

    input  wire               start,
    output wire               busy,
    output wire               done,       // One-cycle pulse immediately after the final transfer edge

    output wire               out_valid,
    input  wire               out_ready,
    output wire signed [31:0] out_data    // Output order: [oy][ox][oc]
);

    localparam integer OUT_H   = (IN_H + 2*PAD - K_H)/STRIDE + 1;
    localparam integer OUT_W   = (IN_W + 2*PAD - K_W)/STRIDE + 1;
    localparam integer NUM_X   = IN_H*IN_W*IN_C;
    localparam integer NUM_W   = OUT_C*K_H*K_W*IN_C;
    localparam integer NTAPS   = K_H*K_W;
    localparam integer NB_OC   = (OUT_C + P_OC - 1)/P_OC;
    localparam integer NGROUPS = OUT_H*OUT_W*NB_OC;

    // Storage arrays (not reset; upstream reloads after reset).
    reg signed [7:0] xmem [0:NUM_X-1];
    reg signed [7:0] wmem [0:NUM_W-1];

    reg        busy_r;
    reg        done_r;

    // Pending-bank flags: full[b]=1 means bank b holds a completed group that
    // has not finished being emitted yet (including while it is being emitted).
    reg [1:0]  full;

    // CALC engine state
    reg        calc_active;
    reg        calc_bank;
    integer    calc_left;
    integer    oy, ox, oc_base, ic, tbase;

    // EMIT engine state
    reg        emit_busy;
    reg        emit_bank;
    integer    emit_p;
    integer    emit_left;
    reg [15:0] bank_last0, bank_last1; // last emit_p index for each bank's group

    // Two accumulator banks
    reg signed [31:0] accA [0:P_OC-1];
    reg signed [31:0] accB [0:P_OC-1];

    integer j, p, ps;
    integer tj, kyj, kxj, xy_i, xw_i, xpos_c, oc_i, wpos_c, active_c;
    reg signed [7:0]  x_val   [0:P_K-1];
    reg signed [7:0]  w_val   [0:P_K*P_OC-1];
    reg signed [15:0] prod_c  [0:P_K*P_OC-1];
    reg signed [31:0] sum_c   [0:P_OC-1];
    reg signed [31:0] out_data_c;

    // Combinational datapath: per-tap input fetch, per-(tap,channel) weight
    // fetch and products, adder tree per output channel (for the group being
    // accumulated by CALC), and output mux from the bank being emitted.
    always @(*) begin
        for (p = 0; p < P_OC; p = p + 1)
            sum_c[p] = 32'sd0;

        for (j = 0; j < P_K; j = j + 1) begin
            tj  = tbase + j;
            kyj = tj / K_W;
            kxj = tj % K_W;

            xy_i = oy*STRIDE + kyj - PAD;
            xw_i = ox*STRIDE + kxj - PAD;
            if (tj < NTAPS && xy_i >= 0 && xy_i < IN_H && xw_i >= 0 && xw_i < IN_W)
                xpos_c = (xy_i*IN_W + xw_i)*IN_C + ic;
            else
                xpos_c = -1;

            if (xpos_c >= 0)
                x_val[j] = xmem[xpos_c];
            else
                x_val[j] = 8'sd0;

            for (p = 0; p < P_OC; p = p + 1) begin
                oc_i = oc_base + p;
                if (tj < NTAPS && oc_i < OUT_C)
                    wpos_c = ((oc_i*K_H + kyj)*K_W + kxj)*IN_C + ic;
                else
                    wpos_c = -1;

                if (wpos_c >= 0)
                    w_val[j*P_OC + p] = wmem[wpos_c];
                else
                    w_val[j*P_OC + p] = 8'sd0;

                prod_c[j*P_OC + p] = x_val[j] * w_val[j*P_OC + p];
                sum_c[p] = sum_c[p] + prod_c[j*P_OC + p];
            end
        end

        active_c = OUT_C - oc_base;
        if (active_c > P_OC)
            active_c = P_OC;

        out_data_c = emit_bank ? accB[0] : accA[0];
        for (p = 1; p < P_OC; p = p + 1)
            if (emit_p == p)
                out_data_c = emit_bank ? accB[p] : accA[p];
    end

    assign busy      = busy_r;
    assign done      = done_r;
    assign out_valid = emit_busy;
    assign out_data  = out_data_c;

    wire calc_bank_busy = calc_bank ? full[1] : full[0];
    wire emit_bank_full = emit_bank ? full[1] : full[0];

    always @(posedge clk) begin
        if (!rst_n) begin
            // Cancel current frame (both banks / emit state); storage arrays keep contents.
            busy_r      <= 1'b0;
            done_r      <= 1'b0;
            full        <= 2'b00;
            calc_active <= 1'b0;
            calc_bank   <= 1'b0;
            calc_left   <= 0;
            emit_busy   <= 1'b0;
            emit_bank   <= 1'b0;
            emit_p      <= 0;
            emit_left   <= 0;
            bank_last0  <= 16'd0;
            bank_last1  <= 16'd0;
            oy          <= 0;
            ox          <= 0;
            oc_base     <= 0;
            ic          <= 0;
            tbase       <= 0;
            for (ps = 0; ps < P_OC; ps = ps + 1) begin
                accA[ps] <= 32'sd0;
                accB[ps] <= 32'sd0;
            end
        end else if (!busy_r) begin
            done_r <= 1'b0;
            if (start) begin
                busy_r      <= 1'b1;
                full        <= 2'b00;
                calc_active <= 1'b1;
                calc_bank   <= 1'b0;
                calc_left   <= NGROUPS;
                emit_busy   <= 1'b0;
                emit_bank   <= 1'b0;
                emit_p      <= 0;
                emit_left   <= NGROUPS;
                bank_last0  <= 16'd0;
                bank_last1  <= 16'd0;
                oy          <= 0;
                ox          <= 0;
                oc_base     <= 0;
                ic          <= 0;
                tbase       <= 0;
                for (ps = 0; ps < P_OC; ps = ps + 1) begin
                    accA[ps] <= 32'sd0;
                    accB[ps] <= 32'sd0;
                end
            end else if (load_we) begin
                if (load_sel) begin
                    if (load_addr < NUM_W)
                        wmem[load_addr] <= load_data;
                end else begin
                    if (load_addr < NUM_X)
                        xmem[load_addr] <= load_data;
                end
            end
        end else begin
            // busy: CALC and EMIT engines run concurrently on separate banks.
            done_r <= 1'b0;

            // ---------------- EMIT engine ----------------
            if (emit_busy) begin
                if (out_ready) begin
                    if (emit_p == (emit_bank ? bank_last1 : bank_last0)) begin
                        // Group fully transferred: free its bank, advance to other bank.
                        full[emit_bank] <= 1'b0;
                        emit_busy       <= 1'b0;
                        emit_p          <= 0;
                        emit_bank       <= ~emit_bank;
                        emit_left       <= emit_left - 1;
                        if (emit_left == 1) begin
                            // Final result of the frame transferred.
                            busy_r <= 1'b0;
                            done_r <= 1'b1;
                        end
                    end else begin
                        emit_p <= emit_p + 1;
                    end
                end
            end else begin
                // Start emitting the next group if its bank is ready.
                if (emit_bank_full) begin
                    emit_busy <= 1'b1;
                    emit_p    <= 0;
                end
            end

            // ---------------- CALC engine ----------------
            // Stall (freeze counters/accumulators) while the target bank is
            // still occupied by a pending/ongoing EMIT.
            if (calc_active && !calc_bank_busy) begin
                if (calc_bank == 1'b0) begin
                    for (ps = 0; ps < P_OC; ps = ps + 1)
                        if (ic == 0 && tbase == 0)
                            accA[ps] <= sum_c[ps];
                        else
                            accA[ps] <= accA[ps] + sum_c[ps];
                end else begin
                    for (ps = 0; ps < P_OC; ps = ps + 1)
                        if (ic == 0 && tbase == 0)
                            accB[ps] <= sum_c[ps];
                        else
                            accB[ps] <= accB[ps] + sum_c[ps];
                end

                if (ic == IN_C-1) begin
                    if (tbase + P_K >= NTAPS) begin
                        // Group complete: hand its bank to EMIT.
                        ic     <= 0;
                        tbase  <= 0;
                        full[calc_bank] <= 1'b1;
                        if (calc_bank == 1'b0)
                            bank_last0 <= active_c - 1;
                        else
                            bank_last1 <= active_c - 1;
                        calc_left <= calc_left - 1;
                        if (calc_left == 1)
                            calc_active <= 1'b0;

                        // Advance group coordinates in [oy][ox][oc_base] order.
                        if (oc_base + P_OC >= OUT_C) begin
                            oc_base <= 0;
                            if (ox == OUT_W-1) begin
                                ox <= 0;
                                if (oy < OUT_H-1)
                                    oy <= oy + 1;
                            end else begin
                                ox <= ox + 1;
                            end
                        end else begin
                            oc_base <= oc_base + P_OC;
                        end

                        // Shortcut: emit can start next cycle with no bubble if
                        // EMIT is idle and this bank is the next one to emit.
                        if (!emit_busy && (calc_bank == emit_bank)) begin
                            emit_busy <= 1'b1;
                            emit_p    <= 0;
                        end

                        calc_bank <= ~calc_bank;
                    end else begin
                        ic    <= 0;
                        tbase <= tbase + P_K;
                    end
                end else begin
                    ic <= ic + 1;
                end
            end
        end
    end

endmodule

`default_nettype wire
