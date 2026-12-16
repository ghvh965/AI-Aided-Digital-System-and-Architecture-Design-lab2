# Zip / Submission Package Audit — `Lab2_Report_team12`

- Date (local): 2026-12-16
- Auditor: verification agent (read-only audit; no git, no modification of submission files)
- Target zip: `submission/Lab2_Report_team12.zip` (3,159,799 bytes = 3.01 MiB / 3.16 MB)
- Target staging: `submission/Lab2_Report_team12/` (389 files, 8,971,416 bytes)
- Reference report: `report/Lab2_Report_team12.pdf`
- Method: Python `zipfile` / `hashlib` / `json` / `csv` (full CRC + decompress of every entry, full sha256 recomputation)

## Verdict

**PASS (clean, complete, reproducible) — 1 minor optional-evidence defect, no required-payload defects.**

- Required payload is complete (all 14 lab2_1 configs, all 9 lab2_2 configs, final RTL, filelists, PDF, manifests), internally consistent, and hash-verified.
- Zip, staging tree and `report/Lab2_Report_team12.pdf` are byte-consistent; MANIFEST hashes/sizes verify 387/387; no prohibited/junk items; no file > 5 MB; no leftover `teamXX`/PENDING references.
- One optional-evidence defect: two VCDs under `EVIDENCE_OPTIONAL/waveforms/` have a stray `ls -l`-style line prepended before their VCD header (invalid VCD for strict parsers, leaks the XLab UID/path, and drifted from the workspace source). Required payload is unaffected.
- Fixes required before submission: **none** for the graded payload. Recommended (optional, cosmetic/evidence hygiene): strip the stray first line of those two VCDs, regenerate `MANIFEST.txt`/`manifest.json`, rebuild the zip and keep staging in sync (see Findings F1).

## Snapshot Metrics

| Item | Value |
|---|---|
| Zip file size | 3,159,799 bytes (3.01 MiB; matches expected ~3.0–3.2 MB) |
| Zip entries | 389 file entries, 0 directory entries, 0 duplicates, no zip comment |
| Payload files (hashed) | 387 (expected ~387) |
| Payload uncompressed bytes | 8,756,705 (per manifest; equals sum of manifest sizes) |
| Total uncompressed bytes (incl. 2 manifests) | 8,971,416 |
| Compression | deflate; all entries same timestamp 2026-12-16 21:30:40; mode 0666 |
| CRC / decompress | `testzip()` = None; all 389 entries read and decompressed OK |
| Staging files / bytes | 389 / 8,971,416 (set-equal and byte-identical to zip content) |
| Zip top-level layout | single top-level folder `Lab2_Report_team12/` |
| PDF | 1,559,561 bytes; sha256 `773bab714895d40842ebd2f493632f350607c23793b3c349358e1a0f4c04fda8`; 12 pages; not encrypted; contains “Team 12”/team12, no `teamxx` |
| Empty files / empty dirs | none |
| Largest file | `Lab2_Report_team12.pdf` 1,559,561 B; largest VCD 1,447,607 B; none > 5 MB |

### Size by group (uncompressed / compressed)

| Group | Files | Bytes | Zip bytes |
|---|---:|---:|---:|
| Lab2_Report_team12.pdf | 1 | 1,559,561 | 1,246,398 |
| lab2_1/rtl | 8 | 36,638 | 7,779 |
| lab2_1/configs (14 configs × 16 files) | 224 | 1,821,130 | 423,956 |
| lab2_2/rtl | 3 | 8,009 | 2,052 |
| lab2_2/configs (9 configs × 8 files) | 72 | 275,232 | 67,839 |
| MANIFEST.txt + manifest.json | 2 | 214,711 | 36,904 |
| EVIDENCE_OPTIONAL (optional) | 79 | 5,056,135 | 1,298,113 |
| **Total** | **389** | **8,971,416** | **3,083,041** |

## Check 1 — Layout / Completeness

