# Lab 2-1 Final RTL — Independent Adversarial Review (read-only)

- Reviewer role: skeptical TA hunting for grading / hidden-test failure causes.
- Scope: final submitted RTL `results/lab2_1/rtl_pipe-fwd/` (6 student modules + 3 given support modules), merged DSE config `configs/lab2_1/pipe-combo/`, and compliance against `lab2/lab2_1/{README.md,DSE_AREA.md,sys_defs.vh}`, `testbench/{testbench.sv,mem.v}`, `dse/{core_area.v,rtl.f}`.
- Local only; no git run; no workspace file modified except this report.
- Prior audits (`results/lab2_1/audit_report.md`, `audit_variants.md`, `lint_report.md`) were read to avoid duplication; every claim re-used below was re-verified against the current files. Note: neither `audit_report.md` nor `lint_report.md` nor `audit_variants.md` covers `pipe-combo` (they predate its merge at 21:16), so the combo analysis is new.

---

## 0. Evidence re-verified in this review

### 0.1 File identity / hashes (independent recomputation)

| Check | Result |
|---|---|
| `results/lab2_1/rtl_pipe-fwd/*` vs `lab2/lab2_1/verilog/*` | 9/9 byte-identical (md5 all equal; sha256 of the 6 student files equal to earlier audit: pipeline `03b0386f…`, if `f09f6072…`, id `5e413519…`, ex `15e55cf0…`, mem `a56914a1…`, wb `bf6e0a08…`). **Earlier F-07 (workspace `pipeline.v` was the nofwd variant) is now resolved.** |
| `submission/Lab2_Report_team12/lab2_1/rtl/*.v` vs snapshot | 6/6 byte-identical (md5). |
| Given `regfile.v`, `icache.v`, `cachemem.v` vs `C:/Users/DELL/Downloads/lab2/lab2/lab2_1/verilog/` | 3/3 identical (md5/sha256). |
| `sys_defs.vh`, `testbench/{testbench.sv,mem.v}`, `run/*`, `dse/*` (incl. `rtl.f`, `core_area.v`, `ideal_clock.sdc`, `synth_area.tcl`), `test_progs/*`, `tools/*`, `Makefile` vs Downloads originals | identical (`md5sum`/`diff`; `tools` and `test_progs` directory-wide identical). |
| `dse/rtl.f` | exactly 9 `verilog/*.v` files, no testbench; sha256 `2342b07e…` identical in all summaries/manifests. |
| `sim_pipe-fwd` 9 RTL hashes vs `rtl_pipe-fwd` | 9/9 match; `rtl_fingerprint=06bee114…`, `validation_fingerprint=bedbd8b4…`. |
| `sim_pipe-combo`/`dse_pipe-combo` 9 RTL hashes vs `configs/lab2_1/pipe-combo` | 9/9 match; `rtl_fingerprint=a204d827…`; combo `sim_summary.json` sha256 `e3cd9942…` matches `dse_pipe-combo/run_manifest.json`; `submission/.../configs/pipe-combo/{sim_summary,dse_summary}.json` are byte-identical to `results/lab2_1/{sim,dse}_pipe-combo/summary.json`. |
| Local workspace missing `lab2/lab2_1/golden_result/` | known local-only gap (originals have it; node runs used it; validation fingerprint matches). Not a submission defect. |

### 0.2 Test / tool evidence present

- Baseline `rtl_pipe-fwd`: xrun **56/56** (`sim_pipe-fwd/summary.json`, mean CPI `3.160133088038037`, 52 HALT + 4 illegal terminal, all `passed=true`); VCS **56/56** (`sim_pipe-fwd_vcs`, identical per-case cycles/instructions/CPI); cleanroom xrun **56/56** (`results/verify/cleanroom21_final`). Genus `dse_pipe-fwd`: `status=ok`, `cell_area_um2=150491.32`, `cell_count=34294`, `worst_slack_ns=18.944`, `timing_met=true`, `eligible=true`.
- Combo `pipe-combo`: xrun **56/56** (`sim_pipe-combo`, mean CPI `2.824731775204645`, 52 HALT + 4 illegal); Genus `dse_pipe-combo`: `status=ok`, `cell_area_um2=148249.758`, `cell_count=32996`, `worst_slack_ns=12.356` (worst path `ex_mem_dest_idx_reg → ex_stage add → if_stage pc`, met 30 ns), `eligible=true`. 30-program randomized base-vs-variant difftest (`results/verify/difftest2_summary.txt`) matches base for combo (and all other variants) on trace+memory+status.
- `report/lab2_report.html` DSE table matches the measured combo numbers (148,249.8 µm², 2.824732, MET) and names pipe-combo as lowest-CPI / Pareto config; baseline `rtl_pipe-fwd` is the declared submitted implementation. No contradiction between report and data.
- Static compile evidence: ModelSim `vlog`/`vopt` clean per `lint_report.md` (all 9 files, baseline + variants); no `initial`, `$display`, `#` delays, hierarchical refs or long magic constants in the six submitted files (re-grepped).

