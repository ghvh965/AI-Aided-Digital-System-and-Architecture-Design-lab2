# Lab 2-1 DSE variant RTL review (read-only)

Scope: read-only code review + result-status audit of the DSE variant RTL sets under
`configs/lab2_1/`, compared against the previously audited baseline
`results/lab2_1/rtl_pipe-fwd/` (see `results/lab2_1/audit_report.md`).
No RTL, result or config file was modified; no git command was run; the only file written is this one.

## 0. Evidence base and method

- Diff: `diff -u` of every variant file against `results/lab2_1/rtl_pipe-fwd/<file>` (and variant-vs-variant
  for the `iter-mul*` family). Only files listed in the table below differ; every other `.v` file in a complete
  set is byte-identical to baseline.
- Hash check: `sha256` of `regfile.v`, `icache.v`, `cachemem.v` in **all 11 complete variant directories**
  equals the baseline/original values (`1b83b2e1…`, `c2b46862…`, `36ee837a…`) — the three given modules are
  unmodified everywhere. (`pipe-nofwd/` ships only `pipeline.v`; its other 8 files come from baseline and the
  `sim_pipe-nofwd/summary.json` `input_files` hashes confirm all 8 had the baseline hashes when simulated.)
- Simulation evidence: for each variant, `results/lab2_1/sim_<cfg>/summary.json` `input_files` sha256 were
  compared against the files currently on disk: **all MATCH** (so the reported 56/56 results were produced by
  exactly the RTL reviewed here). All 12 variants (incl. `pipe-earlyld`, `iter-mul2`, `iter-mul4`) have a
  passing summary: `all_cases_passed=true`, `test_count=56`, 0 failed cases, instruction counts identical to
  baseline (169659 total).
- CPI cross-checks: per-case `cycles` from `summary.json` were compared against `pipe-fwd` to (a) detect
  regressions, (b) calibrate the iterative-multiplier latency model, (c) confirm cycle-exact equivalence
  for `pipe-alusub`.
- No cheating constructs found in any variant student file (no `initial`, `$display/$finish/$readmem`, delays,
  hierarchical references, long literal opcode/PC constants). `default_nettype none`, Verilog-2001 style.

## 1. Verdict summary table

| Variant | Files changed vs `rtl_pipe-fwd` (sha256 prefix) | Sim summary | mean CPI | Δ CPI vs baseline | Verdict | Notable risk notes |
|---|---|---|---|---|---|---|
| `pipe-fwd` (baseline) | – | 56/56 PASS, `all_cases_passed=true` | 3.1601 | – | reference | see `audit_report.md` (F-01…F-08) |
| `pipe-nofwd` | `pipeline.v` (7755ae2562d0); dir ships only this file | 56/56 PASS | 3.5459 | +0.3857 | PASS-with-notes | stall-based hazard cover (EX+MEM writers), `wb_hold`/forwarding removed; relies on given regfile WB→ID write-through; 33/56 cases slower (expected); unused `ex_rs1/ex_rs2` wires |
| `iter-mul1` | `ex_stage.v` (9fa2af82e62c), `pipeline.v` (58c4262c1dfa) | 56/56 PASS | 7.8178 | +4.6577 | PASS-with-notes | MUL latency 66 EX cycles (65 extra); multiplier not frozen by `mem_stall_w` (see N-01) |
| `iter-mul2` | `ex_stage.v` (9c09996f452a), `pipeline.v` (0cef337bb5fa) | 56/56 PASS | 5.4252 | +2.2651 | PASS-with-notes | MUL latency 34 EX cycles (33 extra); N-01 |
| `iter-mul4` | `ex_stage.v` (fd88fb775fda), `pipeline.v` (e4adf82990e4) | 56/56 PASS | 4.2289 | +1.0688 | PASS-with-notes | MUL latency 18 EX cycles (17 extra); N-01 |
| `iter-mul8` | `ex_stage.v` (74ab42f089c3), `pipeline.v` (171f17aff9e2) | 56/56 PASS | 3.6308 | +0.4706 | PASS-with-notes | MUL latency 10 EX cycles (9 extra); N-01 |
| `iter-mul16` | `ex_stage.v` (5b5ae538294d), `pipeline.v` (1dc0b294a007) | 56/56 PASS | 3.3473 | +0.1872 | PASS-with-notes | MUL latency 6 EX cycles (5 extra); N-01 |
| `iter-mul32` | `ex_stage.v` (3d05900d9d0d), `pipeline.v` (deccb9af614f) | 56/56 PASS | 3.2544 | +0.0943 | PASS-with-notes | MUL latency 4 EX cycles (3 extra); **N-01 restart quirk**: load directly before an independent MULQ costs +4 cycles (correct result, wasted cycles) |
| `pipe-nohaz` | `pipeline.v` (bf688557062a) | 56/56 PASS | 3.0973 | −0.0628 | PASS-with-notes | `load_use_stall=0`; correctness relies on `mem_stall_w` freeze + EX/MEM `mem_result_w` forwarding at the release cycle; 19/56 faster, 0 slower |
| `pipe-bid` | `if_stage.v` (dc1e9b6dec45, port rename only), `pipeline.v` (c455061e06a1) | 56/56 PASS | 3.0565 | −0.1037 | PASS-with-notes | ID-stage branch resolution with ID forwarding; load→branch handled via `load_use_stall`/`mem_stall_w`; dead `id_is_branch`, dead EX-branch signals; CRLF line endings; 46/56 faster, 0 slower |
| `pipe-alusub` | `ex_stage.v` (b2da9da787a9) | 56/56 PASS | 3.1601 | 0.0000 | PASS-with-tests | shared adder/comparator + unified right barrel shifter; **cycle-identical to baseline on all 56 cases**; unused wire `ge_uns`; no synthesis run yet |
| `pipe-earlyld` | `mem_stage.v` (563ad2ab9eea), `pipeline.v` (9535d87dc86d) | 56/56 PASS | 2.9667 | −0.1934 | PASS-with-notes | early EX-stage dmem issue; depends on given `mem.v` timing (same-cycle negedge response) and fixed-latency in-order return; 30 faster / 17 same / 9 slower by exactly +1 cycle; `design_note.md` was added at 21:02 (RTL frozen at 21:00, hash matches summary) |
| `serial` | `pipeline.v` (b4f55f44ebb3; 360-line rewrite) | 56/56 PASS | 4.9970 | +1.8368 | PASS-with-tests | single-instruction FSM `S_IF→S_EX→[S_MEM]→S_WB`; `if_stage.v`/`wb_stage.v` present but uninstantiated; no younger-instruction execution after HALT/illegal (fixes baseline F-01); debug ports are coarse approximations (not checked by TB) |

Verdict counts: **PASS-with-tests 2** (`pipe-alusub`, `serial`), **PASS-with-notes 10**
(`pipe-nofwd`, `iter-mul1/2/4/8/16/32`, `pipe-nohaz`, `pipe-bid`, `pipe-earlyld`), **SUSPECT 0**.
No BLOCKER / MAJOR / MINOR functional defect was found in any variant. All review findings are NOTE-level
(design assumptions, dead code, one performance quirk) and are listed in §8.

## 2. Cross-variant checks

### 2.1 Given/support modules unchanged (sha256)

| File | Baseline = original | All complete variant dirs |
|---|---|---|
| `regfile.v` | `1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa` | identical in all 11 complete dirs |
| `icache.v` | `c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1` | identical in all 11 complete dirs |
| `cachemem.v` | `36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508` | identical in all 11 complete dirs |

