# Wave-4 Cross-Artifact Consistency Sweep (v4_crosscheck)

- Date: 2026-12-16 (local CST, UTC+8). Read-only sweep: the only file written is this report. No git write commands, no file modifications.
- Scope: (A) `report/lab2_report.html` + `report/Lab2_Report_team12.pdf`; (B) `submission/Lab2_Report_team12.zip` (incl. root `README.txt`, `MANIFEST.txt`, `manifest.json`); (C) workspace `lab2/`, `configs/`, `results/`; (D) `report/notes/*.md` and `configs/**/design_note.md`.
- Note on names: the PDF is `report/Lab2_Report_team12.pdf` (there is no `report/lab2_report.pdf`).

## Verdict

**PASS (ship-ready artifacts), with non-blocking documentation drift.**

- All three SHA-256 values match the required final hashes; HTML -> PDF -> manifest -> zip timestamps are strictly ordered and all on 2026-12-16.
- Every concrete path referenced by the report resolves inside the zip under the exact prefix, except two workspace-relative strings (`configs/lab2_2/P_OC3_TK*`, `configs/`).
- All key numbers in report vs README.txt vs workspace DSE outputs vs notes agree: 14 lab2_1 configs / 9 lab2_2 configs, pipe-combo 148,249.758 um^2 / 2.824731775 CPI / 12.356 ns / 32996 cells, Pareto sets (7 and 8), lab2_2 table, 56/56 & 10/10, 1710/1710/1710, 150 cycles, 303 cycles / 33,151.4 um^2.
- No High severity contradictions. 2 Medium items (both non-blocking: stale "synthesis not run" text inside the two `EVIDENCE_OPTIONAL/**/audit_variants.md` files shipped in the zip; final 22:00 artifacts are still uncommitted/unpushed in git). Several Low/Info items listed below.

## 0. Artifact hashes and build timestamps

| Artifact | Size (B) | SHA-256 | Expected | Result |
|---|---:|---|---|---|
| `report/lab2_report.html` | 41,473 | `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587` | `78ab15e5...f587` | MATCH (mtime 22:00:27) |
| `report/Lab2_Report_team12.pdf` | 1,985,546 | `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` | `7a8b05ff...d31d` | MATCH (mtime 22:00:29; PDF `/CreationDate` `D:20261216140028+00'00'` = 2026-12-16 22:00:28 CST, producer `Skia/PDF m159`, creator `report/build_report.py`, 12 pages) |
| `submission/Lab2_Report_team12.zip` | 4,150,124 | `09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5` | `09157351...04c5` | MATCH (mtime 22:00:47; 399 file entries, all dated 2026-12-16 22:00) |

Additional consistency checks (all PASS):
- Zip `Lab2_Report_team12/Lab2_Report_team12.pdf` == `report/Lab2_Report_team12.pdf` (same sha) == `submission/Lab2_Report_team12/Lab2_Report_team12.pdf`.
- Extracted `submission/Lab2_Report_team12/` == zip contents: 399/399 entries byte-identical (0 missing, 0 diff).
- Zip `manifest.json`: `generated_utc` = `2026-12-16T14:00:47Z` (= 22:00:47 CST, after PDF build 22:00:28), `pending: []`, `totals` `{payload_files: 397, payload_bytes: 9,976,984, pending_items: 0}`; all 397 entries exist in zip with matching size and SHA-256 (0 mismatches); zip has exactly 2 non-listed entries (`MANIFEST.txt`, `manifest.json`, declared excluded in `policy.manifests_excluded_from_self_hash`). `MANIFEST.txt` lists the same 397 paths + header line.
- Zip root `README.txt` is a payload entry in `manifest.json` (size 3307, sha `d79775ad...`).
- PDF text (PyMuPDF) contains all 14 lab2_1 and 9 lab2_2 config names, all 6 figure captions (Fig 2-1..3-4), and key claims "0.997", "2220", "共 270 组对比", "共 330 组", "22 个非文档给定文件", "14 个给定文件", "6 PASS-with-tests + 3 PASS-with-notes", and every DSE table value spot-checked.
- Report HTML `<img src="assets/...">` (6 refs) all exist in `report/assets/` and are byte-identical to `EVIDENCE_OPTIONAL/report_assets/*` in the zip (6/6).
- Workspace data vs report tables: all 14 lab2_1 and 9 lab2_2 `results/lab2_*/dse_*/summary.json` values match the report rounding (areas, cells, slacks, MET, mean CPI / frame cycles); Pareto sets 7 and 8 match.
- Workspace RTL vs zip snapshots: `configs/lab2_1/{pipe-fwd,pipe-combo,pipe-alusub,pipe-earlyld}/*.v` == zip `lab2_1/configs/<cfg>/rtl/*.v` (9/9 each); `lab2/lab2_1/verilog/*.v` == `results/lab2_1/rtl_pipe-fwd/*.v` (9/9); `lab2/lab2_2/src/conv_accel.v` == `results/lab2_2/rtl_P_OC1/conv_accel.v` (`760e008e...`).
- Zip per-config layout: 14 lab2_1 configs x (9 `rtl/*.v` + 7 files = 16 each, 224 files); 9 lab2_2 configs x 8 files (72 files). `lab2_1/rtl` = 8 files (6 modules + `dse_rtl.f` + `GIVEN_SUPPORT_NOTES.txt`); `lab2_2/rtl` = 3 files.

