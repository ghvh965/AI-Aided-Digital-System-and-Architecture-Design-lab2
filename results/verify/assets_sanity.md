# Evidence / Assets / Notes / Results Sanity Check

- Scan time: 2026-12-16 21:29 CST (local workspace `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`)
- Mode: read-only inspection (no git command run, no existing file modified; only this file was created under `results/verify/`).
- Overall verdict: **PASS WITH GAPS** — all 6 figures, 4 VCDs + README, 10 notes artifacts, 10 audit/lint/repro/difftest documents and 6 report scripts are present, non-empty and structurally valid. DSE artifact gaps remain in 2 `results/lab2_1/dse_*` directories (`dse_iter-mul2` is manifest-only; `dse_pipe-fwd` has no `area.rpt`/`timing.rpt`), and 2 of the 4 VCDs carry a stray leading line before `$date`. Several notes still describe a pre-21:19 snapshot and their "pending" lists are now partly stale.

---

## 1. Figures: `report/assets/*.png` (6/6 present)

All checks passed: size > 20 KB, PNG signature `\x89PNG\r\n\x1a\n`, valid IHDR width/height, full chunk walk (IHDR..IEND) with CRC-32 OK for every chunk and no trailing bytes after IEND.

| File | Size (bytes) | Size (KB) | Signature | Dimensions (W x H) | Chunks / IEND / CRC |
|---|---:|---:|:---:|:---:|:---|
| `fig_lab21_pareto.png` | 74374 | 72.6 | `\x89PNG` OK | 1230 x 780 | IHDR,tEXt,pHYs,IDATx2,IEND / OK / OK |
| `fig_lab22_pareto.png` | 84783 | 82.8 | `\x89PNG` OK | 1230 x 780 | IHDR,tEXt,pHYs,IDATx2,IEND / OK / OK |
| `fig_lab21_cpi_cases.png` | 76108 | 74.3 | `\x89PNG` OK | 1350 x 840 | IHDR,tEXt,pHYs,IDATx2,IEND / OK / OK |
| `wave_lab21_branch.png` | 171223 | 167.2 | `\x89PNG` OK | 2400 x 999 | IHDR,tEXt,pHYs,IDATx3,IEND / OK / OK |
| `wave_lab21_mem.png` | 276063 | 269.6 | `\x89PNG` OK | 2400 x 1468 | IHDR,tEXt,pHYs,IDATx5,IEND / OK / OK |
| `lab22_wave_C03.png` | 299269 | 292.3 | `\x89PNG` OK | 2550 x 1410 | IHDR,tEXt,pHYs,IDATx5,IEND / OK / OK |

Missing: none. Oddities: none.

---

## 2. Waveform dumps: `results/vcd/`

`results/vcd/README.txt`: 5576 bytes, 78 lines, non-empty, describes lab2_1 xrun scratch runs (`~/var_wave1`), case-to-VCD mapping and figure provenance (sections 1-3, sources/tails listed).

| File | Size (bytes) | Lines | First line starts with `$date`? | `$date` / `$version` / `$timescale` / `$enddefinitions` counts | Last line |
|---|---:|---:|:---:|---|---|
| `lab21_04-branch.vcd` | 1447607 | 82574 | YES (idx 0) | 1 / 1 / 1 / 1 | `#100770` |
| `lab21_05-loop.vcd` | 1181835 | 107660 | **NO (idx 1)** | 1 / 1 / 1 / 1 | `#51970` |
| `lab21_12-copy.vcd` | 263883 | 22536 | **NO (idx 1)** | 1 / 1 / 1 / 1 | `#14020` |
| `lab22_C03.vcd` | 736564 | 38341 | YES (idx 0) | 1 / 1 / 1 / 1 | `1'` (valid scalar change, id `'`) |

Headers present in all 4 (single `$date`/`$version`/`$timescale`/`$enddefinitions`, so no concatenation of multiple VCDs). Tools declared: `xmsim(64) 21.09-s013` (lab21 x3, timescale 100 ps), `Synopsys VCS Q-2020.03-SP2-7_Full64` (lab22, timescale 1 ps).

