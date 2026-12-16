# Wave-5 Final Independent Numeric Recompute — Lab 2 Report (Team 12)

- Date: 2026-12-16 (wave 5, final numeric verification)
- Artifacts verified (hashes match the task-supplied finals exactly; read-only):
  - `report/lab2_report.html` — sha256 `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f`
  - `report/Lab2_Report_team12.pdf` — sha256 `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c`, **12 pages** (PyMuPDF page count)
- Raw sources of truth: `results/lab2_1/dse_*/summary.json` + `area.rpt` + `timing.rpt` (14), `results/lab2_1/sim_*/summary.json` + `cases.csv` (14 + VCS + cleanroom), `results/lab2_2/dse_*/summary.json` + `area.rpt` + `timing.rpt` + `frame_cycles.txt` (9), `results/lab2_2/sim_*/sim.log` (9), `results/lab2_2/vcs_check/sim.log`, `results/lab2_2/cleanroom_repro/sim.log`, `results/lab2_1/difftest/difftest_summary.txt`, `results/verify/difftest2_summary.md`, `results/lab2_2/{audit_report,audit_variants}.md`, `results/lab2_1/audit_report.md`, `results/verify/given_files_integrity.md`, original package at `C:/Users/DELL/Downloads/lab2/lab2`, `configs/lab2_{1,2}/*` RTL, `submission/Lab2_Report_team12/` (manifest/configs), `report/assets/*.png`.
- Only this file was written. No git commands were run. No other workspace file was modified.

## Verdict

**PASS — 0 mismatches.**

Every numeric table cell (23 rows × all numeric columns), both recomputed Pareto sets and all ★ placements, all 9 cycle formulas and their arithmetic, the backpressure claim, the §2.5/§3.5 metric definitions, all task-listed prose numbers, config-name coverage, and every HTML block/table row in the PDF reproduce exactly from the raw data. No expected-vs-found deviation was found. Non-blocking notes (rounding tie, one C07-frame wording nuance, model-derived attribution) are listed at the end; none changes any correct value.

---

## 1. lab2_1 DSE table (14 rows) — all cells PASS

Baseline `pipe-fwd`: area `150491.32`, CPI `3.160133088038037`. Delta = `(value − baseline)/baseline × 100`, formatted 2 dp (negative sign kept, positive without `+`, baseline `0.00%`). Recomputed Pareto set (minimise area and mean CPI, both MET, 56/56 eligible): **{pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1}** (7) — matches all 7 ★ and the §2.5 prose list exactly.

| Config | Area raw → report (1 dp) | Cells (comma) | Slack ns | Timing | Mean CPI (6 dp) | Area Δ raw → report | CPI Δ raw → report | Pareto ★ (recomputed) | Match |
|---|---:|---:|---:|:---:|---:|---:|---:|:---:|:---:|
| pipe-combo | 148249.758 → 148,249.8 | 32,996 | 12.356 | MET | 2.824732 | -1.4895% → -1.49% | -10.6135% → -10.61% | ★ | PASS |
| pipe-earlyld | 150775.779 → 150,775.8 | 34,406 | 18.039 | MET | 2.966699 | +0.1890% → 0.19% | -6.1211% → -6.12% | — | PASS |
| pipe-bid | 150440.969 → 150,441.0 | 34,239 | 11.773 | MET | 3.056454 | -0.0335% → -0.03% | -3.2808% → -3.28% | — | PASS |
| pipe-nohaz | 150444.150 → 150,444.1 (see N1) | 34,254 | 18.916 | MET | 3.097330 | -0.0313% → -0.03% | -1.9874% → -1.99% | — | PASS |
| pipe-alusub | 147743.906 → 147,743.9 | 32,774 | 19.194 | MET | 3.160133 | -1.8256% → -1.83% | +0.0000% → 0.00% | ★ | PASS |
| pipe-fwd | 150491.320 → 150,491.3 | 34,294 | 18.944 | MET | 3.160133 | +0.0000% → 0.00% | +0.0000% → 0.00% | — | PASS |
| iter-mul32 | 149609.926 → 149,609.9 | 33,493 | 19.331 | MET | 3.254401 | -0.5857% → -0.59% | +2.9830% → 2.98% | — | PASS |
| iter-mul16 | 146476.044 → 146,476.0 | 32,663 | 19.361 | MET | 3.347306 | -2.6681% → -2.67% | +5.9229% → 5.92% | ★ | PASS |
| pipe-nofwd | 148890.615 → 148,890.6 | 33,604 | 19.931 | MET | 3.545851 | -1.0637% → -1.06% | +12.2057% → 12.21% | — | PASS |
| iter-mul8 | 144848.474 → 144,848.5 | 32,208 | 19.354 | MET | 3.630778 | -3.7496% → -3.75% | +14.8932% → 14.89% | ★ | PASS |
| iter-mul4 | 143467.196 → 143,467.2 | 31,775 | 19.356 | MET | 4.228927 | -4.6675% → -4.67% | +33.8212% → 33.82% | ★ | PASS |
| serial | 145943.806 → 145,943.8 | 32,544 | 17.571 | MET | 4.996970 | -3.0218% → -3.02% | +58.1253% → 58.13% | — | PASS |
| iter-mul2 | 142421.001 → 142,421.0 | 31,479 | 19.336 | MET | 5.425227 | -5.3626% → -5.36% | +71.6772% → 71.68% | ★ | PASS |
| iter-mul1 | 141910.848 → 141,910.8 | 31,388 | 19.352 | MET | 7.817825 | -5.7016% → -5.70% | +147.3891% → 147.39% | ★ | PASS |

