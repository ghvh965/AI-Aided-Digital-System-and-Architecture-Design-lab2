# Final Submission Zip Audit (v5, wave-5) — `Lab2_Report_team12.zip`

- Date: 2026-12-16
- Auditor: wave-5 final verification agent (read-only audit; **no git command run**, no file other than `results/verify/v5_zip.md` written; no scratch files created)
- Target: `submission/Lab2_Report_team12.zip`
  - size `4,147,553` bytes (expected `4,147,553`) — OK
  - sha256 `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52` — matches expected
  - entries `399` (expected `399`) — OK
- Reference files in workspace:
  - `report/Lab2_Report_team12.pdf` — `1,967,218` B, sha256 `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` — matches expected; 12 pages (pypdf), title `Lab 2 实验报告（第 12 组）`
  - `report/lab2_report.html` — sha256 `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f` — matches expected (not in zip, by design)
- Method: Python 3.14 (`zipfile`, `hashlib`, `json`, `re`, `struct`, PIL) + pypdf; full decompress/hash of every entry, both manifests parsed, evidence and workspace sources cross-checked, all 388 text files scanned.

## Verdict

**PASS — 0 BLOCKER / 0 MAJOR / 0 functional MINOR.** The zip is complete, hash-verified, self-consistent and matches the current workspace. One documentation MINOR (stale script byte count / 1-px dimension in `waveforms/README.txt`) and three NOTE-level documentation nits remain; none affects deliverables or grading data.

## Snapshot Metrics

| Item | Value |
|---|---|
| Zip size / sha256 | 4,147,553 B / `1cca8bff…df44f52` (matches expected) |
| Entries | 399 file entries, 0 directory entries, 0 duplicates, empty zip comment |
| Prefix / paths | all 399 under `Lab2_Report_team12/`; 0 leading `/`, drive letters, backslashes, `..`; 0 encrypted; all deflate (type 8) |
| `testzip()` | `None` (all CRCs OK) |
| Payload files | 397 (= 399 − `MANIFEST.txt` 87,431 B − `manifest.json` 134,885 B); manifest payload bytes 9,969,749; unpacked total 10,192,065 B |
| Largest entries | `Lab2_Report_team12.pdf` 1,967,218 B; `lab21_04-branch.vcd` 1,447,607 B; all VCDs 263,724–1,447,607 B (< 5,242,880 policy limit) |
| Extension census | `.v` 178, `.json` 65, `.rpt` 46, `.csv` 39, `.s` 20, `.txt` 18, `.log` 12, `.png` 6, `.md` 5, `.vcd` 4, `.f` 3, `.py` 2, `.pdf` 1 (sum 399) |
| Entry timestamp | all `2026-12-16 22:15:50` (single build burst) |
| Staging tree `submission/Lab2_Report_team12/` | 399/399 files set-equal and byte-identical (size + sha256) to zip contents |
| Both manifests | 397/397 hash+size match zip in `MANIFEST.txt` and `manifest.json`; both payload sets identical; 0 missing/extra |
| Pending | `manifest.json` `pending: []`, `totals.pending_items: 0`; `MANIFEST.txt` `PENDING - expected items not yet present (0)` `(none…)` |
| Embedded PDF | 1,967,218 B, sha256 `777d9b17…0ed9c`, byte-identical to `report/Lab2_Report_team12.pdf`; 12 pages |
| Configs | lab2_1: 14 configs × 16 files; lab2_2: 9 configs × 8 files (exact counts) |
| Report assets | 6/6 PNGs byte-identical to current `report/assets/` |
| Workspace cross-check | all 392 workspace-relative manifest sources match current files (0 mismatch); 2 generated files; 3 external `Downloads` originals |

## 1. Integrity, staging and manifests

