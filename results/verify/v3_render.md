# v3_render — page-by-page visual inspection of `report/Lab2_Report_team12.pdf`

- Target: `report/Lab2_Report_team12.pdf`
- sha256: `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` (matches expected)
- Pages: **12** (matches expected), every page A4 594.96 × 841.92 pt (210 × 297 mm)
- Render: PyMuPDF 1.27.2, all 12 pages at 120 dpi + targeted 180–700 dpi crops of every figure, table header, and symbol-heavy line. Page PNGs and crops kept in `%TEMP%\v3_render\` (outside the repo). No repo file other than this one was created or modified; git was not run.
- Text column: x = 39.8–555.7 pt (14.0 mm margins, symmetric); every text line, table rule, and image on all 12 pages stays inside this box.

## Page count / structure sanity

Section order is complete and continuous: 1 → 2 (2.1–2.5) → 3 (3.1–3.5) → 4 (4.1–4.3). No duplicated sentences across pages (checked programmatically: 0 long-sentence duplicates), no missing section, no repeated page. 12 pages is reasonable (no page limit). Title block on p1 carries "第 12 组（Team 12）· 日期 2026-12-16 · 工具链：Qoder AI Agent（本机）+ XLAB 节点（Cadence Xcelium / Synopsys VCS / Cadence Genus, GPDK045）".

Figures embedded (6 of 6 expected, all PNG at 220–374 effective dpi, none missing, each caption directly under its figure):
| # | Page | Content | Placement (pt) | Eff. dpi |
|---|------|---------|---------------|----------|
| 图 2-1 | 3 | Horizontal bar chart, top-24 CPI cases | 78.7–516.7 × 274.5–546.7 (centered) | 222 |
| 图 2-2 | 5 | Pareto scatter + front (lab2_1), 14 pts, 7 stars | 96.7–498.7 × 255.0–510.0 | 220 |
| 图 3-1 | 7 | lab2_2 conv_accel C03 waveform, 2 stall bands + handshake edge + boxed legend | 52.5–543.0 × 45.0–315.7 | 374 |
| 图 3-2 | 7 | lab2_1 05-loop branch redirect waveform, yellow/blue band highlights + ①②③ callouts | 63–537 × 357.7–555.7 | 365 |
| 图 3-3 | 8 | lab2_1 12-copy store/load waveform, red stall highlight + ①–⑥ callouts | 60.7–534.7 × 45.0–335.2 | 365 |
| 图 3-4 | 10 | Pareto scatter + front (lab2_2), 9 pts, 8 stars | 96.7–498.7 × 45.0–300.0 | 220 |

Consistency checks that passed: ★ Pareto flags in the DSE tables match the starred points in both scatter plots (lab2_1: 7 of 11 rows shown on p4/p5; lab2_2: 8 of 9 rows, only `P_OC2_TK2` unflagged); split tables repeat the header and keep identical column x-positions (p4↔p5: 10 columns; p8↔p9: 13 columns); no row is split across a page boundary; thousands separators and decimals are consistent in every numeric column; glyphs ≠ → ↓ ∈ ≥ × ★ µ ² Σ ⌈ ⌉ – all render (no tofu boxes anywhere; only fallback is `CambriaMath` for ⌈⌉ and `NSimSun` for Chinese inside the p11 code block).

## Page-by-page verdict

- **p1 — PASS.** Title, team/date header (2 lines), §1, §2, §2.1, §2.2 start; clean typography, arrows/superscripts fine. Bottom gap 81 pt.
- **p2 — PASS.** Bullets continue from p1, §2.3 with 4-row root-cause table (8.6 pt text, header centered, no clipped cells) and audit paragraph. `168≠42`, `39→40 … 48→56` render correctly.
- **p3 — PASS.** §2.4, figure 2-1 bar chart (labels legible, axis 0–10, caption attached), audit paragraph. Bottom gap 108 pt (13%).
- **p4 — PASS (minor notes).** §2.5 and the 11-row lab2_1 DSE table; header repeats on p5. Numeric columns are only ~5 pt wider than the widest value (`148,249.8` in a 51 pt column) and three headers break mid-word ("单元/数", "最差裕/量 ns").
- **p5 — FAIL (figure defect).** Table continuation (3 rows, header repeated, columns aligned), then 图 2-2. In the scatter, the labels `pipe-bid`, `pipe-nohaz`, `pipe-fwd` (and `pipe-earlyId` just above) collide into one illegible cluster at the top-left (≈ x 3.0–3.2, area ≈ 150.5k). Rest of the plot, caption, and discussion paragraph are fine.
- **p6 — PASS.** §3, §3.1–§3.4; dense but clean; `Σky,kx,ic`, `·`, `∈`, `↓` render. Heading 3.4 is followed by a 3-line paragraph, not left orphaned.
- **p7 — PASS WITH NOTES.** 图 3-1 (color bands, legend, annotations all crisp; highest-quality figure) and 图 3-2 stacked with captions attached. In-figure text is small (~4–5 pt effective; footnotes/legend ≈ 4 pt). Bottom ~253 pt (30%) blank because 图 3-3 moved to p8.
- **p8 — PASS WITH NOTES.** 图 3-3 at top (pale red stall shading, ①–⑥ markers, footnote ≈ 4 pt, readable on zoom), then §3.5 + first 3 rows of the lab2_2 DSE table. The "说明" column is only 63 pt wide (narrower than the 78 pt "配置" name column) while nine numeric columns are mostly empty space; cell text wraps to 5–14 short lines.
- **p9 — FAIL (layout).** Continuation of the lab2_2 DSE table (6 rows, header repeated, columns aligned): because of the 63 pt "说明" column, rows are up to ~110 pt tall (e.g. `P_OC3_TK2_OVL` description = 14 lines, 1–4 words each) and the table burns a whole page for 6 rows with ~75% empty cell area.
- **p10 — PASS WITH NOTES.** 图 3-4 (labels legible though `P_OC3_TK2_OVL` / `P_OC3_TK2` are stacked nearly touching) + 周期模型验证 + discussion. The long formula chain line is justified into very wide gaps (≈ 8–10 spaces between `P_OC2 =` and `30×…`). `⌈OUT_C/P_OC⌉` renders as hairline brackets that at print size read like `|OUT_C/P_OC|`. Bottom ~251 pt (30%) blank before §4 starts on p11.
- **p11 — PASS (minor notes).** §4.1–§4.3, command block (max x1 = 546.5 pt, no overflow; wrapped continuations break at left edge), yellow "注意" callout (2 lines, legible), verification bullets. Chinese inside the code block falls back to NSimSun (serif) against Consolas ASCII.
- **p12 — FIX NEEDED (pagination).** Only two trailing bullets of §4.3 + the 8 pt grey provenance line; content ends at y = 139 pt → ~703 pt (83% of the page, ~93% of the content box) blank. Text itself is fine.

## Defects

### BLOCKER
- None. No missing page, no missing figure, no tofu glyph, no clipped text, no margin overflow, no overlapping body text.

### MAJOR
1. **p5, 图 2-2, top-left of plot (≈ x 3.0–3.2, area 150.5k–150.8k): point labels overlap.** `pipe-bid`, `pipe-nohaz`, `pipe-fwd` (and `pipe-earlyId` immediately above) are drawn on top of each other and read as a garbled blob ("piperbhdwz"); 4 of 14 configurations are unidentifiable from the figure. `pipe-alusub` also sits only ~4 px from its star. Cause: 4 near-identical coordinates labelled at the same right-hand offset. Fix: per-point label offsets/leader lines (or label only the Pareto front + `serial`, or jitter the offsets).
2. **p8–p9, lab2_2 DSE table: column-width misallocation.** Measured column widths (pt): 配置 77.9, **说明 63.0**, 面积 46.5, 单元数 31.5, 最差裕量 32.3, 时序 26.2, C09 26.5, C10 27.0, C10 27.0, 平均周期 36.7, 面积Δ 41.3, 周期Δ 41.2, Pareto 36.8. The descriptive column is the narrowest text column, so descriptions wrap to 5–14 lines (row heights up to ~110 pt on p9) while numeric columns sit 60–70% empty; the table spans two pages and p9 is ~75% empty cell area. Compare p4 where 说明 gets 168 pt. Fix: widen 说明 to ≥ 150 pt (shrink numeric columns to ~40–44 pt), or shorten the descriptions/abbreviate headers.
3. **p7 (图 3-1, 图 3-2) and p8 (图 3-3): all in-figure annotation text is ≈ 4–5 pt in print.** Measured on the native bitmaps with placed sizes (490.5 / 474 / 474 pt wide): footnote/legend/notes lines ≈ 3.5–4.0 pt em (line pitch 4.8–5.1 pt), signal and bus-value labels ≈ 4–5 pt cap height, figure titles ≈ 8 pt. Examples: the 7-line footnote and boxed legend of 图 3-1; the three numbered notes and "Source: … | shading: yellow = redirect=1, blue = flush bubble cycle" line of 图 3-2; the six numbered notes of 图 3-3. They are crisp (365–374 dpi, legible when zoomed on screen) but below comfortable reading size on a printed A4 page, and the color key for 图 3-2 / 图 3-3 exists only in that tiny subtitle line (no boxed legend as in 图 3-1). Fix: re-render these figures at larger font size / narrower aspect (e.g. fewer cycles per row, two-line legend), or move the convention notes into the Chinese caption.
4. **p12: page ~83% blank.** Only two bullets + one footnote line at the top; visually reads as an accidental trailing page. Content is complete. Fix: tighten spacing on p11 (code-block padding / bullet margins / callout margin, ~30–40 pt total would be enough) so §4.3 finishes on p11, or expand 4.3/4.1 text so p12 is not almost empty.

### MINOR
5. **p4/p5 and p8/p9 table headers break awkwardly:** "单元/数" (single-character orphan "数"), "最差裕/量 ns" (3 lines: 最差 / 裕量 / ns), "平均周/期", "C09/f1", "C10/f1", "C10/f2". Fix: `<br>` at sensible points, `white-space: nowrap` for short headers, or reduce header font/padding.
6. **p4/p5 table numeric cells are tight:** values such as `148,249.8` (51 pt column), `151,746.6`, `32996` (31.5 pt column) leave only ~4–5 pt side padding (measured 10 px at 250 dpi). Nothing clips, but bold 8.6 pt figures nearly touch the cell rules; right-align numbers or add 4–6 pt padding.
7. **p10, first paragraph under 图 3-4: loose justification on formula lines.** The chain line `= 30×3×(18+1)=1710; P_OC2 = 30×(18+2)+30×(18+1)=1170; P_OC3 = 30×(18+3)=630;` shows 8–10-space gaps around the `=` signs, and the preceding line stretches similarly; the following line `C03/C06/C07 因停帧拍数更多，见各配置 sim.log）。` is also stretched. Fix: put each `P_OCx = …` in a nowrap span and allow breaks only at `;`, or left-align that paragraph.
8. **p10: ceiling brackets render as hairline bars.** `⌈ ⌉` (U+2308/2309, Microsoft YaHei miss → CambriaMath fallback) appear at 10.5 pt as thin vertical strokes with a barely visible top hook, so `G=⌈OUT_C/P_OC⌉` and `IN_C·⌈K_H·K_W/P_K⌉` read as absolute-value bars. Fix: write `ceil(...)` or wrap brackets in a span with a CJK-capable fallback/`font-size:1.15em`.
9. **Chart/caption language and unit mismatch.** Chart titles and axis labels are English ("PARETO FRONT (stars) - lower-left is better", "Cell Area (um^2, lower better)", "avg cycles C09f1/C10f1/C10f2 (lower better)", "CPI (cycles / instructions)") while all captions are Chinese; 图 2-2 and 图 3-4 use ASCII `um^2` whereas table headers use `µm²`; captions of 图 3-2/图 3-3 use ASCII commas (`（05-loop, cycles 21–60）`, `（12-copy, cycles 47–56）`) while 图 3-1 uses the full-width comma (`（P_OC=1，窗口 cycles 1945–2004）`).
10. **p11 code block: Chinese comment glyphs fall back to NSimSun** (serif, bitmap-flavoured) against Consolas ASCII, visibly different from the Microsoft YaHei body face; e.g. `# 环境`, `# 期望`, `# 其它配置：…`. Cosmetic, but noticeable at 8.6 pt.
11. **No page numbers / running footer anywhere** in a 12-page document; and **tables carry no numbering or captions** (figures are "图 2-1 … 图 3-4", tables are unlabelled and never cross-referenced in the prose). Consider "表 2-1", "表 3-1" captions and a "第 x / 12 页" footer for a printed submission.

