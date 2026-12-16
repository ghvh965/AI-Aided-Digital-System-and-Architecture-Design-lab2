`timescale 1ns/100ps
`default_nettype none

module id_stage (
    input wire clock,
    input wire reset,
    input wire [31:0] if_id_IR,
    input wire if_id_valid_inst,
    input wire wb_reg_wr_en_out,
    input wire [4:0] wb_reg_wr_idx_out,
    input wire [63:0] wb_reg_wr_data_out,
    output wire [63:0] id_ra_value_out,
    output wire [63:0] id_rb_value_out,
    output wire [1:0] id_opa_select_out,
    output wire [1:0] id_opb_select_out,
    output wire [4:0] id_dest_reg_idx_out,
    output wire [4:0] id_alu_func_out,
    output wire id_rd_mem_out,
    output wire id_wr_mem_out,
    output wire id_ldl_mem_out,
    output wire id_stc_mem_out,
    output wire id_cond_branch_out,
    output wire id_uncond_branch_out,
    output wire id_halt_out,
    output wire id_cpuid_out,
    output wire id_illegal_out,
    output wire id_valid_inst_out,
    output wire id_dest_we_out,
    output wire [4:0] id_rs1_idx_out,
    output wire [4:0] id_rs2_idx_out,
    output wire id_uses_rs1_out,
    output wire id_uses_rs2_out
);

    localparam [1:0] OPA_RA     = 2'd0;
    localparam [1:0] OPA_RB     = 2'd1;
    localparam [1:0] OPB_RB     = 2'd0;
    localparam [1:0] OPB_LIT    = 2'd1;
    localparam [1:0] OPB_DISP16 = 2'd2;
    localparam [1:0] OPB_BRDISP = 2'd3;

    wire [5:0] opcode = if_id_IR[31:26];
    wire [4:0] ra     = if_id_IR[25:21];
    wire [4:0] rb     = if_id_IR[20:16];
    wire [4:0] rc     = if_id_IR[4:0];
    wire [6:0] fn     = if_id_IR[11:5];
    wire       lit    = if_id_IR[12];
    wire [25:0] pal_fn = if_id_IR[25:0];
    wire [1:0] jsr_fn  = if_id_IR[1:0];

    wire [63:0] ra_value;
    wire [63:0] rb_value;

    regfile regfile_0 (
        .rda_idx (ra),
        .rda_out (ra_value),
        .rdb_idx (rb),
        .rdb_out (rb_value),
        .wr_idx  (wb_reg_wr_idx_out),
        .wr_data (wb_reg_wr_data_out),
        .wr_en   (wb_reg_wr_en_out),
        .wr_clk  (clock)
    );

    assign id_ra_value_out = ra_value;
    assign id_rb_value_out = rb_value;
    assign id_rs1_idx_out  = ra;
    assign id_rs2_idx_out  = rb;
    assign id_valid_inst_out = if_id_valid_inst;

    reg [1:0] opa_sel;
    reg [1:0] opb_sel;
    reg [4:0] alu_func;
    reg [4:0] dest_idx;
    reg dest_we, rd_mem, wr_mem, cond_branch, uncond_branch;
    reg halt, cpuid, illegal, uses_rs1, uses_rs2;

    always @* begin
        opa_sel = OPA_RA;
        opb_sel = OPB_RB;
        alu_func = `ALU_ADDQ;
        dest_idx = 5'd0;
        dest_we = 1'b0;
        rd_mem = 1'b0;
        wr_mem = 1'b0;
        cond_branch = 1'b0;
        uncond_branch = 1'b0;
        halt = 1'b0;
        cpuid = 1'b0;
        illegal = 1'b0;
        uses_rs1 = 1'b0;
        uses_rs2 = 1'b0;

        case (opcode)
            `PAL_INST: begin
                if (pal_fn == `PAL_HALT)
                    halt = 1'b1;
                else
                    illegal = 1'b1;
            end
            `LDA_INST: begin
                dest_idx = ra;
                dest_we = 1'b1;
                opa_sel = OPA_RB;
                opb_sel = OPB_DISP16;
                alu_func = `ALU_ADDQ;
                uses_rs2 = 1'b1;
            end
            `LDQ_INST: begin
                dest_idx = ra;
                dest_we = 1'b1;
                rd_mem = 1'b1;
                opa_sel = OPA_RB;
                opb_sel = OPB_DISP16;
                alu_func = `ALU_ADDQ;
                uses_rs2 = 1'b1;
            end
            `STQ_INST: begin
                wr_mem = 1'b1;
                opa_sel = OPA_RB;
                opb_sel = OPB_DISP16;
                alu_func = `ALU_ADDQ;
                uses_rs1 = 1'b1;
                uses_rs2 = 1'b1;
            end
            `INTA_GRP, `INTL_GRP, `INTS_GRP, `INTM_GRP: begin
                dest_idx = rc;
                dest_we = 1'b1;
                opa_sel = OPA_RA;
                opb_sel = lit ? OPB_LIT : OPB_RB;
                uses_rs1 = 1'b1;
                uses_rs2 = !lit;
                case (opcode)
                    `INTA_GRP: begin
                        case (fn)
                            `ADDQ_INST:   alu_func = `ALU_ADDQ;
                            `SUBQ_INST:   alu_func = `ALU_SUBQ;
                            `CMPULT_INST: alu_func = `ALU_CMPULT;
                            `CMPEQ_INST:  alu_func = `ALU_CMPEQ;
                            `CMPULE_INST: alu_func = `ALU_CMPULE;
                            `CMPLT_INST:  alu_func = `ALU_CMPLT;
                            `CMPLE_INST:  alu_func = `ALU_CMPLE;
                            default: begin
                                illegal = 1'b1;
                                dest_we = 1'b0;
                            end
                        endcase
                    end
                    `INTL_GRP: begin
                        case (fn)
                            `AND_INST:   alu_func = `ALU_AND;
                            `BIC_INST:   alu_func = `ALU_BIC;
                            `BIS_INST:   alu_func = `ALU_BIS;
                            `ORNOT_INST: alu_func = `ALU_ORNOT;
                            `XOR_INST:   alu_func = `ALU_XOR;
                            `EQV_INST:   alu_func = `ALU_EQV;
                            default: begin
                                illegal = 1'b1;
                                dest_we = 1'b0;
                            end
                        endcase
                    end
                    `INTS_GRP: begin
                        case (fn)
                            `SRL_INST: alu_func = `ALU_SRL;
                            `SLL_INST: alu_func = `ALU_SLL;
                            `SRA_INST: alu_func = `ALU_SRA;
                            default: begin
                                illegal = 1'b1;
                                dest_we = 1'b0;
                            end
                        endcase
                    end
                    default: begin
                        if (fn == `MULQ_INST)
                            alu_func = `ALU_MULQ;
                        else begin
                            illegal = 1'b1;
                            dest_we = 1'b0;
                        end
                    end
                endcase
            end
            `BR_INST, `BSR_INST: begin
                uncond_branch = 1'b1;
                dest_idx = ra;
                dest_we = (ra != `ZERO_REG);
                opb_sel = OPB_BRDISP;
            end
            `BLBC_INST, `BEQ_INST, `BLT_INST, `BLE_INST,
            `BLBS_INST, `BNE_INST, `BGE_INST, `BGT_INST: begin
                cond_branch = 1'b1;
                uses_rs1 = 1'b1;
                opb_sel = OPB_BRDISP;
            end
            `JSR_GRP: begin
                uncond_branch = 1'b1;
                dest_idx = ra;
                dest_we = (ra != `ZERO_REG);
                uses_rs2 = 1'b1;
            end
            default: illegal = 1'b1;
        endcase

        if (illegal) begin
            dest_we = 1'b0;
            rd_mem = 1'b0;
            wr_mem = 1'b0;
            cond_branch = 1'b0;
            uncond_branch = 1'b0;
            halt = 1'b0;
            cpuid = 1'b0;
        end

        if (!if_id_valid_inst) begin
            dest_we = 1'b0;
            rd_mem = 1'b0;
            wr_mem = 1'b0;
            cond_branch = 1'b0;
            uncond_branch = 1'b0;
            halt = 1'b0;
            cpuid = 1'b0;
            illegal = 1'b0;
            uses_rs1 = 1'b0;
            uses_rs2 = 1'b0;
        end
    end

    assign id_opa_select_out    = opa_sel;
    assign id_opb_select_out    = opb_sel;
    assign id_dest_reg_idx_out  = dest_idx;
    assign id_alu_func_out      = alu_func;
    assign id_rd_mem_out        = rd_mem;
    assign id_wr_mem_out        = wr_mem;
    assign id_ldl_mem_out       = 1'b0;
    assign id_stc_mem_out       = 1'b0;
    assign id_cond_branch_out   = cond_branch;
    assign id_uncond_branch_out = uncond_branch;
    assign id_halt_out          = halt;
    assign id_cpuid_out         = cpuid;
    assign id_illegal_out       = illegal;
    assign id_dest_we_out       = dest_we;
    assign id_uses_rs1_out      = uses_rs1;
    assign id_uses_rs2_out      = uses_rs2;

endmodule

`default_nettype wire