The three given files carry CRLF line endings in the original distribution as well (same bytes), so the CRLF
is not a modification. Every complete variant dir contains all 6 student modules
(`pipeline.v if_stage.v id_stage.v ex_stage.v mem_stage.v wb_stage.v`).

### 2.2 Files that differ from baseline (per `cmp`)

| Variant | Differing files |
|---|---|
| `pipe-nofwd` | `pipeline.v` only (partial set by design) |
| `iter-mul1/2/4/8/16/32` | `ex_stage.v`, `pipeline.v` (the 6 `iter-mul*` dirs are identical to each other except the `MUL_BITS` value) |
| `pipe-nohaz` | `pipeline.v` only |
| `pipe-bid` | `if_stage.v` (port rename only), `pipeline.v` |
| `pipe-alusub` | `ex_stage.v` only |
| `pipe-earlyld` | `mem_stage.v`, `pipeline.v` |
| `serial` | `pipeline.v` rewritten (360 lines vs 505) |

### 2.3 Simulated RTL == reviewed RTL

For every variant `sim_<cfg>/summary.json → input_files` sha256 equals the current
`configs/lab2_1/<cfg>/<file>` sha256 (all MATCH, including `rtl.f`/`sys_defs.vh` equal to the baseline
values `2342b07e…`/`4a241796…`). Caveat: `configs/lab2_1/pipe-earlyld/pipeline.v` was updated at 21:00:21
(adding the `retire_stop_in_mem/wb` gating) and simulated at 21:00:35; the hash matches the current file and
the reviewed text below. `pipe-earlyld/design_note.md` appeared at 21:02:34 (documentation only).

## 3. `pipe-nofwd` — no forwarding, stall-based hazard handling

Changed: `configs/lab2_1/pipe-nofwd/pipeline.v` only.

### 3.1 Diff summary
- Forwarding network deleted (`pipeline.v:264-270`): `ex_ra_fwd = id_ex_rega_reg`,
  `ex_rb_fwd = id_ex_regb_reg`; `ex_mem_fwd_ok`, `mem_wb_fwd_ok`, the `wb_hold_*` registers and the
  three-level forwarding muxes are removed (`ex_ra_fwd/ex_rb_fwd` remain as wires into `ex_stage`).
- Hazard condition generalised (`pipeline.v:310-316`): instead of the baseline load-use stall, any
  register-writing instruction in EX (`haz_ex = id_ex_valid && id_ex_dest_we && dest!=31`, line 310) or in
  MEM (`haz_mem = ex_mem_valid && ex_mem_dest_we && dest!=31`, line 311) that matches an ID source
  (`id_uses_rs1/rs2` with `id_rs1_idx/id_rs2_idx`, lines 312-316) stalls IF/ID and bubbles ID/EX.
  `front_stall = mem_stall_w || load_use_stall` (line 318) unchanged; the existing hold/clear branches
  (lines 361, 390) are reused.
- Everything else (in-order registers, redirect on EX branch, mem_stage, WB/commit) untouched.

### 3.2 Correctness reasoning
- Hazard coverage: an instruction in ID is held while a producer is in EX or MEM. Trace: producer W in EX
  (t0) → stall at P1; W in MEM (t1) → stall at P2; W in WB (t2) → no hazard, consumer C enters EX at P3
  with `id_ex_rega_reg` captured at P3 from `id_ra_value` during t2, when the given `regfile.v:33-50`
  write-through returns the WB data on the read port (`wr_en && wr_idx==rd_idx`). So the *given* regfile's
  internal WB→ID bypass is the third forwarding level — this is the only reason a 2-stage stall is
  sufficient; it is sound for the unmodified regfile.
- RISKY corner removed vs baseline: a load's consumer now stalls while the load is in EX and again while it
  is in MEM (`haz_ex/haz_mem` both include `rd_mem` writers, `dest_we=1` for LDQ/STQ per `id_stage.v:109-125`),
  so no load data path is needed in EX.
- Sources covered: ALU/link/branch condition (Ra), JSR target (Rb), STQ data (Ra) and base (Rb), LDA/LDQ
  displacement (Rb) — consistent with `id_stage.v:101-201` (`uses_rs1/uses_rs2`) and gated by
  `if_id_valid_inst` (`id_stage.v:215-226`), so bubbles in ID never cause false stalls; r31 is excluded
  (`!= ZERO_REG`) matching the no-write to r31 and read-as-zero behaviour.
- Branch/link/redirect: `ex_take_branch_w` now uses un-forwarded `id_ex_rega/id_ex_regb`, but the branch/JSR
  stalled in ID until its producers retired, so operands are final in EX. Link result (`ex_alu_result_out =
  id_ex_NPC`) is operand-independent.
- No new X/latch: combinational blocks unchanged; removed regs were reset; `hazard` expression only
  references reset registers and `id_stage` outputs (already X-safe via `if_id_valid_inst` gating).

### 3.3 Test evidence
56/56 PASS (`mean_cpi=3.5459`, +92,727 cycles total vs baseline; 33 cases slower, 23 equal, 0 improved —
expected for a stall-only design). No case fails; instruction counts unchanged.

### 3.4 Verdict
**PASS-with-notes.** Notes: (a) correctness rests on the given `regfile.v` write-through (`regfile.v:36-37,
47-48`) — document this assumption; (b) `ex_rs1/ex_rs2` (lines 266-267) are now unused wires (lint only);
(c) the directory is a partial set (only `pipeline.v`): any reproduction/DSE run must overlay it on the
baseline's other 8 files.

## 4. `iter-mul1 / 2 / 4 / 8 / 16 / 32` — iterative EX-stage multiplier

Changed in every member: `ex_stage.v` and `pipeline.v`. The six directories are byte-identical to each other
except for one value (`MUL_BITS`), verified by `diff -u iter-mul8/<f> <variant>/<f>`.

| Variant | `ex_stage.v` default (line 5) | `pipeline.v` instantiation (line 300) | `MUL_CYCLES = 64/MUL_BITS` | EX occupancy of MULQ | Extra cycles per MULQ | mean CPI |
|---|---|---|---|---|---|---|
| iter-mul1 | `MUL_BITS = 1` | `#(.MUL_BITS(1))` | 64 | 66 | 65 | 7.8178 |
| iter-mul2 | `MUL_BITS = 2` | `#(.MUL_BITS(2))` | 32 | 34 | 33 | 5.4252 |
| iter-mul4 | `MUL_BITS = 4` | `#(.MUL_BITS(4))` | 16 | 18 | 17 | 4.2289 |
| iter-mul8 | `MUL_BITS = 8` | `#(.MUL_BITS(8))` | 8 | 10 | 9 | 3.6308 |
| iter-mul16 | `MUL_BITS = 16` | `#(.MUL_BITS(16))` | 4 | 6 | 5 | 3.3473 |
| iter-mul32 | `MUL_BITS = 32` | `#(.MUL_BITS(32))` | 2 | 4 | 3 | 3.2544 |

Parameter consistency: default and instantiation agree in all six variants.

### 4.1 Diff summary (identical for all six apart from `MUL_BITS`)
`ex_stage.v`:
- Module parameter `MUL_BITS` added (lines 4-6); new input `id_ex_valid` (line 18) and new output
  `ex_stall_out` (line 22).
- Combinational `MULQ` removed from the ALU case (`ALU_MULQ: alu_result = 64'd0`, line 62); result mux
  selects `mul_acc` for a MUL in EX (line 136: `is_mulq ? mul_acc : (link_inst ? id_ex_NPC : alu_result)`).
