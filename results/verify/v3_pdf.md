# Final PDF audit (v3) — `report/Lab2_Report_team12.pdf`

- Date: 2026-12-16
- Target: `report/Lab2_Report_team12.pdf`
- SHA-256 (measured): `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` (= expected)
- Size (measured): **1,569,913 bytes** (= expected)
- Tools: Python 3.14 (win32) + **PyMuPDF 1.27.2.3** (`fitz`) for pages / text / blocks / fonts / image xrefs / `find_tables()` / `get_texttrace()` glyph ids / `get_pixmap()` renders; Pillow + NumPy for pixel comparison of the embedded figures against `report/assets/*.png`. Temp PNG/scripts written to `%TEMP%\v3pdf` (outside the repo).
- Scope compliance: read-only on the repo; the only file written is `results/verify/v3_pdf.md`; no git command was run.

## VERDICT: **PASS WITH FIXES**

- **0 BLOCKER, 0 MAJOR, 2 MINOR (cosmetic/visual only), 4 NOTE.**
- Every explicit requirement passes: 12 A4 pages, all fonts embedded, 6 figures present and correctly captioned, Chinese text cleanly extractable, 0 missing-glyph (`gid=0`) glyphs, stale-content scan clean, all 8 recent fixes (3a–3h) verified in the PDF, both DSE tables have header rows on every page they span and **no data row is split across a page boundary**, all headings 1 / 2.1–2.5 / 3.1–3.5 / 4.1–4.3 present in order.
- The two MINOR findings are: (1) three overprinted data labels in 图 2-2, (2) the last page (p12) carries only ~11 % content (83 % blank). Neither affects correctness, text extraction or the submission content.
- Submission-safe as-is; the MINOR items are optional polish.

---

## 1. PDF structure, fonts, images, text integrity — **PASS**

| Check | Expected | Measured | Result |
|---|---|---|---|
| Page count | 12 | **12** | PASS |
| Page size | A4 | 594.96 × 841.92 pt = **209.9 × 297.0 mm** on all 12 pages, rotation 0 | PASS |
| PDF version / encryption | — | PDF 1.4, `needs_pass=0`, `encryption=None` | PASS |
| Metadata title | 第 12 组 | `Lab 2 实验报告（第 12 组）` | PASS |
| Producer / creator | Chromium print | `Skia/PDF m159` / `HeadlessChrome/159 … Edg/159` | PASS (info) |
| Creation date | 2026-12-16 | `D:20261216134006+00'00'` (13:40:06 UTC) | PASS |
| Annotations / links / forms / attachments | none | 0 annots, 0 links, `is_form_pdf=False`, `embfile_names()=[]` | PASS |
| Fonts embedded | all | 6/6 embedded subset Type0/Identity-H TrueType: `MicrosoftYaHei-Bold` (858,248 B), `MicrosoftYaHei` (1,246,728 B), `Consolas` (30,248 B), `Consolas-Bold` (15,296 B), `CambriaMath` (41,372 B), `NSimSun` (240,852 B) — no non-embedded font, no Type3, no base-14 substitution | PASS |
| Images | 6 figures | **6 image xrefs / 6 placements** (see table) | PASS |
| Chinese extractable | yes | 771 distinct chars extracted; 0 × U+FFFD, 0 × `□`, sample lines read correctly e.g. `第 12 组（Team 12） · 日期 2026-12-16 …`, `3.5 设计空间探索（面积 vs 平均周期数）` | PASS |
| Missing-glyph boxes | none | `get_texttrace()`: **0 occurrences of gid 0** for any non-space character over all pages (includes `★ ⌈ ⌉ → ↓ ∈ ≠ ≥ Σ Δ µ ² × · – — −` and all CJK) | PASS |
| Hidden text | none | 0 white-coloured spans, 0 spans below 6 pt (smallest intentional text 8.0 pt footer, 7.3 pt math subscript) | PASS |

### 1.1 Embedded images (6/6) — content verified visually and by pixel match to `report/assets`

