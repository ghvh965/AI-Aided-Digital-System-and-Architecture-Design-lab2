# lab2_1 Per-Config Deliverables Audit — `submission/Lab2_Report_team12.zip`

- Date: 2026-12-16 (local workspace audit, read-only; no git, no workspace files modified)
- Artifact audited: `submission/Lab2_Report_team12.zip` (3,159,799 bytes, 389 file entries, `zipfile.testzip() == None`, no duplicate entry names)
- Cross-checked against: `submission/Lab2_Report_team12/` staging dir, `results/lab2_1/{sim,dse}_<cfg>/`, `results/lab2_1/rtl_pipe-fwd/`, `configs/lab2_1/<cfg>/`, `report/lab2_report.html`, `report/package_submission.py`, zip `manifest.json` / `MANIFEST.txt`
- Method: Python `zipfile` + `json` + `hashlib.sha256` + `csv` (in-memory only)

## 1. Packager naming convention (actual zip layout)

Every one of the 14 expected configs exists at `Lab2_Report_team12/lab2_1/configs/<cfg>/`
(14/14 config dirs present; no extra config dirs, no missing configs).

| Workspace source | Zip path under `lab2_1/configs/<cfg>/` |
|---|---|
| `results/lab2_1/sim_<cfg>/summary.json` | `sim_summary.json` |
| `results/lab2_1/sim_<cfg>/cases.csv` | `sim_cases.csv` |
| `results/lab2_1/dse_<cfg>/summary.json` | `dse_summary.json` |
| `results/lab2_1/dse_<cfg>/summary.csv` | `dse_summary.csv` |
| `results/lab2_1/dse_<cfg>/run_manifest.json` | `run_manifest.json` |
| `results/lab2_1/dse_<cfg>/area.rpt`, `timing.rpt` | `area.rpt`, `timing.rpt` (same names) |
| `results/lab2_1/rtl_pipe-fwd/*.v` (pipe-fwd) or `configs/lab2_1/<cfg>/*.v` | `rtl/<module>.v` (9 files) |

Layout is uniform: each config dir has exactly **16 files** = 7 top-level + 9 RTL (`cachemem.v, ex_stage.v, icache.v, id_stage.v, if_stage.v, mem_stage.v, pipeline.v, regfile.v, wb_stage.v`).
Total lab2_1/configs payload = 224 files, 1,821,130 bytes; largest single file 67,020 bytes (`pipe-fwd/sim_summary.json`). Extensions in config dirs: `.v` 126, `.json` 42, `.csv` 28, `.rpt` 28 — no logs, build outputs, VCDs, binaries, or unexpected names.

Top-level `lab2_1/rtl/` additionally contains the 6 final student modules (`pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v`, all sha256 == baseline `results/lab2_1/rtl_pipe-fwd/`), `dse_rtl.f` (sha256 `2342b07e...` == `run_manifest.json` input `dse/rtl.f`), and `GIVEN_SUPPORT_NOTES.txt`. Given support files (`regfile.v, icache.v, cachemem.v, sys_defs.vh`) are intentionally not duplicated at top level; the note states this and its sha256 claims match the zip/workspace (`regfile.v 1b83b2e1...`, `icache.v c2b46862...`, `cachemem.v 36ee837a...`, `sys_defs.vh 4a241796...`).

## 2. Per-config verification table

Legend — RTL: `9` = 9/9 RTL files present; `cfg` = sha256 equals `configs/lab2_1/<cfg>/<file>`; `base` = equals `results/lab2_1/rtl_pipe-fwd/<file>`; `fill8` = pipe-nofwd's 8 unmodified files taken from baseline snapshot. sim ok = JSON parses, `all_cases_passed=true`, `all_passed=true`, `test_count=56`, `len(cases)=56`, all case `passed=true`, numeric `mean_cpi`; dse ok = JSON parses, `status=ok`, `eligible=true`, `timing_met=true`, numeric `cell_area_um2`, `functional_test=passed_56_of_56`, DSE `mean_cpi` == sim `mean_cpi`; csv/manifest = `dse_summary.csv` row fields match JSON + `run_manifest.json` parses and `rtl_files`/order match `dse_rtl.f` + 11 `input_files`; hash match = 9/9 zip RTL files match workspace config snapshot (or baseline / documented baseline fill), and manifest/sim `input_files` sha256 match zip RTL files; fp/self = recomputed `rtl_fingerprint` from manifest `input_files` == sim == dse == manifest, `simulation_summary_sha256` == sha256(zip `sim_summary.json`) == manifest `simulation_summary.sha256`, `validation_fingerprint` consistent; rep = matches `report/lab2_report.html` table (CPI 6dp, area 1dp, cells, slack, MET).

