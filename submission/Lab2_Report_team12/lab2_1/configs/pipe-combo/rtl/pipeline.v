`timescale 1ns/100ps
`default_nettype none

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

    // ---------------- pipeline registers ----------------
    reg [63:0] if_id_NPC_reg;
    reg [31:0] if_id_IR_reg;
    reg        if_id_valid_reg;
    assign if_id_NPC        = if_id_NPC_reg;
    assign if_id_IR         = if_id_IR_reg;
    assign if_id_valid_inst = if_id_valid_reg;

    reg [63:0] id_ex_NPC_reg;
    reg [31:0] id_ex_IR_reg;
    reg        id_ex_valid_reg;
    reg [63:0] id_ex_rega_reg;
    reg [63:0] id_ex_regb_reg;
    reg [1:0]  id_ex_opa_sel_reg;
    reg [1:0]  id_ex_opb_sel_reg;
    reg [4:0]  id_ex_alu_func_reg;
    reg        id_ex_cond_branch_reg;
    reg        id_ex_uncond_branch_reg;
    reg [4:0]  id_ex_dest_idx_reg;
    reg        id_ex_dest_we_reg;
    reg        id_ex_rd_mem_reg;
    reg        id_ex_wr_mem_reg;
    reg        id_ex_halt_reg;
    reg        id_ex_illegal_reg;
    assign id_ex_NPC        = id_ex_NPC_reg;
    assign id_ex_IR         = id_ex_IR_reg;
    assign id_ex_valid_inst = id_ex_valid_reg;

    reg [63:0] ex_mem_NPC_reg;
    reg [31:0] ex_mem_IR_reg;
    reg        ex_mem_valid_reg;
    reg [63:0] ex_mem_alu_result_reg;
    reg [63:0] ex_mem_store_data_reg;
    reg        ex_mem_take_branch_reg;
    reg [4:0]  ex_mem_dest_idx_reg;
    reg        ex_mem_dest_we_reg;
    reg        ex_mem_rd_mem_reg;
    reg        ex_mem_wr_mem_reg;
    reg        ex_mem_halt_reg;
    reg        ex_mem_illegal_reg;
    reg        ex_mem_pre_issued_reg;
    reg [3:0]  ex_mem_pre_tag_reg;
    reg        ex_iss_valid_reg;
    reg [3:0]  ex_iss_tag_reg;
    assign ex_mem_NPC        = ex_mem_NPC_reg;
    assign ex_mem_IR         = ex_mem_IR_reg;
    assign ex_mem_valid_inst = ex_mem_valid_reg;

    reg [63:0] mem_wb_NPC_reg;
    reg [31:0] mem_wb_IR_reg;
    reg        mem_wb_valid_reg;
    reg [63:0] mem_wb_result_reg;
    reg        mem_wb_take_branch_reg;
    reg [4:0]  mem_wb_dest_idx_reg;
    reg        mem_wb_dest_we_reg;
    reg        mem_wb_halt_reg;
    reg        mem_wb_illegal_reg;
    assign mem_wb_NPC        = mem_wb_NPC_reg;
    assign mem_wb_IR         = mem_wb_IR_reg;
    assign mem_wb_valid_inst = mem_wb_valid_reg;

    // ---------------- internal wires ----------------
    wire [63:0] if_stage_npc;
    wire [31:0] if_stage_ir;
    wire [63:0] if_stage_pc;
    wire        if_stage_valid;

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
    wire [1:0]  dmem_eff_command;
    wire [63:0] dmem_eff_addr;
    wire [63:0] dmem_eff_data;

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
    wire [63:0] ex_ra_fwd, ex_rb_fwd;

    wire [63:0] mem_result_w;
    wire        mem_stall_w;

    wire        load_use_stall;
    wire        front_stall;

    // ID-stage branch resolution signals
    wire        id_is_branch;
    reg         id_cond_true;
    wire        id_taken;
    wire        id_redirect;
    wire [63:0] id_target_pc;
    wire        id_ex_rs_we;
    wire        ex_mem_rs_we;
    wire        id_rs1_in_ex, id_rs1_in_mem;
    wire        id_rs2_in_ex, id_rs2_in_mem;
    wire [63:0] id_rs1_val, id_rs2_val;

    // ---------------- IF stage + I-cache ----------------
    if_stage if_stage_0 (
        .clock(clock),
        .reset(reset),
        .mem_wb_valid_inst(mem_wb_valid_reg),
        .branch_redirect(id_redirect),
        .branch_target_pc(id_target_pc),
        .Imem2proc_data(icache_line),
        .Imem_valid(icache_valid),
        .front_stall(front_stall),
        .if_NPC_out(if_stage_npc),
        .if_IR_out(if_stage_ir),
        .proc2Imem_addr(if_stage_pc),
        .if_valid_inst_out(if_stage_valid)
    );

    icache icache_0 (
        .clock(clock),
        .reset(reset),
        .Imem2proc_response(imem_resp_gated),
        .Imem2proc_data(imem_data_w),
        .Imem2proc_tag(imem_tag_w),
        .proc2Icache_addr(if_stage_pc),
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

    // Only commit an I-cache fill when the returning line still matches the
    // line being fetched now; a wrong-path miss may return after a redirect.
    wire imem_accept = (imem_command != `BUS_NONE) && (dmem_eff_command == `BUS_NONE) &&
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

    wire fill_line_match = (if_stage_pc[31:3] == imem_fill_line);
    assign cachemem_wr_en = data_write_enable && imem_fill_pending &&
                            (mem2proc_tag == imem_fill_tag) && fill_line_match;

    // ---------------- shared memory bus arbitration ----------------
    // Early data-memory issue: a LDQ/STQ sitting in EX presents its request
    // on the bus during its EX cycle (or while held in EX by an older memory
    // op), so the memory can accept it one cycle before it reaches EX/MEM.
    // The EX request is only driven when the MEM stage is not itself
    // requesting the bus, and never more than once per instruction.
    wire mem_stage_issuing = (dmem_command != `BUS_NONE);
    // Do not issue for an instruction younger than an older halt/illegal that
    // is about to terminate the pipeline; those are never executed in order.
    wire retire_stop_in_mem = ex_mem_valid_reg && (ex_mem_halt_reg || ex_mem_illegal_reg);
    wire retire_stop_in_wb  = mem_wb_valid_reg && (mem_wb_halt_reg || mem_wb_illegal_reg);
    wire ex_mem_op = id_ex_valid_reg && (id_ex_rd_mem_reg || id_ex_wr_mem_reg);
    // Combo (earlyld + nohaz): under the no-load-use-stall scheme a consumer
    // of an older load may already be frozen in EX while that load is in
    // EX/MEM. If the EX memory op's address (LDQ/STQ base = Rb) or store data
    // (STQ Ra) depends on that load, its forwarded operands are not valid yet,
    // so suppress early issue; it will issue from MEM after the load releases
    // (same cycle earlyld's own stall scheme would have issued it from EX).
    wire ex_mem_rd_src_hit = id_ex_rd_mem_reg &&
                             (id_ex_IR_reg[20:16] == ex_mem_dest_idx_reg);
    wire ex_mem_wr_src_hit = id_ex_wr_mem_reg &&
                             ((id_ex_IR_reg[25:21] == ex_mem_dest_idx_reg) ||
                              (id_ex_IR_reg[20:16] == ex_mem_dest_idx_reg));
    wire ex_dep_on_ex_mem_load =
        ex_mem_valid_reg && ex_mem_rd_mem_reg && ex_mem_dest_we_reg &&
        (ex_mem_dest_idx_reg != `ZERO_REG) &&
        (ex_mem_rd_src_hit || ex_mem_wr_src_hit);
    wire ex_req = ex_mem_op && !ex_iss_valid_reg && !mem_stage_issuing &&
                  !retire_stop_in_mem && !retire_stop_in_wb &&
                  !ex_dep_on_ex_mem_load && !reset;
    wire ex_req_accept = ex_req && (mem2proc_response != 4'd0);
    wire [1:0]  ex_req_cmd  = ex_req ? (id_ex_rd_mem_reg ? `BUS_LOAD : `BUS_STORE) : `BUS_NONE;
    wire [63:0] ex_req_addr = {ex_alu_result_w[63:3], 3'b000};
    wire [63:0] ex_req_data = ex_ra_fwd;

    assign dmem_eff_command = mem_stage_issuing ? dmem_command
                            : ex_req ? ex_req_cmd : `BUS_NONE;
    assign dmem_eff_addr    = mem_stage_issuing ? dmem_addr
                            : ex_req ? ex_req_addr : 64'd0;
    assign dmem_eff_data    = mem_stage_issuing ? dmem_data
                            : ex_req ? ex_req_data : 64'd0;

    assign proc2mem_command = (dmem_eff_command != `BUS_NONE) ? dmem_eff_command : imem_command;
    assign proc2mem_addr    = (dmem_eff_command != `BUS_NONE) ? dmem_eff_addr : imem_addr;
    assign proc2mem_data    = (dmem_eff_command != `BUS_NONE) ? dmem_eff_data : 64'd0;

    assign imem_resp_gated = (imem_command != `BUS_NONE && dmem_eff_command == `BUS_NONE) ? mem2proc_response : 4'd0;
    assign imem_data_w     = mem2proc_data;
    assign imem_tag_w      = mem2proc_tag;

    assign dmem_resp_gated = (dmem_eff_command != `BUS_NONE) ? mem2proc_response : 4'd0;

    // ---------------- ID stage (contains regfile) ----------------
    id_stage id_stage_0 (
        .clock(clock),
        .reset(reset),
        .if_id_IR(if_id_IR_reg),
        .if_id_valid_inst(if_id_valid_reg),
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

    // ---------------- EX stage with forwarding ----------------
    wire [4:0] ex_rs1 = id_ex_IR_reg[25:21];
    wire [4:0] ex_rs2 = id_ex_IR_reg[20:16];

    wire ex_mem_fwd_ok = ex_mem_valid_reg && ex_mem_dest_we_reg &&
                         (ex_mem_dest_idx_reg != `ZERO_REG);
    wire mem_wb_fwd_ok = mem_wb_valid_reg && mem_wb_dest_we_reg &&
                         (mem_wb_dest_idx_reg != `ZERO_REG);

    reg        wb_hold_valid;
    reg [4:0]  wb_hold_idx;
    reg [63:0] wb_hold_data;
    always @(posedge clock) begin
        if (reset) begin
            wb_hold_valid <= 1'b0;
            wb_hold_idx   <= 5'd0;
            wb_hold_data  <= 64'd0;
        end else if (wb_reg_wr_en) begin
            wb_hold_valid <= 1'b1;
            wb_hold_idx   <= wb_reg_wr_idx;
            wb_hold_data  <= wb_reg_wr_data;
        end
    end

    assign ex_ra_fwd = (ex_mem_fwd_ok && (ex_mem_dest_idx_reg == ex_rs1)) ? mem_result_w :
                       (mem_wb_fwd_ok && (mem_wb_dest_idx_reg == ex_rs1)) ? mem_wb_result_reg :
                       (wb_hold_valid && (wb_hold_idx == ex_rs1))         ? wb_hold_data :
                       id_ex_rega_reg;

    assign ex_rb_fwd = (ex_mem_fwd_ok && (ex_mem_dest_idx_reg == ex_rs2)) ? mem_result_w :
                       (mem_wb_fwd_ok && (mem_wb_dest_idx_reg == ex_rs2)) ? mem_wb_result_reg :
                       (wb_hold_valid && (wb_hold_idx == ex_rs2))         ? wb_hold_data :
                       id_ex_regb_reg;

    ex_stage ex_stage_0 (
        .clock(clock),
        .reset(reset),
        .id_ex_NPC(id_ex_NPC_reg),
        .id_ex_IR(id_ex_IR_reg),
        .id_ex_rega(ex_ra_fwd),
        .id_ex_regb(ex_rb_fwd),
        .id_ex_opa_select(id_ex_opa_sel_reg),
        .id_ex_opb_select(id_ex_opb_sel_reg),
        .id_ex_alu_func(id_ex_alu_func_reg),
        .id_ex_cond_branch(id_ex_cond_branch_reg),
        .id_ex_uncond_branch(id_ex_uncond_branch_reg),
        .ex_alu_result_out(ex_alu_result_w),
        .ex_take_branch_out(ex_take_branch_w),
        .ex_branch_target_out(ex_branch_target_w)
    );

    // ---------------- MEM stage ----------------
    mem_stage mem_stage_0 (
        .clock(clock),
        .reset(reset),
        .ex_mem_rega(ex_mem_store_data_reg),
        .ex_mem_alu_result(ex_mem_alu_result_reg),
        .ex_mem_rd_mem(ex_mem_rd_mem_reg && ex_mem_valid_reg),
        .ex_mem_wr_mem(ex_mem_wr_mem_reg && ex_mem_valid_reg),
        .ex_mem_pre_issued(ex_mem_pre_issued_reg),
        .ex_mem_pre_tag(ex_mem_pre_tag_reg),
        .Dmem2proc_data(mem2proc_data),
        .Dmem2proc_tag(mem2proc_tag),
        .Dmem2proc_response(dmem_resp_gated),
        .mem_result_out(mem_result_w),
        .mem_stall_out(mem_stall_w),
        .proc2Dmem_command(dmem_command),
        .proc2Dmem_addr(dmem_addr),
        .proc2Dmem_data(dmem_data)
    );

    // ---------------- control ----------------
    // Combo (nohaz + bid): the general load-use interlock is removed for
    // non-branch consumers (they freeze in EX on mem_stall and receive the
    // load data via EX/MEM forwarding at the release cycle, cf. pipe-nohaz).
    // A branch held in ID cannot wait in EX (bid resolves branches in ID and
    // has no EX redirect), and its ID-stage forwarding cannot supply a load
    // still in EX, so keep the stall only when IF/ID is a branch whose source
    // matches a load currently in EX.
    assign load_use_stall = id_is_branch &&
                            id_ex_valid_reg && id_ex_rd_mem_reg &&
                            (id_ex_dest_idx_reg != `ZERO_REG) &&
                            ((id_uses_rs1 && (id_rs1_idx == id_ex_dest_idx_reg)) ||
                             (id_uses_rs2 && (id_rs2_idx == id_ex_dest_idx_reg)));

    assign front_stall = mem_stall_w || load_use_stall;

    // ---------------- ID-stage branch resolution ----------------
    // Branch/jump outcome and target are resolved combinationally in ID.
    // Branch source operands use ID-stage forwarding:
    //   id_ex (EX result) > ex_mem (MEM result) > regfile (forwards WB) .
    // A load in EX cannot be forwarded; load_use_stall holds the branch in
    // ID for that cycle (the bubble is inserted into ID/EX).
    assign id_is_branch = if_id_valid_reg && (id_cond_branch || id_uncond_branch);

    assign id_ex_rs_we = id_ex_valid_reg && id_ex_dest_we_reg &&
                         (id_ex_dest_idx_reg != `ZERO_REG);
    assign ex_mem_rs_we = ex_mem_valid_reg && ex_mem_dest_we_reg &&
                          (ex_mem_dest_idx_reg != `ZERO_REG);

    assign id_rs1_in_ex  = id_ex_rs_we && (id_ex_dest_idx_reg == id_rs1_idx);
    assign id_rs1_in_mem = ex_mem_rs_we && (ex_mem_dest_idx_reg == id_rs1_idx);
    assign id_rs2_in_ex  = id_ex_rs_we && (id_ex_dest_idx_reg == id_rs2_idx);
    assign id_rs2_in_mem = ex_mem_rs_we && (ex_mem_dest_idx_reg == id_rs2_idx);

    assign id_rs1_val = id_rs1_in_ex  ? (id_ex_rd_mem_reg ? 64'd0 : ex_alu_result_w) :
                        id_rs1_in_mem ? (mem_stall_w ? 64'd0 : mem_result_w) :
                        id_ra_value;

    assign id_rs2_val = id_rs2_in_ex  ? (id_ex_rd_mem_reg ? 64'd0 : ex_alu_result_w) :
                        id_rs2_in_mem ? (mem_stall_w ? 64'd0 : mem_result_w) :
                        id_rb_value;

    always @* begin
        case (if_id_IR_reg[31:26])
            `BLBC_INST: id_cond_true = ~id_rs1_val[0];
            `BEQ_INST:  id_cond_true = (id_rs1_val == 64'd0);
            `BLT_INST:  id_cond_true = ($signed(id_rs1_val) < 0);
            `BLE_INST:  id_cond_true = ($signed(id_rs1_val) <= 0);
            `BLBS_INST: id_cond_true = id_rs1_val[0];
            `BNE_INST:  id_cond_true = (id_rs1_val != 64'd0);
            `BGE_INST:  id_cond_true = ($signed(id_rs1_val) >= 0);
            `BGT_INST:  id_cond_true = ($signed(id_rs1_val) > 0);
            default:    id_cond_true = 1'b0;
        endcase
    end

    assign id_taken = id_uncond_branch || (id_cond_branch && id_cond_true);

    assign id_target_pc = (if_id_IR_reg[31:26] == `JSR_GRP)
                          ? id_rs2_val
                          : (if_id_NPC_reg + {{41{if_id_IR_reg[20]}}, if_id_IR_reg[20:0], 2'b00});

    // Redirect from ID (taken branch/jump).  Suppressed while the pipeline
    // is frozen by mem_stall or while a load-use dependency holds the branch.
    // On id_redirect the branch itself advances normally into ID/EX so it
    // still flows through EX/MEM/WB and commits (including link writes).
    assign id_redirect = if_id_valid_reg && (id_cond_branch || id_uncond_branch) &&
                         id_taken && !load_use_stall && !mem_stall_w;

    // ---------------- WB stage + commit ----------------
    wb_stage wb_stage_0 (
        .clock(clock),
        .reset(reset),
        .mem_wb_NPC(mem_wb_NPC_reg),
        .mem_wb_result(mem_wb_result_reg),
        .mem_wb_take_branch(mem_wb_take_branch_reg),
        .mem_wb_dest_reg_idx(mem_wb_dest_idx_reg),
        .mem_wb_valid_inst(mem_wb_valid_reg),
        .mem_wb_reg_write(mem_wb_dest_we_reg),
        .mem_wb_illegal(mem_wb_illegal_reg),
        .reg_wr_data_out(wb_reg_wr_data),
        .reg_wr_idx_out(wb_reg_wr_idx),
        .reg_wr_en_out(wb_reg_wr_en)
    );

    assign pipeline_completed_insts = (mem_wb_valid_reg && !mem_wb_illegal_reg) ? 4'd1 : 4'd0;
    assign pipeline_error_status    = (mem_wb_valid_reg && mem_wb_illegal_reg) ? `HALTED_ON_ILLEGAL :
                                      (mem_wb_valid_reg && mem_wb_halt_reg)    ? `HALTED_ON_HALT :
                                      `NO_ERROR;
    assign pipeline_commit_wr_data  = wb_reg_wr_data;
    assign pipeline_commit_wr_idx   = wb_reg_wr_idx;
    assign pipeline_commit_wr_en    = wb_reg_wr_en;
    assign pipeline_commit_NPC      = mem_wb_NPC_reg;

    assign if_NPC_out        = if_stage_npc;
    assign if_IR_out         = if_stage_ir;
    assign if_valid_inst_out = if_stage_valid;

    // ---------------- pipeline register updates ----------------
    always @(posedge clock) begin
        if (reset) begin
            if_id_NPC_reg   <= 64'd0;
            if_id_IR_reg    <= 32'd0;
            if_id_valid_reg <= 1'b0;
        end else if (mem_stall_w) begin
            // hold
        end else if (id_redirect) begin
            if_id_NPC_reg   <= 64'd0;
            if_id_IR_reg    <= 32'd0;
            if_id_valid_reg <= 1'b0;
        end else if (load_use_stall) begin
            // hold
        end else begin
            if_id_NPC_reg   <= if_stage_npc;
            if_id_IR_reg    <= if_stage_ir;
            if_id_valid_reg <= if_stage_valid;
        end
    end

    always @(posedge clock) begin
        if (reset) begin
            id_ex_NPC_reg           <= 64'd0;
            id_ex_IR_reg            <= 32'd0;
            id_ex_valid_reg         <= 1'b0;
            id_ex_rega_reg          <= 64'd0;
            id_ex_regb_reg          <= 64'd0;
            id_ex_opa_sel_reg       <= 2'd0;
            id_ex_opb_sel_reg       <= 2'd0;
            id_ex_alu_func_reg      <= 5'd0;
            id_ex_cond_branch_reg   <= 1'b0;
            id_ex_uncond_branch_reg <= 1'b0;
            id_ex_dest_idx_reg      <= 5'd0;
            id_ex_dest_we_reg       <= 1'b0;
            id_ex_rd_mem_reg        <= 1'b0;
            id_ex_wr_mem_reg        <= 1'b0;
            id_ex_halt_reg          <= 1'b0;
            id_ex_illegal_reg       <= 1'b0;
        end else if (mem_stall_w) begin
            // hold
        end else if (load_use_stall) begin
            id_ex_valid_reg         <= 1'b0;
            id_ex_rd_mem_reg        <= 1'b0;
            id_ex_wr_mem_reg        <= 1'b0;
            id_ex_dest_we_reg       <= 1'b0;
            id_ex_cond_branch_reg   <= 1'b0;
            id_ex_uncond_branch_reg <= 1'b0;
            id_ex_halt_reg          <= 1'b0;
            id_ex_illegal_reg       <= 1'b0;
        end else begin
            id_ex_NPC_reg           <= if_id_NPC_reg;
            id_ex_IR_reg            <= if_id_IR_reg;
            id_ex_valid_reg         <= if_id_valid_reg;
            id_ex_rega_reg          <= id_ra_value;
            id_ex_regb_reg          <= id_rb_value;
            id_ex_opa_sel_reg       <= id_opa_sel;
            id_ex_opb_sel_reg       <= id_opb_sel;
            id_ex_alu_func_reg      <= id_alu_func;
            id_ex_cond_branch_reg   <= id_cond_branch;
            id_ex_uncond_branch_reg <= id_uncond_branch;
            id_ex_dest_idx_reg      <= id_dest_idx;
            id_ex_dest_we_reg       <= id_dest_we;
            id_ex_rd_mem_reg        <= id_rd_mem;
            id_ex_wr_mem_reg        <= id_wr_mem;
            id_ex_halt_reg          <= id_halt;
            id_ex_illegal_reg       <= id_illegal;
        end
    end

    always @(posedge clock) begin
        if (reset) begin
            ex_mem_NPC_reg         <= 64'd0;
            ex_mem_IR_reg          <= 32'd0;
            ex_mem_valid_reg       <= 1'b0;
            ex_mem_alu_result_reg  <= 64'd0;
            ex_mem_store_data_reg  <= 64'd0;
            ex_mem_take_branch_reg <= 1'b0;
            ex_mem_dest_idx_reg    <= 5'd0;
            ex_mem_dest_we_reg     <= 1'b0;
            ex_mem_rd_mem_reg      <= 1'b0;
            ex_mem_wr_mem_reg      <= 1'b0;
            ex_mem_halt_reg        <= 1'b0;
            ex_mem_illegal_reg     <= 1'b0;
            ex_mem_pre_issued_reg  <= 1'b0;
            ex_mem_pre_tag_reg     <= 4'd0;
        end else if (mem_stall_w) begin
            // hold
        end else begin
            ex_mem_NPC_reg         <= id_ex_NPC_reg;
            ex_mem_IR_reg          <= id_ex_IR_reg;
            ex_mem_valid_reg       <= id_ex_valid_reg;
            ex_mem_alu_result_reg  <= ex_alu_result_w;
            ex_mem_store_data_reg  <= ex_ra_fwd;
            ex_mem_take_branch_reg <= ex_take_branch_w;
            ex_mem_dest_idx_reg    <= id_ex_dest_idx_reg;
            ex_mem_dest_we_reg     <= id_ex_dest_we_reg;
            ex_mem_rd_mem_reg      <= id_ex_rd_mem_reg;
            ex_mem_wr_mem_reg      <= id_ex_wr_mem_reg;
            ex_mem_halt_reg        <= id_ex_halt_reg;
            ex_mem_illegal_reg     <= id_ex_illegal_reg;
            ex_mem_pre_issued_reg  <= ex_iss_valid_reg || ex_req_accept;
            ex_mem_pre_tag_reg     <= ex_iss_valid_reg ? ex_iss_tag_reg : mem2proc_response;
        end
    end

    // Track a request accepted while its instruction is held in EX.
    always @(posedge clock) begin
        if (reset) begin
            ex_iss_valid_reg <= 1'b0;
            ex_iss_tag_reg   <= 4'd0;
        end else if (mem_stall_w) begin
            if (ex_req_accept) begin
                ex_iss_valid_reg <= 1'b1;
                ex_iss_tag_reg   <= mem2proc_response;
            end
        end else begin
            ex_iss_valid_reg <= 1'b0;
            ex_iss_tag_reg   <= 4'd0;
        end
    end

    always @(posedge clock) begin
        if (reset) begin
            mem_wb_NPC_reg         <= 64'd0;
            mem_wb_IR_reg          <= 32'd0;
            mem_wb_valid_reg       <= 1'b0;
            mem_wb_result_reg      <= 64'd0;
            mem_wb_take_branch_reg <= 1'b0;
            mem_wb_dest_idx_reg    <= 5'd0;
            mem_wb_dest_we_reg     <= 1'b0;
            mem_wb_halt_reg        <= 1'b0;
            mem_wb_illegal_reg     <= 1'b0;
        end else if (mem_stall_w) begin
            mem_wb_valid_reg   <= 1'b0;
            mem_wb_dest_we_reg <= 1'b0;
            mem_wb_halt_reg    <= 1'b0;
            mem_wb_illegal_reg <= 1'b0;
        end else begin
            mem_wb_NPC_reg         <= ex_mem_NPC_reg;
            mem_wb_IR_reg          <= ex_mem_IR_reg;
            mem_wb_valid_reg       <= ex_mem_valid_reg;
            mem_wb_result_reg      <= mem_result_w;
            mem_wb_take_branch_reg <= ex_mem_take_branch_reg;
            mem_wb_dest_idx_reg    <= ex_mem_dest_idx_reg;
            mem_wb_dest_we_reg     <= ex_mem_dest_we_reg;
            mem_wb_halt_reg        <= ex_mem_halt_reg;
            mem_wb_illegal_reg     <= ex_mem_illegal_reg;
        end
    end

endmodule

`default_nettype wire