| Page | xref | px | Placement rect (pt) | Asset (pixel MAE = 0.0000, identical) | Caption | Fig → caption gap |
|---|---|---|---|---|---|---|
| 3 | 11 | 1350×840 | (78.7, 274.5)–(516.7, 546.7) | `fig_lab21_cpi_cases.png` | 图 2-1 | 7.8 pt |
| 5 | 18 | 1230×780 | (96.7, 255.0)–(498.7, 510.0) | `fig_lab21_pareto.png` | 图 2-2 | 7.7 pt |
| 7 | 23 | 2550×1410 | (52.5, 45.0)–(543.0, 315.7) | `lab22_wave_C03.png` | 图 3-1 | 7.8 pt |
| 7 | 24 | 2400×999 | (60.7, 357.7)–(534.7, 555.7) | `wave_lab21_branch.png` | 图 3-2 | 7.0 pt |
| 8 | 27 | 2400×1468 | (60.7, 45.0)–(534.7, 335.2) | `wave_lab21_mem.png` | 图 3-3 | 7.8 pt |
| 10 | 32 | 1230×780 | (96.7, 45.0)–(498.7, 300.0) | `fig_lab22_pareto.png` | 图 3-4 | 7.7 pt |

All PNG, 8 bpc, ICCBased, losslessly embedded (decoded pixels byte-identical to the asset, MAE 0.0000 on RGB). Every caption sits **below** its image on the same page. Visual inspection of each extracted figure confirms the mapping: p3 = baseline `pipe-fwd` top-24 CPI bar chart (24 bars, `00-halt`/`halt` at CPI 10, title "56-case mean CPI = 3.1601"); p5 = lab2_1 Pareto scatter (axes "mean CPI"/"Cell Area (um^2)", 7 stars on the red front); p7 top = "Lab 2.2 conv_accel (P_OC = 1) — Synopsys VCS VCD waveform, case C03 …" (STALL 1 cycles 1948–1950, STALL 2 1970–1972, final handshake 1973); p7 bottom = "lab2_1 pipeline waveform: taken-branch redirect … (test 05-loop)" cycles 21–60; p8 = "lab2_1 pipeline waveform: data-memory store/load handshake … (test 12-copy)" cycles 47–56; p10 = lab2_2 Pareto scatter (axes "avg cycles C09f1/C10f1/C10f2", 8 stars + `P_OC2_TK2` off-frontier dot).

---

## 2. Stale-content scan over the full extracted text — **PASS (clean)**

Full text = `"\n".join(page.get_text("text"))` over 12 pages (28,182 chars). Counts are exact substring/regex hits on that text.

| Term | Hits | Result | Evidence |
|---|---|---|---|
| `teamXX` | 0 | PASS | — |
| `待补` | 0 | PASS | — |
| `1.68` | **1** | PASS (legit data) | p5 only, inside `71.68%` (iter-mul2 `CPI Δ`): `142,421.0 / 31479 / 19.336 / MET / 5.425227 / -5.36% / 71.68% / ★`. Derived check: 5.425227 / 3.160133 − 1 = **+71.68 %** → correct value, not the stale slack. No `1.68` elsewhere; all `ns` values are `30 ns`, `10 ns`, `2.273 ns`, `0.521 ns`, `0.002 ns`, `0.000 ns`. |
| `PENDING 记录` | 0 | PASS | — |
| `缺失项以 PENDING` | 0 | PASS | — |
| `模块任务` | 0 | PASS | — |
| `TODO` / `TBD` / `FIXME` / `TBA` / `XXX` | 0 | PASS | — |
| `**` (markdown bold leak) | 0 | PASS | — |
| `（自定义变体）` / `自定义变体` / `自定义` | 0 | PASS | replaced by `双缓冲重叠变体（OVL）` in §3.2 and `四合一优化（alusub+bid+earlyld+nohaz）` in §2.5 |
| `PENDING` (upper case) | **1** | PASS (allowed context only) | p11, §4.1: `MANIFEST.txt / manifest.json：逐文件大小与 SHA-256，并内置缺失项（PENDING）清单，本次为 0 项。` (line-wraps as `…本次为 0` / `项。`) |
| `pending` (lower case) | 1 | PASS (RTL identifier) | p2, §2.2: `…填充门控（顶层记录已接受的取指请求行地址与 tag（imem_fill_pending/tag/line）…` — signal name, not the marker |
| `�` / `？？` / `???` / `占位` / `placeholder` / `待定` / `待填` / `待完成` / `草稿` / `临时` / `略去` / `此处` / `同上` / `N/A` / `TBA` / `DRAFT` / `WIP` | 0 | PASS | — |
| HTML entities `&…;` | 0 | PASS | — |
| Raw tags `<…>` | 5 | PASS (intended placeholders) | all on p11: `lab2_1/configs/<cfg>/`, `lab2_2/configs/<cfg>/`, `build/sim/xrun/<run>/summary.json`, `configs/lab2_1/<cfg>/`, `configs/lab2_2/<cfg>/` |
| `NaN` / `nan` / `inf` / `None` / `{…}` template residue | 0 | PASS | — |
| `第 N 组` | 2 | PASS | p1 `第 12 组（Team 12）`; p9 `OUT_C=3 分 2 组（第 2 组 1 通道，掩码）` (data text, not a team label) |
| `team\d+` | 1 | PASS | p11 `4.1 提交包内容（Lab2_Report_team12.zip）` — the zip filename |

