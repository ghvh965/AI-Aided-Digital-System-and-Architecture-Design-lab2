# HTML ↔ PDF Parity Verification (v3, final artifacts)

- Date: 2026-12-16
- Scope: read-only audit of `report/lab2_report.html` against `report/Lab2_Report_team12.pdf` (+ `report/assets/*`). No git commands, no modifications other than writing this file.
- Tools: local Python 3.14.4; PyMuPDF 1.27.2.3 (`fitz`) for PDF text/images; `lxml.html` + stdlib `html.parser` for HTML structure; Pillow 12.2.0 for image pixel comparison; `difflib` for character-level text diff.

## 0. Artifacts verified

| Artifact | Expected | Measured | Result |
|---|---|---|---|
| `report/lab2_report.html` | 36,532 B, sha256 `e217cd65…46b7` | 36,532 B, sha256 `e217cd65bd2db53454ce07ffba4ac6a207cc6bb9c8ddd92c96bf00f9d03846b7` | PASS |
| `report/Lab2_Report_team12.pdf` | 1,569,913 B, 12 pages, sha256 `4dd36978…df97` | 1,569,913 B, 12 pages, sha256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` | PASS |
| `report/assets/` | 6 required PNGs | `fig_lab21_cpi_cases.png`, `fig_lab21_pareto.png`, `fig_lab22_pareto.png`, `lab22_wave_C03.png`, `wave_lab21_branch.png`, `wave_lab21_mem.png` — exactly 6 files, all non-empty (76,108 / 78,078 / 86,697 / 299,269 / 171,223 / 276,063 B) | PASS |
| HTML encoding | UTF-8 | UTF-8, no BOM, CRLF line endings (148), `charset='utf-8'` | PASS (info) |

## Verdict

**PASS** — no BLOCKER, no MAJOR. HTML is well-formed, structurally complete, and has **exact character-level parity** with the PDF (normalized HTML text == normalized PDF text after removing the two expected repeated table-header rows). 2 MINOR conformance issues (one table lacks explicit `<thead>`/`<tbody>`; `<img>` elements lack `alt`), 5 informational notes. None affects content, rendering, or the PDF.

---

## 1. HTML well-formedness & structure

| Check | Expected | Measured | Result |
|---|---|---|---|
| DOCTYPE / `lang` | present | `<!DOCTYPE html><html lang='zh-CN'>` | PASS |
| Tag balance (stdlib `HTMLParser`, void elements excluded) | 0 errors | unclosed stack = `[]`, 0 unmatched/mismatched end tags | PASS |
| `<h1>` count | exactly 1 | 1: `基于 AI 的数字系统设计：Lab 2 实验报告` | PASS |
| `<h2>` / `<h3>` hierarchy | h1 → h2 → h3, no skips | 4 `<h2>` (ch. 1–4); 13 `<h3>`: 2.1–2.5, 3.1–3.5, 4.1–4.3; every `<h3>` is inside an `<h2>` section; no heading level skipped | PASS |
| Scripts / links / anchors | none needed | 0 `<script>`, 0 `<link>`, 0 `<a>`; CSS inline in one `<style>` | PASS |
| Leftover template braces `{...}` | none in data | 0 in body text; braces only in `<style>` CSS rules + one literal `{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}` in the §4.2 `<pre>` (legit shell brace expansion) | PASS |
| `None` / `nan` / `NaN` / `null` / `undefined` | 0 | 0 each | PASS |
| `—` placeholder | 0 in data | 1 occurrence total, only in footer note “未完成项以‘—’标注” (declares the convention); 0 in tables/captions | PASS |
| `[图缺失` / `图缺失` | 0 | 0 | PASS |
| `{{` / `}}` / `%s` / `placeholder` / `待定` / `FIXME` / `lorem` / `XXX` | 0 | 0 each | PASS |

### Tables (3 total)

| # | Section | `thead` / `tbody` | Rows (header + data) | Columns per row | Header cells | Result |
|---|---|---|---|---|---|---|
| 0 | §2.3 迭代记录 | **absent / absent** | 5 (1 + 4) | 5, 5, 5, 5, 5 — consistent | `<th>`×5 (`#`, 现象与定位证据, 根因, 修复, 通过数) as plain first `<tr>` | **MINOR-1** |
| 1 | §2.5 lab2_1 DSE | present / present | 15 (1 + 14) | 10 × 15 rows — consistent | **10 `<th>`**: 配置, 微架构说明, 面积 µm², 单元数, 最差裕量 ns, 时序, 平均 CPI, 面积 Δ, CPI Δ, Pareto | PASS |
| 2 | §3.5 lab2_2 DSE | present / present | 10 (1 + 9) | 13 × 10 rows — consistent | **13 `<th>`**: 配置, 说明, 面积 µm², 单元数, 最差裕量 ns, 时序, C09 f1, C10 f1, C10 f2, 平均周期, 面积 Δ, 周期 Δ, Pareto | PASS |

### Images & figures

- 6 `<img>` tags, all `src="assets/…"`; every target resolves to an existing non-empty file; all 6 required assets are referenced; assets dir has no extra files.
- 6 `<figure>` elements, each with exactly 1 `<img>` and 1 `<figcaption>`; no image referenced twice; no figure without caption.
- Caption numbering unique and sequential: **图 2-1, 图 2-2, 图 3-1, 图 3-2, 图 3-3, 图 3-4** (each string occurs exactly once in the HTML and once per its PDF page).

| Figure | `<img src>` | Style | Caption prefix |
|---|---|---|---|
| 1 | `assets/fig_lab21_cpi_cases.png` | `width:85%` | 图 2-1 |
| 2 | `assets/fig_lab21_pareto.png` | `width:78%` | 图 2-2 |
| 3 | `assets/lab22_wave_C03.png` | `width:95%` | 图 3-1 |
| 4 | `assets/wave_lab21_branch.png` | `width:92%` | 图 3-2 |
| 5 | `assets/wave_lab21_mem.png` | `width:92%` | 图 3-3 |
| 6 | `assets/fig_lab22_pareto.png` | `width:78%` | 图 3-4 |

---

## 2. Character-level parity (HTML visible text vs PyMuPDF text)

Method: extracted 370 block-level text runs from `<body>` (`h1/h2/h3/p/li/pre/td/th/figcaption/div.meta`, `<style>`/`<script>`/`<title>` excluded); extracted PDF text of all 12 pages. Both sides normalized with Unicode NFKC and **all whitespace removed** (strict). A second **loose** pass additionally removed all Unicode P* (punctuation) and S* (symbol) characters. Checked (a) per-block substring containment and (b) whole-document `SequenceMatcher` diff (order-sensitive).

| Metric | Value |
|---|---|
| HTML text blocks | 370 |
| Blocks not found in PDF text | **0 / 370** |
| PDF non-empty lines not found in HTML text | **0 / 692** |
| HTML normalized length (strict) | 13,857 chars |
| PDF normalized length (strict) | 13,949 chars |
| HTML content missing from PDF | **0 chars (0.000 %)** |
| PDF content missing from HTML | 0 chars of real content; **92 chars** are the 2 repeated table-header rows (0.660 % of the PDF stream) |
| SequenceMatcher ratio (strict) | 0.996691 |
| SequenceMatcher ratio (loose) | 0.996064 |
| Diff opcodes | 2 inserts (PDF-only, both table headers), **0 deletes, 0 replaces** |
| After removing the 2 repeated headers | HTML 13,857 chars **==** PDF 13,857 chars, **exact identity (`True`)** |
| Content mismatch ratio | **0.000000** |

PDF-only segments (expected, not defects — `thead` repetition, see §4):

1. offset 6286, 41 chars: `配置微架构说明面积μm2单元数最差裕量ns时序平均CPI面积ΔCPIΔPareto` — header of the §2.5 table repeated at top of page 5.
2. offset 10167, 51 chars: `配置说明面积μm2单元数最差裕量ns时序C09f1C10f1C10f2平均周期面积Δ周期ΔPareto` — header of the §3.5 table repeated at top of page 9.

Per-page containment (strict normalized page text vs normalized HTML text):

| Page | Normalized len | Whole page is substring of HTML | Page minus repeated header is substring of HTML |
|---|---|---|---|
| 1 | 1748 | yes | yes |
| 2 | 1907 | yes | yes |
| 3 | 1283 | yes | yes |
| 4 | 1348 | yes | no (page starts mid-document; first header occurrence) |
| 5 | 1135 | **no** (only because of repeated header) | yes |
| 6 | 1782 | yes | yes |
| 7 | 257 | yes | yes |
| 8 | 748 | yes | no (page starts mid-document; first header occurrence) |
| 9 | 675 | **no** (only because of repeated header) | yes |
| 10 | 933 | yes | yes |
| 11 | 1817 | yes | yes |
| 12 | 316 | yes | yes |

Hyphenation handling: strict normalization kept hyphens, so PDF line-break hyphenations such as `iter-\nmul8`, `P_OC3_TK2_OVL` splits, etc., already fold to the same string as HTML; the exact-identity result proves no unaccounted hyphenation or broken-word discrepancy exists. **0 mismatch examples to list** (limit was 20).

Additional parity evidence:

- PDF metadata `title` = `Lab 2 实验报告（第 12 组）` = HTML `<title>`.
- 6 embedded images (xref 11, 18, 23, 24, 27, 32 on pages 3, 5, 7, 7, 8, 10) are **pixel-identical** to the 6 files in `report/assets/` (Pillow diff bbox `None`), so the PDF was rendered from the current HTML/assets.
- All 6 fonts are embedded subsets (MicrosoftYaHei, -Bold, Consolas, -Bold, CambriaMath, NSimSun); no replacement glyphs seen in extraction.

---

## 3. `<title>`, meta, team, date

| Check | Measured | Result |
|---|---|---|
| `<title>` | `Lab 2 实验报告（第 12 组）` | PASS |
| `<meta>` | exactly one: `<meta charset='utf-8'>`; no author/description/viewport/generator meta | PASS (INFO-1) |
| Team display | `<div class="meta">第 12 组（Team 12） · 日期 2026-12-16 · 工具链：…</div>` at top of body; present on PDF page 1 | PASS |
| Date | `2026-12-16` in header meta line and again in footer note `自动生成（2026-12-16）`; PDF pages 1 and 12; PDF creationDate 2026-12-16 13:40:06 UTC | PASS |

---

## 4. CSS page-break rules & rendered header repetition (informational)

CSS in `<style>`:

- `thead { display: table-header-group; }` — header row repeats across page breaks.
- `tr { page-break-inside: avoid; break-inside: avoid; }` — rows are kept whole (legacy + modern property both present).
- Also `figure`, `pre` `page-break-inside:avoid`; `h2`, `h3` `page-break-after:avoid`; `.pb { page-break-before: always; }` (§3 and §4 start new pages); `@page { size: A4; margin: 16mm 14mm 16mm 14mm; }`.

Rendered PDF (12 pages, A4 594.96 × 841.92 pt):

| Table | Rows per page | Header repeated? | Row split across pages? |
|---|---|---|---|
| §2.3 迭代记录 (4 data rows, no `<thead>`) | p2: header + 4 rows (all) | Not needed — table fits on p2; header appears once | No |
| §2.5 lab2_1 (14 data rows, `<thead>`) | p4: header + 11 rows (`pipe-combo … iter-mul4`); p5: **header repeated** + 3 rows (`serial`, `iter-mul2`, `iter-mul1`) | Yes, exactly on the continuation page (p5 only) | No |
| §3.5 lab2_2 (9 data rows, `<thead>`) | p8: header + 3 rows (`P_OC3_TK9`, `P_OC3_TK5`, `P_OC3_TK3`); p9: **header repeated** + 6 rows (`P_OC3_TK2_OVL`, `P_OC3_TK2`, `P_OC3`, `P_OC2_TK2`, `P_OC2`, `P_OC1`) | Yes, exactly on the continuation page (p9 only) | No |

Headers are repeated only where a table actually continues; no header is repeated on a page where its table is absent, and no data row is split.

---

## 5. Figure dimensions / aspect in HTML vs rendered PDF

A4 content column = 594.96 − 2 × 39.7 pt = 515.6 pt (182 mm). Image widths in CSS are percentages of that column.

| Asset | CSS width | Native px (aspect W/H) | PDF page | Rendered bbox width | Rendered aspect | Inside page box | Caption on same page |
|---|---|---|---|---|---|---|---|
| `fig_lab21_cpi_cases.png` | 85 % | 1350×840 (1.6071) | 3 | 438.0 pt = 154.5 mm (85 %) | 1.609 | yes | 图 2-1 |
| `fig_lab21_pareto.png` | 78 % | 1230×780 (1.5769) | 5 | 402.0 pt = 141.8 mm (78 %) | 1.576 | yes | 图 2-2 |
| `lab22_wave_C03.png` | 95 % | 2550×1410 (1.8085) | 7 | 490.5 pt = 173.0 mm (95 %) | 1.812 | yes | 图 3-1 |
| `wave_lab21_branch.png` | 92 % | 2400×999 (2.4024) | 7 | 474.0 pt = 167.2 mm (92 %) | 2.394 | yes | 图 3-2 |
| `wave_lab21_mem.png` | 92 % | 2400×1468 (1.6349) | 8 | 474.0 pt = 167.2 mm (92 %) | 1.633 | yes | 图 3-3 |
| `fig_lab22_pareto.png` | 78 % | 1230×780 (1.5769) | 10 | 402.0 pt = 141.8 mm (78 %) | 1.577 | yes | 图 3-4 |

- Max image width 490.5 pt < 515.6 pt column → no overflow; aspect ratios preserved (delta ≤ 0.4 %, rounding); each figure and its caption sit on one page; each src referenced once; 0 missing captions.

---

## 6. Stale / placeholder string scan

Case-sensitive on raw HTML unless noted; case-insensitive check applied to `TODO/TBD/nan/xxx/placeholder/lorem/null/FIXME`.

| Pattern | Hits | Context / verdict |
|---|---|---|
| `teamXX` | 0 | clean |
| `待补` | 0 | clean |
| `自定义变体` | 0 | clean |
| `03-mult-add_short` | 0 | clean (legit `03-mult-add-parallel` exists, different string) |
| `TODO`, `TBD`, `FIXME` | 0 | clean |
| `None`, `nan`, `NaN`, `null`, `undefined` | 0 | clean |
| `{{`, `}}`, `%s`, `placeholder`, `待定`, `lorem`, `XXX` | 0 | clean |
| `[图缺失`, `图缺失` | 0 | clean |
| `1.68` | 1 | only as substring of valid data cell `71.68%` (iter-mul2 周期 Δ, §3.5 table; same value in PDF pages 8–9). No standalone `1.68`. Not stale. |
| `PENDING` | 1 | prose in §4.1: “并内置缺失项（PENDING）清单，本次为 0 项” — description of MANIFEST key naming, not a placeholder. |
| `{...}` | 3 CSS-only + 1 body | body hit is `{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}` inside §4.2 `<pre>` (shell brace expansion, intentional; rendered identically in PDF p11). No data/template braces. |
| `—` | 1 | footer note only: “未完成项以‘—’标注” (convention statement). 0 in tables/captions. |
| `第 12 组`, `Team 12`, `2026-12-16` | 2 / 1 / 2 | expected identifiers (title + header line; header line; header line + footer note). |

---

## Issues by severity

### BLOCKER
- None.

### MAJOR
- None.

### MINOR
1. **MINOR-1 — §2.3 iteration table has no explicit `<thead>`/`<tbody>`.** `report/lab2_report.html` lines 51–57: `<table>` contains 5 bare `<tr>` rows (row 1 is `<th>`×5, rows 2–5 are data), i.e. 1 of 3 tables does not meet “every `<table>` has thead+tbody”. Rendering impact in this build: none — the table fits entirely on PDF page 2 (header + rows 1–4, confirmed by text extraction), browsers auto-insert an implicit `<tbody>`, and zebra styling from `tr:nth-child(even)` still applies. Latent risk only: because the header row is not in a `<thead>`, the `thead { display: table-header-group; }` repeat rule cannot apply if this table ever grows beyond a page. Fix (not applied; read-only audit): wrap row 1 in `<thead>…</thead>` and rows 2–5 in `<tbody>…</tbody>`.
2. **MINOR-2 — all 6 `<img>` elements lack `alt` attributes** (only `src` and `style` present). No effect on structure, PDF or parity; accessibility / HTML conformance issue. Fix: add `alt` text matching each `figcaption`.

### INFORMATIONAL
1. **INFO-1** — Only one `<meta>` tag: `<meta charset='utf-8'>`. `<title>` is present and identical to the PDF metadata title. No author/description/generator meta; optional if metadata richness is desired.
2. **INFO-2** — Figure numbering: two lab2_1 waveforms are labelled 图 3-2 and 图 3-3 and sit under §3.4 (inside chapter 3, lab2_2). Numbering is unique and sequential, captions correctly say “lab2_1 波形”, and HTML/PDF agree, so this is placement style only, not a defect.
3. **INFO-3** — Apparent placeholder hits are all legitimate: `—` (footer note explaining the placeholder convention), `PENDING` (MANIFEST prose), `1.68` (substring of `71.68%`), `{pipeline,…}` (shell brace expansion in `<pre>`).
4. **INFO-4** — HTML uses CRLF line endings (148 breaks), no BOM, UTF-8; PDF is 12 pages A4, produced 2026-12-16 13:40:06 UTC by HeadlessChrome/159 / Skia PDF m159, all fonts embedded, 6 images pixel-identical to assets.
5. **INFO-5** — Earlier `results/verify/pdf_check.md` audits an older PDF build (1,559,561 B, lower fig 2-1 placement, duplicate “图 3-2” caption). The final artifact (1,569,913 B, sha256 `4dd36978…df97`) no longer has the duplicate caption and passes parity; that older note is stale relative to this build.

---

## Reproducibility notes

- HTML checks: stdlib `HTMLParser` tag-stack balance; `lxml.html` for headings/tables/figures/attributes; regex scans on raw bytes and on `body.itertext()`.
- PDF checks: `fitz.open(...).get_text()` per page, `get_image_info(xrefs=True)` for placement, `extract_image(xref)` + Pillow `ImageChops.difference(...).getbbox()` for pixel identity.
- Parity: 370 HTML block runs vs 12-page PDF text, NFKC + whitespace-stripped (strict) and whitespace+punctuation+symbol-stripped (loose); per-block substring test, per-line reverse test, and whole-string `difflib.SequenceMatcher` opcode diff; final exact string equality after deleting the 2 repeated `thead` rows at normalized offsets 6286 and 10167.
- Only this file (`results/verify/v3_htmlpdf.md`) was written; all other workspace files untouched; no `git` command executed.
