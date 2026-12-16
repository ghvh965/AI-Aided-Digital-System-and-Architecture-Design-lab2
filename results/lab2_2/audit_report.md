# Lab 2-2 `conv_accel` RTL Audit Report

- Audit date: 2026-12-16 (local workspace `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`)
- Scope: read-only code review of `lab2/lab2_2/src/conv_accel.v` against `lab2/lab2_2/README.md` (§1, §2 rules 1–5, §4) and `lab2/lab2_2/DSE_AREA.md`.
- Canonical snapshot reviewed: `results/lab2_2/rtl_P_OC1/conv_accel.v`
  - Size: 217 lines; MD5 `582205296e70ebe1c4a5154a37bf8c88`; SHA-256 `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4`
  - Snapshot construction: copied from `lab2/lab2_2/src/conv_accel.v` while the background DSE agent had `parameter integer P_OC = 3`; only line 19 was rewritten to `= 1` (`diff` showed exactly one changed line). The snapshot is byte-identical to `configs/lab2_2/P_OC1/conv_accel.v`, `results/lab2_2/rtl_P_OC1_check/conv_accel.v`, the `dse_P_OC1/run_manifest.json` input hash, and (at end of audit) the live `lab2/lab2_2/src/conv_accel.v` (which had returned to `P_OC = 1`).
  - All line references below are line numbers in the canonical snapshot (identical line numbering to the live `src/conv_accel.v`).
- Method: static review + hash comparison against the pristine template `C:\Users\DELL\Downloads\lab2\lab2\lab2_2\` + an independent in-memory Python behavioural translation of the RTL (no files written, no HDL simulator run, no `git`, no edits to `lab2/`). The model exactly mirrors the 3-state FSM, nonblocking updates, 8-bit signed values, 16-bit products, 32-bit wrap-around accumulators, and X-propagation, and was checked against an independent integer reference cross-correlation for the 5 public geometries and random parameter sets.

---

## 1. Interface, Parameters, and File Integrity

### 1.1 Module / parameters / ports vs template

Compared template `C:\Users\DELL\Downloads\lab2\lab2\lab2_2\src\conv_accel.v` (lines 6–31) vs snapshot (lines 10–36):

| Item | Template | Snapshot | Verdict |
| --- | --- | --- | --- |
| Module name | `conv_accel` | `conv_accel` | OK |
| Sim directives | `` `timescale 1ns/1ps``, `` `default_nettype none`` / `wire` | same (lines 1–2, 217) | OK |
| `IN_H, IN_W, IN_C, OUT_C, K_H, K_W, STRIDE, PAD` | `parameter integer`, defaults 5, 6, 2, 3, 3, 3, 1, 1 | identical names/order/defaults (lines 11–18) | OK |
| Extra parameter | — | `parameter integer P_OC = 1` appended after `PAD` (line 19) | OK (allowed; positional compatibility of the original 8 preserved; named association in TB unaffected) |
| Ports (12) | `clk`, `rst_n`, `load_we`, `load_sel`, `load_addr[15:0]`, `load_data signed [7:0]`, `start`, `busy`, `done`, `out_valid`, `out_ready`, `out_data signed [31:0]` | identical names, order, directions, widths, signedness (lines 21–35); only comments added | OK |

### 1.2 Given files / hashes (workspace `lab2/lab2_2` vs pristine `C:\Users\DELL\Downloads\lab2\lab2\lab2_2`)

File sets are identical (`diff` of `find . -type f` lists = empty). MD5 comparison:

| File | Workspace MD5 | Original MD5 | Status |
| --- | --- | --- | --- |
| `Makefile` | `84cd3bdeeaca38e9fff1de92a43f8675` | same | SAME |
| `README.md` | `1f6d3f00355cb89070af601629d4dc8f` | same | SAME |
| `DSE_AREA.md` | `b15b31d47c5054cc087513d7070dffd4` | same | SAME |
| `.gitignore` | `421d01b9841bec70e150eda7a38d495e` | same | SAME |
| `run/conv.f` | `c2d410cda9c3ef42fc89ed4e4151928c` | same | SAME |
| `dse/rtl.f` | `c72f9e507614a3708de982079fb3f0eb` | same | SAME |
| `dse/dse.py` | `e4f6caa06cfbaec85247309570a5ac75` | same | SAME |
| `dse/dse_lib.py` | `2f8491424d3d7ee1e9e59f2889037d04` | same | SAME |
| `dse/ideal_clock.sdc` | `68ba5333fc2961a53f24b3db170ac7f1` | same | SAME |
| `dse/synth_area.tcl` | `f5a926fbce00a0059cba077a95ebb3e2` | same | SAME |
| `src/conv_accel_tb.sv` | `f5572799b2d7e764fac1b9e2a4b14062` | same | SAME (golden/testbench untouched) |
| `ref/Eyeriss.pdf`, `ref/Winograd.pdf`, `ref/cuDNN.pdf` | `be6c8043…`, `f7f8fb89…`, `27ca360a…` | same | SAME |
| `src/conv_accel.v` | `582205296e70ebe1c4a5154a37bf8c88` (P_OC=1) | `fb7d47bd1ee550440f70f992451ca39c` (template) | DIFF as expected (the deliverable) |

- `run/conv.f` content: `src/conv_accel.v`, `src/conv_accel_tb.sv` — unchanged and valid (no helper RTL was added, so no update required).
- `dse/rtl.f` content: comment lines (`#`) + `src/conv_accel.v` — unchanged, valid, testbench **not** listed. `dse.py` skips `#` comments and rejects testbench names; verified `dse.py` `load_inputs()`/`parse_params()` behavior matches this usage.