- New iterative multiplier (lines 72-113): `is_mulq = id_ex_valid && opcode==INTM_GRP && fn==MULQ_INST`
  (line 73), `MUL_CYCLES = 64/MUL_BITS` (line 74), state regs `mul_busy/mul_cnt[7:0]/mul_acc/mul_a/mul_b`
  (lines 76-80), partial product `mul_chunk_prod = mul_a * mul_b[MUL_BITS-1:0]` (line 82), FSM
  init→accumulate→finish (lines 84-111), `ex_stall_out = is_mulq && (!mul_busy || (mul_cnt < MUL_CYCLES))`
  (line 113).
`pipeline.v`:
- New wire `ex_stall_w` (line 144); `ex_stage #(.MUL_BITS(N))` with `.id_ex_valid(id_ex_valid_reg)` and
  `.ex_stall_out(ex_stall_w)` (lines 300-317).
- `front_stall = mem_stall_w || load_use_stall || ex_stall_w` (line 345).
- IF/ID hold on `ex_stall_w` (lines 390-391); ID/EX hold on `ex_stall_w` after the redirect/load-use bubble
  branch (lines 428-429); EX/MEM bubble clearing valid/rd_mem/wr_mem/dest_we/take_branch/halt/illegal on
  `ex_stall_w` (lines 466-473). MEM/WB block untouched.

### 4.2 Correctness reasoning
- **Math**: `a*b mod 2^64 = Σ_j (a·b_j)·2^(j·MUL_BITS)`. `mul_a` is shifted left by `MUL_BITS` and `mul_b`
  right by `MUL_BITS` each accumulate cycle; `mul_chunk_prod` is truncated to 64 bits (fine mod 2^64).
  `MUL_CYCLES = 64/MUL_BITS` covers all 64 bits of `b` exactly because every supported `MUL_BITS`
  (1,2,4,8,16,32) divides 64. `mul_cnt` is 8-bit and never exceeds 64. MULQ semantics = low 64 bits of the
  product, identical to baseline `op_a * op_b`.
- **Latency trace** (t1 = first EX cycle, `id_ex` holds the MULQ): t1 `mul_busy=0` → `ex_stall=1`;
  P2 init (busy←1, cnt←0, acc←0, capture `mul_a/mul_b`); then `MUL_CYCLES` accumulate posedges
  (P3…P(C+2)); during t(C+2) `cnt==MUL_CYCLES`, `busy=1` → `ex_stall=0` → issue at P(C+3) with
  `mul_acc` complete; the same posedge clears `busy/cnt` (else branch), so a back-to-back MULQ restarts
  cleanly with a new capture cycle. Total EX occupancy = `MUL_CYCLES+2`, extra vs baseline = `MUL_CYCLES+1`.
- **Empirical calibration of the latency model** from `cases.csv` deltas (no-load, no-branch programs, so
  static == dynamic MULQ count):
  * `03-mult-add.s` (132 MULQ): Δ/MULQ = 60 (mul1), 28 (mul2), 12 (mul4), 4 (mul8), 0 (mul16), 0 (mul32)
    = `MUL_CYCLES − 4` exactly.
  * `03-mult-stall.s` (176 MULQ, all dependent): Δ/MULQ = 61.7, 29.8, 13.9, 6.0, 2.5, 0.5
    ≈ `MUL_CYCLES − 2.5`.
  The offset is the fetch-bound slack of these programs (I-cache miss latency ≈ 8 cycles per 2-instruction
  line, so a 3–5-cycle EX stall is partly hidden by the in-flight line fill; a 9+ cycle stall exposes
  `stall − ~5`). Both series confirm `extra = MUL_CYCLES+1`, i.e. the six variants' mean CPI ordering
  (7.82 / 5.43 / 4.23 / 3.63 / 3.35 / 3.25) is consistent with the RTL.
- **Operand capture timing**: `mul_a/mul_b` are captured at the first stall posedge from `op_a/op_b`
  (= `ex_ra_fwd/ex_rb_fwd`, `pipeline.v:289-297`). In the first EX cycle the forwarding sources
  (`ex_mem`, `mem_wb`, `wb_hold`, else `id_ex_reg*_reg` which was captured with regfile write-through) are
  final for that producer, and the producer's result remains available on every later cycle, so the capture
  is stable. For a load-use producer the baseline `load_use_stall` bubbles ID/EX, so the MULQ only enters EX
  when the load is already in WB (forwarded by `mem_wb_result_reg` or `wb_hold`).
- **Stall gating of `id_ex_valid`**: `is_mulq` is `id_ex_valid && …`, so the ID/EX bubble inserted on the
  MULQ's issue cycle never starts a new multiplication; the bubble has `valid=0` → `ex_stall=0`.
- **EX/MEM bubble**: on `ex_stall_w` the EX/MEM control bits are cleared (lines 466-473), so `mem_stage`
  (`is_mem` gated by `ex_mem_valid_reg` via `pipeline.v:322-323`) never issues, and the bubble commits
  nothing. The instruction that was in MEM advances to MEM/WB in that cycle (MEM/WB block unchanged) —
  nothing is lost or duplicated.
- **No mutual exclusion problems with other stalls**: `ex_stall` and `load_use_stall` cannot coincide
  (`load_use_stall` needs `id_ex_rd_mem_reg=1`, the MULQ has `rd_mem=0` from the same `id_stage` decode);
  `ex_stall` and `redirect` cannot coincide (MULQ is neither cond nor uncond branch); `redirect` is already
  masked by `!mem_stall_w`; `mem_stall_w` has higher priority than `ex_stall_w` in all three register
  blocks. MULQ has `dest_we=1`, so consumers get the result through the normal `ex_mem`/`mem_wb`/`wb_hold`
  forwarding at the right times (consumer directly behind is in EX one cycle after issue, when the MULQ is
  in EX/MEM carrying `mul_acc` in `ex_mem_alu_result_reg`).
- **X/latch**: all new regs are reset (lines 85-90); no new combinational block with incomplete assignment;
  `ex_stall_out` is a pure function of reset registers.
- **Finding N-01 (NOTE, all `iter-mul*`)**: the multiplier state machine (lines 84-111) is *not* gated by
  `mem_stall_w`, while the pipeline registers are. A load in MEM freezes the pipeline for 4 posedges
  (`mem.v` fixed latency 4 + `mem_stage.v` timing), and a MULQ in EX (independent of the load, so
  `load_use_stall=0`) keeps counting during those posedges. Consequences:
  * For `MUL_CYCLES >= 4` the freeze merely overlaps with the iteration (the MULQ finishes earlier relative
    to a non-overlapped case; still issues only when `ex_stall=0` **and** `mem_stall=0`, so at worst the
    issue posedge is blocked by `mem_stall`, see next bullet).
  * For `iter-mul32` (`MUL_CYCLES=2`): sequence *LDQ; independent MULQ* — the MULQ reaches `cnt==2`
    (issue cycle) during the 4th `mem_stall` posedge, so `mul_busy` self-clears at that posedge, `ex_stall`
    re-asserts (`!mul_busy`), the multiplier re-initialises (re-captures `op_a/op_b`) and the MULQ issues
    4 cycles later than it otherwise would. **Result is still correct** (re-captured operands are identical:
    EX/MEM is a bubble, MEM/WB is invalidated during `mem_stall`, `wb_hold` is frozen, and `id_ex_reg*_reg`
    already contains the write-through-resolved value), and 56/56 pass, but it is a wasted-cycle quirk and
    an unnecessary reliance on operand re-capture. Suggested fix: freeze the multiplier with the pipeline,
    e.g. change the always block to `if (reset) … else if (mem_stall_w) ; else if (is_mulq) …` (optionally
    keep `ex_stall_out` as is); alternatively document the behaviour. Note this trade-off: freezing removes
    the "free" overlap of the 4 mem-stall cycles for the other variants (slightly higher CPI there).
  * Minor related note: `MUL_BITS` must divide 64 for the `64/MUL_BITS` math; a non-divisor would need
    `ceil`. Only 1/2/4/8/16/32 are used.

