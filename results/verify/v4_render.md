# v4_render — wave-4 visual inspection of `report/Lab2_Report_team12.pdf`

- Target: `report/Lab2_Report_team12.pdf`
- sha256: `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` (matches expected), 1,985,546 bytes
- Pages: **12** (matches expected); every page A4 594.96 × 841.92 pt (210 × 297 mm)
- Render: PyMuPDF 1.27.2. All 12 pages at 120 dpi, plus targeted 230–700 dpi crops of every table header, every tight numeric cell, both scatters, all three waveform figures, 图 2-1, the p10 formula paragraph and the p11 code block. All PNGs are in `%TEMP%\v4_render\` (outside the repo). No repo file other than this one was created or modified; git was not run.
- Text column: x = 39.8–555.8 pt (14 mm margins, symmetric). Every non-footer span on all 12 pages lies inside this box. No span crosses the bottom content line (796.6 pt): lowest body text is 793.2 pt on p1/p3.
- Footer: "第 N 页 / 共 12 页" (Heiti 7.5 pt, grey) on **all 12 pages**, y = 810.2–819.2 pt, horizontally centred (x 241–354 pt). No footer overlaps body text: minimum body-to-footer gap is 17.0 pt (p1, p3); nothing else is below 22 pt (p11).
- Overlap scan (programmatic, span-vs-span bbox intersection > 1.5 × 2.5 pt): **0 hits on all 12 pages**. No blank page, no missing figure.
- Fonts actually embedded/used: MicrosoftYaHei 10.5 (body), Consolas 8.6/10.5 (inline code, identifiers), Consolas 8.1 / Consolas-Bold 8.1 in tables, MicrosoftYaHei 9.0 (captions), Heiti 7.5 (footers only), NSimSun 8.6 (Chinese inside the p11 code block), CambriaMath 10.5 (only the 8 ceiling-bracket glyphs on p10). No tofu / missing glyph anywhere.

## Page-by-page verdict

- **p1 — PASS.** Title, 2-line meta block, §1 (3 paragraphs), §2, §2.1, §2.2 (2 bullets start). Clean typography, no orphan heading, footer clear. Body ends 793.2 pt (3.4 pt above content box bottom).
- **p2 — PASS.** Bullets continue from p1; §2.3 + 4-row root-cause table (5 cols, widths 13.4 / 141.8 / 170.2 / 153.0 / 36.8 pt; row heights 20.3–74.2 pt; tightest cell padding 3.4 pt; **0 overflow, 0 rule crossings**) + closing paragraph. `168≠42`, `39→40 … 48→56` render. Table columns/rows clean; well filled.
- **p3 — PASS (minor notes).** §2.4, 图 2-1 bar chart (title, 24 case labels and axis legible; caption attached 7.7 pt below image, 2 centred lines), audit paragraph. Justification is visibly loose on the 3 carry-over lines at the top (max gap 16.6 pt) and on the first 3 lines of the "逐例看 CPI 的构成…" paragraph (median inter-char gap 5.1 pt, long `EVIDENCE_OPTIONAL/...` tokens) — cosmetic. Bar-chart y tick labels are small (~4.7 pt effective).
- **p4 — PASS (minor notes).** §2.5 + lab2_1 DSE table rows 1–12 of 14 (y 166.5–758.2 pt). 10 columns, boundaries 39.8 / 93.7 / 278.2 / 324.7 / 355.5 / 391.5 / 415.5 / 453.7 / 487.5 / 521.2 / 555.0 pt. All config names single-line, all `MET` single-line, all `★` single-line and vertically centred on their row (±0.8 pt). No clipped table text vertically; numeric tightness noted below (`2.824732` etc. touch the right rule, `-10.61%` overshoots it by 0.6 pt). Header `最差裕/量/ns` wraps to 3 lines (`平均/CPI` 2 lines). Bottom gap 41.5 pt.
- **p5 — PASS (minor notes).** Table continuation: repeated header verbatim, **identical column x-positions** to p4, 2 rows (`iter-mul2`, `iter-mul1`); `147.39%` overshoots the right rule by 0.6 pt; `5.425227` / `7.817825` touch the rule. Then 图 2-2 scatter: all 14 labels present, no garbled text (v3 collision fixed); remaining crowding: `pipe-nohaz` label overlaps the pipe-earlyId marker, 4 markers (pipe-earlyId / pipe-bid / pipe-nohaz / pipe-fwd) overlap in one cluster near 150.4–150.5k, and `pipe-fwd` / `iter-mul32` labels are stacked with ~0 gap. Caption attached (7.8 pt). Discussion paragraph clean. Bottom gap 90.4 pt.
- **p6 — PASS.** §3, §3.1, §3.2 (5 bullets), §3.3 start. Dense but tidy; `Σky,kx,ic`, `·`, `↓`, `µ` render; no orphan heading. Body ends 782.7 pt (13.9 pt inside box, 27.5 pt above footer).
- **p7 — PASS WITH NOTES.** §3.3 carry-over paragraph, §3.4 heading + 2-line paragraph, 图 3-1 (490.5 × 332.2 pt, 374 eff. dpi) + 3-line caption attached (7.8 pt), then closing 2-line paragraph "下面两张是 lab2_1 的波形回放…". Figure is now clearly legible (title ~7.5 pt, signal names ~6.6 pt, STALL/handshake annotations and boxed legend ~5.4 pt, notes ~5.2 pt, badge digits ~4.7 pt effective). Bottom ~191.6 pt (23 % of content box) blank because 图 3-2 cannot fit — visible but structural, not a "huge" hole; no orphan caption/heading.
- **p8 — PASS.** Two waveform figures stacked, both captions attached on the same page: 图 3-2 at 45.0–279.7 pt (474 × 234.7 pt, 365 eff. dpi) + 3-line caption at 287.5 pt; 图 3-3 at 321.7–680.2 pt (474 × 358.5 pt, 365 eff. dpi) + 4-line caption at 687.2 pt. Page is well balanced: last caption line ends 741.1 pt (55.5 pt inside content box, 69.1 pt above footer), no orphan caption, no crowding. In-figure text legible when zoomed (signal names ~6.5 pt, bus values ~6.2 pt, notes ~5.35 pt, badges ~4.7 pt effective; 图 3-2 x-tick labels are light grey = low contrast).
- **p9 — PASS (minor notes).** §3.5 heading + 4-line condition paragraph + full lab2_2 DSE table on **one page** (y 138.7–651.7 pt, 9 rows + header). 13 columns via colgroup, measured widths 68.9 / 120.8 / 43.5 / 23.2 / 32.3 / 25.5 / 21.7 / 21.0 / 21.8 / 32.2 / 33.8 / 34.5 / 36.0 pt; row heights 42 (header), 43.5, 56.5, 43.5, 69.8, 56.2, 57.0, 43.5, 57.0, 43.5 pt. Config names single-line, `MET` single-line, stars single-line and aligned (8 stars; `P_OC2_TK2` correctly unflagged). Defects: `37150 / 21674 / 13788 / 11000` in 单元数 cross the right rule (2.09 pt advance overshoot; ink of the last digit touches/crosses the rule — visible at 100 %); `569.73 % / 310.11 % / 178.85 % / 133.49 % / 112.16 %` end within 0.04 pt of the right rule; description cell of `P_OC3_TK2_OVL` breaks with the single character `叠` alone on its own line (row 5 lines / 69.8 pt instead of 4); header `单元/数` and `最差裕/量/ns` wrap awkwardly. Bottom gap 148.0 pt (图 3-4 moves to p10).
- **p10 — PASS (minor notes).** 图 3-4 scatter at top (96.7–498.7 × 45.0–300.0 pt, 220 eff. dpi; 9 points, 8 stars + 1 blue dot; all labels legible, no overlaps, caption attached 7.7 pt). "周期模型验证" paragraph: ceiling brackets `⌈ ⌉` (4 pairs) still render as plain vertical bars, so `G=⌈OUT_C/P_OC⌉`, `IN_C·⌈K_H·K_W/P_K⌉`, `⌈9/P_K⌉` read like `|…|`; line 3 of the chain starts with a dangling `=` and has 10–14 pt gaps around `=` (loose justification), same paragraph has `=303 。` (space before full stop). Discussion paragraph clean and legible. Bottom gap 140.6 pt because §4 starts on p11.
- **p11 — PASS (minor notes).** §4, §4.1 (5 bullets), §4.2 code block, yellow "注意" callout (3 lines), §4.3 heading + first bullet. Code block box = 39.75–555.74 × 386.24–650.99 pt; code text extents x 47.2–546.5, y 393.9–643.4 pt → **no overflow** (9.2 pt right padding); the longest line (`# lab2_1: … wb_stage}.v`) ends 0.5 pt inside the text column. Commands wrap at the left edge as intended (two wrapped comment/annotation continuations: `（保持给定支持模块与测试不变）` and `weighted cases): 3.160133088`); Chinese in the code block falls back to NSimSun serif. Callout box 39.75–555.74 × 659.99–707.99 pt, text inside. Body ends 788.0 pt (8.6 pt inside box, 22.2 pt above footer) — tight but clean.
- **p12 — ATTENTION (trailing page).** 3 trailing bullets of §4.3 (`lab2_2` verification, 给定文件哈希, 版本管理) + 8 pt grey provenance line. Text itself is clean, wraps correctly (GitHub URL breaks at its hyphen), nothing clipped; footer visible. Content ends at y = 194.1 pt → **602.5 pt (~76 % of the content box, ~72 % of the page height) blank**. This is the only page whose blank space reads as an accidental trailing page; content is complete.