---

## 2. Functional Semantics

### 2.1 Computation rules (README §1)

| Rule | RTL evidence (snapshot lines) | Verdict |
| --- | --- | --- |
| `OUT_H = (IN_H + 2*PAD - K_H)/STRIDE + 1`, `OUT_W = (IN_W + 2*PAD - K_W)/STRIDE + 1`, integer floor division | 38–39 `localparam integer OUT_H/OUT_W`; numerator is guaranteed ≥ 0 by spec ("padded size ≥ kernel"), so Verilog integer truncation toward zero equals floor | OK |
| Cross-correlation (no kernel flip) `Y[oy][ox][oc] = Σ X[oy*S+ky-PAD][ox*S+kx-PAD][ic] * W[oc][ky][kx][ic]` over ky, kx, ic | 67–68 `xy_i = oy*STRIDE + ky - PAD`, `xw_i = ox*STRIDE + kx - PAD`; 69–72 bounds check `0<=xy_i<IN_H && 0<=xw_i<IN_W` else `xpos_c=-1`; 74–77 `x_val_c = 0` when out of range; 80–85 weight fetch & product; 146–167 CALC iterates `ic` fastest, then `kx`, then `ky` (all `ky,kx,ic` combinations exactly once, via 150–166 nested wrap logic) | OK |
| Output order `[oy][ox][oc]`, `oc` fastest | 169–204 EMIT: `emit_p` 0..active_c-1 for group `oc_base`, then next `oc_base += P_OC`, then `ox += 1`, then `oy += 1` | OK |
| Input address `(y*IN_W + x)*IN_C + ic` | 70 `xpos_c = (xy_i*IN_W + xw_i)*IN_C + ic` | OK |
| Weight address `((oc*K_H+ky)*K_W+kx)*IN_C+ic` | 82 `wmem[((oc_i*K_H + ky)*K_W + kx)*IN_C + ic]` | OK |
| Signed 8×8 → 16 → 32 exact accumulation, no truncation/saturation/bias/activation | 48–49 signed 8-bit `xmem`/`wmem`; 85 `prod_c[pc] = x_val_c * w_val[pc]` (LHS `reg signed [15:0]`, both operands `reg signed [7:0]`, context-determined 16-bit signed multiply; product range [-16256, +16384] fits signed 16-bit exactly); 147–148 `acc[ps] <= acc[ps] + prod_c[ps]` (32-bit signed + sign-extended 16-bit); 92–95 output mux; continuous `assign out_data = out_data_c` (signed 32→32, no zero-extension/sign-extension mismatch) | OK |
| Accumulator clear at frame start and per output group (C06 stale-sum) | 132–133 clear on `start` in IDLE; 116–117 clear on reset; 173–174 clear on every group completion in EMIT; 88–90/128–131 etc. counters re-zeroed | OK |
| Load acceptance only `rst_n=1 && busy=0 && start=0` (C04 probes) | Reset branch priority (104); loads only in `S_IDLE` `else if (load_we)` after `if (start)` (123–143). Invariant `state==S_IDLE ⟺ busy_r==0` holds for all transitions (reset 106–107, start 124/134, final handshake 185–187, default 206–209) | OK |
| Storage preserved across reset/frames | `xmem`/`wmem` written only in IDLE load path (135–142); not cleared in reset branch (104–117) | OK (README §2 rule 1 explicitly allows not clearing storage; rule 5 retention satisfied) |
| Bounds guard on load address | 137 `load_addr < NUM_W`, 140 `load_addr < NUM_X`; `load_addr` unsigned vs positive integer constants → unsigned comparison, correct for all valid 16-bit addresses (`NUM_* ≤ 65536` per spec). Out-of-range probes ignored (verified in model) | OK |