**Oddity (found):** `lab21_05-loop.vcd` and `lab21_12-copy.vcd` start with a stray `ls -l`-style text line before `$date`:

- `-rw-rw----+ 1 s2400012891 s2400012891 1181675 Dec 16 12:52 /home/s2400012891/var_wave1/.../cases/05-loop/pipeline.vcd` (line 1, 160 bytes)
- `-rw-rw----+ 1 s2400012891 s2400012891 263724 Dec 16 12:47 /home/s2400012891/var_wave1/.../cases/12-copy/pipeline.vcd` (line 1, 159 bytes)

The embedded sizes (1181675 / 263724) match actual size minus the prepended line, confirming the files are otherwise intact VCD dumps with an accidental leading `ls -l` capture. Strict VCD parsers may reject these two files; lenient parsers (and the `report/vcd_plot_lab21.py` plotting step that already produced `wave_lab21_branch.png`/`wave_lab21_mem.png`) are tolerant. Files were not modified per task constraints.

---

## 3. Notes: `report/notes/`

Directory contains 8 markdown notes plus 2 helper Python scripts (not markdown):

| File | Size (bytes) | Lines | Non-blank | Empty? | Leftover markers (occurrences) |
|---|---:|---:|---:|:---:|---|
| `compliance_checklist.md` | 11395 | 68 | 58 | no | `未完成` x3, `PENDING` x8, `占位` x5 (all refer to packaging checklist / pending synthesis items) |
| `git_inventory.md` | 9162 | 83 | 72 | no | `PENDING` x3 (describes stale `submission/.../PENDING.txt` and manifest rule) |
| `isa_table.md` | 19609 | 175 | 139 | no | none |
| `lab21_case_cpi_analysis.md` | 27309 | 310 | 281 | no | none |
| `lab21_dse_analysis.md` | 25845 | 236 | 177 | no | `待补` x21, `未完成` x1, `PENDING` x1 |
| `lab22_cycle_model.md` | 17414 | 205 | 164 | no | none |
| `lab22_dse_analysis.md` | 20996 | 198 | 152 | no | `待补` x25, `未生成` x3 |
| `repro_guide.md` | 21723 | 216 | 174 | no | `待补` x23, `PENDING` x3, `占位` x1 |
| `cpi_analysis.py` (script) | 17831 | 435 | 389 | no | none |
| `cycle_model.py` (script) | 15486 | 376 | 344 | no | none |

No `TODO` / `TBD` / `FIXME` / `placeholder` strings in any notes file. No empty files.

The `待补` markers are legitimate snapshot labels, not editing leftovers, but several are now **stale relative to `results/`**:

- `lab21_dse_analysis.md` (snapshot 21:12): lists 5 pending configs (`iter-mul2`, `iter-mul4`, `iter-mul16`, `iter-mul32`, `pipe-earlyld`). Now `dse_iter-mul4`, `dse_iter-mul16`, `dse_iter-mul32`, `dse_pipe-earlyld` all have complete `summary.json`/`summary.csv`/`area.rpt`/`timing.rpt`; only `iter-mul2` is still pending.
- `lab22_dse_analysis.md` (snapshot ~21:17-21:18): says `P_OC3_TK9` and `P_OC2_TK2` lack `summary.json` ("待补"). Both now have all 5 synthesis files plus `frame_cycles.txt` (dirs written 21:19), and their table cells are still `待补`.
- `repro_guide.md` (snapshot 20:55): 23 `待补` cells for DSE area/timing across variants; states report PDF is a `PENDING.txt` placeholder. Report PDF now exists (`report/Lab2_Report_team12.pdf`, 1.54 MB), and 13/14 lab2_1 DSE summaries exist.
- `compliance_checklist.md` (written ~21:25): P0 item 2 says `dse_iter-mul2` is missing and `dse_iter-mul4`/`dse_pipe-combo` are "manifest-only". As of this scan `dse_iter-mul4` and `dse_pipe-combo` are complete; only `dse_iter-mul2` remains stalled (see section 4).
- `git_inventory.md` mentions stale `report/Lab2_Report_teamXX.pdf` and `submission/Lab2_Report_teamXX/` — both still exist on disk at scan time (`report/Lab2_Report_teamXX.pdf`, `submission/Lab2_Report_teamXX/`, `submission/Lab2_Report_teamXX.zip`).

