# Wave-6 FINAL compact PDF audit — `report/Lab2_Report_team12.pdf`

Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab` (read-only audit; no git command run; only this file written). Temp artifacts outside repo: `C:\Users\DELL\AppData\Local\Temp\v6_audit\` (12 page renders at 110 dpi + 180–250 dpi crops + PyMuPDF dumps). Tools: PyMuPDF 1.27.2.3, Pillow, numpy, Python 3.14.4.

## Verdict: **PASS** — 0 BLOCKER / 0 MAJOR / 0 MINOR

All 5 checklist areas pass: hashes, 12-page A4 structure, 7/7 embedded fonts, 12/12 footers, 6 images pixel-identical to current assets, unique captions, 0 tofu; all requested text fixes present; left alignment eliminates both wave-5 justified stretches (p3 and p10: max inter-char gap ≤ 0.52 pt); both DSE tables intact (14 + 9 rows, repeated header, MET single-line, stars = recomputed Pareto fronts, 0 rule crossings); all 23 table rows match results JSONs; stale scan clean; §4.2 code block 16/16 lines 1:1 with HTML, no wraps; §4.3 4 bullets render with markers.

## 0. Artifacts

| File | sha256 | bytes | Result |
|---|---|---|---|
| `report/Lab2_Report_team12.pdf` | `0ccd5c85d861b2e6cb539e2e415be418313d5071a7d731bfb5e6a0411d99795e` | 1,952,756 | **match** |
| `report/lab2_report.html` | `a4e04f6ba1d52c72ed09f44aefe2375c52940f547f9a16e9b287829a337ff816` | 43,023 | **match** |
| `submission/Lab2_Report_team12.zip` | `6ef02669ab69693fbb2cdfa542071e32dce38a451ddd39159b369db632fd5f0e` | 4,132,673 | **match**; 399 entries, `testzip()=None` |
| zip `Lab2_Report_team12/Lab2_Report_team12.pdf` | `0ccd5c85…1d99795e` | 1,952,756 | **identical to standalone PDF** (extracted `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` same hash) |

## 1. Structure, metadata, fonts, images, glyphs

| Check | Result | Evidence |
|---|---|---|
| 12 pages, A4 portrait | **PASS** | `page_count=12`; all 594.96 × 841.92 pt (209.9 × 297.0 mm), rotation 0 |
| Metadata | **PASS** | PDF 1.4; `title="Lab 2 实验报告（第 12 组）"` (= HTML `<title>`), `author="第 12 组 (Team 12)"`, `subject="基于 AI 的数字系统设计 Lab 2"`, `creator="report/build_report.py"`, `producer="Skia/PDF m159"`, `creationDate=modDate="D:20261216142927+00'00'"`, `encryption=null`, `is_repaired=False`, 0 embedded files |
| All fonts embedded (7 subsets incl. SimHei footer) | **PASS** | 7 fonts, **7/7 Type0 / Identity-H + CIDFontType2 + FontFile2** (TrueType, `head=00010000`), 0 non-embedded: `AAAAAA+MicrosoftYaHei-Bold` (xref 4, 255,363 B, 10 pp), `BAAAAA+MicrosoftYaHei` (5, 650,411 B, 12 pp), `CAAAAA+Consolas` (8, 29,725 B, 6 pp), `DAAAAA+Consolas-Bold` (15, 20,431 B, 3 pp), `EAAAAA+CambriaMath` (30, 40,195 B, 2 pp), `FAAAAA+NSimSun` (37, 131,918 B, p11 only), `OJZIHJ+SimHei Regular` (1050, FontFile2 xref 1052, 120,775 B, **footer only, present on 12/12 pages**) |
| Footers on all pages | **PASS** | 12/12: regex `^第 \d+ 页 / 共 12 页$` matches exactly once per page, 1 span, `SimHei Regular` 7.5 pt, color `#737373`. bbox p1–9 (263.7, 809.9, 331.2, 817.4), p10–12 (261.9, 809.9, 333.1, 817.4); centred (297.45/297.50 vs 297.48); bottom 817.4 → 24.5 pt clear of edge |
| Footer vs content | **PASS** | 0 overlaps; content bottom (max of text, tables, box, images) vs footer top 809.9: p1 774.5 (+35.4), p2 783.5 (+26.4), **p3 793.2 (+16.7 min)**, p4 table 767.7 (+42.2), p5 740.0 (+69.9), p6 782.0 (+27.9), p7 588.5 (+221.4), p8 741.1 (+68.8), p9 631.3 (+178.6), p10 704.7 (+105.2), p11 775.2 (+34.7), p12 226.3 (+583.6) |
| 6 images = current assets | **PASS** | Exactly 6 `/Subtype/Image` objects in whole xref table (11, 18, 23, 26, 27, 33), each placed once; pixel compare vs `report/assets/*.png` (flattened RGB): **MAE 0.0000, max diff 0 for all 6**, dimensions identical (see §1 table) |
| Captions unique | **PASS** | 6 unique captions, reading order 图 2-1 (p3), 2-2 (p5), 3-1 (p7), 3-2 (p8), 3-3 (p8), 3-4 (p10); each 7.0–7.8 pt below its own image |
| No tofu | **PASS** | `get_texttrace()` all pages: 16,561 non-space glyphs, **gid==0 = 0 on every page** (footer incl.); 0 U+FFFD, 0 □/■, 0 stray control chars |