### 2.2 Generic parameter handling & loop/wrap trace

Config geometry check (RTL formulas vs testbench/sim logs):

| Config | `(IN_H,IN_W,IN_C,OUT_C,K_H,K_W,S,PAD)` | OUT_H×OUT_W | Outputs | Groups(P_OC=1/2/3) |
| --- | --- | --- | --- | --- |
| C01 | (2,3,1,1,1,2,1,0) | 2×2 | 4 | 1/1/1 |
| C02 | (2,2,8,2,2,2,1,0) | 1×1 | 2 | 2/1/1 |
| C04 | (4,6,3,2,2,3,2,1) | 3×3 | 18 | 2/1/1 |
| C05 | (3,4,2,2,2,2,1,0) | 2×3 | 12 | 2/1/1 |
| C03/C06–C10 (default) | (5,6,2,3,3,3,1,1) | 5×6 | 90 | 3/2/1 |

Masking / wrap logic for arbitrary `(OUT_C, P_OC)` — traced against lines 79–95, 169–204:

- `active_c = min(P_OC, OUT_C - oc_base)` (lines 88–90); `oc_base` is always a multiple of `P_OC` with `0 ≤ oc_base < OUT_C`; therefore `1 ≤ active_c ≤ P_OC` and `emit_p ∈ [0, active_c-1] ⊆ [0, P_OC-1]` (emit_p only increments while `< active_c-1` at 171/201, resets to 0 at 131/156/175).
- `w_val[pc] = 0` when `oc_base+pc ≥ OUT_C` (81–84); unused accumulator lanes accumulate 0.
- Group completion test: `emit_p == active_c-1` (171) then last-group test `oc_base + P_OC >= OUT_C` (179) → wrap `oc_base=0` and advance `ox`/`oy`; else `oc_base += P_OC` (197). Matches `ceil(OUT_C/P_OC)` groups summing to exactly `OUT_C` beats.

| `(OUT_C, P_OC)` | Group `oc_base` sequence | `active_c` per group | Beats/pixel | Result |
| --- | --- | --- | --- | --- |
| (1,1) | 0 | 1 | 1 | OK |
| (1,2) | 0 | 1 (`oc_i=1` masked) | 1 | OK, no stall |
| (1,3) | 0 | 1 (2 lanes masked) | 1 | OK |
| (2,1) | 0→1 | 1,1 | 2 | OK |
| (2,2) | 0 | 2 | 2 | OK |
| (2,3) | 0 | 2 (1 lane masked) | 2 | OK |
| (3,1) | 0→1→2 | 1,1,1 | 3 | OK |
| (3,2) | 0→2 | 2,1 | 3 | OK |
| (3,3) | 0 | 3 | 3 | OK |
| (3,4) | 0 | 3 (1 lane masked) | 3 | OK |
| (4,3) | 0→3 | 3,1 | 4 | OK |
| (1,4) | 0 | 1 | 1 | OK |

No off-by-one or stalled-state path found: every group ends at `emit_p==active_c-1` and either wraps to the next `(ox/oy)` group or advances `oc_base`; final frame exit requires `oy==OUT_H-1 && ox==OUT_W-1 && oc_base+P_OC>=OUT_C` (179–187), which is reached exactly on the last channel of the last pixel.

### 2.3 Independent behavioural-model verification (in-memory Python, no files written)

- Cycle-exact (out_ready=1) checks vs independent reference convolution: all 5 public geometries × P_OC ∈ {1,2,3,4} passed, plus 2220 random legal parameter combinations (IN_H/W 1–4, IN_C 1–3, OUT_C 1–4, K_H/W 1–3, STRIDE 1–3, PAD 0–3, P_OC 1–5, including 1×1×1 kernels, OUT_H/W=1, OUT_C=1, P_OC>OUT_C). Every run verified: exact output sequence `[oy][ox][oc]`, exactly `OUT_H*OUT_W*OUT_C` beats, `done` 1-cycle pulse, `busy/out_valid` rules. `out_ready=1` cycle counts matched `OUT_H*OUT_W*Σ_groups(K_H*K_W*IN_C + active_c)` exactly, e.g. default geometry 1710/1170/630 for P_OC=1/2/3 — identical to the sim logs (`[FRAME] ... 1710/1170/630 cycles`).
- Protocol stress (5 public geometries × P_OC 1–4 = 120 frames + 40 aborts): random backpressure and stall-stability (`out_valid/out_data` held while `out_valid && !out_ready`), `start`/`load_we` probes while busy (ignored), out-of-range load addresses (ignored), reset abort mid-CALC and while stalled in EMIT (frame cancelled, `busy=done=out_valid=0` after edge, storage preserved → re-run without reload gives correct results), back-to-back frames started on the cycle after `done` (done clears, start accepted), load accepted during the `done` cycle, partial reloads without reset, `out_data/out_valid/busy/done` never X after reset. All passed.
- README §1 hand example (`[[1,-2,3],[4,0,-1]]` × `[[2,-1]]` → `4,-7,8,1`) and C01 TB expectations (`-8,13,23,-28`) verified by direct trace.