Cross-check of the HTML source (read-only): `report/lab2_report.html` also contains none of `teamXX`, `待补`, `自定义变体`, `TODO`, `TBD`, `**`.

---

## 3. Fix verification (a)–(h) — **all PASS**

| Item | Requirement | Result | Evidence (quotes normalised for line wraps) |
|---|---|---|---|
| (a) | §3.5 last bullet: TK2 slack **0.521 ns**, not 1.68 | **PASS** | p10, last paragraph of §3.5: `…而且每拍 P_K 深的串行累加链让时序余量迅速变薄：P_OC3 还有 2.273 ns，TK2 只剩 0.521 ns，TK3 是 0.002 ns，TK5/TK9 直接 0.000 ns。` Matches §3.5 table column `最差裕量 ns`: P_OC3 `2.273`, P_OC3_TK2 `0.521`, P_OC3_TK3 `0.002`, P_OC3_TK5 `0.000`, P_OC3_TK9 `0.000`. No `1.68` anywhere near a slack value. |
| (b) | Figure captions unique: 图 2-1 … 图 3-4 | **PASS** | Regex `图\s*\d+-\d+` over full text returns exactly `['图 2-1','图 2-2','图 3-1','图 3-2','图 3-3','图 3-4']` (one occurrence each, no duplicates, no 图 3-5/图 2-3). Captions: p3 `图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）…`; p5 `图 2-2 lab2_1 面积–平均 CPI 散点与帕累托前沿（★为前沿配置）`; p7 `图 3-1 卷积核 C03 波形（P_OC=1，窗口 cycles 1945–2004）…`; p7 `图 3-2 lab2_1 波形（05-loop，cycles 21–60）…`; p8 `图 3-3 lab2_1 波形（12-copy，cycles 47–56）…`; p10 `图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★）`. Each number applied to the correct image (see §1.1). |
| (c) | §2.2 bullets balanced parentheses; `注入气泡。` and `写 cachemem）。` endings | **PASS** | p2 bullet 1: `冒险与停顿：load-use 1 拍气泡（load_use_stall）；访存等待期 mem_stall_w 全局冻结 IF/ID、ID/EX、EX/MEM 并给 MEM/WB 插气泡；分支在 EX 解析，taken 时冲刷 IF/ID+ID/EX 并重定向（惩罚 2 拍）；取指未命中时保持 PC、向 IF/ID 注入气泡。` → （=2, ）=2. p2 bullet 2: `存储器接口：单一共享总线，dmem 优先仲裁；响应按归属门控（imem_resp_gated 仅在 icache 命令实际获准的周期有效）；icache 128 行×8 B 直接映射（cachemem128x64）；填充门控（顶层记录已接受的取指请求行地址与 tag（imem_fill_pending/tag/line），只有当返回数据仍匹配当前取指行时才写 cachemem）。` → （=4, ）=4 (nested pair balanced). Other §2.2 bullets also balanced: `流水级` 5/5, `转发` 2/2, `访存 FSM` 3/3, `提交/终止` 2/2. Whole-document totals: full-width （ = ） = **137**, ASCII ( = ) = **24**. |
| (d) | §2.5 table pipe-combo row has real description, not `（自定义变体）` | **PASS** | p4 table row: 配置 = `pipe-combo`; 微架构说明 = `四合一优化` / `（alusub+bid+earlyld+nohaz）` followed by body text `组合四种低代价优化：共享 ALU + ID 级分支解析 + EX 提前访存 + 取消 load-use 气泡；周期与面积同时改善`; values `148,249.8 / 32996 / 12.356 / MET / 2.824732 / -1.49% / -10.61% / ★`. `find_tables()` cell text confirms: `pipe- combo | 四合一优化 （alusub+bid+earlyld+nohaz） 组…`. Zero occurrences of `自定义变体` in the PDF. |
| (e) | §3.1 OUT_H·OUT_W·OUT_C sentence | **PASS** | p6: `…输出按 [oy][ox][oc] 顺序，oc 最快，一帧共 OUT_H·OUT_W·OUT_C 个输出字（out_ready 恒为 1 时拍数与此相同）；最后一拍握手后 busy 拉低、done 只拉高一拍、out_valid 拉低，下一拍 done 归零。` Exact wording present. |
| (f) | §4.1 file names + cleanroom wording + `PENDING 本次为 0 项` | **PASS** | p11 §4.1 bullets: `lab2_1/configs/<cfg>/：每组 DSE 配置的源码快照（rtl/ 下完整 9 个 .v 文件）、全量仿真记录（sim_summary.json、sim_cases.csv）、综合记录（dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt）。` ; `lab2_2/configs/<cfg>/：各配置 conv_accel.v 快照、全量 sim.log、frame_cycles.txt，以及综合记录（dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt）。` ; `EVIDENCE_OPTIONAL/：审计报告、VCS 交叉验证日志、随机差分测试摘要、波形 VCD 与波形图、洁净室复现记录（lab2_1 与 lab2_2 各自一套）。` ; `MANIFEST.txt / manifest.json：逐文件大小与 SHA-256，并内置缺失项（PENDING）清单，本次为 0 项。` |
| (g) | HTML title / heading shows 第 12 组 (Team 12) | **PASS** | PDF p1 H1 `基于 AI 的数字系统设计：Lab 2 实验报告` (19 pt bold), byline immediately below: `第 12 组（Team 12） · 日期 2026-12-16 · 工具链：Qoder AI Agent（本机）+ XLAB 节点（Cadence Xcelium / Synopsys VCS / Cadence Genus, GPDK045）`. PDF metadata `/Title = Lab 2 实验报告（第 12 组）`. HTML `report/lab2_report.html`: `<title>Lab 2 实验报告（第 12 组）</title>`, `<h1>基于 AI 的数字系统设计：Lab 2 实验报告</h1>`, `<div class="meta">第 12 组（Team 12） · 日期 2026-12-16 · …</div>`. Zip name `Lab2_Report_team12.zip` (§4.1 heading). |
| (h) | DSE tables: header on each page, no data row split across pages | **PASS** | `find_tables()` results below. Each row's name cell and its numeric cells (through the last `Pareto` cell, incl. the `★`) share the same y band and the same page/table bbox. |