## 1. Report path strings vs zip layout (zip root prefix `Lab2_Report_team12/`)

| # | Path as written in report (HTML line / section) | Resolves in zip under exact prefix? | Note |
|---|---|---|---|
| 1 | `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs` (L64, §2.3) | YES (dir; contains `README.txt`, `cases.csv`, `summary.json`) | 56/56, mean CPI 3.160133088038037, identical to xrun |
| 2 | `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md` (L64, §2.3) | YES (file) | 9 variants x 30 programs = 270 comparisons, 0 mismatches (matches "共 270 组对比") |
| 3 | `lab2_1/configs/pipe-fwd/sim_cases.csv` (L68, §2.4) | YES (file) | |
| 4 | `EVIDENCE_OPTIONAL/lab2_1/` (L68, §2.4) | YES (dir, 68 files) | |
| 5 | `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (L71, §2.4) | YES (file) | verdict counts 6 PASS-with-tests / 3 PASS-with-notes / 0 SUSPECT match; see §3 stale-text finding |
| 6 | `configs/lab2_2/P_OC3_TK*` (L94, §3.2) | **NO** | Zip has `lab2_2/configs/P_OC3_TK{2,3,5,9}` (+ `P_OC3_TK2_OVL`, `P_OC2_TK2`); string resolves in workspace (`configs/lab2_2/...`) but not inside zip. LOW |
| 7 | `lab2_1/configs/<cfg>/` (L125, §4.1) | YES for all 14 concrete `<cfg>` | 14/14 present, 16 files each |
| 8 | `lab2_2/configs/<cfg>/` (L126, §4.1) | YES for all 9 concrete `<cfg>` | 9/9 present, 8 files each |
| 9 | `EVIDENCE_OPTIONAL/` (L127 §4.1; L154 §4.3) | YES (dir, 88 files) | |
| 10 | `lab2_1/configs/<cfg>/rtl/` (L141, §4.2) | YES for all 14 concrete `<cfg>` (9 `.v` each) | |
| 11 | `lab2_2/configs/<cfg>/conv_accel.v` (L148, §4.2) | YES for all 9 concrete `<cfg>` | |
| 12 | `configs/` ("归档在 configs/ 下", L154, §4.3) | **NO** top-level `configs/` in zip | Zip layout is `lab2_1/configs/` + `lab2_2/configs/`; workspace has `configs/`. LOW |

Other report path-like strings are workspace-only and expected: `assets/*.png` (6, exist in `report/assets/`), `~/ai-design-2026/lab2/lab2_{1,2}` (node paths), `build/sim/xrun/$RUN/summary.json`, `build/xrun/sim.log` (node work dirs). Report does not cite `results/...` paths.

## 2. Zip root `README.txt` vs report §4.1/§4.2/§4.3 vs actual zip layout

| Item | README.txt (line) | Report | Zip actual | Verdict |
|---|---|---|---|---|
| PDF pages/lang | "12 pages, Chinese" (L11) | - | PDF 12 pages, zh-CN | MATCH |
| lab2_1/rtl contents | "6 submitted student modules ... plus dse_rtl.f and GIVEN_SUPPORT_NOTES.txt (unchanged given files)" (L12-15) | 6 modules + `dse_rtl.f`; support modules not modified, hash record in GIVEN_SUPPORT_NOTES.txt (L124) | 8 files exactly as listed | COUNT OK; wording issue: `GIVEN_SUPPORT_NOTES.txt` is generated by `package_submission.py` (header `Generated (UTC): 2026-12-16T14:00:46Z`), not an "unchanged given file". LOW |
| lab2_1 configs count/list | "14 DSE configs (iter-mul1/2/4/8/16/32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd, pipe-nofwd, pipe-nohaz, serial)" (L16-18) | "共 14 个配置" (L73); §4.1 `lab2_1/configs/<cfg>/` (L125) | 14 dirs, exact same names | MATCH |
| lab2_1 config file list | "rtl/ (9 .v), sim_summary.json/.csv, dse_summary.json/.csv, run_manifest.json, area.rpt, timing.rpt" (L18-20) | `sim_summary.json`、`sim_cases.csv`、`dse_summary.json`、`dse_summary.csv`、`run_manifest.json`、`area.rpt`、`timing.rpt` (L125) | 16 files/cfg: 9 `rtl/*.v`, `sim_summary.json`, **`sim_cases.csv`**, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`. No `sim_summary.csv`. | **MISMATCH (README)**: "sim_summary.json/.csv" is inaccurate; actual CSV is `sim_cases.csv` (report is correct). LOW |
| lab2_1 key numbers | 56/56, mean CPI 3.160133088, 14 configs 30 ns all MET, best CPI pipe-combo 2.824732 / 148,249.8 um^2, smallest iter-mul1 141,910.8 um^2, Pareto 7 (L35-38) | L67, L73, L78, L82 | summaries match | MATCH |
| lab2_2/rtl | conv_accel.v (P_OC=1), run_conv.f, dse_rtl.f (L21) | same, latter two original (L126) | 3 files; `dse_rtl.f`/`run_conv.f` from original Downloads package per manifest | MATCH |
| lab2_2 configs count/list | "9 DSE configs (P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL)" (L22-24) | "共综合 9 个配置" (L109) | 9 dirs, same names | MATCH |
| lab2_2 config file list | conv_accel.v, sim.log, frame_cycles.txt, dse_summary.json/.csv, run_manifest.json, area.rpt, timing.rpt (L24-26) | same (L126) | 8 files/cfg, same names | MATCH |
| lab2_2 key numbers | 10/10, C09/C10 = 1710/1710/1710, 9 configs 10 ns all MET, fastest P_OC3_TK9 150, balanced P_OC3_TK2_OVL 303 / 33,151.4 um^2, Pareto 8 (L39-42) | L102, L109, L114, L119 | summaries match | MATCH |
| EVIDENCE_OPTIONAL | "audit reports (with post-audit addenda), variant audits, clean-room reproduction records, VCS cross-check logs, difftest summaries, waveforms (VCD + PNG), report figures" (L27-30) | "审计报告、VCS 交叉验证日志、随机差分测试摘要、波形 VCD 与波形图、洁净室复现记录（lab2_1 与 lab2_2 各自一套）" (L127) | 88 files: lab2_1 (audit_report, audit_variants, cleanroom_repro, difftest + rtl_snap + progs, difftest2, sim_pipe-fwd_vcs), lab2_2 (audit_report, audit_variants, cleanroom_repro, vcs_check), report_assets (6 PNG), waveforms (4 VCD + README) | MATCH; "with post-audit addenda" is true for both `audit_report.md` only (NOT `audit_variants.md`, see §3 M1). The `difftest/` harness (`difftest.py`, `gen_progs.py`, 20 `.s`, 4 `rtl_snap` sets) is present but not enumerated in README/report (omission only). |
| MANIFEST | "MANIFEST.txt / manifest.json list size and SHA-256 of every payload file (PENDING count: 0 at packaging time)" (L7) | "逐文件大小与 SHA-256，并内置缺失项（PENDING）清单，本次为 0 项" (L128) | 397 payload files, pending [], verified | MATCH |
| Root files | README lists PDF, lab2_1, lab2_2, EVIDENCE_OPTIONAL, MANIFEST.txt, manifest.json (L11-31) | §4.1 lists the same categories; does not mention root `README.txt` (L122-129) | Root has 4 files: PDF, README.txt, MANIFEST.txt, manifest.json | INFO: report §4.1 omits root `README.txt` (present and hashed in manifest) |
| Reproduce commands | `make xrun` expectations match §4.2; "Synthesis: make dse DSE_ARGS='--name <cfg>' (see the report, section 4.2)" (L44-55) | §4.2 L140: `make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'`; lab2_2 L147: `make dse DSE_ARGS='--name P_OC1'`; note L149 says lab2_1 entry validates fingerprint via --sim-summary | - | INFO: README omits `SIM_SUMMARY=` for lab2_1, but defers to report §4.2; not a contradiction |

## 3. Report notes and design notes vs final report

### 3.1 `report/notes/*.md` key-number consistency (all OK)
- Counts: 14 lab2_1 / 9 lab2_2 configs consistently stated (`lab21_dse_analysis.md:3,219`, `lab22_dse_analysis.md:4`, `repro_guide.md:4`, `compliance_checklist.md:13,15,41`).
- pipe-combo: `lab21_dse_analysis.md:42,70,184,205` 148249.758 um^2 / 32996 cells / 12.356 ns / 2.824731775 / -1.49% / -10.61% matches report L78,L82; Pareto 7 members matches (`lab21_dse_analysis.md:72`, `lab21_case_cpi_analysis.md:311`).
- lab2_2 values in `lab22_dse_analysis.md:34-42,122-123`, `lab22_cycle_model.md:95,107-121` match report §3.5 (303/33151.36, 150/95090.133, 8-point Pareto, P_OC2_TK2 dominated).
- Historical snapshots ("原 8 配置快照", "21:12/21:17 待补") are explicitly marked superseded (`lab21_dse_analysis.md:3,54-56,213`; `lab22_dse_analysis.md:4,194`); not contradictions.
- No old artifact hashes embedded in notes (they say "与 zip 内副本 sha256 一致", which still holds).

### 3.2 Stale package metadata in notes (notes last refreshed 21:44-21:47, before the 22:00 final rebuild)
- `report/notes/compliance_checklist.md:10,15,16,18,41,47` state PDF 1,569,913 B @21:40 and zip 3,197,746 B / 394 条目 @21:40:34; final = PDF 1,985,546 B @22:00:29, zip 4,150,124 B / 399 entries @22:00:47.
- `report/notes/git_inventory.md:59,60,68` same stale PDF/zip sizes and "394 条目 / 21:40"; `:37` still lists "3 duplicates under `submission/Lab2_Report_teamXX/EVIDENCE_OPTIONAL/waveforms/`" as ignored, whereas actual ignored VCDs are under `submission/Lab2_Report_team12/...` (4) plus `results/verify/v3_repro_zip/extracted/...` (4) plus `results/verify/v4_repro_zip/extracted/...` (4). (`:5,:15` self-describe the file as a 20:58 historical snapshot.)
- `report/notes/repro_guide.md:35,47,217` stale PDF/zip sizes and "394 条目 / 21:40".
- These are note-only drift; report, README.txt and zip do not carry these numbers. No key number (14/9, pipe-combo, Pareto, areas, cycles) is contradicted.

### 3.3 `configs/**/design_note.md` (6 files)
- Grep for `not run` / `No synthesis` / `pending` / `未综合` / `TODO`: no stale synthesis-status markers (only technical hits: "fill-pending" `pipe-earlyld:108`, "pending" load `pipe-bid:35`, "stale" data `pipe-combo:63`, "pending acceptance" `pipe-earlyld`).
- Fixed notes carry final synthesis results matching the report: `pipe-alusub/design_note.md:56-62` (147,743.906 um^2, 32,774 cells, +19.194 ns MET), `pipe-earlyld/design_note.md:130` (150,775.779, 34,406, +18.039 ns MET), `pipe-combo/design_note.md:13-15` (148,249.758, 32,996, +12.356 ns MET). `pipe-bid`, `pipe-nohaz`, `serial` notes contain no synthesis section (not stale).
- `design_note.md` files are not packaged in the zip (config dirs contain 16 RTL/result files only), so they do not affect zip consistency.

### 3.4 Stale text inside zip evidence files (Medium, M1)
- `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (identical to `results/lab2_2/audit_variants.md`, audit time 20:57): lines 20-24 ("synthesis not yet run" for P_OC3_TK2/TK3/TK9/P_OC2_TK2), line 208 ("Synthesis artifacts present? ... NO ... contain only frame_cycles.txt"), line 225 (V4: "Only frame_cycles.txt present ... only P_OC1/2/3 are fully synthesized"), line 233 ("pending synthesis artifacts/timing for the six TK/OVL variants"). No post-audit addendum exists in this file. Contradicts report L109 ("共综合 9 个配置") and L99/L119 (all 9 synthesized, all MET) if read standalone. Its verdict counts (line 27: PASS-with-tests 6, PASS-with-notes 3, SUSPECT 0) DO match report L71.
- `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` lines 391-392 (`pipe-alusub` §7.3: "synthesis/DSE was not run for variants (see §9) so the area claim is not yet measured") — no addendum; contradicts final 14/14 synthesis (report L73, L78). Also the file describes 11-12 variants (audit-time snapshot) rather than 14.
- By contrast, both `audit_report.md` files DO contain explicit "Post-audit addendum" sections (`lab2_2/audit_report.md:151,197`; `lab2_1/audit_report.md:116`) superseding audit-time pending statements, so zip README L27 ("with post-audit addenda") holds for audit reports, not for variant audits.

