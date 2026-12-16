# Wave-4 extra audit — EVIDENCE_OPTIONAL tree (final lab2 zip)

- Zip audited: `submission\Lab2_Report_team12.zip`
- sha256: `09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5` (matches expected)
- Entries: 399 files (397 payload + `MANIFEST.txt` + `manifest.json`); unzipped to an OS temp dir outside the repo.
- Scope: every file under `Lab2_Report_team12/EVIDENCE_OPTIONAL/` plus root `README.txt` accuracy.
- No workspace files modified; no git commands run.

## Verdict

**PASS WITH FIXES** — all counts, hashes, logs, waveforms and report assets check out, and no credentials / `teamXX` / `待补` / old "N configs" numbers were found. Fixes are documentation-only: two `audit_variants.md` files carry unsuperseded audit-time "no synthesis yet / pending" statements that contradict the final package, and several evidence files embed personal absolute host paths (`C:/Users/DELL/...`).

## Issue list (severity, exact file:line)

### MEDIUM

1. **Stale, unsuperseded "no synthesis / pending" statements in `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`**
   - Lines 20–25: "synthesis not yet run" / "synthesis not run" for `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK9`, `P_OC2_TK2`.
   - Line 208: "Synthesis artifacts present? ... NO — `dse_P_OC*_TK*/` ... contain only `frame_cycles.txt`".
   - Line 224 (V3): "10 ns timing may fail for TK5/TK9" / "untested in synthesis".
   - Line 225 (V4): "Only `frame_cycles.txt` present; no `summary.json` ... for the six TK/OVL variants".
   - Line 233: "...pending synthesis artifacts/timing for the six TK/OVL variants".
   - Contradicts final state (root `README.txt` lines 39–42; `MANIFEST.txt` lines 37–45; `lab2_2/configs/<cfg>/` all 9 have `dse_summary.json`, `run_manifest.json`, `area.rpt`, `timing.rpt`, all `timing_met=True`). Unlike `audit_report.md`, `audit_variants.md` has no post-audit note/addendum and no date stamp saying it is a superseded snapshot (only line 3 audit time 20:57). Either append an addendum or update these lines.

2. **Stale, unsuperseded "no synthesis / only dse_pipe-fwd" statements in `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md`**
   - Line 42 (table, `pipe-alusub`): "no synthesis run yet".
   - Lines 391–392 (§7.3): "synthesis/DSE was not run for variants (see §9) so the area claim is not yet measured".
   - Line 564 (N-08): "no synthesis/DSE run yet for variants, so the area claim is unverified".
   - Line 566 (N-10): "Only `dse_pipe-fwd/` has a synthesis summary; there are no `dse_<cfg>` area/timing results yet".
   - Contradicts final package: all 14 `lab2_1/configs/<cfg>/` have `dse_summary.json`, `area.rpt`, `timing.rpt`, all `timing_met=True` (root `README.txt` lines 35–38; `MANIFEST.txt` lines 22–37). No addendum.
   - Related staleness: the file reviews "All 12 variants" (lines 19, 574–575) and never mentions `pipe-combo` (grep count 0), which is in the final 14-config set and is the reported best CPI (`pipe-combo` 2.824732, `MANIFEST.txt` line 31). Final DSE/config totals are 14, not 13.

### LOW