| Expected item | Result | Evidence |
|---|---|---|
| Report PDF at package root | PASS | `Lab2_Report_team12/Lab2_Report_team12.pdf` inside the archive (package root = staging root); 12-page PDF, byte-identical to `report/Lab2_Report_team12.pdf` |
| lab2_1/rtl: 6 student modules + dse_rtl.f | PASS | `if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v, pipeline.v, dse_rtl.f, GIVEN_SUPPORT_NOTES.txt` (8 files); `dse_rtl.f` byte-identical to original `lab2_1/dse/rtl.f`; final RTL byte-identical to `configs/pipe-fwd/rtl/` |
| lab2_1/configs: 14 configs | PASS | iter-mul1/2/4/8/16/32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd, pipe-nofwd, pipe-nohaz, serial — 14/14 present, 16 files each |
| lab2_1 per-config artifacts | PASS | every config has `rtl/` (9 `.v`: 6 student + regfile.v, icache.v, cachemem.v), `sim_summary.json`, `sim_cases.csv`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` |
| lab2_2/rtl: conv_accel.v, run_conv.f, dse_rtl.f | PASS | all 3 present; `run_conv.f` and `dse_rtl.f` byte-identical to original package files; `conv_accel.v` = canonical P_OC1 (identical to `configs/P_OC1/conv_accel.v`) |
| lab2_2/configs: 9 configs | PASS | P_OC1, P_OC2, P_OC3, P_OC3_TK2/TK3/TK5/TK9, P_OC2_TK2, P_OC3_TK2_OVL — 9/9 present, 8 files each |
| lab2_2 per-config artifacts | PASS | each config has `conv_accel.v`, `sim.log`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `frame_cycles.txt`, `area.rpt`, `timing.rpt` |
| EVIDENCE_OPTIONAL/ | PASS | 79 files: audit reports, difftest, VCS cross-check, report assets, waveforms, READMEs |
| MANIFEST files | PASS | `MANIFEST.txt` (528 lines, layout documented) + `manifest.json` (schema 1; `pending: []`) |

### Artifact self-consistency (all 23 configs)

lab2_1 (14/14 OK):
- `sim_summary.json`: `all_passed=true`, `test_count=56`, 56/56 rows PASS in `sim_cases.csv`, `mean_cpi` equals the arithmetic mean of the 56 case CPIs.
- `dse_summary.json`: `status=ok`, `functional_test=passed_56_of_56`, `mean_cpi` identical to sim, `clock_period_ns=30.0`, `timing_met=true`, `worst_slack_ns>=0`, `eligible=true`.
- `dse_summary.json:simulation_summary_sha256` equals sha256 of packaged `sim_summary.json`; `rtl_fingerprint` identical across sim / dse / `run_manifest.json`.
- `run_manifest.json:input_files` sha256 match all 9 packaged `rtl/*.v`, the packaged `dse_rtl.f`, and original `sys_defs.vh`.
- `area.rpt` top-level cell count/area and `timing.rpt` Path 1 (MET, ps) match `dse_summary.json`/`.csv` exactly; all 14 timing reports MET at 12356–19931 ps slack.
- Fingerprints identical across all 14 configs (1 distinct `validation_fingerprint`, 1 distinct `comparison_fingerprint`).

lab2_2 (9/9 OK):
- `sim.log`: 10 `[PASS]`, 0 `[FAIL]`, `ALL TEST CASES PASSED (10/10)` in each.
- `dse_summary.json`: `status=ok`, `clock_period_ns=10.0` (matches `run_manifest.json`), `timing_met=true`, `worst_slack_ns>=0`, `cell_area_um2>0`, `functional_params` = default 5×6×2→3, 3×3, stride 1, pad 1; `run_manifest.json` carries the same params and 10 ns clock.
- `frame_cycles.txt` three frames + average equal the `[FRAME] C09 frame 1 / C10 frame 1 / C10 frame 2` values in `sim.log` (P_OC1 1710, P_OC2 1170, P_OC2_TK2 690, P_OC3 630, P_OC3_TK2 390, P_OC3_TK2_OVL 303, P_OC3_TK3 270, P_OC3_TK5 210, P_OC3_TK9 150 cycles).
- `run_manifest.json` `src/conv_accel.v` sha256 equals packaged `conv_accel.v`; `area.rpt`/`timing.rpt` match `dse_summary.json`/`.csv`; 9 distinct `conv_accel.v` contents across the 9 configs.

## Check 2 — Manifest / Integrity

| Check | Result | Detail |
|---|---|---|
| Every staging file listed in manifest with matching sha256/size | PASS | 387/387 payload files: recomputed sha256 and size match `manifest.json` and `MANIFEST.txt`; no missing, no extra, no mismatches |
| `MANIFEST.txt` set == `manifest.json` set, hashes agree | PASS | 387 = 387; 0 hash/size disagreements between the two manifests |
| Manifest self-exclusion | PASS | `MANIFEST.txt` and `manifest.json` excluded from hashed list (documented in policy) |
| `manifest.json` totals | PASS | `payload_files=387`, `payload_bytes=8,756,705`, `pending_items=0`; sum of listed sizes equals `payload_bytes` |
| Zip entries == staging tree | PASS | archive entries = `Lab2_Report_team12/` + staging-relative path; set-equal (389 = 389), every entry byte-identical to staging file; staging has no stale/extra files, no empty dirs |
| Report PDF in zip == `report/Lab2_Report_team12.pdf` == staging PDF | PASS | sha256 `773bab7148…4c04fda8`, 1,559,561 bytes, identical all three places |
| No PENDING.txt | PASS | none in zip/staging; manifest `pending: []`, MANIFEST.txt line 49–51 “(none - all expected items present)” |
| No leftover `teamXX`/other-team references | PASS | all file names/paths contain only `team12`; text scan finds only `team12` (the single regex “team-not-12” hit is the JSON key `"team": "team12"`); no `teamxx` placeholder (also checked PDF text) |
| Manifest source provenance | PASS with 2 drift notes | 384/387 `source` entries hash-verify on the workspace/original package; 1 is generated (`lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`, source recorded as “generated by report/package_submission.py”); 2 are the drifted VCDs in F1 |

## Check 3 — Cleanliness

| Prohibited / junk pattern | Hits |
|---|---|
| `build/` | 0 |
| `golden_result` | 0 |
| `*.daidir` | 0 |
| `csrc/` | 0 |
| `xcelium.d` | 0 |
| `simv` | 0 |
| `__pycache__` / `*.pyc` | 0 |
| `pandas/golden`, `obj_dir` | 0 |
| `.git/`, `.gitignore`, `.DS_Store`, `PENDING*`, editor/temp files (`*.swp`, `*~`, `*.tmp`, `*.bak`), `*.fsdb`, `*.vpd`, `*.key` | 0 |
| `genus.log` / `irun.log` / large logs | 0 genus/irun logs; 11 `.log` files total, all small: 9 config `sim.log` (3,439–4,391 B) + 2 evidence logs (677 / 1,607 B) |
| `*.vcd` > 5 MB | 0 (4 VCDs, all optional evidence: 1,447,607 / 1,181,835 / 736,564 / 263,883 B; manifest policy `vcd_max_bytes=5,242,880`) |
| Any file > 5 MB | 0 (largest is the 1.56 MB report PDF) |

Staging vs zip staleness: staging (389 files) and zip (389 entries) have identical path sets and identical bytes for every file — no stale files on either side.

Files > 200 KB (all expected, all under 5 MB):
- `Lab2_Report_team12.pdf` 1,559,561
- `EVIDENCE_OPTIONAL/waveforms/lab21_04-branch.vcd` 1,447,607
- `EVIDENCE_OPTIONAL/waveforms/lab21_05-loop.vcd` 1,181,835 (see F1)
- `EVIDENCE_OPTIONAL/waveforms/lab22_C03.vcd` 736,564
- `EVIDENCE_OPTIONAL/report_assets/lab22_wave_C03.png` 299,269
- `EVIDENCE_OPTIONAL/report_assets/wave_lab21_mem.png` 276,063
- `EVIDENCE_OPTIONAL/waveforms/lab21_12-copy.vcd` 263,883 (see F1)

## Check 4 — Workspace Hash Match (configs / results)

| Config | RTL vs `configs\...\<cfg>\` | sim_summary / sim_cases / sim.log | dse summary (.json/.csv) + run_manifest |
|---|---|---|---|
| lab2_1 / pipe-combo | 9/9 MATCH | MATCH | MATCH |
| lab2_1 / pipe-fwd | 9/9 MATCH (from `results\lab2_1\rtl_pipe-fwd`) | MATCH | MATCH |
| lab2_1 / iter-mul1 | 9/9 MATCH | MATCH | MATCH |
| lab2_1 / serial | 9/9 MATCH | MATCH | MATCH |
| lab2_1 / pipe-nofwd | 1/1 MATCH (`pipeline.v`; other 8 from baseline, disclosed) | MATCH | MATCH |
| lab2_2 / P_OC3_TK2_OVL | 1/1 MATCH | MATCH (`sim.log`) | MATCH |
| lab2_2 / P_OC1 | 1/1 MATCH | MATCH | MATCH |
| lab2_2 / P_OC2_TK2 | 1/1 MATCH | MATCH | MATCH |
| lab2_2 / P_OC3_TK9 | 1/1 MATCH | MATCH | MATCH |

Extended to all configs:
- lab2_1: all 14 configs' packaged `rtl/*.v` hash-match workspace `configs\lab2_1\<cfg>\*.v` (13 configs with 9 files each; pipe-nofwd has only `pipeline.v` in workspace configs, 1/1 match).
- lab2_2: all 9 configs' packaged `conv_accel.v` hash-match workspace `configs\lab2_2\<cfg>\conv_accel.v`.
- Given-support immutability: `regfile.v`, `icache.v`, `cachemem.v` identical to the original course package in all 14 lab2_1 config snapshots; `run_conv.f`, `dse_rtl.f` (lab2_1 and lab2_2) identical to the original package files; `sys_defs.vh` is unchanged in the original package and is referenced by `run_manifest.json` input hashes (`sys_defs.vh` is not duplicated in the zip, as documented in `GIVEN_SUPPORT_NOTES.txt`).
- Manifest provenance: 384/387 source hashes re-verified on workspace; remaining 1 generated + 2 drifted VCDs (F1).

## Check 5 — Naming / Documentation

| Aspect | Result |
|---|---|
| Layout documentation inside zip | PASS — no separate README at package root, but `MANIFEST.txt` “Layout” section + `manifest.json` document every subtree; `EVIDENCE_OPTIONAL` has its own `README.txt` files; acceptable per audit criteria |
| Character set | PASS — all 389 paths are ASCII `[A-Za-z0-9._/-]`; no spaces, no non-ASCII; max path 87 chars, depth 7 |
| lab2_1 naming | PASS — config names lowercase kebab-case (`iter-mul8`, `pipe-combo`); files lowercase snake_case (`sim_summary.json`, `sim_cases.csv`, `dse_summary.json/.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`, `dse_rtl.f`) |
| lab2_2 naming | PASS — config names `P_OC*` uppercase with underscore (matches DSE parameter naming and workspace results dirs); files lowercase (`conv_accel.v`, `sim.log`, `dse_summary.*`, `run_manifest.json`, `frame_cycles.txt`, `area.rpt`, `timing.rpt`, `run_conv.f`, `dse_rtl.f`) |
| Report/package name | PASS — `Lab2_Report_team12.pdf` / `Lab2_Report_team12.zip` (and top folder `Lab2_Report_team12`) follow the required `Lab2_Report_teamxx` pattern |
| Optional evidence naming | Mixed case but consistent, ASCII: `EVIDENCE_OPTIONAL/`, `README.txt`, `MANIFEST.txt`, `sim_C03_waves.log`, `lab22_C03.vcd`, `lab22_wave_C03.png`; cosmetic only |

## Findings

| ID | Severity | Location | Finding | Impact | Suggested fix |
|---|---|---|---|---|---|
| F1 | Minor (optional evidence only) | `EVIDENCE_OPTIONAL/waveforms/lab21_05-loop.vcd`, `EVIDENCE_OPTIONAL/waveforms/lab21_12-copy.vcd` | Both files have a stray `ls -l`-style line prepended before `$date` (159/158 bytes), e.g. `-rw-rw----+ 1 s2400012891 s2400012891 … /home/s2400012891/var_wave1/build/sim/xrun/…/pipeline.vcd`. Everything after that first line is byte-identical to the workspace source `results/vcd/lab21_05-loop.vcd` / `lab21_12-copy.vcd`, which are clean. Manifest hashes match the packaged (modified) bytes, so internal integrity is intact, but these two VCDs are malformed for strict VCD parsers and leak the XLab UID/path | Optional evidence only; required payload unaffected | Strip the first line of the two VCDs (or repackage from workspace `results/vcd/`), recompute their hashes in `MANIFEST.txt`/`manifest.json`, rebuild `Lab2_Report_team12.zip`, keep staging in sync |
| F2 | Info | `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` | Manifest `source` is “generated by report/package_submission.py” rather than a file path | None — content verified accurate; documented as generated | None needed; optionally change manifest `source` to `generated:report/package_submission.py` for clarity |
| F3 | Info | `manifest.json`, `MANIFEST.txt`, `EVIDENCE_OPTIONAL/lab2_1/audit_report.md`, `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` | Local workspace path `C:/Users/DELL/…/347c81ab` appears in manifests (by design, `workspace` field) and in the two optional audit reports | Cosmetic | Optionally scrub workspace path from optional audit reports and manifest metadata before upload |
| F4 | Info | 82–83 required log/summary/manifest files | XLab UID `s2400012891` and `/home/s2400012891/...` run paths appear in `run_manifest.json`, `sim_summary.json`, `dse_summary.*`, `sim.log` (written by course tooling `run_directory` fields) | Expected for this course; not introduced by packaging | None needed |
| F5 | Info | `lab2_1/configs/pipe-nofwd/` | Only `pipeline.v` came from `configs/lab2_1/pipe-nofwd/`; the other 8 RTL files (incl. `ex_stage.v`) were filled from `results/lab2_1/rtl_pipe-fwd` | Disclosed in `MANIFEST.txt` note (line 55) and per-file manifest sources; `run_manifest.json` input hashes match all 9 packaged files, so snapshot = what was simulated/synthesized | None needed |
| F6 | Info (content observation) | `lab2_1/configs/pipe-fwd`, `pipe-alusub` | Same mean CPI (3.160133088038037) and identical `pipeline.v`, differing only in area (150,491.32 vs 147,743.91 µm²) | Plausible for an area-only ALU-sharing variant; not a packaging issue | None needed; ensure report describes pipe-alusub as an area-only variant |
| F7 | Info | Archive structure | Zip has a single top-level folder `Lab2_Report_team12/` and no explicit directory entries (implicit dirs) | Standard clean layout; required name preserved inside the folder | None needed |

## Summary of Needs

- Required deliverable content: complete, hash-verified, consistent, clean.
- Blocking issues: none.
- Recommended optional cleanup: F1 (two VCDs in `EVIDENCE_OPTIONAL/waveforms/`), optionally F3 (workspace path in optional audit reports/manifests).