| cfg | rtl files | sim summary ok | dse summary ok | csv/manifest | hash match | notes |
|---|---|---|---|---|---|---|
| pipe-fwd | 9/9 (9 base; workspace configs/ has no pipe-fwd dir, baseline snapshot `rtl_pipe-fwd` used) | OK: 56/56, CPI 3.160133088038037 | OK: area 150491.32, cells 34294, slack 18.944, MET | OK (1 data row; manifest 11 inputs, order OK) | 9/9 base; inp OK | fp 06bee114...; self OK; rep OK |
| pipe-nofwd | 9/9 (1 cfg `pipeline.v` + 8 baseline fill) | OK: 56/56, CPI 3.5458507843832296 | OK: area 148890.615, cells 33604, slack 19.931, MET | OK (manifest 11 inputs, order OK) | 1 cfg + 8 baseline-fill OK; inp OK | baseline fill documented in `manifest.json` notes; fp self OK; rep OK |
| pipe-alusub | 9/9 (9 cfg) | OK: 56/56, CPI 3.160133088038037 | OK: area 147743.906, cells 32774, slack 19.194, MET | OK | 9/9 cfg; inp OK | CPI ties baseline (area-only optimization, expected); fp self OK; rep OK |
| pipe-nohaz | 9/9 (9 cfg) | OK: 56/56, CPI 3.0973296658432132 | OK: area 150444.15, cells 34254, slack 18.916, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| pipe-bid | 9/9 (9 cfg) | OK: 56/56, CPI 3.0564541642784797 | OK: area 150440.969, cells 34239, slack 11.773, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| pipe-earlyld | 9/9 (9 cfg) | OK: 56/56, CPI 2.9666991483607688 | OK: area 150775.779, cells 34406, slack 18.039, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| pipe-combo | 9/9 (9 cfg) | OK: 56/56, CPI 2.824731775204645 | OK: area 148249.758, cells 32996, slack 12.356, MET | OK | 9/9 cfg; inp OK | lowest CPI config (rank 1); fp self OK; rep OK |
| serial | 9/9 (9 cfg) | OK: 56/56, CPI 4.996969954025212 | OK: area 145943.806, cells 32544, slack 17.571, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| iter-mul1 | 9/9 (9 cfg) | OK: 56/56, CPI 7.817824853556272 | OK: area 141910.848, cells 31388, slack 19.352, MET | OK | 9/9 cfg; inp OK | highest CPI / min area; fp self OK; rep OK |
| iter-mul2 | 9/9 (9 cfg) | OK: 56/56, CPI 5.42522650072754 | OK: area 142421.001, cells 31479, slack 19.336, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| iter-mul4 | 9/9 (9 cfg) | OK: 56/56, CPI 4.228927324313173 | OK: area 143467.196, cells 31775, slack 19.356, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| iter-mul8 | 9/9 (9 cfg) | OK: 56/56, CPI 3.6307777361059905 | OK: area 144848.474, cells 32208, slack 19.354, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| iter-mul16 | 9/9 (9 cfg) | OK: 56/56, CPI 3.3473055811729924 | OK: area 146476.044, cells 32663, slack 19.361, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |
| iter-mul32 | 9/9 (9 cfg) | OK: 56/56, CPI 3.254401350040793 | OK: area 149609.926, cells 33493, slack 19.331, MET | OK | 9/9 cfg; inp OK | fp self OK; rep OK |

All 14 configs: PASS on every column. 5/5 expected top-level names present in every dir; 0 missing, 0 extra, 0 duplicated.

## 3. Cross-file and cross-artifact consistency (all 14/14)

- **Sim ↔ zip RTL**: `sim_summary.json.input_files` (11 records) hashes match the 9 zip RTL files for all configs; `mean_cpi` recomputed from the 56 `cases[*].cpi` entries equals reported `mean_cpi` exactly (difference 0.0e+00); `sim_cases.csv` has 56 rows with the same case order/fields.
- **DSE ↔ sim**: `dse_summary.json.mean_cpi == sim_summary.json.mean_cpi`; `dse_summary.simulation_summary_sha256 == sha256(zip sim_summary.json) == run_manifest.simulation_summary.sha256`; `comparison_fingerprint` identical across all 14 (`93bc6179...`); `validation_fingerprint` identical across all 14 (`bedbd8b4...`).
- **Fingerprints**: recomputing `rtl_fingerprint = sha256(json.dumps(input_files, sort_keys=True, separators=(",",":")))` from each `run_manifest.json` reproduces `run_manifest.rtl_fingerprint == dse_summary.rtl_fingerprint == sim_summary.rtl_fingerprint` for 14/14; 14 distinct fingerprints (no aliasing).
- **CSV ↔ JSON**: each `dse_summary.csv` (header + 1 row) matches JSON on `name, cell_count, cell_area_um2, worst_slack_ns, timing_met, mean_cpi, eligible`.
- **Manifest ↔ run**: `run_manifest.conditions.clock_period_ns == dse_summary.clock_period_ns == 30.0`; `created_utc` matches timestamp embedded in `dse_summary.run_directory`; `rtl_files` list equals `dse_rtl.f` entries in order.
- **Raw reports ↔ summaries**: each `area.rpt` contains the exact `cell_area_um2` value; each `timing.rpt` contains `Slack:=` equal to `round(worst_slack_ns*1000)` ps and `MET` (e.g. pipe-fwd `18.944 ns -> 18944`).
- **Report table**: zip sim CPI (6dp), dse area (1dp), cell_count, worst_slack, MET match `report/lab2_report.html` for all 14 rows.
- **Ranking sanity**: lowest mean CPI = **pipe-combo 2.824732** (2nd pipe-earlyld 2.966699; highest iter-mul1 7.817825); smallest area = iter-mul1 141,910.8 um² (largest pipe-earlyld 150,775.8 um²). pipe-fwd and pipe-alusub tie at CPI 3.160133088038037, consistent with pipe-alusub being an area-only ALU-sharing change with identical cycle behavior.
- **Workspace / staging identity**: all 224 config payload files, and in fact all 389 zip entries, are byte-identical (sha256) to `submission/Lab2_Report_team12/` staging dir and to the corresponding workspace `results/lab2_1/...`, `configs/lab2_1/...`, `report/...` sources. Zip `manifest.json` lists 387 payload files with zero sha256/size mismatches (only `manifest.json` and `MANIFEST.txt` are unlisted, as expected); `pending` is empty (0 items); manifest `totals.payload_files = 387`.
- **Stale content / naming**: no `teamXX` or old team id tokens anywhere in the zip; only 8 occurrences of `team12` (4 in `manifest.json`, 4 in `MANIFEST.txt`); none in any lab2_1 config payload. No duplicate zip entries, no directory traversal entries.
- **Optional evidence (not a config)**: `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs/summary.json` (VCS cross-check) is 56/56, `all_cases_passed=true`, mean_cpi 3.160133088038037, `rtl_fingerprint 06bee114...` — consistent with pipe-fwd; kept outside `configs/` as intended.