| Check | Result |
|---|---|
| `testzip()` | `None` — OK |
| 399 entries / 397 payload + 2 manifests | exact — OK |
| Duplicates / traversal / absolute paths / backslashes | 0 / 0 / 0 / 0 — OK |
| Staging dir vs zip | 399/399 equal (0 zip-only, 0 stage-only, 0 content mismatch) — OK |
| `MANIFEST.txt` | 547 lines; 397 payload rows parsed with regex; 397/397 size+sha256 match; identical path set to `manifest.json`; OK |
| `manifest.json` | valid JSON; `files` 397; `totals {payload_files: 397, payload_bytes: 9969749, pending_items: 0}`; `pending: []`; `optional_evidence` 88/88 `included`; 1 benign note (`pipe-nofwd` rtl fill from baseline) — OK |
| Metadata | `team12`, `package Lab2_Report_team12`, `generated_utc 2026-12-16T14:15:51Z`; manifest timestamps consistent with zip local 22:15:50 (UTC+8) — OK |
| Workspace sources | 392/392 workspace-relative manifest `source` files exist and hash-match; remaining: 2 generated (`README.txt`, `GIVEN_SUPPORT_NOTES.txt`) + 3 original `C:/Users/DELL/Downloads/...` files — OK |

## 2. Configs, simulations and synthesis

| Check | Result |
|---|---|
| lab2_1 configs | exactly 14 (`iter-mul1/2/4/8/16/32`, `pipe-alusub`, `pipe-bid`, `pipe-combo`, `pipe-earlyld`, `pipe-fwd`, `pipe-nofwd`, `pipe-nohaz`, `serial`), 16 files each: `rtl/` 9 `.v` + `sim_summary.json`, `sim_cases.csv`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` — OK |
| lab2_1 sims | all 14 `all_passed: true`, 56 cases, 56 PASS each; pipe-fwd mean CPI `3.160133088038037`; pipe-combo `2.824731775`; iter-mul1 `7.817824854` — OK |
| lab2_1 synthesis | all 14 `status: ok`, `timing_met: true`, `eligible: true`, `clock_period_ns: 30.0`; `timing.rpt` reports MET; pipe-alusub `147,743.906 um²` / `32,774` cells / slack `+19.194 ns`; pipe-combo `148,249.758 um²` / `32,996` cells — OK |
| lab2_2 configs | exactly 9 (`P_OC1`, `P_OC2`, `P_OC3`, `P_OC2_TK2`, `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5`, `P_OC3_TK9`, `P_OC3_TK2_OVL`), 8 files each: `conv_accel.v`, `sim.log`, `frame_cycles.txt`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` — OK |
| lab2_2 sims | all 9 `sim.log`: 10 PASS / 0 FAIL, `ALL TEST CASES PASSED (10/10)`; frame cycles: 1710, 1170, 630, 690, 390, 270, 210, 150, 303 respectively — OK |
| lab2_2 synthesis | all 9 `status: ok`, `timing_met: true`, `clock_period_ns: 10.0`; `timing.rpt` reports MET; areas/slacks match manifest (e.g. OVL `33,151.36 um²`, slack `+0.023 ns`; TK9 `95,090.133 um²`, `150` cycles) — OK |
| Deliverable RTL | `lab2_1/rtl/` 6 `.v` byte-identical to `configs/pipe-fwd/rtl/` and `results/lab2_1/rtl_pipe-fwd/` (pipeline `03b0386f…`); `dse_rtl.f` = original workspace `lab2/lab2_1/dse/rtl.f`; `lab2_2/rtl/conv_accel.v` sha `760e008e…` = `rtl_P_OC1` snapshot, contains `parameter integer P_OC = 1` — OK |

## 3. Evidence

### 3.1 Audit report / variant addenda (all four dated 2026-12-16, content verified)

