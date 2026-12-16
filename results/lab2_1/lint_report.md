# Lab 2-1 CPU RTL Static Lint / Synthesis-Risk Report

Date: 2026-12-16 (local workspace `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`)
Scope: baseline `results/lab2_1/rtl_pipe-fwd/` (9 files) and all 12 variants under `configs/lab2_1/`
(`pipe-nofwd`, `iter-mul1/2/4/8/16/32`, `pipe-nohaz`, `pipe-bid`, `pipe-alusub`, `pipe-earlyld`, `serial`).
Method: read-only static review + small Python scans; no git; no edits to lab/result/source files. The only file written is this report.
Local compile/elaborate checks were done with ModelSim `vlog`/`vopt` in temporary directories outside the workspace; simulation/DSE evidence is cited from existing `results/lab2_1/*` summaries.

---

## 1. Evidence and verification status

### 1.1 Simulation evidence (existing summaries)

Every configuration reviewed has a full 56-case pass record. For each simulation `summary.json`, the 9 merged RTL files for that configuration (variant files, with baseline fallback only for `pipe-nofwd`) were sha256-checked against the summary's `input_files` records: all 9/9 matched for all 13 configurations.

| Configuration | Simulator | Test count / pass | mean_cpi | all_cases_passed | all_passed | full_suite | eligible_for_comparison |
|---|---|---:|---:|---|---|---|---|
| baseline `pipe-fwd` | xrun | 56/56 | 3.160133088038037 | true | true | true | true |
| baseline `pipe-fwd` (VCS cross-check) | vcs | 56/56 | 3.160133088038037 | true | true | true | true |
| `iter-mul1` | xrun | 56/56 | 7.817824853556272 | true | true | true | true |
| `iter-mul2` | xrun | 56/56 | 5.42522650072754 | true | true | true | true |
| `iter-mul4` | xrun | 56/56 | 4.228927324313173 | true | true | true | true |
| `iter-mul8` | xrun | 56/56 | 3.6307777361059905 | true | true | true | true |
| `iter-mul16` | xrun | 56/56 | 3.3473055811729924 | true | true | true | true |
| `iter-mul32` | xrun | 56/56 | 3.254401350040793 | true | true | true | true |
| `pipe-nofwd` | xrun | 56/56 | 3.5458507843832296 | true | true | true | true |
| `pipe-nohaz` | xrun | 56/56 | 3.0973296658432132 | true | true | true | true |
| `pipe-bid` | xrun | 56/56 | 3.0564541642784797 | true | true | true | true |
| `pipe-alusub` | xrun | 56/56 | 3.160133088038037 | true | true | true | true |
| `serial` | xrun | 56/56 | 4.996969954025212 | true | true | true | true |
| `pipe-earlyld` | xrun | 56/56 | 2.9666991483607688 | true | true | true | true |

Evidence files: `results/lab2_1/sim_<cfg>/summary.json` (all have `test_count=56`, `full_suite=true`, `eligible_for_comparison=true`, and 56/56 cases with `passed=true`).

### 1.2 Existing synthesis evidence (supplementary, as of report time)

| DSE directory | Status | Area (µm²) | Worst slack (ns) | timing_met | mean_cpi |
|---|---|---:|---:|---|---:|
| `dse_pipe-fwd` | ok | 150491.32 | 18.944 | true | 3.160133088038037 |
| `dse_pipe-nofwd` | ok | 148890.615 | 19.931 | true | 3.5458507843832296 |
| `dse_pipe-nohaz` | ok | 150444.15 | 18.916 | true | 3.0973296658432132 |
| `dse_iter-mul8` | ok | 144848.474 | 19.354 | true | 3.6307777361059905 |
| `dse_serial` | ok | 145943.806 | 17.571 | true | 4.996969954025212 |

`dse_iter-mul1/`, `dse_pipe-alusub/`, `dse_pipe-bid/` had only `run_manifest.json` at report time (no `summary.json` yet); remaining variants have no DSE directory yet. Those variants are covered by RTL static/synthesis-risk checks and 56/56 simulation evidence, but do not yet have a Genus completion record.

### 1.3 Local compile/elaborate checks (ModelSim, temporary work dirs)

`vlog -sv` on a compilation unit mirroring the DSE flow (`define SYNTHESIS` + `sys_defs.vh` + 9 RTL files + `dse/core_area.v`) gave **0 errors / 0 warnings** for all 13 configurations; the same compile with `SYNTHESIS` undefined also gave **0 errors / 0 warnings** for all 13. `vopt -work work core_area` gave **0 errors / 0 warnings** for all 13 configurations. `default_nettype none` is active for every student module, so these results also confirm there are no implicit/undeclared nets in the student RTL.

---

## 2. Dimension 1 — Structural lint

### 2.1 `default_nettype none` / `wire` / undeclared identifiers

- Every student module file has `` `default_nettype none`` at line 2 and restores `` `default_nettype wire`` at the final line:
  - baseline: `pipeline.v:2,506`, `if_stage.v:2,38`, `id_stage.v:2,248`, `ex_stage.v:2,93`, `mem_stage.v:2,65`, `wb_stage.v:2,26`.
  - All variants keep the same directives on their changed files (`configs/lab2_1/<v>/*.v` lines 2 and last line).
- Given support modules `regfile.v`, `icache.v`, `cachemem.v` have no `default_nettype` directive (provided, unmodified in every configuration); their port declarations are explicit and complete.
- No undeclared identifiers: vlog compile under `default_nettype none` (0 errors/0 warnings) for all 13 configurations.
- All nets/regs are declared before use, including the new `pipe-earlyld` wires: `dmem_eff_*` declared at `configs/lab2_1/pipe-earlyld/pipeline.v:123-125` before use at `:203`, new regs at `:76-79`.

### 2.2 Multiple drivers

- Custom scan across all student modules found no signal driven by more than one procedural/continuous block. The only regex flag was `pipe-alusub/ex_stage.v` `sh_stage` (`:109-119`), which is an array of nets whose individual bit/element assignments are distinct (`sh_stage[0] = sh_in` at `:110`, `sh_stage[k+1][b]` per generated bit at `:117/:119`); manually confirmed it is not a multiple driver.
- `pipe-earlyld` new state is all in `pipeline.v`: `ex_mem_pre_issued_reg/ex_mem_pre_tag_reg` written only in the EX/MEM block (`pipeline.v:472-506`, reset at `:491-492`), `ex_iss_valid_reg/ex_iss_tag_reg` written only in their dedicated block (`:509-522`, reset `:516-517`).
- `pipe-bid` adds only combinational wires/one `id_cond_true` always block (`pipeline.v:379-391`); `pipe-nofwd` removes the `wb_hold_*` registers; `pipe-nohaz` changes one continuous assign; `serial` has a single FSM always block writing all serial state (`pipeline.v:273-339`, reset at `:274-286`).

