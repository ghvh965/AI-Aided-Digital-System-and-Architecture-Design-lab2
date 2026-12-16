# Wave-4 strict-TA audit (v4) — final Lab 2 submission, Team 12

Auditor role: strict, skeptical TA. Scope: the submission exactly as it sits on disk at audit start
(`submission/Lab2_Report_team12.zip`, `report/Lab2_Report_team12.pdf`, `report/lab2_report.html`).
Read-only on everything; the only file written in the workspace is this file. No git command was run.
Scratch work was done in the OS temp dir only.

## 0. Artifacts under audit (all hashes/sizes re-measured)

| Item | Measured | Expected | Status |
|---|---|---|---|
| Zip | 4,150,124 B, 399 entries, sha256 `09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5` | same | match |
| Zip integrity | `testzip()=None`, 0 dir entries, 0 duplicates, 0 bad paths, single top folder `Lab2_Report_team12/`, no `build/`, no PDK, no simulator dirs, no `.git`, no dotfiles/`__pycache__` | — | clean |
| Manifest | 397 payload files; **397/397** size+SHA-256 match in **both** `manifest.json` (files[397], `pending=[]`, payload_bytes 9,976,984) and `MANIFEST.txt` (397 hash lines) | — | OK |
| PDF inside zip vs `report/Lab2_Report_team12.pdf` | 1,985,546 B, sha256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` — byte-identical | match | OK |
| `report/lab2_report.html` | sha256 `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587` | match | OK |
| PDF | 12 pages, footers `第 X 页 / 共 12 页` on all 12 pages, title `Lab 2 实验报告（第 12 组）`, author `第 12 组 (Team 12)`, creator `report/build_report.py` | — | OK |
| NEW since v3 (394→399) | `README.txt` (3,307 B), `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` (50,020 B), `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (32,939 B), `EVIDENCE_OPTIONAL/lab2_1/difftest2/{difftest2_summary.md,difftest2_summary.json}` | — | present |
| Original package used for comparison | `C:\Users\DELL\Downloads\lab2\lab2` | — | — |

## 1. Verdict

**PASS WITH MINOR ISSUES — 0 BLOCKER, 0 MAJOR. 12 MINOR (all documentation/evidence-consistency; none
affects data, RTL, or reproducibility of the numbers; M1–M6 are the substantive ones, M7–M12 are wording/
path nits), ~15 NOTE/cosmetic.**

Everything the previous (v3) audit raised as MAJOR is fixed and verified working literally:
- §4.2 paths are now correct against the zip layout and the original-package node layout
  (`lab2_1/configs/<cfg>/rtl/*.v` 9-file overlay, `lab2_2/configs/<cfg>/conv_accel.v`, real
  `build/sim/xrun/<run>/summary.json` via `RUN=$(ls -t build/sim/xrun | head -1)`).
- Root `README.txt` added and its counts/key results are correct.
- All 14 lab2_1 and 9 lab2_2 table rows, the 7+8 Pareto stars, the cycle model, mean CPI 3.160133088038037,
  total instructions 169,659, per-config 56/56 and 10/10, timing MET, and every manifest hash recompute
  exactly from the archived JSON/CSV/RPT/log files inside the zip.
- The variant audits (6 PASS-with-tests + 3 PASS-with-notes, 0 SUSPECT) and difftest2 (30 programs × 9
  variants = 270 comparisons, 0 mismatches) are now backed by files inside the zip and their own numbers agree.
- Formatting fixes confirmed in the rendered PDF: page numbers on every page, fig 2-2 labels no longer
  overlap, table 3.5 fits on p.9, fig 3-4 labels legible, PDF author metadata set.

What a harsh grader can still quote is listed below: one stale RTL header comment that survived from v3
(TK9 / P_OC2_TK2), two shipped variant-audit files that still describe the pre-synthesis state (one of them
is the file §2.4 explicitly points the grader to), a dangling "分析摘要" pointer in §2.4, the team's private
`ssh` line at the top of §4.2, two PDF-wrapped lines in the §4.2 block, and a few small README wording
inaccuracies.