### 4.3 Test evidence
All six: 56/56 PASS, `all_cases_passed=true`. Only mult-heavy programs are slower (19/15 cases differ from
baseline; the remaining cases are identical since they contain no MULQ). `iter-mul32` is the best
iterative point (`mean_cpi=3.2544`, 3.0% over baseline), `iter-mul1` the worst (7.8178).

### 4.4 Verdict
**PASS-with-notes** for all six (N-01 shared; the `iter-mul32` restart quirk is the most concrete item).

## 5. `pipe-nohaz` — load-use interlock removed

Changed: `configs/lab2_1/pipe-nohaz/pipeline.v` only (also ships `design_note.md`).

### 5.1 Diff summary
- `pipeline.v:337-340`: the load-use hazard expression is replaced by `assign load_use_stall = 1'b0;`
  (line 340) with an explanatory comment. `front_stall = mem_stall_w || load_use_stall` (line 342) reduces
  to `mem_stall_w`. The `else if (load_use_stall)` branches in IF/ID (line 385) and ID/EX (line 414) are
  now dead code. Everything else is baseline.

### 5.2 Correctness reasoning
- With no interlock, a consumer of a load enters EX one cycle after the load, i.e. while the load is the
  EX/MEM instruction and `mem_stall_w=1` (a load's first MEM cycle always has `done=0`:
  `mem_stage.v:35-38` requires `state==S_WAIT` for `data_ready`, so `mem_stall_out=1` for at least the
  first MEM cycle). During the whole wait the consumer is held in EX (`id_ex` block holds on
  `mem_stall_w`, baseline `pipeline.v:412-413`), the load stays in EX/MEM, `mem_wb` is invalidated, and
  `redirect = id_ex_valid && ex_take_branch_w && !mem_stall_w` (baseline line 335) is suppressed.
- At the release cycle (`Dmem2proc_tag == tag` after the negedge → `data_ready=1` → `mem_stall_out=0`),
  `mem_result_w = Dmem2proc_data` (`mem_stage.v:39`) is valid and `ex_mem_fwd_ok` is true for the load, so
  the frozen EX instruction sees the load data on `ex_ra_fwd/ex_rb_fwd` (`pipeline.v:289-297`) and its
  ALU result / branch decision (`redirect` re-evaluates in the same cycle) / store data
  (`ex_mem_store_data_reg <= ex_ra_fwd`) is captured at the release posedge. The load moves to MEM/WB at
  the same edge.
- A consumer still in ID at release enters EX one cycle later, when the load is in MEM/WB
  (`mem_wb_result_reg` forwarding, then `wb_hold`, then regfile write-through) — the standard
  forwarding window, no gap.
- X-safety: during the wait `Dmem2proc_data` is X/old (`mem.v` drives `64'bx` by default at each
  negedge), so `ex_ra_fwd`/`alu_result`/`ex_take_branch_w` can be X — but nothing captures them while
  `mem_stall_w=1` (all four register blocks hold on `mem_stall_w`, and `redirect`/`front_stall` are
  dominated by `mem_stall_w`), and the data is valid before `mem_stall_w` drops. No X reaches a register
  or the bus.
- The verified 56/56 includes load-dependent branches, load→store data, and loops (19 cases faster, 0
  slower, −31,338 cycles).

### 5.3 Verdict
**PASS-with-notes.** Notes: (a) the design's safety depends on "a load always holds `mem_stall_w` for ≥ 1
posedge while it is in MEM, and `mem_result_w` is valid on the release cycle" — true for the given
`mem_stage.v`/`mem.v` but not enforced anywhere; add a comment/assertion if the RTL is to be reused;
(b) dead `load_use_stall` branches remain in IF/ID and ID/EX (cosmetic).

## 6. `pipe-bid` — branch/jump resolution moved to ID

Changed: `configs/lab2_1/pipe-bid/if_stage.v` (port rename only: `ex_mem_take_branch→branch_redirect`
line 8, `ex_mem_target_pc→branch_target_pc` line 9, used at lines 25-26) and
`configs/lab2_1/pipe-bid/pipeline.v`.

### 6.1 Diff summary (`pipeline.v`)
- `redirect` (EX-stage) removed; IF stage now takes `id_redirect` / `id_target_pc`
  (`pipeline.v:161-162`).
- ID-stage branch resolution block (`pipeline.v:355-404`):
  * forwarding detection `id_rs{1,2}_in_ex` / `id_rs{1,2}_in_mem` from `id_ex`/`ex_mem` writers with
    `dest != 31` (lines 361-369);
  * operand muxes `id_rs1_val/id_rs2_val` = `id_ex` (`ex_alu_result_w`, or `64'd0` if the EX op is a load)
    > `ex_mem` (`mem_result_w`, or `64'd0` while `mem_stall_w`) > regfile read `id_ra_value/id_rb_value`
    (lines 371-378);
  * `id_cond_true` case (lines 380-391, signed compares via `$signed`), `id_taken` (line 393);
  * `id_target_pc` = `id_rs2_val` for JSR group, else `if_id_NPC_reg + sext(disp21)<<2` (lines 395-397);
  * `id_redirect = if_id_valid_reg && (id_cond_branch||id_uncond_branch) && id_taken &&
    !load_use_stall && !mem_stall_w` (lines 403-404).
- IF/ID block: `id_redirect` flushes IF/ID (`pipeline.v:443-446`). ID/EX block: only `load_use_stall`
  bubbles ID/EX (`pipeline.v:474-476`), i.e. a redirecting branch still advances into EX/MEM/WB and
  commits (link instructions still write `id_ex_NPC` from `ex_stage`, unchanged).

### 6.2 Correctness reasoning
- **Consumer positions for a branch/jump in ID** (branch condition always uses Ra → `uses_rs1=1`,
  `id_stage.v:190-195`; JSR target uses Rb → `uses_rs2=1`, `id_stage.v:196-201`; BR/BSR have no source
  register):
  1. Producer in EX: forwarded from `ex_alu_result_w` (works for ALU results and for link results =
     `id_ex_NPC`). If the producer is a *load* in EX, `load_use_stall` (baseline expression, unchanged,
     `pipeline.v:346-348`) holds the branch in IF/ID and bubbles ID/EX; during that cycle `id_rs*_val` is
     forced to 0 and `id_redirect` is suppressed — consistent.
  2. Producer in MEM: forwarded from `mem_result_w`. If it is a pending load (`mem_stall_w=1`) the value
     is forced to 0 and `id_redirect` is masked by `!mem_stall_w`. On the release cycle `mem_stall_w=0`
     and `mem_result_w = Dmem2proc_data` (valid after the negedge, before the posedge) → correct
     `id_cond_true` and `id_target_pc`; the branch is latched into ID/EX at that same posedge and IF/ID is
     flushed, PC redirected. For a non-memory EX/MEM instruction `mem_stall_w=0` always, and
     `mem_result_w = ex_mem_alu_result` (or `Dmem2proc_data` only when `ex_mem_rd_mem`).
  3. Producer in WB or retired: `id_ra_value/id_rb_value` from `regfile.v:33-50` (write-through on the read
     port) or from the already-written array.
  Priority `id_ex > ex_mem > regfile` matches program order; `dest != 31` excludes the zero register
  (`pipeline.v:361-364`).