### 2.3 Combinational loops

No combinational loop found in any configuration. Key dependency checks:

- Baseline forwarding/control: `pipeline.v:269-297` depends on registered `ex_mem_*`, `mem_wb_*`, `wb_hold_*`, `id_ex_*`; outputs feed registers only (`:374-502`) or `if_stage` PC D-input (`if_stage.v:22-29`).
- `iter-mul*`: `ex_stall_out` (`ex_stage.v:113`) depends on registered `id_ex_valid/IR` and multiplier regs `mul_busy/mul_cnt` (`ex_stage.v:73-84`); it feeds only sequential enables/front_stall (`pipeline.v:345,382-473`). No loop into `id_ex` registers combinationally.
- `pipe-bid`: `id_redirect` (`pipeline.v:403-404`) depends on `if_id` regs, `id_stage` decode, `id_rs*_val` (regs + EX/MEM combinational results + regfile), and `mem_stall_w` (from `ex_mem` regs/mem_stage state); it feeds `if_stage` PC D-input and pipeline register enables only. No loop.
- `pipe-nofwd`: hazard wires `haz_ex/haz_mem` and `load_use_stall` (`pipeline.v:310-316`) depend on pipeline registers and `id_stage` decode; feed register enables only.
- `pipe-nohaz`: `load_use_stall = 1'b0` (`pipeline.v:340`); no new logic.
- `pipe-earlyld`: `ex_req` (`pipeline.v:241`) depends on registered `id_ex_*`, `ex_iss_valid_reg`, and `mem_stage_issuing` (from `ex_mem`/mem_stage regs), not on `mem2proc_response`; `ex_req_accept` (`:243`) is used only as a D-input (`:508,:519`). `dmem_eff_command` drives `dmem_resp_gated` (`:263`) but `dmem_command`/`mem_stage_issuing` do not depend on `Dmem2proc_response`; no loop.
- `pipe-alusub`: purely combinational ALU with no feedback.
- `serial`: state transitions sequential only (`pipeline.v:273-339`); `mem_stall_w` feeds state D-input.

### 2.4 `always @*` completeness / latch risk / mixed blocking-nonblocking

- All combinational always blocks have complete assignment:
  - `id_stage.v:78-93` assigns defaults for all 14 controls before the `case`, plus illegal/valid gating `:205-226`.
  - baseline `ex_stage.v:31-38` (`default: op_b = brdisp` at `:42`), `:45-66` (`default: alu_result = 64'd0` at `:68`), `:69-81` (`default: cond_true = 1'b0` at `:79`).
  - `iter-mul*/ex_stage.v`: same complete blocks (lines shifted; `op_b` default at `:42`, `alu_result` default at `:68`, `cond_true` default at `:126` / `:128` depending on variant).
  - `pipe-alusub/ex_stage.v`: `op_b` default `:42`; `cmp_val` default `:80`; `alu_result` default `:157`; `cond_true` default `:173`.
  - `pipe-bid/pipeline.v:379-391`: `id_cond_true` has `default: 1'b0` at `:389`.
  - `serial/pipeline.v`: all state regs assigned in a single `case` with `default` at `:334-336` and full reset `:274-286`.
- No latch-prone combinational block found.
- No mixed blocking/non-blocking assignment in edge-triggered blocks: custom scan found only non-blocking `<=` in student `always @(posedge ...)` blocks (`regfile.v` uses non-blocking for the write port at `:55-59`; its read blocks are combinational `always @*`).

### 2.5 Reset coverage / X-safety of testbench-checked outputs

Testbench checks (`lab2/lab2_1/testbench/testbench.sv:152-183`): when `!reset` and `cycle_count>0`, it checks for X/Z on `pipeline_completed_insts`, `pipeline_error_status`, `proc2mem_command`, `proc2mem_addr` (when command != NONE), `proc2mem_data` (when BUS_STORE), and on `pipeline_commit_NPC`/`pipeline_commit_wr_en` (and `wr_idx`/`wr_data` when `wr_en`).

- Baseline:
  - All pipeline state regs reset: IF/ID, ID/EX, EX/MEM, MEM/WB (`pipeline.v:374-502`), `wb_hold_*` (`:277-281`), `imem_fill_*` (`:202-206`); `if_stage` PC (`if_stage.v:22-24`), `mem_stage` FSM state/tag (`mem_stage.v:41-43`).
  - Public outputs: `proc2mem_command/addr/data` (`pipeline.v:223-225`), `pipeline_completed_insts/error_status/commit_*` (`:360-367`); `mem_stage` command/data (`mem_stage.v:30-32`); `wb_stage` write enable (`wb_stage.v:19-22`). With resets applied, `dmem_command=BUS_NONE`, `imem_command=BUS_NONE` (icache `miss_outstanding` reset at `icache.v:88-94`), `proc2mem_addr` comes from `if_stage_pc=0`, and commit outputs are known 0/known reset values. During idle bubbles, `mem_wb` valid/control are cleared (`pipeline.v:475-502`) so commit/enable are known 0.
  - Given `regfile.v` has no reset on `registers[]` (`regfile.v:25-59`); reads of unwritten registers are X. This is provided-module behavior (unchanged in all variants), and the 56 test programs pass; it is recorded as NOTE G-02.
