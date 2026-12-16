# Notes / Audit-Lint Consistency Audit (read-only verification)

Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
Audit time: 2026-12-16 ~21:32-21:45 (CST, UTC+8). No git commands were run; no files were modified; the only file written is this report.
Final data was re-read from `results/lab2_1/{dse,sim}_*/summary.json`, `results/lab2_2/dse_*/{summary.json,frame_cycles.txt}` and `results/lab2_2/sim_*/sim.log`; the submission zip `submission/Lab2_Report_team12.zip` (389 entries, built 21:30:41) was inspected read-only; `report/Lab2_Report_team12.pdf` (and the copy embedded in the zip) was text-extracted read-only.

---

## 0. Ground truth: final results (all 14 + 9 configs complete)

### 0.1 lab2_1 (14 configs; all `status=ok`, `functional_test=passed_56_of_56`, `timing_met=true`, `eligible=true`, `eligibility_reasons=[]`; all 14 `sim_*` 56/56 PASS and `dse.mean_cpi == sim.mean_cpi` bit-for-bit; all 14 share `comparison_fingerprint=93bc617972ec...`, `validation_fingerprint=bedbd8b4b856...`)

| config | area (um2) | cells | slack (ns) | mean CPI |
|---|---:|---:|---:|---:|
| iter-mul1 | 141910.848 | 31388 | 19.352 | 7.817824854 |
| iter-mul2 | 142421.001 | 31479 | 19.336 | 5.425226501 |
| iter-mul4 | 143467.196 | 31775 | 19.356 | 4.228927324 |
| iter-mul8 | 144848.474 | 32208 | 19.354 | 3.630777736 |
| serial | 145943.806 | 32544 | 17.571 | 4.996969954 |
| iter-mul16 | 146476.044 | 32663 | 19.361 | 3.347305581 |
| pipe-alusub | 147743.906 | 32774 | 19.194 | 3.160133088 |
| pipe-combo | 148249.758 | 32996 | 12.356 | 2.824731775 |
| pipe-nofwd | 148890.615 | 33604 | 19.931 | 3.545850784 |
| iter-mul32 | 149609.926 | 33493 | 19.331 | 3.254401350 |
| pipe-bid | 150440.969 | 34239 | 11.773 | 3.056454164 |
| pipe-nohaz | 150444.150 | 34254 | 18.916 | 3.097329666 |
| pipe-fwd | 150491.320 | 34294 | 18.944 | 3.160133088 |
| pipe-earlyld | 150775.779 | 34406 | 18.039 | 2.966699148 |

Recomputed Pareto frontier (min area, min CPI): **iter-mul1, iter-mul2, iter-mul4, iter-mul8, iter-mul16, pipe-alusub, pipe-combo** (7 points).
Dominated: iter-mul32 (pipe-alusub, pipe-combo), pipe-bid (pipe-combo), pipe-earlyld (pipe-combo), pipe-fwd (pipe-alusub, pipe-bid, pipe-combo, pipe-nohaz), pipe-nofwd (iter-mul16, pipe-alusub, pipe-combo), pipe-nohaz (pipe-bid, pipe-combo), serial (iter-mul4, iter-mul8).
Lowest CPI: pipe-combo 2.824732. Smallest area: iter-mul1 141910.848.
Baseline `sim_pipe-fwd/summary.json`: 56 cases, `all_passed=true`, `mean_cpi=3.160133088038037`, sum(instructions)=169659, sum(cycles)=509943 (ratio 3.005694). `dse_pipe-fwd`: 150491.32 / 34294 / 18.944 / MET / eligible / mean_cpi 3.160133088038037. All match the final report PDF (14 configs, "共完成 14 个配置的综合（另有仿真完成但尚未综合的配置：无）", frontier pipe-combo/pipe-alusub/iter-mul16/iter-mul8/iter-mul4/iter-mul2/iter-mul1).

### 0.2 lab2_2 (9 configs; all `status=ok`, `timing_met=true` at 10 ns; all 9 `sim_*.log` have 10 `[PASS]` and `ALL TEST CASES PASSED (10/10)`; C09 f1 / C10 f1 / C10 f2 identical per config)

| config | area (um2) | cells | slack (ns) | avg cycles | area vs P_OC1 | Pareto |
|---|---:|---:|---:|---:|---:|---|
| P_OC1 | 14198.258 | 3896 | 2.467 | 1710.0 | 0.00% | yes |
| P_OC2 | 16009.644 | 4610 | 2.441 | 1170.0 | +12.76% | yes |
| P_OC3 | 18146.982 | 5488 | 2.273 | 630.0 | +27.81% | yes |
| P_OC2_TK2 | 25149.483 | 7995 | 0.005 | 690.0 | +77.13% | no (dominated by P_OC3) |
| P_OC3_TK2 | 30123.360 | 9827 | 0.521 | 390.0 | +112.16% | yes |
| P_OC3_TK2_OVL | 33151.360 | 11000 | 0.023 | 303.0 | +133.49% | yes |
| P_OC3_TK3 | 39591.946 | 13788 | 0.002 | 270.0 | +178.85% | yes |
| P_OC3_TK5 | 58228.074 | 21674 | 0.000 | 210.0 | +310.11% | yes |
| P_OC3_TK9 | 95090.133 | 37150 | 0.000 | 150.0 | +569.69% | yes |