---

## 3. Interface Timing Rules (README §2)

| Rule | RTL behavior | Verification |
| --- | --- | --- |
| 1. Sync active-low reset cancels frame, clears `busy/out_valid/done`; storage may be kept | 104–117: on `rst_n=0` posedge → `state=S_IDLE`, `busy_r=0`, `done_r=0`, counters/acc cleared; `xmem/wmem` untouched. `out_valid=(state==S_EMIT)`→0, `busy=busy_r`→0, `done=done_r`→0 after the edge | Model abort tests (mid-CALC and EMIT stall) confirm `(busy,done,out_valid)=(0,0,0)` after edge; C05 passes in sim log |
| 2. Load on `rst_n=1, busy=0, start=0` edge | 123–143: load only in `S_IDLE` `else if (load_we)`, `if (start)` has priority; `state==S_IDLE ⇒ busy_r==0` invariant; reset branch priority | Model load/probe tests; C04 busy probes + frame-2 reuse pass |
| 3. Start accepted on idle edge; `busy` high after edge until final handshake edge; ignored while busy | 123–134: `busy_r<=1`, counters zeroed, `state<=S_CALC`; `busy_r` stays 1 through CALC/EMIT until 185 (`busy_r<=0`, `done_r<=1`, `state<=S_IDLE`); `start` only tested in `S_IDLE` | Model full-frame and probe tests; TB `start was not accepted` check passes in logs |
| 4. Output order, `OUT_H*OUT_W*OUT_C` beats, handshake on `out_valid&&out_ready`, `out_valid` independent of `out_ready`, hold under stall, `out_valid=0` when `busy=0` | 100 `out_valid=(state==S_EMIT)` (registered-state decode, independent of `out_ready`); 169–203 EMIT only advances on `out_ready`, else holds `emit_p/acc/out_data`; `state` leaves EMIT on final handshake → `out_valid=0` while `busy=0` in IDLE; 171/201 count exactly `active_c` beats per group | Model: stall stability asserts, beat count/order asserts, X-safety asserts all pass |
| 5. After final handshake: `busy=0`, `done=1` for exactly one cycle, `out_valid=0`; done cleared next posedge; restart without reset keeps storage | 179–187 sets `busy_r=0, done_r=1, state=S_IDLE`; next edge in IDLE 121 `done_r<=0` (and `done_r<=0` at reset 108 / default 209); 135–142 loads accepted in IDLE including done cycle; storage retained | Model done-pulse, back-to-back start, load-in-done-cycle, multi-frame retention tests; C03/C07/C10 logs pass |

X-safety: after reset `out_valid=0` (`state=S_IDLE` known), `out_data = out_data_c` is muxed from reset/cleared `acc` (always 0 or valid sums, never X); `xmem/wmem` remain X until loaded but only feed `x_val_c/w_val/prod_c`, which cannot reach `out_data_c` or any output while `out_valid=0`. README states `out_data` is not checked when `out_valid=0`.

Note (spec-compliant): when `out_valid=0`, `out_data` drives `acc[0]`/`acc[emit_p]` (0 after reset and after each group clear), not a forced zero. Spec explicitly does not check `out_data` when `out_valid=0` (README §2 rule 1).

---

## 4. Synthesizability & DSE Readiness