- `iter-mul*`: new multiplier state `mul_busy/mul_cnt/mul_acc/mul_a/mul_b` all reset (`ex_stage.v:84-90`); `ex_stall_out` (`:113`) is gated by `is_mulq` (requires `id_ex_valid`, reset 0) so stall is known 0 after reset. `ex_mem` bubble branch clears valid/control (`pipeline.v:464-473`), preserving known outputs.
- `pipe-bid`: no new state regs; `id_redirect` (`pipeline.v:403-404`) is gated by `if_id_valid_reg` (reset 0) and `id_cond_branch/uncond_branch` from `id_stage` (gated by `if_id_valid_inst`, `id_stage.v:215-226`); `if_stage` PC reset `if_stage.v:22-24`. No X escape on checked outputs.
- `pipe-nofwd`: removes `wb_hold_*`; remaining registers keep baseline resets (`pipeline.v:350-...`); `ex_ra_fwd/ex_rb_fwd` are simply `id_ex_rega_reg/id_ex_regb_reg` (reset 0) (`pipeline.v:269-270`).
- `pipe-nohaz`: no new state; baseline reset coverage unchanged; `load_use_stall=1'b0` is known.
- `pipe-earlyld`: new regs reset at `pipeline.v:491-492` (`ex_mem_pre_issued_reg`, `ex_mem_pre_tag_reg`) and `:516-517` (`ex_iss_valid_reg`, `ex_iss_tag_reg`). `ex_req` is additionally gated by `!reset` (`:241`) and by `id_ex_valid_reg` (reset 0); `dmem_eff_command` falls back to `BUS_NONE` when `dmem_command=BUS_NONE` and `ex_req=0`. `proc2mem_*` muxes at `:255-257`; commit outputs unchanged baseline logic shifted to `:394-401`. Checked outputs are known during reset/idle.
- `pipe-alusub`: combinational-only change, no new state registers; baseline reset coverage unchanged.
- `serial`: all FSM state registers reset (`pipeline.v:274-286`: `state`, `pc_reg`, `ir_reg`, `npc_reg`, `next_pc_reg`, `result_reg`, `dest_idx_reg`, `dest_we_reg`, `mem_addr_reg`, `store_data_reg`, `mem_rd_reg`, `mem_wr_reg`). `pipeline_completed_insts/error_status` (`:259-262`) depend on reset `state=S_IF`; commit outputs (`:254-266`) depend on reset regs; `wb_reg_wr_en` is 0 when `state!=S_WB`. `proc2mem_*` from reset `state`/`pc_reg` and given icache/mem_stage; known.

---

## 3. Dimension 2 — Width / signedness

- Baseline widths/signedness were rechecked:
  - `shamt = op_b[5:0]` (`ex_stage.v:40`) is 6 bits, exact for 64-bit shifts (0..63); `ALU_SRA` uses `$signed(op_a) >>> shamt` (`:57`); `ALU_SRL/SLL` use unsigned shifts (`:55-56`).
  - Literal is zero-extended 8-bit: `zext8 = {56'b0, id_ex_IR[20:13]}` (`ex_stage.v:26`); dispatch uses `lit = if_id_IR[12]` (`id_stage.v:47,130`). Memory displacement is sign-extended 16-bit: `sext16 = {{48{id_ex_IR[15]}}, id_ex_IR[15:0]}` (`ex_stage.v:27`). Branch displacement sign-extended 21-bit then shifted left 2: `brdisp = {{41{id_ex_IR[20]}}, id_ex_IR[20:0], 2'b00}` (`ex_stage.v:28`; 41+21+2 = 64 bits).
  - Signed compares use `$signed` (`ex_stage.v:41,60-61`); unsigned compares use unsigned `op_a/op_b` (`:62-63`). Conditional branch signed compares use `$signed(id_ex_rega)` (`:73-78`).
  - 64-bit arithmetic naturally wraps modulo 2^64; `MULQ` `op_a * op_b` assigned to 64 bits (`ex_stage.v:58`) takes low 64 bits. Link/NPC: `link_inst ? id_ex_NPC : alu_result` (`ex_stage.v:88-89`), `id_ex_NPC` is PC+4 from `if_stage.v:20,32`; branch target `is_jsr_grp ? id_ex_regb : (id_ex_NPC + brdisp)` (`ex_stage.v:86`) for JSR target and PC+4-relative branch.
- `iter-mul*`:
  - `MUL_BITS` used only in constant contexts: `MUL_CYCLES = 64 / MUL_BITS` (`ex_stage.v:74`), `mul_b[MUL_BITS-1:0]` (`:82`), shifts `mul_a << MUL_BITS` / `mul_b >> MUL_BITS` (`:100-101`). For all six values 1/2/4/8/16/32, `MUL_CYCLES` is an exact integer (64/32/16/8/4/2), slice is legal, and `mul_cnt[7:0]` (max 64) does not overflow. `mul_cnt < MUL_CYCLES` compares 8-bit unsigned with positive integer constant; safe.
  - `mul_chunk_prod = mul_a * mul_b[MUL_BITS-1:0]` (`:82`): both operands unsigned, assigned to 64 bits -> low 64 bits of the partial product; `mul_acc` accumulation wraps at 64 bits as intended. No sign-extension issue.
  - Robustness note I-01: parameter is unconstrained in RTL; values not dividing 64, 0, or >64 would truncate/illegal-slice; all shipped variants use valid values.
- `pipe-alusub`:
  - Shared adder `wire [64:0] addsub = {1'b0, op_a} + {1'b0, add_b} + {64'b0, sub_sel}` (`ex_stage.v:63`); carry-out `addsub[64]` (`:65`) gives unsigned `a>=b` for the subtracted form; signed less `lt_signed` (`:68`) handles opposite signs separately and same signs via `sum[63]`; `CMPEQ/CMPLT/CMPLE/CMPULT/CMPULE` results are 1-bit `cmp_val` zero-extended to 64 via `{63'b0, cmp_val}` (`:83`). Correct widths; no signed-shift issue.
  - Barrel shifter is 64-bit throughout (`sh_in/sh_stage[0:6]/sh_out`, `:101-131`); SLL via bit reversal; SRA fill `op_a[63]`, SRL fill 0 (`:96-99`); 6 shift stages for `shamt[5:0]`.
  - `ALU_MULQ` retains `wire [63:0] mul_result = op_a * op_b` (`:134`), low 64 bits, matching baseline.
- `pipe-bid`:
  - ID branch target displacement: `{{41{if_id_IR_reg[20]}}, if_id_IR_reg[20:0], 2'b00}` (`pipeline.v:395-397`), 64 bits; JSR target `id_rs2_val` (`:396`), 64 bits; signed branch conditions use `$signed(id_rs1_val)` (`:383-388`). `id_rs*_val` all 64-bit (`:371-377`). No truncation.
- `pipe-earlyld`:
  - `ex_req_addr = {ex_alu_result_w[63:3], 3'b000}` (`pipeline.v:240`) is 64-bit aligned; `ex_req_cmd` 2 bits (`:239`); `ex_mem_pre_tag_reg`/`ex_iss_tag_reg` 4 bits (`:77,79`), matching `mem2proc_response/tag` width 4 (`pipeline.v:7,9`, `mem_stage.v:12`). `wait_tag` 4 bits (`mem_stage.v:44`). No width mismatch.
