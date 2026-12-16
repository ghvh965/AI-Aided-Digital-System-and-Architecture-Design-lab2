# PDF Verification — `report/Lab2_Report_team12.pdf` (+ source `report/lab2_report.html`)

- Date: 2026-12-16
- Target: `report/Lab2_Report_team12.pdf` (1,559,561 bytes = 1.56 MB, PDF 1.4, not encrypted)
- Source: `report/lab2_report.html` (24,198 chars, 0 external CSS/JS, 6 relative `<img src="assets/...">`)
- Tools: local Python 3.14.4 + **PyMuPDF 1.27.2.3** (`fitz`) for page count / text extraction / image xref + placement / in-memory page render; `numpy 2.4.6` for pixel comparison against `report/assets/*.png`; regex/HTML parsing (stdlib) for HTML↔PDF text diff. `pypdf` not installed (not needed); `pdftoppm` / `magick` / `gswin64c` absent locally — page rendering done via PyMuPDF `get_pixmap()` in memory (temp PNGs for visual spot check were written to `%TEMP%` and deleted; nothing in the repo was modified).

## 1. Structure & sizing

| Check | Expected | Measured | Result |
|---|---|---|---|
| Page count | 8–30 | **12** (A4 595×842 pt) | PASS |
| File size | ~1.5 MB | **1,559,561 B (1.56 MB)** | PASS |
| Encrypted / password | no | `is_encrypted=False`, `needs_pass=0` | PASS |
| Metadata title | may be empty (ok) | `title='Lab2 Report'`, `creator=HeadlessChrome/159 Edg`, `producer=Skia/PDF m159`, `creationDate=2026-12-16 13:30:39 UTC` | PASS (info) |
| Fonts embedded | CJK present | `MicrosoftYaHei` + `-Bold`, `Consolas` + `-Bold`, `CambriaMath`, `NSimSun` — all Type0 / Identity-H / TTF subsets | PASS |
| Encrypted garbage / replacement chars | none | 0 × U+FFFD, 0 × □; 4,244 CJK chars extracted | PASS |

## 2. Embedded images (6/6, lossless, pixel-identical to assets)

All PDF image streams are `/FlateDecode` `/ICCBased` 8-bpc. Extracted pixmaps compared to `report/assets/*.png` (alpha-flattened grayscale): **binarized mismatch 0.00 %, gray MAE 0.00** for every pair → exact pixel match.

| Page | xref | Dims | Matched asset | Placement rect (pt) | Caption below (gap) |
|---|---|---|---|---|---|
| 3 | 11 | 1350×840 | `fig_lab21_cpi_cases.png` | (78.7, 202.5)–(516.7, 475.5) | 图 2-1 (7.7 pt) |
| 5 | 18 | 1230×780 | `fig_lab21_pareto.png` | (96.7, 45.0)–(498.7, 300.0) | 图 2-2 (7.7 pt) |
| 7 | 23 | 2550×1410 | `lab22_wave_C03.png` | (52.5, 45.0)–(543.0, 315.7) | 图 3-1 (7.7 pt) |
| 7 | 24 | 2400×999 | `wave_lab21_branch.png` | (60.7, 357.7)–(534.7, 555.7) | 图 3-2 (7.0 pt) |
| 8 | 27 | 2400×1468 | `wave_lab21_mem.png` | (60.7, 45.0)–(534.7, 335.2) | 图 3-3 (7.7 pt) |
| 10 | 32 | 1230×780 | `fig_lab22_pareto.png` | (96.7, 171.0)–(498.7, 426.0) | 图 3-2 ⚠ dup (7.7 pt) |

Totals: **6 embedded image xrefs / 6 placements**, all 3 DSE figures (2-1, 2-2, lab2_2 Pareto) and all 3 waveform figures (3-1, 3-2, 3-3) present, centred inside page margins, no image/text overlap, caption sits 7–8 pt below its image on the same page. Note: the two Pareto assets are 96.3 % pixel-identical (same axes/layout, different tick labels); the restricted-region comparison (only pixels where the two assets differ: 32,132 px) cleanly resolves p5→`fig_lab21_pareto` (0 mismatches) and p10→`fig_lab22_pareto` (0 mismatches), so page 10 is genuinely the lab2_2 figure.

