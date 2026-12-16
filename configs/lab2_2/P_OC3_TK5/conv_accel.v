`timescale 1ns/1ps
`default_nettype none

// Lab 2.2: parameterized 2D convolution (cross-correlation) accelerator.
// Architecture variant: output-stationary register buffers with synchronous
// load port, 3-state FSM (IDLE / CALC / EMIT), but with BOTH output-channel
// parallelism P_OC and kernel-tap parallelism P_K.
// Each CALC cycle processes P_K kernel taps (flattened t = ky*K_W + kx, grouped
// in blocks of P_K) for P_OC output channels in parallel: P_K*P_OC products
// per cycle (default 5*3 = 15 multipliers) accumulated into P_OC signed 32-bit
// accumulators. For each (oy, ox, oc_base) group the number of CALC cycles is
// IN_C * ceil(K_H*K_W / P_K). Output channels are emitted in groups of P_OC
// with masking when OUT_C is not divisible by P_OC.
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
    parameter integer P_K    = 5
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

    localparam integer OUT_H  = (IN_H + 2*PAD - K_H)/STRIDE + 1;
    localparam integer OUT_W  = (IN_W + 2*PAD - K_W)/STRIDE + 1;
    localparam integer NUM_X  = IN_H*IN_W*IN_C;
    localparam integer NUM_W  = OUT_C*K_H*K_W*IN_C;
    localparam integer NTAPS  = K_H*K_W;

    localparam [1:0] S_IDLE = 2'd0;
    localparam [1:0] S_CALC = 2'd1;
    localparam [1:0] S_EMIT = 2'd2;

    // Storage arrays (not reset; upstream reloads after reset).
    reg signed [7:0] xmem [0:NUM_X-1];
    reg signed [7:0] wmem [0:NUM_W-1];

    reg [1:0] state;
    reg       busy_r;
    reg       done_r;

    integer oy, ox, oc_base, emit_p;
    integer ic, tbase;
    reg signed [31:0] acc [0:P_OC-1];

    integer j, p, ps;
    integer tj, kyj, kxj, xy_i, xw_i, xpos_c, oc_i, wpos_c, active_c;
    reg signed [7:0]  x_val   [0:P_K-1];
    reg signed [7:0]  w_val   [0:P_K*P_OC-1];
    reg signed [15:0] prod_c  [0:P_K*P_OC-1];
    reg signed [31:0] sum_c   [0:P_OC-1];
    reg signed [31:0] out_data_c;

    // Combinational datapath: per-tap input fetch, per-(tap,channel) weight
    // fetch and products, adder tree per output channel, output mux.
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

        out_data_c = acc[0];
        for (p = 1; p < P_OC; p = p + 1)
            if (emit_p == p)
                out_data_c = acc[p];
    end

    assign busy      = busy_r;
    assign done      = done_r;
    assign out_valid = (state == S_EMIT);
    assign out_data  = out_data_c;

    always @(posedge clk) begin
        if (!rst_n) begin
            // Cancel current frame; storage arrays keep their contents.
            state   <= S_IDLE;
            busy_r  <= 1'b0;
            done_r  <= 1'b0;
            oy      <= 0;
            ox      <= 0;
            ic      <= 0;
            tbase   <= 0;
            oc_base <= 0;
            emit_p  <= 0;
            for (ps = 0; ps < P_OC; ps = ps + 1)
                acc[ps] <= 32'sd0;
        end else begin
            case (state)
                S_IDLE: begin
                    done_r <= 1'b0;
                    busy_r <= 1'b0;
                    if (start) begin
                        busy_r  <= 1'b1;
                        oy      <= 0;
                        ox      <= 0;
                        ic      <= 0;
                        tbase   <= 0;
                        oc_base <= 0;
                        emit_p  <= 0;
                        for (ps = 0; ps < P_OC; ps = ps + 1)
                            acc[ps] <= 32'sd0;
                        state   <= S_CALC;
                    end else if (load_we) begin
                        if (load_sel) begin
                            if (load_addr < NUM_W)
                                wmem[load_addr] <= load_data;
                        end else begin
                            if (load_addr < NUM_X)
                                xmem[load_addr] <= load_data;
                        end
                    end
                end

                S_CALC: begin
                    for (ps = 0; ps < P_OC; ps = ps + 1)
                        acc[ps] <= acc[ps] + sum_c[ps];

                    if (ic == IN_C-1) begin
                        ic <= 0;
                        if (tbase + P_K >= NTAPS) begin
                            tbase  <= 0;
                            emit_p <= 0;
                            state  <= S_EMIT;
                        end else begin
                            tbase <= tbase + P_K;
                        end
                    end else begin
                        ic <= ic + 1;
                    end
                end

                S_EMIT: begin
                    if (out_ready) begin
                        if (emit_p == active_c - 1) begin
                            // Group finished: clear partial sums for next group.
                            for (ps = 0; ps < P_OC; ps = ps + 1)
                                acc[ps] <= 32'sd0;
                            emit_p <= 0;
                            ic     <= 0;
                            tbase  <= 0;
                            if (oc_base + P_OC >= OUT_C) begin
                                oc_base <= 0;
                                if (ox == OUT_W-1) begin
                                    ox <= 0;
                                    if (oy == OUT_H-1) begin
                                        // Final result of the frame transferred.
                                        busy_r <= 1'b0;
                                        done_r <= 1'b1;
                                        state  <= S_IDLE;
                                    end else begin
                                        oy    <= oy + 1;
                                        state <= S_CALC;
                                    end
                                end else begin
                                    ox    <= ox + 1;
                                    state <= S_CALC;
                                end
                            end else begin
                                oc_base <= oc_base + P_OC;
                                state   <= S_CALC;
                            end
                        end else begin
                            emit_p <= emit_p + 1;
                        end
                    end
                end

                default: begin
                    state  <= S_IDLE;
                    busy_r <= 1'b0;
                    done_r <= 1'b0;
                end
            endcase
        end
    end

endmodule

`default_nettype wire