- `pipe-nofwd`, `pipe-nohaz`, `serial`: no new arithmetic widths beyond baseline types; serial state localparams 3 bits with 6 states and `default` recovery (`serial/pipeline.v:49-54,334-336`); datapath regs 64-bit/5-bit match baseline.

---

## 4. Dimension 3 — Synthesizability and DSE compile flow

- Student RTL contains no `initial`, no `#` delay, no `$display/$write/$readmem/$fopen/$finish/$fatal`, no `real`, no `fork/join`, no `while/repeat/forever`, no hierarchical references, no tasks/functions, no `` `include/`ifdef/`define`` in the student files (custom token scan across all 13 merged configs returned no hits in the 6 student modules; only the module parameter syntax `#(` of `iter-mul` is present, not a delay).
- Loop variables: no runtime `for/while` loops in student RTL; `iter-mul` uses `parameter integer MUL_BITS`; `pipe-alusub` uses `genvar gi_in`, `genvar k, b`, `genvar gi_out` in named generate loops (`ex_stage.v:102-131`), with `localparam integer SH = (1 << k)` inside the generate block (`:114`); valid Verilog-2001/SV generate constructs (vlog/vopt `-sv` clean).
- How DSE compiles RTL (confirmed from source):
  - `lab2/lab2_1/dse/dse.py:216-222` builds `compilation_unit.sv` with:
    1) `` `define SYNTHESIS``, 2) `` `include ".../inputs/sys_defs.vh"``, 3) `` `include`` of every RTL file from `dse/rtl.f`, 4) `` `include ".../core_area.v"``.
  - `lab2/lab2_1/dse/synth_area.tcl:11` executes `read_hdl -sv $compilation_unit`, then `:12` `elaborate core_area`; `:14` `check_design -unresolved`; `:15-17` `syn_generic/syn_map/syn_opt`; `:22` `write_hdl`.
  - `sys_defs.vh:102-106`: when `SYNTHESIS` is defined, `` `define SD`` expands empty; in simulation `SD` expands `#1`. Student modules do not use `` `SD``; the given modules do: `regfile.v:58`, `icache.v:90-101`, `cachemem.v:32-42`. Thus synthesis removes simulation-only `#1` in given modules and student modules have no delay syntax at all.
  - Simulation compile flow (`lab2/lab2_1/run/run_tests.py:113-136`) builds `compile_unit.sv` starting with `sys_defs.vh` then RTL files then `mem.v/testbench.sv`, with xrun `-64bit -sv` or VCS `-full64 -sverilog`; no `SYNTHESIS` define, so `SD=#1` in given modules.
- All variants keep the same 9-file RTL pattern and `dse/rtl.f` remains the same 9 entries; no new files were added in any variant. `serial` keeps `if_stage.v` and `wb_stage.v` in the filelist though they are uninstantiated (see S-01); Genus `elaborate core_area` only uses instantiated modules, and `dse_serial` succeeded (`status=ok`, `timing_met=true`).
- Synthesis-risk notes specific to variants:
  - `pipe-alusub`: nested 64-wide generate loops and `wire [63:0] sh_stage [0:6]` array; accepted cleanly by vlog/vopt `-sv`; Genus `read_hdl -sv` should support these, but no `dse_pipe-alusub/summary.json` existed at report time (pending DSE confirmation; note A-01).
  - `pipe-earlyld`: new combinational output path from input `mem2proc_data` through forwarding mux `ex_ra_fwd/ex_rb_fwd` (`pipeline.v:321-331`) into `ex_req_addr/ex_req_data` and out to `proc2mem_addr/proc2mem_data` (`:236-257`) — an input-to-output combinational feedthrough (no internal loop because `mem.v` registers its outputs, but STA will see an in2out path, plus a long `id_ex -> ALU -> proc2mem_*` path). Also `!reset` is used combinationally in `ex_req` (`:241`), adding reset-to-output gating logic. Synthesisable, but flagged as note E-01; verify timing when `dse_pipe-earlyld` is run.
  - `iter-mul*`: synthesisable; `mul_busy/mul_cnt/mul_acc/mul_a/mul_b` have reset; `ex_stall_out` is a normal combinational stall; DSE evidence exists for `iter-mul8` (`ok`, `timing_met=true`), `dse_iter-mul1` incomplete at report time.

---

## 5. Dimension 4 — Parameter consistency and variant completeness

### 5.1 `MUL_BITS` consistency table (all iter-mul variants)

Extracted directly from each variant's `ex_stage.v` parameter default and `pipeline.v` instance override. **All six match; no mismatch found.**

| Variant | `ex_stage.v` default (line 5) | `pipeline.v` override (line 300) | Match | `MUL_CYCLES = 64/MUL_BITS` | 56/56 sim mean_cpi |
|---|---|---|---:|---:|---:|
| `iter-mul1` | `parameter integer MUL_BITS = 1` | `ex_stage #(.MUL_BITS(1)) ex_stage_0 (` | YES | 64 | 7.817824853556272 |
| `iter-mul2` | `parameter integer MUL_BITS = 2` | `ex_stage #(.MUL_BITS(2)) ex_stage_0 (` | YES | 32 | 5.42522650072754 |
| `iter-mul4` | `parameter integer MUL_BITS = 4` | `ex_stage #(.MUL_BITS(4)) ex_stage_0 (` | YES | 16 | 4.228927324313173 |
| `iter-mul8` | `parameter integer MUL_BITS = 8` | `ex_stage #(.MUL_BITS(8)) ex_stage_0 (` | YES | 8 | 3.6307777361059905 |
| `iter-mul16` | `parameter integer MUL_BITS = 16` | `ex_stage #(.MUL_BITS(16)) ex_stage_0 (` | YES | 4 | 3.3473055811729924 |
| `iter-mul32` | `parameter integer MUL_BITS = 32` | `ex_stage #(.MUL_BITS(32)) ex_stage_0 (` | YES | 2 | 3.254401350040793 |

### 5.2 File deltas / completeness per variant

All variant directories were compared file-by-file (sha256) against `results/lab2_1/rtl_pipe-fwd/`; missing files fall back to baseline for review/merge as specified.