Recomputed Pareto frontier: **P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK2_OVL, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9** (8 points); dominated: P_OC2_TK2 (by P_OC3). Matches the final report PDF table and frontier list exactly. `gates.rpt` exists only for P_OC1/P_OC2/P_OC3 (unchanged).

---

## 1. Per-note findings

Classification rubric used: **MINOR** = read-only ancillary snapshot in the workspace, main report/data correct; **MAJOR** = stale/misleading content a TA can read inside the submission zip (`EVIDENCE_OPTIONAL`) or report deliverables.

| # | File | Dated snapshot? | In zip? | Stale claims vs final data | Class |
|---|---|---|---|---|---|
| 1 | `report/notes/lab21_dse_analysis.md` | Yes (21:12, stated line 3) | No | 8-config snapshot (all 8 rows numerically correct); 5 "pending" configs now complete; 4-point Pareto (iter-mul1/mul8/pipe-alusub/pipe-bid) superseded by 7-point frontier incl. pipe-combo; "lowest CPI pipe-bid" now pipe-combo; "pipe-fwd has no area.rpt" now false; derived baseline EX area 17611.273 / 81.93% assumption not backed by now-present `dse_pipe-fwd/area.rpt` | MINOR (snapshot; refresh recommended) |
| 2 | `report/notes/lab22_dse_analysis.md` | Yes (21:17, stated lines 3-4) | No | 7/9 snapshot (7 rows numerically correct); P_OC3_TK9 and P_OC2_TK2 "待补" (8 cells + labels) now complete; 7-point frontier now 8-point (TK9 added); predictions verified correct (TK9 fastest frontier endpoint; P_OC2_TK2 dominated by P_OC3); "7 份 run_manifest" now 9 | MINOR (snapshot; refresh optional) |
| 3 | `report/notes/repro_guide.md` | Yes (20:55, stated line 4) | No | 23 "待补" DSE cells + missing pipe-combo row; package/PDF status says old 5+4-config zip with `PENDING.txt`; item 8 says workspace `lab2/lab2_1/verilog/pipeline.v` is pipe-nofwd `7755ae25...` (now baseline `03b0386f...`); "pipe-fwd lacks area/timing" stale. Expected-output values and fingerprints verified correct (Sec. 3) | MINOR (snapshot; refresh recommended; TA-facing) |
| 4 | `report/notes/compliance_checklist.md` | Scan 21:22-21:25 (line 3) | No | Rows R01/R02/R04/R05/R06/Z01/Z02/Z03/A05/A06/A07/G02 and all P0/P1 blockers resolved by 21:30 rebuild; counts say 13 lab2_1 / 11 summaries (now 14 / 14); "P_OC2_TK2 — row" now filled; "old teamXX files" gone | MINOR (internal checklist; refresh strongly recommended) |
| 5 | `report/notes/git_inventory.md` | Yes (20:58:55, stated line 3) | No | Item 4 (stale `submission/Lab2_Report_teamXX` with `PENDING.txt`, rebuild package) resolved by team12 zip; "Lab2_Report_teamXX.pdf is final deliverable" file no longer exists; teamXX zip/dir no longer on disk; counts dated. Git-state claims not re-verified (git prohibited) | MINOR (dated snapshot) |
| 6 | `report/notes/lab21_case_cpi_analysis.md` | Implicit (mtime 21:03; no date line) | No | Missing `pipe-combo` in Sec. 4 table; line 253 "未发现/缺失配置：无" now false (pipe-combo sim appeared 21:17, CPI 2.824732, best config); case name typo `03-mult-add_short.s` (x2) should be `00-mult-add_short.s`. All baseline/CPI numbers verified correct | MINOR (snapshot; refresh recommended) |
| 7 | `report/notes/lab22_cycle_model.md` | No (states logs complete) | No | No stale claims. "Pending: none" accurate; all 9 configs, all frames match. Re-ran `cycle_model.py`: `ALL LOGGED FRAMES MATCH MODEL: True` | OK |
| 8 | `report/notes/isa_table.md` | No | No | No pending/stale claims. Spot checks pass (baseline 56/56 CPI 3.1601; `05-loop.mem` first line `40003520201f00ff`; `0x6bfa8001` x86; `0x47ff041f` nop; `0x00000555` HALT) | OK |
| 9 | `report/notes/cpi_analysis.py` (script) | n/a | No | Reproducibility bug: `representative_matrices` `sel` contains `"03-mult-add_short.s"` (line 367) which does not exist -> `KeyError` at line 378 when run now. After fixing to `00-mult-add_short.s`, output includes 15 config rows (adds pipe-combo), so note Sec. 4 would need updating anyway | MINOR bug |
| 10 | `report/notes/cycle_model.py` (script) | n/a | No | Runs clean, prints `ALL LOGGED FRAMES MATCH MODEL: True` | OK |
| 11 | `results/lab2_1/audit_report.md` | No (baseline audit 20:52) | **Yes** (`EVIDENCE_OPTIONAL/lab2_1/audit_report.md`, byte-identical) | No stale claims. Only DSE cited is pipe-fwd (150491.32 / 34294 / 18.944 / MET / 3.1601), which matches final; PASS with notes 0 BLOCKER / 0 MAJOR / 1 MINOR / 7 NOTE | OK (in zip, safe) |
| 12 | `results/lab2_2/audit_report.md` | Partly (audit-time table caveat line 151) | **Yes** (`EVIDENCE_OPTIONAL/lab2_2/audit_report.md`, byte-identical) | Lines 163/164/175(F4)/191: says `report/` is pending / experiment report not yet written, TK2/TK3/TK5 (and other TK/OVL) have "no DSE summary.json/run_manifest.json yet" and asks to "complete ... P_K variant DSE artifacts". All now false: report PDF exists in zip; all 9 configs have summary/csv/manifest/area/timing (21:30). Line 160 Pareto view lists only P_OC1/2/3 (true but incomplete vs 8-point frontier). RTL verdict (PASS, 0 BLOCKER/0 MAJOR) remains valid | **MAJOR (inside zip; stale wording)** - mitigated by audit-time caveat; fix/annotate recommended |
| 13 | `results/lab2_1/audit_variants.md` | Implicit (mtime 21:04) | No | Lines 391-392 "synthesis/DSE was not run for variants"; line 564 (N-08) "no synthesis/DSE run yet for variants ... run DSE for the area number"; line 566 (N-10) "Only dse_pipe-fwd/ has a synthesis summary; there are no dse_<cfg> area/timing results yet"; line 574 "All 12 variant sims". No mention of pipe-combo (0 hits; appeared 21:17). All now covered by 14 DSE summaries | MINOR (workspace only) |
| 14 | `results/lab2_1/lint_report.md` | "at report time" wording (21:05) | No | Line 4-5 "all 12 variants"; line 46 "dse_iter-mul1/pipe-alusub/pipe-bid had only run_manifest ... remaining variants have no DSE directory yet ... do not yet have a Genus completion record"; line 149 "no dse_pipe-alusub/summary.json existed at report time (pending DSE confirmation)"; line 276 "DSE pending"; line 298 (5 summaries present); line 305 "all 13 configurations ... five DSE results"; line 307 "run DSE for the still-pending variants". Header counts also miss pipe-combo (13 variants incl. baseline -> 14 configs now) | MINOR (workspace only; explicitly "at report time") |
| 15 | `results/lab2_2/audit_variants.md` | Yes (20:57, stated line 3) | No | Lines 20/21/23/24 "synthesis not yet run" for P_OC3_TK2/TK3/TK9/P_OC2_TK2; line 143 "only P_OC1/2/3 have synthesis results ... TK variants have only frame_cycles.txt"; line 225 (V4) "Only frame_cycles.txt present; no summary.json ... for the six TK/OVL variants (only P_OC1/2/3 are fully synthesized)"; line 233 "pending synthesis artifacts/timing for the six TK/OVL variants". All 9 now synthesized (slacks 0.000-0.005 ns for TK5/TK9/TK3/P_OC2_TK2/OVL as risk-predicted, all MET) | MINOR (workspace only) |
| 16 | `results/lab2_2/lint_report.md` | "at review time" wording (20:58) | No | Lines 24-29 DSE column "not present at review time"; lines 389-392 "The five TK variants and OVL had no summary.json at review time ... when their DSE runs complete"; lines 406-411 "DSE synthesis pending (no summary.json)"; lines 450-453 "area/timing-unverified since DSE summary.json files for TK/OVL were not present at review time ... pending Genus run". All 9 summaries now exist | MINOR (workspace only; explicitly "at review time") |