---

## 2. Answers to the six focus questions

### 2.1 §4.2 literal-follow check → paths are CORRECT; only the `ssh` line and PDF line-wrap remain

- **`RUN=$(ls -t build/sim/xrun | head -1)` is right.** `lab2_1/Makefile` target `xrun` runs
  `run/run_tests.py --simulator xrun --name baseline ...`; `run_tests.py` creates
  `ROOT/build/sim/<sim>/<name>_<UTCstamp>_<8hex>/` (`out.mkdir(parents=True)`) and writes `summary.json`
  directly inside it; per-case folders and the compile dir are *inside* that run dir, so `build/sim/xrun/`
  contains only run directories. The archived baseline confirms the exact node path:
  `lab2_1/configs/pipe-fwd/sim_summary.json` → `run_directory =
  /home/s2400012891/ai-design-2026/lab2/lab2_1/build/sim/xrun/baseline_20261216T122451Z_3fef5f7a`.
  Hence after `make xrun`, `RUN=baseline_<stamp>_<hex>` and
  `build/sim/xrun/$RUN/summary.json` exists. `make dse SIM_SUMMARY=... DSE_ARGS='--name pipe-fwd'` matches
  the Makefile `dse` rule and `dse/dse.py run` argparse (`--name`, `--sim-summary`); `read_simulation()`
  enforces the 56/56 summary + `rtl_fingerprint` check exactly as the report note says.
  Nit (NOTE): `ls -t` picks the *newest* dir; if a grader leaves a single-case debug run
  (`make xrun CASE=...`) after the full run, `make dse` fails with "--sim-summary must be a successful full
  56-case result". Not a fault for the documented sequence.
- **Expected console text matches the tool.** `run_tests.py` prints `ALL TEST CASES PASSED (56/56)`, then
  `Mean CPI (56 equally weighted cases): 3.160133088` (`%.9f` of 3.160133088038037), then `Summary: <path>`.
  lab2_2 `make xrun` greps `ALL TEST CASES PASSED (10/10)` from `build/xrun/sim.log`; `[FRAME]` C09/C10 lines
  carry 1710. `make dse DSE_ARGS='--name P_OC1'` is valid for lab2_2 (no `--sim-summary` in that flow).
- **lab2_1 overlay path is correct.** All 14 `lab2_1/configs/<cfg>/rtl/` have exactly 9 `.v`
  (6 student + `regfile.v/icache.v/cachemem.v`, the latter three hash-identical to the originals in every
  config: `1b83b2e1…`, `c2b46862…`, `36ee837a…`), so "备份后覆盖 verilog/" works with `cp
  lab2_1/configs/<cfg>/rtl/*.v <orig>/lab2_1/verilog/` — including `pipe-nofwd` (9 files filled from baseline,
  transparently noted in `MANIFEST.txt`).
- **iter-mul note is correct.** Diff `pipe-fwd → iter-mul8`: `ex_stage.v` adds
  `parameter integer MUL_BITS = 8` + iterative multiplier; `pipeline.v:300` changes to
  `ex_stage #(.MUL_BITS(8)) ex_stage_0`. `iter-mul8 → iter-mul4` differs only in those two lines/values.
- **lab2_2 path is correct.** `lab2_2/configs/<cfg>/conv_accel.v` exists for all 9 configs.
- **Still wrong/misleading in §4.2:**
  1. `ssh -p 11136 s2400012891@10.129.70.17` is still the first line — the team's private node/account; a
     grader following literally cannot run line 1, and the block never says "adjust path / use your own node".
  2. Two lines wrap inside the PDF `<pre>` without a leading `#`; copy-pasting the block from the PDF text
     layer yields two bogus shell lines: `weighted cases): 3.160133088` and
     `（保持给定支持模块与测试不变）`.

### 2.2 Root README.txt → accurate except two wording items