- **Single redirect, no double redirect**: `redirect` and the EX-stage redirect logic are removed;
  `ex_take_branch_w`/`ex_branch_target_w` only feed `ex_mem_take_branch_reg`/`mem_wb_take_branch_reg`
  (`pipeline.v:323-324, 527`), which are not consumed for control (WB stage ignores take_branch). The
  branch's EX recomputation of `cond_true` may use stale `id_ex_rega`, but it has no effect. Verified no
  other reference to `redirect` in the file.
- **Link write still flows**: BR/BSR/JSR advance into ID/EX on the redirect posedge (the ID/EX block's only
  bubble condition is `load_use_stall`), and `ex_stage` still produces `ex_alu_result_out = link_inst ?
  id_ex_NPC : alu_result` with `dest_we=(ra!=31)` from `id_stage.v:184-201`; commit path unchanged.
- **Wrong-path flush completeness**: during a branch's ID cycle the only younger instruction is in IF
  (the instruction being presented to IF/ID); the IF/ID flush plus PC redirect discards it, and no
  younger instruction exists in ID/EX or further (the branch itself is in IF/ID). I-cache fills for the
  wrong-path line are rejected by the existing `fill_line_match` guard (`pipeline.v:202-224`, unchanged).
  No wrong-path side effects are possible.
- **mem_stall interaction**: while `mem_stall_w=1`, IF/ID holds the branch, PC holds (`front_stall`), and
  `id_redirect=0`; on the release cycle the branch resolves (case 2 above). `load_use_stall` has priority
  over PC/IF/ID advancement as in baseline (`pipeline.v:441-449`).
- **X-safety**: when IF/ID holds a bubble, `id_stage` gates `cond_branch/uncond_branch/uses_*` with
  `if_id_valid_inst` (`id_stage.v:215-226`) and `id_redirect` additionally requires `if_id_valid_reg`, so
  X on `if_id_IR_reg`/`id_cond_true` cannot create a redirect or a PC update. `id_cond_true` always block
  has a `default`, no latch.