| File | Addendum | Accuracy check |
|---|---|---|
| `lab2_1/audit_report.md` (21,378 B) | `Post-audit addendum (2026-12-16, appended after final packaging)` | F-07 resolved: workspace baseline restored to snapshot `03b0386f…`; matching `sim_pipe-fwd`/`dse_pipe-fwd` `rtl_fingerprint 06bee114…` (verified in zip). No RTL changes for F-01/F-02..F-08. Accurate. |
| `lab2_1/audit_variants.md` (51,756 B) | `Post-audit addendum (2026-12-16, appended at final packaging)` | States 12 audited variants vs final 14; late-arriving `pipe-combo` not in variant audit, reviewed separately, 56/56 PASS mean CPI 2.824732 (verified); N-08/N-10 resolved: all 14 synthesized Genus/GPDK045 at 30 ns, timing-MET, eligible; pipe-alusub `147,743.906 um²`, `32,774` cells, slack `+19.194 ns` (verified). Accurate. |
| `lab2_2/audit_report.md` (31,007 B) | `Post-audit addendum (2026-12-16, appended after DSE sweep completed)` | Report written; all 9 configs complete (10/10 sim, 10 ns synthesis, timing-MET); P_K/OVL variants labeled as separate parameterizations/architectures in report (verified report describes TK/OVL separately); F2 hidden 1×1×1 test `4416` (verified in `results/verify/hidden22/hidden_report.md`); F1/F3/F5-F10 remain. Accurate. |
| `lab2_2/audit_variants.md` (34,446 B) | `Post-audit addendum (2026-12-16, appended at final packaging)` | V3/V4 resolved: all six TK/OVL synthesized at 10 ns timing-MET; slacks/areas match `dse_summary.json` exactly (0.521/0.002/0.000/0.000/0.005/0.023 ns; 30,123.4/39,591.9/58,228.1/95,090.1/25,149.5/33,151.4 um²); V1 stale header comment `default 2*3 = 6 multipliers` confirmed present in P_OC3_TK9 and P_OC2_TK2 RTL, actual defaults 3×9=27 and 2×2=4; V2 OVL freeze path remains untested/documented; all 9 variants 10/10. Accurate. |

### 3.2 difftest2, cleanroom, VCS, waveforms

| Evidence | Check | Result |
|---|---|---|
| `difftest2` | `difftest2_summary.json` (91,458 B) + `.md` (8,836 B): 9 newer variants × 30 programs = 270 comparisons; every `variant_totals` entry `{programs_run: 30, matched: 30, mismatched: 0, base_errors: 0}`; compile OK for base + 9 variants; md verdict `ALL MATCHED` | PASS |
| cleanroom lab2_1 | `summary.json` (66,222 B): 56 cases, 56 PASS, `all_passed: true`, `mean_cpi: 3.160133088038037`; `cases.csv` 57 lines, 56 PASS; README says 56/56, cases.csv byte-identical to baseline | PASS |
| cleanroom lab2_2 | `sim.log` (4,330 B): 10 PASS / 0 FAIL, `ALL TEST CASES PASSED (10/10)`, frame checks 1710/1710/1710 | PASS |
| VCS lab2_1 | `sim_pipe-fwd_vcs/summary.json`: `all_passed: true`, `all_cases_passed: true`, 56/56 PASS, simulator `vcs`, mean CPI `3.160133088038037`; `cases.csv` 57 lines, 56 PASS, text-identical to xrun `pipe-fwd/sim_cases.csv` and cleanroom `cases.csv` | PASS |
| VCS lab2_2 | `vcs_check/sim.log` (1,607 B): 10 PASS / 0 FAIL, `ALL TEST CASES PASSED (10/10)`; `sim_C03_waves.log` (677 B): `TEST CASE C03 PASSED` | PASS |
| VCD headers | all 4 VCDs start with `$date` at byte offset 0: `lab21_04-branch.vcd` `Dec 16, 2026 12:47:08` (xmsim 21.09-s013), `lab21_05-loop.vcd` `12:52:35`, `lab21_12-copy.vcd` `12:47:15`, `lab22_C03.vcd` `Wed Dec 16 12:48:33 2026` (VCS Q-2020.03-SP2-7_Full64) | PASS |
| Waveform README byte sizes | `lab21_04-branch.vcd` 1,447,607; `lab21_05-loop.vcd` 1,181,675; `lab21_12-copy.vcd` 263,724; `lab22_C03.vcd` 736,564; `wave_lab21_branch.png` 288,173; `wave_lab21_mem.png` 506,560; `lab22_wave_C03.png` 478,083 — all match actual files (lab22_C03 size/md5 `d0f2e98590dbb0bd4678dd296baf473c` stated in `lab2_2/vcs_check/README.txt`, not in `waveforms/README.txt`) | PASS with NOTE R2 |
| Waveform README script/dims rows | `report/vcd_plot_lab22.py` 34,439 B (889 lines) matches actual; `report/vcd_plot_lab21.py` README says 34,737 B (791 lines) vs actual 34,804 B (791 lines) — stale byte count; `wave_lab21_mem.png` README says 2400×1813 vs actual 2400×1812 — 1 px stale; other PNG dims match (2400×1187, 2550×1729) and DPI 150 | MINOR R1 |
| Report assets | 6/6 equal to current `report/assets/`: `fig_lab21_cpi_cases.png` 76,108; `fig_lab21_pareto.png` 78,957; `fig_lab22_pareto.png` 84,984; `lab22_wave_C03.png` 478,083; `wave_lab21_branch.png` 288,173; `wave_lab21_mem.png` 506,560 (all sha256 equal) | PASS |