Cross-checks for all 14: `area.rpt` top-module cell count/cell area equal `summary.json`; `timing.rpt` MET; `status=ok`, `eligible=true`, `functional_test=passed_56_of_56`, `clock_period_ns=30.0`; each `sim_<cfg>/summary.json` has 56/56 PASS, `mean_cpi` identical to DSE `mean_cpi` and to recomputed equal-weight mean of per-case CPI; every case `cpi == cycles/instructions`; `rtl_fingerprint` equal between sim and DSE summaries. Dominated points: pipe-fwd ← alusub/bid/nohaz/combo; bid/nohaz/earlyld ← combo; nofwd ← iter-mul16/alusub/combo; iter-mul32 ← alusub/combo; serial ← iter-mul4/iter-mul8. Description numbers: MUL_BITS 32/16/8/4/2/1 in RTL; MUL_CYCLES = 64/MUL_BITS = 2/4/8/16/32/64; MULQ in EX = MUL_CYCLES+2 = 4/6/10/18/34/66 cycles (table text 4/6/10/18/34/66 ✓); pipe-alusub 56-case cycles/instructions identical to baseline ✓; pipe-nohaz `load_use_stall = 1'b0` ✓; pipe-alusub RTL 65-bit addsub + 6-stage barrel shifter ✓.

## 2. lab2_2 DSE table (9 rows) — all cells PASS

Cycles parsed independently from `results/lab2_2/sim_<cfg>/sim.log` `[FRAME]` lines (C09 f1 / C10 f1 / C10 f2), equal to `dse_<cfg>/frame_cycles.txt` for all 9. Avg = sum of 3 / 3, 1 dp. Baseline `P_OC1`: area `14198.258`, avg `1710.0`. Recomputed Pareto set: **{P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1}** (8; `P_OC2_TK2` dominated by `P_OC3`: 25,149.5 > 18,147.0 and 690 > 630) — matches 8 ★ and the §3.5 prose list.

