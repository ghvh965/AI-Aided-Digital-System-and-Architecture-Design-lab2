# Independent recomputation: Pareto fronts & headline claims (lab2_1 + lab2_2)

- Scope: `report/lab2_report.html` vs raw `results/lab2_1/dse_*/summary.json` (+ `sim_*/summary.json`), `results/lab2_2/dse_*/summary.json` + `results/lab2_2/sim_*/sim.log` (+ `dse_*/frame_cycles.txt`).
- Method (independent of `report/build_report.py`): raw JSON / sim.log parsed directly; Pareto computed by exhaustive pairwise dominance check (`a` dominates `b` iff `a.x<=b.x and a.y<=b.y and (a.x<b.x or a.y<b.y)`); report HTML tables parsed with regex and compared **cell-by-cell** against recomputed values formatted with the report's display precision. No files modified except this one; no git commands run.
- Eligibility rule applied: functional pass (lab2_1: `functional_test=="passed_56_of_56"` + sim `all_passed==True, test_count==56`; lab2_2: sim.log `ALL TEST CASES PASSED (10/10)`, 10 distinct `[PASS] C01..C10`, 0 `[FAIL]`) **and** `timing_met==true` (lab2_1 also `eligible==true`, `eligibility_reasons==[]`).

---

## 1. Eligibility

| Lab | Configs with DSE summary | Eligible | Notes |
|---|---|---|---|
| lab2_1 | 14 | **14** | all `status=ok`, `passed_56_of_56`, `eligible=true`, `timing_met=true`; DSE `mean_cpi` == sim `mean_cpi` == arithmetic mean of 56 case CPIs (bit-exact, 14/14); `rtl_fingerprint` matches sim summary 14/14; `sim_pipe-fwd_vcs` is the same config as `pipe-fwd` (cross-check), not an extra candidate |
| lab2_2 | 9 | **9** | DSE summary has `functional_test="not_run_by_dse"` (no `eligible` field) -> eligibility confirmed from `sim_<cfg>/sim.log`: all 9 logs contain `ALL TEST CASES PASSED (10/10)`, 10 distinct PASS lines, 0 FAIL; all `timing_met=true`, identical `functional_params` {5x6x2, OUT_C=3, 3x3, S=1, PAD=1} |

---

## 2. Recomputed tables

### 2.1 lab2_1 (minimize area, mean_cpi; baseline = pipe-fwd)

| cfg | area um^2 | cells | slack ns | timing | mean_cpi | dArea | dCPI | Pareto |
|---|---:|---:|---:|---|---:|---:|---:|:--:|
| pipe-combo | 148,249.758 | 32996 | 12.356 | MET | 2.824731775 | -1.489% | -10.614% | ★ |
| pipe-earlyld | 150,775.779 | 34406 | 18.039 | MET | 2.966699148 | +0.189% | -6.121% | |
| pipe-bid | 150,440.969 | 34239 | 11.773 | MET | 3.056454164 | -0.033% | -3.281% | |
| pipe-nohaz | 150,444.150 | 34254 | 18.916 | MET | 3.097329666 | -0.031% | -1.987% | |
| pipe-alusub | 147,743.906 | 32774 | 19.194 | MET | 3.160133088 | -1.826% | 0.000% | ★ |
| pipe-fwd | 150,491.320 | 34294 | 18.944 | MET | 3.160133088 | 0.000% | 0.000% | |
| iter-mul32 | 149,609.926 | 33493 | 19.331 | MET | 3.254401350 | -0.586% | +2.983% | |
| iter-mul16 | 146,476.044 | 32663 | 19.361 | MET | 3.347305581 | -2.668% | +5.923% | ★ |
| pipe-nofwd | 148,890.615 | 33604 | 19.931 | MET | 3.545850784 | -1.064% | +12.206% | |
| iter-mul8 | 144,848.474 | 32208 | 19.354 | MET | 3.630777736 | -3.750% | +14.893% | ★ |
| iter-mul4 | 143,467.196 | 31775 | 19.356 | MET | 4.228927324 | -4.667% | +33.821% | ★ |
| serial | 145,943.806 | 32544 | 17.571 | MET | 4.996969954 | -3.022% | +58.125% | |
| iter-mul2 | 142,421.001 | 31479 | 19.336 | MET | 5.425226501 | -5.363% | +71.677% | ★ |
| iter-mul1 | 141,910.848 | 31388 | 19.352 | MET | 7.817824854 | -5.702% | +147.389% | ★ |