- Constructs: no `initial`, no delays (`#`), no `$` system tasks, no `readmemh`/`force` (grep confirmed). Only `always @(*)`, `always @(posedge clk)`, continuous `assign`s, `for` loops with constant bounds (`P_OC`), and unpacked reg arrays. Compatible with Genus `read_hdl -sv` (all three configs synthesized successfully with `status: ok`).
- Variable indexing of `xmem[xpos_c]`, `wmem[...]`, `acc[pc]` is synthesizable; DSE reports confirm mapping.
- Latches in combinational `always @(*)` (lines 66–96) — assignment coverage:
  - `xy_i`, `xw_i`: unconditional (67–68).
  - `xpos_c`: both branches (70/72). `x_val_c`: both branches (75/77).
  - `w_val[pc]`, `prod_c[pc]`: assigned on every loop iteration in if/else (82/84, 85) for all `pc ∈ [0,P_OC-1]`; loop always executes for `P_OC ≥ 1`.
  - `active_c`: default (88) + optional clamp (89–90). `out_data_c`: default `acc[0]` (92) + conditional override in loop (93–95) — always assigned even when P_OC=1 (loop skipped).
  - `oc_i`: assigned inside loop (80) for `P_OC ≥ 1`.
  - No latches inferred in synthesis: `gates.rpt` for P_OC1/2/3 contains only `DFFQXL`/`SDFFQX1` flops, no latch cells. Flop accounting confirms it exactly: P_OC1 = 251+921 = 1172 flops = 60×8 (`xmem`) + 54×8 (`wmem`) + 1×32 (`acc`) + 7×32 (integers) + 2 (`state`) + 2 (`busy_r`,`done_r`); P_OC3 = 316+920 = 1236 = 912 + 3×32 + 224 + 4. No unaccounted/latch storage.
  - Caveat: `P_OC = 0` is illegal (empty `acc[0:P_OC-1]`, out-of-range `acc[0]`, unassigned `w_val/prod_c/oc_i` → latches); `P_OC ≥ 1` is an implicit contract (all DSE configs 1/2/3 satisfy it). See F8.
- Multiple nonblocking assignments to the same reg: only inside the single sequential `always @(posedge clk)` block (e.g., `busy_r<=0` at 122 then `busy_r<=1` at 124 on the same path; last NBA wins per IEEE — well defined, harmless; see F7). `acc[]` assigned in reset/start/CALC/EMIT paths that are mutually exclusive. `pc` (comb) and `ps` (seq) are distinct loop integers; no multi-driver conflicts between the two always blocks.
- Signed multiply width (`prod_c[pc] = x_val_c * w_val[pc]`, line 85): both operands are `reg signed [7:0]`, LHS is `reg signed [15:0]`. In an assignment context the expression size is `max(LHS, operand widths) = 16` and both operands are sign-extended to 16 bits; signed×signed 16-bit result assigned to 16-bit signed `prod_c` is exact because 8×8 signed products span [-16256, +16384] ⊂ [-32768, 32767]. This is standard IEEE 1364-2005/1800 context-determined semantics (not a tool hazard), and the C02 extreme values (`-128×-128 = 16384`, expected 524288 / −520192) would fail on any truncation. No bug; optional explicit `$signed()`/16-bit intermediate for readability (F6).
- `acc[ps] + prod_c[ps]` (148): both signed, context width 32 → `prod_c` sign-extended to 32 bits; no overflow possible for spec-bounded tensors (≤65536 terms × 16384 = 2^30 < 2^31).
- DSE constraints: `rst_n` treated as normal sync input (no false path), 10 ns clock; P_OC1/2/3 all MET (slack +2.467 / +2.441 / +2.273 ns). Critical path is a single-cycle combinational chain `oy_reg → address arithmetic → xmem/wmem mux → 8×8 signed multiply → 32-bit add → acc_reg` (P_OC1 path data = 7486 ps). No pipelining — an optimization opportunity (F5/F3), not a bug.
- Area observation: all 7 sequential control counters (`oy, ox, ky, kx, ic, oc_base, emit_p`, line 55) are 32-bit `integer`s and were synthesized as 7×32 = 224 flops (confirmed by exact flop accounting above), whereas sized counters need ~16 bits total → ~208 excess flops (~1.1–1.2k µm², ≈8 % of the 14198 µm² P_OC1 area). Likewise `integer` intermediates (`xy_i, xw_i, xpos_c, oc_i, active_c`) and the 16-bit `load_addr` index decode widen the combinational path. See F5.
- Simulation-portability note for `always @(*)` sensitivity to unpacked-array words (`acc[]`): in the degenerate case `K_H=K_W=1 && IN_C=1` with a single emit group, all counters stay 0 on the CALC→EMIT edge and the only changing variable read by the comb block is `acc[0]`; the `out_data` mux then relies on `@*` including memory-word updates in its implicit sensitivity list (VCS/Xcelium SystemVerilog normally do; hardware is unaffected). Public tests do not include a 1×1×1 kernel, so untested. See F2.

---

## 5. DSE / Submission Artifacts vs README §4

> **Post-audit note (2026-12-16):** the statements below about missing DSE summaries / pending report describe the audit-time snapshot (DSE sweep still running). All 9 configurations were completed and the report was written afterwards; see the "Post-audit addendum" at the end of this file for the final state.

Snapshot of `results/lab2_2/` and `configs/lab2_2/` at audit time (background agent was still producing variant runs, so late-arriving files may exist beyond this table):