### 3(h) detail — `find_tables()` per page

| Page | Table bbox (pt) | Header + data rows | Rows (name → last cell) |
|---|---|---|---|
| 2 | (40.2, 386.4)–(555.5, 673.9) | 5 rows × 5 cols = header + **4** | `1 … 39→40`, `2 … 40→47`, `3 … 47→48`, `4 … 48→56` — all complete on p2 |
| 4 | (40.2, 123.5)–(555.5, 724.1) | 12 rows × 10 cols = header + **11** | `pipe-combo … ★`, `pipe-earlyld … (blank)`, `pipe-bid`, `pipe-nohaz`, `pipe-alusub … ★`, `pipe-fwd`, `iter-mul32`, `iter-mul16 … ★`, `pipe-nofwd`, `iter-mul8 … ★`, `iter-mul4 … ★` (y 161–720, all on p4) |
| 5 | (40.2, 45.5)–(555.6, 245.5) | 4 rows × 10 cols = **header repeated** + **3** | `serial … 58.13%`, `iter-mul2 … 71.68% ★`, `iter-mul1 … 147.39% ★` (y 83–240) |
| 8 | (40.2, 472.3)–(555.5, 778.9) | 4 rows × 13 cols = header + **3** | `P_OC3_TK9 … -91.23% ★` (y 522–587), `P_OC3_TK5 … -87.72% ★` (y 596–701), `P_OC3_TK3 … -84.21% ★` (y 709–774, description tail `9 乘法器/拍； / ceil(9/3)=3 个 / 抽头步骤` ends at y 773.8 — fully inside p8) |
| 9 | (40.2, 45.5)–(555.5, 758.6) | 7 rows × 13 cols = **header repeated** + **6** | `P_OC3_TK2_OVL … -82.28% ★`, `P_OC3_TK2 … -77.19% ★`, `P_OC3 … -63.16% ★`, `P_OC2_TK2 … -59.65%` (no star), `P_OC2 … -31.58% ★`, **`P_OC1 … 0.00% / 0.00% ★`** (y 649.4–754.3 — last row, intact, `14,198.3 / 3896 / 2.467 / MET / 1710 / 1710 / 1710 / 1710.0`) |