## Figures (6 of 6, all captions attached on the same page)

| # | Page | Content | Placement (pt) | Placed size (pt) | Native px | Eff. dpi | Caption top (gap) |
|---|------|---------|---------------|------------------|-----------|----------|-------------------|
| 图 2-1 | 3 | top-24 CPI bar chart | 78.7–516.7 × 349.5–622.5 | 438.0 × 273.0 | 1350×840 | 222 | 630.2 (7.7) |
| 图 2-2 | 5 | lab2_1 Pareto scatter (14 pts, 7 stars) | 96.7–498.7 × 197.2–452.2 | 402.0 × 255.0 | 1230×780 | 220 | 460.0 (7.8) |
| 图 3-1 | 7 | lab2_2 C03 waveform | 52.5–543.0 × 199.5–531.7 | 490.5 × 332.2 | 2550×1729 | 374 | 539.5 (7.8) |
| 图 3-2 | 8 | lab2_1 05-loop branch waveform | 60.7–534.7 × 45.0–279.7 | 474.0 × 234.7 | 2400×1187 | 365 | 287.5 (7.8) |
| 图 3-3 | 8 | lab2_1 12-copy store/load waveform | 60.7–534.7 × 321.7–680.2 | 474.0 × 358.5 | 2400×1812 | 365 | 687.2 (7.0) |
| 图 3-4 | 10 | lab2_2 Pareto scatter (9 pts, 8 stars) | 96.7–498.7 × 45.0–300.0 | 402.0 × 255.0 | 1230×780 | 220 | 307.7 (7.7) |

