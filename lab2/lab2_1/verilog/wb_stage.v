`timescale 1ns/100ps
`default_nettype none

module wb_stage (
    input wire clock,
    input wire reset,
    input wire [63:0] mem_wb_NPC,
    input wire [63:0] mem_wb_result,
    input wire mem_wb_take_branch,
    input wire [4:0] mem_wb_dest_reg_idx,
    input wire mem_wb_valid_inst,
    input wire mem_wb_reg_write,
    input wire mem_wb_illegal,
    output wire [63:0] reg_wr_data_out,
    output wire [4:0] reg_wr_idx_out,
    output wire reg_wr_en_out
);

    assign reg_wr_data_out = mem_wb_result;
    assign reg_wr_idx_out  = mem_wb_dest_reg_idx;
    assign reg_wr_en_out   = mem_wb_valid_inst && mem_wb_reg_write &&
                             (mem_wb_dest_reg_idx != `ZERO_REG) && !mem_wb_illegal;

endmodule

`default_nettype wire