- `iter-mul1/2/4/8/16/32` (all 9 files present): only `ex_stage.v` and `pipeline.v` differ from baseline; the other 7 files are byte-identical to baseline. Each contains added `MUL_BITS` parameter, `id_ex_valid` input port, `ex_stall_out` output port, iterative multiplier, and pipeline stall plumbing.
- `pipe-alusub` (all 9 present): only `ex_stage.v` differs from baseline (187 lines vs 93); all other 8 files byte-identical.
- `pipe-bid` (all 9 present): only `if_stage.v` (port rename `branch_redirect/branch_target_pc`) and `pipeline.v` differ; other 7 byte-identical.
- `pipe-nofwd` (only `pipeline.v` present): `pipeline.v` differs (482 lines vs 506); other 8 files correctly fall back to baseline; summary `input_files` hash check confirms the merged 9-file set matches the passing simulation.
- `pipe-nohaz` (all 9 present): only `pipeline.v` differs (506 lines vs 506; `load_use_stall = 1'b0` at line 340); other 8 byte-identical.
- `pipe-earlyld` (all 9 present): `mem_stage.v` (84 lines vs 65) and `pipeline.v` (555 lines vs 506) differ; other 7 byte-identical.
- `serial` (all 9 present): only `pipeline.v` differs (360 lines vs 506); other 8 files byte-identical to baseline. `if_stage.v` and `wb_stage.v` remain present as files but are **not instantiated** in serial `pipeline.v` (checked; see S-01).

### 5.3 Verilog-2001 / SystemVerilog compatibility

- Both simulation (`xrun -64bit -sv` / VCS `-sverilog`, `run_tests.py:119-136`) and synthesis (`read_hdl -sv`, `synth_area.tcl:11`) use SV mode. All student code is Verilog-2001-style (`wire/reg`, `always @*`, `always @(posedge clock)`, `localparam`, `generate`, `genvar`, `$signed`, `parameter integer`) with no SV-only types (`logic`, `always_ff`, `enum`, etc. were scanned: none present).
- ModelSim `vlog -sv`/`vopt` compile and elaborate all 13 configs cleanly (0 errors, 0 warnings) in both `SYNTHESIS` and non-`SYNTHESIS` modes for `vlog`.
- `pipe-alusub` uses a few newer-but-standard constructs (net array `sh_stage`, multiple `genvar` declarations, `localparam` inside a named generate for-loop). These are legal under SV and accepted by `vlog/vopt -sv`; if a strict Verilog-2001-only tool were used, the generate/localparam syntax would be the only portability item to recheck (note A-01).

---

## 6. Dimension 5 — Instance wiring / port consistency

All instantiations were checked against module definitions; vlog + vopt elaborate of `core_area` (which instantiates `pipeline` with all 15 debug outputs left open) produced 0 warnings for all 13 configs.

- `pipeline` top-level ports (`pipeline.v:4-34`) match `core_area.v:22-39` and `testbench.sv:47-81` in names/widths across all variants (variants only change internal logic, except `pipe-bid/if_stage.v` internal port rename).
- `if_stage`:
  - baseline/normal variants: `pipeline.v:146-159` connects `clock, reset, mem_wb_valid_inst, ex_mem_take_branch, ex_mem_target_pc, Imem2proc_data, Imem_valid, front_stall, if_NPC_out, if_IR_out, proc2Imem_addr, if_valid_inst_out` to `if_stage.v:4-17` (12 ports; exact match).
  - `pipe-bid`: `if_stage.v:8-9` renamed inputs to `branch_redirect/branch_target_pc`; `pipeline.v:157-170` connects those exact names (`:161-162`). Match verified by vopt.
  - `serial`: no `if_stage` instance; `icache.proc2Icache_addr` is driven directly by `pc_reg` (`serial/pipeline.v:118` area; see lines 116-118 / `serial/pipeline.v:120`), and `fill_line_match` uses `pc_reg[31:3]`; expected.
- `icache`: all 9 port connections in `pipeline.v` (baseline `:161-179`; serial shifted with `pc_reg`) match `icache.v:5-29`, widths 1/4/64/7/22/2 etc. match. `serial` keeps `Imem2proc_response=imem_resp_gated`, `Imem_data_w=mem2proc_data`, `Imem_tag_w=mem2proc_tag`; consistent.
- `cachemem128x64`: all 11 connections `wr1_en/wr1_tag/wr1_idx/wr1_data/rd1_tag/rd1_idx/rd1_data/rd1_valid` + clock/reset match `cachemem.v:1-21`; widths 7/22/64/1 match in all variants.
- `id_stage` (contains `regfile_0`):
  - `id_stage` ports in `pipeline.v` (baseline `:234-263`; pipe-bid shifted) match `id_stage.v:4-33`; serial instance `serial/pipeline.v:186-215` matches too.
  - Inside `id_stage.v:54-63`, `regfile_0` connections `rda_idx/ra, rda_out/ra_value, rdb_idx/rb, rdb_out/rb_value, wr_idx/wb_reg_wr_idx_out, wr_data/wb_reg_wr_data_out, wr_en/wb_reg_wr_en_out, wr_clk/clock` match `regfile.v:14-16`; widths 5/64/1 match.
- `ex_stage`:
  - baseline/normal variants: `pipeline.v:299-314` (baseline) matches `ex_stage.v:4-19`; 11 inputs + 3 outputs + clock/reset.
  - `iter-mul*`: `ex_stage.v:4-23` adds parameter `MUL_BITS`, input `id_ex_valid`, output `ex_stall_out`; `pipeline.v:300-317` supplies `.MUL_BITS(...)`, `.id_ex_valid(id_ex_valid_reg)` (`:312`), `.ex_stall_out(ex_stall_w)` (`:316`). All match; vopt clean.
  - `pipe-alusub`: same port list as baseline `ex_stage.v:4-19`; pipeline unchanged.
  - `serial`: connects baseline `ex_stage` (`serial/pipeline.v:218-233`) with `id_ex_NPC=npc_reg, id_ex_IR=ir_reg, id_ex_rega=id_ra_value, id_ex_regb=id_rb_value, ...`; all port names/widths match baseline `ex_stage.v`.
- `mem_stage`:
  - baseline/normal: `pipeline.v:317-332` matches `mem_stage.v:4-19`.
  - `pipe-earlyld`: `mem_stage.v:4-21` adds inputs `ex_mem_pre_issued` and `ex_mem_pre_tag[3:0]`; `pipeline.v:352-360` connects `.ex_mem_pre_issued(ex_mem_pre_issued_reg)` (`:356`), `.ex_mem_pre_tag(ex_mem_pre_tag_reg)` (`:357`). All other connections unchanged; vopt clean.
  - `serial`: baseline `mem_stage` port connections (`serial/pipeline.v:236-251`) supply `ex_mem_rd_mem((state==S_MEM)&&mem_rd_reg)`, `ex_mem_wr_mem((state==S_MEM)&&mem_wr_reg)`, `ex_mem_rega=store_data_reg`, `ex_mem_alu_result=mem_addr_reg`; names/widths match.
