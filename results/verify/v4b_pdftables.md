# v4b — Direct PDF-table audit (final `report/Lab2_Report_team12.pdf`)

Scope: parse the DSE tables and the §2.3 root-cause table **directly from the final PDF**
(no HTML), reconcile every cell against the raw result artifacts, and check row counts,
ordering, Pareto stars, footers and section sequence.

- Target: `report/Lab2_Report_team12.pdf`
- SHA-256 measured: `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` — **matches** expected.
- Pages: **12**. Metadata: title `Lab 2 实验报告（第 12 组）`, creator `report/build_report.py`, producer `Skia/PDF m159`.
- Tooling: Python 3.14.4, PyMuPDF **1.27.2.3** (MuPDF 1.27.2). `page.find_tables()` available and used on every page.
- Only file written by this audit: this file.

## 1. Method

1. `page.find_tables()` found exactly 4 ruled tables in the document:
   - p2: 5 rows × 5 cols (§2.3 root-cause table)
   - p4: 13 rows × 10 cols (lab2_1 DSE table, header + 12 data rows)
   - p5: 3 rows × 10 cols (lab2_1 DSE table continuation, repeated header + 2 data rows; placed at top of page, bbox y 45.5–187.7)
   - p9: 10 rows × 13 cols (lab2_2 DSE table, header + 9 data rows)
   - No other tables on p1, p3, p6–p8, p10–p12.
2. Each cell was reconstructed by assigning `page.get_text("words")` tokens (by token centre) to the
   `find_tables()` cell rectangles and joining them line-by-line. This was cross-checked against the plain
   `page.get_text("text")` stream. (A naive `get_text(clip=cell_rect)` was rejected because on p9 the
   right-aligned `单元数` tokens 37150/21674/13788/11000 overhang their nominal cell border by 1.48 pt and
   bleed a leading digit into clipped slack-cell text; word-centre assignment gives the true cells.)
3. Raw references used:
   - lab2_1: `results/lab2_1/dse_<cfg>/summary.json` (area, cell_count, worst_slack_ns, timing_met,
     mean_cpi, eligible, rtl_fingerprint) + `results/lab2_1/sim_<cfg>/summary.json` (mean_cpi,
     all_passed, rtl_fingerprint) + `area.rpt` / `timing.rpt` for exact unrounded values.
   - lab2_2: `results/lab2_2/dse_<cfg>/summary.json` + `frame_cycles.txt` + `area.rpt` / `timing.rpt`,
     and `results/lab2_2/sim_<cfg>/sim.log` (`[FRAME]` C09 f1 / C10 f1 / C10 f2, `ALL TEST CASES PASSED (10/10)`).
4. Expected cell strings were recomputed from raw values in the same formats the table uses:
   area `{:,.1f}`, cells integer, slack `{:.3f}`, timing `MET`, CPI `{:.6f}`, average cycles `{:.1f}`,
   Δ% = `(x - baseline)/baseline*100` with `{:.2f}%` (baseline `0.00%`), Pareto `★` iff the config is
   non-dominated in (area, metric) minimisation over the eligible set.

Raw-source sanity checks (all passed before reconciliation):
- lab2_1: all 14 `dse_*` are `status=ok`, `eligible=true`, `passed_56_of_56`, `timing_met=true`, `clock_period_ns=30.0`;
  for every config `dse.mean_cpi == sim.mean_cpi` and `dse.rtl_fingerprint == sim.rtl_fingerprint`; all `sim_*` `all_passed=true`, `test_count=56`.
- lab2_2: all 9 `dse_*` are `status=ok`, `timing_met=true`, `clock_period_ns=10.0`; for every config the three
  `[FRAME]` cycles in `frame_cycles.txt` equal those in `sim_<cfg>/sim.log`, their mean equals `average = ...`
  in `frame_cycles.txt`, and `sim_<cfg>/sim.log` contains `ALL TEST CASES PASSED (10/10)`.
  `sim_P_OC3_TK9/sim.log` contains an xmelab `*W,BNDMEM` warning from the given testbench, but still ends in 10/10 PASS.