- Aspect ratios of placed rects match native pixels (no distortion, <0.2 %).
- Effective print font sizes inside figures (from plotting scripts + placement scale):
  - 图 3-1: title 7.5 pt bold, subtitle 5.8, annotations 5.4, legend 5.4, notes 5.2, signal names 6.6, x-ticks 5.7, x-label 6.1, badge digits 4.7 (source comments in `lab22_wave_C03` constants; matches measured ~7.5–7.6 pt title and crisp 300 dpi zoom).
  - 图 3-2 / 图 3-3: title 7.1 pt bold, subtitle 5.7, notes 5.35, signal names 6.5, x-ticks 5.8, x-label 5.8, badge digits 4.7, bus labels 6.2 (clamped).
  - 图 2-2 / 图 3-4: point labels 5.5 pt, tick labels & axis labels 6.8 pt, chart title 8.2 pt.
  - 图 2-1: chart title 8.1 pt, x tick/axis labels 6.8 pt, y case-name labels **4.7 pt** (smallest chart text in the report).
  - Verdict: every figure is legible at 100 % zoom on screen and in the 220–374 dpi bitmaps; notes/legend/badges at 4.7–5.4 pt are still small for paper (improved from v3's ~3.5–4.0 pt, no longer a blocker).

## Tables (geometry, stars, headers)

| Table | Page(s) | Rows | Col widths (pt) | Cells crossing rule | Stars vs row centre | Header wrap |
|-------|---------|------|-----------------|---------------------|---------------------|-------------|
| Root-cause | 2 | 4 (+hdr) | 13.4 / 141.8 / 170.2 / 153.0 / 36.8 | 0 | n/a | single-line |
| lab2_1 DSE | 4 + 5 | 12 on p4, 2 on p5 (+hdr repeated) | 53.9 / 184.5 / 46.5 / 30.8 / 36.0 / 24.0 / 38.2 / 33.8 / 33.7 / 33.8 | p4: `-10.61%` +0.61 pt; p5: `147.39%` +0.61 pt; CPI column ends 0.08 pt inside rule | 7 stars (5 + 2), all ±0.8 pt | `面积/µm²`, `平均/CPI`, `最差裕/量/ns` (3 lines); `单元数`, `时序`, `面积 Δ`, `CPI Δ`, `Pareto` single-line |
| lab2_2 DSE | 9 (single page) | 9 (+hdr) | 68.9 / 120.8 / 43.5 / 23.2 / 32.3 / 25.5 / 21.7 / 21.0 / 21.8 / 32.2 / 33.8 / 34.5 / 36.0 | `37150`, `21674`, `13788`, `11000` +2.09 pt (单元数); 5 面积Δ percents end 0.04 pt inside rule | 8 stars, all ±0.8 pt; `P_OC2_TK2` unflagged | `面积/µm²`, `单元/数`, `最差裕/量/ns` (3 lines), `C09/f1`, `C10/f1`, `C10/f2`, `平均/周期`; `时序`, `面积 Δ`, `周期 Δ`, `Pareto` single-line |

No table cell text crosses a horizontal rule on any page. No row is split across a page boundary. p4↔p5 column boundaries are identical. `MET` never wraps.

## Whitespace at page bottoms (content box bottom 796.6 pt, footer top 810.2 pt)

| Page | Last body y (pt) | Gap to box bottom | Gap to footer | Note |
|------|------------------|-------------------|---------------|------|
| 1 | 793.2 | 3.4 | 17.0 | full |
| 2 | 780.5 | 16.1 | 29.7 | full |
| 3 | 793.2 | 3.4 | 17.0 | full |
| 4 | 755.1 | 41.5 | 55.1 | table end |
| 5 | 706.2 | 90.4 | 104.0 | section end |
| 6 | 782.7 | 13.9 | 27.5 | full |
| 7 | 605.0 | **191.6 (23 %)** | 205.1 | 图 3-2 (~263 pt with caption) cannot fit |
| 8 | 741.1 | 55.5 | 69.1 | balanced, captions attached |
| 9 | 648.6 | 148.0 (18 %) | 161.6 | 图 3-4 cannot fit |
| 10 | 656.0 | 140.6 (17 %) | 154.2 | §4 starts p11 |
| 11 | 788.0 | 8.6 | 22.2 | full |
| 12 | 194.1 | **602.5 (76 %)** | 616.1 | trailing page |

## Issue list

### BLOCKER
- None. 12 pages present, 6/6 figures present with captions, 0 overlapping spans, 0 missing glyphs, 0 content outside margins, footers visible and non-overlapping on every page.

### MAJOR
1. **p12 — trailing page is ~72 % blank (602.5 pt empty below content).** Only 3 bullets + one grey provenance line at the top; reads as an accidental 12th page. Content is complete and clean. Fix options: tighten p11 by ~35–40 pt (code-block line-height/padding, callout margin, bullet margins) so §4.3 finishes on p11, or add a short closing subsection (e.g. 复现清单表 / 结论) so p12 carries real content.
2. **p9 (worst) and p4/p5 — DSE-table numeric cells collide with the column rule.** p9 单元数: `37150`, `21674`, `13788`, `11000` overshoot the right rule by 2.09 pt (the final digit is visibly struck by / touching the column divider at 100 %). p9 面积Δ: `569.73%`, `310.11%`, `178.85%`, `133.49%`, `112.16%` end within 0.04 pt of the rule (touch it). p4/p5 CPI: `2.824732` … `7.817825` end 0.08 pt from the rule; p4 `-10.61%` and p5 `147.39%` overshoot by 0.61 pt. Nothing is obscured and no adjacent-cell text collides, but the numbers look clipped against the dividers when zoomed. Fix: widen 单元数 from 23.2 pt to ~27 pt and 面积Δ/周期Δ by ~2 pt each (shave 2–3 pt off the 120.8 pt 说明 column), or drop table numeric font from 8.1 to 7.8 pt; on p4/p5 widen CPI Δ and CPI by ~2 pt.

### MINOR
3. **p4/p5/p9 — wrapped table headers.** `最差裕/量/ns` breaks into 3 lines (p4, p5, p9); `单元/数` leaves the single character `数` on line 2 (p9); `平均/CPI` (p4/p5), `平均/周期`, `C09/f1`, `C10/f1`, `C10/f2`, `面积/µm²` break into 2 lines. `MET` and `Pareto` are never wrapped. Fix: `最差裕量<br>ns`, `单元数` with `white-space:nowrap`, or reduce header font/padding.
4. **p9 — orphan character in description cell.** Row `P_OC3_TK2_OVL` 说明: line 1 `P_OC=3，P_K=2 + 双缓冲重`, line 2 = `叠` alone, then 3 more lines (5 lines → 69.8 pt row vs 56–57 pt neighbours). Fix: insert `<br>` before `双缓冲重叠` or shorten to `P_OC=3，P_K=2，双缓冲`.
5. **p5, 图 2-2 — residual label crowding.** The garbled cluster from v3 is fixed, but `pipe-nohaz`'s text runs over the pipe-earlyId marker, the markers for pipe-earlyId / pipe-bid / pipe-nohaz / pipe-fwd overlap into one blob near x ≈ 3.0–3.2, area ≈ 150.4–150.5k, and the `pipe-fwd` / `iter-mul32` labels sit stacked with ~0 pt gap. All 14 names are readable. Fix: leader lines for the 4 clustered points or move `pipe-nohaz` label further left/up.
6. **p10 — ceiling brackets still read as absolute-value bars.** `⌈ ⌉` (U+2308/2309, 4 pairs: `G=⌈OUT_C/P_OC⌉` ×2, `⌈K_H·K_W/P_K⌉`, `⌈9/P_K⌉`) are rendered via CambriaMath fallback as plain vertical strokes with no visible top hook; at 100 % they read `|OUT_C/P_OC|`. Fix: write `ceil(OUT_C/P_OC)`, or wrap brackets in a span with a font that has proper ceiling glyphs / `font-size:1.15em`.
7. **p10 — loose justification in the formula paragraph (and two paragraphs on p3).** p10 chain line 3: `=` at line start (x 39.8–50.6) followed by 10.7–13.9 pt gaps around every `=`; discussion paragraph has 7–10 pt gaps on 4 lines. p3 top carry-over lines: up to 16.6 pt word gap; p3 "逐例看 CPI 的构成…" paragraph: median 5.1 pt inter-character gap on its first 3 lines. Caused by long unbreakable ASCII tokens in justified CJK text. Fix: `text-align:left` for the formula paragraph or nowrap spans per `P_OCx = …;` group.
8. **p3/p5/p7/p8/p10 — smallest in-figure text is 4.7–5.4 pt effective.** Waveform notes/annotations/legend 5.2–5.4 pt, badge digits 4.7 pt, signal names 6.5–6.6 pt, titles 7.1–7.5 pt; 图 2-1 y-axis case names 4.7 pt; 图 2-2/3-4 point labels 5.5 pt, ticks/axis labels 6.8 pt. All crisp at 220–374 eff. dpi and legible zoomed; on paper the notes and badge digits are still small. Fix (optional): bump FS_NOTES/FS_BADGE one step, or move 图 3-2/3-3 convention notes into the Chinese captions.
9. **p11 — code block cosmetics.** (a) Chinese glyphs fall back to NSimSun (serif) against Consolas ASCII, clearly visible at 8.6 pt (`# 环境`, `# 期望`, `# 其它配置…`, `# （iter-mul 系列…`). (b) Two logical lines soft-wrap back to the left box edge with no continuation indent/marker: the `# lab2_1: …` comment continues as `（保持给定支持模块与测试不变）`, and `make xrun  # 期望 … Mean CPI (56 equally` continues as `weighted cases): 3.160133088`; the split is mid-sentence. Wrapping itself is correct (nothing exceeds the box; longest line ends at 546.5 pt, 9.2 pt inside the border). Fix: shorten those two comments or pre-wrap with `  #` continuation indent.
10. **p8, 图 3-2 — low-contrast x tick labels.** Cycle numbers 21–61 are light grey at ~5.8 pt effective; legible but the faintest text on the page. Fix: darken to the same `#334155` used for the x-label.
11. **p10 — micro-typography.** `=303 。` (space before full stop), `P_OC1 （14,198.3 µm² ）` (spaces before full-width parens/stop), and spaces around `、` between bold config names (`P_OC3_TK9 、P_OC3_TK5`). Cosmetic only.

### NOTE
12. **p7 whitespace (191.6 pt, 23 % of content box).** Structural: after 图 3-1 + caption + closing paragraph, the remaining space cannot hold 图 3-2 (234.7 pt image + 3-line caption + margins ≈ 263 pt). No orphan caption or heading; the closing paragraph "下面两张是 lab2_1 的波形回放…" sits at the page bottom and the figures start p8. Acceptable, but it is the most visible blank on a content page.
13. **p7/p8 balance.** With the taller images, p8 is well filled (two figures + two captions, 45.0–741.1 pt, 69 pt above footer) and both captions stay attached to their figures (7.8 pt and 7.0 pt gaps). No orphan caption; no huge blank on p8. p7's blank is the trade-off that keeps 图 3-2 intact on p8.
14. **p9 / p10 bottom gaps** (148.0 pt and 140.6 pt) are normal consequences of non-splittable 图 3-4 and the §4 page break; both pages look intentional, not broken.
15. **p11 §4.3 split.** Heading 4.3 at y = 719.5 pt carries one bullet on p11; the remaining three bullets and provenance line are on p12. No orphan heading (heading has body text with it).
16. **Charts vs captions language/unit (unchanged from v3).** Chart titles/axis labels are English and use ASCII `um^2`, while captions are Chinese and tables use `µm²`; 图 3-2/3-3 captions use ASCII commas inside the parenthetical while 图 3-1 uses full-width. Cosmetic.
17. **Title block** still carries only `第 12 组（Team 12）· 日期 2026-12-16 · 工具链 …` (2 lines) — no member names. Informational, unchanged from v3.
18. **CambriaMath / NSimSun fallbacks** are the only non-YaHei/Consolas faces in the document (8 ceiling-bracket glyphs on p10, 136 Chinese characters in the p11 code block); no missing glyphs.

## Overall verdict: **SUBMISSION-QUALITY (near final; 2 localized fixes recommended)**

12 pages, 6/6 figures, 5 tables; all captions attached, all footers visible and clear of text, no overlapping text, no missing glyphs, no margin overflow, no blank page, no orphan heading. Compared with v3, the three big layout problems are resolved: the lab2_2 DSE table now fits on one page with usable column widths (p9), all three waveform figures and both scatter plots are legible with no garbled labels, and every page carries a footer. What remains is localized polish: the ~76 %-blank trailing p12 (MAJOR 1) and numeric cells touching/crossing column rules in the DSE tables (MAJOR 2, worst on p9 单元数), followed by MINOR items (wrapped headers, the `叠` orphan on p9, residual 图 2-2 label crowding, ceiling brackets that read as `|…|`, loose formula justification, 4.7–5.4 pt smallest in-figure text, code-block font fallback and soft wraps). None of these blocks submission; fixing items 1 and 2 (plus 3–4 if touching the table CSS) would make the document clean.