## 4. Workspace verification evidence and git snapshot (read-only)

- `results/verify/` contains 17 wave-3 reports (`v3_claims.md`, `v3_crosscheck.md`, `v3_evidence.md`, `v3_fig_polish.md`, `v3_git.md`, `v3_htmlpdf.md`, `v3_notes_fix.md`, `v3_numbers.md`, `v3_pdf.md`, `v3_prose.md`, `v3_render.md`, `v3_repro_zip.md`, `v3_requirements.md`, `v3_rtltext.md`, `v3_ta.md`, `v3_wavecheck.md`, `v3_zip.md`; mtimes 21:44-21:58) plus earlier wave reports (`audit`/`pdf_check`/`report_content_audit`/`report_numbers_audit`/`git_final_audit`/etc.).
  - IMPORTANT: wave-3 verified the 21:40 build (HTML sha `e217cd65...` 36,532 B, PDF sha `4dd36978...` 1,569,913 B per `v3_claims.md:4`; `v3_crosscheck.md:206` notes HTML/PDF/zip still old). Also `v3_crosscheck.md:206` expected a later 21:48 report source revision; the final 22:00 build matches the current report text. All v3 findings relevant to the final build were re-checked in this sweep.
- `git log --oneline -3`: `64e7afc` (feat(lab2): final DSE results (14 CPU + 9 conv configs), team12 report PDF and submission package; verification evidence), `332d447`, `520a059`. Branch `main`; `origin` = `git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git` (matches report §4.3 L156). No deleted files in working tree.
- Working tree (all uncommitted; needs one commit + push; no git writes run):
  - Modified (A/C/D deliverables): `report/lab2_report.html`, `report/Lab2_Report_team12.pdf`, `report/build_report.py`, `report/package_submission.py`, `report/vcd_plot_lab21.py`, `report/vcd_plot_lab22.py`, `report/assets/*.png` (5), `submission/Lab2_Report_team12.zip`, `submission/Lab2_Report_team12/**` (PDF, MANIFEST.txt, manifest.json, audit_report.md x2, report_assets x5, waveforms/README.txt, lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt), `configs/lab2_1/{pipe-alusub,pipe-combo,pipe-earlyld}/design_note.md`, `results/lab2_1/audit_report.md`, `results/lab2_2/audit_report.md`, `results/vcd/README.txt`, `report/notes/{compliance_checklist,git_inventory,lab21_case_cpi_analysis,lab21_dse_analysis,lab22_dse_analysis,repro_guide}.md`, `report/notes/cpi_analysis.py`.
  - Untracked intended: `configs/lab2_1/pipe-fwd/` (9 `.v`, matches zip `lab2_1/configs/pipe-fwd/rtl/`; must be committed to match the zip), `report/notes/paper_scout_arch.md`, `report/notes/paper_scout_circuit.md` (paper research notes, no contradiction with report found), `report/polish_prose.py` (report prose helper; confirm whether to keep in repo), `submission/Lab2_Report_team12/README.txt` + `EVIDENCE_OPTIONAL/lab2_1/{audit_variants.md,cleanroom_repro/,difftest2/}` + `EVIDENCE_OPTIONAL/lab2_2/{audit_variants.md,cleanroom_repro/}`, and the new verification evidence under `results/verify/` (`difftest2_summary.*`, `fingerprints_lab*.md`, `git_final_audit.md`, `hidden21/`, `hidden22/`, `notes_consistency_audit.md`, `pareto_recompute.md`, `pdf_check.md`, `report_content_audit.md`, `report_numbers_audit.md`, `rtl_review_final_lab*.md`, `v3_*.md`, `vcs_final/`, `zip_audit.md`, `zip_lab2*_configs_audit.md`, `zip_repro_lab21/`, `zip_repro_lab22/`).
  - Temp/scratch that should NOT be committed (or should be deleted/excluded first): `results/verify/v3_repro_zip/extracted/` (~9.8 MB full unzip of the old zip, incl. 4 VCDs), `results/verify/v4_repro_zip/` (~11 MB; `extracted/` + `lab2_1_sim_tail.log` 0 bytes + `lab2_2_sim_tail.log`, mtimes 22:02-22:04 — looks like a concurrent wave-4 repro run; finish/clean before commit). Also `results/verify/v3_repro_zip/*.log/*.csv/*.json` and `results/verify/v4_repro_zip/*.log` are scratch logs (small). No `_tmp*`, `pdf_tmp*`, `*.bak`, `*~`, `.DS_Store`, or `PENDING.txt` found anywhere.
  - Extracted duplicate `submission/Lab2_Report_team12/` (399 files, 15 MB incl. new) is already tracked in git (historical), so its updates will be committed alongside the zip; its 4 VCDs are gitignored. Consider stating in commit message that it mirrors the zip (verified 399/399 byte-identical).