| Config | RTL source / hash | Functional sim log | DSE `summary.json` / `.csv` | `run_manifest.json` | `frame_cycles.txt` | Avg cycles | Cell area (µm²) / cells | Worst slack | Timing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P_OC1 | `configs/lab2_2/P_OC1/conv_accel.v` sha256 `760e008e…` (= audited snapshot, = `dse_P_OC1` manifest input) | `results/lab2_2/sim_P_OC1/sim.log` — xrun, 10/10 PASS | YES (`results/lab2_2/dse_P_OC1/`) | YES (sha256 matches) | YES: 1710 / 1710 / 1710 | 1710.00 | 14198.258 / 3896 | +2.467 ns | MET |
| P_OC2 | `configs/lab2_2/P_OC2/conv_accel.v` sha256 `9fe39e5a…` (= `dse_P_OC2` manifest input; differs from canonical only line 19) | `results/lab2_2/sim_P_OC2/sim.log` — xrun, 10/10 PASS | YES (`results/lab2_2/dse_P_OC2/`) | YES (sha256 matches) | YES: 1170 / 1170 / 1170 | 1170.00 | 16009.644 / 4610 | +2.441 ns | MET |
| P_OC3 | `configs/lab2_2/P_OC3/conv_accel.v` sha256 `90cad862…` (= `dse_P_OC3` manifest input; differs from canonical only line 19) | `results/lab2_2/sim_P_OC3/sim.log` — xrun, 10/10 PASS | YES (`results/lab2_2/dse_P_OC3/`) | YES (sha256 matches) | YES: 630 / 630 / 630 | 630.00 | 18146.982 / 5488 | +2.273 ns | MET |
| P_OC1 (VCS cross-check) | same RTL | `results/lab2_2/vcs_check/sim.log` — VCS, 10/10 PASS, C09/C10 1710 cycles | — | — | — | — | — | — | — |

- Pareto view (area, avg cycles): P_OC1 (14198.258, 1710), P_OC2 (16009.644, 1170), P_OC3 (18146.982, 630). All timing-MET; none is dominated → all three lie on the Pareto front. Incremental trade: P_OC1→P_OC2 +12.76 % area for −31.58 % cycles; P_OC2→P_OC3 +13.35 % area for −46.15 % cycles; P_OC1→P_OC3 +27.81 % area for −63.16 % cycles. `dse_P_OC*/frame_cycles.txt` values match the corresponding `sim_P_OC*/sim.log` `[FRAME] C09/C10` lines and the formula `(C09 f1 + C10 f1 + C10 f2)/3`.
- Note: `dse_P_OC1/2/3` each also contain `area.rpt`, `gates.rpt`, `timing.rpt`; they do **not** contain `mapped.v`, `mapped.sdc`, `genus.log` (listed in DSE_AREA §4 as run-directory contents; README §4 requires `sim.log`, `summary.json`/`summary.csv`, `run_manifest.json`, and source/params, which are all present). See F3.
- `summary.json`/`summary.csv`/`run_manifest.json` have `architecture_params: {}` for all three configs because synthesis was run with the RTL default value rather than `--param P_OC=N`; traceability is via the manifest `input_files[0].sha256` matching the archived config source. See F1.
- Additional variant directories `configs/lab2_2/P_OC3_TK2|TK3|TK5` and `results/lab2_2/sim_P_OC3_TK2|TK3|TK5`, `dse_P_OC3_TK2|TK3|TK5` belong to a **different RTL variant** (adds a kernel-tap parallelism parameter `P_K` and a flattened tap datapath; e.g. TK2 diff against the baseline is substantial, adding `parameter integer P_K = 2`, `tbase`, `NTAPS`, arrays sized `P_K*P_OC`). They are outside this audit's scope (audited design = P_OC-only baseline). At audit close, TK2/TK3/TK5 had 10/10-passing sim logs and only `frame_cycles.txt` (390 cycles for TK2) — no DSE `summary.json`/`run_manifest.json` yet. If they are included in the experiment report, they need their own synthesis artifacts and must be clearly labeled as separate architectures. See F4.
- `report/` currently contains only `assets/lab22_wave_C03.png`, `package_submission.py`, `vcd_plot_lab22.py` — the README §4 experiment report document (dataflow, buffering/reuse, AI generation/modification process, DSE tradeoff analysis, per-config numbers) is **pending**. See F4.

---

## Findings Table