---

## 1. Testbench contract — verified cycle-by-cycle

TB monitor samples at `negedge + 2 ns` (`testbench.sv:152-203`), which is after mem's `negedge + 1 ns` (`#1` SD) response/tag update and 0.5 ns before the next posedge. Key check I performed: **the bus command/addr/data driven by both designs are pure functions of posedge-updated registers (no dependence on `mem2proc_response/tag/data`), so what `mem.v` samples at the negedge is exactly what the TB checks at `negedge+2` and exactly what the RTL sees at the closing posedge.** Verified for baseline `proc2mem_*` (`pipeline.v:223-231`, `mem_stage.v:27-32`) and combo `dmem_eff_*`/`ex_req` (`configs/.../pipeline.v:246-290`).

| TB check (`testbench.sv`) | Baseline | Combo |
|---|---|---|
| X on `completed_insts`/`error_status` (156-157) | known: all sources reset (`pipeline.v:374-502`), 0/1 (`:360-363`) | known (same + extra regs reset `:565-613`) |
| `completed_insts <= 1` (158-159) | `?4'd1:4'd0` (`pipeline.v:360`) | same (`pipeline.v:480`) |
| command known, `<= BUS_STORE` (160-161) | `mem_stage.v:28-30` gated by reset `state`/valid; `icache.v:74-75` reset `miss_outstanding` | `dmem_eff_command` forced `BUS_NONE` when `ex_req=0` (`:275-276`), `ex_req` gated `!reset` (`:267-269`) |
| request addr known, 8B-aligned, `<64 KiB` (162-165) | dmem `{alu[63:3],3'b0}` (`mem_stage.v:31`), imem `{pc[63:3],3'b0}` (`icache.v:73`) — alignment by construction; range not checked (see M-02) | same (`mem_stage.v:35`, `pipeline.v:272,277-278`) |
| store data known (166-167) | `proc2mem_data` = 0 unless dmem store (`pipeline.v:225`), then `ex_mem_store_data_reg` (`pipeline.v:464`, from `ex_ra_fwd`; r31 reads 0) | `dmem_eff_data` forced 0 when idle (`:279-280`); `ex_req_data=ex_ra_fwd` valid whenever `ex_req=1` (dependent cases suppressed, see §3.2) |
| commit record `completed==1`: `commit_NPC`, `wr_en` known; if `wr_en`: `idx`,`data` known (173-183) | `mem_wb` regs reset; `commit_NPC = mem_wb_NPC_reg` which is always fetched `PC+4` (`if_stage.v:20,32` → `pipeline.v:388,424,460,492`); `wr_en` excludes r31/illegal (`wb_stage.v:19-22`) | same (`pipeline.v:487`, `wb_stage.v` unchanged) |
| HALT commit + error same cycle; illegal not committed (186-198) | `pipeline.v:360-363`: HALT → `completed=1, HALTED_ON_HALT`; illegal → `completed=0, HALTED_ON_ILLEGAL`. Matches golden 56/56 (e.g. `00-halt` golden has one `---` record; illegal goldens end one record earlier) | same |
| first checked cycle = 1 (`cycle_count>0`, 155) | after reset release at +1 ns, first posedge sets `miss_outstanding=1`, bus shows aligned in-range `BUS_LOAD` addr 0 (`icache.v:82-103`) | same |
| idle / miss-cycle X on `if_IR`/`id_ex_IR` (debug only) | `if_id_IR`/`id_ex_IR` can carry X when `valid=0`; all control is gated by `valid` in `id_stage.v:205-226` and `pipeline.v:337,360-363`; `ex_stage` `link_inst` can be X on invalid opcode but `redirect` is ANDed with `id_ex_valid=0` (`pipeline.v:335`), mem ops gated with `ex_mem_valid` (`:322-323`), so X never reaches any checked port when `completed=1` or a request is active | same, plus `id_cond_true` `case` default 0 on X opcode (`pipeline.v:447`); `id_redirect`/`load_use_stall` gated by `if_id_valid`/`id_is_branch` (`:417,403,461`) |