- Large files: only `lab2/lab2_2/ref/Eyeriss.pdf` is >5 MB (5,421,809 B; tracked given reference PDF, unchanged). Final deliverables are <5 MB (zip 4.15 MB, PDF 1.99 MB). Ignored on-disk VCDs: 16 files total (4 `results/vcd/`, 4 `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/`, 4 `results/verify/v3_repro_zip/extracted/...`, 4 `results/verify/v4_repro_zip/extracted/...`).
- Process risk (M2): report §4.3 (L156) cites the GitHub remote for version management, but all final 22:00 deliverables (HTML/PDF/zip/manifest/notes/evidence) are uncommitted; GitHub HEAD `64e7afc` predates them. Commit and push `origin main` before final submission (non-force), excluding the scratch `extracted/` dirs.

## 5. Given-file counts, golden/test_progs, audit verdict counts

| Claim | Source | Evidence | Verdict |
|---|---|---|---|
| "lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、112 个 test_progs 和 280 个 golden_result 文件，以及 lab2_2 的 14 个给定文件 ... SHA-256 一致" | report L155; PDF verified; "22 个非文档给定文件" also in PDF | `results/verify/given_files_integrity.md:18-21` (lab2_1 orig 423 total = 417 given + 6 student; node 417/417 incl. 112/112 test_progs, 280/280 golden_result, 25/25 other given; `:31-36` lists the 25 other given; `:48,53` test_progs=112, golden_result=280; `:57-58` lab2_2 15 = 1 student + 14 given; `:130` summary 0 mismatches). 22 = 25 other given minus docs `README.md`, `DSE_AREA.md`, `.gitignore` (derived, see `results/verify/report_numbers_audit.md:114`, `v3_claims.md:69`). | Numbers CONSISTENT (112/280/14 exact; 22 is a derived subset of the 25 "other given"; 417 = 22+3 docs+112+280). Residual wording issue (L1): report L39/L155 says "在工作区与节点均与原始包 SHA-256 一致" but workspace has no `golden_result/` (only node 280/280; workspace 137/137 non-golden given). LOW |
| "占位/PDF" 12 pages | README.txt L11 | PDF 12 pages | MATCH |
| "6 PASS-with-tests + 3 PASS-with-notes" (report L71) | zip `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md:27` | 6: P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5; 3: P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL; SUSPECT 0. Cycle counts 1710/1170/630/390/270/210/150/690/303 match. | MATCH |
| lab2_1 audit 0 BLOCKER / 0 MAJOR, 1 MINOR, 7 NOTE (report L71,L153) | zip `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` | severity summary BLOCKER 0, MAJOR 0, MINOR 1 (F-01), NOTE 7 (F-02..F-08) + post-audit addendum | MATCH |
| lab2_2 audit 0 BLOCKER / 0 MAJOR, 4 MINOR, 6 NOTE (report L154) | zip `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` | "BLOCKER: 0, MAJOR: 0, MINOR: 4 (F1-F4), NOTE: 6 (F5-F10)" + post-audit addendum | MATCH |
| difftest "20 程序 x 3 变体 + 30 程序 x 9 变体，共 330 组" (L153); "共 270 组对比" (L64) | zip `EVIDENCE_OPTIONAL/lab2_1/difftest/difftest_summary.txt` (programs: 20; variants base,nofwd,mul8,mul1 = 3 compared variants; 0 mismatch) and `difftest2/difftest2_summary.md` (9 variants x 30 = 270; 0 mismatches) | 20x3=60, 30x9=270, sum 330 | MATCH |

