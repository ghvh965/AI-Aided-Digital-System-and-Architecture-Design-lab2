# Final Submission Zip Audit (v6, wave-6) — `Lab2_Report_team12.zip`

- Date: 2026-12-16
- Auditor: wave-6 final compact verification agent (read-only audit; **no git command run**, no workspace file modified other than writing this `results/verify/v6_zip.md`; zip inspected fully in memory with Python `zipfile`, nothing extracted)
- Target: `submission/Lab2_Report_team12.zip`
  - size `4,132,673` bytes (expected `4,132,673`) — OK
  - sha256 `6ef02669ab69693fbb2cdfa542071e32dce38a451ddd39159b369db632fd5f0e` (expected) — OK
  - entries `399` (expected ~399) — OK
- Reference files in workspace:
  - `report/Lab2_Report_team12.pdf` — `1,952,756` B, sha256 `0ccd5c85d861b2e6cb539e2e415be418313d5071a7d731bfb5e6a0411d99795e`; 12 pages (pypdf) — OK
  - `report/lab2_report.html` — `43,023` B, sha256 `a4e04f6ba1d52c72ed09f44aefe2375c52940f547f9a16e9b287829a337ff816` — OK
- Method: Python 3 + pypdf; full decompress/hash of every zip entry, both manifests parsed and compared to every payload, staging tree compared byte-for-byte, PDF/HTML text extracted and cross-checked against zip data and sources, 388 text files scanned.

## Verdict

**PASS — 0 BLOCKER / 0 MAJOR / 0 MINOR.**

The zip is complete, hash-verified, self-consistent, matches the current workspace and the new report. All wave-6 requested items pass. Three harmless NOTE-level cosmetics remain (no impact on deliverables or grading data).

## Snapshot

| Item | Value |
|---|---|
| Zip | 4,132,673 B / `6ef02669…2fd5f0e`, 399 file entries, 0 dirs, 0 duplicates, empty comment, `testzip()` = `None` |
| Layout | all 399 under `Lab2_Report_team12/`; 0 absolute/traversal/backslash paths; 0 encrypted; all deflate; single timestamp `2026-12-16 22:29:28` |
| Payload | 397 files = 399 − `MANIFEST.txt` (87,431 B) − `manifest.json` (134,885 B); payload bytes 9,955,588; unpacked total 10,177,904 B |
| Staging dir `submission/Lab2_Report_team12/` | 399/399 files set-equal and byte-identical to zip (0 zip-only, 0 stage-only, 0 mismatch) |
| `MANIFEST.txt` | 547 lines; 397 payload rows; 397/397 size + sha256 match; path set identical to payload and to `manifest.json` |
| `manifest.json` | valid JSON; `files` 397; `totals {payload_files: 397, payload_bytes: 9955588, pending_items: 0}`; `pending: []`; `optional_evidence` 88/88 `included`; `generated_utc 2026-12-16T14:29:29Z`, `team12`, package `Lab2_Report_team12` |
| Embedded PDF | 1,952,756 B, sha256 `0ccd5c85…1d99795e`, **byte-identical** to `report/Lab2_Report_team12.pdf`; 12 pages |
| Report assets | 6/6 PNGs byte-identical to current `report/assets/` (76,108 / 78,957 / 84,984 / 478,083 / 288,173 / 506,560 B) |
| Workspace sources | 392/392 workspace-relative manifest `source` files exist and hash+size match; remaining 5 = 2 generated (`README.txt`, `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`) + 3 external `C:/Users/DELL/Downloads/lab2/lab2/...` originals |
| Configs | lab2_1: 14 configs × 16 files; lab2_2: 9 configs × 8 files (exact) |
| Deliverable RTL | `lab2_1/rtl/` 6 `.v` byte-identical to `configs/pipe-fwd/rtl/` (pipeline `03b0386f…`); `dse_rtl.f` = original `lab2/lab2_1/dse/rtl.f` (`2342b07e…`); `lab2_2/rtl/conv_accel.v` `760e008e…` = `configs/P_OC1/conv_accel.v`; `run_conv.f`/`dse_rtl.f` match originals |

## 1. Zip checklist

