# Wave-5 FINAL PDF audit — `report/Lab2_Report_team12.pdf`

Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab` (read-only audit; no git command run; only this file written). Temp artifacts (outside repo): `C:\Users\DELL\AppData\Local\Temp\v5_audit\` (12 page renders at 110 dpi + 300–600 dpi crops + PyMuPDF dumps). Tools: PyMuPDF 1.27.2.3, Pillow, numpy, Python 3.14.4.

## Verdict: **PASS WITH FIXES** — 0 BLOCKER, 0 MAJOR, **2 MINOR** (both cosmetic justified-line stretch), 5 NOTE

Everything in the wave-5 checklist passes except the promised "no justified over-stretch on p3": CSS `overflow-wrap:anywhere` is present (`report/lab2_report.html:7`) and the long path stays whole on its own line, but the preceding p3 line is still justified with **8.46 pt gaps between every character** (21 gaps, 0.81 em at 10.5 pt) — visually loose and char-split in raw extraction (MINOR-1, same phenomenon as v4 NOTE-3). A second, similar stretch remains on the p10 formula line (four 22.5 pt gaps around the two colons, MINOR-2). No content, numbering, hash, font, image, table, footer, or stale-text defect.

## 0. Artifacts (hashes / sizes)

| File | sha256 | bytes | Result |
|---|---|---|---|
| `report/Lab2_Report_team12.pdf` | `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` | 1,967,218 | **match** |
| `report/lab2_report.html` | `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f` | 42,772 | **match** |
| `submission/Lab2_Report_team12.zip` | `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52` | 4,147,553 | **match**; 399 entries, `testzip()=None`; zip copy `Lab2_Report_team12/Lab2_Report_team12.pdf` is byte-identical (same sha256) |

## 1. Structure, metadata, footers, fonts, images, glyphs

| Check | Result | Evidence |
|---|---|---|
| 12 pages, A4 portrait | **PASS** | `page_count=12`; all pages 594.96 × 841.92 pt = 209.9 × 297.0 mm, rotation 0 |
| Metadata | **PASS** | `format=PDF 1.4`, `title="Lab 2 实验报告（第 12 组）"` (= HTML `<title>`), `author="第 12 组 (Team 12)"`, `subject="基于 AI 的数字系统设计 Lab 2"`, `creator="report/build_report.py"`, `producer="Skia/PDF m159"`, `creationDate=modDate="D:20261216141538+00'00'"`, `encryption=null`, `is_repaired=False`, 0 embedded files |
| Footers on all pages | **PASS** | 12/12 pages, regex `^第 \d+ 页 / 共 12 页$` matches exactly once per page, 1 span each, 7.5 pt, color `#737373`. bbox p1–p9 (263.7, 809.9, 331.2, 817.4), p10–p12 (261.9, 809.9, 333.1, 817.4); centres 297.45/297.50 vs page centre 297.48 (centred); footer bottom 817.4 → 24.5 pt clear of page edge |
| Footer vs content | **PASS** | Min gap content-bottom (incl. tables/drawings/images) to footer top = **16.7 pt** (p3); others p7 221.4, p8 68.8, p9 174.7, p10 138.2, p11 21.9, p12 583.6. 0 overlaps |
| **All fonts embedded incl. footer** | **PASS** | 7 fonts total, **7/7 Type0/Identity-H + CIDFontType2 + FontFile2 TrueType subsets**, 0 non-embedded fonts: MicrosoftYaHei-Bold (xref 4, 255,363 B), MicrosoftYaHei (5, 650,987 B), Consolas (8, 30,161 B), Consolas-Bold (15, 20,431 B), CambriaMath (30, 40,195 B), NSimSun (37, 141,686 B), **OJZIHJ+SimHei Regular (xref 1050, footer only, all 12 pages; FontFile2 xref 1052, `extract_font` 120,775 B)**. v4 MINOR-1 fixed |
| No tofu / glyph integrity | **PASS** | `get_texttrace()` all pages: 16,478 non-space glyphs, **gid==0 count = 0** on every page (footer included); 0 U+FFFD; 0 □/■ |
| 6 images = current assets | **PASS** | Exactly 6 `/Image` XObjects in whole xref table (11, 18, 23, 26, 27, 33), each placed once; pixel compare vs `report/assets/*.png` (flattened RGB): **MAE 0.0000, max diff 0 for all 6** (identical) |
| Captions unique, 图 2-1…3-4 | **PASS** | 6 captions, unique, reading order 2-1 (p3), 2-2 (p5), 3-1 (p7), 3-2 (p8), 3-3 (p8), 3-4 (p10); each 7.0–7.7 pt below its image, same page |