## 6. Dates

- All report/notes/README/evidence dates scanned are 2026-12-16 (notes/report grep: 20 occurrences of `2026-12-16`, none other). Zip text scan found only `2026-12-16` dates plus literal `20261217` in `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md` (5 hits), which is the random-program PRNG seed base (`seed base 20261217`), not a date.
- Build timeline (all 2026-12-16 CST): HTML 22:00:27.7 -> PDF 22:00:28 UTC+8 (metadata `D:20261216140028+00'00'`) / mtime 22:00:29.1 -> `manifest.json` `generated_utc` `2026-12-16T14:00:47Z` (= 22:00:47) -> zip mtime 22:00:47.9, all 399 zip entries stamped 22:00. Consistent ordering (HTML -> PDF -> manifest -> zip).
- Report L159 says "全部数值来自各配置实际仿真/综合产物（2026-12-16）"; PDF metadata title/author/subject are proper UTF-8 Chinese (`Lab 2 实验报告（第 12 组）`, `第 12 组 (Team 12)`, `基于 AI 的数字系统设计 Lab 2`).

## Contradictions / mismatches list

| ID | Severity | Artifact(s) | Exact location | Description | Suggested action |
|---|---|---|---|---|---|
| M1 | MEDIUM | Zip evidence (B) vs report (A) | `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_variants.md:20-24,208,225,233`; `.../lab2_1/audit_variants.md:391-392` | Shipped variant audits still say "synthesis not run / Synthesis artifacts present? NO / pending synthesis ... six TK/OVL variants" and "synthesis/DSE was not run for variants ... area claim not yet measured"; both files lack a post-audit addendum (unlike the two `audit_report.md` files). Contradicts final report L73/L78/L99/L109/L119 (9 + 14 configs synthesized, all MET). Verdict counts cited by report (6+3, 0 SUSPECT) do match. | Add a short "Post-audit addendum" to both `audit_variants.md` (state 14/14 and 9/9 synthesized, all MET, reference report §2.5/§3.5) and re-run `package_submission.py` (zip sha would change), or explicitly accept as audit-time snapshot since report does not cite them for synthesis status. |
| M2 | MEDIUM (process) | Git/GitHub vs report §4.3 | `report/lab2_report.html:156`; `git status` (HEAD `64e7afc`) | Final 22:00 HTML/PDF/zip/manifest/notes/evidence are uncommitted and therefore not on the GitHub remote cited in §4.3. | Stage intended paths only (exclude `results/verify/v3_repro_zip/extracted/`, `results/verify/v4_repro_zip/`), commit, `git push origin main` (non-force); confirm `git status --short` clean and zip/PDF hashes unchanged after commit. |
| L1 | LOW | Report (A) vs `given_files_integrity.md` | `report/lab2_report.html:39,155`; `given_files_integrity.md:18-21,33-36,48,130` | Wording says the given files incl. golden_result were compared "工作区与节点" both; workspace intentionally lacks `golden_result/` (280 files verified on node only; workspace 137/137 given). "22 个非文档给定文件" is a derived subset of the 25 "other given" (excludes README.md, DSE_AREA.md, .gitignore); total lab2_1 given = 417. | Optional wording polish: "节点 417/417（含 golden_result 280、test_progs 112），工作区 137/137（golden_result 按约定不复制），22 个非文档给定文件...". |
| L2 | LOW | Report (A) path strings vs zip (B) | `report/lab2_report.html:94` (`configs/lab2_2/P_OC3_TK*`), `:154` (`configs/`) | Strings are workspace-relative; inside the zip the dirs are `lab2_2/configs/P_OC3_TK*` and `lab2_1/configs/` + `lab2_2/configs/` (no top-level `configs/`). | Optional: write `lab2_2/configs/P_OC3_TK*` and "归档在 `lab2_1/configs/` 与 `lab2_2/configs/` 下". |
| L3 | LOW | Zip README.txt (B) vs zip layout/report §4.1 | `Lab2_Report_team12/README.txt:19`; `:12-15` | Line 19 says `sim_summary.json/.csv`; actual per-config CSV is `sim_cases.csv` (no `sim_summary.csv`). Lines 12-15 call `GIVEN_SUPPORT_NOTES.txt` an "unchanged given file"; it is generated by `package_submission.py` (timestamp 2026-12-16T14:00:46Z). Report §4.1 (L125) is accurate. | Fix README wording on next repack (`sim_summary.json, sim_cases.csv`; "packaging note GIVEN_SUPPORT_NOTES.txt"). |
| L4 | LOW | Notes (D) vs final artifacts | `report/notes/compliance_checklist.md:10,15,16,18,41,47`; `report/notes/git_inventory.md:37,59,60,68`; `report/notes/repro_guide.md:35,47,217` | Notes (last edited 21:44-21:47) still quote the 21:40 package: zip 3,197,746 B / 394 条目 / 21:40:34, PDF 1,569,913 B / 21:40; final is zip 4,150,124 B / 399 entries / 22:00:47, PDF 1,985,546 B / 22:00. `git_inventory.md:37` also cites ignored duplicates under removed `submission/Lab2_Report_teamXX/`. No key numeric claims (14/9, pipe-combo, Pareto, areas, cycles) are contradicted. | Optional: refresh those metadata lines to the 22:00 values (or mark as historical snapshot). |
| I1 | INFO | Report §4.1 vs zip root | `report/lab2_report.html:122-129` | §4.1 package contents do not mention root `README.txt` (present in zip root, hashed in manifest) nor the `EVIDENCE_OPTIONAL/lab2_1/difftest/` harness details. No contradiction. | Optional mention. |
| I2 | INFO | Report §3.5 vs workspace data | `report/lab2_report.html:78` (`pipe-nohaz` 150,444.1) vs `results/lab2_1/dse_pipe-nohaz/summary.json` `cell_area_um2 = 150444.15` | Display rounds 150444.15 down to 150,444.1 (IEEE-754 half-even artifact; notes show 150444.150). 0.05 um^2 difference, harmless. | None required. |
| I3 | INFO | README.txt L55 vs report §4.2 | `Lab2_Report_team12/README.txt:55` vs `report/lab2_report.html:140` | README's generic `make dse DSE_ARGS='--name <cfg>'` omits `SIM_SUMMARY=...` used for lab2_1 in §4.2 (README defers to report §4.2). Also README says "See the PDF report (sections 2-4)". | None required. |
| I4 | INFO | Workspace scratch / verification dirs | `results/verify/v3_repro_zip/extracted/` (9.8 MB), `results/verify/v4_repro_zip/` (11 MB, mtime 22:02-22:04) | Extracted copies of the zip plus scratch logs; `.vcd`s inside are gitignored, other files are untracked. `v4_repro_zip/lab2_1_sim_tail.log` is 0 bytes at 22:04, suggesting a concurrent wave-4 repro run in progress. | Do not commit; delete or exclude before commit. |

## Bottom line

The final deliverables (`report/lab2_report.html`, `report/Lab2_Report_team12.pdf`, `submission/Lab2_Report_team12.zip`) are mutually consistent, match the required SHA-256 values, resolve all substantive cross-references inside the zip, and agree with the workspace DSE/simulation data and with the zip's own `README.txt`, `MANIFEST.txt`, `manifest.json` on every key number (14/9 configs, areas, cycles, Pareto sets, 56/56, 10/10, 1710/1710/1710, pipe-combo 2.824732 / 148,249.8 um^2, P_OC3_TK9 150 cycles, P_OC3_TK2_OVL 303 cycles / 33,151.4 um^2, 6+3 variant verdicts, 280 golden / 112 test_progs / 14 lab2_2 given files). Only non-blocking documentation drift remains (M1 stale variant-audit text inside optional zip evidence; M2 uncommitted/unpushed final artifacts; L1-L4 minor wording/metadata items).