Read in full (59 lines). Verified accurate: 14 lab2_1 configs (list matches), 9 lab2_2 configs, per-config
file lists (16 and 8 files), 12-page PDF, PENDING 0, key results (mean CPI 3.160133088, pipe-combo 2.824732 /
148,249.8 µm², iter-mul1 141,910.8 µm², 7-point Pareto; 1710/1710/1710, P_OC3_TK9 150, P_OC3_TK2_OVL 303 /
33,151.4 µm², 8-point Pareto), `make xrun` expectation lines, no ssh line, references §4.2.
Problems:
- `Synthesis: make dse DSE_ARGS='--name <cfg>' (see the report, section 4.2).` — for **lab2_1** this omits
  `SIM_SUMMARY`, so running it literally yields `mean_cpi: null`, `eligible: false`,
  `eligibility_reasons: ["full_56_case_result_not_attached"]` (dse.py), not the archived area+CPI pair.
  (lab2_2 is fine as written; §4.2 has the right lab2_1 command.)
- `plus dse_rtl.f and GIVEN_SUPPORT_NOTES.txt (unchanged given files)` — `GIVEN_SUPPORT_NOTES.txt` is a
  team-generated packaging note (`Generated (UTC): 2026-12-16T14:00:46Z`), not a given file.
- Trivial: `waveforms (VCD + PNG)` — `EVIDENCE_OPTIONAL/waveforms/` contains VCDs + README only; the PNGs are
  in `EVIDENCE_OPTIONAL/report_assets/`.

### 2.3 Required report elements (course README + lab READMEs + DSE_AREA) → all covered

| Requirement | Location | Status |
|---|---|---|
| lab2_1 design idea / ISA & encoding / microarchitecture / interface & timing / commit-error semantics | §2.1–2.2 | OK |
| lab2_1 AI generation & modification process | §2.3 (4 root causes, 39→56 table) | OK |
| lab2_1 full test results (56/56, mean CPI, CPI breakdown) | §2.4 + 图 2-1 | OK (see M4 for one dangling pointer) |
| lab2_1 required waveforms | 图 3-2/3-3 (still inside §3.4, now with a bridging sentence) | Present; placement NOTE |
| lab2_1 DSE: unified constraints, baseline, optimization directions (6 iter-mul + alusub/bid/combo/earlyld/nofwd/nohaz/serial), area-vs-CPI Pareto | §2.5 + 图 2-2 | OK |
| lab2_2 computation rules / interface timing rules 1–5 | §3.1 | OK |
| lab2_2 dataflow, input/weight buffering & reuse | §3.2 (names output-stationary, xmem 60 B / wmem 54 B, shared input read ×P_OC, weight lanes P_OC / P_K×P_OC, CALC/EMIT serial vs OVL overlap) | OK |
| lab2_2 AI generation & modification | §3.3 | OK but still brief on edit iterations (NOTE) |
| lab2_2 full test results + waveform | §3.4 + 图 3-1 | OK |
| lab2_2 DSE: C09 f1 / C10 f1 / C10 f2, average, area, timing, Pareto | §3.5 + 图 3-4 | OK |
| Team 12 naming (PDF / zip / top folder / manifest) | all `team12` / `Team 12` | OK |
| Zip structure | single top folder, no build/PDK/sim/temp dirs, 4.15 MB | OK |
| Report pages / formatting | 12 pages, footers, captions, metadata; fig 2-2 and table 3.5 fixed | OK (p.12 ~75 % blank, fig titles English — cosmetic) |

### 2.4 Prose vs tables vs zip → consistent; remaining stale evidence enumerated