| Caption | Page | XObject | Asset (px) | image bbox (pt) | Cap gap |
|---|---|---|---|---|---|
| 图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）：… | 3 | 11 | `fig_lab21_cpi_cases.png` 1350×840 | (78.8, 414.8, 516.8, 687.8) | +7.7 |
| 图 2-2 lab2_1 面积–平均 CPI 散点与帕累托前沿（★为前沿配置） | 5 | 18 | `fig_lab21_pareto.png` 1230×780 | (96.8, 230.2, 498.8, 485.2) | +7.8 |
| 图 3-1 卷积加速核 C03 波形（P_OC=1，窗口 cycles 1945–2004）：… | 7 | 23 | `lab22_wave_C03.png` 2550×1729 | (52.5, 183.7, 543.0, 516.0) | +7.0 |
| 图 3-2 lab2_1 波形（05-loop，cycles 21–60）：… | 8 | 26 | `wave_lab21_branch.png` 2400×1187 | (60.8, 45.0, 534.8, 279.8) | +7.7 |
| 图 3-3 lab2_1 波形（12-copy，cycles 47–56）：… | 8 | 27 | `wave_lab21_mem.png` 2400×1812 | (60.8, 321.8, 534.8, 680.2) | +7.0 |
| 图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★） | 10 | 33 | `fig_lab22_pareto.png` 1230×780 | (96.8, 45.0, 498.8, 300.0) | +7.7 |

HTML↔PDF parity: PDF minus footers = HTML `<body>` text **plus exactly one insertion** — the 41-char repeated lab2_1 table header at p5 top (`配置微架构说明面积µm²单元数最差裕量ns时序平均CPI面积ΔCPIΔPareto`, 2 occurrences in PDF) ; 0 HTML-only chars → faithful render, nothing clipped/lost.

## 2. Required text fixes (whitespace-collapsed PDF text, confirmed in HTML)

| Check | Result | Evidence |
|---|---|---|
| `低位功能码=1` ×2 (table row + root cause) | **PASS** | p2 table row 3 现象 cell `0x683a8001（Ra=1、Rb=26，低位功能码=1）` (raw text wraps `低`/`位功能码=1` across two lines, hence raw=1 / collapsed=2) and 根因 cell `原实现把低位功能码=1 当作“不写链接”的 ret`; total 2, no others |
| no `fn2` remnants | **PASS** | `fn2` / `FN2` = 0 (PDF & HTML) |
| `C07 帧 2 无停顿、等于模型值` | **PASS** | p10 y=442.6, exact once: `…比模型值更长，C07 帧 2 无停顿、等于模型值，见各配置 sim.log；…` |
| no `iter-mul* 还需同步` line | **PASS** | `iter-mul* 还需同步` = 0, `还需同步` = 0; p11 lab2_1 other-config comment is now 2 lines (verbatim HTML `<pre>`) |
| no `fn 位（含 IR[1:0]` / `表 2.3 中记作` | **PASS** | both 0; `IR[1:0` = 0; `记作` = 0; `表2.3` = 0. Remaining `fn 位本身不影响行为` (p1) ×1 and 3 legit `IR[...]` refs (ALU literal IR[20:13], 访存位移 IR[15:0], sext21(IR[20:0])) |