- `wb_stage`:
  - baseline/normal/pipe-bid/pipe-earlyld: `pipeline.v:345-358` (baseline) connections match `wb_stage.v:4-17`; widths 64/5/1 match.
  - `serial`: no `wb_stage` instance; writeback/commit driven directly from serial regs (`serial/pipeline.v:254-266`), and `id_stage` regfile write ports receive `wb_reg_wr_en/idx/data` assigns (`:254-256`, wires declared at `:101-103` area). Port names to `id_stage` match `id_stage.v:9-11`.
  - `pipe-bid`: `wb_stage` unchanged; `mem_wb_take_branch_reg` still wired but ignored by `wb_stage` as before.

---

## 7. Findings / risk register

Severity: BLOCKER / MAJOR / MINOR / NOTE. No BLOCKER or MAJOR findings.

| ID | Severity | Configs affected | Location (file:line) | Description | Recommendation |
|---|---|---|---|---|---|
| G-01 | MINOR | baseline `pipe-fwd`, `iter-mul1/2/4/8/16/32`, `pipe-nofwd`, `pipe-nohaz`, `pipe-bid`, `pipe-alusub`, `pipe-earlyld` (all pipelined configs; NOT `serial`) | baseline `results/lab2_1/rtl_pipe-fwd/pipeline.v:360-363`, `mem_stage.v:27-39`; unchanged in all pipe variants; `serial/pipeline.v:259-262,328-332` fixes by terminal states | HALT/illegal commit does not quiesce younger instructions: when HALT/illegal is in MEM/WB, a younger store can still be in MEM/EX and cause a memory side effect in the cycle the testbench reports terminal status/dumps memory; fetch may also run past the end of a tiny image. Inherited from baseline audit F-01; 56 tests do not trigger it. In `pipe-earlyld` a younger store can issue even earlier (in EX) under the same terminal-status timing. | Flush/freeze IF/ID/EX/MEM on `mem_wb_halt`/`mem_wb_illegal` (or gate dmem request when halt/illegal is pending). `serial` naturally avoids this with `S_HALT`/`S_ILL` terminal states. |
| G-02 | NOTE | all configs | given `regfile.v:25-59` (identical in all configs) | Given regfile has no reset on `registers[]`; reads of unwritten registers are X. Not student RTL and module is required unchanged; 56 tests pass (init-before-read). | No change (given module); keep the provided module unmodified. |
| G-03 | NOTE | all configs (shared inherited baseline style) | baseline `id_stage.v:49`, `ex_stage.v:22`, `pipeline.v:107-108` area, `wb_stage.v:4-17` unusued inputs (`mem_wb_NPC/mem_wb_take_branch`), etc.; `pipe-bid/pipeline.v:145,359` adds `id_is_branch` unused | Unused/debug-only signals and ports exist (e.g., `jsr_fn` unused in baseline `ex_stage`/`id_stage`; `wb_stage` clock/reset/NPC/take_branch unused; `last_index/last_tag` observed only). No functional/lint error; synthesis prunes. | Clean up or comment as reserved observation ports if desired. |
| I-01 | NOTE | `iter-mul1/2/4/8/16/32` | `iter-mul8/ex_stage.v:73-113` (same structure all six; parameter line `:4-6`) | Multiplier FSM in `ex_stage` does not observe `mem_stall_w`; when a multiply is in EX while an older memory op holds MEM (`mem_stall_w=1`), `mul_cnt/mul_acc` continue counting and, if the multiply finishes while still stalled, `mul_busy` clears and the multiply restarts from `op_a/op_b` when the stall persists. Functional result is still correct (result is only captured when `is_mulq && mul_busy && mul_cnt==MUL_CYCLES`, and `ex_mem` holds/bubbles under `mem_stall_w`/`ex_stall_w`), but cycles are wasted and `MUL_BITS` is unconstrained (must divide 64 and satisfy 1<=MUL_BITS<=64). | Optional: gate multiplier advance with `!mem_stall_w` or freeze `mul_cnt`/`mul_acc` during memory stalls; validate parameter values with an elaboration assertion or comment. |
| A-01 | NOTE | `pipe-alusub` | `pipe-alusub/ex_stage.v:67-70,101-131,134,138-159,163-175` | `wire ge_uns = cout` at `:69` is unused (only `lt_uns = ~cout` used). Area-optimized ALU uses 65-bit addsub, unified barrel shifter with generate loops and `localparam` inside named generate; legal in SV, vlog/vopt clean, 56/56 pass, cycle-equivalent mean_cpi to baseline. No `dse_pipe-alusub/summary.json` yet at report time. | Remove unused `ge_uns`; run DSE to confirm Genus accepts net-array/generate style and timing. |
| B-01 | NOTE | `pipe-bid` | `pipe-bid/pipeline.v:134,145,323,359,403-404,527` | `id_is_branch` (`:145,359`) is assigned but unused; `ex_take_branch_w`/`ex_branch_target_w` (`:134,323`) and `ex_mem_take_branch_reg`/`mem_wb_take_branch_reg` (`:527` area) are still driven/captured but no longer used for redirect (branch resolved in ID). Dead EX branch result logic is redundant (synthesis may prune). ID redirect logic itself is gated by `if_id_valid_reg`, `!load_use_stall`, `!mem_stall_w` (`:403-404`) and ID forwarding covers EX/MEM/WB (`:361-377`). | Remove dead wires/registers or document as observation-only; no functional change required. |
| N-01 | NOTE | `pipe-nofwd` | `pipe-nofwd/pipeline.v:266-267,269-270,310-316,440` | `ex_rs1/ex_rs2` (`:266-267`) are now unused; `load_use_stall` is reused as a general two-stage (EX+MEM) RAW interlock (`haz_ex/haz_mem`, `:310-316`). Correct with given `regfile.v` because `regfile.v:33-50` provides WB-to-ID internal forwarding for a producer in WB; if the regfile were replaced without that forwarding, the two-cycle stall would not cover the WB producer. All 56 tests pass and `dse_pipe-nofwd` ok. | Remove unused `ex_rs1/ex_rs2`; keep dependency on given regfile forwarding documented. |
| H-01 | NOTE | `pipe-nohaz` | `pipe-nohaz/pipeline.v:337-342` | `load_use_stall = 1'b0` removes the load-use bubble and relies on `mem_stall_w` freezing the consumer in EX while the load is in MEM and on `mem_result_w` being valid in the release cycle (forwarded through `ex_mem_fwd_ok` in the unchanged forwarding muxes). Safe for the fixed 4-cycle registered memory model and all 56 tests; would be unsafe for a zero-latency/no-stall memory or if `mem_result_w` were not valid when `mem_stall_w` deasserts. Dead hold branches remain in `if_id`/`id_ex` always blocks. | Keep as fixed-environment DSE variant; document assumption. |
| E-01 | NOTE | `pipe-earlyld` | `pipe-earlyld/pipeline.v:236-263,321-331` | Early memory issue drives `proc2mem_addr/data` from `ex_alu_result_w`/`ex_ra_fwd` combinationally during EX; `ex_ra_fwd/ex_rb_fwd` can select `mem_result_w` (which includes input `Dmem2proc_data`) (`:321-331`), so there is a combinational input-to-output feedthrough `mem2proc_data -> proc2mem_addr/data` and a long `id_ex -> forwarding/ALU -> proc2mem_*` path. No internal combinational loop (memory outputs are registered in given `mem.v`; `dmem_command` does not depend on `Dmem2proc_response`), and `!reset` in `ex_req` (`:241`) adds reset-to-output gating. Functional tests 56/56 pass, but STA/synthesis risk is untested until DSE runs. | Run DSE/STA for `pipe-earlyld`; if timing/in2out path is an issue, register early-issue address/data or gate only on registered state. Confirm acceptable reset-gating style. |
| E-02 | NOTE | `pipe-earlyld` | `pipe-earlyld/pipeline.v:241-243,508-521`; `pipe-earlyld/mem_stage.v:31-47,52-80` | Early-issue protocol depends on given `mem.v` semantics: load data is captured by memory at request acceptance, returned tag is a one-cycle pulse with fixed 4-cycle latency, and tags are not reused before data return. A pre-issued load held in EX whose tag returns before it reaches EX/MEM would miss `data_ready` and hang. Analysis of current pipeline order shows the younger request is accepted at least one cycle after the older request, and it enters EX/MEM at the older op's resolution, so the younger tag always arrives after it is in EX/MEM; verified also for back-to-back early loads/stores and held-in-EX cases. Also, pre-issued STQ performs its bus write in EX (before older load returns), relying on load-data capture at acceptance for ordering. | Keep as fixed-memory optimization; document/guard the latency/tag assumptions if memory model or pipeline changes. |
| S-01 | NOTE | `serial` | `serial/pipeline.v` has no `if_stage_0`/`wb_stage_0` instances; files `if_stage.v`/`wb_stage.v` remain in the 9-file RTL list (baseline copies) | Uninstantiated modules are compiled by simulation and present in `rtl.f` but not elaborated by `elaborate core_area`; vlog/vopt clean, `dse_serial` ok. No unresolved references. | Optional: keep (filelist must remain 9 files; no harm) or comment as unused. |
| S-02 | NOTE | `serial` | `serial/pipeline.v:259-262,328-332` | `pipeline_completed_insts` is 1 whenever `state==S_WB` or `state==S_HALT`; in `S_HALT`, it stays 1 every cycle while error status `HALTED_ON_HALT` is held. The testbench stops on the first error-status cycle and records HALT once (`testbench.sv:173-198`), so acceptance is correct; a longer-running consumer that ignored error status would see repeated completed=1 in S_HALT. Similarly `S_ILL` holds `completed_insts=0` and `HALTED_ON_ILLEGAL`. | Terminal states are intended; if reused beyond testbench, qualify completed with edge/one-shot state. |

