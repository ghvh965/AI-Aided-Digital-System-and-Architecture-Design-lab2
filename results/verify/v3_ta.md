# Lab 2 — Team 12 submission: strict TA audit (v3)

Auditor role: strict, skeptical TA. Scope: the submission as it exists on disk at audit start; read-only on everything except this file. No git commands were run.

## 0. Artifact under audit

| Item | Value |
|---|---|
| Zip | `submission/Lab2_Report_team12.zip`, 3,197,746 bytes, 394 entries |
| Zip SHA-256 (measured) | `00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255` — **matches the expected hash; no repackage happened** |
| PDF (separate) | `report/Lab2_Report_team12.pdf`, 1,569,913 bytes, SHA-256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` |
| PDF inside zip | byte-identical to `report/Lab2_Report_team12.pdf` (same SHA-256) |
| Original package used for comparison | `C:\Users\DELL\Downloads\lab2\lab2` (`README.md`, `lab2_1/{README.md,DSE_AREA.md,Makefile,run,dse,...}`, `lab2_2/{README.md,DSE_AREA.md,Makefile,run,dse,src}`) |
| Extracted zip | 392 payload files + `MANIFEST.txt` + `manifest.json`; single top folder `Lab2_Report_team12/`; no `build/`, no PDK, no simulator dirs, no `.git` |

## 1. Verdict

**PASS WITH ISSUES — no BLOCKER. 1 MAJOR (documentation-only: §4.2 reproduction commands do not work literally), 10 MINOR, 10 NOTE.**

- All hard deliverables are present and internally consistent: source, per-config RTL snapshots, full sim records, DSE summaries/reports/manifests, figures, VCDs, audit/cleanroom/VCS evidence, and a machine-verified manifest (392/392 payload files match size+SHA-256, `pending=[]`).
- Every number in both DSE tables, both Pareto frontiers, the cycle model, the mean CPI and the reported counts was recomputed from the archived JSON/logs and **matches**. All 14 lab2_1 configs are 56/56 + `timing_met=true`; all 9 lab2_2 configs are 10/10 + `timing_met=true`. No config should be excluded, none on the reported frontiers is dominated, none dominated is starred. No invented numbers were found.
- The MAJOR is purely a reproducibility-documentation defect: a grader who follows §4.2 **literally** gets wrong paths for all 22 non-baseline configs, a non-executable `<run>` placeholder, and an ssh line to the team's private node. The data needed to reproduce is in the zip, so this is an easy text fix, not a re-run.

---

## 2. Issue list (prioritized)

### MAJOR

**M1. §4.2 reproduction commands are wrong / not executable for the non-baseline configs and environment** (PDF p.11, §4.2 code block)
Evidence:
- `# 其它配置：以 configs/lab2_1/<cfg>/ 整套 9 文件替换 verilog/ 后重复上面两步`
  - There is no `configs/lab2_1/...` in the zip. Actual layout (verified from the zip and §4.1): `Lab2_Report_team12/lab2_1/configs/<cfg>/rtl/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage,regfile,icache,cachemem}.v`. The `<cfg>/` level also holds 7 non-RTL files (`sim_summary.json`, `sim_cases.csv`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`), so `cp lab2_1/configs/<cfg>/* verilog/` (the literal reading of "整套 9 文件") would copy the wrong set and create `verilog/rtl/`.
- `# 其它配置：替换 configs/lab2_2/<cfg>/conv_accel.v 后重复` — actual path is `lab2_2/configs/<cfg>/conv_accel.v` (9 configs: P_OC1, P_OC2, P_OC2_TK2, P_OC3, P_OC3_TK2, P_OC3_TK2_OVL, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9).
- `make dse SIM_SUMMARY=build/sim/xrun/<run>/summary.json DSE_ARGS='--name pipe-fwd'` — `<run>` is a placeholder, and in bash `<run>` is parsed as an input redirection, so literal copy-paste fails. The real directory is `build/sim/xrun/<name>_<UTCstamp>_<8hex>/summary.json` (`lab2_1/run/run_tests.py:247`, printed as `Summary: ...` at `:297`). Also `--name pipe-fwd` must be changed per config or the run is mislabelled.
- `ssh -p 11136 s2400012891@10.129.70.17` is the team's own XLAB node and account; a grader cannot use it. (`cd ~/ai-design-2026/lab2/lab2_1` is acceptable since that is the example upload path from the course README, but §4.2 never says "adjust to your own path".)
- What *is* correct: `cd lab2_2 && make xrun && make dse DSE_ARGS='--name P_OC1'`, and `cd lab2_1 && make xrun && make dse SIM_SUMMARY=<printed path> DSE_ARGS='--name pipe-fwd'` — both match the original `Makefile`s (`xrun`, `dse` targets) and `DSE_AREA.md`.
Impact: baseline for both labs is reproducible; all 13 other lab2_1 configs and 8 other lab2_2 configs require the grader to guess the corrected paths. With a strict TA "follow the text literally" check, this loses marks.
Fix: rewrite the §4.2 block with zip-relative paths, e.g.
```
# 其它 lab2_1 配置（以 pipe-combo 为例）
cp Lab2_Report_team12/lab2_1/configs/pipe-combo/rtl/*.v <orig>/lab2_1/verilog/
cd <orig>/lab2_1 && make xrun         # 记下控制台 Summary: 路径
make dse SIM_SUMMARY=<上一步打印的 summary.json> DSE_ARGS='--name pipe-combo'
# 其它 lab2_2 配置
cp Lab2_Report_team12/lab2_2/configs/P_OC3_TK3/conv_accel.v <orig>/lab2_2/src/conv_accel.v
```
Delete the personal `ssh` line (say "登录你自己的 XLAB 节点").

### MINOR

**m1. No README / reproduction guide of its own at the zip root.**
Opening `Lab2_Report_team12.zip` shows only `Lab2_Report_team12.pdf`, `MANIFEST.txt` (86 KB, mostly hash lines), `manifest.json` (133 KB), and the data folders. The only how-to-run text is §4.2 on p.11 of the PDF; `MANIFEST.txt` has a useful `Layout` block but no commands. Because the course README only requires the PDF + source/results archive, this is not a blocker, but combined with M1 there is no self-contained, correct "open the zip and run" path. Fix: add a ~15-line `README.txt` at zip root: layout, the 4 correct commands, config→(P_OC,P_K,variant)→RTL hash table, and note that `dse_rtl.f`/`run_conv.f` are unchanged copies of `dse/rtl.f`/`run/conv.f`.

**m2. Report cites workspace-only files that are not in the zip.**
- §2.4: "详细数据在 `report/notes/lab21_case_cpi_analysis.md`" (source of "约 30078 拍都在等取指", Spearman 0.997, per-case decomposition) — not in the zip.
- §2.4: "记录在 `results/lab2_1/sim_pipe-fwd_vcs`" — in the zip it lives at `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs`.
- Footer p.12: "报告由 `report/build_report.py` 依据 `results/` 下实测数据自动生成" — neither exists in the zip.
- `EVIDENCE_OPTIONAL/lab2_2/audit_report.md:207` cites `results/verify/hidden22/` — not in the zip.
- `EVIDENCE_OPTIONAL/*/cleanroom_repro/README.txt` and `*_vcs/README.txt` cite `results/...`, `configs/lab2_2/...`, `~/var_*` node dirs.
A grader holding only the zip cannot resolve any of these. Fix: remap to zip paths or ship the notes under `EVIDENCE_OPTIONAL/`.

**m3. Three report claims have no evidence inside the zip.**
- §2.4: "变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT" — grep over the whole extracted zip finds no such artifact (only the baseline `lab2_2/audit_report.md` exists).
- §4.3 / §1: "本地 git 仓库 + GitHub 远端（ghvh965/...），关键里程碑提交记录可回滚" — no git log, bundle, or commit SHA anywhere in the zip; unverifiable.
- §1: "洁净室复现确认过：把提交的模块覆盖回原始包，测试结果、周期数、**面积**都与提交一致" — both cleanroom READMEs document only simulation (56/56, 10/10, cycles); no clean-room synthesis/area figures are recorded.
Fix: ship the variant review + a git log excerpt (or drop the claims), and remove "面积" from the clean-room sentence (or archive the clean-room `dse` summary).

**m4. `EVIDENCE_OPTIONAL/lab2_2/audit_report.md`: addendum present, but contradictory stale body text remains.**
The "Post-audit addendum" is present (lines 195–205) and correctly supersedes F4. However the body still states, in present tense:
- L151 "background agent was still producing variant runs, so late-arriving files may exist beyond this table"
- L163 "TK2/TK3/TK5 ... only `frame_cycles.txt` ... — no DSE `summary.json`/`run_manifest.json` yet"
- L164 "the README §4 experiment report document ... is **pending**"
- L175 (F4) "Experiment report document not yet written ... TK2/TK3/TK5 ... no synthesis `summary.json`/`run_manifest.json`"
- L191 "Remaining non-RTL follow-ups: write the experiment report ... complete or clearly separate the `P_K` variant (TK2/TK3/TK5) DSE artifacts."
A grader who quotes these against the team ("the team's own audit says the report was pending and 3 configs had no DSE") is technically answered by the addendum, but the file contradicts itself. Fix: add an inline `[SUPERSEDED by addendum]` marker at L151/163/164/F4/L191 or regenerate the audit report.

**m5. `EVIDENCE_OPTIONAL/waveforms/README.txt` has stale sizes and omits one packaged VCD.**
- README lists `lab21_05-loop.vcd` = 1,181,835 B and `lab21_12-copy.vcd` = 263,883 B; packaged files are 1,181,675 B and 263,724 B (VCD headers: 05-loop is an xrun run from 12:52:35, 12-copy from 12:47:15 — README figures are from earlier runs). `lab21_04-branch.vcd` (1,447,607 B) matches.
- The same folder contains `lab22_C03.vcd` (736,564 B, VCS, `1ps` timescale) which this README never mentions; it is documented only in `EVIDENCE_OPTIONAL/lab2_2/vcs_check/README.txt`. Fix: update the two numbers and add a `lab22_C03.vcd` entry (it is the source of 图 3-1).

**m6. Stale/wrong source comment in a submitted RTL snapshot: `lab2_2/configs/P_OC3_TK9/conv_accel.v:10`.**
Says "default 2*3 = 6 multipliers" while the module defaults in that file are `P_OC=3, P_K=9` (27 multipliers/cycle, as the report table says). `diff` vs `P_OC3_TK2/conv_accel.v` shows only line 24 (`P_K = 2` → `9`) was changed, so the header comment was never updated. A grader reading the fastest config's RTL sees a comment that contradicts both the code and the report. Fix the comment (8 configs are fine; TK3/TK5/TK2 comments match).

**m7. Presentation defects a grader will notice.**
- 图 2-2 (PDF p.5; `EVIDENCE_OPTIONAL/report_assets/fig_lab21_pareto.png`): four labels — `pipe-earlyld`, `pipe-bid`, `pipe-fwd`, `pipe-nohaz` — are drawn on top of each other at the top-left cluster and are **unreadable** (render shows "piipe-earlyld"/"pipe-fwd"/"pipe-nohaz" overlapping). These are 4 of the 14 configs; the table has them, the figure does not.
- Table 3.5 (PDF p.8–9): the `说明` column is ~1.5 cm wide, so every description wraps to one phrase per line (e.g. "输出通道并 / 行 + 2 抽头并 / 行：6 乘法器 / 拍；…") and the 9-row table spans two pages with mostly empty number cells. Table 2.5 (p.4–5) is fine by comparison.
- Page 12 contains only 5 lines (2 bullets + footer), leaving ~80 % of the page blank; no page numbers/footers anywhere in the 12-page PDF; no "续表" markers when tables cross pages (the header row does repeat, which is good).
- Figure titles are English ("PARETO FRONT (stars) - lower-left is better") in an otherwise Chinese report; PDF metadata `author` is empty (title is set).
- Caption 图 3-3 says "cycles 52–55 mem_stall_w=1"; `EVIDENCE_OPTIONAL/waveforms/README.txt` says `mem_stall_w` is high over cycles 50–55 (store stall included). The caption only describes the load wait; slightly imprecise.
Fix: nudge the 4 overlapping labels, widen `说明` and shorten its text, renumber/reflow to avoid the near-empty page, add page numbers.

**m8. lab2_1 waveform figures are placed in the lab2_2 section.**
图 3-2 (05-loop branch flush) and 图 3-3 (12-copy load/store handshake) are `lab2_1` evidence, but they sit in §3.4 "全量功能测试结果与波形" of `lab2_2` with 3-x numbers, and §2 never cross-references them. Reading §2, the lab2_1 "必要波形" requirement looks unmet; the content exists only by accident of reading §3.4. Fix: move to §2.4/§2.6 and renumber (then §3.4 keeps only 图 3-1 C03 waveform).

**m9. lab2_2 required content is thin on dataflow / buffering / reuse (README §4: "说明采用的数据流、输入与权重如何缓存或复用").**
§3.2 gives 2 sentences: `xmem` (60 B) / `wmem` (54 B) 8-bit register arrays, and "对 P_OC 个输出通道并行累加（共享输入读 + P_OC 路权重读）". Missing: the dataflow category is never named (the RTL comment itself says "output-stationary"), no reuse quantification (input word shared by P_OC×P_K products; weights re-read for every (oy,ox) and re-read ⌈9/P_K⌉ times when P_K<9; no weight reuse across spatial positions; no input reuse across `ox/oy` windows), no word on why OS was picked over WS/IS/systolic/Winograd (refs are provided), and the "AI 生成与修改过程" in §3.3 is one sentence for generation ("第一次提交就过了全量 10/10") plus one for parameterisation; the actual modifications for the P_K/OVL variants are not described. Fix: add one paragraph (dataflow name, reuse counts, buffer cost vs alternatives) and 3–4 sentences on how the RTL was edited for P_K and OVL and what broke/was fixed.

**m10. §2.5 prose contradicts the table for pipe-nohaz / pipe-bid.**
Text: "摘掉 load-use 气泡（pipe-nohaz）和把分支提前到 ID 解析（pipe-bid）几乎不增加面积". Table and JSON: 150,444.15 and 150,440.97 µm² vs baseline 150,491.32 µm², i.e. **-0.03 %** (slightly *smaller*), not "increase". Numbers are right, wording is wrong. Fix: "面积基本不变（约 -0.03 %）".

### NOTE (no points lost by themselves; fix cheaply)

- **n1. Zero-slack frontier points.** `P_OC3_TK5` and `P_OC3_TK9` both report `Path 1: MET (0 ps)` in `timing.rpt` (`worst_slack_ns: 0.0`, `timing_met: true`); `P_OC3_TK3` 2 ps, `P_OC2_TK2` 5 ps, `P_OC3_TK2_OVL` 23 ps. This is legitimate MET and the report is honest ("TK5/TK9 直接 0.000 ns"), and the rule in `lab2_2/DSE_AREA.md` admits them. But the two fastest points (including the claimed fastest config) sit exactly on the 10 ns boundary; a re-synthesis with a different Genus patch/CPU count can flip them to VIOLATED and would silently remove them from the frontier. Suggest stating the fragility explicitly or adding one pipelined/balanced-adder variant for margin.
- **n2. lab2_2 DSE records `"architecture_params": {}` for all 9 configs.** `dse_summary.json`/`run_manifest.json` carry no `P_OC`/`P_K` values (params baked into RTL defaults; traceability is only `input_files[0].sha256` of `conv_accel.v`). Also 5 of 9 syntheses ran in separate scratch trees (`run_directory` .../`var_tap22`, `var_tap35`, `var_tapx`, `var_ovl22`). I verified that `constraint_sha256` (00912f34… = original `ideal_clock.sdc`), `synthesis_script_sha256` (cb6a1597… = original `synth_area.tcl`), `runner_sha256` (5ae1c0a0… = original `dse.py`) and `library_sha256` (d80ed67b…) are identical across all 9, so the comparison is valid — but the report never explains this. Suggest adding a config↔(P_OC,P_K,sha256) table or re-running with `--param`.
- **n3. Archived DSE dirs omit auxiliary reports.** Only `area.rpt`/`timing.rpt` are kept; `gates.rpt`, `genus.log`, `mapped.v`, `mapped.sdc` are absent (lab2_2 6 of 9 configs also lack `gates.rpt`). Not required by README §4 or `DSE_AREA.md` §4's submission list, but limits independent area-breakdown checks. (Same as lab2_2 audit F3.)
- **n4. Aggressive lab2_1 variants were only validated on the 56 public tests.** The 20-program differential test covered base/`pipe-nofwd`/`iter-mul8`/`iter-mul1` (`EVIDENCE_OPTIONAL/lab2_1/difftest/difftest_summary.txt`); frontier point `pipe-combo` and `pipe-nohaz`/`pipe-bid`/`pipe-earlyld`/`pipe-alusub`/`serial` have no difftest. Passing 56/56 is the stated eligibility rule, so this is not a violation; adding `pipe-combo` to the difftest would materially strengthen the "lowest-CPI" claim.
- **n5. `MANIFEST.txt:10` boilerplate:** "Lab2_Report_team12.pdf report PDF (PENDING.txt placeholder if not yet produced)". Harmless; `PENDING - expected items not yet present (0)` is correct and `manifest.json.pending == []`. But a naive "PENDING" grep hits this line.
- **n6. `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` F-07 (L72, L93)** describes a transient workspace state (workspace `pipeline.v` = no-forwarding variant `7755ae25…`, `golden_result/` missing). The delivered `lab2_1/rtl/pipeline.v` is `03b0386f…`, identical to the audited `rtl_pipe-fwd` snapshot and to `configs/pipe-fwd/rtl/pipeline.v`; no contradiction with the delivery, but a grader may ask "which one was audited". A one-line "final package contains the audited snapshot" note would close this.
- **n7. ICache geometry can look wrong at a glance.** Report says "128 行×8 B 直接映射（cachemem128x64）". Given `verilog/icache.v:2` defines `ICACHE_IDX_BITS 5` (`ICACHE_LINES = 32`) but the macro is dead: `current_index` is 7 bits (`proc2Icache_addr[9:3]`) and `cachemem.v` is `data/tags [127:0]` indexed by 7 bits. So 128 lines is the correct effective size. Worth a footnote in the report because a TA skimming `icache.v` will think "32".
- **n8. Provenance/private data.** Team node user/IP/port (`s2400012891@10.129.70.17:11136`) appears in §4.2 and in the evidence READMEs/`run_directory` fields; local Windows paths (`C:/Users/DELL/...`) appear in `MANIFEST.txt`, `manifest.json`, audit/cleanroom READMEs, and several `run_manifest.json`/`summary.json` fields. Not a grading rule, but graders usually prefer not to see personal paths/hosts in a submission.
- **n9. `submission/` contains an unpacked staging copy** `submission/Lab2_Report_team12/` (same 394 files) next to the zip; harmless, the zip is authoritative and matches the expected hash.
- **n10. Footer boilerplate:** "未完成项以'—'标注" (p.12) — no "—" appears anywhere; also "(另有仿真完成但尚未综合的配置：无)" (§2.5) is awkward phrasing. Cosmetic.

---

## 3. Verification detail (what was actually checked and found correct)

### 3.1 §4.1 vs zip
Every claim in §4.1 resolves:
- `lab2_1/rtl/`: `pipeline.v`, `if_stage.v`, `id_stage.v`, `ex_stage.v`, `mem_stage.v`, `wb_stage.v`, `dse_rtl.f`, `GIVEN_SUPPORT_NOTES.txt`. `dse_rtl.f` SHA-256 = `2342b07e…` = original `lab2_1/dse/rtl.f`. Given support modules are not duplicated at top level (stated in `GIVEN_SUPPORT_NOTES.txt`); all 14 config snapshots carry `regfile.v`/`icache.v`/`cachemem.v` with hashes equal to the original package (`1b83b2e1…`, `c2b46862…`, `36ee837a…`).
- `lab2_1/configs/<cfg>/` (14: iter-mul1/2/4/8/16/32, pipe-alusub/bid/combo/earlyld/fwd/nofwd/nohaz, serial): each has `rtl/` with 9 `.v`, plus `sim_summary.json`, `sim_cases.csv`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` (224/224 files present).
- `lab2_2/rtl/`: `conv_accel.v` (= `configs/P_OC1/conv_accel.v`, SHA-256 `760e008e…` = audited canonical snapshot), `dse_rtl.f` (= original `a9f24860…`), `run_conv.f` (= original `85bc6f87…`).
- `lab2_2/configs/<cfg>/` (9): `conv_accel.v`, `sim.log`, `frame_cycles.txt`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` (72/72 present).
- `EVIDENCE_OPTIONAL/`: 84 files (audit reports, cleanroom ×2, difftest + 20 `.s` + 4 RTL snapshots, VCS summaries, 4 VCDs, 6 figure PNGs).
- `manifest.json`: 392 payload files checked against extracted bytes — **0 missing, 0 size/SHA mismatches**; only `MANIFEST.txt`/`manifest.json` excluded (as declared). `pending=[]`.

### 3.2 lab2_1 DSE (all recomputed from archived JSON)
All 14 configs: `sim_summary.test_count=56`, `all_passed=true`, `all_cases_passed=true`, `eligible_for_comparison=true`, 56/56 cases `passed`; `dse_summary.status=ok`, `eligible=true`, `timing_met=true`, `eligibility_reasons=[]`; `timing.rpt` contains `Path 1: MET (… ps)` matching `worst_slack_ns` for every config; `dse.mean_cpi == sim.mean_cpi` exactly; `rtl_fingerprint` and `validation_fingerprint` equal between dse and sim (all 14); `simulation_summary_sha256` equals the archived `sim_summary.json` SHA-256; `comparison_fingerprint` identical for all 14 (`93bc6179…`); `validation_fingerprint` identical (`bedbd8b4…`); `library_sha256` identical (`c74ba5e3…`); `constraint_sha256` = original `ideal_clock.sdc` (`4c330f07…`); `synthesis_script_sha256` = original `synth_area.tcl` (`3cb4a2f1…`). Every `sim_summary.input_files`/`run_manifest.input_files` hash equals the snapshot file (the only two not stored in `rtl/` — `dse/rtl.f`, `sys_defs.vh` — equal the original package).

Table vs data (spot-checked all 23 rows programmatically): every area, cell count, slack, CPI, area-Δ and CPI-Δ printed in §2.5 matches the JSON to the printed precision; **Pareto stars**: recomputed non-dominated set = {pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1} — exactly the 7 starred. `serial` (145,943.8 / 4.9970) is dominated by `iter-mul8` (144,848.5 / 3.6308) and correctly not starred; `pipe-nofwd`, `pipe-bid`, `pipe-nohaz`, `pipe-earlyld`, `iter-mul32` correctly dominated. `pipe-alusub` per-case cycles identical to baseline (0 cases differ) — "56 例的周期数一个没变" is true. Snapshot diffs match the descriptions: pipe-nofwd = pipeline.v only (note in manifest that the other 8 files were copied from baseline is consistent with sim/DSE fingerprints), pipe-bid = pipeline.v + if_stage.v, pipe-earlyld = pipeline.v + mem_stage.v, pipe-alusub = ex_stage.v only, pipe-combo = 4 files, serial = pipeline.v only, iter-mulN = ex_stage.v + pipeline.v with `MUL_BITS` = N.

Report numbers in §2.4 cross-checked: total instructions 169,659; mean CPI 3.160133088038037; 4 illegal-terminating cases (`badnewarr`, `badsub`, `bubble`, `char_at_test`); `00-halt`/`halt` = 10 cycles / 1 instr / CPI 10; top-10 CPI cases = 34.3 % of the mean-CPI sum ("约三分之一"); `03-mult-add-parallel` = 40,115 cycles; `04-branch` has 500 `bne`; given files: 286 referenced given files (golden_result 280, test_progs 112 incl. .mem/.s, run 2, testbench 2, dse/rtl.f, sys_defs.vh) all byte-identical to the original package.

### 3.3 lab2_2 DSE (all recomputed from archived logs/JSON)
All 9 configs: `sim.log` is an xrun log with 10 `[PASS]`, 0 `[FAIL]`, `ALL TEST CASES PASSED (10/10)`; `[FRAME]` lines for C09 f1 / C10 f1 / C10 f2 equal `frame_cycles.txt` and the average = (f1+f1+f2)/3; `dse_summary.status=ok`, `timing_met=true`, `functional_test=not_run_by_dse` (normal for this flow), `clock_period_ns=10.0`, functional params fixed at 5/6/2/3/3/3/1/1; `run_manifest.input_files` `conv_accel.v` SHA-256 equals the archived `conv_accel.v` in all 9; `conv_accel_tb.sv` hash = original; `run/conv.f`, `dse/rtl.f`, `Makefile` hashes = originals. `architecture_params={}` and different `run_directory` scratch trees for 5 configs — checked identical library/constraint/synth/runner hashes (see n2).

Table vs data: all 9 rows' area, cells, slack, C09/C10 f1/f2 (all three equal per config), average, area-Δ and cycle-Δ match; **Pareto stars**: recomputed set = {P_OC3_TK9, P_OC3_TK5, P_OC3_TK3, P_OC3_TK2_OVL, P_OC3_TK2, P_OC3, P_OC2, P_OC1} — exactly the 8 starred; `P_OC2_TK2` (25,149.5 / 690) is dominated by `P_OC3` (18,147.0 / 630) and correctly unstarred. Cycle model in §3.5 (30 × …, 1710/1170/630/390/270/210/150/690/303, OVL = 30×10+3) is arithmetically correct and matches all logs.

### 3.4 Evidence inside the zip
- `EVIDENCE_OPTIONAL/lab2_1/audit_report.md`: 0 BLOCKER, 0 MAJOR, 1 MINOR (F-01 HALT/illegal not freezing the younger instruction, not triggered by the 56 tests), 7 NOTE (incl. `wb_hold` redundancy F-04, store-accept timing assumption F-03) — matches §2.4's parenthetical. Its SHA-256 table for the 6 student modules equals the delivered `lab2_1/rtl/*.v`.
- `EVIDENCE_OPTIONAL/lab2_2/audit_report.md`: 0 BLOCKER, 0 MAJOR, 4 MINOR (F1–F4), 6 NOTE (F5–F10) + **Post-audit addendum present** (L195–205); canonical snapshot hash `760e008e…` equals delivered `lab2_2/rtl/conv_accel.v`.
- `sim_pipe-fwd_vcs/summary.json`: simulator=vcs, 56/56, mean CPI identical to xrun, same `rtl_fingerprint`/`validation_fingerprint`, all 56 case rows (cycles/instructions/CPI) identical.
- `difftest_summary.txt`: 20 programs × {nofwd, mul8, mul1} = 20/20 matched each, 0 mismatches; `difftest/rtl_snap/{base,nofwd,mul8,mul1}` present; `gen_progs.py`/`difftest.py` present.
- `lab2_1/cleanroom_repro/summary.json`: xrun, 56/56, mean CPI identical, per-case identical; `lab2_2/cleanroom_repro/sim.log` and `vcs_check/sim.log`: 10/10, C09/C10 = 1710; documented commands and sha256 tables in the READMEs.
- VCDs: `lab21_04-branch.vcd`, `lab21_05-loop.vcd`, `lab21_12-copy.vcd` (xmsim 21.09, 100 ps), `lab22_C03.vcd` (VCS Q-2020.03, 1 ps); 4 figure PNGs for waveforms + 2 Pareto PNGs + 1 CPI PNG match the PDF images.

### 3.5 Report requirements coverage
| Requirement (course README + lab READMEs) | Where | Status |
|---|---|---|
| lab2_1 design idea, ISA/encoding, microarchitecture, interface/timing, commit/error semantics | §2.1–2.2 | OK |
| lab2_1 AI generation & modification process | §2.3 (4 root causes, 39→56, table) | OK |
| lab2_1 full test result (56/56, mean CPI, CPI analysis) | §2.4 | OK |
| lab2_1 required waveforms | 图 3-2, 3-3 (misplaced in §3.4 — m8) | Present, misplaced |
| lab2_1 DSE area vs mean-CPI analysis, baseline, Pareto | §2.5 + 图 2-2, incl. why `serial` is not on the front | OK (baseline rationale implicit; see NOTE below) |
| lab2_2 computation rules / interface timing rules 1–5 | §3.1 | OK |
| lab2_2 dataflow, input/weight buffering & reuse | §3.2 | Thin — m9 |
| lab2_2 AI generation & modification process | §3.3 | Thin on "modification" — m9 |
| lab2_2 full test result + waveform | §3.4 + 图 3-1 | OK |
| lab2_2 DSE: C09 f1, C10 f1/f2, average, area, timing, Pareto trade-offs | §3.5 + 图 3-4 | OK |
| Given files untouched | §1/§4.3 + hashes/GIVEN_SUPPORT_NOTES + summary input hashes | Verified |
| Reproducible from zip + original package | §4.1/§4.2 | §4.1 accurate; §4.2 broken literally — M1 |

(For completeness: the report does not explicitly justify why `pipe-fwd` is the baseline; it is labelled "基线" and fully described in §2.2, which is acceptable, but one sentence would help.)

---

## 4. Bottom line for the team

Do these three things and the submission is clean:
1. Fix §4.2 paths (`lab2_1/configs/<cfg>/rtl/*.v`, `lab2_2/configs/<cfg>/conv_accel.v`, real `SIM_SUMMARY` path, drop the private ssh line) and add a root `README.txt` (M1, m1).
2. Update or mark the stale text: `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` body (m4), `waveforms/README.txt` sizes (m5), `P_OC3_TK9/conv_accel.v:10` comment (m6), drop/redirect workspace-only references and unevidenced claims (m2, m3).
3. Presentation: un-overlap 图 2-2 labels, widen table 3.5 `说明`, move lab2_1 waveforms into §2, add page numbers, add a short dataflow/reuse/AI-modification paragraph for lab2_2 (m7–m9).