## 3. Left alignment, gaps, overflow, tables, headings

| Check | Result | Evidence |
|---|---|---|
| HTML alignment | **PASS** | `text-align:left`; `justify` count = 0; `overflow-wrap:anywhere` still present |
| Gap scan (all lines, all pages) | **PASS** | Inter-char gap between adjacent glyph boxes from `rawdict`: **0 gaps > 2.5 pt on 11 pages; per-page max 0.02–0.52 pt**. Sole exception: p9 y=141.7 header `单元数最差裕量` 6.12 pt — one PyMuPDF span spanning two header cells across rule x≈292.1; char-level check puts `单元数` in col 4 and `最差裕量` in col 5, visually in separate cells |
| **p3 justified over-stretch gone** | **PASS** | Previously stretched line p3 y=126.9 (`writeback.out、memory.out、…0 失配（见`, 44 chars): x0=39.8, **x1=378.0**, gap min −0.70 / **max 0.46 pt** (wave-5: 21 gaps × 8.46 pt). Next line y=143.4 `EVIDENCE_OPTIONAL/lab2_1/difftest2/ 下的 difftest2_summary.md）。` x1=396.8. p3 body lines ragged right x1 352.1–553.9, 19–84 chars/line |
| **p10 formula line gaps normal** | **PASS** | Formula paragraph now wraps over 4 lines y=361.6 / 378.1 / 393.9 / 410.4, x0=39.8, x1=531.2 / 548.0 / 465.6 / 551.3, **max gap 0.00–0.46 pt** (wave-5: four 22.5 pt gaps); reads `30×3×(18+1)=1710；…30×10+3=303（EMIT 与下一组 CALC 重叠，只多出尾组 3 拍）。` |
| No overflow / clipping / overlap | **PASS** | Text x range 39.8–555.6 pt (page 594.96; box right edges 555.8); y max 793.2 (p3); **0 text–text overlaps and 0 text–image overlaps on all 12 pages**; all images inside margins |
| lab2_1 table 14 rows, p4+p5, repeated header | **PASS** | p4 12×10 (header + 11: pipe-combo, pipe-earlyld, pipe-bid, pipe-nohaz, pipe-alusub, pipe-fwd, iter-mul32, iter-mul16, pipe-nofwd, iter-mul8, iter-mul4), bbox (40.2, 264.2, 555.5, 767.7); p5 4×10 (header identical cell-for-cell + serial, iter-mul2, iter-mul1), bbox (40.2, 45.5, 555.6, 221.1). 14 data rows, no split row |
| lab2_2 table 9 rows, p9 | **PASS** | 10×13 (header + P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2_TK2, P_OC2, P_OC1), bbox (40.2, 139.3, 555.5, 634.9) |
| p2 root-cause table | **PASS** | 5×5 (header + iter 39→40, 40→47, 47→48, 48→56), bbox (40.2, 455.4, 555.5, 742.9) |
| MET single-line | **PASS** | 23/23 rows: exactly one `MET` span (MicrosoftYaHei 8.0 pt, single line) per row; no split `ME`/`T`; config names 23/23 single-line spans (7.6 pt Consolas-Bold) |
| Stars correct | **PASS** | p4 5 (pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4) + p5 2 (iter-mul2, iter-mul1) = 7; p9 8 (all except P_OC2_TK2); each a single `★` span at x=536.6. Matches Pareto fronts recomputed from `results/lab2_1/dse_*/summary.json` (7) and `results/lab2_2/dse_*/summary.json` + `frame_cycles.txt` (8); matches §2.5 / §3.5 prose |
| Cells not crossing rules | **PASS** | Char-level containment vs row×col cell rects: **0 violations** across 1273 (p4) + 426 (p5) + 969 (p9) + 780 (p2) non-space glyphs (0.2 pt tolerance); visual 250 dpi crops of p4/p5/p9 tables confirm glyphs clear of rules (p9 `单元数` / `最差裕量` separated by rule) |
| Headings 18 in order | **PASS** | 18 headings (title 19.0 pt, H2 14.0 pt, H3 11.8 pt) = HTML `h1/h2/h3` sequence exactly: p1 51.1 `基于 AI 的数字系统设计：Lab 2 实验报告`; p1 134.4 `1. 概述与 AI 协作方式`; p1 493.7 `2. lab2_1：Alpha 子集 5 级流水 CPU`; p1 525.3 `2.1 指令集与编码`; p1 705.3 `2.2 微架构（基线 pipe-fwd）`; p2 346.0 `2.3 AI 生成与修改过程（迭代记录）`; p3 170.5 `2.4 全量测试结果`; p4 154.0 `2.5 设计空间探索（面积 vs 平均 CPI）`; p6 60.9 `3. lab2_2：参数化二维卷积加速核`; p6 93.3 `3.1 计算规则与接口时序`; p6 343.8 `3.2 架构`; p6 680.5 `3.3 AI 生成与验证`; p7 105.3 `3.4 全量功能测试结果与波形`; p9 46.0 `3.5 设计空间探索（面积 vs 平均周期数）`; p11 60.9 `4. 交付物、验证与复现`; p11 93.3 `4.1 提交包内容（Lab2_Report_team12.zip）`; p11 360.3 `4.2 复现命令（XLAB 节点）`; p11 706.0 `4.3 验证汇总` |