| ID | Severity | Location (snapshot lines) | Description | Suggested fix |
| --- | --- | --- | --- | --- |
| F1 | MINOR | DSE outputs `dse_P_OC{1,2,3}/summary.*`, `run_manifest.json` | `architecture_params` recorded as `{}` for all configs; config selection relied on editing the RTL default `P_OC` (allowed by DSE_AREA §2 note) instead of `--param P_OC=N`. Reproducible only via manifest `sha256` of the RTL snapshot; no explicit parameter field in `summary.json`. | For future runs pass `--param P_OC=N` (in addition to keeping the RTL default equal for simulation), so `summary.json`/manifest record `{"P_OC": N}` explicitly. Document the mapping config name ↔ SHA-256 ↔ param value in the experiment report. |
| F2 | MINOR | 66–101 (esp. 92–101) | `out_data_c` is computed in `always @(*)` from `acc[]`; for the degenerate geometry `K_H=K_W=IN_C=1` with one emit group per pixel, all counters stay 0 at the CALC→EMIT edge, so the block's only changing sensitivity input is the unpacked-array word `acc[0]`. Correctness then depends on `@*` tracking memory-word updates (modern VCS/Xcelium SV do; legacy/some tools may not). Not exercised by C01–C10 (no 1×1×1 kernel). Hardware unaffected. | Make the dependency explicit, e.g. read `state` inside the comb block (or `if (state == S_EMIT)` guard on the output mux), or replace the mux with `assign out_data = acc[emit_p]` (emit_p is provably `< P_OC`), or use SystemVerilog `always_comb` if all tools accept it. Re-verify with a 1×1×1 kernel test. |
| F3 | MINOR | `results/lab2_2/dse_P_OC{1,2,3}/` | Archived DSE dirs omit `mapped.v`, `mapped.sdc`, `genus.log` (present in remote `run_directory` per `summary.json`, but not copied locally). README §4 required artifacts (`sim.log`, `summary.json`/`summary.csv`, `run_manifest.json`, source/params) are all present, so submission is not blocked. | Copy `mapped.v`, `mapped.sdc`, `genus.log` (and `rtl.f` snapshot) from the xLab `build/dse/runs/<run_directory>` into the archived dirs if still available. |
| F4 | MINOR | `report/`, `configs/lab2_2/P_OC3_TK2|TK3|TK5/`, `results/lab2_2/{sim,dse}_P_OC3_TK2|TK3|TK5/` | (a) Experiment report document not yet written (only assets/scripts in `report/`). (b) Extra `P_K` variant configs/results exist: TK2/TK3/TK5 have sim logs (10/10 PASS) and `frame_cycles.txt` but no synthesis `summary.json`/`run_manifest.json`; they are different RTL (extra `parameter integer P_K`) not covered by this audit. | Write the README §4 report (dataflow, buffering/reuse, AI process, C09 f1 / C10 f1,f2 cycles + average, area/timing, Pareto analysis). Either finish DSE (summary/manifest/RTL hash) for every variant cited, or treat the variant section explicitly as separate architectures and keep the audited P_OC-only baseline (P_OC1/2/3) as the main comparison. |
| F5 | NOTE | 55, 58–59, 67–72, 82, 137–141 | Seven control counters declared `integer` (32-bit) synthesize to 7×32 = 224 flops (confirmed by gate-level flop accounting: P_OC1 1172 = 912 storage + 32 acc + 224 counters + 4 state/flags; P_OC3 1236 = 912 + 96 + 224 + 4). Sized counters need ~16 bits total → ≈208 excess flops (~1.1–1.2k µm², ≈8 % of P_OC1 area). 32-bit `integer` address arithmetic and 16-bit `load_addr` decode also sit on the critical path (`oy_reg → acc_reg` 7.486 ns at P_OC1). | Area/timing optimization for DSE (not required for correctness): declare counters as sized `reg`s with `$clog2`-derived widths (parameter-safe, e.g. `localparam OY_W = (OUT_H<=1)?1:$clog2(OUT_H)`), use sized arithmetic for `xy_i/xw_i/xpos_c`, and slice `load_addr` to `$clog2(NUM_X)`/`$clog2(NUM_W)` bits after the bounds check. |
| F6 | NOTE | 60–62, 85, 147–148 | `prod_c[pc] = x_val_c * w_val[pc]` relies on IEEE context-determined sizing (LHS 16-bit signed extends both signed 8-bit operands to 16 bits → exact signed product). Correct and standard, exercised by C02 extremes; only a readability/portability nuance for very old tools/linters. | Optional: write `prod_c[pc] = $signed(x_val_c) * $signed(w_val[pc]);` or an explicit 16-bit signed multiply helper for self-documentation. No functional change needed. |
| F7 | NOTE | 121–134 | In `S_IDLE`, `busy_r <= 1'b0;` (122) is followed by `busy_r <= 1'b1;` (124) on the `start` path. Same always block, last nonblocking assignment wins — well-defined and harmless, slightly confusing. | Move `busy_r <= 1'b0` into the `else` of `if (start)` (with the load logic) for clarity. |
| F8 | NOTE | 56, 61–62, 79–96 | `P_OC = 0` is not supported: `acc[0:P_OC-1]` empty range, `acc[0]` out of bounds, loop body never executes leaving `w_val/prod_c/oc_i` unassigned (latches). All intended configs (1,2,3,4) are ≥ 1 and verified. | Document `P_OC ≥ 1` in the module header comment (optionally add a synthesis-time assertion comment). No change needed for the DSE sweep. |
| F9 | NOTE | 92–101 | `out_data` is driven from `acc[0]`/`acc[emit_p]` even when `out_valid=0` (e.g., in IDLE it shows 0 after reset/group clear rather than being explicitly gated). README §2 rule 1 says `out_data` is not checked when `out_valid=0`; `out_valid=0` in IDLE, so compliant; no X on outputs after reset. | No change required. Optionally gate with `out_valid ? out_data_c : 32'sd0` for a cleaner waveform. |
| F10 | NOTE | 137–141 | `load_addr < NUM_X/NUM_W` bounds check is extra protection beyond spec (upstream uses valid addresses); verified correct unsigned comparison for positive constants and out-of-range writes ignored. Full 16-bit index decode is an area contributor. | Keep the guard; combined with F5, slice the address after the guard for the array index. |