No contract violation found. Peripheral observation: `pipeline_commit_wr_data` can be X while `completed=0` (bubble ALU result from an invalid entry). TB only checks it when `completed==1 && wr_en` (`testbench.sv:173-180`), so this is harmless; worth knowing if the monitor is ever tightened.

---

## 2. ISA semantics edge cases (baseline + combo)

Verified by inspection and cross-checked against all golden commit traces:

- Decode fields (`id_stage.v:42-49`): opcode [31:26], Ra [25:21], Rb [20:16], Rc [4:0], fn [11:5], literal bit [12], PAL fn [25:0] — all correct.
- Literal: 8-bit zero-extended (`ex_stage.v:26`), chosen when `lit=1` (`id_stage.v:130`); `uses_rs2=!lit` (`:132`) so no spurious load-use stall on literal ops.
- Mem displacement: 16-bit sign-extended (`ex_stage.v:27`), base = Rb (`opa_sel=OPB` for LDA/LDQ/STQ), correct for negative offsets.
- Branch displacement: 21-bit sign-extended then `<<2` (`ex_stage.v:28`), target = `PC+4 + brdisp` (`:86`); self/backward/forward OK.
- Shifts: `shamt=op_b[5:0]` (0..63, mod-64) for both register and literal forms (`ex_stage.v:40`); `SRL` logical, `SRA` `$signed(...)>>>` sign fill, `SLL` left; combo's unified shifter implements the same (verified bit-reversal SLL for 0..63 and sign fill in `configs/.../ex_stage.v:46-131`).
- MULQ: 64-bit × 64-bit truncated to 64 bits, wraps correctly for negative operands (`ex_stage.v:58`; combo `:134` `op_a*op_b` same width).
- Compares: CMPEQ; CMPLT/CMPLE signed 64-bit (`$signed(op_a)` vs `$signed(op_b)`); CMPULT/CMPULE unsigned (`ex_stage.v:59-63`). Combo's carry/sign-difference formulation (`configs/.../ex_stage.v:58-83`) is correct for all 64-bit operands including `-2^63` / `2^63-1`.
- Link writes: `dest_idx=ra`, `dest_we=(ra!=31)` for BR/BSR and all JSR-group opcodes; `link=PC+4` (`id_stage.v:184-201`, `ex_stage.v:88-89`). **This matches the course golden**: committed traces contain `br` with ra≠31 (`ra=0,1,2,3,4,5`) and JSR-group fn=0 with ra=26 and fn=1 with ra=1 (`ret $r1` in objsort at PC 0x148), all of which golden writes with PC+4; ra=31 variants write nothing. Treating fn bits uniformly is therefore required, not a defect.
- r31: reads 0 (`regfile.v:34,45`), write-enable excluded (`id_stage.v:187,199` and `wb_stage.v:21-22`), forwarding excludes dest 31 (`pipeline.v:269-272`, combo `:328-331,419-422`), load-use stall excludes dest 31.
- Committed-instruction histogram across all 56 goldens: only INTA{ADDQ,SUBQ,CMPEQ,CMPLT,CMPLE,CMPULT,CMPULE}, INTL{AND,BIC,BIS,ORNOT,XOR,EQV}, INTS{SRL,SLL,SRA}, INTM{MULQ}, LDA/LDQ/STQ, the 8 conditional branches, BR/BSR, JSR-group fn 0/1, PAL HALT, PAL 0xdecaf. All decoded correctly; both lit=0/1 forms used. No unsupported opcode is ever executed in the 56.