| Caption | Page | XObject | Asset (px) | bbox (pt) | Eff. DPI | Cap gap |
|---|---|---|---|---|---|---|
| 图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）：主要 CPI 来源是分支密集（btest1/2）、取指未命中密集（大程序）和访存密集的编译生成程序 | 3 | 11 | `fig_lab21_cpi_cases.png` 1350×840 | (78.7, 414.7, 516.7, 687.7) | 222 | +7.7 |
| 图 2-2 lab2_1 面积–平均 CPI 散点与帕累托前沿（★为前沿配置） | 5 | 18 | `fig_lab21_pareto.png` 1230×780 | (96.7, 230.2, 498.7, 485.2) | 220 | +7.7 |
| 图 3-1 卷积加速核 C03 波形（P_OC=1，窗口 cycles 1945–2004）：两次反压停顿（out_valid=1 且 out_ready=0，out_data 保持 0x34E=846 与 0x3AC=940）与最终握手沿 1973（busy 1→0，done 单拍脉冲） | 7 | 23 | `lab22_wave_C03.png` 2550×1729 | (52.5, 183.7, 543.0, 516.0) | 374 | +7.0 |
| 图 3-2 lab2_1 波形（05-loop，cycles 21–60）：bgt 指令每 4 拍 taken 一次（redirect=1，黄底），下一拍 IF/ID 清零、ID/EX 有效位清零（气泡，蓝底），PC 由错误路径 0x10 跳到目标 0x4 并重新填充，这就是 EX 解析分支的 2 拍惩罚 | 8 | 26 | `wave_lab21_branch.png` 2400×1187 | (60.7, 45.0, 534.7, 279.7) | 365 | +7.7 |
| 图 3-3 lab2_1 波形（12-copy，cycles 47–56）：cycle 50 STORE 0xa→0x1008（mem_stall_w=1 等待 store 被接受）；cycle 51 BUS_LOAD 0x1008（mem_stall_w=1 等待 tag 2）；cycle 52 mem2proc_response=2 接受并记录 tag，cycles 51–55 mem_stall_w=1（请求拍 51 + 等待拍 52–55）冻结前三级（IF/ID、ID/EX、EX/MEM），其中 cycles 52–55 给 MEM/WB 插气泡；cycle 56 mem2proc_tag=2 返回 0xa，停顿撤销并提交（注：cycle 50 的 tag 1/0x555 为后台 I-cache 填充） | 8 | 27 | `wave_lab21_mem.png` 2400×1812 | (60.7, 321.7, 534.7, 680.2) | 365 | +7.0 |
| 图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★） | 10 | 33 | `fig_lab22_pareto.png` 1230×780 | (96.7, 45.0, 498.7, 300.0) | 220 | +7.7 |

HTML↔PDF parity: HTML body = 16,338 non-whitespace chars; PDF minus footers = 16,379; first diff = start of p5 repeated table header; tails identical; delta 41 = length of the repeated header → PDF is a faithful render of the final HTML, nothing clipped/lost.

## 2. Final-fix text checks (whitespace-collapsed PDF text)