Recomputed from the zip: all 14 lab2_1 rows (area, cells, slack, MET, mean CPI, Δ, starred set =
{pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1}), all 9 lab2_2 rows
(C09/C10 f1/f2 all equal per config, averages, area, slack, MET, Δ, starred set = all except P_OC2_TK2),
cycle model arithmetic, `dse.mean_cpi == sim.mean_cpi`, `simulation_summary_sha256` links, and
`timing.rpt` `Path 1: MET (… ps)` vs `worst_slack_ns`. §2.4 baseline claims verified against
`lab2_1/configs/pipe-fwd/sim_cases.csv`: 56 cases, 169,659 instructions, mean 3.160133088038037,
`00-halt`/`halt` = 10 cycles / 1 instruction / CPI 10, `03-mult-add-parallel` = 40,115 cycles,
4 illegal-terminal cases (`badnewarr`, `badsub`, `bubble`, `char_at_test`), top-10 CPI share 0.3427
("约三分之一"), `04-branch.s` has 500 `bne`. VCS and clean-room summaries are identical to baseline
(mean CPI 3.160133088038037, `rtl_fingerprint 06bee114…`, `cases.csv` byte-identical between them).
`lab2_1/rtl/*.v` = `configs/pipe-fwd/rtl/*.v` = audit hashes (`03b0386f…` etc.);
`lab2_2/rtl/conv_accel.v` = `configs/P_OC1/conv_accel.v` = `760e008e…`; `dse_rtl.f`/`run_conv.f` byte-equal
to the originals. Given-file counts in §4.3 check out (lab2_1 22 non-doc non-student non-dotfile given
files, 112 test_progs, 280 golden_result; lab2_2 14 given files).

Stale/contradictory text still inside the zip:
- **lab2_1/audit_variants.md** (NEW file): written ~21:03, before `pipe-combo` and before any variant DSE.
  No pointer/addendum. Says "all 11 complete variant directories", "All 12 variants", contains no
  `pipe-combo` at all, "synthesis/DSE was not run for variants so the area claim is not yet measured"
  (N-08, §pipe-alusub), "Only `dse_pipe-fwd/` has a synthesis summary; there are no `dse_<cfg>` area/timing
  results yet" (N-10), "`pipe-nofwd/` is a partial file set (1 file)" — all contradicted by the packaged
  configs (14 dirs × 9 `.v` + `dse_summary.json`/`area.rpt`/`timing.rpt`) and report §2.5/§4.1. Hashes of the
  12 reviewed variants do match the final snapshots.
- **lab2_2/audit_variants.md** (the file §2.4 cites for "6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT"):
  verdict counts and cycle numbers agree with the zip, but the file still says synthesis "not yet run" for
  TK2/TK3/TK5/TK9/P_OC2_TK2/OVL, §3 table "Synthesis artifacts present? … NO — … contain only
  frame_cycles.txt", V4 "Only `frame_cycles.txt` present; no `summary.json` … Complete synthesis for any
  variant cited" — contradicted by the 9 packaged configs with `dse_summary.json`/`area.rpt`/`timing.rpt`
  and report §3.5 (all MET). No pointer/addendum.
- **lab2_2/audit_report.md**: body still has pending wording (L165/166/F4/L191), **but** the blockquote
  pointer at L151 ("statements below … describe the audit-time snapshot … see Post-audit addendum")
  precedes every stale line, and the addendum (L197+) supersedes F4/table — **acceptable**. Minor mismatch:
  addendum says only F1/F3/F5–F10 remain, while the body still scores "MINOR: 4 (F1–F4)" and the report
  §4.3 quotes "4 项流程/记录类 MINOR" (F4 is closed; F2 is an RTL portability note, not "流程/记录").
- **lab2_1/audit_report.md**: 1 MINOR (F-01) + 7 NOTE (F-02…F-08); addendum (L116–124) resolves F-07; matches
  §2.4. (Addendum header says "appended after final packaging" although it is inside the package — cosmetic.)
- **waveforms/README.txt**: VCD/PNG sizes now match the packaged files (1,447,607 / 1,181,675 / 263,724;
  PNGs 288,173 / 498,417 / 478,083) — fixed. Still never lists `lab22_C03.vcd` (736,564 B, md5
  `d0f2e98590dbb0bd4678dd296baf473c` — matches vcs_check README), and all path references are workspace
  paths (`results/vcd/...`, `report/vcd_plot_lab21.py`), not the zip layout.