Baseline specific corner checks that are easy to get wrong and are correct here: `id_ex_rega_reg`/`id_ex_regb_reg` WB-to-ID forwarding via given regfile + 3-level EX forwarding; store data forwarding (Ra) and store base forwarding (Rb) via `ex_ra_fwd`/`ex_rb_fwd`; JSR target forwarding via `id_ex_regb` (`ex_stage.v:86`); branch condition uses forwarded `ex_ra_fwd` (`pipeline.v:304`, `ex_stage.v:68-81`).

---

## 3. Pipeline hazards, stalls, redirects, memory ordering

### 3.1 Baseline `rtl_pipe-fwd`

- Load-use: `load_use_stall` (`pipeline.v:337-340`) matches decoded `uses_rs1/rs2` (`id_stage.v`) against `id_ex_rd_mem_reg` dest, excluding r31; holds IF/ID, bubbles ID/EX (`pipeline.v:385-386,414-422`), keeps pc via `front_stall` (`:342`, `if_stage.v:27`). Traced: load→branch, load→store data/base, load→load base, load→ALU, back-to-back loads, two-level chains — all forward via `mem_wb` (after release) or `ex_mem` `mem_result_w` (release cycle) correctly.
- `mem_stall_w` freezes IF/ID, ID/EX, EX/MEM (`pipeline.v:379,412,457`) and clears `mem_wb` valid/we/halt/illegal (`:486-490`) so nothing double-commits and bubbles (with stale IR/NPC, `valid=0`) cannot trigger redirect/mem/write.
- Redirect (`:335`) is gated `!mem_stall_w`; on a stall-release cycle the branch in EX sees `mem_result_w = Dmem2proc_data` in the second half-cycle and redirects at the closing posedge; branch still advances to EX/MEM/WB for its link write and commit. Mutual exclusion redirect vs load_use_stall holds (branch has `rd_mem=0`).
- I-cache fill gating (`pipeline.v:194-220`): `imem_accept` only when imem command active and dmem not using bus and response≠0; fill uses single `(pending,tag,line)` slot + `fill_line_match` + icache `data_write_enable`; wrong-path/redirected fills cannot write a different line, same-line redirects are harmless, tags are unique and returned in acceptance order by `mem.v`. Env timings checked: command/addr independent of response, response at posedge belongs to the request driven at the preceding negedge.
- `mem_stage` (`mem_stage.v:21-61`): store `done = accepted && wr_mem`, load `done = data_ready` (`state==S_WAIT && tag!=0 && Dmem2proc_tag==tag`); `mem_result_out` valid on the release half-cycle and captured on release posedge. No deadlock with imem: load releases the bus while in `S_WAIT`, so imem can request; imem response gating avoids attributing dmem responses to imem.
- X-safety on release: `Dmem2proc_data` is X outside the return cycle, but for a valid load `mem_stall_w=0` only in the return half-cycle (tag is set at negedge+1, 1.5 ns before the posedge, and the load leaves EX/MEM at that posedge), so no X is ever captured into an architecturally valid pipeline register.

### 3.2 Combo `configs/lab2_1/pipe-combo` (earlyld + bid + nohaz + alusub)

Deep-checked the combination-specific assumptions:

