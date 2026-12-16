`timescale 1ns/100ps
`default_nettype none

module mem_stage (
    input wire clock,
    input wire reset,
    input wire [63:0] ex_mem_rega,
    input wire [63:0] ex_mem_alu_result,
    input wire ex_mem_rd_mem,
    input wire ex_mem_wr_mem,
    input wire ex_mem_pre_issued,
    input wire [3:0] ex_mem_pre_tag,
    input wire [63:0] Dmem2proc_data,
    input wire [3:0] Dmem2proc_tag,
    input wire [3:0] Dmem2proc_response,
    output wire [63:0] mem_result_out,
    output wire mem_stall_out,
    output wire [1:0] proc2Dmem_command,
    output wire [63:0] proc2Dmem_addr,
    output wire [63:0] proc2Dmem_data
);

    localparam S_IDLE = 1'b0;
    localparam S_WAIT = 1'b1;

    reg state;
    reg [3:0] tag;

    wire is_mem = ex_mem_rd_mem | ex_mem_wr_mem;

    // Only present a request in MEM when EX did not already issue it.
    wire req = (state == S_IDLE) && is_mem && !ex_mem_pre_issued;

    assign proc2Dmem_command = req ? (ex_mem_rd_mem ? `BUS_LOAD : `BUS_STORE) : `BUS_NONE;
    assign proc2Dmem_addr    = {ex_mem_alu_result[63:3], 3'b000};
    assign proc2Dmem_data    = ex_mem_rega;

    wire accepted = req && (Dmem2proc_response != 4'd0);

    // Pre-issued memory op: the request was accepted on the bus during its EX
    // cycle (or while it waited in EX), so the tag is carried with EX/MEM.
    wire pre_wait = (state == S_IDLE) && is_mem && ex_mem_pre_issued;
    wire waiting  = (state == S_WAIT) || pre_wait;
    wire [3:0] wait_tag = (state == S_WAIT) ? tag : ex_mem_pre_tag;
    wire data_ready = waiting && (wait_tag != 4'd0) && (Dmem2proc_tag == wait_tag);
    wire pre_store_done = pre_wait && ex_mem_wr_mem;
    wire done = pre_store_done || (accepted && ex_mem_wr_mem) || data_ready;

    assign mem_stall_out  = is_mem && !done;
    assign mem_result_out = ex_mem_rd_mem ? Dmem2proc_data : ex_mem_alu_result;

    always @(posedge clock) begin
        if (reset) begin
            state <= S_IDLE;
            tag   <= 4'd0;
        end else begin
            case (state)
                S_IDLE: begin
                    if (pre_wait && ex_mem_rd_mem) begin
                        if (data_ready) begin
                            state <= S_IDLE;
                            tag   <= 4'd0;
                        end else begin
                            state <= S_WAIT;
                            tag   <= ex_mem_pre_tag;
                        end
                    end else if (accepted && ex_mem_rd_mem) begin
                        state <= S_WAIT;
                        tag   <= Dmem2proc_response;
                    end
                end
                S_WAIT: begin
                    if (data_ready) begin
                        state <= S_IDLE;
                        tag   <= 4'd0;
                    end
                end
            endcase
        end
    end

endmodule

`default_nettype wire