3. **Absolute personal host paths in evidence text**
   - `EVIDENCE_OPTIONAL/lab2_2/audit_report.md:3` (`C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`), `:9`, `:17`, `:27` (`C:\Users\DELL\Downloads\lab2\lab2\lab2_2\`).
   - `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md:3` (`C:\Users\DELL\Documents\Qoder\...`).
   - `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/README.txt:18`, `:19`, `:43`, `:63`, `:116`, `:117` (`C:/Users/DELL/Documents/Qoder/...`, `C:\Users\DELL\Downloads\...`).
   - `EVIDENCE_OPTIONAL/lab2_1/audit_report.md:5`, `:100` (`C:/Users/DELL/Downloads/lab2/lab2/lab2_1/`).
   - `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md:59` (`C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab`).
   - Also outside EVIDENCE_OPTIONAL: `MANIFEST.txt:5-6`, `:466`, `:546-547`, `manifest.json:7-8`, `:3242`, `:3722`, `:3728`.
   - No passwords/keys/tokens found; only node account identifier `s2400012891@10.129.70.17:11136` in repro/VCS records (no credential material).

4. **Stale `results/verify` paths and missing referenced TXT in `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md`**
   - Lines 109–111: `mkdir -p results/verify` / `scp ... results/verify/difftest2_summary.json|.txt`.
   - Lines 120–122 ("Artifacts"): lists `results/verify/difftest2_summary.md`, `.json`, `.txt`.
   - The packaged files live at `EVIDENCE_OPTIONAL/lab2_1/difftest2/` and only `difftest2_summary.json` + `difftest2_summary.md` exist; `difftest2_summary.txt` is not in the zip (exists only in workspace `results/verify/`). Line 63 also uses the old workspace `configs/lab2_1/...` layout.

5. **False "warning lines filtered" claim in `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/README.txt:118`**
   - Says sim.log is "(108 lines, warning lines filtered)". Line count (108) and sha256 (`1d1e4111...`) match, but the packaged `sim.log` still contains xrun warning lines at lines 21 (`*W,DSEMEL`), 25 (`*W,BNDMEM`), and 75 (`*W,DSEM2009`). Fix the note or filter the log.

6. **Addendum wording gaps**
   - `EVIDENCE_OPTIONAL/lab2_2/audit_report.md`: line 151 note and addendum lines 197–210 clearly supersede F4 and the DSE table (line 200), but the Overall Verdict at line 193 still lists "write the experiment report" and "complete or clearly separate the P_K variant" as remaining; addendum line 200 does not mention line 193. Addendum line 209 cites `results/verify/hidden22/`, which is not packaged in the zip.
   - `EVIDENCE_OPTIONAL/lab2_1/audit_report.md`: addendum lines 116–124 says F-07 "has been resolved" (line 118) yet line 124 says "All findings F-01 ... and F-02..F-08 (NOTE) remain as recorded" (F-07 is inside F-02..F-08). Stale body text at lines 72 and 93 is otherwise clearly superseded by the addendum.

7. **Root `README.txt` minor inaccuracies**
   - Line 19: lists `sim_summary.json/.csv` under every lab2_1 config dir; actual CSV is `sim_cases.csv` (confirmed in `lab2_1/configs/*` and `MANIFEST.txt:13`).
   - Lines 14–15: groups `GIVEN_SUPPORT_NOTES.txt` under "(unchanged given files)"; it is a packaging note generated 2026-12-16T14:00:46Z, not a course-given file.
   - Line 29: "VCS cross-check logs" — `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs/` has `README.txt`, `summary.json`, `cases.csv` but no raw VCS `sim.log`; only `lab2_2/vcs_check/` has VCS logs.
   - Everything else in root `README.txt` checked accurate (see below).

8. **INFO — archive-layout path references**: many evidence docs cite original workspace paths (`results/vcd/README.txt`, `results/lab2_*/...`, `report/vcd_plot_lab21.py`, etc.) that are not present in the zip; files exist under `EVIDENCE_OPTIONAL/` instead. Historical provenance only; `results/verify` occurrences are covered in items 4 and 6.

## Verified OK

- **Zip/manifest**: sha256 matches; 399 entries; `MANIFEST.txt`/`manifest.json` hashes verified for all 397 payload files (0 mismatches); `pending` = 0; PDF is 12 pages.
- **audit_variants counts**: lab2_2 `PASS-with-tests` 6 (`P_OC1`, `P_OC2`, `P_OC3`, `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5`), `PASS-with-notes` 3 (`P_OC3_TK9`, `P_OC2_TK2`, `P_OC3_TK2_OVL`), `SUSPECT 0` (lines 17–27). lab2_1 `PASS-with-tests` 2 (`pipe-alusub`, `serial`), `PASS-with-notes` 10 (`pipe-nofwd`, `iter-mul1/2/4/8/16/32`, `pipe-nohaz`, `pipe-bid`, `pipe-earlyld`), `SUSPECT 0` (lines 32–47).
- **difftest**: `difftest_summary.json` has 20 programs × 3 variants (`nofwd`, `mul8`, `mul1`) = 60 comparisons, all `match=true`, 0 mismatches; `difftest_summary.txt` rows/cycles/instructions/status match JSON for all 60 (0 diffs); `rtl_snap` has `base`, `nofwd`, `mul1`, `mul8` and base hashes equal `lab2_1/rtl/`.
- **difftest2**: `difftest2_summary.json` has 30 programs × 9 variants = 270 comparisons, all `match=true`, 0 mismatches; `difftest2_summary.md` per-variant cycle-delta ranges/sums match JSON exactly (e.g. combo -43..0 sum -639; mul2 0..+1202 sum +16566) and its 30/30 matched table matches; baseline metrics of reused 20 programs equal difftest JSON; `g20` terminal_status=3 only. No TXT packaged (see issue 4).
- **cleanroom lab2_1**: `summary.json` 56 cases, 0 fail, `mean_cpi=3.160133088038037`, `rtl_fingerprint=06bee114...`; `cases.csv` 57 lines (56 PASS) and sha256 identical to `lab2_1/configs/pipe-fwd/sim_cases.csv` and VCS `cases.csv`; README tail rows (simplew 816/280, sort 3038/1350, strcmpw 556/211, strcpyw 8256/2725, strlenw 475/105) match; summary.json is 66,222 bytes as stated.
- **cleanroom lab2_2**: `sim.log` sha256 `1d1e4111...` and 108 lines match README; 10/10 PASS and 1973/1710 frame lines match; README RTL hash `760e008e...` matches packaged `lab2_2/rtl/conv_accel.v` (md5 `582205296e70ebe1c4a5154a37bf8c88`); only issue is item 5.
- **VCS cross-check**: lab2_1 `sim_pipe-fwd_vcs/summary.json` simulator `vcs`, 56/56, `mean_cpi=3.160133088038037`, rtl/validation fingerprints match baseline, `cases.csv` byte-identical to xrun baseline. lab2_2 `vcs_check/sim.log` has 10 `[PASS]`, 16 `[FRAME]`, 1 summary line matching README; C09/C10 1710 match; `sim_C03_waves.log` matches; `lab22_C03.vcd` md5 `d0f2e985...`, `$timescale 1ps`, scope `conv_accel_tb.c03`, end time 41,306,000 ps consistent with log.
- **waveforms**: zip sizes match README — `lab21_04-branch.vcd` 1,447,607; `lab21_05-loop.vcd` 1,181,675; `lab21_12-copy.vcd` 263,724; `lab22_C03.vcd` 736,564; PNGs `wave_lab21_branch.png` 288,173; `wave_lab21_mem.png` 498,417; `lab22_wave_C03.png` 478,083. PNG dimensions match (2400x1187, 2400x1812, 2550x1729). Lab21 VCDs: `$timescale 100 ps`, scope `testbench.pipeline_0`; end times consistent with 2011/1035/276-cycle runs.
- **report_assets**: all 6 PNG sha256 identical to current workspace `report/assets/` (`fig_lab21_cpi_cases`, `fig_lab21_pareto`, `fig_lab22_pareto`, `lab22_wave_C03`, `wave_lab21_branch`, `wave_lab21_mem`).
- **Root README key results** recomputed from packaged configs/manifest: lab2_1 14 configs all sim PASS + timing MET; best CPI `pipe-combo` 2.824732 (148,249.8 um^2); min area `iter-mul1` 141,910.848 um^2; Pareto frontier 7 configs. lab2_2 9 configs all 10/10 PASS + timing MET; C09/C10 1710/1710/1710; fastest `P_OC3_TK9` 150; `P_OC3_TK2_OVL` 303 cycles / 33,151.36 um^2; Pareto frontier 8 configs.
- **Pattern scan**: no `teamXX`, no `待补`, no credentials, no `/tmp` or `AppData` temp paths; no stale "8 configs" / "7 configs" text; `pending` appears only in audit-time context (item 1) and addendum-covered text; `results/verify` only in items 4 and 6.