1. **`ex_dep_on_ex_mem_load` guard** (`configs/.../pipeline.v:258-266`): complete for the memory-op dependencies that matter. LDQ checks Rb (`id_ex_IR[20:16]`), STQ checks Ra (store data) and Rb (base), only for a valid `ex_mem` load with `dest_we` and dest≠31. r31 operands correctly excluded (r31 always reads 0 and forwarding excludes 31). Non-memory consumers don't issue on the bus, and dependents of a *mem_wb* load get registered `mem_wb_result_reg`, so no X address/data can reach `proc2mem_*` while `ex_req=1`.
2. **Branch-only `load_use_stall`** (`pipeline.v:403-407`): conditional branches (`uses_rs1=1`, idx=Ra) and JSR/JMP/RET (`uses_rs2=1`, idx=Rb) stall against a load in EX; BR/BSR read no registers so no stall is needed. Non-branch consumers enter EX, freeze on `mem_stall_w`, and get the load data via `ex_mem` forwarding `mem_result_w` on the release half-cycle; the `id_rs*_val` `64'd0` substitution (`:429-435`) is safe because `id_redirect` is gated `!load_use_stall && !mem_stall_w` (`:461-462`) and `front_stall` holds ID. Traced load→branch, load→ALU→branch, load→JSR target, load→store data/base, and two-load chains: all correct.
3. **Early-issue lifecycle** (`pipeline.v:246-290, 563-613`; `mem_stage.v:29-80`): `ex_iss_valid_reg/ex_iss_tag_reg` latch acceptance while stalled in EX and are cleared on release; `pre_issued/pre_tag` transfer to EX/MEM; `pre_store_done` completes pre-issued stores immediately; pre-issued loads wait on `pre_tag` in `S_WAIT`. **Ordering invariant holds:** a younger memory op is only accepted at a negedge strictly after every older memory op was accepted (one request per negedge; MEM stage has priority `:275-280`; `ex_req` blocked while `mem_stage_issuing`; older load's data is snapshotted by `mem.v:81` at *its* acceptance). Fixed 4-cycle latency plus strict acceptance order guarantees a pre-issued load's tag returns no earlier than the cycle it enters MEM (it can never return while still held in EX, because the older load's tag returns at least 1 negedge earlier). Verified the same-cycle `arrival + new accept` case and `ex_req_accept` at the release posedge (`pre_tag` picks `mem2proc_response`).
4. **HALT/illegal guards** (`pipeline.v:249-250,267-269`, `mem_stage.v:32-34`): `retire_stop_in_mem/wb` suppress EX early issue for instructions behind a HALT/illegal, which protects the +8-instruction store case present in the C-generated tests (`mov` at +4, `stq` at +8; e.g. `objsort` HALT@0xe0 → INTL, STQ, INTA). **Residual gap is the same as baseline M-01:** the MEM-stage request for the instruction at HALT+4/illegal+4 is not gated.
5. **Redirect vs fetch/mem**: branches resolve in ID, so no wrong-path instruction ever reaches EX/MEM; `id_redirect` is gated `!mem_stall_w && !load_use_stall`; older EX memory op may pre-issue in the same cycle (correct, older and on-path); `if_stage` priority `branch_redirect > fetch` (`configs/.../if_stage.v:25-28`); fill gating/line match unchanged from baseline.
6. **alusub** (`configs/.../ex_stage.v`): 65-bit add/sub/comparator (`sub_sel=f_subq|f_cmp`, carry-out unsigned compare, sign-difference signed compare), shared bitwise unit with B inversion/XOR inversion, unified right shifter with SLL reversal and SRA sign fill, MULQ unchanged — matches baseline operation-for-operation for all ALU functions used.

No functional defect found in combo under the fixed environment (56/56, 30/30 randomized difftest equal to base, Genus timing met).

---

## 4. Synthesis boundary, cheating, deliverables

- Only the 6 student modules differ from the Downloads originals; given modules, support, testbench, mem model, scripts, tools, test programs are byte-identical (§0.1). Synthesis boundary `dse/core_area.v` only wires public ports (debug outputs dangling); RTL internals consume internal regs, so pruning debug outputs cannot change behavior.
- `dse/rtl.f` lists exactly the 9 required `.v` files, no testbench. No extra modules.
- No test-name/PC cheating: no `initial`, `$display/$finish/$fopen/$readmem`, no 32/64-bit magic constants, no hierarchical references, no filename/program checks in the 6 student files or in combo; decode/ALU/FSM are generic. `if_IR` word select uses `pc[2]` (little-endian 64-bit line, matches golden).
- Submission package: `lab2_1/rtl/` = baseline snapshot (6 files + unchanged `rtl.f`), per-config 9-file RTL + sim/DSE summaries/manifests for all 14 configs, report PDF/HTML, manifest; `PENDING` items 0. Report numbers match DSE summaries. Combo's `configs/.../design_note.md` (workspace only, not packaged) is stale on synthesis (see N-02).

---

## 5. Findings

Severity: BLOCKER / MAJOR / MINOR / NOTE. "Carried" = already in earlier audit reports and re-verified here.

| ID | Severity | Location | Finding | Status |
|---|---|---|---|---|
| M-01 | **MINOR** (hidden-test only) | `results/lab2_1/rtl_pipe-fwd/pipeline.v:360-363`, `mem_stage.v:27-39`, `if_stage.v:22-29`; combo `configs/lab2_1/pipe-combo/pipeline.v:249-250,267-269` + `mem_stage.v:32-34` | HALT/illegal never quiesce the pipeline or stop fetch. (a) The instruction immediately after HALT/illegal (HALT+4) is in MEM during the terminal WB cycle; if it is an STQ it is written by `mem.v` at that cycle's negedge, before the TB dumps memory at `negedge+2` (`testbench.sv:152-187`) → memory mismatch. (b) Fetch runs on past HALT/illegal through zero padding; if the terminal instruction sits within the last ~2–3 words below 64 KiB, the icache raises `BUS_LOAD` with `addr ≥ 64 KiB` → TB `$fatal` (`testbench.sv:162-165`). Verified **not triggered by any of the 56 tests**: terminal HALT+4 is never LDQ/STQ (all C-generated tests have a non-memory op at +4; stores are at +8), illegal+4 is always HALT (`0x00000555`), and no image reaches 64 KiB (largest ends at 40,112 B). Combo's `retire_stop_*` guards only suppress the +8 early-issued store, not the MEM-stage +4 store. | Carried F-01/G-01 (confirmed, scope refined). Fix if cheap: in `mem_wb`, when `halt||illegal`, gate `mem_stage` request and/or flush IF/ID/EX/MEM and hold pc; combo additionally keep `retire_stop_*` on the MEM request when the stop is in WB. |
| M-02 | **MINOR** (hidden-test only; previously NOTE) | baseline `mem_stage.v:31,39` + `pipeline.v:361-363`; combo `mem_stage.v:35,49-50` | `HALTED_ON_MEMORY_ERROR (4'h1)` is never produced. Misaligned addresses are silently rounded down to 8 B (`{addr[63:3],3'b000}`) and out-of-range addresses are forwarded to the bus (TB fatal), instead of cleanly reporting status 1. 56 tests contain only status 2/3; fails only if a hidden program's golden expects status 1. | Carried F-02 (re-verified). |
| N-01 | NOTE | combo `pipeline.v:246-290,403-462,594-613`; `mem_stage.v:29-80` | Early-issue/nohaz correctness rests on the fixed environment: `mem.v` 4-cycle fixed latency, load snapshot at acceptance, unique tags returned in acceptance order, negedge-sampling/half-cycle response timing, and the strict acceptance-order invariant. Proven sound for the given `mem.v`/TB (56/56 + 30/30 random difftest); would be unsound with variable-latency/out-of-order memory or a different clock phase. | New (extends E-02/N-02/H-01 to merged combo). Fixed environment is mandated by spec → no fix needed. |
| N-02 | NOTE | `configs/lab2_1/pipe-combo/design_note.md:13-15` | Says "Synthesis was not run … area expected to remain near baseline", contradicted by `results/lab2_1/dse_pipe-combo/summary.json` (`148249.758 µm²`, slack `12.356`, `eligible=true`) and by the report. Not included in the submission zip. | New (doc staleness only). |
| N-03 | NOTE | combo evidence | Combo is validated on xrun + Genus only (no VCS run); baseline (the submitted RTL) has xrun + VCS + cleanroom 56/56. Combo uses Verilog-2001 + `generate`/`localparam` already accepted by Genus/xrun; VCS risk negligible. | New. |
| N-04 | NOTE | combo `ex_stage.v:69` (`ge_uns` unused); `pipeline.v:131,141-142,151-161,371-372` (dead EX branch outputs, unused `id_valid` etc.); `pipeline.v:429-435` (`64'd0` substitution relies on redirect gating) | Lint/readability only; no functional effect; timing met with 12.356 ns slack. | New / extends A-01, B-01. |
| N-05 | NOTE | baseline `pipeline.v:274-297` (`wb_hold` redundant but harmless); unused `jsr_fn`, `last_index/tag`, wb_stage clock/NPC/take_branch; custom opa/opb encodings (`id_stage.v:35-40`, `ex_stage.v:24`) differ from `sys_defs` constants (internal ports only) | Re-verified: no functional impact, synthesis prunes; `wb_hold` never overrides a newer value (priority `ex_mem > mem_wb > wb_hold`, update only on `wb_reg_wr_en`). | Carried F-04/F-05/F-06. |
| N-06 | NOTE | given `regfile.v:25-59` | No reset of `registers[]`; reading a never-written register yields X (and if committed, TB X check fires). All 56 and 30 random programs initialize before reading. Given module must not be modified. | Carried F-08/G-02. |
| N-07 | NOTE | `id_stage.v:126-183,202` | Only the core quadword subset is implemented (INTA ADDQ/SUBQ/CMP*, INTL AND/BIC/BIS/ORNOT/XOR/EQV, INTS SRL/SLL/SRA, INTM MULQ, LDA/LDQ/STQ, 8 cond branches, BR/BSR, all JSR-group fn, PAL HALT). ADDL/SUBL/LDAH/LDQ_U/byte-word loads/CMOV/ZAP/MULL etc. decode as illegal. Compliant with README ("不要求实现该头文件列出的全部扩展指令"); every opcode/function executed by the 56 tests is covered. Hidden-test exposure only if a hidden program uses an out-of-subset extension. | New (refines earlier notes). |
| N-08 | NOTE | workspace | Earlier F-07 resolved (workspace `lab2/lab2_1/verilog` == `rtl_pipe-fwd` snapshot, 9/9). Local `lab2/lab2_1/` still lacks `golden_result/` (present in Downloads and on node; required by `run_tests.py`), and `configs/lab2_1/pipe-combo/design_note.md` is stale (N-02). Reproducibility only; submission package carries the summaries/manifests. | Resolves F-07. |

**Counts: BLOCKER 0, MAJOR 0, MINOR 2 (M-01, M-02 — both hidden-test-only and inherited from earlier audits), NOTE 8 (3 new combo notes, 5 carried/refined/lint).**

---

## 6. Verdict

**PASS — no blockers, no majors.** The final submitted RTL (`results/lab2_1/rtl_pipe-fwd/`, identical to `lab2/lab2_1/verilog/` and `submission/.../lab2_1/rtl/`) is consistent with the spec, the TB monitor contract, the golden ISA semantics (including the non-obvious uniform link-write behaviour for BR ra≠31 and JSR-group), and the given support modules (unmodified). All 56 public tests pass under xrun and VCS with byte-identical results and cleanroom reproduction; synthesis meets the 30 ns constraint; `dse/rtl.f` and the DSE/core_area boundary are correct; no test-specific shortcuts exist. The merged `pipe-combo` variant is functionally sound under the fixed memory/TB model (56/56 + 30/30 randomized difftest equal to base, Genus timing met, fingerprints consistent) and its `ex_dep_on_ex_mem_load` guard, branch-only load-use interlock, HALT/illegal early-issue guards and ID forwarding were verified complete for the implemented ISA.

### Hidden-test risk assessment: **LOW**

Residual exposures, in decreasing order of likelihood:

1. **M-01 (store at HALT/illegal+4, or terminal instruction within the last ~3 words of 64 KiB)** — the only way a plausible extra program can fail the monitor: it requires a hand-written program placing `stq/ldq` immediately after `call_pal 0x555`/illegal, or code against the top of 64 KiB. All 56 tests and all 30 generated difftest programs avoid this (C-generated layout puts a non-memory prologue at +4). Not blocking, but if a one-line hardening is desired before submission, gating the dmem request on `(mem_wb_valid && (mem_wb_halt||mem_wb_illegal))` in `pipeline.v` (and the analogous `retire_stop_in_wb` in `mem_stage` for combo) closes the store-corruption case with negligible area/CPI impact; freezing pc/flush closes the out-of-range fetch case.
2. **M-02 (no `HALTED_ON_MEMORY_ERROR`)** — only matters if hidden tests expect terminal status 1 for misaligned/out-of-range accesses; README describes only HALT and illegal terminations for the suite and the 56 tests have none. Not blocking.
3. **N-07 (out-of-subset instructions decode as illegal)** — README explicitly waives the extensions and the implemented subset equals every instruction the 56 tests execute (verified by committed-instruction histogram). Only an out-of-spec hidden program using e.g. `ldah`/`addl`/`cmov` would fail.
4. **Combo (N-01/N-03)** — only a re-run with a different memory model/latency or a stricter "no speculation past halt" check would expose the fixed-environment assumptions; as a DSE variant under the mandated testbench/memory it is consistent and reproducible.

None of these needs fixing for the documented acceptance suite (56 public programs + DSE deliverables); M-01 is the single item I would optionally harden if another edit cycle happens.