- lab2_1 table totals **14** configs (11 + 3) = matches §2.5 text `共完成 14 个配置的综合`; lab2_2 table totals **9** configs (3 + 6) = matches §3.5 text `共综合 9 个配置`.
- No row's name is on one page while its numbers/`★` are on the next; the only page-crossing element is the repeated header row.
- Stars in the tables match the prose: lab2_1 front = pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1 (7 ★); lab2_2 front = P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1 (8 ★, P_OC2_TK2 unstarred).
- All cells render inside their borders (high-dpi crops of p4 pipe-combo row, p8 rows and p9 P_OC3_TK2_OVL row checked: no cell-text clipping or overflow).

---

## 4. Layout sanity — **PASS (with 1 MINOR on the trailing page)**

Content extents per page (min/max y of all text blocks + image rects; page height 841.92 pt):

| Page | Content top | Content bottom | Blank below | % of page blank below | min x | max x | gap to right edge |
|---|---|---|---|---|---|---|---|
| 1 | 51.1 | 761.0 | 80.9 | 9.6 % | 39.8 | 555.7 | 39.2 |
| 2 | 45.9 | 763.2 | 78.7 | 9.3 % | 39.8 | 555.7 | 39.2 |
| 3 | 46.0 | 734.0 | 107.9 | 12.8 % | 39.8 | 555.8 | 39.2 |
| 4 | 46.0 | 720.0 | 121.9 | 14.5 % | 39.8 | 555.7 | 39.2 |
| 5 | 49.4 | 731.7 | 110.2 | 13.1 % | 39.8 | 555.7 | 39.2 |
| 6 | 60.9 | 780.5 | 61.4 | 7.3 % | 39.8 | 555.7 | 39.2 |
| 7 | 45.0 | 588.8 | 253.1 | 30.1 % | 41.6 | 553.9 | 41.1 |
| 8 | 45.0 | 773.8 | 68.1 | 8.1 % | 39.8 | 555.7 | 39.2 |
| 9 | 49.4 | 754.3 | 87.6 | 10.4 % | 44.2 | 551.2 | 43.8 |
| 10 | 45.0 | 590.7 | 251.2 | 29.8 % | 39.8 | 555.7 | 39.2 |
| 11 | 60.9 | 782.0 | 59.9 | 7.1 % | 39.8 | 555.5 | 39.5 |
| 12 | 45.9 | 139.3 | **702.6** | **83.4 %** | 39.8 | 555.7 | 39.2 |