| Check | Result |
|---|---|
| Integrity / entry count | `testzip()` `None`; 399 entries (397 payload + 2 manifests) — PASS |
| Manifests 397/397 hash+size | `MANIFEST.txt` 0 mismatches; `manifest.json` 0 mismatches; 0 missing/extra — PASS |
| Pending | `manifest.json` `pending: []`, `totals.pending_items: 0`; `MANIFEST.txt` `PENDING - expected items not yet present (0)` / `(none - all expected items present)` — PASS |
| Staging dir = zip | 399/399 byte-identical — PASS |
| Embedded PDF = report PDF | byte-identical (`0ccd5c85…`, 12 pages) — PASS |
| Root `README.txt` accuracy | PDF 12 pages/Chinese ✓; lab2_1/rtl 8 files (6 modules + `dse_rtl.f` + `GIVEN_SUPPORT_NOTES.txt`) ✓; 14 lab2_1 configs with listed 16 files ✓; lab2_2/rtl 3 files ✓; 9 lab2_2 configs × 8 files ✓; EVIDENCE_OPTIONAL description matches actual tree ✓; key results (56/56 CPI 3.160133088; 14 synth 30 ns MET; pipe-combo 2.824732 / 148,249.8; iter-mul1 141,910.8; Pareto 7; 10/10 1710×3; 9 synth 10 ns MET; TK9 150; OVL 303 / 33,151.4; Pareto 8) all match data ✓; quick-start hints consistent with §4.2 ✓ |
| Fixed README wording | `GIVEN_SUPPORT_NOTES.txt (generated hash notes for the given support files)` ✓ (file dated `Generated (UTC): 2026-12-16T14:29:28Z`, hashes match workspace givens `1b83b2e1…`, `c2b46862…`, `36ee837a…`, `4a241796…`, `2342b07e…`); `sim_cases.csv` listed under lab2_1 configs ✓; synthesis hint (`see the PDF report section 4.2 … lab2_1 needs SIM_SUMMARY=<run>/summary.json; lab2_2 uses make dse DSE_ARGS='--name <cfg>'`) ✓ |
| audit_variants addenda | both present: `lab2_1/audit_variants.md` L581 `## Post-audit addendum (2026-12-16, appended at final packaging)` (12→14 variants, pipe-combo 56/56 CPI 2.824732, all 14 30 ns MET, pipe-alusub 147,743.906 µm² / 32,774 cells / +19.194 ns — all match data); `lab2_2/audit_variants.md` L237 same header (TK/OVL slacks +0.521/+0.002/+0.000/+0.000/+0.005/+0.023 ns and areas 30,123.4/39,591.9/58,228.1/95,090.1/25,149.5/33,151.4 µm² match `dse_summary.json`; V1/V2 status) — PASS. Both `audit_report.md` also carry dated addenda |
| difftest2 | present: `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.json` (91,458 B) + `difftest2_summary.md` (8,836 B); `variant_totals` 9 variants × 30 programs, all `{programs_run: 30, matched: 30, mismatched: 0, base_errors: 0}` |
| waveforms README sizes | README vs actual: `lab21_04-branch.vcd` 1,447,607 ✓; `lab21_05-loop.vcd` 1,181,675 ✓; `lab21_12-copy.vcd` 263,724 ✓; `lab22_C03.vcd` 736,564 ✓; `wave_lab21_branch.png` 288,173 (2400×1187, 150 dpi) ✓; `wave_lab21_mem.png` 506,560 (2400×1812, 150 dpi) ✓; `lab22_wave_C03.png` 478,083 (2550×1729, 150 dpi) ✓; scripts `vcd_plot_lab21.py` 34,804 B / 791 lines ✓ and `vcd_plot_lab22.py` 34,439 B / 889 lines ✓; `lab22_C03` row present with provenance pointer to `EVIDENCE_OPTIONAL/lab2_2/vcs_check/README.txt` — PASS (v5 R1/R2 fixed) |
| cleanroom README wording | `lab2_2/cleanroom_repro/README.txt` tail now `(108 lines; extracted with grep -v warning, 3 testbench *W lines remain in sim.log)` — no longer claims warning-filtered; packaged `sim.log` 108 lines, sha256 `1d1e4111…`, exactly 3 `*W` lines (xmelab DSEMEL, xmelab BNDMEM, xmsim DSEM2009). `lab2_1/cleanroom_repro/README.txt` has no warning-filter claim; cleanroom `cases.csv` byte-identical to `lab2_1/configs/pipe-fwd/sim_cases.csv` (and to VCS `cases.csv`); `summary.json` 56/56, mean CPI 3.160133088038037 — PASS |
| Report assets | 6/6 equal to current workspace `report/assets/` — PASS |

## 2. Numbers in the new PDF (and HTML tables)

Method: all 3 HTML tables parsed and every numeric cell recomputed from zip artifacts (`dse_summary.json`, `area.rpt`, `timing.rpt`, `sim_cases.csv`, `sim.log`, `frame_cycles.txt`); 3 rows re-derived end-to-end from raw files.