Severity summary: **BLOCKER: 0, MAJOR: 0, MINOR: 4 (F1–F4), NOTE: 6 (F5–F10).**

---

## Overall Verdict

**PASS — no functional RTL bugs found.** The audited `conv_accel` RTL (P_OC-only baseline, canonical snapshot `results/lab2_2/rtl_P_OC1/conv_accel.v`) complies with README §1 computation rules (exact signed 8×8→16→32 cross-correlation, `[oy][ox][oc]` order, padding/stride/address layout, accumulator clearing for C06), README §2 timing rules 1–5 (sync reset, load/start gating, busy/done/out_valid semantics, stall stability, X-safety, frame reuse without reset), and is synthesizable with Genus `read_hdl -sv` with no latches and no forbidden constructs. All untouched given files (`Makefile`, `README.md`, `DSE_AREA.md`, `run/conv.f`, `dse/*`, `src/conv_accel_tb.sv`, `ref/*`) are hash-identical to the originals; only `src/conv_accel.v` differs (the deliverable) and currently matches the canonical P_OC=1 snapshot.

DSE results for P_OC=1/2/3 are complete locally (10/10 functional PASS on xrun for each, plus VCS 10/10 cross-check for P_OC1; synthesis `summary.json`/`summary.csv`/`run_manifest.json`/reports present, all timing-MET at 10 ns, area 14198.258 / 16009.644 / 18146.982 µm², avg cycles 1710 / 1170 / 630, all three on the Pareto front). Remaining non-RTL follow-ups: write the experiment report, optionally archive `mapped.v`/`mapped.sdc`/`genus.log`, consider passing `--param P_OC=N` for explicit parameter recording, and complete or clearly separate the `P_K` variant (TK2/TK3/TK5) DSE artifacts.

---

## Post-audit addendum (2026-12-16, appended after DSE sweep completed)

This section was appended after the audit above was written. The audit body is kept as the original snapshot; the statements below
supersede the "pending / not yet available" notes in F4 and the DSE table.

- The experiment report has been written (`report/Lab2_Report_team12.pdf`, generated by `report/build_report.py` from the archived data).
- The DSE sweep is complete for **all 9 configurations**: `P_OC1`, `P_OC2`, `P_OC3`, `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5`,
  `P_OC3_TK9`, `P_OC2_TK2`, `P_OC3_TK2_OVL`. Each config has a 10/10-passing full simulation log, a 10 ns synthesis
  `summary.json`/`summary.csv` + `run_manifest.json`, `frame_cycles.txt`, and an archived RTL snapshot; all are timing-MET.
  The `P_K` variants (and the double-buffer `OVL` variant) are separate parameterizations of the same RTL and are labeled as
  separate architectures in the report.
- The F2 portability note was exercised by an additional hidden test in the degenerate `IN_H=IN_W=IN_C=K_H=K_W=1` geometry
  (`results/verify/hidden22/`): xrun produced the exact expected result (`4416`), no sensitivity issue observed.
- Findings F1/F3/F5-F10 remain accurate as observations on the audited baseline; they do not affect correctness.