- **Performance**: mean CPI 3.0565 (−3.28%); 46/56 cases faster, 10 identical, 0 slower. Branch penalty
  reduced from 2 bubbles to 1 (target instruction fetched the cycle after the branch's ID cycle).

### 6.3 Verdict
**PASS-with-notes.** Notes: (a) `id_is_branch` (`pipeline.v:359`) is assigned but never used, and
`ex_take_branch_w`/`ex_branch_target_w`/`ex_mem_take_branch_reg` are now dead control (lint/cleanup);
(b) the `64'd0` substitution in `id_rs*_val` when the producer is a load in EX or a pending load in MEM is
only safe because `id_redirect` is gated by `!load_use_stall && !mem_stall_w` — worth an explicit comment
(it is documented in `design_note.md`); (c) `pipeline.v`/`if_stage.v` use CRLF line endings while all other
variant files are LF (`.gitattributes` has `* text=auto eol=lf`, so this is cosmetic/normalised at commit);
(d) like baseline, `design_note.md` claims are consistent with the RTL and the sim summary.

## 7. `pipe-alusub` — shared adder/comparator + unified barrel shifter in EX

Changed: `configs/lab2_1/pipe-alusub/ex_stage.v` only (also ships `design_note.md`).

### 7.1 Diff summary (`ex_stage.v`)
- Op classification (lines 49-56): `f_subq`, `f_cmpeq/cmplt/cmple/cmpult/cmpule`, `f_cmp`.
- Shared 65-bit adder/subtractor (lines 61-65): `sub_sel = f_subq | f_cmp`,
  `add_b = sub_sel ? ~op_b : op_b`, `addsub = {1'b0,op_a}+{1'b0,add_b}+sub_sel`; `sum = addsub[63:0]`,
  `cout = addsub[64]`.
- Flags and compare result (lines 67-83): `is_zero = (sum==0)`, `lt_signed = (op_a[63]!=op_b[63]) ?
  op_a[63] : sum[63]`, `lt_uns = ~cout`; `CMPEQ→is_zero`, `CMPLT→lt_signed`, `CMPLE→lt_signed|is_zero`,
  `CMPULT→lt_uns`, `CMPULE→lt_uns|is_zero`, result `{63'b0, cmp_val}`.
- Shared bitwise unit (lines 87-92): `bw_inv_b` for BIC/ORNOT, `bw_inv_o` for EQV, shared AND/OR/XOR.
- Unified 64-bit right barrel shifter (lines 97-131): bit-reverse input for SLL (`sh_in`, lines 101-107),
  6 stages `SH = 1,2,4,8,16,32` of 2:1 muxes selected by `shamt[k]` with `fill = is_sra ? op_a[63] : 0`
  (lines 109-123, `shamt = op_b[5:0]` line 46), bit-reverse output for SLL (lines 125-131).
- MULQ unchanged (`mul_result = op_a * op_b`, line 134); result mux by `func` (lines 137-159, default 64'd0);
  branch condition/target/link logic untouched (lines 161-183).

### 7.2 Correctness reasoning
- ADDQ: `sub_sel=0` → `sum = a+b`. SUBQ and all CMPx: `sum = a + ~b + 1 = a-b (mod 2^64)`,
  `cout = 1 ⇔ a ≥ b` (unsigned), because `a + (2^64-1-b) + 1 = 2^64 + (a-b)`.
- Comparators: CMPEQ `sum==0`; CMPULT `~cout`; CMPULE `~cout|is_zero`; signed less-than uses the standard
  sign-of-operands rule — different signs: result is `op_a[63]` (negative a is less); equal signs: `a-b`
  cannot overflow, so `sum[63]` is the true sign. Edge cases checked: `a=0x8000…, b=0x7fff…` → 1;
  `a=0x7fff…, b=0x8000…` → 0; `a=b` → CMPLT/CMPLE/CMPEQ/CMPULT/CMPULE = 0/1/1/0/1; `a=0, b=all-ones`
  → `sum=1, cout=0` → CMPULT=1, CMPULE=1; `a=all-ones, b=0` → `cout=1` → CMPULT=0. All identical to the
  baseline `$signed`/unsigned comparisons.
- Bitwise: AND/`a&b`; BIC `a&~b`; BIS `a|b`; ORNOT `a|~b`; XOR `a^b`; EQV `~(a^b)`. The shared gates are
  only selected for their matching `func`, so no cross-talk.
- Shifter: 6-stage right log shifter with `shamt[0..5]`; SRL fills 0, SRA fills `op_a[63]` in every stage
  (correct arithmetic right shift), SLL reverses input bits, right-shifts with 0 fill, reverses output
  (= left shift). `shamt=0` → all stages pass through (identity, for SLL the two reversals cancel);
  `shamt` 1..63 covers the full 6-bit range; `shamt` is `op_b[5:0]` exactly as baseline, so literal and
  register shift amounts behave identically.
- MULQ: `op_a * op_b` assigned to a 64-bit wire → low 64 bits, identical to baseline.
- Result mux covers every `func` used by `id_stage.v:134-182` and defaults to 0 like baseline; no latch
  (complete case + default); generates are pure combinational assigns; no new state.
- Empirical equivalence: `sim_pipe-alusub` per-case cycles and instructions are **identical to `pipe-fwd`
  for all 56 cases** (0 differences), `mean_cpi` exactly 3.160133088038037, 56/56 PASS.

### 7.3 Verdict
**PASS-with-tests.** Notes: `ge_uns` (line 69) is an unused wire; synthesis/DSE was not run for variants
(see §9) so the area claim is not yet measured.

## 8. `pipe-earlyld` — early data-memory issue from EX

Changed: `configs/lab2_1/pipe-earlyld/mem_stage.v` (563ad2ab9eea) and `pipeline.v` (9535d87dc86d);
`design_note.md` added 21:02 (documentation). RTL and `sim_pipe-earlyld/summary.json` agree by sha256.

### 8.1 Diff summary
`pipeline.v`:
- New registers (lines 76-79): `ex_mem_pre_issued_reg`, `ex_mem_pre_tag_reg[3:0]` (carried with EX/MEM),
  `ex_iss_valid_reg`, `ex_iss_tag_reg[3:0]` (request accepted while the instruction is held in EX).
- Early issue and shared-bus muxing (lines 230-263): `mem_stage_issuing = (dmem_command != BUS_NONE)`;
  `retire_stop_in_mem/wb` = an older valid HALT/illegal in EX/MEM or MEM/WB (lines 238-239);
  `ex_mem_op = id_ex_valid && (rd_mem||wr_mem)`; `ex_req = ex_mem_op && !ex_iss_valid_reg &&
  !mem_stage_issuing && !retire_stop_in_mem && !retire_stop_in_wb && !reset` (lines 240-242);
  `ex_req_accept = ex_req && (mem2proc_response != 0)` (line 243); EX command/addr/data = LOAD/STORE,
  `{ex_alu_result_w[63:3],3'b000}`, `ex_ra_fwd` (lines 244-246); `dmem_eff_*` gives MEM priority, then EX,
  then NONE (lines 248-253); `proc2mem_*`, `imem_resp_gated`, `dmem_resp_gated`, `imem_accept` all use
  `dmem_eff_command` (lines 203, 255-263).
- EX/MEM capture (lines 491-492 reset, 508-509): `pre_issued <= ex_iss_valid_reg || ex_req_accept`,
  `pre_tag <= ex_iss_valid_reg ? ex_iss_tag_reg : mem2proc_response`.
- Tracking while stalled in EX (lines 513-526): on `mem_stall_w`, capture `ex_req_accept/tag` once into
  `ex_iss_*`; otherwise clear.
`mem_stage.v`:
- New inputs `ex_mem_pre_issued`, `ex_mem_pre_tag` (lines 11-12); `req = (state==S_IDLE) && is_mem &&
  !ex_mem_pre_issued` (line 32) — a pre-issued op is never requested twice.
- `pre_wait = (state==S_IDLE) && is_mem && ex_mem_pre_issued` (line 42); `waiting = (state==S_WAIT) ||
  pre_wait`; `wait_tag = (state==S_WAIT) ? tag : ex_mem_pre_tag`; `data_ready = waiting && wait_tag!=0 &&
  Dmem2proc_tag == wait_tag` (lines 43-45); `pre_store_done = pre_wait && ex_mem_wr_mem`;
  `done = pre_store_done || (accepted && wr_mem) || data_ready` (lines 46-47); `mem_stall_out = is_mem &&
  !done` (line 49).
- FSM (lines 58-77): in S_IDLE a pre-issued load either stays S_IDLE (data already returned) or moves to
  S_WAIT with `tag <= ex_mem_pre_tag`; non-pre-issued behaviour is baseline.

### 8.2 Correctness reasoning
- **Bus/tag bookkeeping under `mem.v` timing**: `mem.v:54-100` recomputes `mem2proc_response`/`tag`/`data`
  at every negedge from the command presented in that same cycle. The EX request is stable from just
  after a posedge (all its inputs are registers), so if the memory acquires a tag at the negedge inside the
  EX cycle, `mem2proc_response != 0` at the closing posedge and `ex_req_accept` is a true acceptance of
  *this* request. If the memory cannot accept (no free tag, or invalid address), the response is 0, the
  instruction advances with `pre_issued=0` and `mem_stage` falls back to the unchanged baseline request
  path (`mem_stage.v:32,67-70`).
- **No double issue**: `ex_iss_valid_reg` blocks re-issue while the instruction is held in EX (stalled by
  an older memory op); `ex_mem_pre_issued_reg` blocks re-issue in MEM. `ex_req` is only asserted when the
  MEM stage is not presenting its own request (`mem_stage_issuing=0`), so the two sources never contend
  and dmem always has priority over imem through `dmem_eff_command` (lines 248-257); `imem_accept`,
  `imem_resp_gated`, `dmem_resp_gated` were all switched to `dmem_eff_command`, so the I-cache treats an
  EX data request exactly like a MEM data request and never mistakes its response for a fill.
- **Program order of memory operations**: an older memory op that has not yet been accepted blocks MEM
  issue and, through `mem_stage_issuing`, the EX request; an older accepted op is in `S_WAIT`/
  `pre_wait` and has already been accepted, so a younger early issue happens strictly after it. Loads
  snapshot their data at their own acceptance negedge (`mem.v:78-82`), and tags return in acceptance order
  because every op has the same fixed latency and acceptances happen on distinct negedges — so an older
  store cannot corrupt an already-accepted load, and the older load's data always returns first.
- **No lost data pulse**: a younger op is only pre-issued while it is held in EX by an older memory op.
  If the older accepted at negedge N and the younger at N' ≥ N+1, the older releases at the posedge after
  N+4 and the younger's data pulses at negedge N'+4 ≥ N+5, i.e. strictly after the younger has reached
  EX/MEM (posedge after N+4). Hence `data_ready` (level compare on the one-cycle `Dmem2proc_tag` pulse) is
  always observed in MEM (or in the first MEM cycle via `pre_wait`).
- **Non-speculative**: instructions in EX are never squashed — a redirect only flushes IF/ID and ID/EX,
  and ID/EX can only hold a taken branch when redirect fires; a memory op in EX is never simultaneously a
  branch. `redirect`/`load_use_stall` in the same cycle as an EX early issue are handled: the request
  acceptance is carried into EX/MEM through `ex_req_accept` at the same posedge the instruction advances
  (the `load_use_stall` branch only clears the *next* ID/EX content).
- **Store timing**: a pre-issued store was written by `mem.v` at its acceptance negedge (`mem.v:83-86`), so
  `pre_store_done` (`mem_stage.v:46`) is legitimate; an old load's `loaded_data` snapshot is unaffected by
  a later store.
- **HALT/illegal boundary**: `retire_stop_in_mem/wb` (lines 238-242) suppresses early issue for any
  instruction younger than a valid HALT/illegal that is in EX/MEM or WB. That specifically prevents an
  early store from writing memory before the testbench's HALT report (the class of issue in baseline
  F-01), and leaves the instruction immediately after HALT to reach MEM in the HALT-WB cycle with
  `pre_issued=0`, exactly like baseline. This was added after the first `objsort.s` run and is in the
  simulated build.
- **X/latch**: new registers reset (lines 491-492, 515-517); mem_stage new wires are pure combinational;
  `ex_req` gated by `!reset`; `pre_tag` is only used when `pre_issued=1` (and a pre-issued op always has
  a non-zero tag because both capture paths require `mem2proc_response != 0`).
- **Empirical**: 56/56 PASS, `mean_cpi=2.9667` (−6.12%, best of all variants), total −77,663 cycles.
  30 cases faster (roughly 1 cycle per load, plus overlap of back-to-back memory ops), 17 identical,
  9 slower by exactly **+1 cycle** (`evens`, `evens_long`, `11-evens`, `11-evens_long`, `parallel`,
  `parallel_long`, `08-parallel`, `08-parallel_long`, `btest2`). Those 9 are store-only / no-load-use
  programs: no stall is saved, and an early store request occasionally wins the shared bus for one negedge
  ahead of a pending I-cache fill request (the I-cache retries on the next cycle), costing one fetch cycle.
  Benign, results unchanged.

### 8.3 Verdict
**PASS-with-notes.** Notes: (a) the bookkeeping depends on the given `mem.v` half-cycle response timing
(same assumption class as baseline F-03, but now load-bearing for tag capture) and on fixed-latency
in-order response; with a variable/out-of-order-latency memory a pre-issued younger load could see its
data pulse while still in EX and hang waiting in MEM. Suggest either documenting this as a lab-model
assumption (the design note does) or recording a sticky "data seen" flag per `pre_tag` as hardening.
(b) Early stores write memory one stage earlier than baseline; the in-order/non-speculative argument holds,
and the HALT/illegal guard removes the visible side effect. (c) The +1-cycle cases are a micro-architectural
bus-arbitration artifact, not a defect. (d) Only the simple EX-cycle early issue is needed for the 1 cycle
per load saving; the "issue while held in EX" feature introduces the out-of-order/frozen-EX reasoning and
could be removed as a simpler variant if desired.

## 9. `serial` — non-pipelined multi-cycle core

Changed: `configs/lab2_1/serial/pipeline.v` rewritten (360 lines); the other 8 files are baseline
(`if_stage.v` and `wb_stage.v` are present, uninstantiated, as documented).

### 9.1 Structure (diff summary)
- States `S_IF, S_EX, S_MEM, S_WB, S_HALT, S_ILL` (`pipeline.v:49-54`); single-instruction state registers
  `pc_reg, ir_reg, npc_reg, next_pc_reg, result_reg, dest_idx_reg, dest_we_reg, mem_addr_reg,
  store_data_reg, mem_rd_reg, mem_wr_reg` (lines 56-67), all reset (lines 274-286).
- I-cache/cachemem wiring, bus arbitration, imem fill bookkeeping identical to baseline (lines 113-183).
- `id_stage` decode with `if_id_IR = ir_reg`, `if_id_valid_inst = (state == S_EX)` (lines 186-215);
  `ex_stage` with `id_ex_NPC = npc_reg`, `rega/rb` straight from the regfile (lines 218-233); `mem_stage`
  with `ex_mem_rd_mem = (state==S_MEM) && mem_rd_reg` etc. (lines 236-251).
- Writeback/commit (lines 254-266): `wb_reg_wr_en = (state==S_WB) && dest_we_reg && dest!=31`;
  `pipeline_completed_insts = (state==S_WB || state==S_HALT) ? 1 : 0`;
  `pipeline_error_status = S_ILL ? HALTED_ON_ILLEGAL : S_HALT ? HALTED_ON_HALT : NO_ERROR`.
- FSM (lines 273-339): S_IF waits for `icache_valid`, latches `ir = pc_reg[2] ? line[63:32] :
  line[31:0]` and `npc = pc+4`; S_EX: illegal→S_ILL, halt→S_HALT, LDQ/STQ→latch address/data/next_pc→S_MEM,
  else latch `result = ex_alu_result_w`, `next_pc = ex_take_branch_w ? ex_branch_target_w : npc` → S_WB;
  S_MEM waits `!mem_stall_w`, latches `result = mem_result_w` → S_WB; S_WB: `pc <= next_pc`, → S_IF;
  S_HALT/S_ILL are terminal.
- Debug ports are derived approximations (lines 342-356).

### 9.2 Correctness reasoning
- Single in-flight instruction: the previous instruction's register write happens during S_WB and takes
  effect at the S_WB→S_IF posedge; the next instruction reads the regfile two or more cycles later in S_EX
  → no forwarding or interlocks are needed. `regfile.v` write-through during S_WB is harmless.
- Decode/execute: `id_stage` outputs are gated by `if_id_valid_inst = (state==S_EX)` so decode is valid
  exactly in S_EX; `ir_reg`/`npc_reg` are stable in S_EX/S_MEM/S_WB. LDQ/STQ use `OPA_RB`/`OPB_DISP16`
  (`id_stage.v:109-125`) → `ex_alu_result_w = base + sext16`, latched as `mem_addr_reg` (low 3 bits zeroed
  again in `mem_stage.v:31`), `store_data_reg = id_ra_value` (Ra), `dest = Ra`, `dest_we = 1` for LDQ.
- Link/branch: `ex_stage` gives `ex_alu_result_out = id_ex_NPC = npc_reg = PC+4` for BR/BSR/JSR and
  `ex_branch_target_out = id_ex_regb` (JSR) or `npc_reg + brdisp`; `next_pc` captures it in S_EX. r31 as
  link dest is suppressed by `dest_we=(ra!=31)` and again in `wb_reg_wr_en` (line 256).
- Memory states: S_MEM first cycle drives `mem_stage` S_IDLE request; at the negedge inside that cycle
  `mem.v` accepts (store: written, `accepted && wr_mem` → `done` → `mem_stall_w=0`; load: not done → at the
  posedge `mem_stage` moves to S_WAIT with the freshly captured tag = the post-negedge response of *this*
  cycle's command). Load data becomes ready when `Dmem2proc_tag == tag` after the negedge of the 4th wait
  cycle; `mem_stall_w=0` in the same cycle, `mem_result_w = Dmem2proc_data` is valid before the posedge and
  is latched into `result_reg`. If the memory cannot accept (response 0) the FSM simply stays in S_MEM and
  retries, same as baseline. The baseline F-03 "stale non-zero response" half-cycle window exists in the
  first half of the first S_MEM cycle, but it cannot affect the posedge decision because the memory
  recomputes the response at the negedge of each cycle from that cycle's command.
- Commit/error semantics: each S_WB cycle reports one completed instruction with `commit_NPC = npc_reg`,
  `commit_wr_*` = result/dest and `wr_en` (gated). HALT: S_EX→S_HALT; in S_HALT `completed_insts=1`,
  status `HALTED_ON_HALT`, `wr_en=0` (the TB only inspects idx/data when `wr_en=1`, `testbench.sv:173-183`).
  Illegal: S_EX→S_ILL with `completed_insts=0`, status `HALTED_ON_ILLEGAL`, no commit record (§ baseline
  semantics). S_HALT/S_ILL are absorbing states, so no younger instruction is fetched or executed — this
  design does **not** have baseline F-01.
- X-safety: `state` resets to S_IF so `if_id_valid_inst=0` during reset → all decode outputs are
  deterministic; `ir_reg/...` reset to 0; `proc2mem_*` are driven from registers or `imem_addr/0`;
  `mem_result_w` is only latched when `!mem_stall_w` (data valid). `regfile.v` unread registers are X,
  same as baseline (programs write before read).
- Behaviour: 56/56 PASS, `mean_cpi=4.9970` (+58%); 54 cases slower as expected (no overlap, ≥3 cycles per
  instruction plus exposed miss/memory latency), 2 cases faster (`00-halt.s` 8 vs 10 cycles, one other),
  instruction counts identical. No failing case.

### 9.3 Verdict
**PASS-with-tests.** Notes: (a) `if_stage.v`/`wb_stage.v` are uninstantiated (present for the 9-file set;
`dse/core_area.v` instantiates only `pipeline`), harmless but lint tools may warn about unused modules;
(b) the debug observation ports (`if_NPC_out`, `if_IR_out`, `if_id_valid_inst`, `id_ex_valid_inst`,
`ex_mem_valid_inst`, `mem_wb_valid_inst`, lines 342-356) are coarse approximations, not true stage
occupancy — they are only printed by the TB trace, never compared; (c) the memory-response half-cycle
timing assumption is the same as baseline F-03.

## 10. Findings list (all NOTE-level; no BLOCKER/MAJOR/MINOR)

| ID | Severity | Variant(s) | Location | Description | Suggested fix |
|---|---|---|---|---|---|
| N-01 | NOTE | `iter-mul1/2/4/8/16/32` | `ex_stage.v:84-111` (multiplier not gated by `mem_stall_w`), `pipeline.v:345` | Pipeline registers freeze on `mem_stall_w` but the multiplier keeps counting. For `iter-mul32` a LDQ directly before an independent MULQ makes the multiplier finish on the last `mem_stall` posedge, self-clear (`busy<=0`), and restart (re-capture + full iteration) → **+4 cycles**, result still correct (56/56 pass). For other `MUL_BITS` the 4 mem-stall cycles merely overlap the iteration (fewer exposed cycles). | Freeze the multiplier together with the pipeline: `if (reset) … else if (mem_stall_w) ; else if (is_mulq) …`; or leave as is and document. (Freezing gives up the "free" overlap for the larger `MUL_BITS`.) |
| N-02 | NOTE | `pipe-earlyld` | `pipeline.v:236-263, 508-526`; `mem_stage.v:42-47` | Early-issue bookkeeping assumes the given `mem.v` half-cycle model: request accepted at the negedge of the issuing cycle, `mem2proc_response` visible at the closing posedge, fixed latency, responses returned in acceptance order. With a variable-/out-of-order-latency memory a pre-issued younger load could miss its single-cycle `Dmem2proc_tag` pulse and hang in MEM. | Keep as lab-model assumption (already documented in `design_note.md`); optional hardening: sticky per-tag "data seen" capture, or restrict early issue to ops whose `ex_mem` neighbour is not a pending memory op (drops the out-of-order feature, keeps 1 cycle/load). |
| N-03 | NOTE | `pipe-earlyld` | `pipeline.v:230-253` | Early stores write memory during their EX cycle (one stage earlier than baseline); in-order and non-speculative, and the `retire_stop_in_mem/wb` guard removes the HALT/illegal side effect, but the write is no longer associated with MEM/WB in waveforms. | No change needed; keep the `retire_stop_*` guard. |
| N-04 | NOTE | `pipe-earlyld` | `sim_pipe-earlyld/cases.csv` | 9 store-only/no-load-use cases are exactly +1 cycle vs baseline (early dmem request preempts one negedge of a pending I-cache fill). | None (benign); mention in report if desired. |
| N-05 | NOTE | `pipe-nohaz` | `pipeline.v:340-342` | Correctness relies on "every load asserts `mem_stall_w` for ≥1 posedge while in MEM" and on `mem_result_w` being valid at the release cycle (true for the given `mem_stage.v`/`mem.v`). Dead `load_use_stall` branches remain at lines 385, 414. | Add comment/assertion; optionally remove dead branches. |
| N-06 | NOTE | `pipe-nofwd` | `pipeline.v:264-270, 310-318` | No forwarding; third forwarding level is the given `regfile.v` write-through (`regfile.v:36-37, 47-48`). Correct for the unmodified given regfile; unused wires `ex_rs1/ex_rs2` remain (lines 266-267). | Document the regfile assumption; remove unused wires. |
| N-07 | NOTE | `pipe-bid` | `pipeline.v:359, 323-324, 527`; `if_stage.v` | `id_is_branch` unused; `ex_take_branch_w`/`ex_branch_target_w`/`ex_mem_take_branch_reg` no longer control anything (EX still recomputes a branch decision from un-forwarded operands); `pipeline.v`/`if_stage.v` use CRLF. The `64'd0` substitution in `id_rs*_val` is only safe due to the `!load_use_stall && !mem_stall_w` gating. | Cleanup + comment; normalise line endings. |
| N-08 | NOTE | `pipe-alusub` | `ex_stage.v:69` | `ge_uns` wire unused; no synthesis/DSE run yet for variants, so the area claim is unverified; cycle equivalence to baseline verified on the 56-case suite only (not a formal proof). | Remove wire; run DSE for the area number. |
| N-09 | NOTE | `serial` | `pipeline.v:342-356`; dir contents | Debug ports are approximations (not checked by TB); `if_stage.v`/`wb_stage.v` uninstantiated but present. | None required. |
| N-10 | NOTE | all variants | `results/lab2_1/` | Only `dse_pipe-fwd/` has a synthesis summary; there are no `dse_<cfg>` area/timing results yet, so the DSE table can currently only be ranked by CPI. `pipe-nofwd/` is a partial file set (1 file). `iter-mul*` and `pipe-earlyld` dirs originally lacked `design_note.md` (`pipe-earlyld` got one at 21:02; `iter-mul*` still have none). | For the final report: add per-variant DSE runs or mark area as "not measured"; note that `pipe-nofwd` overlays baseline's other 8 files. |

## 11. Reproducibility notes / observed state during the review

- Variants appeared progressively (other agents were producing them): `iter-mul2/4` at ~20:53,
  `pipe-earlyld` at 20:56-20:57, `sim_iter-mul2` summary at 20:55, `sim_pipe-earlyld` summary at 21:01.
  `configs/lab2_1/pipe-earlyld/pipeline.v` was updated at 21:00:21 (added `retire_stop_in_mem/wb`) and
  `design_note.md` at 21:02:34; the final hashes in §1 were verified at 21:03 and match the summaries.
- All 12 variant sims present at the end of the review; none missing, none failing
  (`all_cases_passed=true`, `test_count=56`, 0 failed cases in every `summary.json`).
- `sim_pipe-fwd_vcs` (baseline cross-simulator run, VCS, mean CPI 3.1601, 56/56) exists as an additional
  sanity check of the baseline; no VCS cross-run exists for the variants.

---

## Post-audit addendum (2026-12-16, appended at final packaging)

This addendum records the state after the audit snapshot above; the audit body is kept as written.

- The audit snapshot covered 12 variants; the final DSE set has 14 configurations. The late-arriving 4-way combined
  variant `pipe-combo` (alusub+bid+earlyld+nohaz) was **not** part of this variant audit; it was reviewed separately
  (see `results/verify/rtl_review_final_lab21.md`) and passed the full 56/56 suite (mean CPI 2.824732).
- Findings N-08 and N-10 (no synthesis results for variants yet) are resolved: all 14 configurations were synthesized
  with Genus/GPDK045 at 30 ns; all are timing-MET and eligible (`results/lab2_1/dse_<cfg>/`), and the final report
  compares them. `pipe-alusub` synthesis: 147,743.906 um^2, 32,774 cells, slack +19.194 ns.
- Findings N-01..N-07 and N-09 are RTL observations that remain as recorded; no RTL was changed after the audit.
- Wall-clock note: the "variants appeared progressively" section describes the audit-time workspace; the final
  workspace contains all 14 config RTL snapshots and simulation/synthesis summaries.