---

## 4. Results directory structure

### 4.1 Inventory

- `results/lab2_1/`: 14 `dse_*` dirs, 15 `sim_*` dirs, `rtl_pipe-fwd/`, `difftest/`, `cleanroom_repro/`, plus `audit_report.md`, `audit_variants.md`, `lint_report.md`.
- `results/lab2_2/`: 9 `dse_*` dirs, 9 `sim_*` dirs, `rtl_P_OC1/`, `rtl_P_OC1_check/`, `cleanroom_repro/`, `vcs_check/`, plus `audit_report.md`, `audit_variants.md`, `lint_report.md`.
- `results/vcd/`: 4 VCDs + `README.txt` (section 2).
- `results/verify/`: created by this scan; this scan wrote only `assets_sanity.md`. Note: a sibling `results/verify/cleanroom22_final/` directory appeared at 21:30 from a concurrent external process (not created or touched by this scan).

### 4.2 `results/lab2_1/sim_*` — required file `summary.json` (15/15 OK)

| Dir | `summary.json` bytes | Other files | JSON valid |
|---|---:|---|:---:|
| `sim_pipe-fwd` | 67020 | cases.csv | yes |
| `sim_pipe-fwd_vcs` | 65936 | README.txt, cases.csv | yes |
| `sim_pipe-nofwd` | 67019 | cases.csv | yes |
| `sim_pipe-nohaz` | 65883 | cases.csv | yes |
| `sim_pipe-bid` | 65632 | cases.csv | yes |
| `sim_pipe-alusub` | 65994 | cases.csv | yes |
| `sim_pipe-combo` | 65852 | cases.csv | yes |
| `sim_pipe-earlyld` | 66108 | cases.csv | yes |
| `sim_iter-mul1` | 65755 | cases.csv | yes |
| `sim_iter-mul2` | 65887 | cases.csv | yes |
| `sim_iter-mul4` | 65883 | cases.csv | yes |
| `sim_iter-mul8` | 65755 | cases.csv | yes |
| `sim_iter-mul16` | 65934 | cases.csv | yes |
| `sim_iter-mul32` | 65931 | cases.csv | yes |
| `sim_serial` | 66003 | cases.csv, design_note.md | yes |

Notes: `sim_pipe-fwd_vcs` is an extra cross-simulator (VCS) baseline run; `sim_pipe-fwd` has 13 sibling configs (12 variants + baseline). No missing/empty `summary.json`.

### 4.3 `results/lab2_1/dse_*` — presence matrix (14 dirs; values = bytes, `-` = absent)

Expected collector set per `report/collect_dse.py`: `summary.json`, `summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`. `frame_cycles.txt` is **not** produced for lab2_1 by the pipeline (`collect_dse.py`/`build_report.py` use it only for lab2_2), so its absence in all 14 lab2_1 dirs is expected (N/A), not a gap.

| Dir | summary.json | summary.csv | run_manifest.json | area.rpt | timing.rpt | frame_cycles.txt |
|---|---:|---:|---:|---:|---:|:---:|
| `dse_pipe-fwd` | 871 | 443 | 3280 | **-** | **-** | N/A |
| `dse_pipe-nofwd` | 876 | 449 | 3280 | 1231 | 10843 | N/A |
| `dse_pipe-nohaz` | 880 | 433 | 3348 | 1251 | 11518 | N/A |
| `dse_pipe-bid` | 875 | 428 | 3344 | 1251 | 21059 | N/A |
| `dse_pipe-alusub` | 883 | 436 | 3350 | 1344 | 12915 | N/A |
| `dse_pipe-combo` | 880 | 433 | 3348 | 1344 | 21889 | N/A |
| `dse_pipe-earlyld` | 887 | 440 | 3352 | 1251 | 10831 | N/A |
| `dse_iter-mul1` | 876 | 430 | 3346 | 1380 | 12059 | N/A |
| `dse_iter-mul2` | **-** | **-** | 3348 | **-** | **-** | N/A |
| `dse_iter-mul4` | 879 | 432 | 3348 | 1380 | 12059 | N/A |
| `dse_iter-mul8` | 878 | 431 | 3346 | 1380 | 12059 | N/A |
| `dse_iter-mul16` | 882 | 435 | 3349 | 1389 | 12059 | N/A |
| `dse_iter-mul32` | 880 | 434 | 3349 | 1389 | 12059 | N/A |
| `dse_serial` | 873 | 426 | 3350 | 1158 | 12409 | N/A |

