`timescale 1ns/100ps
`default_nettype none

// ---------------------------------------------------------------------------
// Serial (non-pipelined) multi-cycle Alpha-subset core.
//
// One instruction is active at a time:
//   S_IF  : present PC to the I-cache, wait for a valid line, latch IR/NPC
//   S_EX  : decode (id_stage + regfile) and execute (ex_stage)
//   S_MEM : only for LDQ/STQ, drive the shared memory bus through mem_stage
//   S_WB  : commit the instruction and write the register file
//   S_HALT/S_ILL : terminal states for call_pal HALT / illegal instruction
//
// The external bus / cache wiring is identical to the pipelined baseline.
// ---------------------------------------------------------------------------
module pipeline (
    input wire clock,
    input wire reset,
    input wire [3:0] mem2proc_response,
    input wire [63:0] mem2proc_data,
    input wire [3:0] mem2proc_tag,
    output wire [1:0] proc2mem_command,
    output wire [63:0] proc2mem_addr,
    output wire [63:0] proc2mem_data,
    output wire [3:0] pipeline_completed_insts,
    output wire [3:0] pipeline_error_status,
    output wire [63:0] pipeline_commit_wr_data,
    output wire [4:0] pipeline_commit_wr_idx,
    output wire pipeline_commit_wr_en,
    output wire [63:0] pipeline_commit_NPC,
    output wire [63:0] if_NPC_out,
    output wire [31:0] if_IR_out,
    output wire if_valid_inst_out,
    output wire [63:0] if_id_NPC,
    output wire [31:0] if_id_IR,
    output wire if_id_valid_inst,
    output wire [63:0] id_ex_NPC,
    output wire [31:0] id_ex_IR,
    output wire id_ex_valid_inst,
    output wire [63:0] ex_mem_NPC,
    output wire [31:0] ex_mem_IR,
    output wire ex_mem_valid_inst,
    output wire [63:0] mem_wb_NPC,
    output wire [31:0] mem_wb_IR,
    output wire mem_wb_valid_inst
);

    // ---------------- serial core FSM ----------------
    localparam [2:0] S_IF   = 3'd0;
    localparam [2:0] S_EX   = 3'd1;
    localparam [2:0] S_MEM  = 3'd2;
    localparam [2:0] S_WB   = 3'd3;
    localparam [2:0] S_HALT = 3'd4;
    localparam [2:0] S_ILL  = 3'd5;

    reg [2:0]  state;
    reg [63:0] pc_reg;          // PC of the instruction being processed
    reg [31:0] ir_reg;          // latched instruction
    reg [63:0] npc_reg;         // PC + 4 of the latched instruction
    reg [63:0] next_pc_reg;     // PC to fetch after this instruction commits
    reg [63:0] result_reg;      // writeback data
    reg [4:0]  dest_idx_reg;
    reg        dest_we_reg;
    reg [63:0] mem_addr_reg;    // effective address for LDQ/STQ
    reg [63:0] store_data_reg;  // Ra value for STQ
    reg        mem_rd_reg;
    reg        mem_wr_reg;

    // ---------------- cache / bus wires ----------------
    wire [1:0]  imem_command;
    wire [63:0] imem_addr;
    wire [63:0] icache_line;
    wire        icache_valid;
    wire [63:0] cachemem_data;
    wire        cachemem_valid;
    wire [6:0]  current_index;
    wire [21:0] current_tag;
    wire [6:0]  last_index;
    wire [21:0] last_tag;
    wire        data_write_enable;
    wire        cachemem_wr_en;
    wire [3:0]  imem_resp_gated;
    wire [63:0] imem_data_w;
    wire [3:0]  imem_tag_w;

    wire [1:0]  dmem_command;
    wire [63:0] dmem_addr;
    wire [63:0] dmem_data;
    wire [3:0]  dmem_resp_gated;

    // ---------------- decode / execute wires ----------------
    wire [63:0] id_ra_value, id_rb_value;
    wire [1:0]  id_opa_sel, id_opb_sel;
    wire [4:0]  id_dest_idx, id_alu_func;
    wire        id_rd_mem, id_wr_mem, id_ldl_mem, id_stc_mem;
    wire        id_cond_branch, id_uncond_branch, id_halt, id_cpuid, id_illegal, id_valid;
    wire        id_dest_we;
    wire [4:0]  id_rs1_idx, id_rs2_idx;
    wire        id_uses_rs1, id_uses_rs2;

    wire [63:0] wb_reg_wr_data;
    wire [4:0]  wb_reg_wr_idx;
    wire        wb_reg_wr_en;

    wire [63:0] ex_alu_result_w;
    wire        ex_take_branch_w;
    wire [63:0] ex_branch_target_w;

    wire [63:0] mem_result_w;
    wire        mem_stall_w;

    // ---------------- I-cache + cachemem ----------------
    icache icache_0 (
        .clock(clock),
        .reset(reset),
        .Imem2proc_response(imem_resp_gated),
        .Imem2proc_data(imem_data_w),
        .Imem2proc_tag(imem_tag_w),
        .proc2Icache_addr(pc_reg),
        .cachemem_data(cachemem_data),
        .cachemem_valid(cachemem_valid),
        .proc2Imem_command(imem_command),
        .proc2Imem_addr(imem_addr),
        .Icache_data_out(icache_line),
        .Icache_valid_out(icache_valid),
        .current_index(current_index),
        .current_tag(current_tag),
        .last_index(last_index),
        .last_tag(last_tag),
        .data_write_enable(data_write_enable)
    );

    cachemem128x64 cachemem_0 (
        .clock(clock),
        .reset(reset),
        .wr1_en(cachemem_wr_en),
        .wr1_tag(current_tag),
        .wr1_idx(current_index),
        .wr1_data(imem_data_w),
        .rd1_tag(current_tag),
        .rd1_idx(current_index),
        .rd1_data(cachemem_data),
        .rd1_valid(cachemem_valid)
    );

    // I-cache fill bookkeeping (same policy as baseline)
    wire imem_accept = (imem_command != `BUS_NONE) && (dmem_command == `BUS_NONE) &&
                       (mem2proc_response != 4'd0);
    reg        imem_fill_pending;
    reg [3:0]  imem_fill_tag;
    reg [28:0] imem_fill_line;

    always @(posedge clock) begin
        if (reset) begin
            imem_fill_pending <= 1'b0;
            imem_fill_tag     <= 4'd0;
            imem_fill_line    <= 29'd0;
        end else begin
            if (imem_fill_pending && (mem2proc_tag == imem_fill_tag))
                imem_fill_pending <= 1'b0;
            if (imem_accept) begin
                imem_fill_pending <= 1'b1;
                imem_fill_tag     <= mem2proc_response;
                imem_fill_line    <= imem_addr[31:3];
            end
        end
    end

    wire fill_line_match = (pc_reg[31:3] == imem_fill_line);
    assign cachemem_wr_en = data_write_enable && imem_fill_pending &&
                            (mem2proc_tag == imem_fill_tag) && fill_line_match;

    // ---------------- shared memory bus arbitration ----------------
    assign proc2mem_command = (dmem_command != `BUS_NONE) ? dmem_command : imem_command;
    assign proc2mem_addr    = (dmem_command != `BUS_NONE) ? dmem_addr : imem_addr;
    assign proc2mem_data    = (dmem_command != `BUS_NONE) ? dmem_data : 64'd0;

    assign imem_resp_gated = (imem_command != `BUS_NONE && dmem_command == `BUS_NONE) ?
                             mem2proc_response : 4'd0;
    assign imem_data_w     = mem2proc_data;
    assign imem_tag_w      = mem2proc_tag;

    assign dmem_resp_gated = (dmem_command != `BUS_NONE) ? mem2proc_response : 4'd0;

    // ---------------- ID stage (contains regfile) ----------------
    id_stage id_stage_0 (
        .clock(clock),
        .reset(reset),
        .if_id_IR(ir_reg),
        .if_id_valid_inst(state == S_EX),
        .wb_reg_wr_en_out(wb_reg_wr_en),
        .wb_reg_wr_idx_out(wb_reg_wr_idx),
        .wb_reg_wr_data_out(wb_reg_wr_data),
        .id_ra_value_out(id_ra_value),
        .id_rb_value_out(id_rb_value),
        .id_opa_select_out(id_opa_sel),
        .id_opb_select_out(id_opb_sel),
        .id_dest_reg_idx_out(id_dest_idx),
        .id_alu_func_out(id_alu_func),
        .id_rd_mem_out(id_rd_mem),
        .id_wr_mem_out(id_wr_mem),
        .id_ldl_mem_out(id_ldl_mem),
        .id_stc_mem_out(id_stc_mem),
        .id_cond_branch_out(id_cond_branch),
        .id_uncond_branch_out(id_uncond_branch),
        .id_halt_out(id_halt),
        .id_cpuid_out(id_cpuid),
        .id_illegal_out(id_illegal),
        .id_valid_inst_out(id_valid),
        .id_dest_we_out(id_dest_we),
        .id_rs1_idx_out(id_rs1_idx),
        .id_rs2_idx_out(id_rs2_idx),
        .id_uses_rs1_out(id_uses_rs1),
        .id_uses_rs2_out(id_uses_rs2)
    );

    // ---------------- EX stage ----------------
    ex_stage ex_stage_0 (
        .clock(clock),
        .reset(reset),
        .id_ex_NPC(npc_reg),
        .id_ex_IR(ir_reg),
        .id_ex_rega(id_ra_value),
        .id_ex_regb(id_rb_value),
        .id_ex_opa_select(id_opa_sel),
        .id_ex_opb_select(id_opb_sel),
        .id_ex_alu_func(id_alu_func),
        .id_ex_cond_branch(id_cond_branch),
        .id_ex_uncond_branch(id_uncond_branch),
        .ex_alu_result_out(ex_alu_result_w),
        .ex_take_branch_out(ex_take_branch_w),
        .ex_branch_target_out(ex_branch_target_w)
    );

    // ---------------- MEM stage ----------------
    mem_stage mem_stage_0 (
        .clock(clock),
        .reset(reset),
        .ex_mem_rega(store_data_reg),
        .ex_mem_alu_result(mem_addr_reg),
        .ex_mem_rd_mem((state == S_MEM) && mem_rd_reg),
        .ex_mem_wr_mem((state == S_MEM) && mem_wr_reg),
        .Dmem2proc_data(mem2proc_data),
        .Dmem2proc_tag(mem2proc_tag),
        .Dmem2proc_response(dmem_resp_gated),
        .mem_result_out(mem_result_w),
        .mem_stall_out(mem_stall_w),
        .proc2Dmem_command(dmem_command),
        .proc2Dmem_addr(dmem_addr),
        .proc2Dmem_data(dmem_data)
    );

    // ---------------- writeback / commit ----------------
    assign wb_reg_wr_idx   = dest_idx_reg;
    assign wb_reg_wr_data  = result_reg;
    assign wb_reg_wr_en    = (state == S_WB) && dest_we_reg &&
                             (dest_idx_reg != `ZERO_REG);

    assign pipeline_completed_insts = ((state == S_WB) || (state == S_HALT)) ? 4'd1 : 4'd0;
    assign pipeline_error_status    = (state == S_ILL)  ? `HALTED_ON_ILLEGAL :
                                      (state == S_HALT) ? `HALTED_ON_HALT :
                                      `NO_ERROR;
    assign pipeline_commit_wr_data  = result_reg;
    assign pipeline_commit_wr_idx   = dest_idx_reg;
    assign pipeline_commit_wr_en    = wb_reg_wr_en;
    assign pipeline_commit_NPC      = npc_reg;

    // ---------------- fetch data ----------------
    wire [31:0] fetched_ir = pc_reg[2] ? icache_line[63:32] : icache_line[31:0];
    wire [63:0] fetched_npc = pc_reg + 64'd4;

    // ---------------- main serial FSM ----------------
    always @(posedge clock) begin
        if (reset) begin
            state          <= S_IF;
            pc_reg         <= 64'd0;
            ir_reg         <= 32'd0;
            npc_reg        <= 64'd0;
            next_pc_reg    <= 64'd0;
            result_reg     <= 64'd0;
            dest_idx_reg   <= 5'd0;
            dest_we_reg    <= 1'b0;
            mem_addr_reg   <= 64'd0;
            store_data_reg <= 64'd0;
            mem_rd_reg     <= 1'b0;
            mem_wr_reg     <= 1'b0;
        end else begin
            case (state)
                S_IF: begin
                    if (icache_valid) begin
                        ir_reg  <= fetched_ir;
                        npc_reg <= fetched_npc;
                        state   <= S_EX;
                    end
                end
                S_EX: begin
                    if (id_illegal) begin
                        state <= S_ILL;
                    end else if (id_halt) begin
                        state <= S_HALT;
                    end else if (id_rd_mem || id_wr_mem) begin
                        mem_addr_reg   <= ex_alu_result_w;
                        store_data_reg <= id_ra_value;
                        mem_rd_reg     <= id_rd_mem;
                        mem_wr_reg     <= id_wr_mem;
                        dest_idx_reg   <= id_dest_idx;
                        dest_we_reg    <= id_dest_we;
                        next_pc_reg    <= npc_reg;
                        state          <= S_MEM;
                    end else begin
                        result_reg     <= ex_alu_result_w;
                        dest_idx_reg   <= id_dest_idx;
                        dest_we_reg    <= id_dest_we;
                        next_pc_reg    <= ex_take_branch_w ? ex_branch_target_w : npc_reg;
                        state          <= S_WB;
                    end
                end
                S_MEM: begin
                    if (!mem_stall_w) begin
                        result_reg <= mem_result_w;
                        state      <= S_WB;
                    end
                end
                S_WB: begin
                    pc_reg <= next_pc_reg;
                    state  <= S_IF;
                end
                S_HALT: begin
                    state <= S_HALT;
                end
                S_ILL: begin
                    state <= S_ILL;
                end
                default: begin
                    state <= S_IF;
                end
            endcase
        end
    end

    // ---------------- debug observation ports (not checked) ----------------
    assign if_NPC_out        = pc_reg + 64'd4;
    assign if_IR_out         = icache_valid ? fetched_ir : 32'd0;
    assign if_valid_inst_out = (state == S_IF) && icache_valid;
    assign if_id_NPC         = npc_reg;
    assign if_id_IR          = ir_reg;
    assign if_id_valid_inst  = (state == S_EX) || (state == S_MEM) || (state == S_WB);
    assign id_ex_NPC         = npc_reg;
    assign id_ex_IR          = ir_reg;
    assign id_ex_valid_inst  = (state == S_EX);
    assign ex_mem_NPC        = npc_reg;
    assign ex_mem_IR         = ir_reg;
    assign ex_mem_valid_inst = (state == S_MEM);
    assign mem_wb_NPC        = npc_reg;
    assign mem_wb_IR         = ir_reg;
    assign mem_wb_valid_inst = (state == S_WB) || (state == S_HALT);

endmodule

`default_nettype wire