## 2. lab2_1 DSE table (p4 rows 1–12 + p5 rows 13–14)

Header p4 = Header p5 (exact): `配置 | 微架构说明 | 面积 µm² | 单元数 | 最差裕量 ns | 时序 | 平均 CPI | 面积 Δ | CPI Δ | Pareto`.
Data rows: p4 = 12, p5 = 2 → **14 total**, 14 unique configs = exact set of the 14 `results/lab2_1/dse_*` directories.

Baseline (pipe-fwd): area 150491.320 µm², mean CPI 3.160133088038037.
Recomputed Pareto front (minimise area and CPI; all 14 eligible): pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1 (7 configs).

All 14 rows × 10 columns were compared cell-by-cell against raw. Result: **0 mismatches**. Full grid read from the PDF:

| # | 配置 | 面积 µm² | 单元数 | 最差裕量 ns | 时序 | 平均 CPI | 面积 Δ | CPI Δ | Pareto | vs raw |
|---|------|---------:|-------:|------------:|:---:|---------:|-------:|------:|:------:|:------:|
| 1 (p4) | pipe-combo | 148,249.8 | 32996 | 12.356 | MET | 2.824732 | -1.49% | -10.61% | ★ | OK |
| 2 (p4) | pipe-earlyld | 150,775.8 | 34406 | 18.039 | MET | 2.966699 | 0.19% | -6.12% | | OK |
| 3 (p4) | pipe-bid | 150,441.0 | 34239 | 11.773 | MET | 3.056454 | -0.03% | -3.28% | | OK |
| 4 (p4) | pipe-nohaz | 150,444.1 | 34254 | 18.916 | MET | 3.097330 | -0.03% | -1.99% | | OK (see note a) |
| 5 (p4) | pipe-alusub | 147,743.9 | 32774 | 19.194 | MET | 3.160133 | -1.83% | 0.00% | ★ | OK |
| 6 (p4) | pipe-fwd | 150,491.3 | 34294 | 18.944 | MET | 3.160133 | 0.00% | 0.00% | | OK |
| 7 (p4) | iter-mul32 | 149,609.9 | 33493 | 19.331 | MET | 3.254401 | -0.59% | 2.98% | | OK |
| 8 (p4) | iter-mul16 | 146,476.0 | 32663 | 19.361 | MET | 3.347306 | -2.67% | 5.92% | ★ | OK |
| 9 (p4) | pipe-nofwd | 148,890.6 | 33604 | 19.931 | MET | 3.545851 | -1.06% | 12.21% | | OK |
| 10 (p4) | iter-mul8 | 144,848.5 | 32208 | 19.354 | MET | 3.630778 | -3.75% | 14.89% | ★ | OK |
| 11 (p4) | iter-mul4 | 143,467.2 | 31775 | 19.356 | MET | 4.228927 | -4.67% | 33.82% | ★ | OK |
| 12 (p4) | serial | 145,943.8 | 32544 | 17.571 | MET | 4.996970 | -3.02% | 58.13% | | OK |
| 13 (p5) | iter-mul2 | 142,421.0 | 31479 | 19.336 | MET | 5.425227 | -5.36% | 71.68% | ★ | OK |
| 14 (p5) | iter-mul1 | 141,910.8 | 31388 | 19.352 | MET | 7.817825 | -5.70% | 147.39% | ★ | OK |

Checks on this table:
- Area: 13/14 equal to exact half-up 1-decimal rounding of `area.rpt`/`summary.json`; only pipe-nohaz is a decimal tie (note a).
  `area.rpt` totals and `cell_count` also independently match `summary.json` and the PDF for all 14 rows.
- 单元数, 最差裕量, 时序: all 14 match `summary.json`; slack also matches `timing.rpt` `Path 1: MET (NNNNN ps)` (`MET` on all 14).
- 平均 CPI: all 14 match `sim_<cfg>/summary.json` `mean_cpi` to the shown 6 decimals (and equal `dse` mean_cpi).
- 面积 Δ / CPI Δ: all 28 percentages match exact-decimal recomputation to 2 decimals (no sign or column swaps).
- Pareto: 7 stars exactly on {pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1};
  all 7 non-front configs blank. Matches recomputed non-dominated set; no missing/extra star.