- **`lab2_2/configs/P_OC3_TK9/conv_accel.v:10`** (and `P_OC2_TK2/conv_accel.v:10`): still
  `// per cycle (default 2*3 = 6 multipliers)` although defaults are `P_OC=3,P_K=9` (27) and
  `P_OC=2,P_K=2` (4). Report table says 27 and 4; `audit_variants.md` itself lists this as V1 MINOR.
  (Was v3 m6 — not fixed.)
- **§2.4 dangling pointer**: "分析摘要见 `EVIDENCE_OPTIONAL/lab2_1/`" — that folder contains audit reports,
  cleanroom, difftest, difftest2, VCS summary, but **no CPI analysis summary**; grep across the whole zip
  finds no `30078`/`0.997`/`Spearman`, so the two numbers ("约 30,078 拍都在等取指", rank correlation 0.997)
  are still unsupported inside the package.
- **git claim** (§1, §4.3 "本地 git 仓库 + GitHub 远端（ghvh965/…），关键里程碑提交记录可回滚"): zero backing
  in the zip (no git log/bundle/commit SHA; `ghvh965` appears 0 times). Still unverifiable (was v3 m3).
- **§3.2** writes `configs/lab2_2/P_OC3_TK* 与 P_OC2_TK2` — in the zip it is `lab2_2/configs/...`
  (inconsistent with the zip-relative `lab2_1/configs/...` used in §2.4/§4.1).
- Evidence READMEs (cleanroom ×2, vcs_check, sim_pipe-fwd_vcs, difftest2, audit addendum
  `results/verify/hidden22/`) use workspace paths (`results/...`, `configs/lab2_2/...`, `C:/Users/...`);
  the referenced files are in the zip under `EVIDENCE_OPTIONAL/...` but the paths don't resolve literally.
  `difftest2_summary.md` lists `difftest2_summary.txt` as an artifact — only `.json`/`.md` are packaged.

### 2.5 Variant audits (6+3) and difftest2 (270) → backed inside the zip; own numbers agree

- `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`: "PASS-with-tests: 6 (P_OC1, P_OC2, P_OC3, P_OC3_TK2,
  P_OC3_TK3, P_OC3_TK5); PASS-with-notes: 3 (P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL); SUSPECT: 0" — matches
  §2.4 verbatim. All cycle values (1710/1170/630/390/270/210/150/690/303) match the zip sim logs.
  (Its synthesis-status lines are stale — see M3.)
- `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` exists (covers 12 configs incl. baseline, 2 PASS-with-tests +
  10 PASS-with-notes, 0 SUSPECT; mean CPI column matches the zip summaries) but omits `pipe-combo` — see M2.
- `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md` + `.json`: 9 variants
  (`earlyld, bid, nohaz, alusub, combo, mul16, mul32, mul4, mul2`) × 30 programs (20 reused + 10 new
  `n21..n30`), 30/30 matched each, mismatched 0 for all 9 = **270** comparisons. Matches §2.3 ("270 组",
  variants "含 pipe-combo") and §4.3 ("20×3 + 30×9 = 330": difftest1 20×3, all `matched=20, mismatched=0`).
- lab2_2 audit_report numbers "2220 random legal parameter combinations", "120 frames + 40 aborts" match
  §2.4/§3.3.

### 2.6 Typo / format issues a grader would notice in the PDF

- Fixed and verified: page numbers (`第 X 页 / 共 12 页` on all 12 pages), PDF author/title metadata,
  fig 2-2 labels legible and non-overlapping, table 3.5 on one page with readable `说明` column, fig 3-4
  labels legible, footer boilerplate ("未完成项以'—'标注") and workspace footer removed, m10 wording fixed
  ("几乎不增加面积…CPI 分别降了约 2.0% 和 3.3%").