## 3. Required phrases & values (extraction, whitespace-insensitive)

| Phrase | Found | Page |
|---|---|---|
| `第 12 组` | PASS | 1 |
| `56/56` | PASS | 2 (also 3, 11) |
| `3.160133088` | PASS | 2, 3, 11 |
| `10/10` | PASS | 3 (also 6, 8, 11) |
| `1710` | PASS | 3 (also 6, 10) |
| `150491` (area) | PASS as `150,491.3` (thousands separator) | 4 |
| `14198` (area) | PASS as `14,198.3` (thousands separator) | 10 |
| `pipe-combo` | PASS | 4, 5 |
| `P_OC3_TK2_OVL` | PASS | 9, 10 |
| `帕累托` | PASS | 1, 5, 10 |
| `AI` | PASS | 1 |
| `迭代` | PASS | 1, 2, 6 |
| `1. 概述与 AI 协作方式` | PASS | 1 |
| `2. lab2_1：Alpha 子集 5 级流水 CPU` | PASS | 1 |
| `3. lab2_2：参数化二维卷积加速核` | PASS | 6 |
| `4. 交付物、验证与复现` | PASS | 11 |

Chinese text is cleanly extractable (no mojibake, no tofu); 4,244 CJK chars, 15,029 total chars in PDF text.

## 4. Placeholder / template-residue scan (extracted text)

| Pattern | Result |
|---|---|
| `teamXX`, `Team XX` | absent — PASS |
| `待补`, `TBD`, `TODO`, `FIXME`, `PLACEHOLDER`, `XXX` | absent — PASS |
| `None`, `nan`, `NaN` | absent — PASS |
| `{` / `}` | 1 each, only `lab2_1/verilog/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v` (shell brace expansion in §4.2 reproduce command) — legitimate, PASS |
| `{{` / `}}` | absent — PASS |
| `—` (em-dash) | 1 total, only in page-12 footnote legend "未完成项以“—”标注"; **0 occurrences in any DSE table cell** — PASS. (HTML tables: 0 cells containing `—`/`--`/empty except 8 intentionally blank Pareto cells: 7 in lab2_1 table, 1 in lab2_2 table.) |
| `--` | 2, only `--name pipe-fwd` / `--name P_OC1` CLI args in §4.2 — legitimate |

## 5. PDF text vs source HTML

| Check | Result |
|---|---|
| Normalized text length (whitespace stripped) | HTML 13,091 == PDF 13,091 — **exact match** |
| CJK char count | HTML 4,244 == PDF 4,244 |
| CJK bigram set | 2,593 == 2,593; 0 missing in PDF, 0 extra in PDF |
| Unique numeric tokens (≥2 digits, incl. %) | 255 in HTML; **0 missing in PDF**; 0 PDF-only tokens |
| Heading list (h1 + 4×h2 + 14×h3 = 19) | all 19 found in PDF, strictly monotonic positions (p1→p11) — no section dropped at a page break |
| Caption `图 3-2` | appears **2×** in HTML and **2×** in PDF (p7 lab2_1 waveform + p10 lab2_2 Pareto) — source-level duplicate, see Finding F1 |

Random spot-check (20 values, all in both HTML and PDF): `148,249.8` (p4), `2.824732` (p4/5), `19.361` (p4), `4.996970` (p4), `7.817825` (p4), `95,090.1` (p9), `33,151.4` (p9), `0.521` (p9), `14,198.3` (p10), `690.0` (p9), `1170.0` (p9), `303.0` (p9), `150,491.3` (p4), `141,910.8` (p4/5), `569.7%` (p9), `-22.3%` (p10), `3.160133088` (p2/3/11), `169,659` (p2), `40115` (p3), `ρ=+0.997` (p3), `2220` (p3/6), `1710.0` (p10) — all PASS.
Table integrity: DSE table 1 = 14 config rows (matches "共完成 14 个配置"), DSE table 2 = 9 config rows (matches "共综合 9 个配置"), 7 + 1 Pareto stars match the stated frontier lists.

## 6. Rendering / visual check (PyMuPDF in-memory raster, 72 dpi; visual read of p1, p4, p7, p10, p12 at 100 dpi)