| Check | Result | Evidence (exact) |
|---|---|---|
| Increments 1,811.4 / 2,137.3 / 1,974.4 | **PASS** | p10: `P_K=1 时每加一路约多 1,974.4 µm²（P_OC1→2 多 1,811.4，P_OC2→3 多 2,137.3），P_K=2 时约多 4,973.9 µm²`. Each occurs once. Cross-check exact values in zip `dse_summary.json`: P_OC1 14,198.258, P_OC2 16,009.644, P_OC3 18,146.982 → 1,811.386 → 1,811.4 ✓; 2,137.338 → 2,137.3 ✓; mean 1,974.362 → 1,974.4 ✓ |
| Cell counts comma formatted | **PASS** | 23/23 单元数 cells ≥1,000 use commas: p4 32,996 / 34,406 / 34,239 / 34,254 / 32,774 / 34,294 / 33,493 / 32,663 / 33,604 / 32,208 / 31,775; p5 32,544 / 31,479 / 31,388; p9 37,150 / 21,674 / 13,788 / 11,000 / 9,827 / 5,488 / 7,995 / 4,610 / 3,896. (Cycle cells 1170 / 1710 / 1170.0 / 1710.0 are cycles, not cell counts — unformatted, consistent across the table) |
| "按默认 benchmark 尺寸（out_ready=1）计算：P_OC1：…P_OC3_TK2_OVL：30×10+3=303（EMIT 与下一组 CALC 重叠，只多出尾组 3 拍）" | **PASS** | p10, exact (nospace): `按默认benchmark尺寸（out_ready=1）计算：P_OC1：30×3×(18+1)=1710；P_OC2：30×(18+2)+30×(18+1)=1170；P_OC3：30×(18+3)=630；P_OC3_TK2：30×(10+3)=390；P_OC3_TK3：30×(6+3)=270；P_OC3_TK5：30×(4+3)=210；P_OC3_TK9：30×(2+3)=150；P_OC2_TK2：30×(10+2+10+1)=690；P_OC3_TK2_OVL：30×10+3=303（EMIT与下一组CALC重叠，只多出尾组3拍）。` |
| x_val dataflow bullet (TK reads P_K inputs) | **PASS** | p6 §3.2 5th bullet: `数据流与复用：整体是输出驻留（output-stationary）数据流：…每拍每个抽头读一个输入值，由 P_OC 路乘法共享（默认 P_K=1 时即每拍一个 x_val）；权重每拍读 P_OC 路（TK 变体读 P_K×P_OC 路），同一权重在整帧所有空间位置上重复使用；默认配置下 CALC 与 EMIT 串行，OVL 变体用两组 bank 让两者重叠。` (`x_val` ×1) |
| 图 3-3 caption wording | **PASS** | p8: `…cycles 51–55 mem_stall_w=1（请求拍 51 + 等待拍 52–55）冻结前三级（IF/ID、ID/EX、EX/MEM），其中 cycles 52–55 给 MEM/WB 插气泡；cycle 56 mem2proc_tag=2 返回 0xa，停顿撤销并提交（注：cycle 50 的 tag 1/0x555 为后台 I-cache 填充）` — matches in-figure notes 4–6 |
| §4.2 comments/commands no wrap | **PASS** | p11 code box (39.8, 386.2, 555.7, 651.0): 17 rendered lines, each = one source line, max right x 503.1 → ≥52.3 pt inside box. Single rendered lines: `make xrun   # 期望 ALL TEST CASES PASSED (56/56)，Mean CPI 3.160133088`; `RUN=$(ls -t build/sim/xrun | head -1)     # 取本次生成的最新运行目录名`; `make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'`; 3-line lab2_1 other-config comment (`# 其它配置：先备份现有 verilog/，用 lab2_1/configs/<cfg>/rtl/ 的 9 个 .v 覆盖 verilog/，` / `# 再依次重新执行 make xrun、RUN=$(ls -t build/sim/xrun | head -1) 与 make dse（--name 改为 <cfg>）` / `# （iter-mul* 还需同步 ex_stage.v 的 MUL_BITS 与 pipeline.v 的实例化覆盖）`); lab2_2 block (`make xrun … 10/10 … 1710 周期`, `make dse DSE_ARGS='--name P_OC1'`, 2-line other-config comment). Note callout (rtl_fingerprint / +case / 8 GB / 2 CPU) intact |
| §2.3 difftest2 sentence: 9 variants + 270 组 | **PASS** | p3: `此后又把随机差分扩展到 30 个程序（原有 20 个加新生成 10 个）和另外 9 个变体（pipe-earlyld、pipe-bid、pipe-nohaz、pipe-alusub、pipe-combo、iter-mul16、iter-mul32、iter-mul4、iter-mul2），每个变体各与基线对比一遍，共 270 组；writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。` 9 names ✓, 270 = 30×9 ✓; p11 `20 程序 × 3 变体 + 30 程序 × 9 变体，共 330 组` ✓ (60+270) |
| §1 cleanroom wording | **PASS** | p1: `面积未在洁净室重新综合，数值取自提交时的综合结果；综合与洁净室复现用的是同一份 RTL 快照（lab2_1 的 rtl_fingerprint 在仿真、综合与洁净室复现的 summary 之间一致；lab2_2 的 conv_accel.v 在洁净室、提交 RTL 与综合 run_manifest 记录中的 SHA-256 一致）。` (HTML `重新综合` ×1) |
| §4.3 golden_result wording | **PASS** | p12: `…lab2_1 的 280 个 golden_result 文件体积较大，未纳入工作区与 git（.gitignore 显式排除），在节点与本地原始包逐一比对同样 280/280 一致。` |
| §4.3 lab2_2 MINOR wording | **PASS** | p12: `审计（行为模型随机参数验证）0 BLOCKER/0 MAJOR（另有 4 项 MINOR：3 项流程/记录类 + 1 项 RTL 健壮性提示，6 项 NOTE）；全部配置记录均已按配置归档在 lab2_1/configs/ 与 lab2_2/configs/ 下，汇总证据在 EVIDENCE_OPTIONAL/。` |
| §2.4 pointer removed | **PASS** | Whole PDF/HTML contain only 2 `§` refs: `§2.2` (p7 lead-in → target exists), `§2.5` (p9 §3.5 → target exists). No `§2.4` / `第 2.4 节` anywhere; §2.4 paragraph now only says `（逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv）` and `（图 2-1 是 CPI 最高的 24 例）`. `表 2.3` (p1) and `README 第 2 节` (p6) are external handout references, unchanged |
| OVL table desc "双缓冲" intact | **PASS** | p9 row P_OC3_TK2_OVL desc: line 1 `P_OC=3，P_K=2 + 双缓冲` (x 110.2–208.0 inside col 108.2–215.1, 7.1 pt clear), line 2 `双累加器乒乓：组 g 的` — no orphan `冲` |
| MET single-line | **PASS** | 23/23 rows: exactly one span `MET` per row (p4 11, p5 3, p9 9), all at the same baseline as the numeric cells, 0 split `ME`/`T` |
| Table cells not crossing column rules | **PASS** | Programmatic span-vs-cell containment over all 3 DSE tables: 0 non-space glyph overflows (only trailing whitespace spans exceed). Visual 300–600 dpi crops confirm glyphs stay inside ruled cells. The single flagged span `单元数最差裕量` (p9 header) is a PyMuPDF merge of two runs: `单元数` x 264.96–288.36 and `最差裕量` x 294.47–325.67, rule at x=292.12 → 3.8 / 2.8 pt clearance, visually in separate cells |
| **No justified over-stretch on p3 (overflow-wrap effect)** | **FAIL → MINOR-1** | p3 y≈138 line (`x 39.8–555.8`, 44 chars): **21 inter-glyph gaps of 8.46–8.47 pt** (0.81 em at 10.5 pt) vs ≤1.2 pt on normal p3 lines; rendered `writeback.out 、 memory.out 、 终 止 状 态 和 指 令 数 全 部 一 致 ， 0 失 配 （ 见` (visually loose; `get_text("text")` emits one char per line for this line, p3 lines 6–28). CSS `overflow-wrap:anywhere` *is* applied and the path `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。` sits unbroken (0 gap) on the next line, but Chromium did not break it, so the preceding line is still justified-stretched (same as v4 NOTE-3) |