### NOTE
12. **Whitespace at page ends (below the 40% threshold, informational):** p7 bottom ≈ 253 pt (30% of page height, 图 3-3 pushed to p8), p10 bottom ≈ 251 pt (30%, §4 starts on p11), p3 108 pt, p4 122 pt, p5 110 pt, p9 88 pt. p7 and p10 are the visually noticeable ones but are normal consequences of non-splittable figures / section breaks.
13. **Highlight contrast in the three waveform figures:** 图 3-1 (peach stall bands + purple state bus + dark-green dashed handshake edge), 图 3-2 (pale yellow redirect vs pale blue bubble bands, ≈ 15–20% tint), 图 3-3 (pale red stall band). Trace strokes, bus boxes and text stay legible on screen and in color print; the yellow and blue tints of 图 3-2 are close in luminance and could become indistinguishable in grayscale printing — the caption already says "黄底/蓝底", so acceptable. 图 3-3's red band starts at the cycle-50 gridline and ends slightly past the cycle-56 gridline, consistent with the described stall interval.
14. **Figure 3-1 is split from its parent heading 3.4** (heading + 3-line paragraph at bottom of p6, both waveform figures at top of p7); acceptable since the paragraph is not orphaned, but a reader turning the page sees figures before the heading.
15. **p12 footnote provenance line** (`报告由 report/build_report.py … (2026-12-16)`) is 8 pt grey, sits 8 pt below the last bullet with no separator rule; fine, just tight against the list.
16. **Title block has no author/member names**, only "第 12 组（Team 12）· 日期 2026-12-16 · 工具链 …" — matches the requested header; flagging only in case student names are expected.

## Overall verdict: **FIX NEEDED**

No BLOCKERs; content, pagination order, section continuity, symbol rendering, and all 6 expected figures are present and correct, and the PDF is within margins everywhere. However, four MAJOR visual defects remain: overlapping point labels in 图 2-2 (p5), a 63 pt-wide description column that makes the lab2_2 DSE table (p8–p9) balloon to a full page of 14-line cells, ~4 pt annotation text inside the three waveform figures (p7–p8), and a p12 that is ~83% blank. Items 1, 2 and 4 are cheap, localized fixes (figure label offsets, table column widths, a little vertical tightening on p11); item 3 requires re-rendering the three waveform images with larger fonts or moving their notes into the captions. Item 5–11 are polish.
