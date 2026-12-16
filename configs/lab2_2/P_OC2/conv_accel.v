`timescale 1ns/1ps
`default_nettype none

// Lab 2.2: parameterized 2D convolution (cross-correlation) accelerator.
// Architecture: output-stationary register buffers with synchronous load port,
// 3-state FSM (IDLE / CALC / EMIT), one MAC step per cycle computing P_OC
// output channels in parallel (shared input read, P_OC weight reads and
// P_OC signed 32-bit accumulators). Output channels are emitted in groups of
// P_OC with masking when OUT_C is not divisible by P_OC.
module conv_accel #(
    parameter integer IN_H   = 5,
    parameter integer IN_W   = 6,
    parameter integer IN_C   = 2,
    parameter integer OUT_C  = 3,
    parameter integer K_H    = 3,
    parameter integer K_W    = 3,
    parameter integer STRIDE = 1,
    parameter integer PAD    = 1,
    parameter integer P_OC   = 2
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

    localparam [1:0] S_IDLE = 2'd0;
    localparam [1:0] S_CALC = 2'd1;
    localparam [1:0] S_EMIT = 2'd2;

    // Storage arrays (not reset; upstream reloads after reset).
    reg signed [7:0] xmem [0:NUM_X-1];
    reg signed [7:0] wmem [0:NUM_W-1];

    reg [1:0] state;
    reg       busy_r;
    reg       done_r;

    integer oy, ox, ky, kx, ic, oc_base, emit_p;
    reg signed [31:0] acc [0:P_OC-1];

    integer pc, ps;
    integer xy_i, xw_i, xpos_c, oc_i, active_c;
    reg signed [7:0]  x_val_c;
    reg signed [7:0]  w_val  [0:P_OC-1];
    reg signed [15:0] prod_c [0:P_OC-1];
    reg signed [31:0] out_data_c;

    // Combinational datapath: input fetch, weight fetch, products, output mux.
    always @(*) begin
        xy_i = oy*STRIDE + ky - PAD;
        xw_i = ox*STRIDE + kx - PAD;
        if (xy_i >= 0 && xy_i < IN_H && xw_i >= 0 && xw_i < IN_W)
            xpos_c = (xy_i*IN_W + xw_i)*IN_C + ic;
        else
            xpos_c = -1;

        if (xpos_c >= 0)
            x_val_c = xmem[xpos_c];
        else
            x_val_c = 8'sd0;

        for (pc = 0; pc < P_OC; pc = pc + 1) begin
            oc_i = oc_base + pc;
            if (oc_i < OUT_C)
                w_val[pc] = wmem[((oc_i*K_H + ky)*K_W + kx)*IN_C + ic];
            else
                w_val[pc] = 8'sd0;
            prod_c[pc] = x_val_c * w_val[pc];
        end

        active_c = OUT_C - oc_base;
        if (active_c > P_OC)
            active_c = P_OC;

        out_data_c = acc[0];
        for (pc = 1; pc < P_OC; pc = pc + 1)
            if (emit_p == pc)
                out_data_c = acc[pc];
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
            ky      <= 0;
            kx      <= 0;
            ic      <= 0;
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
                        ky      <= 0;
                        kx      <= 0;
                        ic      <= 0;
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
                        acc[ps] <= acc[ps] + prod_c[ps];

                    if (ic == IN_C-1) begin
                        ic <= 0;
                        if (kx == K_W-1) begin
                            kx <= 0;
                            if (ky == K_H-1) begin
                                ky     <= 0;
                                emit_p <= 0;
                                state  <= S_EMIT;
                            end else begin
                                ky <= ky + 1;
                            end
                        end else begin
                            kx <= kx + 1;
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
                            ky     <= 0;
                            kx     <= 0;
                            ic     <= 0;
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