### Notes on specific numeric checks (no false "snapshot" data found)

- `lab21_dse_analysis.md` Sec. 2.1 (8 completed rows) and Sec. 2.2 (5 pending sim CPIs 5.425226501 / 4.228927324 / 3.347305581 / 3.254401350 / 2.966699148): all match final JSON exactly. Snapshot 8-config Pareto (iter-mul1, iter-mul8, pipe-alusub, pipe-bid) recomputed from the same 8 configs: matches. Sec. 4.1 serial area split (123290.444 = 84.48%) matches `dse_serial/area.rpt` (cache 101643.537 + id 21646.907).
- `lab21_dse_analysis.md` Sec. 4.1/4.3/5.1 derived numbers: the note assumes `cachemem_0 = 101642.494` for all configs and "pipe-fwd has no area.rpt". Final `results/lab2_1/dse_pipe-fwd/area.rpt` now exists (mtime 21:30:37, generated 20:33) and shows `cachemem_0 = 102071.713`, `id_stage_0 = 21652.499`, `wb_stage_0 = 6.524`, remainder 26760.584 (no `ex_stage_0` line). Actual cache area varies 101642.494-102072.756 across configs (run-to-run mapping), so the derived baseline EX 17611.273 um2 and glue 9585.054 um2 are approximations not supported by the archived report (using pipe-fwd's actual cache + same glue implies ~17182 um2). `pipe-nofwd` remainder is 25165.360 (not 25595.622). The main report does not cite these EX-level numbers, so no conflict with the deliverable.
- `lab22_dse_analysis.md` Sec. 2 (7 rows), Sec. 3 model table, Sec. 4 7-point frontier output, Sec. 5 AT/marginal tables: all verified against final JSON/frame_cycles. Predictions at line 198 confirmed by final data.
- `repro_guide.md` Sec. 3.1 CPI column (13 values) and Sec. 3.2 cycle column (9 values), Sec. 5 fingerprints (`03b0386f...`, `f09f607...`, `5e41351...`, `15e55cf...`, `a56914a...`, `bf6e0a0...`, `760e008e...`; variant prefixes `7755ae25`, `bf688557`, `c455061e`, `b4f55f44`, `9fa2af82`, `b2da9da7`): all match files/JSON.

---

## 2. Inclusion in the submission zip and stale claims inside the zip

### 2.1 What the packager included (zip entry scan, 389 entries)

- `report/notes/*` (all 8 `.md` + 2 `.py`): **NOT in zip** (0 entries). They are not placed under `lab2_1/configs/` or `lab2_2/configs/` either; config dirs contain only rtl/sim/dse/manifest/rpt/frame_cycles artifacts.
- `audit_variants.md` and `lint_report.md` (lab2_1 and lab2_2): **NOT in zip** (0 entries). `manifest.json.optional_evidence` has 79 events, all `included`; none of these files are referenced.
- Included audit/lint-type evidence: **only**
  - `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/audit_report.md` (20465 B, sha256 `1c279b19...`, identical to `results/lab2_1/audit_report.md`)
  - `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_report.md` (29182 B, sha256 `cf41f257...`, identical to `results/lab2_2/audit_report.md`)
- Zip contains `lab2_1/configs/` x14 and `lab2_2/configs/` x9 (all with dse_summary.json/csv + sim artifacts + manifest + area/timing; lab2_1 pipe-fwd/nofwd also gates.rpt), `lab2_1/rtl/`, `lab2_2/rtl/`, `Lab2_Report_team12.pdf`, `MANIFEST.txt`, `manifest.json`, `EVIDENCE_OPTIONAL/{lab2_1,lab2_2,report_assets,waveforms}`. No `PENDING.txt`, no `build/`, no `.git`, no cleanroom files, no html.

### 2.2 Exact zip paths containing stale or "pending/not yet"-style text

Text scan of every `.md/.txt/.json/.csv/.f/.log` entry in the zip:

| zip path | line(s) | text | assessment |
|---|---|---|---|
| `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_report.md` | 163 | "At audit close, TK2/TK3/TK5 had 10/10-passing sim logs and only `frame_cycles.txt` (390 cycles for TK2) - no DSE `summary.json`/`run_manifest.json` yet." | STALE: TK2/TK3/TK5 (and TK9/OVL/P_OC2_TK2) all have summary/csv/manifest/area/timing since 21:30 |
| same | 164 | "`report/` currently contains only ... - the README section 4 experiment report document ... is **pending**." | STALE: report PDF (12 pp in zip, 14 pp in workspace) and html exist |
| same | 175 (F4) | "(a) Experiment report document not yet written ... (b) ... TK2/TK3/TK5 have sim logs ... but no synthesis `summary.json`/`run_manifest.json` ... Either finish DSE ... or ..." | STALE: both resolved |
| same | 191 | "Remaining non-RTL follow-ups: write the experiment report, ... and complete or clearly separate the `P_K` variant (TK2/TK3/TK5) DSE artifacts." | STALE: done |
| same | 160 (adjacent) | Pareto view lists only P_OC1/P_OC2/P_OC3 | True for those 3 but incomplete vs final 8-point frontier (P_OC2_TK2 is dominated, so no false claim) |
| same | 151 (mitigation) | "Snapshot ... at audit time (background agent was still producing variant runs, so late-arriving files may exist beyond this table)" | Frames the table as dated audit-time snapshot; RTL verdict (PASS) unaffected |
| `Lab2_Report_team12/MANIFEST.txt` | 9 | "Lab2_Report_team12.pdf  report PDF (PENDING.txt placeholder if not yet produced)" | Layout legend only; no PENDING.txt exists in zip |
| same | 49 / 51 | "PENDING - expected items not yet present (0)" / "(none - all expected items present)" | 0 pending items; internally consistent, keyword-only risk |
| `Lab2_Report_team12/manifest.json` | ~1275 / ~1282 | `"pending": []`, `"pending_items": 0` | Clean (empty) |
| `Lab2_Report_team12/Lab2_Report_team12.pdf` | report sec. 4.1 / final line | "缺失项以 PENDING 记录" / "未完成项以“—”标注" | Boilerplate; tables contain no PENDING/missing rows (14/14 and 9/9 complete) |

No zip entry contains the string "待补"; `audit_report.md` (lab2_1) has only one false-positive hit (`imem_fill_pending` RTL signal). The most substantive stale text in the zip is therefore `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` lines 163, 164, 175, 191: a TA reading it can see "report pending" and "no synthesis summary yet for TK2/TK3/TK5", which conflicts with the zip's own report and configs. It is a dated audit-time artifact with an explicit caveat and its RTL conclusions are still valid, so the confusion risk is low-moderate rather than a data error, but by the stated rubric (stale content in zip EVIDENCE_OPTIONAL) it is the one **MAJOR** item.

### 2.3 Packaging freshness observation (adjacent, not a notes issue)

- Zip built 21:30:41 contains `Lab2_Report_team12.pdf` = 1,559,561 B, 12 pages, sha256 `773bab714895d408...` (the 21:30:40 build), which matches the 21:30 `lab2_report.html` and is fully consistent with final data.
- During this audit the workspace report was regenerated: `report/lab2_report.html` 21:38:52 (35,634 B) and `report/Lab2_Report_team12.pdf` 21:38:53 (1,564,527 B, 14 pages, sha256 `3c7e32614936...`, prose-polished). Both old (in zip) and new (workspace) PDFs still state 14 configs, "尚未综合：无", pipe-combo lowest CPI / frontier, TK9 95,090.1 and P_OC2_TK2 25,149.5; no "待补"/"10 个配置".
- The zip was NOT rebuilt after 21:38, so `submission/Lab2_Report_team12.zip` no longer matches the current `report/Lab2_Report_team12.pdf`. If the 21:38 PDF is the intended final, re-run `report/package_submission.py` to refresh the zip/manifest hashes (the zip's manifest is internally consistent for its own 21:30 contents).
- Also adjacent: report 4.1 lists "洁净室复现记录" among `EVIDENCE_OPTIONAL` examples, but the zip's `EVIDENCE_OPTIONAL/` contains no cleanroom files (they remain only under `results/lab2_{1,2}/cleanroom_repro/`). `EVIDENCE_OPTIONAL/waveforms/` contains 4 VCDs (lab21_04-branch, 05-loop, 12-copy, lab22_C03), while `results/vcd/README.txt` inside the zip only describes the 3 lab2_1 ones.

---

## 3. Overlap claims vs final report / raw data (check 3)

| Claim (source) | Raw evidence | Verdict |
|---|---|---|
| lab2_1 full suite: `ALL TEST CASES PASSED (56/56)`, `Mean CPI 3.160133088` (repro_guide L82, L172; report sec. 2.4) | `sim_pipe-fwd/summary.json`: 56 cases, all_passed=true, mean_cpi=3.160133088038037; sum instr 169659, sum cycles 509943 (ratio 3.005694) | CORRECT |
| pipe-fwd DSE: status ok, cells 34294, area 150491.32, slack 18.944, timing_met=true, eligible=true, mean_cpi=3.160133088038037 (repro_guide L86-87) | `dse_pipe-fwd/summary.json` matches bit-for-bit; `dse_pipe-fwd/area.rpt` top line 34294 / 150491.320 | CORRECT |
| lab2_2 baseline: 10/10 PASS; C09 f1 / C10 f1 / C10 f2 = 1710 cycles, avg 1710.00 (repro_guide L99-101; report sec. 3.4) | `sim_P_OC1/sim.log` 10 [PASS] + `ALL TEST CASES PASSED (10/10)`; `[FRAME]` 1710/1710/1710; `dse_P_OC1/frame_cycles.txt` average 1710.00 | CORRECT |
| P_OC1 DSE: ok, cells 3896, area 14198.258, slack 2.467, timing_met=true (repro_guide L104) | `dse_P_OC1/summary.json` matches | CORRECT |
| cleanroom repro: lab2_1 56/56 + CPI 3.160133088; lab2_2 10/10 + 1710 cycles (repro_guide L55; report sec. 4.3) | `results/lab2_1/cleanroom_repro/{README.txt,summary.json}` 56/56 all_passed mean_cpi 3.160133088038037, cases.csv identical; `results/lab2_2/cleanroom_repro/sim.log` 10/10, C09/C10 frames 1710 | CORRECT |
| VCS cross-check: lab2_1 56/56 mean CPI identical to all digits; lab2_2 VCS 10/10, frames 1710 (repro_guide L53-54; report sec. 4.3) | `sim_pipe-fwd_vcs/summary.json` mean_cpi 3.160133088038037; `EVIDENCE_OPTIONAL/lab2_2/vcs_check/README.txt` 10/10, 1710/1710/1710 | CORRECT |
| difftest: 20 programs, base + 3 variants, 0 mismatches (repro_guide L52; report sec. 2.4) | `difftest_summary.txt`: programs 20; nofwd/mul8/mul1 20/20 matched, 0 mismatched | CORRECT |
| lab2_1 audit: PASS with notes, 0 BLOCKER / 0 MAJOR / 1 MINOR / 7 NOTE (repro_guide L51) | `results/lab2_1/audit_report.md` L96/L110: BLOCKER 0, MAJOR 0, MINOR 1 (F-01), NOTE 7 (F-02..F-08) | CORRECT |
| RTL fingerprints `03b0386f...` (pipeline.v), `760e008e...` (conv_accel.v P_OC=1), variant prefixes (repro_guide L198-204) | Recomputed sha256: all match; `lab2/lab2_1/verilog/*.v` (6 authored) now equal `rtl_pipe-fwd` baseline (pipeline.v = 03b0386f, NOT 7755ae25) | CORRECT except repro_guide L177 (stale, see Sec. 4) |
| `lab22_cycle_model.md` predictions vs measured, all 9 configs | `python report/notes/cycle_model.py` -> `ALL LOGGED FRAMES MATCH MODEL: True`; frame values match sim logs | CORRECT |
| `lab21_case_cpi_analysis.md` baseline table/total/mean, correlations, variant overview | Re-ran `cpi_analysis.py`: verification block (56 cases, mean 3.160133088, 0 CPI violations, 4 illegal-ending), correlations table, variant sensitivity rho, config overview all match note (script crashes later at `representative_matrices` only because of the `03-mult-add_short.s` typo) | CORRECT (except missing pipe-combo / case-name typo) |
| isa_table baseline claim: 56/56, `all_passed=true`, `mean_cpi~3.1601` | `sim_pipe-fwd/summary.json` matches; sample `.mem` encodings (05-loop `40003520201f00ff`, 86x `0x6bfa8001`, `0x00000555`, `0x47ff041f`) match | CORRECT |
| Compliance checklist row B05 frame cycles 1710/1170/690/630/390/303/270/210/150 | `frame_cycles.txt` for all 9 match | CORRECT |
| Compliance checklist row B06 slacks: TK5/TK9 0.000, TK3 0.002, P_OC2_TK2 0.005, OVL 0.023 | final JSON matches | CORRECT |
| Compliance checklist rows R04/R05/R06/Z01/Z03/A05/A06/A07/G02 ("10 configs", "P_OC2_TK2 —", "no team12 zip", "11 summaries", "pipe-fwd lacks area.rpt") | final report/zip/results contradict these; see Sec. 4 | STALE (was true at 21:22-21:25 scan; resolved 21:30) |

---

## 4. Recommendations (no edits performed): refresh vs acceptable-as-snapshot

### 4.1 Must-fix inside submission zip (recommended before final upload)

1. `results/lab2_2/audit_report.md` (source of `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_report.md`) - **MAJOR (in zip)**:
   - Option A (minimal, preserves audit-time snapshot): append a short dated "Post-audit status (2026-12-16 21:30)" addendum at the end stating: report written (`report/lab2_2` content in `Lab2_Report_team12.pdf`); all 9 configs (incl. P_OC3_TK2/TK3/TK5/TK9, P_OC2_TK2, P_OC3_TK2_OVL) now have `summary.json/.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`; final 8-point Pareto frontier and P_OC2_TK2 dominated by P_OC3; F4 resolved.
   - Option B: edit the four stale sentences and re-package:
     - L163: replace "At audit close, TK2/TK3/TK5 had ... only `frame_cycles.txt` ... no DSE `summary.json`/`run_manifest.json` yet. If they are included ... they need their own synthesis artifacts" with final status (9/9 synthesized; 8-point frontier).
     - L164: delete/replace "`report/` currently contains only ... is **pending**".
     - L175 (F4 row): mark resolved / remove "(a) ... not yet written" and "(b) ... no synthesis ...".
     - L191: remove "write the experiment report" and "complete ... the `P_K` variant (TK2/TK3/TK5) DSE artifacts" from remaining follow-ups (keep `mapped.v`/`genus.log`, `--param` notes if desired).
   - Then re-run `report/package_submission.py` so `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` and manifest hashes update.
   - Note: `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` is clean and needs no change.
2. (Packaging, not notes) Rebuild the zip so `Lab2_Report_team12.pdf` matches the current 21:38 workspace PDF (1,564,527 B, 14 pp, sha256 `3c7e3261...`); the current zip still holds the 21:30 12-page PDF (1,559,561 B).

### 4.2 Workspace notes needing refresh (not in zip -> optional for submission, recommended for repo hygiene)

1. `report/notes/compliance_checklist.md` (highest value refresh):
   - R01 -> PDF 21:30:40 1,559,561 B (or 21:38:53 1,564,527 B if refreshed) + note re-packaging; R02 -> `Lab2_Report_teamXX.pdf` no longer present; R04 -> report now 14 configs, iter-mul32 included; R05 -> P_OC2_TK2 row now 25,149.5 / 7995 / 0.005 / MET; R06/Z01/Z03 -> `submission/Lab2_Report_team12/` + `Lab2_Report_team12.zip` (3,159,799 B, 389 entries, PDF identical, manifest pending=0, no PENDING.txt); Z02 -> no PENDING.txt in new zip, EVIDENCE_OPTIONAL retained.
   - A05 -> 14/14 complete (add iter-mul2 142421.001/31479/19.336/5.425227, iter-mul4 143467.196/31775/19.356/4.228927, pipe-combo 148249.758/32996/12.356/2.824732); A06 -> `dse_pipe-fwd` now has area.rpt/timing.rpt/gates.rpt (all 14 have area+timing); A07/G02 -> "11" -> "14" (all 14 share fingerprints; dse CPI == sim CPI for all 14); update "13 组" -> "14 组" in P0 #1 and Sec. 3 checkboxes; mark Sec. 2 P0 #1-3 and P1 #4-5 as done; keep open items: lab2_2 remaining 6 `gates.rpt`, `genus.log/mapped.*`, `design_note.md` for iter-mul*/pipe-nofwd (P2 #7/#8); tick Sec. 3 checkboxes with updated counts.
2. `report/notes/repro_guide.md`:
   - L30-35, L43-47: package/PDF status -> 14 lab2_1 configs + 9 lab2_2 configs complete, PDF included, no `PENDING.txt`.
   - Sec. 3.1: replace 11 `待补` cells: pipe-nohaz 150444.150/18.916/MET; pipe-bid 150440.969/11.773/MET; pipe-alusub 147743.906/19.194/MET; serial 145943.806/17.571/MET; iter-mul1 141910.848/19.352/MET; iter-mul2 142421.001/19.336/MET; iter-mul4 143467.196/19.356/MET; iter-mul8 144848.474/19.354/MET; iter-mul16 146476.044/19.361/MET; iter-mul32 149609.926/19.331/MET; add pipe-combo row (sim 2.824732; 148249.758/12.356/MET, 32996 cells).
   - Sec. 3.2: replace 6 `待补` cells: P_OC2_TK2 25149.483/0.005/MET (7995); P_OC3_TK2 30123.360/0.521/MET (9827); OVL 33151.360/0.023/MET (11000); TK3 39591.946/0.002/MET (13788); TK5 58228.074/0.000/MET (21674); TK9 95090.133/0.000/MET (37150).
   - L177 item 8: replace "`lab2/lab2_1/verilog/pipeline.v` (sha256 `7755ae25...`) 当前是 pipe-nofwd 变体" with "now baseline `03b0386f...` (all six authored modules match `rtl_pipe-fwd`)"; keep "lab2_1 缺 golden_result/" (still true).
   - L210-216 Sec. 6: update lab2_1/ lab2_2 synthesis rows to 14/14 and 9/9, report row to `report/Lab2_Report_team12.pdf` + `submission/Lab2_Report_team12.zip` (389 entries, pending 0), remove old-zip PENDING wording.
   - Keep snapshot timestamp line updated (or add "superseded by final results" header).
3. `report/notes/lab21_dse_analysis.md` (clearly dated snapshot; if refreshed):
   - L3, L19 (13 -> 14 configs), Sec. 2.1/2.2 (8 + 5 pending -> 14 complete with values in Sec. 0.1), Sec. 3.1/3.2/3.4 (4-point frontier -> 7-point: iter-mul1/mul2/mul4/mul8/mul16/pipe-alusub/pipe-combo; pipe-bid removed from frontier; recompute knee), Sec. 3.3 (add iter-mul32, pipe-bid, pipe-earlyld as dominated; pipe-combo dominates 5 configs), Sec. 4.1/4.3/5.1 (remove "pipe-fwd no area.rpt"; note cache area 101642.494-102072.756 run variance; derived EX 17611.273 / glue 9585.054 no longer match `dse_pipe-fwd/area.rpt`), Sec. 4.2 (iter-mul16/32 results: EX 13591.242/area 146476.044; 149609.926; area/bit ~419.7 for B=1->8 vs ~203.4 for 8->16 and ~195.9 for 16->32 -> not linear beyond B=8; both still CPI > baseline), Sec. 4.4 (pipe-earlyld now 150775.779/34406/18.039/MET, CPI 2.966699, dominated by pipe-combo - not lowest CPI/frontier), Sec. 4.6 (lowest CPI = pipe-combo; remove pending-impact bullet L187), Sec. 5.1 (8 -> 14 summaries; all dirs present), header line "本 note 结论仅对当前 8 个已合成配置成立".
4. `report/notes/lab22_dse_analysis.md` (dated snapshot; smaller refresh):
   - L4 (7/9 -> 9/9), L14 (7 -> 9 manifests), L41-42 (8 `待补` cells -> 95090.133/37150/0.000/MET, +569.69%; 25149.483/7995/0.005/MET, +77.13%), L63-64 (drop "综合待补"), L109-123 (8-point frontier incl. P_OC3_TK9; P_OC2_TK2 dominated by P_OC3 as predicted; remove pending paragraph), L168-169 (AT: TK9 14.264e6 norm 0.587; P_OC2_TK2 17.353e6 norm 0.715), L173 (drop "待补的"), L186 (7 -> 9), L193-198 (replace pending list with resolved note).
5. `report/notes/lab21_case_cpi_analysis.md`:
   - Sec. 4 table (L203-218): add pipe-combo row (2.824732, delta -0.335401 vs baseline; final lowest CPI); reword L253 "未发现/缺失配置：无" (pipe-combo absent from the note but present in results since 21:17); fix case label `03-mult-add_short.s` -> `00-mult-add_short.s` at L270 and L283; optionally add a one-line pointer at L308-310 that DSE area/Pareto is finalized in the report / DSE note.
   - Script `report/notes/cpi_analysis.py` L367: `"03-mult-add_short.s"` -> `"00-mult-add_short.s"` (currently raises `KeyError` at L378; note L5-6 "可重复运行" fails until fixed).
6. `report/notes/git_inventory.md` (optional; dated snapshot): item 4 (L67) and L58-59/L36 refer to removed `Lab2_Report_teamXX` artifacts and are superseded by the 21:30 team12 package; mark as historical or refresh snapshot. Git-tracked counts not re-verified (git disallowed).

### 4.3 Acceptable as-is (snapshots or clean)

- `report/notes/lab22_cycle_model.md` - no stale claims, reproducible (`cycle_model.py` passes).
- `report/notes/isa_table.md` - no stale claims; spot-checked encodings and baseline claim.
- `results/lab2_1/audit_report.md` - clean baseline audit (inside zip, safe).
- `results/lab2_1/audit_variants.md`, `results/lab2_1/lint_report.md`, `results/lab2_2/audit_variants.md`, `results/lab2_2/lint_report.md` - all dated snapshots ("at report/review time" wording) and **not** in the zip; acceptable as historical records, but if anyone greps results/ for "pending"/"待补" they will hit them (add a dated "superseded by 14/9 completed DSE summaries" header if desired).
- `report/notes/lab21_dse_analysis.md`, `lab22_dse_analysis.md` - as clearly dated snapshots they are acceptable if left untouched; refresh only if the workspace notes are meant to mirror the final 14/9-config results.

---

## 5. Verdict

- **Final data vs notes:** No snapshot data point in any note was found to be numerically wrong against the raw JSON/log/area.rpt data (all 8-config lab2_1 values, 7-config lab2_2 values, pending sim CPIs, baseline totals, fingerprints, cleanroom/VCS/difftest claims, cycle model, ISA spot checks verified). The problems are **staleness** (notes written before the last synthesis wave and before pipe-combo/iter-mul2/iter-mul4) plus one script bug (`cpi_analysis.py`) and two label typos in a note.
- **Main deliverable:** Final report PDF/HTML and zip data are consistent with final results (14 lab2_1 configs, 9 lab2_2 configs, 0 pending, frontier/pareto lists match recomputation; repro_guide expected outputs 56/56 CPI 3.160133088 & pipe-fwd 150491.32, 10/10 & 1710 are correct).
- **Inside submission zip:** The `report/notes/*` files are **not** included, and `audit_variants.md`/`lint_report.md` are **not** included. One stale file is inside the zip: `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_report.md` (lines 163, 164, 175/F4, 191 say report is pending / TK2/TK3/TK5 lack DSE summary/run_manifest yet) - the only must-fix-if-repackaging item (minor edit or addendum + re-run packager). `MANIFEST.txt`/`manifest.json`/report PDF contain only zero-item "PENDING" boilerplate.
- **Outside zip (workspace notes):** `lab21_dse_analysis.md`, `lab22_dse_analysis.md`, `repro_guide.md`, `compliance_checklist.md`, `git_inventory.md`, `lab21_case_cpi_analysis.md`, `cpi_analysis.py` need refresh or should be clearly marked as dated snapshots; `lab22_cycle_model.md`, `isa_table.md`, `results/lab2_1/audit_report.md` are clean. `results/lab2_2/audit_variants.md`, `results/lab2_2/lint_report.md`, `results/lab2_1/audit_variants.md`, `results/lab2_1/lint_report.md` are dated, workspace-only snapshots (safe as historical, stale if read as current).
- **Additional observation (not notes):** the workspace report HTML/PDF was regenerated at 21:38:52/53 (14-page PDF, 1,564,527 B) after the 21:30:41 zip build; the zip still contains the 21:30 12-page PDF (1,559,561 B, sha256 `773bab71...`). Re-run the packager if the 21:38 PDF is the intended final deliverable.

Path written: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab\results\verify\notes_consistency_audit.md` (only file created/modified by this audit).