## 4. Root `README.txt` accuracy and stale-string scan

| README statement | Actual zip / report | Verdict |
|---|---|---|
| PDF 12 pages, Chinese | 1,967,218 B, 12 pages, Chinese title | OK |
| `lab2_1/rtl/` 6 student modules (`pipeline/if/id/ex/mem/wb`) + `dse_rtl.f` (unchanged given) + `GIVEN_SUPPORT_NOTES.txt` (generated hash notes) | 8 files exactly; `dse_rtl.f` sha `2342b07e…`; GIVEN_SUPPORT_NOTES dated `Generated (UTC): 2026-12-16T14:15:50Z`, stated hashes match workspace givens (`1b83b2e1…`, `c2b46862…`, `36ee837a…`, `4a241796…`, `2342b07e…`) — **v4 wording nit M3 fixed** | OK |
| `lab2_1/configs/<cfg>/` 14 DSE configs, `rtl/` 9 `.v`, `sim_summary.json`, `sim_cases.csv`, `dse_summary.json/.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` | exactly those 14, 16 files each; no mention of `sim_summary.csv` anywhere in zip (0 hits) | OK |
| `lab2_2/rtl/` `conv_accel.v` (final P_OC=1), `run_conv.f`, `dse_rtl.f` | 3 files present; conv_accel `760e008e…` with `P_OC = 1`; `.f` files match originals | OK |
| `lab2_2/configs/<cfg>/` 9 configs with 8 files each | exact set and file list match | OK |
| `EVIDENCE_OPTIONAL/` description | audit addenda present in both reports and both variants (v4 M1/M2 fixed); cleanrooms, VCS, difftest/difftest2, 4 VCDs + README, 6 PNGs present | OK |
| Key results lab2_1 | 56/56, CPI `3.160133088`; 14 synth at 30 ns all MET; pipe-combo `2.824732` / `148,249.8`; iter-mul1 `141,910.8`; Pareto 7 = {iter-mul1, iter-mul2, iter-mul4, iter-mul8, iter-mul16, pipe-alusub, pipe-combo} recomputed | OK |
| Key results lab2_2 | 10/10; 1710/1710/1710; 9 synth at 10 ns all MET; TK9 150 cycles; OVL 303 / `33,151.4`; Pareto 8 recomputed | OK |
| Quick-start hints | lab2_1 overlay 6 `.v` over `verilog/`, `make xrun` 56/56 CPI 3.160133088; lab2_2 overlay `conv_accel.v` over `src/`, `make xrun` 10/10 1710; synth pointer to report §4.2 matches HTML §4.2 commands (`make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'`; lab2_2 `make dse DSE_ARGS='--name P_OC1'`); v4 N1 fixed by explicit `SIM_SUMMARY` note | OK (NOTE R4) |

Stale/contradictory string scan (388 text files in zip: `.md/.txt/.json/.csv/.v/.s/.py/.f/.log/.rpt/.html/.xml/.hex/.mem`):

| Pattern | Hits | Assessment |
|---|---|---|
| `teamXX` / `TeamXX` | 0 | clean |
| `待补` / `待定` / `待完成` / `TODO` / `TBD` / `FIXME` / `XXX` | 0 | clean |
| `3,197,746` / `3,197` (old zip size) | 0 | clean |
| `394 条目` / `394 entries` | 0 | clean |
| `1,569,913` | 0 | clean |
| `sim_summary.csv` | 0 | clean |
| `placeholder` / `PENDING.txt` | 1 (`MANIFEST.txt:10` static layout text "PENDING.txt placeholder if not yet produced") | NOTE R3 (cosmetic; no file exists, pending=0) |
| `pending` (case-insensitive) | 134 | all benign/context: RTL `imem_fill_pending` (configs + difftest snapshots), "pending load/fill/bank" in audit body, lab2_2 post-audit note/addendum explicitly superseding "pending" notes, `manifest.json` `"pending": []` / `pending_items: 0`, `MANIFEST.txt` `PENDING ... (0)`, README `PENDING count: 0` |