**Recomputed Pareto front (7):** `pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1`.
- Sorted by area ascending, the non-dominated staircase is: iter-mul1 (7.8178) -> iter-mul2 (5.4252) -> iter-mul4 (4.2289) -> iter-mul8 (3.6308) -> iter-mul16 (3.3473) -> pipe-alusub (3.1601) -> pipe-combo (2.8247); mean_cpi strictly decreases at every step.
- **Report front text (line 71):** "帕累托前沿为 pipe-combo、pipe-alusub、iter-mul16、iter-mul8、iter-mul4、iter-mul2、iter-mul1" -> **EXACT MATCH** (same set, 7 configs).
- **Report ★ marks (table):** ★ on pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1; no ★ on the other 7 -> **EXACT MATCH**.
- **Figure `assets/fig_lab21_pareto.png`:** red stars + dashed front line on exactly the same 7 points; `serial` plotted as non-star (correct) -> consistent.

**Dominance witnesses (recomputed):**

| dominated cfg | dominated by |
|---|---|
| serial (145,943.8; 4.9970) | iter-mul8 (144,848.5; 3.6308), iter-mul4 |
| pipe-nofwd (148,890.6; 3.5459) | iter-mul16, pipe-alusub, pipe-combo |
| iter-mul32 (149,609.9; 3.2544) | pipe-alusub, pipe-combo |
| pipe-bid (150,441.0; 3.0565) | pipe-combo |
| pipe-nohaz (150,444.2; 3.0973) | pipe-combo, pipe-bid |
| pipe-fwd (150,491.3; 3.1601) | pipe-alusub, pipe-combo, pipe-bid, pipe-nohaz |
| pipe-earlyld (150,775.8; 2.9667) | pipe-combo |

### 2.2 lab2_2 (minimize area, avg cycles of C09 f1 / C10 f1 / C10 f2; baseline = P_OC1)

| cfg | area um^2 | cells | slack ns | timing | C09 f1 | C10 f1 | C10 f2 | avg | dArea | dCyc | Pareto |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|:--:|
| P_OC3_TK9 | 95,090.133 | 37150 | 0.000 | MET | 150 | 150 | 150 | 150.0 | +569.731% | -91.228% | ★ |
| P_OC3_TK5 | 58,228.074 | 21674 | 0.000 | MET | 210 | 210 | 210 | 210.0 | +310.107% | -87.719% | ★ |
| P_OC3_TK3 | 39,591.946 | 13788 | 0.002 | MET | 270 | 270 | 270 | 270.0 | +178.851% | -84.211% | ★ |
| P_OC3_TK2_OVL | 33,151.360 | 11000 | 0.023 | MET | 303 | 303 | 303 | 303.0 | +133.489% | -82.281% | ★ |
| P_OC3_TK2 | 30,123.360 | 9827 | 0.521 | MET | 390 | 390 | 390 | 390.0 | +112.162% | -77.193% | ★ |
| P_OC3 | 18,146.982 | 5488 | 2.273 | MET | 630 | 630 | 630 | 630.0 | +27.811% | -63.158% | ★ |
| P_OC2_TK2 | 25,149.483 | 7995 | 0.005 | MET | 690 | 690 | 690 | 690.0 | +77.131% | -59.649% | |
| P_OC2 | 16,009.644 | 4610 | 2.441 | MET | 1170 | 1170 | 1170 | 1170.0 | +12.758% | -31.579% | ★ |
| P_OC1 | 14,198.258 | 3896 | 2.467 | MET | 1710 | 1710 | 1710 | 1710.0 | 0.000% | 0.000% | ★ |