- All 12 pages non-blank: ink (<245) ratio 2.1 %–18.7 %, dark-pixel ratio 0.7 %–9.4 %; every page has ink range min 17–26 / max 255.
- No text block exceeds page bounds (max text bottom 780.6 / 841.9 pt, x-range 39.8–555.8 / 595.0 pt); no image–text overlap; nothing clipped.
- Visual confirmation: Chinese renders crisply in Microsoft YaHei (no tofu/missing glyphs); §1–§2.2 prose, page-4 14-row DSE table, page-7 two waveforms with captions, page-10 Pareto figure + conclusion text, page-12 tail all render correctly.

## 7. Findings (non-blocking; report NOT modified)

| ID | Severity | Finding | Evidence | Suggested fix |
|---|---|---|---|---|
| F1 | **Minor (content labeling)** | Duplicate figure number **图 3-2** used twice: p7 "图 3-2 lab2_1 波形（05-loop…）" and p10 "图 3-2 lab2_2 面积–平均周期散点与帕累托前沿（★）". Originates in source, not in PDF conversion. | `report/build_report.py` L362 (`wave_lab21_branch.png` → "图 3-2 …") and L371 (`fig_lab22_pareto.png` → "图 3-2 …"); HTML has 2 occurrences, PDF has 2. No in-text references to "图 3-2" exist, so renaming is self-contained. | Change L371 caption to **"图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★）"**, then re-run `build_report.py` / `finalize.py` and re-export HTML+PDF. (Section 3 figure order then is 3-1, 3-2, 3-3, 3-4.) |
| F2 | Cosmetic | DSE table 2 (lab2_2) row `P_OC2` splits across the page 9→10 break: its last description line "组（第 2 组 1 通道，掩码）" lands at top of page 10 as an orphan fragment, and the table header is not repeated on p10. | p9 ends `OUT_C=3 分 2`; p10 starts `组（第 2 组 1 通 道，掩码）`; HTML cell text is complete. All values of that row (25,149.5 / 7995 / 0.005 / 690 …) are on p9. | Optional: add `tr { page-break-inside: avoid; }` (or `.cfg-table tr { break-inside: avoid; }`) to the print CSS in `build_report.py`, and `thead { display: table-header-group; }` so the table header repeats. Content is not lost. |
| F3 | Cosmetic | Page fill imbalance: p5 text ends at y≈473/842 pt (figure 2-2 + conclusion only), p12 holds just 3 lines (2 bullets + footnote) on an otherwise empty page. | Block bboxes from `get_text("blocks")`. | Optional only; no action needed. Page count 12 remains within the 8–30 target. |
| F4 | Info | Footnotes says "未完成项以“—”标注" but no item in the document is marked "—" (all 23 DSE configs completed, all Pareto cells either ★ or intentionally blank). | `—` occurrence count = 1 (footnote only). | No action needed; legend is simply unused. |

## Verdict

**PASS (with 1 minor content-labeling defect F1 + 2 cosmetic notes)**

- Page count 12 (in range), size 1.56 MB (in range), 6/6 figures embedded losslessly and pixel-identical to source assets, captions adjacent to their figures.
- All required phrases/values extractable (`150491`/`14198` appear comma-formatted as `150,491.3` / `14,198.3`), Chinese extraction clean (4,244 CJK chars, 0 replacement glyphs), section headings 1–4 + all 19 headings present in order.
- PDF text is **byte-for-byte equivalent (normalized) to the HTML source**: 13,091 == 13,091 chars, 0 missing/extra CJK bigrams, 0 of 255 numeric tokens missing — no section or table cell was lost to page breaks.
- No template placeholders (`teamXX`/`Team XX`/`待补`/`TBD`/`{{ }}`/`None`/`nan`); braces only in a legitimate shell brace-expansion; `—` only in the page-12 footnote, never in DSE tables.
- All 12 pages render non-blank with embedded Microsoft YaHei (regular+bold); visual reads of p1/p4/p7/p10/p12 confirmed legible Chinese, correct tables and figures.
- **Needed fix (recommended, not blocking):** F1 — change the page-10 caption at `report/build_report.py` L371 from "图 3-2" to "图 3-4" and re-export the HTML/PDF so figure numbers are unique. Optional cosmetic CSS tweak for F2 (avoid splitting table rows across pages / repeat table header).
