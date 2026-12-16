`timescale 1ns/100ps
`default_nettype none

// Area-optimized EX stage (pipe-alusub):
//  - one shared adder/subtractor/comparator datapath (65-bit)
//  - one unified 64-bit right log-barrel shifter (SRL/SRA/SLL via bit-reversal)
//  - shared bitwise unit with conditional B inversion and XOR output inversion
//  - MULQ unchanged (combinational op_a * op_b) to preserve baseline behavior
// All functional and cycle-level behavior is identical to baseline.
module ex_stage (
    input wire clock,
    input wire reset,
    input wire [63:0] id_ex_NPC,
    input wire [31:0] id_ex_IR,
    input wire [63:0] id_ex_rega,
    input wire [63:0] id_ex_regb,
    input wire [1:0] id_ex_opa_select,
    input wire [1:0] id_ex_opb_select,
    input wire [4:0] id_ex_alu_func,
    input wire id_ex_cond_branch,
    input wire id_ex_uncond_branch,
    output wire [63:0] ex_alu_result_out,
    output wire ex_take_branch_out,
    output wire [63:0] ex_branch_target_out
);

    wire [5:0] opcode = id_ex_IR[31:26];
    wire [1:0] jsr_fn = id_ex_IR[1:0];

    wire [63:0] op_a = (id_ex_opa_select == 2'd0) ? id_ex_rega : id_ex_regb;

    wire [63:0] zext8  = {56'b0, id_ex_IR[20:13]};
    wire [63:0] sext16 = {{48{id_ex_IR[15]}}, id_ex_IR[15:0]};
    wire [63:0] brdisp = {{41{id_ex_IR[20]}}, id_ex_IR[20:0], 2'b00};

    reg [63:0] op_b;
    always @* begin
        case (id_ex_opb_select)
            2'd0:    op_b = id_ex_regb;
            2'd1:    op_b = zext8;
            2'd2:    op_b = sext16;
            default: op_b = brdisp;
        endcase
    end

    wire [5:0] shamt = op_b[5:0];
    wire [4:0] func  = id_ex_alu_func;

    // ---------------- op classification ----------------
    wire f_subq = (func == `ALU_SUBQ);
    wire f_cmpeq  = (func == `ALU_CMPEQ);
    wire f_cmplt  = (func == `ALU_CMPLT);
    wire f_cmple  = (func == `ALU_CMPLE);
    wire f_cmpult = (func == `ALU_CMPULT);
    wire f_cmpule = (func == `ALU_CMPULE);
    wire f_cmp = f_cmpeq | f_cmplt | f_cmple | f_cmpult | f_cmpule;

    // ---------------- shared 65-bit adder/subtractor ----------------.
    // sub_sel = 1 for SUBQ and all comparisons: computes a - b = a + ~b + 1.
    // addsub[64] is the carry out: for a - b, carry_out == (a >= b) unsigned.
    wire sub_sel = f_subq | f_cmp;
    wire [63:0] add_b = sub_sel ? ~op_b : op_b;
    wire [64:0] addsub = {1'b0, op_a} + {1'b0, add_b} + {64'b0, sub_sel};
    wire [63:0] sum    = addsub[63:0];
    wire        cout   = addsub[64];

    wire is_zero   = (sum == 64'd0);
    wire lt_signed = (op_a[63] != op_b[63]) ? op_a[63] : sum[63];
    wire ge_uns    = cout;
    wire lt_uns    = ~cout;

    reg cmp_val;
    always @* begin
        case (func)
            `ALU_CMPEQ:  cmp_val = is_zero;
            `ALU_CMPLT:  cmp_val = lt_signed;
            `ALU_CMPLE:  cmp_val = lt_signed | is_zero;
            `ALU_CMPULT: cmp_val = lt_uns;
            `ALU_CMPULE: cmp_val = lt_uns | is_zero;
            default:     cmp_val = 1'b0;
        endcase
    end
    wire [63:0] cmp_result = {63'b0, cmp_val};

    // ---------------- shared bitwise unit ----------------
    // BIC/ORNOT invert B input; EQV inverts XOR output.
    wire bw_inv_b = (func == `ALU_BIC) | (func == `ALU_ORNOT);
    wire bw_inv_o = (func == `ALU_EQV);
    wire [63:0] b_eff = op_b ^ {64{bw_inv_b}};
    wire [63:0] bw_and = op_a & b_eff;
    wire [63:0] bw_or  = op_a | b_eff;
    wire [63:0] bw_xor = (op_a ^ b_eff) ^ {64{bw_inv_o}};

    // ---------------- unified 64-bit barrel shifter ----------------
    // One right log shifter handles SRL (logical fill 0), SRA (sign fill) and
    // SLL (bit-reverse input, shift right, bit-reverse output).
    wire is_sll = (func == `ALU_SLL);
    wire is_sra = (func == `ALU_SRA);
    wire fill   = is_sra ? op_a[63] : 1'b0;

    wire [63:0] sh_in;
    genvar gi_in;
    generate
        for (gi_in = 0; gi_in < 64; gi_in = gi_in + 1) begin : gen_shin
            assign sh_in[gi_in] = is_sll ? op_a[63-gi_in] : op_a[gi_in];
        end
    endgenerate

    wire [63:0] sh_stage [0:6];
    assign sh_stage[0] = sh_in;
    genvar k, b;
    generate
        for (k = 0; k < 6; k = k + 1) begin : gen_shst
            localparam integer SH = (1 << k);
            for (b = 0; b < 64; b = b + 1) begin : gen_shbit
                if (b + SH < 64) begin : gen_pass
                    assign sh_stage[k+1][b] = shamt[k] ? sh_stage[k][b+SH] : sh_stage[k][b];
                end else begin : gen_fill
                    assign sh_stage[k+1][b] = shamt[k] ? fill : sh_stage[k][b];
                end
            end
        end
    endgenerate

    wire [63:0] sh_out;
    genvar gi_out;
    generate
        for (gi_out = 0; gi_out < 64; gi_out = gi_out + 1) begin : gen_shout
            assign sh_out[gi_out] = is_sll ? sh_stage[6][63-gi_out] : sh_stage[6][gi_out];
        end
    endgenerate

    // ---------------- multiply (unchanged from baseline) ----------------
    wire [63:0] mul_result = op_a * op_b;

    // ---------------- result select ----------------
    reg [63:0] alu_result;
    always @* begin
        case (func)
            `ALU_ADDQ,
            `ALU_SUBQ:   alu_result = sum;
            `ALU_AND,
            `ALU_BIC:    alu_result = bw_and;
            `ALU_BIS,
            `ALU_ORNOT:  alu_result = bw_or;
            `ALU_XOR,
            `ALU_EQV:    alu_result = bw_xor;
            `ALU_SRL,
            `ALU_SLL,
            `ALU_SRA:    alu_result = sh_out;
            `ALU_MULQ:   alu_result = mul_result;
            `ALU_CMPEQ,
            `ALU_CMPLT,
            `ALU_CMPLE,
            `ALU_CMPULT,
            `ALU_CMPULE: alu_result = cmp_result;
            default:     alu_result = 64'd0;
        endcase
    end

    // ---------------- branch condition (unchanged) ----------------
    reg cond_true;
    always @* begin
        case (opcode)
            `BLBC_INST: cond_true = ~id_ex_rega[0];
            `BEQ_INST:  cond_true = (id_ex_rega == 64'd0);
            `BLT_INST:  cond_true = ($signed(id_ex_rega) < 0);
            `BLE_INST:  cond_true = ($signed(id_ex_rega) <= 0);
            `BLBS_INST: cond_true = id_ex_rega[0];
            `BNE_INST:  cond_true = (id_ex_rega != 64'd0);
            `BGE_INST:  cond_true = ($signed(id_ex_rega) >= 0);
            `BGT_INST:  cond_true = ($signed(id_ex_rega) > 0);
            default:    cond_true = 1'b0;
        endcase
    end

    wire is_jsr_grp = (opcode == `JSR_GRP);

    assign ex_take_branch_out = id_ex_uncond_branch | (id_ex_cond_branch & cond_true);
    assign ex_branch_target_out = is_jsr_grp ? id_ex_regb : (id_ex_NPC + brdisp);

    wire link_inst = (opcode == `BSR_INST) || (opcode == `BR_INST) || is_jsr_grp;
    assign ex_alu_result_out = link_inst ? id_ex_NPC : alu_result;

endmodule

`default_nettype wire
