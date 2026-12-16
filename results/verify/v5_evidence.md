# Wave-5 FINAL evidence / notes cross-check (v5_evidence)

- Date: 2026-12-16 (read-only; no git commands; only file written: `results/verify/v5_evidence.md`)
- Package: `submission/Lab2_Report_team12.zip`
  - sha256 `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52` (4,147,553 B), **399 entries** (397 payload + `MANIFEST.txt` + `manifest.json`)
  - Extracted to temp; `submission/Lab2_Report_team12/` expanded dir is byte-identical to the zip (`diff -rq` clean).
- Report: zip/workspace PDF sha256 `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` (1,967,218 B, 12 pages, pypdf/fitz both report 12); workspace HTML sha256 `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f`.
- Manifest self-consistency: all 397 payload entries in `MANIFEST.txt` verified against extracted files (size + sha256) -> **397/397 OK, 0 missing, 0 bad**; `manifest.json` 397 entries also 397/397 OK, `pending: []`, no unlisted files.

## 1. Evidence text vs final report / zip contents

### 1.1 Audit reports & variant audits (post-audit addenda)
- `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` (addendum L116-124): F-07 resolution (workspace `lab2/lab2_1/verilog/pipeline.v` = audited snapshot `03b0386f...`) verified: workspace file hash `03b0386f06ff77...`, zip `lab2_1/rtl/pipeline.v` and `configs/pipe-fwd/rtl/pipeline.v` all identical; cleanroom README lists the same hashes; VCS summary `rtl_fingerprint=06bee11447dc...`; `golden_result/` absent locally (as stated).
- `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` (addendum L581-593):
  - "12 variants" + baseline + late `pipe-combo` = 14 configs; zip has 14 lab2_1 configs; all 14 `dse_summary.json`: `status=ok`, `timing_met=true`, `eligible=true`, `clock_period_ns=30.0`, `functional_test=passed_56_of_56`, common `comparison_fingerprint 93bc6179...` and `validation_fingerprint bedbd8b4...` -> matches "all 14 synthesized ... all timing-MET and eligible".
  - `pipe-combo` 56/56, mean CPI `2.824731775...` = 2.824732 (report/README value) ✓; RTL is the 4-way merge (alusub ex_stage `b2da9da7`, bid if_stage `dc1e9b6d`, earlyld mem_stage `563ad2ab`).
  - `pipe-alusub` synthesis: 147,743.906 um^2, 32,774 cells, slack +19.194 ns, MET ✓.
  - Stale body statements (N-08/N-10/§7.3 "no synthesis run yet", "no dse_<cfg> results yet") are explicitly named and superseded by the addendum.