| Config | Area raw → report | Cells | Slack | Timing | C09 f1 / C10 f1 / C10 f2 → Avg | Area Δ raw → report | Cycle Δ raw → report | Pareto ★ | Match |
|---|---:|---:|---:|:---:|---|---:|---:|:---:|:---:|
| P_OC3_TK9 | 95090.133 → 95,090.1 | 37,150 | 0.000 | MET | 150/150/150 → 150.0 | +569.7310% → 569.73% | -91.2281% → -91.23% | ★ | PASS |
| P_OC3_TK5 | 58228.074 → 58,228.1 | 21,674 | 0.000 | MET | 210/210/210 → 210.0 | +310.1072% → 310.11% | -87.7193% → -87.72% | ★ | PASS |
| P_OC3_TK3 | 39591.946 → 39,591.9 | 13,788 | 0.002 | MET | 270/270/270 → 270.0 | +178.8507% → 178.85% | -84.2105% → -84.21% | ★ | PASS |
| P_OC3_TK2_OVL | 33151.360 → 33,151.4 | 11,000 | 0.023 | MET | 303/303/303 → 303.0 | +133.4889% → 133.49% | -82.2807% → -82.28% | ★ | PASS |
| P_OC3_TK2 | 30123.360 → 30,123.4 | 9,827 | 0.521 | MET | 390/390/390 → 390.0 | +112.1624% → 112.16% | -77.1930% → -77.19% | ★ | PASS |
| P_OC3 | 18146.982 → 18,147.0 | 5,488 | 2.273 | MET | 630/630/630 → 630.0 | +27.8113% → 27.81% | -63.1579% → -63.16% | ★ | PASS |
| P_OC2_TK2 | 25149.483 → 25,149.5 | 7,995 | 0.005 | MET | 690/690/690 → 690.0 | +77.1308% → 77.13% | -59.6491% → -59.65% | — | PASS |
| P_OC2 | 16009.644 → 16,009.6 | 4,610 | 2.441 | MET | 1170/1170/1170 → 1170.0 | +12.7578% → 12.76% | -31.5789% → -31.58% | ★ | PASS |
| P_OC1 | 14198.258 → 14,198.3 | 3,896 | 2.467 | MET | 1710/1710/1710 → 1710.0 | +0.0000% → 0.00% | +0.0000% → 0.00% | ★ | PASS |

Cross-checks for all 9: `area.rpt` top-module count/area equal summary; `timing.rpt` MET; `status=ok`, `timing_met=true`, `clock_period_ns=10.0`, identical `functional_params` {IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1}; each `sim.log` has 10 `[PASS]`, 0 `[FAIL]`, `ALL TEST CASES PASSED (10/10)`. Descriptions: P_OC/P_K defaults in RTL = (3,9)/(3,5)/(3,3)/(3,2)/(3,2)/(3,1)/(2,2)/(2,1)/(1,1) → multipliers P_K·P_OC = 27/15/9/6/6/4/3/2/1 (table text 27, 15, 9, 6, 4, 3, 2, 1 ✓); TK5 ⌈9/5⌉=2 steps with step 2 = 4 valid taps (t=5..8) + 1 OOB tap (t=9, masked) ✓; TK3 ⌈9/3⌉=3 steps ✓; TK9 1 step ✓; P_OC1 30×3=90 output groups ✓.

## 3. Cycle-model formulas (9) — arithmetic and measured equality PASS

Paragraph text in HTML has full config names + fullwidth colon (`P_OC1：...`, ..., `P_OC3_TK2_OVL：...`); PDF contains the same paragraph (verified by no-whitespace block equality, see §8). Model: 30 spatial positions (OUT_H=5, OUT_W=6); G=⌈OUT_C/P_OC⌉ groups; CALC = IN_C·⌈K_H·K_W/P_K⌉ = 2·⌈9/P_K⌉; EMIT = active channels.

| Formula (parsed from HTML) | Arithmetic eval | RHS | Measured C09f1/C10f1/C10f2 | Avg | Match |
|---|---:|---:|---|---:|---|
| P_OC1：30×3×(18+1)=1710 | 1710 | 1710 | 1710/1710/1710 | 1710.0 | PASS |
| P_OC2：30×(18+2)+30×(18+1)=1170 | 1170 | 1170 | 1170/1170/1170 | 1170.0 | PASS |
| P_OC3：30×(18+3)=630 | 630 | 630 | 630/630/630 | 630.0 | PASS |
| P_OC3_TK2：30×(10+3)=390 | 390 | 390 | 390/390/390 | 390.0 | PASS |
| P_OC3_TK3：30×(6+3)=270 | 270 | 270 | 270/270/270 | 270.0 | PASS |
| P_OC3_TK5：30×(4+3)=210 | 210 | 210 | 210/210/210 | 210.0 | PASS |
| P_OC3_TK9：30×(2+3)=150 | 150 | 150 | 150/150/150 | 150.0 | PASS |
| P_OC2_TK2：30×(10+2+10+1)=690 | 690 | 690 | 690/690/690 | 690.0 | PASS |
| P_OC3_TK2_OVL：30×10+3=303 | 303 | 303 | 303/303/303 | 303.0 | PASS |

CALC values: 18/10/6/4/2 = 2·ceil(9/P_K) for P_K=1/2/3/5/9 ✓. EMIT: P_OC1 3 per group; P_OC2 2+1; P_OC3 3; OVL 30 groups ×3 hidden except tail 3 → 30×10+3 ✓.