| Check | Result |
|---|---|
| lab2_1 table (14 rows) | area, cells, slack, MET, mean CPI, Δarea, ΔCPI, ★ all match — 0 mismatches |
| lab2_2 table (9 rows) | area, cells, slack, MET, C09f1/C10f1/C10f2, avg, Δarea, Δcycle, ★ all match — 0 mismatches |
| Row 1: `pipe-bid` (lab2_1) | `sim_cases.csv`: 56/56 PASS, mean CPI `3.056454164` (table 3.056454); `area.rpt` 34,239 cells / 150,440.969 µm² (34,239 / 150,441.0); `timing.rpt` `Slack:= 11773` ps MET (11.773 MET); Δarea −0.03%, ΔCPI −3.28%; unstarred (dominated by pipe-combo) — PASS |
| Row 2: `P_OC3_TK5` (lab2_2) | `sim.log` C09f1/C10f1/C10f2 = 210/210/210 → 210.0; `area.rpt` 21,674 / 58,228.074 (21,674 / 58,228.1); `timing.rpt` `Slack:= 0` ps MET (0.000); Δ 310.11% / −87.72%; ★ Pareto — PASS |
| Row 3: `P_OC2_TK2` (lab2_2) | `sim.log` 690/690/690 → 690.0; `area.rpt` 7,995 / 25,149.483 (7,995 / 25,149.5); `timing.rpt` `Slack:= 5` ps MET (0.005); Δ 77.13% / −59.65%; unstarred — dominated by P_OC3 (18,146.982 µm², 630 cycles) — PASS |
| lab2_1 Pareto stars | recomputed frontier (7) = {iter-mul1, iter-mul16, iter-mul2, iter-mul4, iter-mul8, pipe-alusub, pipe-combo} = PDF ★ set exactly; min CPI pipe-combo, min area iter-mul1 — PASS |
| lab2_2 Pareto stars | recomputed frontier (8) = {P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK2_OVL, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9} = PDF ★ set exactly; P_OC2_TK2 unstarred; min area P_OC1, min cycles P_OC3_TK9 — PASS |
| 1,811.4 / 2,137.3 / 1,974.4 / 4,973.9 | P_OC2−P_OC1 = 1,811.386 → 1,811.4; P_OC3−P_OC2 = 2,137.338 → 2,137.3; mean = 1,974.362 → 1,974.4; P_OC3_TK2−P_OC2_TK2 = 4,973.877 → 4,973.9 — PASS |
| OVL claim | 390→303 cycles = −22.3%; area 30,123.36→33,151.36 = +10.05% ("面积只涨 10%") — PASS |
| Cycle model | 30×(18+1)=1710, 30×(18+2)+30×(18+1)=1170, 30×(18+3)=630, 30×(10+3)=390, 30×(6+3)=270, 30×(4+3)=210, 30×(2+3)=150, 30×(10+2+10+1)=690, 30×10+3=303 — all match measured values |
| "C07 帧 2 无停顿、等于模型值" | Testbench (`lab2/lab2_2/src/conv_accel_tb.sv`): C07 = `run_frame(1,0,0)` then `run_frame(0,0,0)` → frame 2 has backpressure=0 (out_ready held 1, no stalls). `sim.log` C07 frame 2 = 1710 (P_OC1), 1170 (P_OC2), 630 (P_OC3), 690 (P_OC2_TK2), 390 (P_OC3_TK2), 270 (P_OC3_TK3), 210 (P_OC3_TK5), 150 (P_OC3_TK9) — all equal model values. OVL C03/C06/C07 all frames = 303 (also the OVL model). For the other 8 configs C03 f1/f2, C06 f1/f2, C07 f1 are longer than model (e.g. P_OC1 1973 vs 1710; P_OC3 666 vs 630; P_OC3_TK9 171 vs 150) → "多数帧更长" holds (5 of 6 frames) — PASS |
| Extra spot checks | total instructions 169,659 ✓; 4 illegal-termination cases ✓; `00-halt`/`halt` CPI 10 ✓; `03-mult-add-parallel` 40,115 cycles ✓; top-10 CPI share 0.343 ≈ 1/3 ✓; lab2_1 audit 1 MINOR + 7 NOTE, lab2_2 audit 4 MINOR (3 process/record + 1 RTL robustness) + 6 NOTE ✓; difftest totals 20×3 + 30×9 = 330 ✓ |

## 3. Claims and consistency