## 3. Stale scan (whitespace-collapsed PDF text + raw HTML)

| Pattern | Hits | Note |
|---|---|---|
| `teamXX`, `待补`, `同时支配了它们`, `结果/verify`, `results/verify`, `report/notes`, `拍数与此相同`, `默认配置下：P_OC1`, `默认配置下：`, `MULQ 64 拍`, `stride=2`, `S=1, PAD=1`, `（自定义变体）`, `TODO`, `**`, `FIXME`, `TBD`, `XXX`, `自定义`, `待定`, `NaN`, `undefined`, `results/` | **0** (PDF and HTML) | clean |
| `1.68` standalone | **0** | `1.68` occurs once, inside `71.68%` (p5 iter-mul2 CPI Δ) |
| `；cycle 50 STORE`, doubled `cycle 50 STORE` | **0** / **1** | single occurrence in the 图 3-3 caption |
| Doubled fragments (`。。/，，/；；/：：/的的/了了/…`, `（）`, dup words) | **0** | only table-number repeats (150 150 150 etc. = C09/C10 f1/f2 columns) and `48→56 56/56` across a cell boundary |
| Broken parens/quotes | **0** | full-width （190/190, ASCII ( 21/21, “” 2/2, nesting balanced, 0 unclosed |
| False positives cleared | — | `STRIDE=2` (§3.1 public-test geometry), `STRIDE=1、PAD=1` (§3.5), `访存`/`访存请求` across two lines of the pipe-earlyld cell (short title + detail), `插气泡` ×2 (§2.2 + 图 3-3 caption), `双缓冲` ×3, `第 2 组` (`OUT_C=3 分 2 组`) |
| In-raster `results/vcd/…` | NOTE-3 | PDF text 0 hits, but 图 3-2/3-3 rasters print `Source: results/vcd/lab21_05-loop.vcd` / `results/vcd/lab21_12-copy.vcd`; VCDs are delivered at `EVIDENCE_OPTIONAL/waveforms/` |

## 4. Tables

| Table | Result | Evidence |
|---|---|---|
| p2 root-cause table | **PASS** | 5 rows × 5 cols, bbox (40.2, 455.4, 555.5, 742.9); header + 4 iterations (`39→40`, `40→47`, `47→48`, `48→56`) |
| lab2_1 table, p4 + p5 with repeated header | **PASS** | p4 12×10 (header + 11: pipe-combo, pipe-earlyld, pipe-bid, pipe-nohaz, pipe-alusub, pipe-fwd, iter-mul32, iter-mul16, pipe-nofwd, iter-mul8, iter-mul4), bbox (40.2, 264.2, 555.5, 767.6); p5 4×10 (**identical repeated header** + serial, iter-mul2, iter-mul1), bbox (40.2, 45.5, 555.6, 221.1). 14 config rows total, no row split |
| lab2_2 table, p9 single page | **PASS** | 10 rows × 13 cols, bbox (40.2, 139.3, 555.5, 634.9); header + 9 (P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2_TK2, P_OC2, P_OC1) |
| Stars in Pareto column | **PASS** | p4 5 (pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4), p5 2 (iter-mul2, iter-mul1), p9 8 (all except P_OC2_TK2); all `★` at x=536.6, column 10/10/13; matches prose frontiers (7 in §2.5, 8 in §3.5) |
| Config names single line | **PASS** | 23/23 exact single-line names (line height 7.6 pt); `pipe-earlyld` shares its baseline with the desc first line but is its own single-line span |
| Headers readable | **PASS** | 2-line headers (`面积 / µm²`, `最差裕量 / ns`, `平均 / CPI`, `C09 / f1` …); p9 `单元数` / `最差裕量` tightly packed but separated by the rule (see §2) |
| Footer overlap | **PASS** | table bottoms p4 767.6 / p5 221.1 / p9 634.9 vs footer top 809.9 → 42.3 / 588.8 / 175.0 pt clear |

## 5. Visual check (all 12 pages rendered at 110 dpi + 300–600 dpi crops)

| Page | One-liner |
|---|---|
| 1 | Title, meta line, §1 (cleanroom wording correct), §2 + §2.1 + §2.2 start; tight, no clipping, 35.4 pt to footer |
| 2 | §2.2 bullets + §2.3 + 5×5 table + closing paragraph; clean |
| 3 | §2.3 9-variant sentence (**one loose justified line, MINOR-1**) + §2.4 + 图 2-1 (legible) + cross-validation paragraph; 16.7 pt above footer, no overlap |
| 4 | §2.4/§2.3 summary + §2.5 + lab2_1 table part 1 (11 rows); slightly loose justified line y≈122 (3.0 pt gaps, NOTE-1); clean |
| 5 | Table part 2 (repeated header + 3 rows) + 图 2-2 (14 labels legible, no overprint; `pipe-nohaz` label flush to marker) + §2.5 discussion; 69.9 pt blank below (section end) |
| 6 | §3 + §3.1 + §3.2 (5 bullets incl. 数据流与复用) + §3.3; clean; mild loose lines y≈127/162 (2.3/3.4 pt, NOTE-1) |
| 7 | §3.3 end + §3.4 + 图 3-1 (crisp) + lead-in sentence; **221.4 pt (26.3 %) blank** below — 图 3-2/3-3 moved to p8 (NOTE-2) |
| 8 | 图 3-2 + 图 3-3 with captions (correct wording, 7.0–7.7 pt gaps); figures legible; 68.8 pt blank below |
| 9 | §3.5 + conditions + lab2_2 table (9×13, MET/names single-line, numbers inside rules, headers readable); **174.7 pt (20.7 %) blank** below — 图 3-4 moved to p10 (NOTE-2) |
| 10 | 图 3-4 + caption + 周期模型验证 paragraph (**formula line has 4×22.5 pt gaps, MINOR-2**) + Pareto/selection paragraph; 138.2 pt blank (page break before §4, intentional) |
| 11 | §4 + §4.1 (5 bullets) + §4.2 code block (no wrap) + note callout + §4.3 bullet 1 complete; 21.9 pt above footer |
| 12 | §4.3 bullets 2–4 + closing line `全部数值来自各配置实际仿真/综合产物（2026-12-16）。` + footer; **69.3 % blank trailing page — known/acceptable, content complete** |

Cross-page checks: 0 text–text overlaps, 0 text–image overlaps on all pages; x-range 39.8–555.8 pt; no content below y=793.2 except footers; all 6 captions attached to their own image.

## 6. Headings (18, in order) and references

18 headings = HTML `h1/h2/h3` sequence exactly (title 19.0 pt, H2 13.99, H3 11.80):

1. 基于 AI 的数字系统设计：Lab 2 实验报告 (p1, y 51.1) — H1
2. 1. 概述与 AI 协作方式 (p1, 134.4) — H2
3. 2. lab2_1：Alpha 子集 5 级流水 CPU (p1, 493.7) — H2
4. 2.1 指令集与编码 (p1, 525.3) — H3
5. 2.2 微架构（基线 pipe-fwd） (p1, 705.3) — H3
6. 2.3 AI 生成与修改过程（迭代记录） (p2, 346.0) — H3
7. 2.4 全量测试结果 (p3, 170.5) — H3
8. 2.5 设计空间探索（面积 vs 平均 CPI） (p4, 154.0) — H3
9. 3. lab2_2：参数化二维卷积加速核 (p6, 60.9) — H2
10. 3.1 计算规则与接口时序 (p6, 93.3) — H3
11. 3.2 架构 (p6, 343.8) — H3
12. 3.3 AI 生成与验证 (p6, 680.5) — H3
13. 3.4 全量功能测试结果与波形 (p7, 105.3) — H3
14. 3.5 设计空间探索（面积 vs 平均周期数） (p9, 46.0) — H3
15. 4. 交付物、验证与复现 (p11, 60.9) — H2
16. 4.1 提交包内容（Lab2_Report_team12.zip） (p11, 93.3) — H3
17. 4.2 复现命令（XLAB 节点） (p11, 360.3) — H3
18. 4.3 验证汇总 (p11, 719.5) — H3

Correct numbering, no gaps/duplicates, every heading has body content below it on the same page (no orphan heading). Section references: `§2.2` (p7) and `§2.5` (p9) both resolve; no dangling references; evidence paths `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md`, `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`, `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs/` exist in the zip.

## 7. Issues

| ID | Severity | Page | Finding | Evidence | Suggested fix |
|---|---|---|---|---|---|
| **MINOR-1** | **MINOR** (cosmetic) | 3 (y≈138) | Promised "no justified over-stretch on p3 (overflow-wrap effect)" not achieved visually: the line before the `EVIDENCE_OPTIONAL/…/difftest2_summary.md` path is still justified to a full 516 pt with per-character gaps | 44 chars, **21 gaps of 8.46–8.47 pt** (0.81 em @ 10.5 pt) vs ≤1.2 pt on normal p3 lines; rendered `writeback.out 、 memory.out 、 终 止 状 态 和 指 令 数 全 部 一 致 ， 0 失 配 （ 见`; `get_text("text")` emits one char per line (p3 raw lines 6–28). `report/lab2_report.html:7` has `p { … text-align:justify; overflow-wrap:anywhere; }` but Chromium keeps the whole path on the next line, so no break opportunity is used. Content/order intact; was v4 NOTE-3, now a committed fix that did not land | Left-align that paragraph (`text-align:left`), or insert `<wbr>` after each `/` in the path (or wrap the path in `word-break:break-all`) so the line can break mid-path; optionally render the path inside its own `<span style="white-space:nowrap">` on a new line and reduce the preceding text; re-build and re-check gap widths |
| **MINOR-2** | **MINOR** (cosmetic) | 10 (y≈405) | Formula line of `周期模型验证` has four very wide justification gaps (2.1 em) around the two colons `P_OC3_TK9 ：` and `P_OC2_TK2 ：` | Line: `30×(4+3)=210；P_OC3_TK9 ：      30×(2+3)=150；P_OC2_TK2 ：      30×(10+2+10+1)=690；`, gaps 22.53 / 22.50 / 22.53 / 22.50 pt (all other gaps ≤0.85 pt). Legible but visibly loose; the v4 NOTE-3 problem on the same paragraph has only partly moved | Put each formula in a `white-space:nowrap` inline-block separated by normal spaces, or left-align the formula list / use a `<code>`/table layout; re-check gap widths |
| NOTE-1 | NOTE | 4, 6, 10 | Other justified lines with moderate per-character stretches (0.2–0.33 em) | p4 y≈122 `除掩码情形，周期精确；变体审计…` 2.98 pt; p6 y≈127 2.27 pt, y≈162 `有符号累加结果，不做偏置…` 3.43 pt; p10 y≈474 2.92 pt, y≈523 3.39 pt, y≈620/637 1.8–2.0 pt; readable, same `justify` root cause | Optional: `text-align:left` or `text-align:justify-last`-style tuning; purely cosmetic |
| NOTE-2 | NOTE | 7, 9, 12 | Mid-document / trailing blanks | p7 221.4 pt (26.3 %) after §3.4 lead-in (图 3-2/3-3 on p8); p9 174.7 pt (20.7 %) after §3.5 table (图 3-4 on p10); p12 583.6 pt (69.3 %) trailing; p5 69.9 pt (8.3 %, section end), p10 138.2 pt (16.4 %, break before §4). Figure-driven (`figure { page-break-inside:avoid }`) or intentional; p12 content complete | Optional only |
| NOTE-3 | NOTE | 8 (图 3-2, 3-3 rasters) | In-figure subtitles still cite `results/vcd/lab21_05-loop.vcd` and `results/vcd/lab21_12-copy.vcd`; VCDs ship under `EVIDENCE_OPTIONAL/waveforms/` (PDF text has 0 `results/` hits; same as v4 NOTE-2) | In-raster text only | Optional: regenerate rasters with the zip path |
| NOTE-4 | NOTE | 5 (图 2-2), 9 (header) | `pipe-nohaz` label sits flush against its marker (readable, v4 NOTE-4); p9 `单元数`/`最差裕量` headers tightly packed (3.8/2.8 pt clear of rule, readable) | Visual 400–600 dpi crops | Optional |
| NOTE-5 | NOTE | all | No PDF outline/bookmarks, page labels or hyperlinks (`get_toc()==[]`, `get_label()==''`, 0 links/annots) | — | Optional for a 12-page course report |

**BLOCKER: 0. MAJOR: 0. MINOR: 2 (both cosmetic justification stretch; content, numbers, order, extraction order and visual integrity unaffected; the only raw-text side effect is that MINOR-1 line extracts one char per line).**

## 8. What changed vs v4 (`results/verify/v4_pdf.md`)

- v4 MINOR-1 (non-embedded `Heiti` footer) → **fixed**: footer now `OJZIHJ+SimHei Regular`, embedded TrueType subset (FontFile2, 120,775 B); 7/7 fonts embedded, 0 non-embedded CID fonts.
- Increments corrected to exact-area rounding: `1,811.4` / `2,137.3` (was 1,811.3 / 2,137.4 in v4), mean `1,974.4`; P_OC3_TK2 area 30,123.4 unchanged.
- Cell counts now comma formatted throughout (incl. p9 37,150 / 21,674 / 13,788 / 11,000 / 9,827 / 5,488 / 7,995 / 4,610 / 3,896).
- p10 cycle model reworded (`按默认 benchmark 尺寸（out_ready=1）计算：…`, `P_OC3_TK2_OVL：30×10+3=303（EMIT 与下一组 CALC 重叠，只多出尾组 3 拍）`); p10 over-stretch reduced from v4 multi-line token split to one line with 4 gaps of 22.5 pt (MINOR-2).
- 图 3-3 caption rewritten (cycles 51–55 freeze wording); §2.3 difftest2 sentence rewritten (9 names + 270 组); §1 cleanroom wording (`面积未在洁净室重新综合…`); §4.3 golden_result wording (not in workspace/git; 280/280 node) and lab2_2 MINOR wording (4 MINOR, 6 NOTE); §3.2 new `数据流与复用` bullet.
- §4.2 comments/commands rewritten, all on single rendered lines, no wrap.
- lab2_1 table split moved: p4 now header + 11 rows, p5 repeated header + 3 rows (serial, iter-mul2, iter-mul1); p9 table single page 9 rows; MET single-line; OVL desc `双缓冲` intact.
- p3 contains the new `overflow-wrap:anywhere` CSS but the p3 justified stretch remains (MINOR-1).
- File size 1,967,218 B (was 1,985,546 B); 12 pages; creationDate 2026-12-16 14:15:38 UTC.

## 9. Method / reproducibility

1. `sha256sum` + `stat` on PDF/HTML/zip; `zipfile` entry count, `testzip()`, and sha256 of the PDF inside the zip.
2. PyMuPDF: `metadata`, `page_count`, `page.rect`, `rotation`, `get_toc`, `get_label`, `get_page_fonts(full=True)`, `extract_font` (bytes per font), `xref_object`/`xref_get_key` on all font descendants/descriptors (FontFile2 for all 7), full `/Image` XObject enumeration, `get_image_info(xrefs=True)`, `extract_image` pixmap vs PIL/numpy pixel diff, `get_text("text"/"dict"/"rawdict"/"texttrace")`, `find_tables()` + per-span cell containment, `get_drawings()`, `get_links()`, `annots()`.
3. Text checks on raw page text, whitespace-collapsed text, and no-whitespace text; per-glyph gap measurement from `rawdict`; HTML body-text vs PDF no-whitespace text parity (delta = repeated p5 header, 41 chars).
4. Zip read-only cross-checks: `dse_summary.json` exact cell areas (P_OC1/P_OC2/P_OC3) for increment rounding, `EVIDENCE_OPTIONAL` paths cited in the report.
5. Visual: `get_pixmap(dpi=110)` for all 12 pages + 300–600 dpi crops of p1/p3/p4/p5/p6/p8/p9/p10/p11/p12 text, all 4 tables, code block, and all 6 figures, inspected in `C:\Users\DELL\AppData\Local\Temp\v5_audit\`.
6. No git command run; no repo file touched except this `results/verify/v5_pdf.md`.