- Row order: strictly matches sort by mean CPI ascending; the only tie (3.160133 for pipe-alusub and pipe-fwd)
  is ordered by smaller area first. Sequence 2.824732 → 7.817825 is monotonic non-decreasing.
- 微架构说明 column: non-empty in all 14 rows; extracted cleanly (identifiers `MUL_BITS`, `MUL_CYCLES`, `load_use_stall`,
  `wb_hold`, `id_ex/ex_mem`, `S_IF→S_EX→[S_MEM]→S_WB` intact in the page text stream). Implied formulas
  (MUL_CYCLES = 64/MUL_BITS, MULQ cycles = MUL_CYCLES+2) are internally consistent for mul1/2/4/8/16/32.

## 3. lab2_2 DSE table (p9 rows 1–9)

Header: `配置 | 说明 | 面积 µm² | 单元数 | 最差裕量 ns | 时序 | C09 f1 | C10 f1 | C10 f2 | 平均周期 | 面积 Δ | 周期 Δ | Pareto`.
Data rows: **9**, 9 unique configs = exact set of the 9 `results/lab2_2/dse_*` directories.

Baseline (P_OC1): area 14198.258 µm², average 1710.00 cycles.
Recomputed Pareto front (minimise area and average cycles): P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL,
P_OC3_TK2, P_OC3, P_OC2, P_OC1 (8 configs; P_OC2_TK2 is dominated by P_OC3: 25,149.5 > 18,147.0 µm² and 690 > 630 cycles).

All 9 rows × 13 columns compared cell-by-cell against raw. Result: **0 mismatches**.

| # | 配置 | 面积 µm² | 单元数 | 最差裕量 ns | 时序 | C09 f1 | C10 f1 | C10 f2 | 平均周期 | 面积 Δ | 周期 Δ | Pareto | vs raw |
|---|------|---------:|-------:|------------:|:---:|------:|------:|------:|--------:|-------:|-------:|:------:|:------:|
| 1 | P_OC3_TK9 | 95,090.1 | 37150 | 0.000 | MET | 150 | 150 | 150 | 150.0 | 569.73% | -91.23% | ★ | OK |
| 2 | P_OC3_TK5 | 58,228.1 | 21674 | 0.000 | MET | 210 | 210 | 210 | 210.0 | 310.11% | -87.72% | ★ | OK |
| 3 | P_OC3_TK3 | 39,591.9 | 13788 | 0.002 | MET | 270 | 270 | 270 | 270.0 | 178.85% | -84.21% | ★ | OK |
| 4 | P_OC3_TK2_OVL | 33,151.4 | 11000 | 0.023 | MET | 303 | 303 | 303 | 303.0 | 133.49% | -82.28% | ★ | OK |
| 5 | P_OC3_TK2 | 30,123.4 | 9827 | 0.521 | MET | 390 | 390 | 390 | 390.0 | 112.16% | -77.19% | ★ | OK |
| 6 | P_OC3 | 18,147.0 | 5488 | 2.273 | MET | 630 | 630 | 630 | 630.0 | 27.81% | -63.16% | ★ | OK |
| 7 | P_OC2_TK2 | 25,149.5 | 7995 | 0.005 | MET | 690 | 690 | 690 | 690.0 | 77.13% | -59.65% | | OK |
| 8 | P_OC2 | 16,009.6 | 4610 | 2.441 | MET | 1170 | 1170 | 1170 | 1170.0 | 12.76% | -31.58% | ★ | OK |
| 9 | P_OC1 | 14,198.3 | 3896 | 2.467 | MET | 1710 | 1710 | 1710 | 1710.0 | 0.00% | 0.00% | ★ | OK |

Checks on this table:
- Area: all 9 equal exact half-up 1-decimal rounding of `area.rpt` and `summary.json`; cell counts match `area.rpt` and `summary.json`.
- 最差裕量 / 时序: all 9 match `summary.json` and `timing.rpt` `Path 1: MET (N ps)` (TK5/TK9 = 0 ps → 0.000, TK3 0.002, OVL 0.023).
- C09 f1 / C10 f1 / C10 f2: all 27 frame cells equal `frame_cycles.txt` AND the `[FRAME]` lines in `sim_<cfg>/sim.log`;
  平均周期 agrees with `average = ...` and with the 3-frame mean.