### Backpressure claim vs all 9 `sim.log`s

Claim: non-OVL 8 configs have C03/C06/C07 frames longer than model due to stalls; `P_OC3_TK2_OVL` stays 303.

| Config | Model | C03 f1/f2 | C06 f1/f2 | C07 f1/f2 | OVL/claim |
|---|---:|---|---|---|---|
| P_OC1 | 1710 | 1973/1973 | 1973/1973 | 1973/**1710** | longer ✓ (C07f2 = model, see N2) |
| P_OC2 | 1170 | 1324/1324 | 1324/1324 | 1324/**1170** | longer ✓ (C07f2 = model) |
| P_OC2_TK2 | 690 | 703/703 | 703/703 | 703/**690** | longer ✓ (C07f2 = model) |
| P_OC3 | 630 | 666/666 | 666/666 | 666/**630** | longer ✓ (C07f2 = model) |
| P_OC3_TK2 | 390 | 415/415 | 415/415 | 415/**390** | longer ✓ (C07f2 = model) |
| P_OC3_TK3 | 270 | 336/336 | 336/336 | 336/**270** | longer ✓ (C07f2 = model) |
| P_OC3_TK5 | 210 | 264/264 | 264/264 | 264/**210** | longer ✓ (C07f2 = model) |
| P_OC3_TK9 | 150 | 171/171 | 171/171 | 171/**150** | longer ✓ (C07f2 = model) |
| P_OC3_TK2_OVL | 303 | 303/303 | 303/303 | 303/303 | equals 303 ✓ |

## 4. Definitions in §2.5 / §3.5 vs actual computed values — PASS

- §2.5 "平均 CPI 为 56 例等权平均（各例 cycles/instructions）": for all 14 configs, recomputed arithmetic mean of 56 per-case `cpi` equals `summary.json mean_cpi` (and DSE `mean_cpi`) with difference 0.0e+00; each case `cpi == cycles/instructions` (≤1e-9). Confirmed this is equal-weight mean (not aggregate cycles/instructions).
- §2.5 "面积取综合报告顶层的 Cell Area": all 23 `area.rpt` top entries equal `cell_area_um2`; "仅 56/56 且 timing_met=true 计入": all 14 pass/met; "14 个配置的综合（没有只跑仿真、未做综合的配置）": 14 DSE = 14 sim = 14 table rows = 14 `configs/lab2_1` dirs (extra `sim_pipe-fwd_vcs` is a VCS re-run of the same pipe-fwd config).
- §3.5 "平均周期 = 三帧周期之和 / 3": all 9 avgs equal exact sum/3; "面积与帕累托定义同 §2.5（指标换成平均周期）": recomputed front matches; "共综合 9 个配置": 9 DSE = 9 sim = 9 rows = 9 `configs/lab2_2` dirs; all 9 10/10 and MET at 10 ns.

## 5. Prose numbers (task list + all others) — PASS

| Claim | Expected (raw recomputation) | Found in HTML/PDF | Status |
|---|---|---|---|
| 1,974.4 | P_K=1 avg increment = (1811.386+2137.338)/2 = 1974.362 (also OLS slope through P_OC1/2/3 = 1974.362) | 1,974.4 | PASS |
| 1,811.4 | 16009.644 − 14198.258 = 1811.386 | 1,811.4 | PASS |
| 2,137.3 | 18146.982 − 16009.644 = 2137.338 | 2,137.3 | PASS |
| 4,973.9 | P_OC3_TK2 − P_OC2_TK2 = 30123.360 − 25149.483 = 4973.877 | 4,973.9 | PASS |
| 148,249.8 / 2.824732 | pipe-combo area 148249.758, CPI 2.824731775204645 | 148,249.8 / 2.824732 (3×) | PASS |
| 141,910.8 | iter-mul1 area 141910.848 (minimum) | 141,910.8 (2×) | PASS |
| 145,943.8 / 4.9970 | serial area 145943.806, CPI 4.996969954 → 4dp 4.9970 | 145,943.8 / 4.9970 | PASS |
| 40,115 / 30,078 | 03-mult-add-parallel 40115 cycles / 10028 instr; 40115−10028−9 = 30078 = 6×(⌈10028/2⌉−1) (model-derived, see N3) | 40,115 / 30,078 | PASS |
| 169,659 | Σ instructions over 56 cases = 169659 | 169,659 | PASS |
| 509,943 | Σ cycles over 56 cases = 509943 (not printed in report; verified against raw) | — | PASS |
| 500 bne | `lab2/lab2_1/test_progs/04-branch.s`: 500 `bne` instructions | 500 | PASS |
| rho 0.997 | Spearman ΔCPI(iter-mul4−pipe-fwd) vs static mulq/total = +0.997406 → 0.997 | 0.997 | PASS |
| 82% | (cachemem_0 102071.713 + regfile_0 21475.163)/150491.320 = 82.096% | 约 82% | PASS |
| 60 B / 54 B | xmem 5·6·2 = 60 B; wmem 3·3·3·2 = 54 B | 60 B + 54 B | PASS |
| 95,090.1 / +569.73% | P_OC3_TK9 area 95090.133, Δ +569.7310% | 95,090.1 (2×) / 569.73% (table), +569.73% (prose) | PASS |
| 33,151.4 | P_OC3_TK2_OVL area 33151.360 | 33,151.4 (2×) | PASS |
| 303 / 150 | OVL avg 303.0 / TK9 avg 150.0 (and C03/C06/C07 OVL 303; TK9 model/measured 150) | 303, 150 | PASS |
| 2.273 / 0.521 / 0.002 / 0.000 / 0.023 / 0.005 | P_OC3 / P_OC3_TK2 / P_OC3_TK3 / TK5,TK9 / OVL / P_OC2_TK2 slacks; also 2.441, 2.467 | all table cells exact | PASS |
| −22.3% / +10% | (303−390)/390 = −22.3077% → −22.3%; 33151.36/30123.36 − 1 = +10.052% → ~10% | −22.3% / 10% | PASS |
| 27/15/9/6/4/3/2 multipliers | P_K·P_OC = 27/15/9/6/4/3/2 (+1 for P_OC1) | table descriptions | PASS |
| 4+1 taps | TK5 step 2: t=5..8 valid (4) + t=9 masked (1) | "4 个有效抽头 + 1 个越界抽头" | PASS |
| MUL_CYCLES / MULQ 66/34/18/10/6/4 | 64/MUL_BITS = 64/32/16/8/4/2; MULQ = +2 = 66/34/18/10/6/4 | table notes & prose 64/MUL_BITS+2 | PASS |
| 330 组 (60+270) | 20×3 = 60; 30×9 = 270; total 330 | "20 程序 × 3 变体 + 30 程序 × 9 变体，共 330 组" | PASS |
| 270 组 | difftest2: 9 variants × 30 programs = 270 comparisons, 0 mismatches (md + json) | 270 组 | PASS |
| 2220 / 120 / 40 | audit_report.md: 2220 random legal params; 120 frames + 40 aborts | 2220 (2×), 120, 40 | PASS |
| 112 / 280 / 22 / 14 | test_progs 112; golden_result 280 (original + node); lab2_1 non-doc given 22 (25 other − .gitignore/README/DSE_AREA); lab2_2 given 14 | 112, 280 (3×), 22, 14 | PASS |
| 12 pages | PDF page count 12 | 12 | PASS |
| 56/56, 10/10, 1710 | baseline/cases/cleanroom/VCS: 56 PASS; 10 PASS in all 9 sim logs + VCS + cleanroom; baseline 3 frames 1710 | 56/56, 10/10, 1710 | PASS |

Additional prose checks:
- §1: 5 stages/6 modules (`pipeline`, `if_stage`, `id_stage`, `ex_stage`, `mem_stage`, `wb_stage`) exist; 30 ns / 10 ns in summaries; manifest conditions "typical, 1.2 V, 25 C", medium effort, max_cpus 2 match; clean-room lab2_1 56/56 with `cases.csv` byte-identical (sha256 `dc2df03f…` equal across submission, sim, cleanroom, VCS) and lab2_2 10/10 (frames 1710/1710/1710); rtl_fingerprint equal across sim/DSE/cleanroom; lab2_2 `conv_accel.v` sha256 `760e008e…` equal across submission RTL, `configs/lab2_2/P_OC1`, `lab2/lab2_2/src`, cleanroom README and DSE run_manifest.
- §2.1/§2.2: 32-bit instr / 64-bit data/addr / 32×64-bit regs / r31=0 (`ZERO_REG=31`), `PAL_HALT 26'h555`, zext8 `IR[20:13]`, sext16 `IR[15:0]`, brdisp `sext21(IR[20:0])<<2` (RTL); 3 forwarding sources, 1-cycle load-use bubble, 2-cycle taken penalty, icache 128×8 B (`cachemem data/tags[127:0]`, 7-bit index), 4-cycle memory latency (`MEM_LATENCY_IN_CYCLES 4`), load MEM 5 / store 1, 2-state FSM S_IDLE/S_WAIT, 0/1 completed_insts — all match RTL/audit.
- §2.3: 39→40→47→48→56 arithmetic consistent (increments +1+7+1+8=17, 39+17=56); 20 random programs × 3 variants = 60 comparisons 0 mismatches (difftest_summary.txt: nofwd/mul8/mul1, 20/20 matched); 30 programs (20+10) × 9 variants = 270, 0 mismatches (difftest2_summary.md); instruction words at PCs verified from `.mem`: objsort@0x148 = `0x683a8001` (Ra=1, Rb=26, fn2=1), 13-matrix@0x440 = `0x4d090408` (INTM/MULQ), strcpyw@0x500 = `0xa46fffd8` (LDQ r3, −40(r15)).
- §2.4: 56/56, mean CPI 3.160133088038037, 169,659 instructions, 4 illegal-termination cases (`terminal_status=3`: badnewarr/badsub/bubble/char_at_test), HALT cases 00-halt/halt = 10 cycles/1 instr/CPI 10, top-10 CPI share = 34.27% ("大约三分之一"), figure top-24 generated from `[:24]`; 509,943 total cycles.
- §2.5 prose: pipe-nohaz −1.99% ("约 2.0%"), pipe-bid −3.28% ("约 3.3%"), combo dominates earlyld/bid/nohaz (148249.758 vs 150775.779/150440.969/150444.15 and 2.824732 vs 2.966699/3.056454/3.097330), alusub 147,743.9 stays on front, iter-mul1 ~7.82 / iter-mul32 ~3.25, serial 4.9970 dominated by iter-mul8 and larger than iter-mul1/2/4/8.
- §3.1/§3.2/§3.3: 5 geometries (C01, C02, C04, C05, default) include non-square kernels, STRIDE=2 (C04), PAD 0/1, IN_C ∈ {1,2,3,8}; OUT_H/OUT_W formulas reproduce 2×2, 1×1, 3×3, 2×3, 5×6; default 60 B + 54 B; 8 original functional params + P_OC; 5 geometries × P_OC 1–4 = 120 frames + 40 aborts; 2220 params; VCS 10/10 frames 1710/1710/1710; cleanroom 10/10; sweep 5 (P_OC3 P_K=1/2/3/5/9) + 2 (P_OC2 P_K=1/2) + 1 (P_OC1) + 1 (OVL) = 9.
- §3.4: C01–C10 all PASS; test names match C04 rectangular_stride_and_busy, C05 reset_and_recovery, C03 padding_and_backpressure, C06 zero_after_nonzero, C07 sparse_corner_channels, C08 signed_cancellation; baseline avg 1710 (C09f1/C10f1/C10f2 all 1710). Waveform caption numbers (0x34E=846, 0x3AC=940, 1973, 1945–2004; 05-loop cycles 21–60, redirect every 4 cycles, PC 0x10→0x4; 12-copy cycles 47–56, cycle 50 STORE 0xa→0x1008, cycle 51 BUS_LOAD 0x1008, cycle 52 response=2, cycles 51–55 stall, bubble 52–55, cycle 56 tag 2 returns 0xa, cycle 50 tag 1/0x555 I-cache fill) were checked against the raw VCDs in `results/verify/v4_wavecheck.md` for this exact PDF sha256 `777d9b17…`; PDF embedded waveform/data figures are pixel-identical (max diff 0) to the current `report/assets/*.png`, and the data figures show the recomputed top-24 CI bars (title mean CPI 3.1601) and the exact 7/8-star Pareto fronts.
- §4.1–§4.3: submission has 6 student modules + `dse_rtl.f` (byte-identical to original), given-support notes, 9 `.v` per each of 14 lab2_1 `configs/<cfg>/rtl/`, all sim/DSE record files, lab2_2 `conv_accel.v` + `frame_cycles.txt` + records, `run_conv.f`/`dse_rtl.f` original; `manifest.json` entries have path/size/sha256, `pending=[]`, `pending_items=0`; given-file SHA-256 locally recomputed 0 mismatches for 137/137 lab2_1 (112 test_progs + 25 other) and 14/14 lab2_2; original package counts 423 (280 golden_result + 112 test_progs + 25 other + 6 student) and 15 (14 given + 1 student); audit counts lab2_1 0 BLOCKER / 0 MAJOR / 1 MINOR (F-01, post-HALT/illegal in-flight instruction) / 7 NOTE; lab2_2 0 BLOCKER / 0 MAJOR / 4 MINOR (F1/F3/F4 process-record, F2 RTL robustness) / 6 NOTE; variants audit 6 PASS-with-tests + 3 PASS-with-notes, 0 SUSPECT; VCS 56/56 per-case identical to Xcelium.

## 6. Config-name coverage — PASS

- lab2_1: 14 HTML table names = 14 `results/lab2_1/dse_<cfg>` names = 14 `results/lab2_1/sim_<cfg>` names = 14 `configs/lab2_1/<cfg>` dirs = 14 submission config dirs. No extras on either side. (Also 14 `dse_*/run_manifest.json`, `area.rpt`, `timing.rpt`.)
- lab2_2: 9 HTML table names = 9 `results/lab2_2/dse_<cfg>` names = 9 `results/lab2_2/sim_<cfg>` names = 9 `configs/lab2_2/<cfg>` dirs = 9 submission config dirs. No extras. All 9 sim logs have 10 PASS.
- Pareto prose lists (7 and 8 names) are exact sets of table names.

## 7. HTML ↔ PDF consistency — PASS

- PDF 12 pages; removing whitespace, all 363 HTML body blocks (`h1/h2/h3/p/li/figcaption/th/td/pre`) and every one of the 23 table rows (including all formatted cells and the 9 formula strings with full names and colons) are substrings of the PDF text with only the 12 page footers (`第 N 页 / 共 12 页`) removed. Zero missing blocks/rows.

## 8. Notes (non-mismatch observations; no value wrong)

- **N1 (rounding tie, pipe-nohaz area):** raw `summary.json`/`area.rpt` = `150444.150`. Report shows `150,444.1`, which is exactly Python/IEEE `f"{150444.15:,.1f}"` (double value 150444.149999999994…) and matches the generator convention; exact decimal half-up or half-even of `150444.150` would give `150,444.2`. All other 22 area cells match both conventions; Δ% uses raw and is `-0.03%` either way. Treated as a tie display note, not a mismatch.
- **N2 (backpressure wording precision):** for each of the 8 non-OVL configs, C03 f1/f2, C06 f1/f2 and C07 frame 1 are strictly longer than the out_ready=1 model (pattern: model+263 for P_OC1, +154 P_OC2, +13 P_OC2_TK2, +36 P_OC3, +25 P_OC3_TK2, +66 P_OC3_TK3, +54 P_OC3_TK5, +21 P_OC3_TK9), but C07 frame 2 equals the model value (1710/1170/690/630/390/270/210/150) in all 8. The claim holds at case level (each case has at least one longer backpressure frame); OVL's C03/C06/C07 are 303 in every frame.
- **N3 (model-derived):** the 30,078 fetch-wait cycles for 03-mult-add-parallel is exact under the 9-cycle fixed-overhead / 2-instr-per-line straight-line model (`40115 − 10028 − 9 = 30078 = 6×5013`); not a hardware counter. Report says "约 30,078", acceptable.
- **N4 (historical, unarchived):** §2.3 first-pass 39/17, progression 39→40→47→48→56 (+1/+7/+1/+8=17), simplew 0xb4, 13-matrix 168≠42, strcpyw 0xc020 and STORE 0x7fc8 have no failing logs in the workspace; arithmetic and program images (instruction words above) are consistent. §3.3 "第一次提交就过了全量 10/10" is likewise historical.
- **N5 (given icache macro):** given `icache.v` defines `ICACHE_IDX_BITS 5` (stale macro), but hardware instantiated `cachemem` is `data/tags/valids[127:0]` with 7-bit `current_index` = addr[9:3]; report's "128 行×8 B (`cachemem128x64`)" matches area.rpt and RTL.
