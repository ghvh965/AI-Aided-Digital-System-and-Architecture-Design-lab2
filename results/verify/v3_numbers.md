# v3 Numbers Verification (independent recomputation from raw results)

- Date: 2026-12-16
- Scope: every number in the final Lab 2 report (`report/Lab2_Report_team12.pdf`, sha256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` — matches expected; cross-checked against `report/lab2_report.html`).
- Sources of truth: `results/lab2_1/dse_<cfg>/summary.json` (14 configs), `results/lab2_1/sim_<cfg>/summary.json` (+ `sim_pipe-fwd_vcs`), `results/lab2_2/dse_<cfg>/summary.json` + `results/lab2_2/sim_<cfg>/sim.log` (9 configs), `lab2/lab2_1/test_progs/*.s`, `results/lab2_1/dse_pipe-fwd/area.rpt`.
- Method: Python (PyMuPDF `fitz` text extraction + HTML `<tr>` parse; own recomputation of all metrics, Δ%, Pareto sets, cycle models, ranks). No repository files other than this one were written; git was not run.

## Verdict

**PASS with 1 prose wording defect and several NOTEs.** All 23 DSE table rows (numeric cells, formatting, MET, Δ%, Pareto stars) match the raw data exactly, and all listed prose numbers reproduce. One prose claim is inaccurate: §2.5 says `pipe-combo` "同时支配了它们" (dominates earlyld/bid/nohaz/alusub), which is false for `pipe-alusub` (combo area 148,249.758 > alusub 147,743.906 by +505.852 µm²; both are legitimately on the Pareto frontier). No numeric value in either table or in any checked prose statement is wrong.

## Mismatches / issues table

| # | Location | Item | Expected (recomputed) | Found in report | Severity |
|---|---|---|---|---|---|
| 1 | §2.5 prose | "pipe-combo 同时支配了 earlyld、bid、nohaz、alusub" | combo dominates earlyld / bid / nohaz (area and CPI both lower) = True; combo dominates pipe-alusub = **False** (combo area 148,249.758 vs alusub 147,743.906, +505.852 µm²; combo CPI 2.824732 < 3.160133). Both are ★ on the frontier, so strict Pareto dominance does not hold. | Claims combo dominates all four including alusub | Prose defect (wording); no numeric/frontier error |
| 2 | §3.5 prose | "每加一路大约多 1974 µm²" | P_OC1→P_OC2 = +1,811.386 µm² (16009.644−14198.258); P_OC2→P_OC3 = +2,137.338 µm² (18146.982−16009.644); mean per channel = (18146.982−14198.258)/2 = **1,974.362 µm²** | 1974 µm² (with "大约") | NOTE: 1974 is the average of two unequal steps (−8.3% / +8.3%); approximate wording acceptable |
| 3 | §2.5/§3.5 prose | "仅 56/56 全通过且 timing_met=true" / "仅 10/10 通过且 10 ns 时序满足的配置纳入比较" | lab2_1: 14/14 `eligible=true`, `timing_met=true`, `functional_test=passed_56_of_56`. lab2_2: 9/9 `timing_met=true`, `status=ok`, `clock_period_ns=10.0`, all 9 `sim.log` show `ALL TEST CASES PASSED (10/10)`; but `eligible` and `rtl_fingerprint` keys do not exist in lab2_2 dse `summary.json` | n/a | NOTE (schema difference only; eligibility cannot be literally checked for lab2_2 because the field is absent) |
| 4 | §3.5 prose | "反压用例 C03/C06/C07 因停顿拍数更多" | For 8 of 9 configs C03/C06/C07 > model (e.g. P_OC1 1973 vs 1710, P_OC2 1324 vs 1170, TK9 171 vs 150). For P_OC3_TK2_OVL they are 303 = model (no extra cycles in the log). All are excluded from the 3-frame metric. | Says backpressure cases have more stall cycles (general) | NOTE (no impact on reported metric) |
| 5 | §2.5 prose | Storage ≈ 82 % of area | Baseline pipe-fwd: (cachemem_0 102,071.713 + regfile_0 21,475.163) / 150,491.320 = 123,546.876 / 150,491.320 = **82.10 %**. Across 14 configs: 81.83 % (pipe-bid) … 86.76 % (iter-mul1; multiplier removed shrinks core). | "约 82%" | NOTE: exact at baseline; higher in iter-mul* configs (82–87 %) |
| 6 | §2.4 prose | 03-mult-add-parallel "约 30078 拍都在等取指" | 40,115 cycles, 10,028 instr; 40,115 − 10,028 − 9 = **30,078** exact; also 6 × (ceil(10028/2) − 1) = 6 × 5013 = 30,078 (straight-line fetch model; 9-cycle fixed overhead confirmed by 00-halt 1 instr/10 cycles). Model-derived, not trace-instrumented. | 30078 | PASS (NOTE: formula-derived) |
| 7 | §2.2/§2.4 prose (peripheral, not in task list) | "icache 128 行×8 B" | Given `lab2/lab2_1/verilog/icache.v` defines `ICACHE_IDX_BITS=5` → `ICACHE_LINES=32`; `cachemem128x64` (128 rows) is the synthesized memory block named in area.rpt. The 30,078 fetch-miss number is independent of line count. | "128 行、每行 8 字节" | NOTE (outside listed checks; consult RTL owner) |

Numeric mismatch count in the 14-row lab2_1 table: **0**. Numeric mismatch count in the 9-row lab2_2 table: **0**.

## 1. DSE Table lab2_1 (14 configs) — all rows OK

Recomputed: area = `cell_area_um2`, cells = `cell_count`, slack = `worst_slack_ns`, CPI = `mean_cpi`, Δarea/ΔCPI relative to `pipe-fwd` (150,491.32 µm² / 3.160133088038037), Pareto = non-dominated set on (area, CPI) among eligible+timing-met configs. HTML cells parsed directly; PDF text verified row-by-row by whitespace-tolerant sequence match `area cells slack MET cpi Δarea ΔCPI [★]` — 14/14 sequences found and star placement matched.

| Config | Area µm² (raw → report) | Cells | Slack ns | Timing | Mean CPI (raw → 6 dp) | Area Δ% | CPI Δ% | Pareto | Match |
|---|---|---|---|---|---|---|---|---|---|
| pipe-combo | 148249.758 → 148,249.8 | 32996 | 12.356 | MET | 2.824731775204645 → 2.824732 | -1.49% | -10.61% | ★ | OK |
| pipe-earlyld | 150775.779 → 150,775.8 | 34406 | 18.039 | MET | 2.9666991483607688 → 2.966699 | 0.19% | -6.12% | | OK |
| pipe-bid | 150440.969 → 150,441.0 | 34239 | 11.773 | MET | 3.0564541642784797 → 3.056454 | -0.03% | -3.28% | | OK |
| pipe-nohaz | 150444.15 → 150,444.1 | 34254 | 18.916 | MET | 3.0973296658432132 → 3.097330 | -0.03% | -1.99% | | OK |
| pipe-alusub | 147743.906 → 147,743.9 | 32774 | 19.194 | MET | 3.160133088038037 → 3.160133 | -1.83% | 0.00% | ★ | OK |
| pipe-fwd | 150491.32 → 150,491.3 | 34294 | 18.944 | MET | 3.160133088038037 → 3.160133 | 0.00% | 0.00% | | OK |
| iter-mul32 | 149609.926 → 149,609.9 | 33493 | 19.331 | MET | 3.254401350040793 → 3.254401 | -0.59% | 2.98% | | OK |
| iter-mul16 | 146476.044 → 146,476.0 | 32663 | 19.361 | MET | 3.3473055811729924 → 3.347306 | -2.67% | 5.92% | ★ | OK |
| pipe-nofwd | 148890.615 → 148,890.6 | 33604 | 19.931 | MET | 3.5458507843832296 → 3.545851 | -1.06% | 12.21% | | OK |
| iter-mul8 | 144848.474 → 144,848.5 | 32208 | 19.354 | MET | 3.6307777361059905 → 3.630778 | -3.75% | 14.89% | ★ | OK |
| iter-mul4 | 143467.196 → 143,467.2 | 31775 | 19.356 | MET | 4.228927324313173 → 4.228927 | -4.67% | 33.82% | ★ | OK |
| serial | 145943.806 → 145,943.8 | 32544 | 17.571 | MET | 4.996969954025212 → 4.996970 | -3.02% | 58.13% | | OK |
| iter-mul2 | 142421.001 → 142,421.0 | 31479 | 19.336 | MET | 5.42522650072754 → 5.425227 | -5.36% | 71.68% | ★ | OK |
| iter-mul1 | 141910.848 → 141,910.8 | 31388 | 19.352 | MET | 7.817824853556272 → 7.817825 | -5.70% | 147.39% | ★ | OK |

Formatting notes: positive Δ% are printed without a leading `+` (e.g. `0.19%`, `2.98%`); negative values carry `-`. Numerically all 28 Δ values match the recomputed ratios rounded to 2 decimals. Star column from my recomputed non-dominated set among the 14 (all are eligible and timing-met).

## 2. DSE Table lab2_2 (9 configs) — all rows OK

Cycles extracted from `results/lab2_2/sim_<cfg>/sim.log` `[FRAME]` lines (C09 frame 1, C10 frame 1, C10 frame 2); avg = mean of the three; Δ relative to P_OC1 (14,198.258 µm², 1710 cycles). `frame_cycles.txt` in each `dse_<cfg>` agrees with sim.log for all 9. HTML parsed directly; PDF row sequence verified 9/9 with correct ★.

| Config | Area µm² (raw → report) | Cells | Slack ns | Timing | C09 f1 | C10 f1 | C10 f2 | Avg | Area Δ% | Cycle Δ% | Pareto | Match |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P_OC3_TK9 | 95090.133 → 95,090.1 | 37150 | 0.000 | MET | 150 | 150 | 150 | 150.0 | 569.73% | -91.23% | ★ | OK |
| P_OC3_TK5 | 58228.074 → 58,228.1 | 21674 | 0.000 | MET | 210 | 210 | 210 | 210.0 | 310.11% | -87.72% | ★ | OK |
| P_OC3_TK3 | 39591.946 → 39,591.9 | 13788 | 0.002 | MET | 270 | 270 | 270 | 270.0 | 178.85% | -84.21% | ★ | OK |
| P_OC3_TK2_OVL | 33151.36 → 33,151.4 | 11000 | 0.023 | MET | 303 | 303 | 303 | 303.0 | 133.49% | -82.28% | ★ | OK |
| P_OC3_TK2 | 30123.36 → 30,123.4 | 9827 | 0.521 | MET | 390 | 390 | 390 | 390.0 | 112.16% | -77.19% | ★ | OK |
| P_OC3 | 18146.982 → 18,147.0 | 5488 | 2.273 | MET | 630 | 630 | 630 | 630.0 | 27.81% | -63.16% | ★ | OK |
| P_OC2_TK2 | 25149.483 → 25,149.5 | 7995 | 0.005 | MET | 690 | 690 | 690 | 690.0 | 77.13% | -59.65% | | OK |
| P_OC2 | 16009.644 → 16,009.6 | 4610 | 2.441 | MET | 1170 | 1170 | 1170 | 1170.0 | 12.76% | -31.58% | ★ | OK |
| P_OC1 | 14198.258 → 14,198.3 | 3896 | 2.467 | MET | 1710 | 1710 | 1710 | 1710.0 | 0.00% | 0.00% | ★ | OK |

(Δ formatting as above: positives without `+`.)

## 3. Prose numbers — lab2_1

| Claim (section) | Report text | Recomputed from raw | Status |
|---|---|---|---|
| Mean CPI 9 dp (§2.4, §4.3) | 3.160133088 | 3.160133088038037; 56-case arithmetic mean recomputed = 3.160133088038037 (diff 0.0); per-case cpi == cycles/instructions for all 56 | OK |
| Total instructions (§2.4) | 169,659 | Σ instructions = 169,659 | OK |
| Total cycles (notes; not printed in PDF prose) | 509,943 | Σ cycles = 509,943 | OK |
| Best CPI, pipe-combo (§2.5) | 2.824732 / 2.8247 | 2.824731775204645 → 2.8247 (4 dp), 2.824732 (6 dp); min over 14 | OK |
| pipe-combo area (§2.5) | 148249.76 µm² | 148249.758 → 148249.76 (2 dp) | OK |
| Min area, iter-mul1 (§2.5) | 141,910.8 µm² | 141910.848 → 141910.8; min over 14 | OK |
| serial area / CPI (§2.5) | 145943.8 µm² / 4.9970 | 145943.806 → 145943.8; 4.996969954025212 → 4.9970 | OK |
| serial dominated by iter-mul8; area above iter-mul1/2/4/8 | yes | iter-mul8 (144848.474, 3.630778) ≤ serial (145943.806, 4.996970); serial area exceeds iter-mul1/2/4/8 by 4032.958 / 3522.805 / 2476.610 / 1095.332 µm² | OK |
| iter-mul1 CPI ~7.82; iter-mul32 ~3.25 (§2.5) | 7.82 / 3.25 | 7.817824853556272 → 7.82; 3.254401350040793 → 3.25 | OK |
| pipe-nohaz / pipe-bid CPI drop ~2.0% / 3.3%, area ~flat (§2.5) | -1.99% / -3.28%, area -0.03% both | -1.99%, -3.28%; areas -0.03% (-46.17 / -50.35 µm²) | OK |
| pipe-nofwd: area small change, CPI up (§2.5) | qualitative | area -1.06%, CPI +12.21% | OK |
| pipe-alusub: 56 case cycles unchanged (§2.5) | yes | all 56 cases cycles and instructions identical to pipe-fwd; mean CPI equal | OK |
| pipe-combo dominates earlyld/bid/nohaz/alusub (§2.5) | "同时支配了它们" | True for earlyld, bid, nohaz; **False for alusub** (area +505.852 µm² larger) — see mismatch #1 | PROSE DEFECT |
| Storage ≈ 82% of area (§2.5) | 约 82% | pipe-fwd area.rpt: (102071.713 + 21475.163)/150491.320 = 82.10%; 14-config range 81.83%–86.76% | OK (NOTE #5) |
| Pareto frontier (§2.5) | pipe-combo、pipe-alusub、iter-mul16、iter-mul8、iter-mul4、iter-mul2、iter-mul1 | Same 7 configs, same order (ascending CPI) | OK |

## 4. Prose numbers — lab2_2

| Claim (§3.5/§3.4) | Report text | Recomputed from raw | Status |
|---|---|---|---|
| P_OC per-channel area | 每加一路大约多 1974 µm² | +1811.386 (P_OC1→2), +2137.338 (P_OC2→3), mean 1974.362 | OK with NOTE #2 |
| OUT_C=3 not divisible by P_OC=2 | "余下那一组只有 1 个通道在干活" | ceil(3/2)=2 groups; CALC 18, EMIT 2 then EMIT 1: 30×(18+2)+30×(18+1)=1170 = sim 1170 | OK |
| Slack trend | P_OC3 2.273, TK2 0.521, TK3 0.002, TK5/TK9 0.000 | 2.273 / 0.521 / 0.002 / 0.000 / 0.000 exactly | OK |
| OVL cycles 390→303, −22.3% | −22.3% | (303−390)/390 = −22.3077% → −22.3% | OK |
| OVL area +10% | +10% | (33151.36−30123.36)/30123.36 = +10.052% → +10% | OK |
| P_K sweep cycles 390→270/210/150 | yes | 390/270/210/150 equal sim | OK |
| P_OC1 baseline three frames 1710 (§3.4) | 1710 | all three 1710, avg 1710.0 | OK |
| Frontier (§3.5) | P_OC3_TK9、P_OC3_TK5、P_OC3_TK3、P_OC3_TK2_OVL、P_OC3_TK2、P_OC3、P_OC2、P_OC1 | Same 8 configs, same order (descending area / ascending cycles); P_OC2_TK2 excluded (dominated by P_OC3: 18146.982 ≤ 25149.483 and 630 ≤ 690) | OK |
| Min area P_OC1 14,198.3, fastest P_OC3_TK9 150.0 cycles | yes | min area = P_OC1 14198.258 → 14,198.3; min avg cycles = P_OC3_TK9 150.0 | OK |

### Cycle model verification (formula numeric + sim.log 3 frames)

30 spatial positions, IN_C=2, K_H·K_W=9, OUT_C=3.

| Config | Formula (report) | Evaluated | sim.log C09 f1 / C10 f1 / C10 f2 | All 3 = model | Backpressure C03/C06/C07 frame 1 |
|---|---|---|---|---|---|
| P_OC1 | 30×3×(18+1) | 1710 | 1710 / 1710 / 1710 | yes | 1973 / 1973 / 1973 |
| P_OC2 | 30×(18+2)+30×(18+1) | 1170 | 1170 / 1170 / 1170 | yes | 1324 / 1324 / 1324 |
| P_OC3 | 30×(18+3) | 630 | 630 / 630 / 630 | yes | 666 / 666 / 666 |
| P_OC3_TK2 | 30×(10+3) | 390 | 390 / 390 / 390 | yes | 415 / 415 / 415 |
| P_OC3_TK3 | 30×(6+3) | 270 | 270 / 270 / 270 | yes | 336 / 336 / 336 |
| P_OC3_TK5 | 30×(4+3) | 210 | 210 / 210 / 210 | yes | 264 / 264 / 264 |
| P_OC3_TK9 | 30×(2+3) | 150 | 150 / 150 / 150 | yes | 171 / 171 / 171 |
| P_OC2_TK2 | 30×(10+2+10+1) | 690 | 690 / 690 / 690 | yes | 703 / 703 / 703 |
| P_OC3_TK2_OVL | 30×10+3 | 303 | 303 / 303 / 303 | yes | 303 / 303 / 303 |

Notes: CALC = IN_C × ceil(9/P_K): 18 (P_K=1), 10 (P_K=2, ceil=5), 6 (P_K=3, ceil=3), 4 (P_K=5, ceil=2), 2 (P_K=9, ceil=1); EMIT = active channels per group (3; for P_OC=2: 2 and 1). OVL hides the 3 EMIT cycles of groups 0..28 behind CALC leaving only the final 3 EMIT cycles. C03/C06/C07 are never part of the metric (metric = C09 f1, C10 f1, C10 f2 only), consistent with "反压用例...见各配置 sim.log" (see NOTE #4 for OVL equality).

## 5. §2.4 numbers

| Item | Report text | Recomputed | Status |
|---|---|---|---|
| Top-10 CPI share | 约 1/3 | Top-10 CPI sum = 60.6396229086; /56 = 1.082850 (contribution to mean) = 34.2660% of mean CPI → 34.27% (≈1/3) | OK |
| Top-10 cases | (implicit) | 00-halt 10.0, halt 10.0, 07-btest1 5.833, btest1 5.817, queue_mod 5.154, 07-btest2 5.002, btest2 4.989, badnewarr 4.920, strlenw 4.524, 00-mult-add_short 4.400 | OK |
| Total cycles | (notes 509,943) | Sum of 56 case cycles = 509,943 | OK |
| 03-mult-add-parallel | 40115 cycles, ~30078 fetch-miss | 40115 cycles / 10028 instr; 40115−10028−9 = 30078 = 6×5013 = 6×(ceil(10028/2)−1) | OK (NOTE #6 model-derived) |
| 04-branch | 500 bne | `lab2/lab2_1/test_progs/04-branch.s`: 500 `bne` lines (total 502 instructions, 2011 cycles matches sim) | OK |
| iter-mul4 ΔCPI vs mulq-share rank correlation | ρ = +0.997 | Spearman over 56 cases, ΔCPI(iter-mul4−pipe-fwd) vs static mulq/total fraction = **+0.997406** → +0.997 (mulq count variant gives +0.992) | OK |
| Illegal-terminated cases | 4 | terminal_status=3 for badnewarr, badsub, bubble, char_at_test (4); remaining 52 terminal_status=2; expected==actual for all 56 | OK |
| Storage ≈ 82% of area | 约 82% | pipe-fwd area.rpt: cachemem_0 102071.713 + regfile_0 21475.163 = 123546.876 = 82.10% of 150491.320 | OK (range 81.83–86.76% across configs) |
| Baseline pipe-fwd | 150491.32 µm² / 34294 cells / slack 18.944 | dse summary: cell_area_um2=150491.32, cell_count=34294, worst_slack_ns=18.944, timing_met=true, eligible=true, functional_test=passed_56_of_56 | OK |

## 6. Pareto frontiers recomputed vs prose strings

- lab2_1 (minimize area & mean CPI; all 14 eligible+MET): recomputed set = {pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1}. Prose §2.5 string: "pipe-combo、pipe-alusub、iter-mul16、iter-mul8、iter-mul4、iter-mul2、iter-mul1" — exact set match, same order. Table stars (7) match. Dominated configs: pipe-fwd ← pipe-alusub/pipe-bid/pipe-combo/pipe-nohaz; pipe-bid ← pipe-combo; pipe-nohaz ← pipe-bid/pipe-combo; pipe-earlyld ← pipe-combo; pipe-nofwd ← iter-mul16/pipe-alusub/pipe-combo; iter-mul32 ← pipe-alusub/pipe-combo; serial ← iter-mul4/iter-mul8.
- lab2_2 (minimize area & avg cycles; all 9 MET): recomputed set = {P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1}. Prose §3.5 string: "P_OC3_TK9、P_OC3_TK5、P_OC3_TK3、P_OC3_TK2_OVL、P_OC3_TK2、P_OC3、P_OC2、P_OC1" — exact set match, same order. Table stars (8) match. Dominated: P_OC2_TK2 ← P_OC3.

## 7. RTL fingerprint / simulation-summary consistency

The lab2_1 `dse_<cfg>/summary.json` does not embed a nested `simulation_summary` object; it carries top-level `mean_cpi`, `rtl_fingerprint`, `validation_fingerprint`, and `simulation_summary_sha256` (sha256 of the simulation summary file). Checked directly:

- lab2_1 (14/14 OK): `dse.mean_cpi == sim_<cfg>/summary.json mean_cpi` (exact float equality, diff 0.0 for all 14); `dse.rtl_fingerprint == sim.rtl_fingerprint` (14/14); `dse.validation_fingerprint == sim.validation_fingerprint`; `dse.simulation_summary_sha256 == sha256(results/lab2_1/sim_<cfg>/summary.json)` (14/14); `timing_met=true` (14/14); `eligible=true` (14/14); `status=ok`; `functional_test=passed_56_of_56`; `eligibility_reasons=[]`; sim `all_cases_passed=true`, `eligible_for_comparison=true`, `test_count=56`; recomputed 56-case mean == JSON `mean_cpi` for all 14; all 14 sims cover the same 56 cases.
- Cross-check `sim_pipe-fwd_vcs` vs `sim_pipe-fwd`: simulator=vcs, test_count=56, all_cases_passed=true, mean_cpi identical (3.160133088038037), rtl_fingerprint identical (06bee11447dc…), validation_fingerprint identical, all 56 cases cycles/instructions/CPI identical (0 diffs).
- lab2_2 (9/9 partially checkable): `dse_<cfg>/summary.json` has no `rtl_fingerprint`, `eligible`, or `mean_cpi` fields (`functional_test="not_run_by_dse"`), so the fingerprint/mean-CPI equality cannot be checked for lab2_2; `timing_met=true` and `status=ok` for 9/9; `clock_period_ns=10.0`. Substitutes verified: each `run_manifest.json` input sha256 of `src/conv_accel.v` equals sha256 of `configs/lab2_2/<cfg>/conv_accel.v` (9/9); all 9 `sim_<cfg>/sim.log` contain `ALL TEST CASES PASSED (10/10)`, 10 `[PASS]`, 0 `[FAIL]`; P_OC1 manifest sha also equals `results/lab2_2/rtl_P_OC1/conv_accel.v` (760e008e…). See NOTE #3.

## 8. Formatting checks

- Area cells: 1 decimal with thousands separator — all 23 match (`f"{area:,.1f}"`).
- Slack: 3 decimals — all 23 match; TK5/TK9 printed as `0.000`.
- Timing column: `MET` for all 23 (all timing_met=true).
- Mean CPI: 6 decimals (lab2_1) — all 14 match; negative zero avoided (`0.00%` shown where exactly equal).
- Δ%: 2 decimals, negative with `-`, positive without `+` (matches HTML/PDF exactly; numerically correct with sign).
- Pareto column: `★` exactly on the recomputed non-dominated sets (7 and 8 stars; PDF row-sequence check confirmed placement).
- PDF table text (PyMuPDF) matched every row's ordered numeric sequence 14/14 + 9/9; HTML tables matched cell-for-cell.
