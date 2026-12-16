`timescale 1ns/100ps
`default_nettype none

module ex_stage #(
    parameter integer MUL_BITS = 16
) (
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
    input wire id_ex_valid,
    output wire [63:0] ex_alu_result_out,
    output wire ex_take_branch_out,
    output wire [63:0] ex_branch_target_out,
    output wire ex_stall_out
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
    wire signed [63:0] sa = $signed(op_a);
    wire signed [63:0] sb = $signed(op_b);

    reg [63:0] alu_result;
    always @* begin
        case (id_ex_alu_func)
            `ALU_ADDQ:   alu_result = op_a + op_b;
            `ALU_SUBQ:   alu_result = op_a - op_b;
            `ALU_AND:    alu_result = op_a & op_b;
            `ALU_BIC:    alu_result = op_a & ~op_b;
            `ALU_BIS:    alu_result = op_a | op_b;
            `ALU_ORNOT:  alu_result = op_a | ~op_b;
            `ALU_XOR:    alu_result = op_a ^ op_b;
            `ALU_EQV:    alu_result = ~(op_a ^ op_b);
            `ALU_SRL:    alu_result = op_a >> shamt;
            `ALU_SLL:    alu_result = op_a << shamt;
            `ALU_SRA:    alu_result = $signed(op_a) >>> shamt;
            `ALU_MULQ:   alu_result = 64'd0;
            `ALU_CMPEQ:  alu_result = (op_a == op_b) ? 64'd1 : 64'd0;
            `ALU_CMPLT:  alu_result = (sa < sb) ? 64'd1 : 64'd0;
            `ALU_CMPLE:  alu_result = (sa <= sb) ? 64'd1 : 64'd0;
            `ALU_CMPULT: alu_result = (op_a < op_b) ? 64'd1 : 64'd0;
            `ALU_CMPULE: alu_result = (op_a <= op_b) ? 64'd1 : 64'd0;
            default:     alu_result = 64'd0;
        endcase
    end

    // ---------------- iterative multiplier ----------------
    wire is_mulq = id_ex_valid && (opcode == `INTM_GRP) && (id_ex_IR[11:5] == `MULQ_INST);
    localparam integer MUL_CYCLES = 64 / MUL_BITS;

    reg        mul_busy;
    reg [7:0]  mul_cnt;
    reg [63:0] mul_acc;
    reg [63:0] mul_a;
    reg [63:0] mul_b;

    wire [63:0] mul_chunk_prod = mul_a * mul_b[MUL_BITS-1:0];

    always @(posedge clock) begin
        if (reset) begin
            mul_busy <= 1'b0;
            mul_cnt  <= 8'd0;
            mul_acc  <= 64'd0;
            mul_a    <= 64'd0;
            mul_b    <= 64'd0;
        end else if (is_mulq) begin
            if (!mul_busy) begin
                mul_busy <= 1'b1;
                mul_cnt  <= 8'd0;
                mul_acc  <= 64'd0;
                mul_a    <= op_a;
                mul_b    <= op_b;
            end else if (mul_cnt < MUL_CYCLES) begin
                mul_acc <= mul_acc + mul_chunk_prod;
                mul_a   <= mul_a << MUL_BITS;
                mul_b   <= mul_b >> MUL_BITS;
                mul_cnt <= mul_cnt + 8'd1;
            end else begin
                mul_busy <= 1'b0;
                mul_cnt  <= 8'd0;
            end
        end else begin
            mul_busy <= 1'b0;
            mul_cnt  <= 8'd0;
        end
    end

    assign ex_stall_out = is_mulq && (!mul_busy || (mul_cnt < MUL_CYCLES));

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
    assign ex_alu_result_out = is_mulq ? mul_acc : (link_inst ? id_ex_NPC : alu_result);

endmodule

`default_nettype wire
