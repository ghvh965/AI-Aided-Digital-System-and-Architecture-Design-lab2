# Report Quantitative Audit — `report/lab2_report.html` (and PDF)

- Audited snapshot (latest at audit close): `report/lab2_report.html`, mtime 2026-12-16 21:40:05 +0800, 36,532 bytes, SHA-256 `e217cd65bd2db53454ce07ffba4ac6a207cc6bb9c8ddd92c96bf00f9d03846b7`.
- PDF cross-check: `report/Lab2_Report_team12.pdf`, mtime 2026-12-16 21:40:06 +0800, 1,569,913 bytes, SHA-256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97`; `pdftotext -layout` text (13 pages) contains the same corrected formulas/slack values as this HTML.
- Method: local-only read-only audit; no `git`; no source/result files modified; only this file written. HTML tables parsed with Python stdlib `HTMLParser`; all values recomputed from `results/lab2_1/{dse,sim}_<cfg>/summary.json`, `results/lab2_2/dse_<cfg>/summary.json`, `results/lab2_2/sim_<cfg>/sim.log` (+ `frame_cycles.txt`), `results/lab2_1/sim_pipe-fwd_vcs/summary.json`, `results/lab2_1/difftest/difftest_summary.json`, `results/lab2_*/audit_report.md`, `results/lab2_*/audit_variants.md`, cleanroom/fingerprint/given-file verification records, the submission manifest, and the analysis notes in `report/notes/`.
- Snapshot/version note: the report was being regenerated concurrently during this audit. Earlier snapshots — 21:30:39 (`5e5cf2a2…`) and 21:38:52 (`42a881fc…`) — contained two §3.5 errors (`P_OC1 = 30×(18+1)=1710`; `TK2:+1.68 ns`); both are fixed in the audited 21:40:05 snapshot (`P_OC1 = 30×3×(18+1)=1710`; `TK2 只剩 0.521 ns`). If the HTML hash changes again, re-run the checks below against the new hash.

## VERDICT

**FAIL (discrepancies found) — NOT a clean pass.**

- All **211/211** DSE table cells verified (14×8 lab2_1 + 9×11 lab2_2) match the raw JSON / `sim.log` exactly (including 2-decimal Δ% and independent Pareto fronts). All counts (14 / 9), best-CPI / min-area / fastest claims, formula predictions, test/VCS/difftest/audit/cleanroom claims match raw artifacts.
- **4 discrepancies**: **1 substantive Pareto/dominance claim error (D1)** and **3 minor description/wording errors (D2–D4)**.
- No unexplained placeholders (`—` / 待补 / TBD) in the DSE tables or anywhere else in the HTML.

| # | Claim (location) | Report value | Source value | Status |
|---|---|---|---|---|
| D1 | §2.5 prose: `（后来把 earlyld、bid、nohaz、alusub 合在一起得到的 pipe-combo 同时支配了它们：面积 148249.76 µm²、CPI 2.8247）` | pipe-combo **同时支配** earlyld、bid、nohaz、**alusub** | pipe-combo (148249.758, 2.824732) dominates earlyld (150775.779, 2.966699), bid (150440.969, 3.056454), nohaz (150444.150, 3.097330), but **not alusub** (147743.906, 3.160133): alusub has smaller area (+505.85 µm² larger for combo) and is itself on the Pareto front (★). The two numbers 148249.76 µm² and 2.8247 are correct. | **FAIL** (substantive dominance claim; contradicts table star & Pareto front list) |
| D2 | lab2_2 DSE table, P_OC3_TK5 description: `尾步 4 个越界抽头掩码为 0` | 4 out-of-bounds taps in tail step | `P_K=5, NTAPS=9`, tail step `tbase=5` covers `t=5..9`: 4 valid (5..8) + **1** out-of-bounds (9) masked per channel (`lab22_dse_analysis.md`: "第二步 4/5 有效（9/10）"; `conv_accel.v`: `tj < NTAPS` mask) | **FAIL (minor wording/number)** |
| D3 | lab2_1 DSE table descriptions `MULQ 2/4/8/16/32/64 拍` + §2.5 prose `用 64/MUL_BITS 拍` | MULQ = 64/`MUL_BITS` cycles (2/4/8/16/32/64) | RTL `MUL_CYCLES = 64/MUL_BITS`, but `results/lab2_1/audit_variants.md` §4: **EX occupancy = MUL_CYCLES+2** (extra per MULQ = MUL_CYCLES+1): mul32 4 (3 extra), mul16 6 (5), mul8 10 (9), mul4 18 (17), mul2 34 (33), mul1 66 (65); empirical 13-matrix Δcycles/3072 MULQ = 3.00 (mul32) … 64.33 (mul1) | **FAIL (minor description imprecision)** |
| D4 | §3.5: `全部与实测值逐一吻合（反压用例 C03/C06/C07 因停顿拍数更多，见各配置 sim.log）` | Backpressure frames have more stall cycles | True for 8/9 configs, but `P_OC3_TK2_OVL` C03/C06/C07 = **303** cycles = ideal (0 inflation, 0 CALC freeze; `sim_P_OC3_TK2_OVL/sim.log`, `lab22_cycle_model.md` §4.3) | **FAIL (minor overgeneralization)** |

---

## 1. lab2_1 DSE table (14 rows) — PASS

Source set: `results/lab2_1/dse_<cfg>/summary.json` (14 dirs) + `sim_<cfg>/summary.json` (14 configs + `sim_pipe-fwd_vcs`, excluded as VCS cross-check). Expected 14 configs present exactly once; no missing/extra/duplicate. All 14: `status=ok`, `functional_test=passed_56_of_56`, `eligible=true`, `eligibility_reasons=[]`, `timing_met=true`, `clock_period_ns=30.0`, sim `test_count=56`, `all_cases_passed=true`, dse `mean_cpi` == sim `mean_cpi` == arithmetic mean of 56 case CPIs, `rtl_fingerprint` sim == dse.

Baseline `pipe-fwd`: area 150491.32 µm², CPI 3.160133088038037.
Independently recomputed Pareto front (min area & CPI, all 14 eligible): `pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1` — matches table stars and §2.5 prose list.

| 配置 | 报告: 面积 / 单元 / 裕量 / 时序 | 源 JSON: 面积 / 单元 / 裕量 / 时序 | 报告 CPI | 源 CPI | 报告 Δ面积 / ΔCPI | 重算 Δ面积 / ΔCPI | Pareto 报告/计算 | 状态 |
|---|---|---|---|---|---|---|---|---|
| pipe-combo | 148,249.8 / 32996 / 12.356 / MET | 148249.758 / 32996 / 12.356 / true | 2.824732 | 2.824731775 | -1.49% / -10.61% | -1.4895% / -10.6135% | ★ / ★ | PASS |
| pipe-earlyld | 150,775.8 / 34406 / 18.039 / MET | 150775.779 / 34406 / 18.039 / true | 2.966699 | 2.966699148 | 0.19% / -6.12% | +0.1890% / -6.1211% | (blank) / — | PASS |
| pipe-bid | 150,441.0 / 34239 / 11.773 / MET | 150440.969 / 34239 / 11.773 / true | 3.056454 | 3.056454164 | -0.03% / -3.28% | -0.0335% / -3.2808% | (blank) / — | PASS |
| pipe-nohaz | 150,444.1 / 34254 / 18.916 / MET | 150444.150 / 34254 / 18.916 / true | 3.097330 | 3.097329666 | -0.03% / -1.99% | -0.0313% / -1.9874% | (blank) / — | PASS |
| pipe-alusub | 147,743.9 / 32774 / 19.194 / MET | 147743.906 / 32774 / 19.194 / true | 3.160133 | 3.160133088 | -1.83% / 0.00% | -1.8256% / 0.0000% | ★ / ★ | PASS |
| pipe-fwd | 150,491.3 / 34294 / 18.944 / MET | 150491.320 / 34294 / 18.944 / true | 3.160133 | 3.160133088 | 0.00% / 0.00% | 0.0000% / 0.0000% | (blank) / — | PASS |
| iter-mul32 | 149,609.9 / 33493 / 19.331 / MET | 149609.926 / 33493 / 19.331 / true | 3.254401 | 3.254401350 | -0.59% / 2.98% | -0.5856% / +2.9829% | (blank) / — | PASS |
| iter-mul16 | 146,476.0 / 32663 / 19.361 / MET | 146476.044 / 32663 / 19.361 / true | 3.347306 | 3.347305581 | -2.67% / 5.92% | -2.6680% / +5.9229% | ★ / ★ | PASS |
| pipe-nofwd | 148,890.6 / 33604 / 19.931 / MET | 148890.615 / 33604 / 19.931 / true | 3.545851 | 3.545850784 | -1.06% / 12.21% | -1.0636% / +12.2059% | (blank) / — | PASS |
| iter-mul8 | 144,848.5 / 32208 / 19.354 / MET | 144848.474 / 32208 / 19.354 / true | 3.630778 | 3.630777736 | -3.75% / 14.89% | -3.7496% / +14.8934% | ★ / ★ | PASS |
| iter-mul4 | 143,467.2 / 31775 / 19.356 / MET | 143467.196 / 31775 / 19.356 / true | 4.228927 | 4.228927324 | -4.67% / 33.82% | -4.6674% / +33.8212% | ★ / ★ | PASS |
| serial | 145,943.8 / 32544 / 17.571 / MET | 145943.806 / 32544 / 17.571 / true | 4.996970 | 4.996969954 | -3.02% / 58.13% | -3.0217% / +58.1253% | (blank) / — | PASS |
| iter-mul2 | 142,421.0 / 31479 / 19.336 / MET | 142421.001 / 31479 / 19.336 / true | 5.425227 | 5.425226501 | -5.36% / 71.68% | -5.3626% / +71.6772% | ★ / ★ | PASS |
| iter-mul1 | 141,910.8 / 31388 / 19.352 / MET | 141910.848 / 31388 / 19.352 / true | 7.817825 | 7.817824854 | -5.70% / 147.39% | -5.7016% / +147.3891% | ★ / ★ | PASS |

Notes: Δ% display is 2-decimal rounding of `100*cfg/base-100`; exact string match for all 14 rows (e.g. pipe-combo ΔCPI −10.61%, pipe-earlyld −6.12%). `pipe-alusub` per-case cycles identical to `pipe-fwd` on all 56 cases (description claim "周期行为与基线逐例一致" PASS).

## 2. lab2_2 DSE table (9 rows) — PASS

Source set: `results/lab2_2/dse_<cfg>/summary.json` (9 dirs) + `results/lab2_2/sim_<cfg>/sim.log` (9 logs; each `ALL TEST CASES PASSED (10/10)`, 10 `[PASS]`, 0 `[FAIL]`) + `dse_<cfg>/frame_cycles.txt` (identical to sim.log). All 9: `status=ok`, `timing_met=true`, `clock_period_ns=10.0`, 10/10 PASS. Expected 9 configs present exactly once; no missing/extra/duplicate.

Independently recomputed Pareto front (min area & avg cycles): `P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1` (all except `P_OC2_TK2`, dominated by `P_OC3`: 18,146.982 µm² & 630 cyc < 25,149.483 µm² & 690 cyc). Matches table stars and §3.5 prose.

Baseline `P_OC1`: area 14198.258 µm², avg 1710.0 cycles.

| 配置 | 报告: 面积 / 单元 / 裕量 / 时序 | 源 JSON: 面积 / 单元 / 裕量 / 时序 | 报告 帧 C09f1/C10f1/C10f2 → 均值 | 源 sim.log 帧 → 均值 | 报告 Δ面积 / Δ周期 | 重算 Δ面积 / Δ周期 | Pareto 报告/计算 | 状态 |
|---|---|---|---|---|---|---|---|---|
| P_OC3_TK9 | 95,090.1 / 37150 / 0.000 / MET | 95090.133 / 37150 / 0.0 / true | 150/150/150 → 150.0 | 150/150/150 → 150.0 | 569.73% / -91.23% | +569.7310% / -91.2281% | ★ / ★ | PASS |
| P_OC3_TK5 | 58,228.1 / 21674 / 0.000 / MET | 58228.074 / 21674 / 0.0 / true | 210/210/210 → 210.0 | 210/210/210 → 210.0 | 310.11% / -87.72% | +310.1072% / -87.7193% | ★ / ★ | PASS |
| P_OC3_TK3 | 39,591.9 / 13788 / 0.002 / MET | 39591.946 / 13788 / 0.002 / true | 270/270/270 → 270.0 | 270/270/270 → 270.0 | 178.85% / -84.21% | +178.8507% / -84.2105% | ★ / ★ | PASS |
| P_OC3_TK2_OVL | 33,151.4 / 11000 / 0.023 / MET | 33151.360 / 11000 / 0.023 / true | 303/303/303 → 303.0 | 303/303/303 → 303.0 | 133.49% / -82.28% | +133.4889% / -82.2807% | ★ / ★ | PASS |
| P_OC3_TK2 | 30,123.4 / 9827 / 0.521 / MET | 30123.360 / 9827 / 0.521 / true | 390/390/390 → 390.0 | 390/390/390 → 390.0 | 112.16% / -77.19% | +112.1624% / -77.1930% | ★ / ★ | PASS |
| P_OC3 | 18,147.0 / 5488 / 2.273 / MET | 18146.982 / 5488 / 2.273 / true | 630/630/630 → 630.0 | 630/630/630 → 630.0 | 27.81% / -63.16% | +27.8113% / -63.1579% | ★ / ★ | PASS |
| P_OC2_TK2 | 25,149.5 / 7995 / 0.005 / MET | 25149.483 / 7995 / 0.005 / true | 690/690/690 → 690.0 | 690/690/690 → 690.0 | 77.13% / -59.65% | +77.1308% / -59.6491% | (blank) / — | PASS |
| P_OC2 | 16,009.6 / 4610 / 2.441 / MET | 16009.644 / 4610 / 2.441 / true | 1170/1170/1170 → 1170.0 | 1170/1170/1170 → 1170.0 | 12.76% / -31.58% | +12.7578% / -31.5789% | ★ / ★ | PASS |
| P_OC1 | 14,198.3 / 3896 / 2.467 / MET | 14198.258 / 3896 / 2.467 / true | 1710/1710/1710 → 1710.0 | 1710/1710/1710 → 1710.0 | 0.00% / 0.00% | 0.0000% / 0.0000% | ★ / ★ | PASS |

Cross-check: `timing.rpt` Path 1 slack matches `summary.json` for variants checked: TK2 `MET (521 ps)`, TK3 `MET (2 ps)`, TK5 `MET (0 ps)`, TK9 `MET (0 ps)`, P_OC2_TK2 `MET (5 ps)`.

## 3. Narrative / computed claims (§1–§3) — findings table

| Claim | Report value | Source / recomputed value | Status |
|---|---|---|---|
| lab2_1 synthesized configs | 14 (no sim-only config) | 14 `dse_*` dirs, all 14 also have `sim_*`; only extra is `sim_pipe-fwd_vcs` cross-check | PASS |
| Best CPI config | pipe-combo, mean CPI 2.824732 | min over 14 = pipe-combo 2.824731775204645 | PASS |
| Min-area config (lab2_1) | iter-mul1, 141,910.8 µm² | min = iter-mul1 141910.848 | PASS |
| lab2_1 Pareto list (§2.5) | pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1 | independent Pareto = same 7 | PASS |
| §2.5: pipe-combo "同时支配了它们" (earlyld, bid, nohaz, alusub) | dominates all four | dominates earlyld/bid/nohaz; **not alusub** (alusub area 147743.906 < combo 148249.758; both on front) | **FAIL — D1** |
| pipe-combo numbers in §2.5 | 148249.76 µm², CPI 2.8247 | 148249.758, 2.824731775 | PASS |
| pipe-combo / pipe-earlyld CPI delta | -10.61% / -6.12% (table) | -10.6135% / -6.1211% | PASS |
| pipe-nohaz / pipe-bid CPI drop | 约 2.0% / 3.3% | 1.9874% / 3.2808% | PASS |
| iter-mul1 / iter-mul32 / serial CPI prose | ≈7.82 / ≈3.25 / 4.9970 | 7.817825 / 3.254401 / 4.996970 | PASS |
| serial area & dominance prose | 145943.8 µm²; higher than iter-mul1/2/4/8; dominated by iter-mul8; not on front | 145943.806; iter-mul1/2/4/8 areas 141910.848/142421.001/143467.196/144848.474 all lower; iter-mul8 (144848.474, 3.630778) dominates serial; not on front | PASS |
| regfile+icache area share | 约 82% | `lab21_dse_analysis.md`: cachemem 101642.494 + id_stage(regfile) 21652.499 = 123294.993 / 150491.320 = 81.93% | PASS (from area.rpt/note) |
| lab2_2 synthesized configs | 9 | 9 `dse_*` dirs, 9 `sim_*` dirs, all 10/10 & MET | PASS |
| lab2_2 Pareto list (§3.5) | P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1 | independent Pareto = same 8 | PASS |
| Min area / fastest (lab2_2) | P_OC1 14,198.3 µm² / P_OC3_TK9 150.0 cycles | 14198.258 / 150.0 | PASS |
| Storage flops / default buffers | 约 912; 60 B + 54 B | 60 B + 54 B = 114 B = 912 bit (xmem 5·6·2, wmem 3·3·3·2) | PASS |
| P_OC scaling | 每加一路大约多 1974 µm² | Δ(P_OC1→2)=+1811.386; Δ(P_OC2→3)=+2137.338; avg 1974.362 | PASS |
| OVL gain / area cost | 390→303 (−22.3%), 面积只涨 10% | (303-390)/390 = -22.3077%; 33151.36/30123.36-1 = +10.052% | PASS |
| §3.5 predictions appear & match measured | 1710 / 1170 / 630 / 390 / 270 / 210 / 150 / 690 / 303 | all 9 appear in HTML; measured C09f1/C10f1/C10f2 = same values for all 9 configs | PASS |
| §3.5 formula expressions (all 9 incl. `P_OC1 = 30×3×(18+1)=1710`) | 30×3×(18+1)=1710; 30×(18+2)+30×(18+1)=1170; …; 30×10+3=303 | every expression evaluates to its stated value (1710/1170/630/390/270/210/150/690/303) | PASS (was broken in earlier snapshot; fixed) |
| §3.5 slack trend | P_OC3 2.273 → TK2 0.521 → TK3 0.002 → TK5/TK9 0.000 ns | 2.273 / 0.521 / 0.002 / 0.0 / 0.0 (summary.json + timing.rpt) | PASS (was 1.68 for TK2 in earlier snapshot; fixed) |
| §3.5 "反压用例 C03/C06/C07 因停顿拍数更多" | all match, backpressure frames inflate | OVL C03/C06/C07 = 303 = ideal (no inflation) | **FAIL (minor) — D4** |
| Table desc P_OC3_TK5 tail step | 尾步 4 个越界抽头掩码为 0 | tail step: 4 valid taps + 1 out-of-bounds masked per channel | **FAIL (minor) — D2** |
| Table/§2.5 iter-mul MULQ cycles | MULQ 2/4/8/16/32/64 拍; "用 64/MUL_BITS 拍" | MUL_CYCLES=64/MUL_BITS, actual EX occupancy = MUL_CYCLES+2 (extra MUL_CYCLES+1): 4/6/10/18/34/66 | **FAIL (minor) — D3** |
| Table desc pipe-combo | 四合一优化 (alusub+bid+earlyld+nohaz) | matches merged features (`pipe-combo/design_note.md`) | PASS |
| Table desc multipliers per cycle | TK2=6, TK3=9, TK5=15, TK9=27, P_OC2_TK2=4, P_OC2=2, P_OC3=3, P_OC1=1 | P_OC·P_K = 6/9/15/27/4/2/3/1 | PASS |
| Table desc P_OC1 "90 个输出组" | 90 | 30 spatial × ceil(3/1)=3 groups = 90 | PASS |
| Table desc TK3/TK5/TK9 steps | 2 / 3 / 2 / 1 steps etc. | ceil(9/P_K)=3/2/1 for P_K=3/5/9 | PASS |
| Table desc pipe-alusub | 共享 65 位加减/比较器 + 6 级移位器 | `pipe-alusub/design_note.md`: 65-bit adder/sub/cmp; one 6-stage 64-bit right shifter | PASS |
| Table desc pipe-bid / pipe-earlyld | taken 2→1 拍; load 停顿约 5→4 拍 | `pipe-bid/design_note.md` (2→1); `pipe-earlyld/design_note.md` (load MEM 5 cycles baseline, early issue 1 cycle sooner) | PASS |
| Pipeline / ISA basics | 32-bit instr, 64-bit data, 32×64 regfile, r31=0; 4-cycle memory latency; load MEM 5 / store 1; 3 forwarding paths | `regfile.v` (`registers[31:0]` 64-bit, ZERO_REG), sim `memory_latency_cycles=4`, earlyld note, `lab21_dse_analysis.md` | PASS |
| I-cache geometry (§2.2, §2.4) | 128 行×8 B 直接映射 (cachemem128x64); 每次缺失约 6 拍 | `cachemem.v`: `data[127:0]`/`tags[127:0]`; `icache.v` index = addr[31:3] (7 bits) → 128 lines; exact formula `cycles=I+9+6*(ceil(I/2)-1)` reproduces 9 cases (e.g. 40115 for 03-mult-add-parallel) | PASS (note conflict below) |
| CPI structure: total instructions / illegal cases / top-10 share / 00-halt CPI | 169,659; 4 illegal; 约三分之一 (34%); CPI=10 | 169659; 4 `terminal_status=3` (badnewarr/badsub/bubble/char_at_test); 34.27%; 00-halt/halt CPI=10.0 | PASS |
| 03-mult-add-parallel 40115 cyc, ~30078 fetch-miss cycles | 40115 / 30078 | sim cycles 40115; 5013 misses ×6 = 30078 exact per formula | PASS |
| 04-branch 500 条 bne | 500 | `lab2/lab2_1/test_progs/04-branch.s`: 500 `bne` lines | PASS |
| iter-mul4 × mulq-share Spearman ρ | 0.997 | `lab21_case_cpi_analysis.md` §3.1: ρ=+0.997 | PASS (from note) |
| DSE sweep parameter space (§3.3) | P_OC∈(1,2,3), P_K∈(1,2,3,5,9), +P_OC=2 combo +OVL | configs: P_OC1/2/3, TK2/3/5/9 (P_K=2/3/5/9), P_OC2_TK2, P_OC3_TK2_OVL — all present | PASS |
| "每个配置都重新跑全量 10/10 并单独综合" | 9 configs | 9 sim logs 10/10; 9 dse summaries | PASS |
| "22 个给定文件" | 22 | 22 = lab2_1 non-doc given files (25 "other given" in `given_files_integrity.md` minus README.md/DSE_AREA.md/.gitignore; incl. sys_defs, Makefile, run_tests.sh, 3 support, 2 testbench, 2 run, 6 dse, 6 tools). Source note actually verifies a superset: 137/137 workspace, 417/417 node, 14/14 lab2_2 | PASS (subset count; see note) |
| golden_result / test_progs counts | 280 / 112 | `given_files_integrity.md`: golden_result=280, test_progs=112 | PASS |
| MANIFEST PENDING count | 0 项 | `submission/Lab2_Report_team12/MANIFEST.txt`: `PENDING - expected items not yet present (0)` | PASS |

## 4. Test / verification claims (§2.3, §2.4, §3.3, §3.4, §4.3)

| Claim | Report value | Source | Status |
|---|---|---|---|
| lab2_1 Xcelium result | ALL TEST CASES PASSED (56/56), mean CPI 3.160133088 | `sim_pipe-fwd/summary.json`: test_count=56, all_cases_passed=true, mean_cpi=3.160133088038037 (recalc identical) | PASS |
| VCS lab2_1 | 56/56, per-case cycles/instructions/CPI identical to Xcelium, mean CPI 3.160133088038037 逐位一致, fingerprints equal | `sim_pipe-fwd_vcs/summary.json`: 56/56, mean_cpi == baseline exactly; 0/56 case field diffs (status/cycles/instructions/cpi/terminal); rtl_fingerprint & validation_fingerprint equal | PASS |
| Random difftest | 20 programs, 3 variants (pipe-nofwd, iter-mul8, iter-mul1), writeback.out/memory.out identical, 0 mismatch | `results/lab2_1/difftest/difftest_summary.json`: 20 programs; variant_totals each programs_run=20, matched=20, mismatched=0; all comparisons match with no writeback_diff/memory_diff; difftest.py compares writeback.out & memory.out | PASS |
| lab2_1 independent audit | 0 BLOCKER / 0 MAJOR (1 MINOR, NOTE items) | `results/lab2_1/audit_report.md`: BLOCKER 0, MAJOR 0, MINOR 1 (F-01 HALT/illegal freeze, not triggered by 56 cases), NOTE 7 | PASS |
| lab2_1 cleanroom | 56/56, CPI exact, cases.csv byte-identical | `results/verify/cleanroom21_final/summary.json`: 56/56, mean_cpi=3.160133088038037 == baseline; README: per-case identical & cases.csv byte-identical | PASS |
| lab2_2 Xcelium | 10/10; C09 f1 / C10 f1 / C10 f2 = 1710/1710/1710 | `sim_P_OC1/sim.log`: 10 [PASS], 0 FAIL, `ALL TEST CASES PASSED (10/10)`, frames 1710/1710/1710 | PASS |
| lab2_2 VCS | 10/10, frame cycles identical (1710/1710/1710) | `results/lab2_2/vcs_check/README.txt` + `sim.log`: 10/10, all `[FRAME]` lines identical to `sim_P_OC1/sim.log`; 1710/1710/1710 | PASS |
| lab2_2 cleanroom | 10/10 | `results/verify/cleanroom22_final/README.txt` + `sim.log`: ALL TEST CASES PASSED (10/10), C09/C10 frames 1710 | PASS |
| lab2_2 audit | 0 BLOCKER / 0 MAJOR | `results/lab2_2/audit_report.md`: BLOCKER 0, MAJOR 0, MINOR 4 (F1–F4), NOTE 6 | PASS |
| Behavioral model validation | 5 geometries × P_OC 1–4 cycle-exact; 2220 random legal param sets; 120 frame protocol sequences; 40 resets | `results/lab2_2/audit_report.md` §2.3: all 5 public geometries × P_OC∈{1,2,3,4} passed; 2220 random legal parameter combinations; 5×P_OC 1–4 = 120 frames + 40 aborts | PASS |
| Variant audit verdicts | 6 PASS-with-tests + 3 PASS-with-notes, 0 SUSPECT | `results/lab2_2/audit_variants.md`: PASS-with-tests 6 (P_OC1/2/3, TK2/3/5), PASS-with-notes 3 (TK9, P_OC2_TK2, OVL), SUSPECT 0 | PASS |
| Waveform captions | Fig 3-1: window 1945–2004, stalls hold 0x34E=846 & 0x3AC=940, final handshake 1973; Fig 3-2: 05-loop cycles 21–60, bgt taken every 4 cycles, PC 0x10→0x4, 2-bubble penalty; Fig 3-3: 12-copy cycles 47–56, STORE 0xa→0x1008 cyc50, BUS_LOAD cyc51, response=2 cyc52, mem_stall_w cyc52–55, tag=2 returns 0xa cyc56 | `results/lab2_2/vcs_check/README.txt` (1945..2004, 846/940, edge 1973); `results/vcd/README.txt` (05-loop 21–60, redirect 23,27… target 0x4 flush next cycle; 12-copy 47–56 and cycle events) | PASS |
| Historical iteration record (§2.3) | first pass 39 pass / 17 fail; 39→40→47→48→56; specific PC/value examples (simplew 0x7c, 13-matrix 0x440 168≠42, objsort 0x148 0x683a8001, strcpyw 0x500); "第一次提交就过了全量 10/10" | No raw logs in local results/ or notes; cannot be independently recomputed. Internally consistent: 39+17=56; increments +1+7+1+8=+17 | NOT VERIFIABLE (historical; no contradiction found) |

## 5. Placeholder scan — PASS

- DSE tables (14 + 9 rows): 0 cells equal to `—`, `待补`, `TBD`, `PENDING`, `N/A`, `-`; no `[图缺失]` notes.
- Whole HTML: `待补` = 0, `TBD` = 0, `[图缺失` = 0; `—` occurs only once, in footer legend `未完成项以“—”标注`; `PENDING` occurs only once, in §4.1 `内置缺失项（PENDING）清单，本次为 0 项` (verified against `submission/Lab2_Report_team12/MANIFEST.txt`: 0 pending).
- `pipe-combo` row description is now filled (`四合一优化（alusub+bid+earlyld+nohaz）…`); figure labels are unique (图 3-1…3-4).

## 6. Discrepancy details & suggested fixes

- **D1 (substantive, §2.5 prose)**: `（后来把 earlyld、bid、nohaz、alusub 合在一起得到的 pipe-combo 同时支配了它们：面积 148249.76 µm²、CPI 2.8247）`. Under the report's own Pareto definition (area ≤ and CPI ≤, at least one strict), pipe-combo (148249.758 µm², 2.824732) dominates earlyld (150775.779, 2.966699), bid (150440.969, 3.056454) and nohaz (150444.150, 3.097330), but **not alusub** (147743.906 µm², 3.160133): pipe-combo's area is 505.852 µm² *larger*; neither dominates the other and both are on the Pareto front (both starred in the table and in the prose front list). Fix: "同时支配了 earlyld、bid、nohaz（alusub 面积更小、CPI 更高，二者同在前沿）".
- **D2 (minor, lab2_2 table P_OC3_TK5 description)**: `（尾步 4 个越界抽头掩码为 0）`. For `K_H·K_W=9, P_K=5`, the tail step `tbase=5` evaluates `t=5..9`: `t=5,6,7,8` are valid (4 taps) and only `t=9` is out of bounds (1 tap masked to 0 per channel; 3 of 15 multiplier lanes). `lab22_dse_analysis.md` §5(b): "P_K=5 每通道 2 步、第二步 4/5 有效（9/10）". Fix to `尾步 4/5 有效（1 个越界抽头掩码为 0）`.
- **D3 (minor, lab2_1 table iter-mul* descriptions + §2.5 prose)**: `MULQ 2/4/8/16/32/64 拍` and `用 64/MUL_BITS 拍`. These equal the RTL parameter `MUL_CYCLES = 64/MUL_BITS`, but `results/lab2_1/audit_variants.md` §4 and `ex_stage.v` latency trace show actual EX occupancy = `MUL_CYCLES + 2` cycles (extra vs baseline = `MUL_CYCLES + 1`): MUL_BITS=32→4 EX cycles (3 extra), 16→6 (5), 8→10 (9), 4→18 (17), 2→34 (33), 1→66 (65). Empirical check on `13-matrix` (3072 dynamic MULQ): Δcycles/3072 = 3.00 (mul32), 4.33, 8.33, 16.33, 32.33, 64.33 (mul1). Suggested wording: "MUL_CYCLES=64/MUL_BITS（MULQ 占用 EX 64/MUL_BITS+2 拍，额外 64/MUL_BITS+1 拍）" or label the numbers as "迭代 64/MUL_BITS 步".
- **D4 (minor, §3.5 周期模型验证)**: `（反压用例 C03/C06/C07 因停顿拍数更多，见各配置 sim.log）`. This holds for 8/9 configs, but `sim_P_OC3_TK2_OVL/sim.log` shows C03/C06/C07 frames = 303 cycles = the ideal value (0 inflation; `lab22_cycle_model.md` §4.3: CALC freeze cycles = 0). Suggested wording: add "（OVL 例外：反压被 CALC 阴影吸收，仍为 303 拍）".

## 7. Notes vs raw-source conflicts (transparency; not report errors)

- `report/notes/lab21_case_cpi_analysis.md` (lines 30, 118, 180) states "I-cache 32 行 × 8 B（ICACHE_IDX_BITS=5）". Raw given RTL: `cachemem.v` `cachemem128x64` has `data[127:0]`/`tags[127:0]`/`valids[127:0]`, and `icache.v` drives `current_index` as 7 bits from `proc2Icache_addr[31:3]` → **128 lines**; the `ICACHE_IDX_BITS/ICACHE_LINES` macros are defined but never referenced. The report's `128 行×8 B（cachemem128x64）` is correct; the note is inaccurate on this point.
- `report/notes/lab21_dse_analysis.md` (8 synthesized / 5 `待补`) and `report/notes/lab22_dse_analysis.md` (7/9 / 2 `待补`) are earlier snapshots. The report's 14 / 9 counts and all values match the current `dse_*/summary.json`; none of the notes' `待补` items remain in the report.
- `lab21_dse_analysis.md` says `dse_pipe-fwd/` has no `area.rpt`; it now exists (mtime 21:30). Not referenced by the report.

## 8. Summary statistics

- DSE table cells verified: lab2_1 14 rows × 8 checked fields = 112/112 PASS; lab2_2 9 rows × 11 checked fields = 99/99 PASS → **211/211 PASS, 0 table mismatches**.
- Config rows: 14/14 and 9/9 present; no missing/extra/duplicate.
- Pareto fronts independently recomputed: 7/7 (lab2_1) and 8/8 (lab2_2) matches, including star/blank markings and prose lists.
- Discrepancies: **4** total — 1 substantive (D1 dominance claim), 3 minor description/phrasing (D2, D3, D4).
- Placeholders in DSE tables: none.
- Historical §2.3 iteration claims: not independently verifiable from local raw artifacts (no contradiction found).