### Severity counts (unique findings)

- BLOCKER: **0**
- MAJOR: **0**
- MINOR: **1** (G-01, inherited pipelined HALT/illegal non-quiescence; `serial` unaffected)
- NOTE: **11** (G-02, G-03, I-01, A-01, B-01, N-01, H-01, E-01, E-02, S-01, S-02)
- Tool lint warnings (vlog/vopt): **0** for all 13 configurations.
- Parameter mismatch (`MUL_BITS` default vs override): **0** mismatches across `iter-mul1/2/4/8/16/32`.

---

## 8. Summary table — file/module | lines | checks passed | warnings | severity

### 8.1 Baseline `results/lab2_1/rtl_pipe-fwd/`

| File/module | Lines | Checks passed | Warnings | Severity |
|---|---:|---|---|---|
| `pipeline.v` (`pipeline`) | 506 | vlog/vopt 0/0; always complete; resets complete; outputs known; hash matches `sim_pipe-fwd`; 56/56 | G-01 (HALT/illegal young-op behavior); shared G-03 unused/debug signals | MINOR |
| `if_stage.v` (`if_stage`) | 38 | vlog/vopt 0/0; reset PC; port wiring match; 56/56 | none beyond shared G-03 | NOTE |
| `id_stage.v` (`id_stage`) | 248 | vlog/vopt 0/0; defaults complete; illegal/valid gating; regfile wiring match; 56/56 | `jsr_fn` unused (`:49`), shared G-03 | NOTE |
| `ex_stage.v` (`ex_stage`) | 93 | vlog/vopt 0/0; complete `case` defaults; width/sign checks; 56/56 | `jsr_fn` unused (`:22`), shared G-03 | NOTE |
| `mem_stage.v` (`mem_stage`) | 65 | vlog/vopt 0/0; reset state/tag; complete 1-bit FSM case; 56/56 | G-01 interaction; shared G-03 | NOTE |
| `wb_stage.v` (`wb_stage`) | 26 | vlog/vopt 0/0; write-enable gating; port wiring; 56/56 | unused ports (`clock/reset/NPC/take_branch`), shared G-03 | NOTE |
| `regfile.v` (`regfile`, given) | 61 | vlog/vopt 0/0; unchanged hash; matches given module; 56/56 | G-02 no reset on register array | NOTE |
| `icache.v` (`icache`, given) | 105 | vlog/vopt 0/0; unchanged hash; `SD` macro only; 56/56 | given module, none | NOTE |
| `cachemem.v` (`cachemem128x64`, given) | 46 | vlog/vopt 0/0; unchanged hash; `SD` macro only; 56/56 | given module, none | NOTE |