| Check | Result | Evidence |
|---|---|---|
| No giant blank area (> half page) other than figure pages | **MINOR exception on p12 only** | p7 (30.1 % blank, two full-width waveforms) and p10 (29.8 % blank, figure at top + §3.5 closing text; §4 starts on a fresh page) are under the 50 % threshold. p12 has 83.4 % blank: only 2 bullets + footer line (`给定文件哈希…`, `版本管理…`, `报告由 report/build_report.py … 标注。`). It is the last page and p11 is already full to y = 782.0, so this is a trailing-page spill, not a mid-document gap. |
| Headings not orphaned at page bottom | PASS | Every heading has body content below it on the same page: p1 §1 (y 134), §2 (428), §2.1 (461), §2.2 (640 → bullets to 761); p2 §2.3 (277 → text + table to 764); p3 §2.4 (46, page top); p4 §2.5 (46, page top); p6 §3 (60.9), §3.1 (93), §3.2 (311 → 5 bullets to 535), §3.3 (548 → to 699), §3.4 (712 → 2 lines to 780.5); p8 §3.5 (395.5 → text + table to 774); p11 §4 (60.9), §4.1 (93 → 7 bullets to 347), §4.2 (360 → code block + note to 663), §4.3 (678 → 2 bullets to 782). |
| No text clipped off right margin | PASS | Max text/image x1 across the whole document = **555.8 pt** vs page width 594.96 pt → 39.2 pt (≈13.8 mm) clear. Left edge min x0 = 39.8 pt. No block/image extends outside the page (bbox check: 0 out-of-page blocks). |
| Wide tables fit page width | PASS | Table bboxes: p2 40.2–555.5, p4 40.2–555.5, p5 40.2–555.6, p8 40.2–555.5, p9 40.2–555.5 — all inside the 39.8–555.7 content box, no horizontal overflow. |
| No widow/orphan single-line paragraph tails at page tops | PASS | p2 top continues the §2.2 bullet list from p1 (normal flow); p3/p4/p6/p11 start with headings; p5/p9 start with repeated table headers; p12 starts with a new bullet. No paragraph leaves a 1-line tail on a new page. |
| Images inside margins, not overlapping text | PASS | Figure rects are within x 52.5–543.0 / y 45.0–555.7; the two stacked figures on p7 do not overlap (bottom of 图 3-1 caption y 349.6 < top of next image 357.7; caption of 图 3-2 ends 588.8). Caption gaps 7.0–7.8 pt. |
| No overlapping text/objects | PASS except 图 2-2 (see MINOR-1) | No text-on-text overlap in body text or tables; the only collision is inside the raster figure on p5. |

---

## 5. Section headings in order — **PASS**

Extracted from spans with size ≥ 11.5 pt (all `MicrosoftYaHei-Bold`), in reading order; identical to the HTML `h1/h2/h3` sequence.

