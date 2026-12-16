# Wave-4 Independent Numeric Audit — Final Lab 2 Report

- Date: 2026-12-16 (wave 4)
- Report under audit:
  - `report/lab2_report.html` — sha256 `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587` (matches expected)
  - `report/Lab2_Report_team12.pdf` — sha256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` (matches expected), 12 pages; sha256 of the PDF inside `submission/Lab2_Report_team12.zip` is identical
- Sources of truth (all read directly, read-only): `results/lab2_1/dse_<cfg>/summary.json` (14 configs), `results/lab2_1/sim_<cfg>/summary.json` (+ `sim_pipe-fwd_vcs`), `results/lab2_1/dse_pipe-fwd/area.rpt`, lab2_1 `area.rpt`/`timing.rpt` (14), `results/lab2_2/dse_<cfg>/summary.json` + `area.rpt`/`timing.rpt`/`frame_cycles.txt` (9), `results/lab2_2/sim_<cfg>/sim.log` (`[FRAME]`, `[PASS]` lines), RTL in `configs/lab2_1/*`, `configs/lab2_2/*`, given RTL in `lab2/lab2_1/verilog`, `lab2/lab2_2/src/conv_accel_tb.sv`, `results/lab2_1/difftest/difftest_summary.json`, `results/verify/difftest2_summary.json`, `results/lab2_1/{audit_report,cleanroom_repro}`, `results/lab2_2/{audit_report,audit_variants,cleanroom_repro,vcs_check}`, `results/vcd/*.vcd`, `report/notes/*.md`.
- Method: Python recomputation from raw JSON/logs/RTL/VCD; HTML `<tr>` parse cell-by-cell; PDF text via PyMuPDF. Only this file was written; no git commands were run.

## Verdict

**PASS WITH FIXES** — no table-cell, Pareto, cycle-model, or conclusion number is wrong. Every cell of both DSE tables (14 + 9 rows), both Pareto sets and all ★ placements, all 9 cycle-model formulas against all 3 simulated frames per config, and all listed prose numbers reproduce from raw data (the only numeric deviations are two 0.1 µm² rounding-convention differences in §3.5 parenthetical increments, plus one decimal tie-rounding display in the lab2_1 table). Fixes are minor wording/rounding edits only.

## Mismatches (all found)

| # | Severity | Location | Expected (recomputed) | Found in report | Note |
|---|---|---|---|---|---|
| 1 | **LOW (numeric, 0.1 µm²)** | §3.5 prose, P_OC scaling sentence | P_OC1→P_OC2 = 16009.644 − 14198.258 = **1811.386 → 1,811.4**; P_OC2→P_OC3 = 18146.982 − 16009.644 = **2137.338 → 2,137.3** (1 dp) | `P_OC1→2 多 1,811.3，P_OC2→3 多 2,137.4` | Report equals the difference of the already-rounded table displays (16,009.6 − 14,198.3 = 1,811.3; 18,147.0 − 16,009.6 = 2,137.4). Raw-refreshed note `lab22_dse_analysis.md` §5(a) gives +1811.386 / +2137.338. Table values and Δ% are unaffected. |
| 2 | **LOW (text vs evidence)** | §4.3 bullet "给定文件哈希" (and loosely §1) | Workspace contains 22 non-doc given files + 112 test_progs + lab2_2 14 given (=137 given, 0 `golden_result`); node contains 417/417 given including **280/280 golden_result** | `lab2_1 的 22 个非文档给定文件…、112 个 test_progs 和 280 个 golden_result 文件，以及 lab2_2 的 14 个给定文件，在工作区与节点均与原始包 SHA-256 一致` | The 280 `golden_result` files exist and were verified on the node only (workspace intentionally omits `golden_result`, 0 present). Counts 22/112/280/14 themselves are correct. Suggested wording: split "22+112 in workspace and node" from "280 golden_result on node". |
| 3 | **LOW/INFO (rounding tie)** | §2.5 table, `pipe-nohaz` area | raw `150444.15`; decimal half-up / half-even to 1 dp = **150,444.2** | `150,444.1` | Python binary-float formatting `f"{150444.15:.1f}"` gives 150,444.1 (float is 150444.14999…). Cosmetic tie at the rounding boundary; Δ% (−0.03%) computed from raw value is correct. All other 22 area cells match decimal rounding. |
| 4 | **LOW (text vs RTL)** | §2.5 table, `serial` microarchitecture note | Serial rewrites `pipeline.v`; instantiates `id_stage`, `ex_stage`, `mem_stage`, `icache`, `cachemem` (with regfile); `wb_stage.v` (and `if_stage.v`) are present but **uninstantiated** (design_note + `configs/lab2_1/serial/pipeline.v`) | `复用 id/ex/mem/wb/icache/regfile` | Non-numeric; "wb" reuse is implemented inside `pipeline.v` (S_WB), not via `wb_stage`. |

No other numeric mismatch was found. NOTEs / observations (not defects in report numbers):

- **N1 (historical, unverifiable):** §2.3 first-pass `39 过 17 挂`, progression `39→40→47→48→56`, debug values (simplew word at 0xb4 = value read at PC 0x7c; 13-matrix 168≠42; strcpyw 0xc020 and STORE 0x7fc8), and §3.3 "第一次提交就过了全量 10/10" have no archived logs in the workspace. Internally consistent: 39+17=56; increments +1+7+1+8=+17. Program images corroborate the PC/instruction claims: objsort@0x148 = `0x683a8001` (op 0x1a, Ra=1, Rb=26, fn2=1), 13-matrix@0x440 = `0x4d090408` (op 0x13 INTM, fn 0x20 MULQ, Ra=8, Rb=9, Rc=8), strcpyw@0x500 = `0xa46fffd8` (op 0x29 LDQ, Ra=3, Rb=15, disp 0xffd8 = −40); objsort golden `PC=0x148, REG[1]=0x14c` corroborated by `report/notes/isa_table.md`.
- **N2 (notes inconsistency, report is right):** `report/notes/lab21_case_cpi_analysis.md` lines 30/103/162/181/295 still call the I-cache "32 行 × 8 B (`ICACHE_IDX_BITS=5`)". The report's "128 行×8 B 直接映射（cachemem128x64）" matches the instantiated RTL: `lab2/lab2_1/verilog/cachemem.v` declares `data/tags[127:0]` with `[6:0]` index, `icache.v` uses `current_index[6:0]` / `current_tag[21:0]` from `addr[31:3]` (7-bit index = 128 lines), and `dse_pipe-fwd/area.rpt` shows `cachemem_0 cachemem128x64 102071.713`; the `ICACHE_IDX_BITS 5` macro in given `icache.v` is stale/unused. Note is wrong, report is right.
- **N3 (wording precision):** §3.5 "P_K≥3 后串行累加链已经顶到 10 ns 的边" — true for the P_OC=3 series (2.273 → 0.521 → 0.002 → 0.000/0.000); `P_OC2_TK2` (P_K=2) is also near-zero at 0.005 ns. All quoted slacks are correct.
- **N4 (coverage note):** OVL table note "反压时 CALC 冻结等待空闲 bank" is RTL-true (`calc_bank_busy`/`full` gate), but the freeze path is not exercised by public C01–C10 (all stalled frames still finish in 303 cycles; `audit_variants.md` V2).
- **N5 (wording precision):** `pipe-combo` "取消 load-use 气泡" = general (non-branch) load-use interlock removed; a branch-only `load_use_stall` is retained per `configs/lab2_1/pipe-combo/design_note.md`.
- **N6 (classification):** §4.3 "4 项流程/记录类 MINOR" — lab2_2 audit has 4 MINOR (F1–F4) and 6 NOTE (F5–F10), correct counts; F2 (unpacked-array `@*` sensitivity) is an RTL portability caveat rather than strictly process/record.
- **N7 (notes, not report):** `report/notes/git_inventory.md` still lists the older zip size/entry count (3,197,746 B / 394 entries) whereas the current `submission/Lab2_Report_team12.zip` is 4,150,124 B / 399 entries; the report itself cites no zip size/count. `manifest.json` pending = `[]`; report §4.1 "本次为 0 项" is correct.

---

## 1. DSE Table lab2_1 (14 configs) — all cells PASS

Recomputed from `results/lab2_1/dse_<cfg>/summary.json`; baseline `pipe-fwd` area 150491.32 µm², CPI 3.160133088038037. Cross-checked: each `area.rpt` top line (`cell count`, `cell area`) equals summary; `timing.rpt` MET for all 14; each `sim_<cfg>/summary.json` has 56 cases, all passed, `eligible_for_comparison=true`, same `rtl_fingerprint`/`validation_fingerprint`, and `simulation_summary_sha256` equals sha256 of the sim summary; recomputed 56-case mean equals `mean_cpi` for all 14. Table cells matched HTML and PDF cell-by-cell (zero diffs under Python formatting convention).

| Config | Area raw → report | Cells | Slack ns | Timing | CPI raw → report | Area Δ% | CPI Δ% | Pareto (recomputed) | Match |
|---|---:|---:|---:|:---:|---:|---:|---:|:---:|:---:|
| pipe-combo | 148249.758 → 148,249.8 | 32996 | 12.356 | MET | 2.824731775 → 2.824732 | -1.49 | -10.61 | ★ | PASS |
| pipe-earlyld | 150775.779 → 150,775.8 | 34406 | 18.039 | MET | 2.966699148 → 2.966699 | 0.19 | -6.12 | — | PASS |
| pipe-bid | 150440.969 → 150,441.0 | 34239 | 11.773 | MET | 3.056454164 → 3.056454 | -0.03 | -3.28 | — | PASS |
| pipe-nohaz | 150444.15 → 150,444.1 (tie; see #3) | 34254 | 18.916 | MET | 3.097329666 → 3.097330 | -0.03 | -1.99 | — | PASS |
| pipe-alusub | 147743.906 → 147,743.9 | 32774 | 19.194 | MET | 3.160133088 → 3.160133 | -1.83 | 0.00 | ★ | PASS |
| pipe-fwd | 150491.32 → 150,491.3 | 34294 | 18.944 | MET | 3.160133088 → 3.160133 | 0.00 | 0.00 | — | PASS |
| iter-mul32 | 149609.926 → 149,609.9 | 33493 | 19.331 | MET | 3.254401350 → 3.254401 | -0.59 | 2.98 | — | PASS |
| iter-mul16 | 146476.044 → 146,476.0 | 32663 | 19.361 | MET | 3.347305581 → 3.347306 | -2.67 | 5.92 | ★ | PASS |
| pipe-nofwd | 148890.615 → 148,890.6 | 33604 | 19.931 | MET | 3.545850784 → 3.545851 | -1.06 | 12.21 | — | PASS |
| iter-mul8 | 144848.474 → 144,848.5 | 32208 | 19.354 | MET | 3.630777736 → 3.630778 | -3.75 | 14.89 | ★ | PASS |
| iter-mul4 | 143467.196 → 143,467.2 | 31775 | 19.356 | MET | 4.228927324 → 4.228927 | -4.67 | 33.82 | ★ | PASS |
| serial | 145943.806 → 145,943.8 | 32544 | 17.571 | MET | 4.996969954 → 4.996970 | -3.02 | 58.13 | — | PASS |
| iter-mul2 | 142421.001 → 142,421.0 | 31479 | 19.336 | MET | 5.425226501 → 5.425227 | -5.36 | 71.68 | ★ | PASS |
| iter-mul1 | 141910.848 → 141,910.8 | 31388 | 19.352 | MET | 7.817824854 → 7.817825 | -5.70 | 147.39 | ★ | PASS |

- Recomputed Pareto set (area & CPI minimized, all 14 eligible + timing met): **{pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1}** (7). Report prose list and 7 ★ match exactly; dominated: pipe-fwd ← alusub/bid/nohaz/combo; bid ← combo; nohaz ← bid/combo; earlyld ← combo; nofwd ← iter-mul16/alusub/combo; iter-mul32 ← alusub/combo; serial ← iter-mul4/iter-mul8.
- Exact raw Δ% (4 dp) for the decimal-strict rows: combo −1.4895/−10.6135; earlyld +0.1890/−6.1211; bid −0.0335/−3.2808; nohaz −0.0313/−1.9874; alusub −1.8256/0.0000; mul32 −0.5857/+2.9830; mul16 −2.6681/+5.9229; nofwd −1.0637/+12.2057; mul8 −3.7496/+14.8932; mul4 −4.6675/+33.8212; serial −3.0218/+58.1253; mul2 −5.3626/+71.6772; mul1 −5.7016/+147.3891 — all round to the reported 2-dp values.
- Table descriptions: `MUL_CYCLES = 64/MUL_BITS` in `configs/lab2_1/iter-mul*/ex_stage.v`; MULQ EX occupancy = `MUL_CYCLES + 2` cycles (issue latch + M accumulate + completion) → 4/6/10/18/34/66 cycles for MUL_BITS 32/16/8/4/2/1, matching "MULQ 占 N 拍" and prose "64/MUL_BITS+2 拍". Empirically 13-matrix Δcycles per dynamic mulq ≈ 3.0 (B=32) … 64.3 (B=1), i.e. extra stalls ≈ 64/B+1, consistent. `pipe-alusub` 56/56 cases have cycles+instructions identical to baseline. `pipe-earlyld` 5→4 MEM cycles, `pipe-nohaz` `load_use_stall=0`, `pipe-bid` 2→1 taken penalty, `pipe-combo` four-way, `pipe-nofwd` hazard stalls / no forwarding, `serial` FSM all match design notes/RTL.

## 2. DSE Table lab2_2 (9 configs) — all cells PASS

Cycles parsed from `[FRAME]` lines of `results/lab2_2/sim_<cfg>/sim.log` for C09 f1 / C10 f1 / C10 f2 (also equal to `dse_<cfg>/frame_cycles.txt`); baseline P_OC1 area 14198.258 µm², avg 1710.0. `area.rpt` top rows equal summary for 9/9; `timing.rpt` MET for 9/9; each `sim.log` has 10 `[PASS]`, 0 `[FAIL]`, `ALL TEST CASES PASSED (10/10)`; `clock_period_ns=10.0`, `status=ok`.

| Config | Area raw → report | Cells | Slack | C09 f1 / C10 f1 / C10 f2 → Avg | Area Δ% | Cycle Δ% | Pareto (recomputed) | Match |
|---|---:|---:|---:|---|---:|---:|:---:|:---:|
| P_OC3_TK9 | 95090.133 → 95,090.1 | 37150 | 0.000 | 150/150/150 → 150.0 | 569.73 | -91.23 | ★ | PASS |
| P_OC3_TK5 | 58228.074 → 58,228.1 | 21674 | 0.000 | 210/210/210 → 210.0 | 310.11 | -87.72 | ★ | PASS |
| P_OC3_TK3 | 39591.946 → 39,591.9 | 13788 | 0.002 | 270/270/270 → 270.0 | 178.85 | -84.21 | ★ | PASS |
| P_OC3_TK2_OVL | 33151.36 → 33,151.4 | 11000 | 0.023 | 303/303/303 → 303.0 | 133.49 | -82.28 | ★ | PASS |
| P_OC3_TK2 | 30123.36 → 30,123.4 | 9827 | 0.521 | 390/390/390 → 390.0 | 112.16 | -77.19 | ★ | PASS |
| P_OC3 | 18146.982 → 18,147.0 | 5488 | 2.273 | 630/630/630 → 630.0 | 27.81 | -63.16 | ★ | PASS |
| P_OC2_TK2 | 25149.483 → 25,149.5 | 7995 | 0.005 | 690/690/690 → 690.0 | 77.13 | -59.65 | — | PASS |
| P_OC2 | 16009.644 → 16,009.6 | 4610 | 2.441 | 1170/1170/1170 → 1170.0 | 12.76 | -31.58 | ★ | PASS |
| P_OC1 | 14198.258 → 14,198.3 | 3896 | 2.467 | 1710/1710/1710 → 1710.0 | 0.00 | 0.00 | ★ | PASS |

- Recomputed Pareto set: **{P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1}** (8). `P_OC2_TK2` is dominated by `P_OC3` (18146.982 < 25149.483 and 630 < 690) → no ★, correctly. Report list matches exact set/order.
- Raw Δ%: TK9 +569.7310/−91.2281; TK5 +310.1072/−87.7193; TK3 +178.8507/−84.2105; OVL +133.4889/−82.2807; TK2 +112.1624/−77.1930; P_OC3 +27.8113/−63.1579; P_OC2_TK2 +77.1308/−59.6491; P_OC2 +12.7578/−31.5789 — all match.
- Table multiplier/per-step claims: P_OC×P_K = 27/15/9/6/6/3/4/2/1 for TK9/TK5/TK3/TK2/OVL/P_OC3/P_OC2_TK2/P_OC2/P_OC1 — all match RTL defaults (`configs/lab2_2/*/conv_accel.v`) and report. TK5 tail step tbase=5 covers t=5..9 → 4 valid + 1 masked (t=9 ≥ NTAPS=9) ✓; TK9 one step ✓; TK3 3 steps ✓; `t=ky·K_W+kx` step P_K (`tj/K_W`, `tj%K_W`) ✓; P_OC1 90 output groups = 30 spatial × 3 channels ✓.

## 3. Cycle model, backpressure, OVL

- Formula text: each spatial position has G=⌈OUT_C/P_OC⌉ groups; CALC per group = IN_C·⌈K_H·K_W/P_K⌉; EMIT = active channels of group (out_ready=1). RTL confirms (`S_CALC` counts `ic` and tap tiles with `tbase+P_K >= NTAPS`; `active_c=min(P_OC, OUT_C-oc_base)`).
- All 9 formulas evaluate correctly and equal all 3 simulated frames (C09 f1, C10 f1, C10 f2) for every config: 1710 / 1170 / 630 / 390 / 270 / 210 / 150 / 690 / 303 (0 delta everywhere). Report's 9 equations and values match exactly.
- OVL exception statement is accurate: OVL `30×10+3 = 303`; its C03/C06/C07 logs are 303/303/303 (both frames), i.e. 0 inflation (EMIT hidden in CALC; no freeze). RTL has the freeze (`calc_active && !calc_bank_busy`), not exercised by public TB (N4).
- C03/C06/C07 frame-1 values from `sim.log` (all non-OVL have longer frames than ideal → "在多数配置下停顿更多、周期更长" true for 8/9 configs; only OVL equals ideal, which the report explicitly excepts):

| Config | C03/C06/C07 f1 | Ideal (C09/C10) | Excess | Longer? |
|---|---:|---:|---:|:---:|
| P_OC1 | 1973 | 1710 | +263 | yes |
| P_OC2 | 1324 | 1170 | +154 | yes |
| P_OC3 | 666 | 630 | +36 | yes |
| P_OC3_TK2 | 415 | 390 | +25 | yes |
| P_OC3_TK3 | 336 | 270 | +66 | yes |
| P_OC3_TK5 | 264 | 210 | +54 | yes |
| P_OC3_TK9 | 171 | 150 | +21 | yes |
| P_OC2_TK2 | 703 | 690 | +13 | yes |
| P_OC3_TK2_OVL | 303 | 303 | 0 | no (stated exception) |

Frames C07 f2 (no backpressure) equal ideal for all configs; C03/C06 both frames backpressured match the table above. OVL all frames = 303.

## 4. Prose numbers checklist (§1–§4)

| Claim (section) | Report | Recomputed / source | Status |
|---|---|---|---|
| mean CPI (§2.4, §4.3) | 3.160133088 | 56-case mean = 3.160133088038037 (equals summary; per-case CPI = cycles/instr) | PASS |
| VCS digit-exact mean | 3.160133088038037 | VCS summary identical; 56/56 cases cycles/instr/CPI equal; same fingerprints | PASS |
| Total instructions (§2.4) | 169,659 | Σ instructions = 169,659 | PASS |
| Total cycles (notes; not in report) | 509,943 | Σ cycles = 509,943 (509943/169659 = 3.005694) | PASS |
| Illegal-terminated cases (§2.4) | 4 | terminal_status=3 for badnewarr, badsub, bubble, char_at_test; 52 HALT | PASS |
| 00-halt/halt (§2.4) | 1 HALT, CPI 10 | cycles 10, instr 1, CPI 10 each | PASS |
| Top-10 CPI share (§2.4) | ~1/3 | 34.27% of mean CPI | PASS |
| 03-mult-add-parallel (§2.4) | 40,115 / ~30,078 fetch | 40,115 cycles, 10,028 instr; 6×(⌈10028/2⌉−1)=30,078 (exact straight-line model) | PASS |
| 04-branch bne (§2.4) | 500 bne | 500 `bne` in `04-branch.s`; 502 instr, 2011 cycles | PASS |
| iter-mul4 ΔCPI vs mulq-share ρ (§2.4) | 0.997 | +0.997 (cpi_analysis.py, workspace test_progs) | PASS |
| I-cache geometry (§2.2/§2.4) | 128 lines × 8 B, ~6 cyc/miss | `cachemem128x64` 128×64b + 7-bit index RTL; 9 straight-line cases satisfy cycles = I+9+6(⌈I/2⌉−1) exactly (e.g. 10028+9+30078=40115) | PASS (see N2 note) |
| load/store MEM cycles (§2.2/§2.4) | load 5, store 1 | mem FSM + 12-copy VCD (mem_stall 51–55) + design note | PASS |
| pipe-combo (§2.5) | 148,249.8 / 2.824732 / −10.61% | 148249.758 / 2.824731775 / −10.61% (min CPI of 14) | PASS |
| iter-mul1 (§2.5) | 141,910.8 / ~7.82 / −5.70% / +147.39% | 141910.848 (min area) / 7.817825 / −5.70% / +147.39% | PASS |
| iter-mul32 (§2.5) | ~3.25 | 3.254401 | PASS |
| serial (§2.5) | 145,943.8 / 4.9970 | 145943.806 / 4.996969954; > area of iter-mul1/2/4/8; dominated by iter-mul8/mul4 | PASS |
| pipe-nohaz/pipe-bid drop (§2.5) | ~2.0% / ~3.3% | −1.99% / −3.28% | PASS |
| pipe-combo dominates earlyld/bid/nohaz (§2.5) | yes; alusub stays on frontier | 148249.758 < 150775.779/150440.969/150444.15 and CPI lower; alusub 147743.906 < combo area → separate ★ | PASS |
| Storage share (§2.5) | ~82% | `dse_pipe-fwd/area.rpt`: (cachemem 102071.713 + regfile 21475.163)/150491.320 = 82.10% (id_stage+cachemem 82.21%) | PASS |
| MULQ model (§2.5) | 64/MUL_BITS iterations; MULQ EX occupancy 64/MUL_BITS+2 | RTL: `MUL_CYCLES=64/MUL_BITS`, EX cycles = MUL_CYCLES+2 (4/6/10/18/34/66) | PASS |
| P_OC area scaling (§3.5) | ~1974 per step (P_K=1) | avg (18146.982−14198.258)/2 = 1974.362 | PASS (approx) |
| P_OC1→2 step (§3.5) | 1,811.3 | raw 1811.386 → **1,811.4** | **MISMATCH #1 (LOW)** |
| P_OC2→3 step (§3.5) | 2,137.4 | raw 2137.338 → **2,137.3** | **MISMATCH #1 (LOW)** |
| P_OC P_K=2 step (§3.5) | ~4,973.9 | 30123.360 − 25149.483 = 4973.877 → 4,973.9 | PASS |
| P_OC cycles (§3.5) | 1710→1170→630 | equal sim logs | PASS |
| P_K cycles (§3.5) | 390→270/210/150 | equal sim logs | PASS |
| Slacks (§3.5) | 2.273 / 0.521 / 0.002 / 0.000 / 0.023 / 0.005 | P_OC3 2.273, TK2 0.521, TK3 0.002, TK5 0.000, TK9 0.000, OVL 0.023, P_OC2_TK2 0.005 (timing.rpt MET; 0 ps for TK5/TK9) | PASS |
| OVL gain (§3.5) | 390→303 (−22.3%), area +10% | −22.3077%, +10.052% | PASS |
| OVL area (§3.5) | 33,151.4 | 33151.360 | PASS |
| TK9 fastest (§3.5) | 150 cycles, +569.73%, 95,090.1 | 150.0, +569.73%, 95090.133 | PASS |
| P_OC1 min area (§3.5) | 14,198.3 | 14198.258 | PASS |
| P_OC3_TK9/P_OC3_TK2 etc. table cells | see §2 | all match | PASS |
| "27 乘法器/拍" (TK9) | 27 | P_OC 3 × P_K 9 = 27 | PASS |
| "15/9/6/4/3/2/1 乘法器/拍" | — | 15 (TK5), 9 (TK3), 6 (TK2/OVL), 4 (P_OC2_TK2), 3 (P_OC3), 2 (P_OC2), 1 (P_OC1) | PASS |
| "4 个有效抽头 + 1 个越界" (TK5) | 4 valid + 1 masked | tbase=5 → t=5..8 valid, t=9 ≥ NTAPS=9 masked | PASS |
| "60 B + 54 B" (§3.2) | xmem 60 B, wmem 54 B | 5·6·2 = 60; 3·3·3·2 = 54; signed 8-bit reg arrays in RTL | PASS |
| "P_OC / P_K×P_OC" weight reads/multipliers (§3.2) | — | RTL `w_val[0:P_OC-1]` / `w_val[0:P_K*P_OC-1]`, `prod_c` 8×8 signed → 16-bit, 32-bit signed accumulators | PASS |
| 20 programs × 3 variants + 30 × 9 = 330 (§4.3) | 330 | difftest1 JSON: 20 programs, 3 variants, 60 matched, 0 mismatched; difftest2 JSON: 30 programs, 9 variants, 270 matched, 0 mismatched; 60+270=330 | PASS |
| "共 270 组对比" (§2.3) | 270 | difftest2: 30×9=270 (20 reused + 8 new mixed + 2 new mul); consistent with §4.3 and preceding sentence | PASS |
| 2220 random params / 120 protocol frames / 40 reset aborts (§3.3) | 2220 / 120 / 40 | `results/lab2_2/audit_report.md` L106–107 (5 geometries × P_OC 1–4 = 120 frames + 40 aborts), L183 | PASS |
| lab2_2 audit 0 BLOCKER/0 MAJOR, 4 MINOR, 6 NOTE (§4.3) | 0/0/4/6 | audit_report: BLOCKER 0, MAJOR 0, MINOR 4 (F1–F4), NOTE 6 (F5–F10) | PASS (N6) |
| lab2_1 audit 0 BLOCKER/0 MAJOR, 1 MINOR, NOTEs (§2.4) | 0/0/1 MINOR | audit_report: F-01 MINOR (post-HALT/illegal in-flight inst not frozen), 7 NOTEs incl. F-03 store completion timing, F-04 wb_hold redundancy | PASS |
| Variant audit 6 PASS-with-tests + 3 PASS-with-notes, 0 SUSPECT (§2.4) | 6/3/0 | `audit_variants.md` verdict counts | PASS |
| Given file counts (§4.3) | 22 / 112 / 280 / 14 | 22 non-doc given + 112 test_progs in workspace and node; 280 golden_result verified on node only (0 in workspace); lab2_2 14/14 both | **MISMATCH #2 (LOW)** |
| Cleanroom lab2_1 (§1/§2.4/§4.3) | 56/56, cases.csv byte-identical | `cleanroom_repro/summary.json` 56/56, mean 3.160133088038037, same rtl fp; cleanroom `cases.csv` sha256 = `sim_pipe-fwd/cases.csv` sha256 `dc2df03f…` | PASS |
| Cleanroom lab2_2 / VCS (§1/§2.4/§3.3/§3.4/§4.3) | 10/10, 1710/1710/1710 | cleanroom `sim.log` 10 PASS + frames 1710/1710/1710; VCS `sim.log` 10 PASS + 1710/1710/1710 | PASS |
| Conditions (§2.5/§3.5) | 30 ns / 10 ns, typical 1.2 V 25 °C, medium, 2 CPU, core_area | run_manifest conditions (lab2_1 30 ns, lab2_2 10 ns, max_cpus 2, medium, typical 1.2 V 25 C); mapped_top core_area/conv_accel | PASS |
| Repo commands (§4.2) | ssh port/host, make xrun, Mean CPI print, make dse SIM_SUMMARY/DSE_ARGS, +case=, 8 GB | `lab2/lab2_1/run/run_tests.py` prints `ALL TEST CASES PASSED (56/56)` then `Mean CPI (56 equally weighted cases): 3.160133088`; Makefiles/dse.py accept `SIM_SUMMARY`, `DSE_ARGS`, `--name`, `--sim-summary` (which checks rtl/testing fingerprints) | PASS |
| §4.1 packaging | configs 9 .v each; manifest minimal; PENDING 0 | zip: all 14 lab2_1 configs have 9 .v under `rtl/`; lab2_2 configs contain listed files; `manifest.json` pending `[]`; no PENDING file | PASS |
| §3.3/§3.5 9-config sweep list | 5+2+1+1 | P_OC3 P_K=1/2/3/5/9 (5) + P_OC2 P_K=1/2 (2) + P_OC1 (1) + OVL (1) = 9 | PASS |

## 5. §3.2 dataflow bullet and §3.1/§3.2 RTL claims

- Storage bullet: `xmem` = `IN_H·IN_W·IN_C` signed 8-bit regs (60 B default), `wmem` = `OUT_C·K_H·K_W·IN_C` signed 8-bit regs (54 B default), written via `load_sel`/`load_addr` with `load_addr < NUM_W/NUM_X` guard, not cleared on reset or frame start — confirmed in `configs/lab2_2/P_OC1/conv_accel.v` and TK/OVL variants.
- FSM/parallelism bullet: IDLE/CALC/EMIT; CALC does P_OC channels/cycle with shared input read + P_OC weight reads + P_OC signed 32-bit accumulators; TK variants add P_K flattened taps `t = ky·K_W+kx` stepped by P_K with constant `/K_W`, `%K_W`, out-of-range tap/channel masked to 0, producing P_K×P_OC 8×8 signed multipliers per cycle (27/15/9/6/4/3/2/1 as applicable) — confirmed in RTL.
- Output bullet: `active_c = min(P_OC, OUT_C−oc_base)` mask; EMIT holds `out_valid`/`out_data` when `out_ready=0`; final handshake lowers `busy`, raises one-cycle `done` — confirmed in RTL and VCD (done high for exactly 1 cycle).
- Parameterization bullet: original 8 functional parameters and all ports retained; base adds `P_OC` (default 1); TK variants add `P_K`; OVL adds second bank A/B + `full` flags using `calc_active`/`emit_busy`/`full` (no 3-state enum), CALC freezes when target bank `full=1` — confirmed by grep/RTL review of `P_OC3_TK2_OVL/conv_accel.v`.
- Dataflow bullet: output-stationary; xmem/wmem on-chip register arrays kept for the frame; per cycle one shared input value `x_val` reused across P_OC multipliers, weights read P_OC (TK: P_K×P_OC) ways; CALC/EMIT serial in baseline, overlapped with two banks in OVL — confirmed in RTL (`P_OC1` single `x_val_c`, `w_val[0:P_OC-1]`; TK `x_val[0:P_K-1]`, `w_val[0:P_K*P_OC-1]`; OVL accA/accB).
- §3.1: cross-correlation formula index order `X[oy·STRIDE+ky−PAD][ox·STRIDE+kx−PAD][ic]·W[oc][ky][kx][ic]`, out-of-range input = 0, 8-bit signed in/weights, exact 32-bit signed accumulator, no bias/truncation/saturation, integer-division OUT_H/OUT_W, 5 public geometries (C01 2×3×1 K1×2 PAD0; C02 2×2×8 K2×2 PAD0; C03 default 5×6×2 K3×3 PAD1; C04 4×6×3 K2×3 STRIDE2 PAD1; C05 3×4×2 K2×2 PAD0 → IN_C ∈ {1,2,3,8}, non-square kernels, STRIDE=2, PAD 0/1) — all confirmed against RTL and `conv_accel_tb.sv`. Frame switch without reset keeps xmem/wmem (start does not clear arrays; accumulators cleared per group/start) — confirmed.

## 6. Waveform figure captions (VCD re-read)

- 图 3-1 (lab22_C03.vcd, P_OC=1): window cycles 1945–2004 ✓; footer/frame length 1973 cycles; in-window stall groups 1948–1950 (`out_data=0x34E`=846) and 1970–1972 (`out_data=0x3AC`=940), both `out_valid=1, out_ready=0` ✓; final handshake edge 1973, at that edge busy 1→0 and done 0→1 (done high only cycle 1974) ✓.
- 图 3-2 (lab21_05-loop.vcd): window 21–60 ✓; `redirect=1` at 23,27,31,…,59 (every 4 cycles) ✓; at each c+1 `if_id_valid_inst=0`, `id_ex_valid_inst=0`, `if_stage_pc=0x4`; PC sequence 0x10 (at c) → 0x4 → 0x8 → 0xc → 0x10 ✓; consistent with documented 2-cycle EX-resolved taken penalty (254 taken × 2 = 508 cycles in notes; 05-loop 1035 cycles/512 instr).
- 图 3-3 (lab21_12-copy.vcd): window 47–56 ✓; cycle 50 `dmem_command=BUS_STORE`, `proc2mem_addr=0x1008`, data 0xa, `mem_stall_w=1`; tag 1/data 0x555 at cycle 50 ✓; cycle 51 BUS_LOAD 0x1008, response 1; cycle 52 `mem2proc_response=2`; `mem_stall_w=1` cycles 50–55 (caption emphasizes 52–55) with IF/ID → EX → MEM/WB bubble; cycle 56 `mem2proc_tag=2`, `mem2proc_data=0xa`, stall 0, commit data 0xa ✓.

## 7. Artifact / PDF checks

- HTML sha256 and PDF sha256 match the expected values; PDF is 12 pages; all 14+9 table rows' numeric tokens and all 9 cycle equations appear in the extracted PDF text; key prose tokens (including `1,811.3`, `2,137.4`, `330 组`, `270 组`, `27 乘法器/拍`, `4 个有效抽头`, `MUL_CYCLES`, `60 B + 54 B`, `150,444.1`) present in both HTML and PDF. `509,943` is not printed in the report (it appears only in notes); its raw value is confirmed.
- `submission/Lab2_Report_team12.zip` internal PDF sha256 = report PDF sha256; `manifest.json` `pending=[]`; all lab2_1 config `rtl/` dirs in the zip have 9 `.v` files; lab2_2 config dirs have the listed files.

## Verdict recap

- Table cells: 14×9 lab2_1 + 9×13 lab2_2 checked — **0 numeric mismatches** (one decimal tie display in pipe-nohaz area, #3).
- Pareto sets/stars: lab2_1 7/7, lab2_2 8/8 — **exact match**.
- Cycle model: 9/9 formulas × 3 frames — **exact match**; backpressure/OVL statements supported.
- Prose numbers: all listed items PASS except the two 0.1 µm² step increments (#1) and the workspace/node wording for 280 golden_result (#2); historical §2.3/§3.3 items remain unverifiable (N1).
- Overall: **PASS WITH FIXES** (minor wording/rounding fixes only).