## 4. Stale scan (whitespace-collapsed PDF text + HTML body)

| Pattern | PDF | HTML | Note |
|---|---|---|---|
| `teamXX`, `待补`, `results/verify`, `report/notes`, `同时支配了它们`, `拍数与此相同`, `MULQ 64 拍`, `stride=2`, `S=1, PAD=1`, `（自定义变体）`, `自定义`, `待定`, `TODO`, `FIXME`, `TBD`, `XXX`, `NaN`, `undefined`, `results/`, `**` | **0** | **0** | clean |
| `1.68` | 1 | 1 | only inside `71.68%` (p5 iter-mul2 CPI Δ); no standalone |
| False positives cleared | — | — | `STRIDE=2` (p6 §3.1 public-test geometry), `STRIDE=1、PAD=1` (p9 §3.5 conditions) are legit non-stale forms |
| Extra variants (`fn2`/`FN2`, `IR[1:0`, `记作`, `表2.3`, `还需同步`, `=1,PAD=1`) | 0 | 0 | clean |

## 5. Data integrity (full-row check + 3-row spot-check) and §4.2 / §4.3 rendering

Full check: **all 14 lab2_1 + 9 lab2_2 table rows match `results/*/summary.json` + `frame_cycles.txt`** (area 1 dp with commas, cell count commas, slack 3 dp, MET = `timing_met`, mean CPI 6 dp / three frame cycles + avg, area Δ / CPI Δ / cycle Δ 2 dp, stars) — **0 mismatches**. Formulas: Δ = vs pipe-fwd base (150,491.32 µm², 3.160133088 CPI) and P_OC1 base (14,198.258 µm², 1710 cycles avg).

| Spot-check row (page) | Raw results | Table cells in PDF |
|---|---|---|
| pipe-nohaz (p4) | `cell_area_um2=150444.15`, `cell_count=34254`, `worst_slack_ns=18.916`, `timing_met=true`, `mean_cpi=3.0973296658` | 150,444.1 · 34,254 · 18.916 · MET · 3.097330 · −0.03% · −1.99% (no star) |
| iter-mul2 (p5) | `cell_area_um2=142421.001`, `cell_count=31479`, `worst_slack_ns=19.336`, `mean_cpi=5.4252265007` | 142,421.0 · 31,479 · 19.336 · MET · 5.425227 · −5.36% · 71.68% · ★ |
| P_OC3_TK3 (p9) | `cell_area_um2=39591.946`, `cell_count=13788`, `worst_slack_ns=0.002`, `frame_cycles=270/270/270` (avg 270.00) | 39,591.9 · 13,788 · 0.002 · MET · 270 / 270 / 270 · 270.0 · 178.85% · −84.21% · ★ |

