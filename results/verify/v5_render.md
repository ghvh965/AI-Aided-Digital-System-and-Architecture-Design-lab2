# v5_render — Wave-5 final visual inspection of `report/Lab2_Report_team12.pdf`

- Target: `report/Lab2_Report_team12.pdf`, sha256 `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` (matches expected), 1,967,218 B, **12 pages**, every page 594.96 × 841.92 pt (A4).
- Render: PyMuPDF 1.27.2, all 12 pages at 120 dpi + targeted 200–600 dpi crops of every table, figure, formula paragraph and suspect gutter. Temp PNGs in `%TEMP%\v5_render\` (outside the repo). Only this file was written; no other repo file touched; git not run.
- Producer: Skia/PDF m159; embedded subset fonts only: MicrosoftYaHei (+Bold), Consolas (+Bold), CambriaMath, NSimSun (p11 code block), **SimHei Regular** (footers). 0 U+FFFD / 0 U+25A1 in extracted text; no tofu boxes seen on any rendered page.
- Body text column 39.8–555.7 pt on all 12 pages; no line, table or figure crosses the margins.

## Checklist results

### 1. Tables
- **p4/p5 lab2_1 DSE table (14 rows = 11 + 3, header repeated on p5, columns aligned):** PASS. `MET` single-line in all 14 rows; all config names single-line (`pipe-combo` … `iter-mul1`); thousands separators present in 面积 (`148,249.8` …), 单元数 (`32,996` …) and 平均 CPI; Δ columns signed; ★ appears in the Pareto column for the 7 front rows (`pipe-combo`, `pipe-alusub`, `iter-mul16`, `iter-mul8`, `iter-mul4`, `iter-mul2`, `iter-mul1`). Zoomed crops show clear space on both sides of every cell: no cell touches or crosses a column rule; headers (`面积 μm²`, `单元数`, `最差裕量 ns`, `时序`, `平均 CPI`, `面积 Δ`, `CPI Δ`, `Pareto`) are complete and readable on 2 lines.
- **p2 §2.3 root-cause table (4 rows):** PASS. `39→40`, `40→47`, `47→48`, `48→56` fit inside 通过数; no cell touches a rule.
- **p9 lab2_2 DSE table (9 rows, single page, header + all rows on p9):** PASS. `MET` single-line ×9; config names single-line incl. `P_OC3_TK2_OVL`; numbers (`95,090.1`, `33,151.4`, `1,170` etc., and bold 平均周期 `150.0 … 1710.0`) inside cells with clear padding; headers `C09 f1`, `C10 f1`, `C10 f2`, `平均周期`, `面积 Δ`, `周期 Δ`, `Pareto` readable; 8 ★ (all rows except `P_OC2_TK2`, which is correctly dominated by `P_OC3`). OVL 说明 wraps as `…CALC 重` / `叠，反压时 CALC 冻结等待` / `空闲 bank` — **no orphan single-character line** ("叠" is followed by a full line of text). Table ends y≈660 pt → ~150 pt blank below before footer (acceptable).

### 2. Page 3 / page 10 justification
- **p3: FAIL on one line.** The top paragraph (random-differential-test summary, p3 y≈127–141) still contains a badly stretched justified line:
  `writeback.out、memory.out、终止状态和指令数全部一致，0失配（见`
  Measured from `rawdict`: 44 glyphs; 10.5 pt CJK glyphs placed at ~18.9 pt pitch → **~8.4 pt empty gap between every pair of characters** (21 gaps, max 11.6 pt around `0`/`失`); natural ink width 338 pt stretched to 516 pt (**+53 %**). Clearly visible at 100 % zoom (reads as double-spaced). Cause: next token `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。` (~300 pt, Consolas) cannot fit in the ~178 pt remaining, so Chromium moves it whole to the next line and justifies the short residue with inter-character spacing (paragraph has `text-align:justify; overflow-wrap:anywhere`, but the acceptable break before the path wins, so `anywhere` never triggers).
- Rest of p3: justification normal. All other body lines on p3 fill cleanly (only consistent `<code>` padding spaces around `、`, e.g. `writeback.out 、 memory.out`, which is a document-wide typographic trait, not a stretch).
- **p10: PASS WITH NOTES (loose lines).** "周期模型验证" paragraph, line 5 (`30×(4+3)=210； P_OC3_TK9 …：… 30×(2+3)=150； P_OC2_TK2 …：… 30×(10+2+10+1)=690；`): 4 justified gaps of **22.5 pt** (~8 spaces each) around the two `：` separators. Second paragraph line 4 (`（P_OC1→2 多 1,811.4，P_OC2→3 多 2,137.3），P_K=2 时约多 4,973.9 μm²；周期按组数`): 7 gaps up to 9.9 pt. Both readable and unambiguous, but visibly loose. Other lines of both paragraphs are tight and normal.
- Whole-document gap scan (`rawdict`, grouped by baseline): the only body-text lines with gaps > 8 pt are the p3 line above and the p10 formula line; p4 top paragraph line `除掩码情形，周期精确；变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT（见` is mildly loose (6 gaps, max 9.1 pt, sum 40 pt) but reads acceptably in the crop.

### 3. Figures (6 PNGs, all present, captions attached; effective resolution 220–375 dpi, none blurry)
- **p3 图 2-1** (222 dpi): title, 24 y-labels, 0–10 axis, grid all legible; no overlap/clipping.
- **p5 图 2-2** (220 dpi): 14 points, 7 ★ + dashed front; all labels separated. `pipe-nohaz` vs `pipe-earlyld` have a clear gap; `pipe-fwd` / `iter-mul32` stacked tight (~1.2 pt) but not overlapping; **`pipe-nohaz` is clear of its marker** (zoomed 600 dpi: ~0.5–1 pt clearance, descender of leading `p` is far left of the dot). Bottom labels (`iter-mul16`, `iter-mul8`, `iter-mul4`, `iter-mul2`, `iter-mul1`, `serial`) clean.
- **p7 图 3-1** (374 dpi): annotations complete and unclipped — `STALL 1 … out_data=0x0000034E (846) held`, `STALL 2 … out_data=0x000003AC (940) held`, `FINAL HANDSHAKE … accepted (0x000003AC (940))`; bus labels `0x0000034E (846)` / `0x000003AC (940)` / `0x00000000 (0)`; 7-line footnote + boxed legend all inside the image, no clipped text.
- **p8 图 3-2** (365 dpi): title/subtitle, per-cycle bit labels (`0x8 0xc 0x10 0x4 …`), ①②③ callouts and 3 notes unclipped; cycle ticks 21–61 complete.
- **p8 图 3-3** (365 dpi): labels legible, ①–⑥ callouts, `0x555`/`0xa` boxes, `0x..ffe1` inside first bus segment (matches VCD `0xffffffffffffffe1` at t=2375 — abbreviation, not garbling). **Note 4 includes "cycles 51-55"** (`4. Cycles 51-55: mem_stall_w = 1 (load stall: request cycle 51 + wait cycles 52-55) …`), note 2 wraps cleanly to 2 lines, no clipped text.
- **p10 图 3-4** (220 dpi): 9 points, 8 ★; `P_OC3_TK2_OVL` and `P_OC3_TK2` well separated; `P_OC2_TK2` next to its blue dot; nothing clipped at plot edges.

### 4. Footers / trailing content / blank gaps
- Footers on **all 12 pages**: text `第 N 页 / 共 12 页`, bbox centered exactly on page center (Δ = 0.00 pt on every page), embedded `SimHei Regular` 7.5 pt — renders crisp, no fallback problem.
- **p12 trailing content:** 3 bullets of §4.3 + grey provenance line `全部数值来自各配置实际仿真/综合产物（2026-12-16）。` end at y = 226 pt; remaining ~69 % of the page is blank. Content complete, footer present; acceptable as a trailing page (not an accidental near-empty page — ~1/3 of the text column is used).
- **Blank gaps:** p7 bottom gap ≈ 221 pt (26 % of page; last text y = 588.5 pt) because 图 3-2 + caption moved intact to p8; p9 bottom gap ≈ 150 pt below the table; p3 bottom gap small. All acceptable (figure/table kept whole; no orphaned headings).

### 5. Other overlaps / clipping / tofu / oddities
- None found: no overlapping text, no clipped glyphs, no tofu, no margin overflow, no heading orphaned at a page bottom, table headers repeat correctly on p4→p5.
- §3.1 display formula on p6 (`Y[oy][ox][oc] = Σ_{ky,kx,ic} X[…]·W[…]`) and the `⌈⌉`-free rewritten p10 model paragraph render cleanly.
- p11 code block: all lines stay inside the grey box (box 39.8–555.7 pt; no overflow); NSimSun fallback for Chinese comments in the code block is unchanged from v3 (cosmetic).

## Page-by-page verdict

- **p1 — PASS.** Title block, §1, §2.1, §2.2 start; clean.
- **p2 — PASS.** Bullets, §2.3 4-row table (clean cells), audit paragraph; single bullet paragraph unwrapped properly.
- **p3 — FAIL (1 stretched line).** §2.4 text, 图 2-1 clean; the line ending `0 失配（见` is badly stretched (see MAJOR-1).
- **p4 — PASS.** §2.5 + 11-row lab2_1 table, all cells clear of rules, MET/config names single-line; one mildly loose line at end of top paragraph (acceptable).
- **p5 — PASS.** 3-row table continuation (header repeated, aligned), 图 2-2 clean, discussion paragraph clean.
- **p6 — PASS.** §3, §3.1–§3.3; formula and bullets clean.
- **p7 — PASS.** §3.4, 图 3-1 crisp and complete; bottom 26 % blank (figure 3-2 moved to p8) — acceptable.
- **p8 — PASS.** 图 3-2 + 图 3-3 both legible and unclipped (mem figure note 4 has "cycles 51-55"); captions attached.
- **p9 — PASS.** §3.5 + full 9-row lab2_2 table; OVL desc no orphan char; stars/number formatting correct.
- **p10 — PASS WITH NOTES.** 图 3-4 clean; two loose justified lines in the two paragraphs (formula chain 22.5 pt gaps; para-2 line-4 ≤ 9.9 pt gaps).
- **p11 — PASS.** §4.1–§4.3, code block fits, note callout and bullets fine.
- **p12 — PASS.** Trailing 3 bullets + provenance line, rest blank (acceptable), footer centered.

## Issues by severity

### BLOCKER
- None (0).

### MAJOR
1. **p3, top paragraph, line `writeback.out、memory.out、终止状态和指令数全部一致，0失配（见` — badly stretched justified line.** CJK characters spread to ~1.9× pitch (8.4 pt gaps between 10.5 pt glyphs; ink width 338 pt → 516 pt, +53 %), visible at 100 % zoom. Caused by the following 58-char monospace path `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。` wrapping whole to the next line and Chromium applying inter-character justification to the short residue. Fix options: allow breaks inside that path (e.g. `word-break:break-all` on that `<code>`, or `<wbr>` after `/`), shorten it to `…/difftest2/difftest2_summary.md`, or set this paragraph to `text-align:left` / add `text-align-last:left` protection by placing the path on its own line.

### MINOR
2. **p10, "周期模型验证" paragraph, line 5 — loose justification around colons:** `30×(4+3)=210； P_OC3_TK9       ：       30×(2+3)=150； P_OC2_TK2       ：       30×(10+2+10+1)=690；` — four gaps of 22.5 pt (~8 spaces each). Readable, no ambiguity, but noticeably airy. Fix: put each `P_OCx：30×…` term in a `white-space:nowrap` span so breaks occur only at `；`.
3. **p10, discussion paragraph, line 4 — moderately stretched:** `（P_OC1→2 多 1,811.4，P_OC2→3 多 2,137.3），P_K=2 时约多 4,973.9 μm²；周期按组数` — 7 gaps up to 9.9 pt (~1 char). Cosmetic.

### NOTE (not counted as defects)
- Inline `<code>` horizontal padding produces visible spaces around CJK punctuation attached to identifiers (`P_OC3_TK9 、 P_OC3_TK5`, `P_OC3_TK2 （ 14,198.3 μm² ）`) on p3/p5/p10; consistent throughout, mildly airy, not a stretch artifact.
- p8 图 3-3 bus label `0x..ffe1` is an abbreviation of `0xffffffffffffffe1` (verified against `results/vcd/lab21_12-copy.vcd`); first glyph after `0x..` is digit `1` in the monospace face, not a clipped glyph.
- p7 bottom blank ≈ 221 pt (26 %), p9 bottom ≈ 150 pt, p12 trailing ≈ 69 % blank: all acceptable pagination artifacts.
- p11 code block Chinese comments use NSimSun fallback (carried over from v3; cosmetic).

## Summary

**0 BLOCKER / 1 MAJOR / 2 MINOR.**

- Tables (p4/p5 lab2_1, p9 lab2_2, p2 §2.3): all PASS — 14 and 9 rows, MET single-line, config names single-line, comma formatting and ★ correct, no cell touches a rule, OVL description has no orphan character.
- Figures 2-1, 2-2, 3-1, 3-2, 3-3, 3-4: all PASS — no label overlap, `pipe-nohaz` clear of its marker, no clipped text, note 4 includes "cycles 51-55".
- Footers centered exactly (Δ 0.00 pt) on all 12 pages with embedded SimHei; trailing page 12 acceptable.
- Remaining defects: 1 MAJOR (p3 stretched justified line before the long path `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。`), 2 MINOR (p10 loose formula chain line; p10 loose discussion line 4).