- 面积 Δ / 周期 Δ: all 18 percentages match exact-decimal recomputation against P_OC1 (no swapped/mis-assigned values).
- Pareto: 8 stars on all rows except P_OC2_TK2 (blank). Matches recomputed front and the narrative list on p10.
- Row order: matches sort by 平均周期 ascending (150, 210, 270, 303, 390, 630, 690, 1170, 1710) — monotonic.
  Note the table is *not* area-sorted (P_OC3_TK2 30,123.4 appears before P_OC3 18,147.0 etc.); its order is the cycles-sorted order.
- 说明 column: non-empty in all 9 rows, identifiers/tokens intact (`P_OC=3，P_K=5`, `t=ky·K_W+kx`, `OUT_C=3`, `×`, `·`);
  multiplier-per-cycle figures (27/15/9/6/6/3/4/2/1) and `ceil(9/P_K)` step counts are self-consistent with P_OC×P_K.

## 4. §2.3 root-cause table (p2)

`find_tables()` gives 5 rows × 5 cols = header + **4 data rows**, all on page 2, no row split across pages.
Header: `# | 现象与定位证据 | 根因 | 修复 | 通过数`.
All 4 rows are complete (no empty cells, no truncated text); `#` = 1,2,3,4; `通过数` labels in order:
**39→40, 40→47, 47→48, 48→56** (continuous chain 39 → 56; increments +1, +7, +1, +8 = +17).
Row summary as extracted from the PDF:
1. simplew PC=0x7c fetched instruction word at 0xb4 → wrong-path fill writes cachemem → fix: record accepted line/tag, allow `cachemem wr_en` only on matching line → 39→40
2. 13-matrix PC=0x440 mulq 168≠42 → consumer frozen in EX by `mem_stall_w`, MEM/WB forwarding stale after producer's WB cycle → fix: add `wb_hold` → 40→47
3. objsort PC=0x148 `0x683a8001` (Ra=1, Rb=26, fn2=1) → fn2=1 treated as no-link ret; 0x1a group is "target=Rb, link if Ra≠r31" → fix: unified 0x1a decode (`link_inst`) → 47→48
4. strcpyw PC=0x500 `LDQ r3,-40(r15)` reads 0 (expected 0xc020), spurious STORE 0x7fc8 → stale IF/ID control bits during fetch-miss bubble; mem_stage issued false access → fix: mask controls on `if_id_valid_inst=0`, gate `rd/wr_mem` with `ex_mem_valid_reg` → 48→56

Text cross-check: p2 body says "39 过 17 挂" (39+17=56 ✓) and "通过数从 39 一路走到 56" ✓; labels render
correctly (arrow `→`, `≠`, `“”`, `×`, `µ` all present; no missing glyphs). Identifiers in the table
(`wb_hold`, `cachemem wr_en`, `mem_stall_w`, `link_inst`, `if_id_valid_inst`, `ex_mem_valid_reg`, `rd/wr_mem`)
also appear intact in the extracted page text (inline-code spans sit on a slightly different baseline, so
line-grouping prints them out of visual order in a naive word sort, but the rendered PDF text stream order is correct).
Caveat: the intermediate pass counts (39→40→47→48→56) are an author-reported historical iteration record;
no archived failing-run logs exist in `results/` to replay them (consistent with earlier audits). They are
internally consistent and end at the verified 56/56 baseline.

## 5. Footers, TOC and section sequence

- Footer: every page 1–12 contains exactly the string `第 N 页 / 共 12 页` with N = 1..12 in order,
  rendered as a real footer (text line bbox y ≈ 810.2–819.2 pt on 841.9 pt page height, horizontally centred at x = 297.5 = page mid). No missing/duplicated/mis-numbered footer.