| # | Level | Heading (exact text) | Page | y (pt) |
|---|---|---|---|---|
| 1 | H1 (title, 19 pt) | 基于 AI 的数字系统设计：Lab 2 实验报告 | 1 | 51.1 |
| 2 | H2 (14 pt) | 1. 概述与 AI 协作方式 | 1 | 134.4 |
| 3 | H2 | 2. lab2_1：Alpha 子集 5 级流水 CPU | 1 | 428.4 |
| 4 | H3 (11.8 pt) | 2.1 指令集与编码 | 1 | 460.8 |
| 5 | H3 | 2.2 微架构（基线 pipe-fwd） | 1 | 640.0 |
| 6 | H3 | 2.3 AI 生成与修改过程（迭代记录） | 2 | 277.0 |
| 7 | H3 | 2.4 全量测试结果 | 3 | 46.0 |
| 8 | H3 | 2.5 设计空间探索（面积 vs 平均 CPI） | 4 | 46.0 |
| 9 | H2 | 3. lab2_2：参数化二维卷积加速核 | 6 | 60.9 |
| 10 | H3 | 3.1 计算规则与接口时序 | 6 | 93.3 |
| 11 | H3 | 3.2 架构 | 6 | 311.5 |
| 12 | H3 | 3.3 AI 生成与验证 | 6 | 548.5 |
| 13 | H3 | 3.4 全量功能测试结果与波形 | 6 | 712.0 |
| 14 | H3 | 3.5 设计空间探索（面积 vs 平均周期数） | 8 | 395.5 |
| 15 | H2 | 4. 交付物、验证与复现 | 11 | 60.9 |
| 16 | H3 | 4.1 提交包内容（Lab2_Report_team12.zip） | 11 | 93.3 |
| 17 | H3 | 4.2 复现命令（XLAB 节点） | 11 | 360.3 |
| 18 | H3 | 4.3 验证汇总 | 11 | 678.3 |

Sections 1, 2 (2.1–2.5), 3 (3.1–3.5), 4 (4.1–4.3): **all present, correctly numbered, in order, no duplicates, no gaps.** Level hierarchy is consistent (H2 14 pt, H3 11.8 pt, H1 19 pt). The PDF has no outline/bookmark tree (`get_toc() == []`) and no page-number labels — see NOTE-1.

---

## Issues

| ID | Severity | Page | Finding | Exact quote / evidence | Suggested action (optional) |
|---|---|---|---|---|---|
| MINOR-1 | MINOR | 5 (图 2-2) | Three data labels are printed on top of each other in the lab2_1 Pareto figure and are illegible. | In the embedded figure (`fig_lab21_pareto.png`, xref 18): the labels for `pipe-bid`, `pipe-nohaz`, `pipe-fwd` overprint at ≈ CPI 3.06–3.16 / area 150,400–150,500 pt²; the cluster renders as garbled glyphs between the readable `pipe-earlyld` label above and the markers. Cause: `report/build_report.py:162` annotates every point with a fixed `xytext=(6, 5)` offset, and those three configs differ by only 0.085 CPI / 50 µm². Data itself is unaffected and is given in the §2.5 table (`pipe-fwd … 150,491.3 … 3.160133`). | If the figure is regenerated: nudge the three labels (e.g. per-point offsets or a small legend/callout). Not required for correctness. |
| MINOR-2 | MINOR | 12 | Last page is 83.4 % blank: only two bullets and the footer line remain after §4.3 (p11 already ends at y = 782.0). | p12 content ends at y = 139.3 pt (702.6 pt blank below). Text: `给定文件哈希：22 个给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）在工作区与节点均与原始包 SHA-256 一致；golden_result 文件数 280、test_progs 112 个文件未变。` / `版本管理：本地 git 仓库 + GitHub 远端（ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2），关键里程碑提交记录可回滚。` / footer `报告由 report/build_report.py 依据 results/ 下实测数据自动生成（2026-12-16）。全部数值来自各配置实际仿真/综合产物；未完成项以“—”标注。` This is a trailing-page spill (critically > half-page blank on 1 of 12 pages, no figure on it). | Optional: tighten §4.1/§4.2 spacing (e.g. code-block line-height or the `注意` callout margin) to pull ~110 pt onto p11, or accept as a normal final page. |
| NOTE-1 | NOTE | all | No page numbers / running footer, and no PDF outline (bookmarks). | `page.get_label()` = `''` for all 12 pages; `doc.get_toc() == []`; no footer text block on any page (content bottom is body text). | Optional for a 12-page course report; a `第 n / 12 页` footer or PDF outline would help navigation. |
| NOTE-2 | NOTE | 12 (footer) | The footer boilerplate `未完成项以“—”标注` is generic; with the PENDING list empty (§4.1 `本次为 0 项`) no `—` placeholder actually occurs in the document. | `—` (U+2014) appears exactly once in the whole PDF: `…未完成项以“—”标注。`; no table cell or bullet contains `—`. Not a contradiction, just unused boilerplate. | Optionally add “（本次无未完成项）” or leave as-is. |
| NOTE-3 | NOTE | 7, 8, 10 | Figures 3-2 and 3-3 show **lab2_1** waveforms but are numbered 3-x and placed inside §3.4 (lab2_2 results), between the lab2_2 C03 waveform (图 3-1) and the lab2_2 DSE section (§3.5 / 图 3-4). | Captions are explicit, so the reader is not misled: `图 3-2 lab2_1 波形（05-loop，cycles 21–60）…`, `图 3-3 lab2_1 波形（12-copy，cycles 47–56）…`. This matches the expected figure inventory for this audit (3-1 C03 wave, 3-2 branch wave, 3-3 mem wave, 3-4 lab2_2 pareto). | Optional: a one-line lead-in sentence in §3.4 saying the next two waveforms are lab2_1 supplementary evidence; otherwise leave as-is. |
| NOTE-4 | NOTE | 1, 3, 6, 10 | CJK justification inserts visible spacing between inline code/bold runs and following full-width punctuation (cosmetic typography). | Examples: `r31 恒读 0 。` (p1), `（JSR/JMP/RET）` fine but `lab2_2 ：VCS 10/10 且帧周期与 Xcelium 一致` (p3), `帕累托前沿是 P_OC3_TK9 、P_OC3_TK5 、P_OC3_TK3 、P_OC3_TK2_OVL …` (p10, bold run + `、`), `图 3-1 …（out_data 保持 0x34E=846 …` fine. Purely visual; text extraction is unaffected (no spurious characters stored — the gaps are positioning only). | No action needed. |

