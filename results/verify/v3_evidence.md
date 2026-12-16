# V3 Evidence Audit — `EVIDENCE_OPTIONAL` (Lab 2, Team 12)

- Date: 2026-12-16
- Scope: `submission/Lab2_Report_team12.zip` → `Lab2_Report_team12/EVIDENCE_OPTIONAL/**` (extracted to a temp folder outside the repo; repo untouched, no git run)
- Cross-references: `report/lab2_report.html`, `results/**`, `configs/**`, `report/assets/**`

## Verdict

**PASS (no BLOCKER / no MAJOR).** Evidence is substantively consistent, reproducible, and hash-matched to the workspace: cleanroom 56/56 + mean CPI `3.160133088038037`, VCS 56/56 + identical CPI, lab2_2 VCS/cleanroom 10/10 + 1710/1710/1710 frames, difftest 20/20 programs × 3 variants with 0 mismatches, all 6 report PNGs and 4 VCDs byte-identical to workspace, no credentials, no temp-directory paths, no scratch/.pyc leftovers. Three documentation MINORs and one hygiene NOTE remain; all are fixable by short annotations/README corrections (do not change any numbers).

## Findings by severity

### BLOCKER
None.

### MAJOR
None.

### MINOR

**M1 — `lab2_1/audit_report.md` contains a stale snapshot statement about the final `pipeline.v` (lines 72, 93).**
- Line 72: “当前工作区 `lab2/lab2_1/verilog/pipeline.v`（sha `7755ae25...`）是‘无前递停顿’变体 … 并非本次被审的 `rtl_pipe-fwd` 快照（`03b0386f...`）… 工作区 `lab2/lab2_1/` 还缺少 `golden_result/`。见 F-07。”
- Line 93 (F-07): repeats that the workspace `lab2/lab2_1/verilog/pipeline.v` is sha `7755ae25...` (no-fwd) and differs from the audited snapshot.
- Actual final state: workspace `lab2/lab2_1/verilog/pipeline.v`, `configs/lab2_1/pipe-fwd/pipeline.v`, `results/lab2_1/rtl_pipe-fwd/pipeline.v`, and the zip’s `Lab2_Report_team12/lab2_1/rtl/pipeline.v` all hash **`03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c`** (= audited snapshot). The `7755ae25...` no-fwd file now lives only under `configs/lab2_1/pipe-nofwd/pipeline.v` and `results/lab2_1/difftest/rtl_snap/nofwd/verilog/pipeline.v`.
- Unlike the lab2_2 report, this report has **no date in the header and no post-audit addendum**. A grader reading only this file would see a NOTE saying the submitted workspace RTL differs from the audited/simulated fingerprint and could wrongly doubt which RTL was submitted.
- Recommendation: append a dated addendum (or annotate lines 72/93 inline) stating the workspace final `lab2/lab2_1/verilog/pipeline.v` is `03b0386f...`, matching `sim_pipe-fwd`/`dse_pipe-fwd`/cleanroom/VCS; F-07 is resolved for the final submission. (`golden_result/` absence is still true for `lab2/lab2_1/` in the workspace but is unrelated to the submitted RTL.)

**M2 — `lab2_2/audit_report.md` body has stale “pending / no DSE yet” statements; the addendum addresses them, but only at the bottom.**
Exact body lines:
- **L151**: snapshot caveat “background agent was still producing variant runs, so late-arriving files may exist beyond this table” (clearly framed as snapshot — acceptable).
- **L163**: “TK2/TK3/TK5 had 10/10-passing sim logs and only `frame_cycles.txt` (390 cycles for TK2) — **no DSE `summary.json`/`run_manifest.json` yet**.” Also only lists 3 P_K variants, whereas final has 9 configs (adds `P_OC3_TK9`, `P_OC2_TK2`, `P_OC3_TK2_OVL`).
- **L164**: “`report/` currently contains only … the README §4 experiment report document … is **pending**.”
- **L175 (F4)**: “(a) Experiment report document **not yet written** … (b) … TK2/TK3/TK5 … **no synthesis `summary.json`/`run_manifest.json`** …”.
- **L191**: “Remaining non-RTL follow-ups: **write the experiment report**, … **complete or clearly separate** the P_K variant DSE artifacts.” (partially stale too).
- Addendum **L195–L209** (dated 2026-12-16, “Post-audit addendum … supersede[s] the ‘pending / not yet available’ notes in F4 and the DSE table”) states the report is written (`report/Lab2_Report_team12.pdf`) and all **9 configurations** have 10/10 sims + synthesis `summary.json`/`.csv`/`run_manifest.json`/`frame_cycles.txt`, all timing-MET, and notes F2 was exercised via `results/verify/hidden22/`.
- Judgement: a grader who reads the body but misses the bottom addendum could be misled **negatively** (thinks report missing, only 3 non-P_OC1 configs, DSE incomplete). The addendum is clear and dated, but inline annotations would remove ambiguity.
- Recommendation: add short inline pointers after L163/L164/L175/L191, e.g. `[Superseded by Post-audit addendum (L195–L209): all 9 configs complete; report written]`. Optionally move/duplicate the addendum summary near the top of the file.