- `EVIDENCE_OPTIONAL/lab2_2/audit_report.md`: body §5 has an in-place post-audit note (L151) + addendum (L197-210). All 9 lab2_2 configs have 10/10 sim.log, 10 ns `dse_summary.json` (timing_met=true), `run_manifest.json`, `frame_cycles.txt`, archived RTL; report PDF exists; hidden22 evidence exists in workspace (`results/verify/hidden22/`, 4416 present). Body "report pending" is clearly superseded.
- `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (addendum L237-250): says all six TK/OVL variants synthesized, timing-MET, with numbers. Verified against `dse_summary.json` (all `status=ok`, `timing_met=true`, 10 ns):

| cfg | addendum area | actual area (um^2) | addendum slack | actual slack |
|---|---|---|---|---|
| P_OC3_TK2 | 30,123.4 | 30123.360 | +0.521 | 0.521 |
| P_OC3_TK3 | 39,591.9 | 39591.946 | +0.002 | 0.002 |
| P_OC3_TK5 | 58,228.1 | 58228.074 | +0.000 | 0.0 |
| P_OC3_TK9 | 95,090.1 | 95090.133 | +0.000 | 0.0 |
| P_OC2_TK2 | 25,149.5 | 25149.483 | +0.005 | 0.005 |
| P_OC3_TK2_OVL | 33,151.4 | 33151.360 | +0.023 | 0.023 |

  - V1 stale header comments ("default 2*3 = 6 multipliers") confirmed present in `P_OC3_TK9` and `P_OC2_TK2` only (TK3/TK5 comments correct); RTL hashes match `run_manifest.json` inputs. Report correctly states 27 / 4 multipliers.
  - MD5/line-count table in body (L30-42) matches all 9 `conv_accel.v` files (217/234/307 lines; measured md5 equal). Stale "synthesis not yet run" rows are superseded by addendum V3/V4.

### 1.2 waveforms/README.txt
- Sizes vs actual zip entries: 04-branch 1,447,607 ✓; 05-loop 1,181,675 ✓; 12-copy 263,724 ✓; lab22_C03 736,564 ✓; PNGs 288,173 / 506,560 / 478,083 ✓; `vcd_plot_lab22.py` 34,439 B / 889 lines ✓; `vcd_plot_lab21.py` 791 lines ✓ but **byte size listed 34,737 vs actual 34,804** (see I-2).
- VCD spot checks (independent parser, sample at t=50c+49):
  - 05-loop: 254 redirect cycles; redirect at 23,27,...,59; target 0x4; flush cycles 24,28,...,60 have if_id/id_ex valid=0; `if_valid_inst_out=0` in redirect cycle; PC refill 0x4 -> 0x8 -> 0xc -> 0x10; mem_stall_w=load_use_stall=0 throughout ✓.
  - 12-copy: cycle 50 dmem STORE 0x1008 data 0xa, mem_stall_w=1, load_use_stall=1; cycle 51 LOAD 0x1008, response=1; cycle 52 response=2; cycles 51-55 mem_stall_w=1, id_ex_valid=0, IF/ID+EX/MEM held, PC=0x18; mem_wb bubble cycles 52-55 only (valid=1 at 51, 0 at 52-55, 1 at 56); cycle 56 tag=2 data 0xa, mem_stall_w=0, commit wr_en=1 data 0xa ✓.
  - 04-branch: redirect/mem_stall_w/load_use_stall = 0 at all 2015 sampled cycles (only sub-cycle x glitch at t=0/625, no sample hit) ✓.
  - Visible text states cycles 51-55 wait / 52-55 MEM/WB bubble accurately; the stale "52-55 mem_stall_w=1 freezes the pipeline" phrasing is **absent** everywhere in the zip (only "52-55 wait ... bubble" in waveforms README L53-54; report §3.4 text matches).
- lab22 VCD/README (`lab2_2/vcs_check/README.txt` L64-84): VCD 736,564 B, md5 `d0f2e98590dbb0bd4678dd296baf473c`, VCS Q-2020.03-SP2-7_Full64, 1 ps, scope `conv_accel_tb.c03` ✓; frame1 start 1195 ns, final edge 20925 ns = cycle 1973 ✓; STALL 1 cycles 1948-1950 (`out_valid=1, out_ready=0`, 0x34E=846, accepted at edge 1951) ✓; STALL 2 cycles 1970-1972 (0x3AC=940, accepted at edge 1973; busy 1->0, done=1 at cycle 1974, done=0 at 1975) ✓.

### 1.3 Clean-room / VCS / difftest
- lab2_1 cleanroom README: `summary.json` 66,222 B, `all_passed=true`, `test_count=56`, `mean_cpi=3.160133088038037`, rtl_fp `06bee114...`; `cases.csv` 57 lines / 56 PASS rows, byte-identical to baseline `sim_cases.csv`; hash list matches workspace given files (sys_defs 4a241796, rtl.f 2342b07e, testbench.sv 5976c20d, mem.v 6eca0b10, Makefile fc2ca287, run_tests.sh 39c7f4b9) ✓.
- lab2_1 VCS README: summary `all_passed=true`, 56 tests, mean_cpi identical, rtl_fp and validation_fp equal to xrun baseline, cases.csv byte-identical to xrun baseline ✓.
- lab2_2 cleanroom README: canonical RTL sha `760e008e...` matches zip `lab2_2/rtl/conv_accel.v` and all P_OC1 snapshots ✓; sim.log 108 lines, sha `1d1e4111...` ✓, 10 PASS / `ALL TEST CASES PASSED (10/10)`, frame lines match §6 ✓. **But "(108 lines, warning lines filtered)" is inaccurate** (see I-1).
- lab2_2 VCS README/logs: `vcs_check/sim.log` 37 lines, 10 PASS + 16 FRAME + summary, no warning lines, frame counts match README list; `sim_C03_waves.log` 14 lines matches README (C03 f1/f2 1973, "TEST CASE C03 PASSED") ✓.
- lab2_1 difftest (20 programs × nofwd/mul8/mul1): txt and json consistent (base cycles/insts/status all match; totals 20/20 matched each; 0 mismatches) ✓.
- lab2_1 difftest2 md vs json: 9 variants × 30 programs, 30/30 matched each, 0 mismatches (270 comparisons); deltas match md table exactly (earlyld -30..+5 sum -101; bid -43..0 sum -544; nohaz 0; alusub 0; combo -43..0 sum -639; mul16 0..+100 sum +907; mul32 0..+41 sum +367; mul4 0..+562 sum +7446; mul2 0..+1202 sum +16566); g01 689/216, g13 362/94 ✓. `created/finished_utc` match md.

### 1.4 report_assets & root README.txt
- All 6 `EVIDENCE_OPTIONAL/report_assets/*` sha256 equal current workspace `report/assets/*` (fig_lab21_cpi_cases fde6e206, fig_lab21_pareto 305babe7, fig_lab22_pareto c00c9054, lab22_wave_C03 41946483, wave_lab21_branch ccf2d191, wave_lab21_mem 05045007) ✓.
- Root `README.txt`: contents list matches zip exactly (14 lab2_1 + 9 lab2_2 configs, per-config file sets, evidence dir, manifest); PDF "12 pages, Chinese" ✓; key numbers verified (pipe-combo 2.824732 / 148,249.8; iter-mul1 141,910.8; P_OC3_TK9 150 cycles; OVL 303 cycles / 33,151.4; lab2_1 Pareto front recomputed = 7 configs, lab2_2 = 8 configs, both match report stars); reproduce commands match report §4.2 and repro_guide.
- `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`: hashes match zip/workspace given modules ✓. `dse_rtl.f`/`run_conv.f` in zip equal originals ✓.

## 2. Workspace notes (report/notes)
- `compliance_checklist.md`, `git_inventory.md`, `repro_guide.md` all carry final sizes `1,967,218` (PDF), `4,147,553` (zip), `399 条目`.
- Grep for stale tokens `3,197,746`, `394 条目`, `1,569,913`, `1,985,546`, `21:40` -> **0 hits** in the three notes. `teamXX` hits are only explicit "removed / historical" statements. `待补` only in "无'待补'项" / table header.
- `design_note` staleness: workspace `configs/lab2_1/{pipe-alusub,pipe-bid,pipe-combo,pipe-earlyld,pipe-nohaz,serial}/design_note.md` checked; synthesis numbers in alusub/combo/earlyld notes match final `dse_summary.json`; no "not run / pending" leftovers. (design_note.md files are not shipped in the zip — not required by lab README.)
- Residual stale numbers / wording remain in workspace-only notes (declared-historical or minor slips) — see I-4, I-5.

## 3. Zip text scan (all non-binary files)
- `teamXX`: 0 hits. `待补`: 0 hits. `3,197,746` / `394 条目` / `1,569,913` / `1,985,546`: 0 hits.
- `1.68`: only CPI values `1.6867469879518073` in `lab2_1/configs/pipe-combo/sim_cases.csv` and `sim_summary.json` (no stale 1.68 area).
- `pending`: all legitimate (`imem_fill_pending`, pending-bank flags, manifest `"pending": []`, addendum-context "pending / not yet available" in lab2_2 audit_report L151/L200).
- `not run` / `not yet`: only in audit bodies (lab2_1 N-08/N-10/§7.3; lab2_2 variant table/V3/V4/F4) and difftest2 "no synthesis run", all either historical and explicitly superseded by addenda or true statements (difftest ran no synthesis).
- Stale "52-55 mem_stall_w=1 freezes the pipeline": absent; only corrected wording.

## 4. Remaining issues (severity)

| ID | Sev | Where | Issue |
|---|---|---|---|
| I-1 | MINOR (evidence doc wording) | zip `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/README.txt:114-118` | Claims sim.log is "(108 lines, warning lines filtered)". File is 108 lines / sha256 `1d1e4111...` as stated, but 3 xrun warning lines remain: L21 `xmelab: *W,DSEMEL`, L25 `xmelab: *W,BNDMEM (./src/conv_accel_tb.sv,345\|20)`, L75 `xmsim: *W,DSEM2009`. `grep -v -i warning` does not match xrun's `*W,` prefix. All three come from the fixed testbench, RTL compile line still `errors: 0, warnings: 0`; substance unaffected. |
| I-2 | MINOR (evidence doc size) | zip `EVIDENCE_OPTIONAL/waveforms/README.txt:62-71` | Lists `report/vcd_plot_lab21.py 34737 (791 lines)`; actual workspace script is 34,804 B (791 lines correct; script edited 22:11:43 after the size was recorded; script not shipped in zip). Also the "Files and sizes" list omits `lab22_C03.vcd` (736,564 B, present in the same dir and in MANIFEST with matching size/sha). |
| I-3 | TRIVIAL (cosmetic) | zip `MANIFEST.txt:10` | Layout line still reads "report PDF (PENDING.txt placeholder if not yet produced)"; PDF is present (1,967,218 B, sha `777d9b17...`), PENDING section = 0, no `PENDING.txt` in zip. |
| I-4 | MINOR (workspace note only, not in zip) | `report/notes/git_inventory.md:37,43,46,61` | Historical 20:58 snapshot retains old sizes: VCD 1,181,835 / 263,883 (final 1,181,675 / 263,724), `results/vcd/README.txt` 5,576 (final 5,874), `results/lab2_2/audit_variants.md` 32,939 (final 34,446), old PNG sizes (e.g. 299,269 vs 478,083), and "3 duplicates under submission/Lab2_Report_teamXX/". Header L5 explicitly disclaims that sizes/untracked lists are the historical snapshot. |
| I-5 | MINOR (workspace note only, not in zip) | `report/notes/repro_guide.md:119-120` | Table one-liners: `pipe-nohaz` "依赖编译器/测试程序宽容" (design_note/audit state it is functionally safe via `mem_stall_w` freeze + EX/MEM `mem_result_w` forwarding); `pipe-bid` "双向总线仲裁/取指行为变体" (actually ID-stage branch/jump resolution). Commands and numeric entries in the guide are correct. |

No BLOCKER / MAJOR issues. No contradiction found between the final report, the zip evidence, the manifest and the workspace artifacts in any load-bearing number or claim. The four audit addenda are present and accurate; all body statements they supersede are clearly marked.

## 5. Verdict

**PASS** — evidence/notes cross-check passes. Only 5 minor/trivial documentation items (I-1..I-5) remain; none affects submitted RTL, simulation/synthesis results, report numbers, manifest integrity, or reproducibility.