No BLOCKER or MAJOR issues found.

---

## False positives examined and cleared

- `1.68` → only inside `71.68%` (p5, iter-mul2 `CPI Δ`), a legitimate derived value (5.425227 / 3.160133 − 1 = 71.68 %).
- `pending` (lower case) → `imem_fill_pending/tag/line` (p2, RTL signal name).
- `第 2 组` (p9) → `OUT_C=3 分 2 组（第 2 组 1 通道，掩码）`, not a team label.
- `team12` (p11) → zip file name `Lab2_Report_team12.zip`, expected.
- `"<cfg>" / "<run>"` → intended path placeholders in §4.1/§4.2.
- `**` → absent; all emphasis is real font styling (`MicrosoftYaHei-Bold` spans).

---

## Method / reproducibility

1. `hashlib.sha256` + `os.path.getsize` on `report/Lab2_Report_team12.pdf` → hash and 1,569,913 bytes match the target.
2. `fitz.open(...)`: `page_count`, `page.rect`, `page.rotation`, `metadata`, `get_toc()`, `page.get_fonts(full=True)` + `doc.extract_font(xref)` (embedded byte counts), `page.get_images(full=True)` + `doc.extract_image(xref)` + `page.get_image_rects(xref)`, `doc.embfile_names()`, `page.annots()`, `page.get_links()`.
3. Text: `page.get_text("text")` per page (concatenated for the stale scan) and `page.get_text("dict")` for span-level font/size/colour/bbox analysis; blocks sorted by (y, x) for the layout table.
4. Glyph integrity: `page.get_texttrace()` → per-character glyph id; counted `gid == 0` (excluding spaces) → 0 hits.
5. Tables: `page.find_tables()` on pages 2, 4, 5, 8, 9 → bbox, row/col counts, extracted cells (used for header-on-each-page and per-row page containment).
6. Images: extracted PNGs compared with `report/assets/*.png` by size + RGB mean-absolute-error (all 0.0000); figures inspected visually at full resolution.
7. Visual layout: `page.get_pixmap(dpi=80)` for all 12 pages plus high-dpi crops (`clip=...`) of the p4 pipe-combo row, p8 rows, p9 `P_OC3_TK2_OVL` row and the p10 math line, viewed in the temp directory only.
8. Everything written to `%TEMP%\v3pdf`; nothing in the repo touched except this file.