**Recomputed Pareto front (8):** `P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1` (all configs except P_OC2_TK2).
- Sorted by area ascending, the staircase is: P_OC1 (1710) -> P_OC2 (1170) -> P_OC3 (630) -> P_OC3_TK2 (390) -> P_OC3_TK2_OVL (303) -> P_OC3_TK3 (270) -> P_OC3_TK5 (210) -> P_OC3_TK9 (150). P_OC2_TK2 (25,149.483; 690) is skipped: **dominated by P_OC3 (18,146.982; 630)** (both metrics strictly better).
- **Report front text (line 103):** "P_OC3_TK9、P_OC3_TK5、P_OC3_TK3、P_OC3_TK2_OVL、P_OC3_TK2、P_OC3、P_OC2、P_OC1" -> **EXACT MATCH** (same set, 8 configs).
- **Report ★ marks (table):** ★ on those 8; P_OC2_TK2 has no ★ -> **EXACT MATCH**.
- **Figure `assets/fig_lab22_pareto.png`:** red stars + dashed front on exactly those 8 points; P_OC2_TK2 is a plain blue dot (correct) -> consistent.

---

## 3. Cell-by-cell table audit (all 14 + 9 rows, independent recompute)

- lab2_1 DSE table: 14 rows x 8 checked columns (area, cells, slack, timing, mean_cpi, area Δ, CPI Δ, Pareto ★) = **112/112 cells match, 0 mismatches**; no missing/extra rows; row order matches report.
- lab2_2 DSE table: 9 rows x 11 checked columns (area, cells, slack, timing, C09 f1, C10 f1, C10 f2, avg cycles, area Δ, cycle Δ, Pareto ★) = **99/99 cells match, 0 mismatches**; no missing/extra rows; `dse_<cfg>/frame_cycles.txt` average agrees with sim.log average for all 9 configs.
- Also cross-checked: each `dse_<cfg>/summary.csv` agrees with `summary.json` (no diffs).
- Display-rounding notes (not data errors): `pipe-bid` area is 50.351 um^2 (-0.0335%) and `pipe-nohaz` area is 47.170 um^2 (-0.0313%) below baseline; the report renders both as `-0.0%`, which is a faithful 1-dp rounding of a negative delta.

---

## 4. Headline deltas & narrative claims (good vs wrong)

### 4.1 Verified TRUE