| Check | Result |
|---|---|
| "低位功能码=1" (`0x683a8001`) | word decodes: opcode 0x1a, Ra=1, Rb=26, bits[1:0]=`01`=1 (RTL `id_stage.v`: `jsr_fn = if_id_IR[1:0]`). §2.1 states 0x1a group = target Rb, write link to Ra if Ra≠r31, fn bits do not affect behavior; §2.3 row says the original implementation treated low function code=1 as no-link `ret` and the fix unifies 0x1a decode; current RTL matches (`JSR_GRP`: `dest_idx=ra`, `dest_we=(ra != ZERO_REG)`; `ex_stage.v` `link_inst` covers BR/BSR/JSR; `jsr_fn` unused). Wording consistent with bits[1:0]=01 and root cause — PASS |
| Dangling table number refs | 0 occurrences of `表` in PDF text and HTML; 0 table-number refs in any zip text file; v5's `表 2.3 / fn2` gone (0 hits) — PASS |
| Report path refs resolve in zip | all concrete refs resolve: `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs` (README.txt/cases.csv/summary.json), `EVIDENCE_OPTIONAL/lab2_1/difftest2/` (`difftest2_summary.md` + `.json`), `lab2_1/configs/pipe-fwd/sim_cases.csv`, `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`, `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`, `lab2_2/configs/P_OC3_TK*` (4 dirs), `lab2_2/configs/P_OC2_TK2`, `EVIDENCE_OPTIONAL/`, `MANIFEST.txt`/`manifest.json`. Template refs `lab2_1/configs/<cfg>/rtl/` (14/14 × 9 `.v`) and `lab2_2/configs/<cfg>/conv_accel.v` (9/9) satisfied — PASS |
| HTML asset refs | 6 `assets/*.png` src match report assets — PASS |
| Stale strings | PDF text, HTML, and 388 zip text files: 0 hits for `teamXX`, `待补/待定/待完成`, `TODO/TBD/FIXME`, `3,197,746` / standalone `3,197`, `394 条目`/`394 entries`, `1,569,913`, `1,985,546`, old sizes `4,147,553`/`1,967,218`, `sim_summary.csv`. `\b394\b` only appears as a benign `cycles: 394` value in `difftest2_summary.json`; `PENDING.txt` 1 hit = manifest layout boilerplate (see N1) — PASS |

## Issue List

### BLOCKER — 0
### MAJOR — 0
### MINOR — 0

### NOTE (informational / cosmetic only; not counted)

- **N1 — `MANIFEST.txt` layout boilerplate line** `Lab2_Report_team12.pdf report PDF (PENDING.txt placeholder if not yet produced)`. No `PENDING.txt` in zip; `pending: []`, `pending_items: 0`, `PENDING ... (0)` / `(none - all expected items present)`. Harmless template text (same as v5 R3).
- **N2 — Root `README.txt` quick-start line** `Other DSE configs: overlay the config's rtl files and repeat.` is slightly loose for lab2_2 (config has `conv_accel.v` at config root, no `rtl/` subdir). Same README points to report §4.2, whose commands are exact and match the HTML (same as v5 R4).
- **N3 — Out-of-package references:** §4.2 `lab2_1/verilog/` refers to the XLAB node's lab tree, and §3.1 "照 README 第 2 节" refers to the course-provided lab2_2 handout; neither is a package path and no zip member is implied.

## Wave-5 Issue Disposition

- v5 MINOR R1 (waveforms README stale `vcd_plot_lab21.py` bytes and `wave_lab21_mem.png` 2400×1813) — **fixed**: 34,804 B / 791 lines and 2400×1812 px now match actual files.
- v5 NOTE R2 (`lab22_C03.vcd` not listed in waveforms README) — **fixed**: row `results/vcd/lab22_C03.vcd 736564 (Synopsys VCS dump; provenance in EVIDENCE_OPTIONAL/lab2_2/vcs_check/README.txt)` present.
- v5 NOTE R3 (`MANIFEST.txt` PENDING.txt boilerplate) — persists as NOTE N1.
- v5 NOTE R4 (README overlay wording for lab2_2) — persists as NOTE N2.
- v5 evidence MINOR I-1 (lab2_2 cleanroom README claimed warning-filtered) — **fixed**: now `(108 lines; extracted with grep -v warning, 3 testbench *W lines remain in sim.log)`; 3 `*W` lines confirmed in packaged `sim.log`.
- v5 prose N3 / M3 (dangling `表 2.3` + `fn2` label; C07 overgeneralization; p3/p10 layout nits) — **fixed**: 0 table-number refs, `低位功能码` wording used, C07 wording now exact (`多数帧…；C07 帧 2 无停顿、等于模型值；OVL 仍 303 拍`).