- Remaining cosmetic: p.12 holds only 4 bullets (~75 % blank); figure titles still English
  ("PARETO FRONT (stars) - lower-left is better"); p.3 one justified line is stretched
  (`memory.out 、 终止状态和指令数全部一致，0 失配（见`); table 2.5 spans p.4–5 with repeated header but no
  "续表"; waveform figure footers cite workspace paths (`results/vcd/...`, `report/vcd_plot_lab21.py`);
  `MANIFEST.txt:10` still has the `PENDING.txt placeholder` boilerplate (harmless: PENDING list is `(0)`).
- Path names in the report vs zip: `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs`,
  `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md`,
  `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`, `lab2_1/configs/pipe-fwd/sim_cases.csv`,
  `GIVEN_SUPPORT_NOTES.txt` all exist at exactly those names; `EVIDENCE_OPTIONAL/lab2_1/` exists as a
  directory but has no "分析摘要" (M4); `configs/lab2_2/...` in §3.2 does not exist (M12).

---

## 3. Prioritized issue list (remaining)

### MINOR

**M1 (was v3 m6, unfixed): stale multiplier-count comment in two submitted RTL snapshots.**
`lab2_2/configs/P_OC3_TK9/conv_accel.v:10` — `// per cycle (default 2*3 = 6 multipliers)`, defaults
`P_OC=3, P_K=9` → 27 mult/cycle; `lab2_2/configs/P_OC2_TK2/conv_accel.v:10` — same comment, defaults
`P_OC=2, P_K=2` → 4 mult/cycle. Report §3.5 says 27 and 4; `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`
V1 already calls it a MINOR doc defect. (`P_OC3_TK2` "2*3 = 6" is numerically right.)
Fix: do **not** hand-edit the snapshots (the file sha256 is recorded in `run_manifest.json`/`dse_summary`
and would break the traceability link). Either re-run sim+DSE for those two configs after fixing the
comment, or leave the RTL untouched and add one line to `README.txt` / the lab2_2 audit addendum saying
"V1 stale comment in TK9/PO2_TK2 snapshots is known; RTL behaviour unaffected".

**M2: `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` is a pre-final snapshot with now-false statements and no
addendum/pointer.** Says 11 complete dirs / "All 12 variants", has no `pipe-combo` (the best-CPI, Pareto-star
config the report headlines), "synthesis/DSE was not run for variants", "Only `dse_pipe-fwd/` has a
synthesis summary; there are no `dse_<cfg>` area/timing results yet", "`pipe-nofwd/` is a partial file set
(1 file)". Contradicts report §2.5/§4.1 and the zip. Fix: append a "Post-audit addendum (final state)"
paragraph like the lab2_2 audit_report: 14 configs, all synthesized/timing-MET, `pipe-combo` =
`pipe-alusub` ex_stage + `pipe-bid` if_stage + `pipe-earlyld` mem_stage + combo pipeline (hashes
`b2da9da787a9` / `dc1e9b6dec45` / `563ad2ab9eea` / `2a016a65909d`), covered by difftest2 30/30; or
regenerate the file.

**M3: `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (cited by §2.4) still says the 6 TK/OVL variants have no
synthesis artifacts.** Rows: "synthesis not yet run for this variant" (TK2/TK3/TK5/TK9/PO2_TK2/OVL);
§3 table: "Synthesis artifacts present? … NO — … contain only `frame_cycles.txt`"; V4: "Only
`frame_cycles.txt` present; no `summary.json` … Complete synthesis for any variant cited in the experiment
report". All 9 config dirs now contain `dse_summary.json`/`.csv`, `run_manifest.json`, `area.rpt`,
`timing.rpt` and report §3.5 tabulates them. Fix: append an addendum/pointer (verdict counts 6+3, 0 SUSPECT
and the cycle numbers are already correct).

**M4: §2.4 "分析摘要见 EVIDENCE_OPTIONAL/lab2_1/" is a dangling pointer.** No file in that folder is a CPI
analysis summary; `30078` and `0.997` appear nowhere in the zip. Fix: add a short
`EVIDENCE_OPTIONAL/lab2_1/notes_case_cpi.md` with the 03-mult-add-parallel fetch-wait decomposition
(40,115 cycles, ~30,078 waiting on fetch) and the iter-mul4 ΔCPI vs mulq-share rank correlation (0.997), or
change the sentence to point only to `lab2_1/configs/pipe-fwd/sim_cases.csv` and drop the two figures.

**M5: §4.2 still opens with the team's private `ssh -p 11136 s2400012891@10.129.70.17`.** A TA cannot execute
line 1; also exposes the team's node user/IP/port in the PDF. Everything after it is portable (the `cd
~/ai-design-2026/...` example path is the one used in the course README). Fix: replace with
`# 登录你自己的 XLAB 节点（路径按自己的上传位置调整）` and drop the address.