**M3 — `waveforms/README.txt` has two stale VCD byte sizes and workspace-relative path/location wording.**
- L61–L68 “Files and sizes”: L63 claims `lab21_05-loop.vcd` = **1181835** bytes, actual = **1181675**; L64 claims `lab21_12-copy.vcd` = **263883** bytes, actual = **263724**. (`lab21_04-branch.vcd` 1447607 and `lab22_C03.vcd` 736564 match; PNG sizes 171223/276063 match.)
- Both README and workspace `results/vcd/README.txt` are identical (sha256 `6d7fb6bc…`), and both VCDs in zip match `results/vcd/` by sha256 — so the README numbers are stale from a later VCD regeneration, not a bad file.
- L61–L65 lists paths as `results/vcd/...` and “`results/vcd/README.txt this file`”, whereas in the bundle the README sits at `EVIDENCE_OPTIONAL/waveforms/README.txt` next to the VCDs. The README also does not mention `lab22_C03.vcd` (it is a lab2_1-focused README; lab22 details are in `lab2_2/vcs_check/README.txt`).
- Recommendation: update the two byte sizes and the path wording, or add a one-line note; optionally mention `lab22_C03.vcd`/`lab2_2/vcs_check/README.txt`.

### NOTE / INFO (hygiene)

**H1 — Absolute local/infrastructure paths, no secrets.**
- No `AppData` / temp-directory paths, no passwords/keys/tokens found (only word “passwordless ssh” in `lab2_1/cleanroom_repro/README.txt:4`).
- Local user absolute paths: `lab2_1/audit_report.md:5,100` (`C:/Users/DELL/Downloads/lab2/lab2/lab2_1/`); `lab2_2/audit_report.md:3,9,17,27` (workspace `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`, `C:\Users\DELL\Downloads\lab2\lab2\lab2_2\`); `lab2_2/cleanroom_repro/README.txt:18,19,43,63` (same local paths). No temp dirs.
- Node/user info: `s2400012891@10.129.70.17:11136` / `/home/s2400012891/...` appears in both cleanroom READMEs, `sim_pipe-fwd_vcs/README.txt`, `difftest_summary.*`, both summary JSONs (run_directory/case directory), `lab2_2/vcs_check/README.txt`, and VCS `sim.log`/`sim_C03_waves.log` line 1. This is student id + lab node address/scratch dirs, no credentials beyond that; optional to sanitize if desired. Sizes are sane (text 1–30 KB; summary JSON 66 KB; PNG 76–299 KB; VCD 0.26–1.44 MB; total evidence ≈5.2 MB).

**H2 — Difftest bundle is source-complete but not self-contained for `.mem` rerun.**
- `lab2_1/difftest/progs/` contains the 20 `.s` sources only; `difftest_summary.json` references `/home/s2400012891/var_diff1/progs/*.mem`, and `difftest.py` defaults `--root ~/var_diff1` and expects `.mem` + assembled programs. `gen_progs.py` + `.s` are included and both scripts compile cleanly (no TODO/FIXME/absolute paths), so it is reproducible with the course assembler, but `.mem` images are absent. Info only; does not affect the summary’s validity.
- The later 30-program / 9-variant run in `results/verify/difftest2_summary.*` is intentionally outside EVIDENCE_OPTIONAL. Report claims only 20 programs and variants `pipe-nofwd`, `iter-mul8`, `iter-mul1`, so the bundle and report agree; no contradiction with the 30-program verify rerun.
- Variant naming: JSON uses `base,nofwd,mul8,mul1`; report writes `pipe-nofwd, iter-mul8, iter-mul1`. Mapping verified by hashes (`rtl_snap/base` = `configs/lab2_1/pipe-fwd` full 9-file set; `mul8` = `iter-mul8`; `mul1` = `iter-mul1`; `nofwd` pipeline.v = `configs/lab2_1/pipe-nofwd/pipeline.v`, other 8 files inherited from baseline as in that config dir). No file needed.

**H3 — Do not confuse “20” with “30”.** Bundle difftest summary is 20 programs (matches report); the 30-program run is only in workspace `results/verify/difftest2_summary.*`. Both are 0-mismatch.

## Verified consistency (evidence vs report/workspace)

- **Cleanroom lab2_1** (`lab2_1/cleanroom_repro/`): `summary.json` parses; `test_count=56`, all 56 status `PASS`, `all_passed=true`, `all_cases_passed=true`, `eligible_for_comparison=true`, `mean_cpi=3.160133088038037` (recomputed from `cases` = same), `rtl_fingerprint=06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d`, `validation_fingerprint=bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67`; 11 `input_files` incl. 9 RTL whose sha256 match audit table and final `rtl_pipe-fwd`. `cases.csv` 57 lines (header + 56 PASS), sha256 `dc2df03f…`, identical to VCS `cases.csv`. README claims (66,222 bytes, 57 lines, CPI) match. Exact copy of workspace `results/lab2_1/cleanroom_repro/` (README/summary/cases sha equal). Note: workspace `results/verify/cleanroom21_final/` is a newer re-run (created `20261216T133000Z`, same 56/56, same CPI, same fingerprints, different run_directory/JSON bytes) — expected, not a mismatch.
- **VCS lab2_1** (`lab2_1/sim_pipe-fwd_vcs/`): `simulator=vcs`, 56 cases all PASS, `mean_cpi=3.160133088038037`, same `rtl_fingerprint`/`validation_fingerprint` as xrun baseline; recomputed mean from cases = 3.160133088038037; sum cycles 509,943 / insts 169,659. README claims (56/56, identical CPI, identical per-case rows, testbench sha `5976c20d…`) verified. Exact copy of workspace `results/lab2_1/sim_pipe-fwd_vcs/`.
- **Cleanroom lab2_2** (`lab2_2/cleanroom_repro/`): `sim.log` 108 lines / 4330 bytes / sha256 `1d1e41110ebec99405559dc049d19c7575b35c50efa63964b610149fa2c101a4` matches README L118; 10 `[PASS]`, `ALL TEST CASES PASSED (10/10)`, frames C09 f1 / C10 f1 / C10 f2 = 1710/1710/1710. Exact copy of workspace `results/lab2_2/cleanroom_repro/`.
- **VCS lab2_2** (`lab2_2/vcs_check/`): `sim.log` 10 PASS + `ALL TEST CASES PASSED (10/10)`; frame lines match README; `sim_C03_waves.log` C03 1973/1973 cycles `TEST CASE C03 PASSED`; `lab22_C03.vcd` 736564 bytes, md5 `d0f2e98590dbb0bd4678dd296baf473c` matches README L72. Exact copy of workspace `results/lab2_2/vcs_check/`.
- **Difftest** (`lab2_1/difftest/`): `difftest_summary.json` parses; `programs` = 20; `variant_totals`: nofwd/mul8/mul1 each programs_run=20 matched=20 mismatched=0 base_errors=0; every comparison `match=true` with `mismatches=[]`; `progs/` has exactly the same 20 names (`g01…g20`, 20 `.s`). Reconstructing the per-program block from JSON reproduces `difftest_summary.txt` byte-for-byte (comparison `True`); `created_utc`/`programs: 20`/totals match; created `20261216T125248Z`, finished `20261216T125339Z`. All 4 rtl_snap dirs have 9 `.v`; scripts valid Python. Evidence matches workspace `results/lab2_1/difftest/` exactly.
- **Audit counts**: lab2_1 report L96 = 0 BLOCKER / 0 MAJOR / 1 MINOR (F-01) / 7 NOTE (F-02…F-08); matches report HTML L65 (“0 BLOCKER / 0 MAJOR”, 1 MINOR F-01, NOTE examples wb_hold/store timing). lab2_2 L183 = 0 BLOCKER / 0 MAJOR / 4 MINOR (F1–F4) / 6 NOTE (F5–F10); report only claims 0 BLOCKER/0 MAJOR for lab2_2, no conflict (report’s “变体审计 6 PASS-with-tests + 3 PASS-with-notes” refers to separate `audit_variants`, not this file).
- **Numbers vs report HTML**: pipe-fwd `150,491.3 / 34294 / 18.944 / 3.160133` matches `dse_pipe-fwd/summary.json` (`150491.32`, `34294`, `18.944`, timing_met, eligible) and audit L6/L70. lab2_2 `P_OC1/2/3` report `14,198.3 / 16,009.6 / 18,147.0`, cells 3896/4610/5488, cycles 1710/1170/630, slack 2.467/2.441/2.273 match audit L155–160 and workspace DSE summaries; `architecture_params={}` as audit says. lab2_2 audit snapshot hash `760e008e…` matches `configs/lab2_2/P_OC1`, `results/lab2_2/rtl_P_OC1`, `rtl_P_OC1_check`, live `lab2/lab2_2/src/conv_accel.v`, and zip `lab2_2/rtl/conv_accel.v`; P_OC2 `9fe39e5a…`, P_OC3 `90cad862…` match configs. Report says 14 lab2_1 configs and 9 lab2_2 configs; workspace/configs have 14 and 9; lab2_2 addendum lists all 9. Report’s “20 random programs / 0 mismatch / pipe-nofwd, iter-mul8, iter-mul1” agrees with difftest. No stale tokens (`1.68`, `8 configs`, `7 configs`, `13 configs`, `38/56`, `39/56`, `teamXX`, `TODO`, `待补`, `未运行`, etc.) found in evidence; remaining `pending`/`not yet` hits are the intended `imem_fill_pending` RTL signal and the lab2_2 body lines listed in M2. (Report HTML L50 “39 一路走到 56” is narrative, outside this evidence scope.)
- **Hashes vs workspace**: all 6 `report_assets/*.png` sha256 identical to `report/assets/*.png` (dimensions 1350×840, 1230×780, 1230×780, 2550×1410, 2400×999, 2400×1468); all 4 `waveforms/*.vcd` sha256 identical to `results/vcd/*.vcd`; audit reports identical to `results/lab2_1/audit_report.md` / `results/lab2_2/audit_report.md`; cleanroom/VCS files identical to `results/lab2_*/cleanroom_repro` / `results/lab2_1/sim_pipe-fwd_vcs` / `results/lab2_2/vcs_check`. `MANIFEST.txt` lists 169 evidence entries; no evidence file missing/extra vs manifest scope.
- **Hygiene**: no `.pyc`, `__pycache__`, `*.tmp`, editor backups; no broken symlinks; scripts have no TODO/FIXME; JSON all parse; sizes sane.

## Inline annotation recommendation (lab2_2/audit_report.md)

Recommended (to prevent a grader who reads only the body from misreading final status):
- After **L163**: add `[Superseded: addendum L201–L205 — all 9 configs incl. TK2/TK3/TK5/TK9/P_OC2_TK2/OVL have complete 10/10 sim + synthesis artifacts; timing-MET]`.
- After **L164**: add `[Superseded: addendum L200 — report written: report/Lab2_Report_team12.pdf]`.
- In **L175 F4**: prepend/append `[Resolved per addendum L195–L205]` (note the F4 “write report / finish DSE” recommendation is historical).
- **L191**: add `[Resolved: report written; all 9 configs synthesized per addendum]`.
The existing addendum is clear, dated, and sufficient to supersede these; inline pointers are an optional polish, not a blocker. Similarly, add a dated addendum/inline note to `lab2_1/audit_report.md` L72/L93 (M1) since that file currently has no superseding text at all.