| Check | Result | Evidence |
|---|---|---|
| §4.2 code block renders 1:1, no wraps | **PASS** | Box (39.8, 386.2, 555.8, 638.2); **16 rendered lines = 16 non-blank HTML `<pre>` lines, each string-identical** (incl. `make xrun … # 期望 ALL TEST CASES PASSED (56/56)，Mean CPI 3.160133088`, `RUN=$(ls -t build/sim/xrun \| head -1)     # 取本次生成的最新运行目录名`, `make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'`, 2-line lab2_1 other-config comment, `make dse DSE_ARGS='--name P_OC1'`, 2-line lab2_2 other-config comment); all x0=47.2, max right x=503.1 → ≥52.7 pt inside box; 2 blank `<pre>` lines preserved (27.0 pt gaps); note callout (39.8, 646.5, 555.8, 694.5) intact, text x 48.8–549.5 |
| §4.3 bullets render correctly | **PASS** | 4 `<li>` items (lab2_1; lab2_2; 给定文件哈希; 版本管理), 4 square bullet markers (3.7 pt, x=43.5–47.2): 1 on p11 (y=733.5) + 3 on p12 (y=51.0 / 117.8 / 184.5); text x0=56.2; item 1 p11 y=728.4–761.4, items 2–4 p12 y=45.9–195.1; closing line `全部数值来自各配置实际仿真/综合产物（2026-12-16）。` p12 x0=39.8, y=215.8 |

## 6. Visual check (110 dpi full pages: 3,4,5,9,10 + contact sheet of 1,2,6,7,8,12; 180–250 dpi crops)

- **p3**: left-aligned natural rag, no loose gaps; 图 2-1 legible; 2-line centred caption; bottom 16.7 pt above footer, no clipping.
- **p4**: §2.5 intro + lab2_1 table rows 1–11 crisp; headers 2-line, MET/stars clear, cells inside rules; 42.2 pt above footer.
- **p5**: repeated header + 3 rows; 图 2-2 legible; §2.5 discussion; 69.9 pt blank (section end).
- **p9**: §3.5 + lab2_2 table 9 rows; `单元数` / `最差裕量` in separate cells across rule; 178.6 pt blank below (图 3-4 on p10).
- **p10**: 图 3-4 + caption at top; formula paragraph natural spacing; `C07 帧 2 无停顿、等于模型值` visible; 105.2 pt blank (section break before §4).
- **p11**: §4/§4.1 (5 bullets), §4.2 code block no wrap, note callout, §4.3 bullet 1; 34.7 pt above footer.
- **p1, p2, p6, p7, p8, p12**: clean; p2 5×5 table readable with `低位功能码=1` in row 3; p7 图 3-1 + caption (221.4 pt blank below); p8 图 3-2/3-3 + captions; p12 bullets 2–4 + closing line (69 % blank trailing page, content complete).

## Notes (non-blocking, 0 severity)

- N1: Known page-break whitespace remains (p7 221.4 pt, p9 178.6 pt, p10 105.2 pt, trailing p12) — layout artefact, content complete.
- N2: 图 3-2/3-3 raster images print `Source: results/vcd/lab21_…vcd` inside the PNG (pixel-identical to unchanged assets); not PDF text (`results/` text hits = 0); VCDs are delivered under `EVIDENCE_OPTIONAL/waveforms/` in the zip. Pre-existing, unchanged from wave 5.
- N3: `page.find_tables().extract()` emits underscores of Consolas identifiers on a separate pseudo-line (e.g. `P OC3 TK9\n_ _`); span-level check shows every config name is one single-line span (`P_OC3_TK9`), confirmed visually. Extraction quirk only.