**M6: two §4.2 lines wrap in the PDF without a `#` continuation.** PDF text layer has
`make xrun … Mean CPI (56 equally` / `weighted cases): 3.160133088` and `# lab2_1：…wb_stage}.v` /
`（保持给定支持模块与测试不变）`; copying the block from the PDF injects two bogus shell lines. Fix: shorten
those two comments or move the parentheticals out of `<pre>`; rebuild PDF+zip.

**M7: `README.txt` lab2_1 synthesis quick-start omits `SIM_SUMMARY`.** "Synthesis:
`make dse DSE_ARGS='--name <cfg>'`" produces `mean_cpi: null`, `eligible: false`
(`full_56_case_result_not_attached`) in lab2_1. Fix: show the §4.2 form
(`make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name <cfg>'`) for lab2_1 and note
lab2_2 `make dse DSE_ARGS='--name <cfg>'` needs no summary.

**M8: `README.txt` mislabels `GIVEN_SUPPORT_NOTES.txt` as an "unchanged given file"** (it is a generated
packaging note). Fix: "plus `dse_rtl.f` (unchanged given file) and the generated `GIVEN_SUPPORT_NOTES.txt`".

**M9 (was v3 m3, unfixed): git/GitHub claim unbacked inside the zip.** §1 and §4.3 claim a local git repo,
GitHub remote `ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2`, and rollback-able milestone
commits; no git log/bundle/commit SHA is packaged (`ghvh965` 0 hits). Fix: ship a one-page
`git log --oneline` excerpt under `EVIDENCE_OPTIONAL/` or soften to "development used git locally".

**M10: `EVIDENCE_OPTIONAL/waveforms/README.txt` still omits the one lab2_2 VCD that sits in the same folder
(`lab22_C03.vcd`, 736,564 B)** and cites workspace paths (`results/vcd/...`, `report/...`). Its sizes for the
three lab2_1 VCDs and the three PNGs are now correct. Fix: add one line for `lab22_C03.vcd` (source of 图 3-1;
md5 `d0f2e985…`) and a "paths below are workspace paths; in this zip see `EVIDENCE_OPTIONAL/waveforms/` and
`EVIDENCE_OPTIONAL/report_assets/`" note.

**M11: §4.3 mischaracterizes the lab2_2 audit findings.** "另有 4 项流程/记录类 MINOR、6 项 NOTE": F2
(`always @*` sensitivity to unpacked-array word in the 1×1×1 corner) is an RTL portability note, not a
process/record item, and F4 (report pending / TK variants missing synthesis) is declared superseded by the
audit addendum. Fix: "另有 4 项 MINOR（F1/F2/F3/F4，其中 F4 已由 addendum 关闭）、6 项 NOTE".

**M12: §3.2 uses the workspace path `configs/lab2_2/P_OC3_TK*`** instead of the zip path
`lab2_2/configs/P_OC3_TK*` (everything else in §4.1/§2.4 is zip-relative).

### NOTE (no points on their own)

- §4.2 `RUN=$(ls -t build/sim/xrun | head -1)` is verified correct, but is fragile to a newer single-case
  debug run dir; a `grep -F 'Summary:'` or `ls -td build/sim/xrun/*/` variant would be more robust.