| Claim (report location) | Report says | Recomputed | Status |
|---|---|---|---|
| 2.5 conclusion (line 71) | 最低 CPI: pipe-combo, mean CPI = 2.824732 | pipe-combo 2.824731775 (min of 14) | GOOD |
| 2.5 conclusion (line 71) | 最小面积: iter-mul1, 141,910.8 um^2 | iter-mul1 141,910.848 (min of 14) | GOOD |
| 2.5 table pipe-combo | area Δ -1.5%, CPI Δ -10.6% | -1.489%, -10.614% | GOOD |
| 2.5 table / task: pipe-earlyld | +0.2% area, -6.1% CPI | +0.189%, -6.121% (task's -6.12% OK) | GOOD |
| 2.5 table / task: pipe-bid | -0.0% area, -3.3% CPI | -0.033%, -3.281% (task's -3.28% OK) | GOOD |
| 2.5 table / task: pipe-nohaz | -0.0% area, -2.0% CPI | -0.031%, -1.987%; area is 47.170 um^2 smaller than baseline (task's "小47" OK) | GOOD |
| 2.5 table / task: iter-mul1 | area -5.7% | -5.702% (task's -5.70% OK) | GOOD |
| 2.5 (1) prose | nohaz / bid CPI 下降约 2.0% / 3.3% | 1.987% / 3.281% | GOOD (numbers) |
| 2.5 (2) prose | iter-mul1 CPI≈7.82 -> iter-mul32≈3.25; MUL_BITS 越小面积越低 | 7.8178 -> 3.2544; areas 149,609.9 -> 146,476.0 -> 144,848.5 -> 143,467.2 -> 142,421.0 -> 141,910.8 (monotone) | GOOD |
| 2.5 (3) prose | pipe-alusub 保持 CPI 逐例不变 | mean CPI bit-identical to pipe-fwd; all 56 cases identical cycles/instructions/CPI | GOOD |
| 2.4 prose | baseline mean CPI 3.160133088; 总指令数 169,659; 4 例非法指令终止; 00-halt CPI=10; top-10 CPI 占比约 34%; 03-mult-add-parallel 40115 cycles | 3.160133088; 169,659; terminal_status=3 x4; 10.0; 34.27%; 40,115 cycles | GOOD |
| 2.4 / 4.3 prose | VCS 56/56 mean CPI 3.160133088038037 逐位一致 | `sim_pipe-fwd_vcs/summary.json`: 56 cases identical per-case, mean_cpi bit-identical, fingerprints equal | GOOD |
| 3.5 conclusion (line 103) | 最小面积: P_OC1 14,198.3 um^2; 最快周期: P_OC3_TK9 平均 150.0 | P_OC1 14,198.258; P_OC3_TK9 150.0 | GOOD |
| 3.5 table: P_OC3_TK2/TK3/TK5/TK9/P_OC2_TK2/OVL/P_OC3/P_OC2/P_OC1 | all area/cells/slack/C09/C10/C10/avg/Δ columns | see section 2.2; 0 mismatches | GOOD |
| 3.5 (3) prose / task: OVL | 390->303, -22.3%, 面积代价很小 (+10%) | cycles -22.308% (303 vs 390); area +10.052% (33,151.36 vs 30,123.36) | GOOD |
| 3.5 (2) prose | 寄存器缓冲约 912 个存储触发器 | xmem 5*6*2*8=480 + wmem 3*3*3*2*8=432 = 912 bits | GOOD |
| 3.5 (5) prose / task: TK3/TK5 slack | 0.002 / 0.000 | TK3 0.002, TK5 0.000 (also TK9 0.000, OVL 0.023, P_OC2_TK2 0.005, P_OC3 2.273) | GOOD |
| 3.5 (5) prose | P_K 增大 slack 急剧收窄; 15~27 个并行乘法器 | 0.521 -> 0.002 -> 0.000 (-> 0.000); 5x3=15, 9x3=27 | GOOD (direction/qualitative) |
| 3.4 prose / 4.3 prose | P_OC=1 三帧均为 1710; VCS 10/10 且帧周期 1710/1710/1710 | sim_P_OC1 1710/1710/1710; `results/lab2_2/vcs_check/README.txt`: 10/10, C09 f1/C10 f1/C10 f2 = 1710 | GOOD |
| 3.5 cycle model measured values | P_OC1 1710, P_OC2 1170, P_OC3 630, TK2 390, TK3 270, TK5 210, TK9 150, P_OC2_TK2 690, OVL 303 "全部与实测值逐一吻合" | all 9 match measured exactly | GOOD |

### 4.2 WRONG (see Findings)

| Claim (report location) | Report says | Recomputed | Status |
|---|---|---|---|
| 3.5 (5) 时序瓶颈 (line 104) | TK2 slack **+1.68 ns** -> TK3 +0.002 -> TK5 0.000 | TK2 worst_slack_ns = **0.521 ns** (0.521 -> 0.002 -> 0.000) | **WRONG (F1)** |
| 2.5 结论与取舍 (4) (line 72) | serial 是"最小面积"极端点, CPI≈5.0 | serial area 145,943.8 um^2 is NOT minimum (iter-mul1 141,910.8); serial is dominated by iter-mul8 (144,848.5; 3.6308) and iter-mul4; not on front. CPI≈5.0 is correct | **WRONG (F2)** |
| 3.5 周期模型验证 (line 102) | `P_OC1 = 30×(18+1)=1710` | 30x19 = 570 != 1710; missing G=ceil(3/1)=3 groups/spatial pos: 30x3x19 = 1710 (measured 1710 OK) | **WRONG formula (F3)** |

---

## 5. Findings (severity, location, expected, got, exact replacement)

### F1 — MAJOR (numeric error in prose; contradicts raw data and report's own table)
- Location: `report/lab2_report.html` line 104, section 3.5, paragraph (5) 时序瓶颈.
- Expected: `（TK2:+0.521 ns → TK3:+0.002 ns → TK5:0.000 ns）` (raw: `results/lab2_2/dse_P_OC3_TK2/summary.json` -> `worst_slack_ns: 0.521`; table row P_OC3_TK2 also shows `0.521`).
- Got: `（TK2:+1.68 ns → TK3:+0.002 ns → TK5:0.000 ns）`.
- Exact replacement: replace `TK2:+1.68 ns` with `TK2:+0.521 ns` in that sentence (full old string `（TK2:+1.68 ns → TK3:+0.002 ns → TK5:0.000 ns）` -> `（TK2:+0.521 ns → TK3:+0.002 ns → TK5:0.000 ns）`).
- Note: `1.68` exists nowhere in the lab2_2 DSE summaries/logs (TK2 worst_slack is 0.521); TK3 0.002, TK5 0.000, TK9 0.000 are all correct, so only the TK2 figure is wrong.
- Note: the current `report/build_report.py` (mtime 21:35:33, newer than the HTML 21:30:39) already contains corrected prose ("P_OC3 还有 2.273 ns，TK2 只剩 0.521 ns，TK3 是 0.002 ns，TK5/TK9 直接 0.000 ns"), i.e. the HTML/PDF is stale relative to the generator template. Regenerating fixes F1 — but NOT F2/F3 below (see notes there).

### F2 — MODERATE (false prose claim; contradicts the table, the figure, the notes and the conclusion in the same section)
- Location: `report/lab2_report.html` line 72, section 2.5 结论与取舍, item (4).
- Expected: serial is NOT the minimum-area point and is not on the Pareto front (area 145,943.806 um^2 > iter-mul1 141,910.848, iter-mul2 142,421.001, iter-mul4 143,467.196, iter-mul8 144,848.474; dominated by iter-mul8 and iter-mul4; correct ★ = none; the report's own conclusion on line 71 says "最小面积配置：iter-mul1"; `report/notes/lab21_dse_analysis.md:101` also says serial "既不是最小面积，也不是最低 CPI").
- Got: `(4) <b>串行多周期核</b>（serial）省去四组流水寄存器与转发网络，是“最小面积”极端点，CPI≈5.0。`
- Exact replacement:
  `(4) <b>串行多周期核</b>（serial）省去四组流水寄存器与转发网络，CPI≈5.0（4.9970），但面积 145,943.8 µm² 并非最小（大于 iter-mul1/mul2/mul4/mul8，且被 iter-mul8 支配），不在帕累托前沿上。`
- Note: the newer (unrun) `report/build_report.py` line 342 still repeats the error in different words ("serial 去掉流水寄存器和转发网络，是面积最小的一端，不过 CPI 到了 5.0 左右。"), so simply regenerating the HTML from the current template would NOT fix this; the sentence in `build_report.py` must be fixed first.

### F3 — MINOR (arithmetic error in cycle-model formula; measured value itself is correct)
- Location: `report/lab2_report.html` line 102, section 3.5 周期模型验证.
- Expected: `P_OC1 = 30×3×(18+1)=1710` (30 spatial positions x G=ceil(OUT_C/P_OC)=3 groups x (18 CALC + 1 EMIT) = 1710; measured avg = 1710.0).
- Got: `P_OC1 = 30×(18+1)=1710` (evaluates to 30 x 19 = 570, not 1710).
- Exact replacement: `P_OC1 = 30×(18+1)=1710` -> `P_OC1 = 30×3×(18+1)=1710`. (All other equations in that paragraph are arithmetically correct: P_OC2 30x20+30x19=1170, P_OC3 30x21=630, TK2 30x13=390, TK3 30x9=270, TK5 30x7=210, TK9 30x5=150, P_OC2_TK2 30x23=690, OVL 30x10+3=303.)
- Note: the same formula typo is present in current `report/build_report.py` line 373 (would survive regeneration).

### F4 — MINOR (display rounding nit; no raw-data error)
- Location: `report/lab2_report.html` line 68, lab2_1 table cells `面积 Δ` for `pipe-bid` and `pipe-nohaz`.
- Expected/actual: pipe-bid = -50.351 um^2 (-0.0335%), pipe-nohaz = -47.170 um^2 (-0.0313%); report renders both as `-0.0%` (wrong-looking negative zero, though mathematically the 1-dp rounding of the delta). If desired, show 2 dp (`-0.03%`) or an absolute delta column. Not a data mismatch against raw JSON.

### F5 — LOW (figure numbering duplicate in HTML)
- Location: `report/lab2_report.html` line 92 (`图 3-2 lab2_1 波形（05-loop…）`) and line 101 (`图 3-2 lab2_2 面积–平均周期散点与帕累托前沿（★）`) — two figures share "图 3-2" (and lab2_2 section mixes lab2_1 waveform figures into 图 3-1..3-3). Suggested: renumber the lab2_2 Pareto figure as `图 3-4` (the newer `build_report.py` line 372 already uses `图 3-4`).

### F6 — LOW (qualitative wording overstatement; numeric parts correct)
- Location: `report/lab2_report.html` line 72, section 2.5 item (1): "取消 load-use 气泡（pipe-nohaz）与分支提前到 ID（pipe-bid）以极小面积代价明显降低 CPI（CPI 分别下降约 2.0% / 3.3%），是最“划算”的性能改进方向".
- The CPI numbers (-1.987% / -3.281%) and area costs (-47.2 / -50.4 um^2) are correct, but "最划算" is contradicted in a strict 2-objective sense by pipe-combo (-10.61% CPI at -1.49% area) and pipe-earlyld (-6.12% CPI at +0.19% area), both strictly better than bid/nohaz in both dimensions (pipe-combo dominates both). Qualitative only; optionally reword to "以极小面积代价明显降低 CPI（CPI 分别下降约 2.0% / 3.3%）" without the superlative.

---

## 6. Verdict

**PASS on all computable/table facts; 2 prose errors + 1 formula typo require text fixes before the HTML is final.**

- Recomputing from raw JSONs/sim.logs independently reproduces **both Pareto fronts exactly** as stated in the report (lab2_1: 7 points `pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1`; lab2_2: 8 points `P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1`), the ★ marks in both tables, the two Pareto figures, the eligibility lists (14/14 and 9/9), the min-CPI / min-area / fastest-cycle statements, and **every numeric cell of all 14 + 9 table rows (211/211 cells, 0 mismatches)**.
- Remaining defects are in free-text prose only:
  1. **F1 (must fix):** 3.5 (5) "TK2:+1.68 ns" -> "TK2:+0.521 ns" (currently also present in the generated HTML/PDF; already correct in the newer, unrun `build_report.py`).
  2. **F2 (should fix):** 2.5 (4) calls `serial` the "最小面积" extreme point -> false (min area is iter-mul1; serial is dominated by iter-mul8/iter-mul4, off the front); fix in HTML and also in `build_report.py` line 342.
  3. **F3 (should fix):** 3.5 cycle model `P_OC1 = 30×(18+1)=1710` -> `30×3×(18+1)=1710`; also in `build_report.py` line 373.
  4. Minor: F4 "-0.0%" display for pipe-bid/pipe-nohaz area delta; F5 duplicate "图 3-2"; F6 "最划算" superlative wording.
- No numeric mismatch was found between the report's tables, its front sets, its ★ marks and the raw results. The only wrong numeric claim in prose is the TK2 slack (+1.68 vs 0.521); all other requested checks ("pipe-nohaz 面积比基线小47" = 47.17 um^2 TRUE, "OVL 面积 +10% / 周期 -22.3%" = +10.05% / -22.31% TRUE, "TK3/TK5 slack 0.002/0.000" TRUE, cycle-model measured values TRUE) check out.