## 4. Findings

- **BLOCKER: 0. MAJOR: 0.** No missing per-config RTL, sim summary, DSE summary/csv, or run_manifest; no hash mismatch, no fingerprint inconsistency, no stale `teamXX`, no duplicate/extra/unexpected files, no oversized artifacts.
- **INFO-1 (baseline fill note placement)**: `pipe-nofwd` has only `pipeline.v` in `configs/lab2_1/pipe-nofwd/`; the other 8 RTL files in the zip are baseline `rtl_pipe-fwd` copies. This is explicitly documented in zip `manifest.json` → `notes` ("lab2_1/pipe-nofwd: rtl/ filled from baseline results/lab2_1/rtl_pipe-fwd for ...") and `manifest.json` → `lab2_1.configs.pipe-nofwd.rtl_fallback_from_baseline`, and all 9 files hash-match the expected sources. The note is not repeated inside `configs/pipe-nofwd/` or `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` (the latter covers only the given support modules regfile/icache/cachemem/sys_defs); a TA reading only the config dir would need `manifest.json` to see the fill provenance. Traceability-only; no action required for completeness.
- **INFO-2 (top-level `lab2_1/rtl/` has 6 of 9 modules by design)**: `regfile.v`, `icache.v`, `cachemem.v` (+ `sys_defs.vh`) are course-given and intentionally not duplicated at `lab2_1/rtl/`; this is documented in `GIVEN_SUPPORT_NOTES.txt` with verified sha256 values, and every config dir under `lab2_1/configs/<cfg>/rtl/` carries the full 9-file set. Reproducible given the original lab2_1 package, as the note states.
- **INFO-3 (`library_reused` flag)**: `dse_summary.json.library_reused = true` for pipe-nofwd, iter-mul1, iter-mul2, iter-mul32 (false for the other 10). This mirrors the workspace/server DSE summaries byte-for-byte and does not affect eligibility/timing/area values; noted only for completeness.
- **INFO-4 (workspace-only files not packaged)**: workspace `configs/lab2_1/<cfg>/design_note.md` (for pipe-alusub/nohaz/bid/earlyld/combo/serial) and `dse_pipe-fwd|nofwd/gates.rpt` are not included in config dirs — packager convention includes only RTL sources + summaries + manifest + area/timing reports. Not required by the TA deliverable spec and consistent with the allowed-file-types constraint (no `.md` files in config dirs).
- **INFO-5 (size)**: largest lab2_1 config entry is 67 KB (`sim_summary.json` contains 56 per-case records + 284 validation-input records); whole zip is 3.16 MB (dominated by `EVIDENCE_OPTIONAL` waveforms and the PDF). No huge logs/build outputs in config dirs.

## 5. Verdict

**PASS** — All 14 expected lab2_1 configs (`pipe-fwd, pipe-nofwd, pipe-alusub, pipe-nohaz, pipe-bid, pipe-earlyld, pipe-combo, serial, iter-mul1/2/4/8/16/32`) are present in `submission/Lab2_Report_team12.zip` with a complete, reproducible 9-file RTL set, a full 56/56 sim summary (with mean CPI), a complete DSE summary JSON (`eligible=true`, `timing_met=true`, numeric `cell_area_um2`) + `dse_summary.csv` + `run_manifest.json`, all mutually hash/fingerprint-consistent, matching the report table and workspace results byte-for-byte. Ranking sanity holds (lowest CPI = pipe-combo 2.824732). No blockers or majors; only traceability-style INFO observations above.