### 8.2 Variants (changed files listed; other files byte-identical to baseline or baseline fallback for `pipe-nofwd`)

| Configuration / files changed | Lines | Checks passed | Warnings | Severity |
|---|---:|---|---|---|
| `iter-mul1`: `ex_stage.v`, `pipeline.v` (other 7 identical) | 140 / 521 | vlog/vopt 0/0; MUL_BITS 1=1 (match); hash vs `sim_iter-mul1` OK; 56/56 | G-01; I-01 (FSM ignores mem_stall, param robustness); shared G-02/G-03 | MINOR (G-01) + NOTE |
| `iter-mul2`: `ex_stage.v`, `pipeline.v` | 140 / 521 | vlog/vopt 0/0; MUL_BITS 2=2 (match); hash OK; 56/56 | G-01; I-01; shared G-02/G-03 | MINOR + NOTE |
| `iter-mul4`: `ex_stage.v`, `pipeline.v` | 140 / 521 | vlog/vopt 0/0; MUL_BITS 4=4 (match); hash OK; 56/56 | G-01; I-01; shared G-02/G-03 | MINOR + NOTE |
| `iter-mul8`: `ex_stage.v`, `pipeline.v` | 140 / 521 | vlog/vopt 0/0; MUL_BITS 8=8 (match); hash OK; 56/56; `dse_iter-mul8` ok timing_met | G-01; I-01; shared G-02/G-03 | MINOR + NOTE |
| `iter-mul16`: `ex_stage.v`, `pipeline.v` | 140 / 521 | vlog/vopt 0/0; MUL_BITS 16=16 (match); hash OK; 56/56 | G-01; I-01; shared G-02/G-03 | MINOR + NOTE |
| `iter-mul32`: `ex_stage.v`, `pipeline.v` | 140 / 521 | vlog/vopt 0/0; MUL_BITS 32=32 (match); hash OK; 56/56 | G-01; I-01; shared G-02/G-03 | MINOR + NOTE |
| `pipe-alusub`: `ex_stage.v` only | 187 | vlog/vopt 0/0; widths/signed/carry verified; hash OK; 56/56; cycle-equal baseline | A-01 (unused `ge_uns`, generate style/DSE pending); G-01; shared G-02/G-03 | MINOR + NOTE |
| `pipe-bid`: `if_stage.v`, `pipeline.v` | 38 / 568 | vlog/vopt 0/0; ID forwarding/redirect hazards checked; port rename matched; hash OK; 56/56 | B-01 (unused `id_is_branch`/dead EX branch outputs); G-01; shared G-02/G-03 | MINOR + NOTE |
| `pipe-nofwd`: `pipeline.v` only (8 fallback baseline) | 482 | vlog/vopt 0/0; EX+MEM hazard stalls verified; regfile forwarding dependency noted; hash OK; 56/56; `dse_pipe-nofwd` ok timing_met | N-01 (unused `ex_rs1/2`, regfile-forwarding dependency); G-01; shared G-02/G-03 | MINOR + NOTE |
| `pipe-nohaz`: `pipeline.v` only | 506 | vlog/vopt 0/0; load-use release/bypass analysis; hash OK; 56/56; `dse_pipe-nohaz` ok timing_met | H-01 (fixed-memory/stall assumption); G-01; shared G-02/G-03 | MINOR + NOTE |
| `pipe-earlyld`: `mem_stage.v`, `pipeline.v` | 84 / 555 | vlog/vopt 0/0; early-issue/tag/hold analysis; widths/resets/wiring; hash OK; 56/56 | E-01 (comb feedthrough/STA risk), E-02 (memory-protocol assumption); G-01; shared G-02/G-03 | MINOR + NOTE |
| `serial`: `pipeline.v` only (8 identical; if/wb unused) | 360 | vlog/vopt 0/0; FSM complete/default; reset coverage; commit semantics; hash OK; 56/56; `dse_serial` ok timing_met | S-01 (unused if/wb files), S-02 (terminal completed=1 held); shared G-02/G-03 | NOTE only (G-01 not applicable) |

---

## 9. Variants reviewed vs pending

- Reviewed (baseline + 12 variants, all present locally):
  - baseline `results/lab2_1/rtl_pipe-fwd/`
  - `configs/lab2_1/pipe-nofwd`
  - `configs/lab2_1/iter-mul1`, `iter-mul2`, `iter-mul4`, `iter-mul8`, `iter-mul16`, `iter-mul32`
  - `configs/lab2_1/pipe-nohaz`
  - `configs/lab2_1/pipe-bid`
  - `configs/lab2_1/pipe-alusub`
  - `configs/lab2_1/pipe-earlyld`
  - `configs/lab2_1/serial`
- Pending: **none** for the requested variant list. `pipe-earlyld` appeared at 20:56 local and its `sim_pipe-earlyld/summary.json` completed at 21:01; it was included in the review and hash-checked against its summary.
- Optional notes: `results/lab2_1/audit_variants.md` was not present at report time; `results/lab2_1/audit_report.md` (baseline audit) was read for cross-reference only, and all findings above are based on independent checks.
- DSE summary files present at report time: `dse_pipe-fwd`, `dse_pipe-nofwd`, `dse_pipe-nohaz`, `dse_iter-mul8`, `dse_serial` (all `ok`, `timing_met=true`). `dse_iter-mul1`, `dse_pipe-alusub`, `dse_pipe-bid` had only manifests; other variants had no DSE directory yet.

---

## 10. Conclusion

- **Overall: PASS for static lint and synthesis-risk review with 1 MINOR (inherited) and 11 NOTEs; no BLOCKER/MAJOR and no concrete `MUL_BITS` mismatch.**
- All 13 configurations compile and elaborate cleanly (`vlog -sv`, `vopt`, 0 errors / 0 warnings), all have 56/56 full-suite simulation summaries with matching RTL file hashes, and all five DSE results available at report time meet timing (`timing_met=true`).
- The `MUL_BITS` parameter default in `ex_stage.v` matches the explicit override in `pipeline.v` for every iter-mul variant (1/2/4/8/16/32 all match); no mismatch to fix.
- Highest-value follow-ups (non-blocking): run DSE for the still-pending variants (especially `pipe-earlyld` and `pipe-alusub`), and consider fixing inherited G-01 (quiesce younger instructions on HALT/illegal) if strict architectural memory ordering after HALT/illegal is required.