Summary: 13/14 dirs have valid `summary.json` (all JSON parse OK, `status=ok`, `timing_met=true`); 12/14 have the full 5-file collector set; **`dse_iter-mul2` has only `run_manifest.json`** (its manifest `created_utc=20261216T132427Z` = 21:24:27 CST, i.e. synthesis did not complete / was not collected); **`dse_pipe-fwd` lacks `area.rpt`, `timing.rpt`** (and `gates.rpt`; its `summary.json` still carries `cell_area_um2=150491.32`, `cell_count=34294`, `worst_slack_ns=18.944`, `timing_met=true`). Neither dir has extra files.

### 4.4 `results/lab2_2/sim_*` — required file `sim.log` (9/9 OK)

| Dir | `sim.log` bytes | Last verdict line |
|---|---:|---|
| `sim_P_OC1` | 3454 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC2` | 3453 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC3` | 3443 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC3_TK2` | 4391 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC3_TK3` | 4390 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC3_TK5` | 3439 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC3_TK9` | 4390 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC2_TK2` | 3440 | ALL TEST CASES PASSED (10/10) |
| `sim_P_OC3_TK2_OVL` | 3439 | ALL TEST CASES PASSED (10/10) |

Each `sim_*` dir contains only `sim.log` (non-empty).

### 4.5 `results/lab2_2/dse_*` — presence matrix (9 dirs; values = bytes, `-` = absent)

| Dir | summary.json | summary.csv | run_manifest.json | area.rpt | timing.rpt | frame_cycles.txt | Extra |
|---|---:|---:|---:|---:|---:|---:|---|
| `dse_P_OC1` | 603 | 250 | 1343 | 925 | 12353 | 166 | gates.rpt |
| `dse_P_OC2` | 603 | 250 | 1343 | 925 | 12125 | 166 | gates.rpt |
| `dse_P_OC3` | 603 | 250 | 1343 | 925 | 12695 | 162 | gates.rpt |
| `dse_P_OC2_TK2` | 617 | 240 | 1389 | 940 | 14320 | 162 | - |
| `dse_P_OC3_TK2` | 618 | 240 | 1389 | 940 | 13977 | 162 | - |
| `dse_P_OC3_TK2_OVL` | 627 | 249 | 1389 | 940 | 14783 | 162 | - |
| `dse_P_OC3_TK3` | 619 | 242 | 1389 | 940 | 16964 | 162 | - |
| `dse_P_OC3_TK5` | 618 | 240 | 1389 | 940 | 17884 | 162 | - |
| `dse_P_OC3_TK9` | 617 | 239 | 1389 | 940 | 18029 | 162 | - |

Summary: **9/9 dirs complete** for all six checked files; all `summary.json` parse OK (`status=ok`, `timing_met=true`). Only gap-like item: `gates.rpt` exists only for `P_OC1/2/3` (missing for the 6 TK/OVL dirs) — optional auxiliary file, also noted in `compliance_checklist.md` B07. Timestamps: `P_OC3_TK9` and `P_OC2_TK2` were completed at 21:19, after `lab22_dse_analysis.md` and `lab22_audit_variants.md` were written (20:57/21:18).

---

## 5. Evidence / verdict documents (10/10 present, non-empty)

| File | Bytes | Lines | Key verdict line (verbatim excerpt) |
|---|---:|---:|---|
| `results/lab2_1/audit_report.md` | 20465 | 112 | L110: "**PASS with notes（级联通过，附 1 项 MINOR 潜在健壮性问题与 7 项 NOTE）。**" (baseline `rtl_pipe-fwd`, 56/56 PASS, mean_cpi 3.1601, area 150491.32 um2, slack 18.944 ns MET) |
| `results/lab2_1/audit_variants.md` | 50020 | 577 | L46-49: "Verdict counts: **PASS-with-tests 2** (`pipe-alusub`, `serial`), **PASS-with-notes 10** (`pipe-nofwd`, `iter-mul1/2/4/8/16/32`, `pipe-nohaz`, `pipe-bid`, `pipe-earlyld`), **SUSPECT 0**. No BLOCKER / MAJOR / MINOR functional defect was found in any variant." |
| `results/lab2_1/lint_report.md` | 42312 | 307 | L304: "**Overall: PASS for static lint and synthesis-risk review with 1 MINOR (inherited) and 11 NOTEs; no BLOCKER/MAJOR and no concrete `MUL_BITS` mismatch.**" |
| `results/lab2_1/difftest/difftest_summary.txt` | 5869 | 96 | L2-4, L12-14: created 20261216T125248Z, programs=20, variants base/nofwd/mul8/mul1; per-variant totals: "nofwd programs=20 matched=20 mismatched=0 base_errors=0", same for mul8 and mul1; 60/60 per-program lines "MATCH", 0 MISMATCH/FAIL. (Dir also has `difftest.py`, `difftest_summary.json`, `gen_progs.py`, `logs/`, `progs/`, `rtl_snap/`.) |
| `results/lab2_1/cleanroom_repro/README.txt` | 6898 | 110 | L10-15: "ALL TEST CASES PASSED (56/56)"; mean CPI 3.160133088 (full precision 3.160133088038037 = local baseline); "Per-case ... identical to baseline: True"; "cases.csv byte-identical to baseline cases.csv: True". (Dir also has `cases.csv`, `summary.json`, JSON valid.) |
| `results/lab2_2/audit_report.md` | 29182 | 191 | Tail: "**PASS — no functional RTL bugs found.**" (baseline `rtl_P_OC1`, complies with README rules; P_OC1/2/3 sim 10/10 PASS, VCS cross-check 10/10) |
| `results/lab2_2/audit_variants.md` | 32939 | 233 | L6 + L233: "Variants reviewed: **9 / 9** (none missing). SUSPECT: **0**."; "All 9 requested variants ... were present and each has a passing full-suite log (`ALL TEST CASES PASSED (10/10)`, 0 errors...". Note L225 (V4) still says the six TK/OVL dirs have only `frame_cycles.txt` — stale, all 6 now have full summaries. |
| `results/lab2_2/lint_report.md` | 39691 | 457 | L456: "**No Critical/High findings.** Per-variant severity instance counts are in §6; distinct finding types are F-01..F-11 (11 types)." (Reports matrix rows for TK/OVL still say "not present at review time" — stale, non-blocking.) |
| `results/lab2_2/cleanroom_repro/README.txt` | 7012 | 118 | L9: "Result: PASS 10/10 (\"ALL TEST CASES PASSED (10/10)\")" (10 `[PASS]` lines; includes sha256 of local `cleanroom_repro/sim.log`). (Dir also has `sim.log`.) |
| `results/lab2_2/vcs_check/README.txt` | 4620 | 94 | L18: "Full-suite result (VCS): ALL TEST CASES PASSED (10/10), 0 [FAIL] lines"; 10 `[PASS]` lines. (Dir also has `sim.log`, `sim_C03_waves.log`.) |

Missing/empty: none. All 10 files exist and are non-empty. Only staleness issues noted above (verdict lines themselves remain valid).

---

## 6. Report scripts (`report/*.py`, 6/6 present, non-empty)

| Script | Bytes | Lines |
|---|---:|---:|
| `report/build_report.py` | 39111 | 446 |
| `report/collect_dse.py` | 3689 | 84 |
| `report/finalize.py` | 3482 | 99 |
| `report/package_submission.py` | 43076 | 956 |
| `report/vcd_plot_lab21.py` | 27377 | 604 |
| `report/vcd_plot_lab22.py` | 26601 | 687 |

Missing/empty: none.

---

## 7. Gaps and oddities (ranked)

1. **GAP (lab2_1 DSE completeness, `dse_iter-mul2`)** — `results/lab2_1/dse_iter-mul2/` contains only `run_manifest.json` (3348 bytes, `created_utc=20261216T132427Z`); missing `summary.json`, `summary.csv`, `area.rpt`, `timing.rpt`. Dir mtime 21:25; likely a synthesis run that did not finish/collect. It is the only lab2_1 config without synthesis results.
2. **GAP (lab2_1 DSE auxiliary reports, `dse_pipe-fwd`)** — missing `area.rpt`, `timing.rpt` (and `gates.rpt`); `summary.json`/`summary.csv`/`run_manifest.json` exist and `summary.json` carries area/timing numbers. `report/finalize.py` explicitly attempts to fetch these for `pipe-fwd`/`pipe-nofwd`, so this was an intended-to-fill item; only `pipe-nofwd` succeeded.
3. **ODD (VCD leading line)** — `results/vcd/lab21_05-loop.vcd` and `results/vcd/lab21_12-copy.vcd` have a stray `ls -l` output line as line 1 before `$date` (160 / 159 bytes respectively; embedded size = actual size minus that line). Content after line 1 is a valid single VCD. Strict VCD parsers may fail; the plotting script output already exists so this did not break figure generation.
4. **STALE (notes vs results)** — `lab21_dse_analysis.md` (5 pending, only `iter-mul2` still pending), `lab22_dse_analysis.md` (`P_OC3_TK9`/`P_OC2_TK2` marked 待补, both complete at 21:19), `repro_guide.md` (23 待补 cells + PDF placeholder, PDF now present), `compliance_checklist.md` (lists `iter-mul4`/`pipe-combo` as manifest-only, both now complete), and `lab22/audit_variants.md` V4 / `lab22/lint_report.md` matrix rows (say TK/OVL DSE missing, now present). These are snapshot artifacts, not corrupt files.
5. **STALE artifacts still on disk (adjacent, outside core asset scope)** — `report/Lab2_Report_teamXX.pdf`, `submission/Lab2_Report_teamXX/`, `submission/Lab2_Report_teamXX.zip` still exist; `report/lab2_report.html` still says "共完成 10 个配置的综合" and lists `iter-mul32`, `iter-mul4`, `pipe-combo` as "尚未综合" (only `iter-mul2` is actually pending now), so the report HTML/PDF tables predate the 21:19-21:25 synthesis completions.
6. **MINOR optional** — lab2_2 `gates.rpt` present only for `P_OC1/P_OC2/P_OC3` (absent for 6 TK/OVL dirs); `sim_pipe-fwd`/lab2_1 `dse_pipe-fwd` have no `gates.rpt` either. Not a required deliverable.
7. **Expected absences (not gaps)** — `frame_cycles.txt` absent from all 14 `results/lab2_1/dse_*` dirs (lab2_1 pipeline never generates it; only lab2_2 produces it, where 9/9 dirs have it). `results/lab2_1/sim_iter-*` and `sim_pipe-*` dirs (except `sim_pipe-fwd_vcs`, `sim_serial`) contain only `summary.json` + `cases.csv` (no raw sim log), consistent with the lab2_1 pipeline.

---

## 8. Method notes

- PNG: read 8-byte signature, parsed IHDR (bytes 16-23 big-endian width/height), walked every chunk to IEND and verified chunk CRC-32 and absence of trailing bytes.
- VCD: decoded first 600 bytes as ASCII, checked `$date`/`$version`/`$timescale` presence and counts across whole file, recorded first line and line counts.
- JSON: parsed every `summary.json` under `results/` (39 files: 30 in lab2_1 = 14 DSE + 15 sim + 1 cleanroom_repro, 9 DSE in lab2_2) with `json.load`; 0 parse errors.
- Notes marker scan: substring counts for `待补`, `待定`, `未生成`, `未完成`, `TODO`, `TBD`, `FIXME`, `placeholder`, `PENDING`, `占位` on UTF-8 decoded content.
- No git command was executed; no pre-existing file was edited or deleted; the only write is this report at `results/verify/assets_sanity.md`.