Personal paths / secrets:

- Personal/host paths present: `C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab`, `C:/Users/DELL/Downloads/lab2/lab2`, `/home/s2400012891`, `~/ai-design-2026/lab2/...`, `10.129.70.17:11136` — acceptable provenance/reproduction context.
- Secrets: none found. No emails, API keys, private keys, or credentials; the word `password` appears only as "passwordless ssh" in the clean-room README.

## Issue List

### BLOCKER — 0
### MAJOR — 0

### MINOR

- **R1 — `EVIDENCE_OPTIONAL/waveforms/README.txt` has two stale metadata fields (workspace copy).**
  - Line 67: `report/vcd_plot_lab21.py 34737 (791 lines)` vs actual current `report/vcd_plot_lab21.py` **34,804 B** (line count 791 is correct; `vcd_plot_lab22.py` 34,439 B / 889 lines is correct).
  - Line 70: `report/assets/wave_lab21_mem.png 506560 (2400 x 1813 px, 150 dpi)` vs actual PNG **2400×1812** (byte size 506,560 and DPI 150 are correct).
  All listed VCD/PNG **byte sizes** match actual files, and the drift is in the workspace evidence note itself (manifest source hash matches), not introduced by packaging. Evidence-only; deliverables unaffected.

### NOTE (informational / cosmetic)

- **R2 — `waveforms/README.txt` does not enumerate `lab22_C03.vcd`.** The README is titled lab2_1-scoped; `lab22_C03.vcd` (736,564 B, md5 `d0f2e98590dbb0bd4678dd296baf473c`) is documented with matching size/md5 in `lab2_2/vcs_check/README.txt` and listed in both manifests. The README also refers to workspace-relative paths (`results/vcd/...`, `report/...`) rather than packaged `EVIDENCE_OPTIONAL/...` paths; the manifest records the source→package mapping. Documentation seam only.
- **R3 — `MANIFEST.txt` layout header retains boilerplate line** `Lab2_Report_team12.pdf report PDF (PENDING.txt placeholder if not yet produced)`. No `PENDING.txt` exists in the zip; `manifest.json` `pending: []`, `pending_items: 0` and `MANIFEST.txt` `PENDING ... (0)` confirm nothing is missing. Same as v4 N4; harmless template text.
- **R4 — Root README quick-start `Other DSE configs: overlay the config's rtl files and repeat.`** is slightly loose for lab2_2 (the only config RTL is `configs/<cfg>/conv_accel.v`, no `rtl/` subdir). The same README points to report §4.2 for exact commands, which match HTML §4.2 (and lab2_1 `SIM_SUMMARY` requirement is now explicitly noted, fixing v4 N1). Cosmetic.

## v4 Issue Disposition

- v4 M1 (`lab2_1/audit_variants.md` stale, no addendum, missing `pipe-combo`) — **fixed**: dated post-audit addendum covers `pipe-combo` review/56 PASS and all-14 30 ns synthesis; lab2_1 audit addendum also addresses baseline restoration.
- v4 M2 (`lab2_2/audit_variants.md` stale, no addendum) — **fixed**: dated addendum records TK/OVL synthesis results (V3/V4 resolved) and V1/V2 status; numbers match `dse_summary.json`.
- v4 M3 (README called `GIVEN_SUPPORT_NOTES.txt` an unchanged given file) — **fixed**: now `GIVEN_SUPPORT_NOTES.txt (generated hash notes for the given support files)`; file is dated/generated and hashes match.
- v4 N1 (README synthesis command omitted `SIM_SUMMARY`) — **fixed**: README now notes `lab2_1 needs SIM_SUMMARY=<run>/summary.json`.
- v4 N2 (README claimed addenda for variant audits) — **fixed**: both variant audits now carry addenda.
- v4 N3 (README "overlay config's rtl files" loose for lab2_2) — persists as NOTE R4.
- v4 N4 (`MANIFEST.txt` static `PENDING.txt` layout line) — persists as NOTE R3.