- lab2_2 all 9 `run_manifest.json`/`dse_summary.json` record `architecture_params: {}` (params baked into
  each snapshot's defaults; traceability via `input_files` sha256); report §3.2/§3.5 + the archived
  `conv_accel.v` per config make it checkable, but the report doesn't say why the field is empty.
- 图 3-2/3-3 (lab2_1 waveforms) still live in §3.4 (lab2_2 chapter); a bridge sentence was added and §2.2
  describes the same mechanisms, but there is no forward pointer in §2.2/§2.4.
- §3.3 "修改过程" is still one long sentence ("参数化/小改", then lists configs); it does not describe edit
  iterations or defects fixed while deriving P_K/OVL (generation, audit, model check, VCS, cleanroom are
  covered).
- 图 3-3 caption says `cycles 52–55 mem_stall_w=1`; the waveforms README says `mem_stall_w` is high over
  50–55 (50.0–50.7 + 51.0–55.7). Caption also mentions cycle 50 `mem_stall_w=1`, so not contradictory.
- "icache 128 行×8 B" vs dead `ICACHE_IDX_BITS 5` (=32) macro in given `icache.v` — still no footnote.
- Lab2_2 audit body still scores 4 MINOR while the addendum closes F4 (see M11); the inline pointer at L151
  is placed before all stale text, so this is acceptable if left as is.
- lab2_1/audit_report addendum header "appended after final packaging" while embedded in the package.
- `difftest2_summary.md` lists `difftest2_summary.txt` as an artifact that is not packaged (only `.json`/`.md`).
- Evidence READMEs still carry workspace paths (`results/...`, `configs/lab2_2/...`, `C:/Users/...`) and the
  team node user/IP; the files exist in the zip under `EVIDENCE_OPTIONAL/`. Same privacy style as v3 n8.
- Table 2.5 splits p.4–5 without "续表" (header repeats); p.12 ~75 % blank; figure titles in English; p.3
  one stretched justified line; `MANIFEST.txt:10` PENDING boilerplate.
- §4.3 count basis differs between labs ("22 个非文档给定文件" excludes README/DSE_AREA/`.gitignore`;
  "14 个给定文件" for lab2_2 includes them) — both numerically correct.
- "约 82%" storage share and the "30 个随机程序" per-variant cycle deltas rely on analysis not packaged;
  not quoted by any evidence file.
- Zip does not include `gates.rpt`/`mapped.v`/`mapped.sdc`/`genus.log` (unchanged from v3 n3; submission
  requirement is `summary.json`/`summary.csv`/`run_manifest.json`, which are present).

---

## 4. Bottom line for the team

If there is time for one more rebuild (PDF + zip + manifests), do these in order:
1. M7/M8/M1: fix `README.txt` (lab2_1 `make dse SIM_SUMMARY=…` line; `GIVEN_SUPPORT_NOTES.txt` wording;
   optional note about the TK9/PO2_TK2 stale comment instead of editing the hash-tracked snapshots).
2. M2/M3: append a "Post-audit addendum (final state)" to both `audit_variants.md` files (14 configs incl.
   `pipe-combo`, all synthesized/timing-MET; 9 lab2_2 configs all synthesized). This is the item most
   likely to be quoted back by a harsh grader, because §2.4 points at the lab2_2 variant audit.
3. M4/M5/M6/M9/M11/M12: ship or remove the case-CPI note, drop the private `ssh` line, unwrap the two §4.2
   lines, add/soften the git claim, fix the "4 项流程/记录类 MINOR" wording and the `configs/lab2_2` path.
Everything else is cosmetic or was already verified correct: the data, RTL, DSE archives, manifests,
Pareto sets, cycle model, variant-audit verdict counts, difftest1/2 numbers, and the §4.2 command paths
now reproduce literally (modulo the `ssh` line) and recompute exactly from the zip.