- TOC: the PDF has **no TOC page** and **no PDF outline/bookmarks** (`doc.get_toc() == []`); the only occurrences of
  "目录" are "运行目录" / "目录名" inside §4.2. (Nothing to be inconsistent with.)
- Section sequence (from font-size/bold heading spans), strictly ascending by page:
  p1: `1. 概述与 AI 协作方式`, `2. lab2_1：Alpha 子集 5 级流水 CPU`, `2.1 指令集与编码`, `2.2 微架构（基线 pipe-fwd）`;
  p2: `2.3 AI 生成与修改过程（迭代记录）`;
  p3: `2.4 全量测试结果`;
  p4: `2.5 设计空间探索（面积 vs 平均 CPI）`;
  p6: `3. lab2_2：参数化二维卷积加速核`, `3.1 计算规则与接口时序`, `3.2 架构`, `3.3 AI 生成与验证`;
  p7: `3.4 全量功能测试结果与波形`;
  p9: `3.5 设计空间探索（面积 vs 平均周期数）`;
  p11: `4. 交付物、验证与复现`, `4.1 提交包内容（Lab2_Report_team12.zip）`, `4.2 复现命令（XLAB 节点）`, `4.3 验证汇总`.
  No gaps, duplicates or out-of-order headings; all subsections 2.1–2.5, 3.1–3.5, 4.1–4.3 present.
- Garbled-glyph scan: no U+FFFD, no private-use-area codepoints, no tofu boxes in any page text.

## 6. Issues / notes

No cell mismatch, no missing or extra Pareto star, no cross-row/cross-column mis-assignment, no garbled table
text, and no row-count or ordering defect was found. Three non-blocking observations:

- **(a) NOTE — decimal-tie rounding (pipe-nohaz area).** `area.rpt`/`summary.json` give 150444.150 µm² exactly;
  the PDF prints `150,444.1`. Python `f"{150444.15:,.1f}"` yields `.1` because the binary float is slightly below
  the tie, whereas exact decimal half-up (or half-even) rounding would give `150,444.2`. Difference is 0.05 µm²
  (≈3×10⁻⁷ relative); the same value feeds the printed area Δ (-0.03%), which is unaffected. Transcription is
  faithful to the summary JSON; only the tie-break convention differs.
- **(b) NOTE — tight column width on p9.** In lab2_2 rows 1–4 the `单元数` tokens `37150`, `21674`, `13788`, `11000`
  extend ~1.48 pt past the nominal column boundary (x 296.81 → 298.29 pt). The table is borderless; the next
  column's text starts at x 303.85 pt, so there is no overlap or clipping — purely a cell-width tightness.
  (This is what makes naive rect-clipped extraction show "00.000"/"40.000"/"80.002"/"00.023"; the real cells are
  0.000 / 0.000 / 0.002 / 0.023, confirmed by word-centre assignment, page text order and raw `timing.rpt`.)
- **(c) NOTE — §2.3 historical progression.** The 4-row table itself is complete and the labels 39→40, 40→47,
  47→48, 48→56 are internally consistent with the narrative and end at the verified 56/56; the intermediate
  counts are not independently replayable from archived raw results.

## 7. Verdict

**PASS** — final PDF (sha256 `7a8b05ff…dd31d`, 12 pages) tables parsed directly with PyMuPDF `find_tables()`:
lab2_1 DSE table = 14 data rows (12 on p4 + 2 on p5 with repeated identical header) × 10 cols, lab2_2 DSE table =
9 data rows × 13 cols, §2.3 table = 4 data rows × 5 cols. Every config, area, cell count, slack, timing flag,
frame cycle / mean CPI, Δ%, and Pareto star reconciles exactly with `results/lab2_1` and `results/lab2_2`
raw artifacts; ordering matches sorted order; all 12 footers present; section sequence 1→2→2.1–2.5→3→3.1–3.5→4→4.1–4.3 is intact.
Only notes: (a) pipe-nohaz area decimal-tie prints 150,444.1 vs exact half-up 150,444.2; (b) minor 1.48 pt
text overhang in 4 p9 `单元数` cells (no overlap); (c) §2.3 intermediate pass counts are a historical record.
