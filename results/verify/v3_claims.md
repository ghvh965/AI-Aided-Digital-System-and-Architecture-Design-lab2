# Audit v3 — Factual / meta claim verification of the FINAL lab2 report

- Date: 2026-12-16 (read-only audit; only this file was written; no other files modified; no `git` write commands; only read-only `git log --oneline`, `git remote -v`, `git status --short` were run for item 2).
- Report under audit: `report/lab2_report.html` (36,532 bytes, SHA-256 `e217cd65bd2db53454ce07ffba4ac6a207cc6bb9c8ddd92c96bf00f9d03846b7`, mtime 21:40:05) and `report/Lab2_Report_team12.pdf` (1,569,913 bytes, SHA-256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97`, mtime 21:40:06). PDF text (PyMuPDF, 12 pages) contains the same claim sentences as the HTML (spot-checked: cleanroom/area sentence, "22 个给定文件", "自造了 20 个", "0.997", "2220").
- Report sentence line numbers below are given in the generator `report/build_report.py` (the HTML text was regenerated from it; the sentences were matched verbatim in `report/lab2_report.html`).
- Method: read evidence files; recomputed statistics from `results/lab2_1/sim_pipe-fwd/summary.json`; recomputed SHA-256 of workspace `lab2/` vs original package `C:\Users\DELL\Downloads\lab2\lab2`; inspected `submission/Lab2_Report_team12.zip` with `zipfile`; inspected `lab2/lab2_1` & `lab2/lab2_2` Makefiles/scripts.
- Prior audits cross-read (not trusted blindly; each item re-verified): `results/verify/given_files_integrity.md`, `fingerprints_lab21.md`, `report_numbers_audit.md`, `report_content_audit.md`, `git_final_audit.md`, `difftest2_summary.md`.

## Verdict summary

| # | Claim (section) | Verdict |
|---|---|---|
| 1 | §1 cleanroom confirms "测试结果、周期数、面积" all match submission | **MINOR overclaim** (cleanroom is simulation-only; area never re-synthesized) |
| 2 | §1 "关键节点都有提交记录" / §4.3 git + GitHub | **CONFIRMED** for the 5 milestone commits (pushed, `origin/main == 64e7afc`) + **NOTE**: final 21:40 revision is uncommitted |
| 3 | §2.2/§2.3 given files unchanged; §4.3 "22 个给定文件" | **CONFIRMED** (independently re-hashed; 22 is a true but narrow subset of 137/417 verified) |
| 4 | §2.3 progression 39→40→47→48→56 | **UNVERIFIABLE** (NOTE; author's own history, internally consistent, no archived failed logs) |
| 5 | §2.3 VCS record; "20 个随机程序…三个变体…0 失配" | VCS **CONFIRMED**; 20-program difftest **CONFIRMED**; **NOTE / MINOR omission**: later 30-program × 9-variant difftest2 (270 comparisons, 0 mismatch) not mentioned |
| 6 | §2.4/§3.3 audit severities, variant verdicts, 2220/120/40 model numbers | **CONFIRMED** |
| 7 | §3.2 "60 B + 54 B"; §2.2 "128 行×8 B 直接映射 (cachemem128x64)" | **CONFIRMED** |
| 8 | §2.4 169,659 instrs; 4 illegal; 00-halt/halt CPI 10; equal-weight mean; 40115 / ~30078 cycles | **CONFIRMED** (30078 is model attribution, documented) |
| 9 | §4.3 22 given files; golden_result 280; test_progs 112 | **CONFIRMED** |
| 10 | §4.1 zip contents (lab2_1/rtl, GIVEN_SUPPORT_NOTES.txt, lab2_2/rtl) | **CONFIRMED** (1 optional wording clarification) |
| 11 | §4.2 commands + note | Commands **CONFIRMED** runnable; note has **3 MINOR scoping inaccuracies** |
| 12 | §2.5/§3.5 14 / 9 configs, all 10/10 & 56/56, all timing MET | **CONFIRMED** |

No claim in the 12 items was found to be outright contradicted (fabricated) by evidence.

---

## Item 1 — §1 cleanroom: "测试结果、周期数、面积都与提交一致"

Report sentence: `report/build_report.py:304` (HTML §1): "两个实验都通过洁净室复现确认过：把提交的模块覆盖回原始包，测试结果、周期数、面积都与提交一致。"

Evidence checked:
- `results/lab2_1/cleanroom_repro/README.txt:10-15` — result: 56/56, mean CPI 3.160133088, per-case identical, `cases.csv` byte-identical. Command executed (line 65): `python3 run/run_tests.py --simulator xrun --name cleanroom` — simulation only; no Genus invocation anywhere in the file. Files saved (lines 76-78): `summary.json`, `cases.csv` only.
- `results/lab2_1/cleanroom_repro/` directory contains only `README.txt`, `cases.csv`, `summary.json`. Same for `results/verify/cleanroom21_final/` (`README.txt`, `cases.csv`, `summary.json`).
- `results/lab2_2/cleanroom_repro/README.txt:31-48` — commands: `make xrun` only; saved evidence `README.txt`, `sim.log` (no `summary.json`/`area.rpt`/`timing.rpt`). `results/verify/cleanroom22_final/` = `README.txt`, `sim.log`, `sim_raw.log`.
- Repo-wide grep for `cleanroom|clean-room|洁净室` shows no cleanroom synthesis artifact anywhere (no `dse_*`/`area.rpt`/`timing.rpt` under any cleanroom directory; `results/verify/cleanroom21_final/README.txt:1-20` describes only an xrun re-run).

Conclusion: "测试结果、周期数" (and `cases.csv` byte identity for lab2_1) are confirmed; **"面积" was never re-synthesized in the cleanroom**. Area consistency is only indirect: the cleanroom used byte-identical RTL (hashes in `results/lab2_1/cleanroom_repro/README.txt:83-97`, `results/lab2_2/cleanroom_repro/README.txt:54-68`) and the submitted synthesis records are keyed to the same `rtl_fingerprint` (`results/verify/fingerprints_lab21.md:63-71`). Verdict: **MINOR overclaim** (wording only).

Suggested replacement sentence (§1, build_report.py:304):
> 给定文件一个都没改：regfile.v、icache.v、cachemem.v、sys_defs.vh、testbench、mem.v、run/dse 脚本和 golden_result 全部保持原样，节点与工作区里的给定文件逐个做了 SHA-256 比对；两个实验都做了洁净室复现（只把提交的模块覆盖回原始包，其余保持原样、重跑公开测试）：测试结果与周期数都与提交逐例一致（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧 1710 周期一致）。面积未在洁净室重新综合，而是由同一份 RTL 快照（rtl_fingerprint 校验一致）的提交综合结果给出。

---

## Item 2 — §1 "关键节点都有提交记录" and §4.3 git/GitHub

Report: `report/build_report.py:303` ("代码全程用 git 管理，本地仓库同步推送到 GitHub，关键节点都有提交记录") and `:415-417` (§4.3 版本管理: "本地 git 仓库 + GitHub 远端（ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2），关键里程碑提交记录可回滚").

Evidence:
- `git log --oneline` (read-only) — 5 commits on `main`: `64e7afc` final DSE results (14 CPU + 9 conv) + report PDF + submission package + verification evidence (2026-12-16 21:31:33 +0800); `332d447` DSE variants + verification evidence (20:57:34); `520a059` lab2_1 RTL 56/56 (20:25:52); `dbbe69f` LF line endings (20:04:07); `351dc15` import lab2 materials + lab-demo (20:03:53). Milestones are clearly recorded.
- `git remote -v`: `origin git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git` (fetch/push) — matches the report's repo name.
- `.git/refs/remotes/origin/main` = `64e7afc51682b69376af40bbea8529551e62a1e9`; `results/verify/git_final_audit.md:113-117` records `git ls-remote origin refs/heads/main` = `64e7afc…` and "Push status: Up to date", 5 commits all on remote.
- **Caveat**: the audited final revision was produced *after* HEAD `64e7afc` (21:31:33). File mtimes: `report/lab2_report.html` 21:40:05, `report/Lab2_Report_team12.pdf` 21:40:06, `results/lab2_2/audit_report.md` (post-audit addendum) 21:40:29, `submission/Lab2_Report_team12/lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` 21:40:33, `submission/Lab2_Report_team12.zip` 21:40:34. `git status --short` (read-only) shows these as modified plus untracked `configs/lab2_1/pipe-fwd/`, `results/verify/difftest2_summary.*`, `report/notes/paper_scout_arch.md`, `report/polish_prose.py`. `results/verify/git_final_audit.md:14-21,113-122` documents that the committed PDF was an earlier revision and that post-HEAD edits are "uncommitted and therefore not on GitHub".

Verdict: **CONFIRMED** for the literal claim (milestone commits exist locally and on GitHub). **NOTE**: GitHub currently holds the 21:31 revision, not the final 21:40 report/zip/audit addendum. Recommended action (preferred over rewording): commit + push the final report/PDF/zip/`results/verify` outputs. If not committed, qualify §4.3:
> 版本管理：本地 git 仓库 + GitHub 远端（ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2），关键里程碑已提交并推送（最新提交 64e7afc），关键里程碑提交记录可回滚（最终报告修订版在本文件生成后提交）。

---

## Item 3 — §2.2/§2.3 given files unchanged; §4.3 "22 个给定文件"

Report: `report/build_report.py:304` ("给定文件一个都没改… 节点与工作区里的给定文件逐个做了 SHA-256 比对"); `:415` ("22 个给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）在工作区与节点均与原始包 SHA-256 一致").

Independent recomputation (SHA-256, `lab2/` vs `C:\Users\DELL\Downloads\lab2\lab2`):
- lab2_1: original = 423 files; workspace = 143 files; all 280 `golden_result/*` absent in workspace (by design, 0 extra/missing elsewhere). All **137/137** given files present in workspace are byte-identical to the original (112 `test_progs` + 25 "other given"); 0 diffs. Only the 6 student modules differ (`verilog/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v`), and they equal `results/lab2_1/rtl_pipe-fwd/` and the zip copy.
- lab2_2: original = workspace = 15 files; **14/14** given files identical; only `src/conv_accel.v` differs.
- Count of "22": the 25 "other given" lab2_1 files minus docs (`README.md`, `DSE_AREA.md`, `.gitignore`) = exactly 22: `Makefile`, `sys_defs.vh`, `run_tests.sh`, `verilog/{regfile,icache,cachemem}.v`, `testbench/{mem.v,testbench.sv}`, `run/{common.py,run_tests.py}`, `dse/{core_area.v,dse.py,dse_lib.py,ideal_clock.sdc,rtl.f,synth_area.tcl}`, `tools/{assemble.py,original_test_hashes.json,program_images.json,assembler/{gas-alpha,objdump-alpha,vs-asm}}`. Matches the report categories ("testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等").
- Node-side: `results/verify/given_files_integrity.md:18-25,45-53` — node 417/417 given identical (incl. 280/280 golden_result, 112/112 test_progs), workspace 137/137, lab2_2 14/14; `NONE` mismatches. Hashes also in `results/lab2_1/cleanroom_repro/README.txt:83-97`, `results/verify/fingerprints_lab21.md:89-98`, `submission/.../lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`.

Verdict: **CONFIRMED**. Note: no evidence file states the number "22" directly (it is a derived count); the verified set is a superset (137 workspace / 417 node / 14 lab2_2). Optional clarifier: "22 个非文档给定文件…". Also note `results/lab2_1/audit_report.md` F-07 (NOTE) about the workspace `pipeline.v` being a no-forwarding variant was a transient 20:52 state; the workspace now holds the baseline `pipeline.v` (`03b0386f…`, verified equal to `rtl_pipe-fwd`).

---

## Item 4 — §2.3 progression 39→40→47→48→56

Report: `report/build_report.py:320-327` (§2.3 table: 39 过 17 挂, 39→40, 40→47, 47→48, 48→56), `:419` footer ("全部数值来自各配置实际仿真/综合产物").

Evidence:
- Searched `results/` and `report/notes/` for archived failed-build logs, `pipeline.out` of failing revisions, or any record of 39/40/47/48: none exist. `results/lab2_1/` contains only the final passing sims; `results/verify/` has no iteration logs. The first git commit (`351dc15`, 20:03) already imports the lab materials, and `520a059` (20:25) is the first RTL commit ("passes 56/56"); no failing intermediate revision was committed.
- Prior audits reached the same conclusion: `results/verify/report_content_audit.md:128,146` (F-11 NOTE: "无法回溯核对；数值自洽"), `results/verify/report_numbers_audit.md:134` ("NOT VERIFIABLE (historical; no contradiction found)").
- Internal consistency: 39+17=56; increments +1+7+1+8=+17; the four root causes each map to a concrete final-RTL feature that exists in `results/lab2_1/rtl_pipe-fwd/` (fill gating, `wb_hold`, 0x1a link decode, `if_id_valid_inst` gating of controls).
- The numbers are hard-coded prose in `report/build_report.py:321-327`, not generated from `results/` — mildly in tension with the footer "全部数值来自各配置实际仿真/综合产物".

Verdict: **UNVERIFIABLE** (NOTE). The phrasing is acceptable as an explicitly labelled development-history narrative ("AI 生成与修改过程（迭代记录）") and is not presented as measured data; no change is strictly required. Recommended minimal footnote in §2.3 (or amend the footer):
> （表中通过数为开发过程中当时的调试记录；首版与中间版本的失败日志未单独归档，最终版证据见 results/lab2_1/。）

and footer (`build_report.py:419`) optionally:
> 报告由 report/build_report.py 依据 results/ 下实测数据自动生成（{today}）。除 §2.3 迭代记录为开发过程记录外，全部数值来自各配置实际仿真/综合产物；未完成项以“—”标注。

---

## Item 5 — §2.3 VCS record; 20-program difftest; 20 vs 30 reconciliation

Report: `report/build_report.py:329` ("VCS 上重跑全量，mean CPI 和 Xcelium 每一位都对得上（记录在 results/lab2_1/sim_pipe-fwd_vcs）；另外自造了 20 个随机汇编程序…在基线和三个变体上做逐拍差分，writeback.out 和 memory.out 文本完全一致、零失配") and `:336` (§2.4 summary: "20 个自造随机汇编程序…在 pipe-nofwd、iter-mul8、iter-mul1 上与基线逐拍 writeback.out/memory.out 文本完全一致（0 失配）"); §4.3 `:415` ("20 个随机程序差分测试 0 失配").

Evidence:
- VCS record: `results/lab2_1/sim_pipe-fwd_vcs/` exists — `README.txt` (37 lines; line 4 PASS 56/56, line 9 mean_cpi 3.160133088038037, lines 19-23 per-case equivalence), `summary.json`, `cases.csv`. **CONFIRMED**.
- 20-program difftest: `results/lab2_1/difftest/difftest_summary.json` — `programs` length 20 (`g01-mixed`…`g20-cmp-branch-illegal`), `variants_compared` length 3 (`nofwd`, `mul8`, `mul1`), `variant_totals`: each `programs_run=20, matched=20, mismatched=0, base_errors=0` (60/60 comparisons, 0 mismatch). Also `difftest_summary.txt`, `logs/`, `progs/`, `rtl_snap/`. **CONFIRMED**. The report does not mention the claimed "mulq 大数" program details, but `g13-mul`…`g17-mul`, `g18-shift-edge`, `g19-mem-edge`, `g20-cmp-branch-illegal` exist as described in general categories.
- Later expansion: `results/verify/difftest2_summary.md:4,20-30` — 9 newer variants (`pipe-earlyld`, `pipe-bid`, `pipe-nohaz`, `pipe-alusub`, `pipe-combo`, `iter-mul16`, `iter-mul32`, `iter-mul4`, `iter-mul2`) × **30** random programs (the original 20 + 10 new `n21-mixed`…`n30-mul`, line 36-41) = **270 variant-vs-baseline comparisons, 0 mismatched**. Files: `results/verify/difftest2_summary.{md,json,txt}` (untracked, created 13:30 UTC = 21:30 +0800, just before report generation; not included in the submission zip's `EVIDENCE_OPTIONAL/lab2_1/difftest/`? — zip ships `EVIDENCE_OPTIONAL/lab2_1/difftest` from `results/lab2_1/difftest` only).
- Reconciliation: the report's "20 个…三个变体" is the *first* differential run (60 comparisons). The 30-program/270-comparison run is a separate, later run covering the remaining 9 variants. The report's sentence is literally accurate and explicitly scoped ("在基线和三个变体上"), so it is **not misleading/false**, but it omits the stronger follow-up evidence that exists in the repo and that the independent RTL review cites (`results/verify/rtl_review_final_lab21.md:28,131`).

Verdict: VCS **CONFIRMED**; difftest 20×3 **CONFIRMED**; **NOTE (minor completeness gap)** — recommend a minimal addition rather than changing any number:
- In §2.3 after "…零失配" (`build_report.py:329`) add:
> 此后又把随机差分扩展到 30 个程序（原 20 个 + 10 个新生成）与 9 个较新变体（含 pipe-combo），共 270 组对比，writeback.out / memory.out / 终止状态 / 指令数全部一致，0 失配（results/verify/difftest2_summary.md）。
- §2.4 summary (`:336`) optional: "20 个自造随机汇编程序…0 失配（后续扩展到 30 个程序 × 9 个变体、270 组对比同样 0 失配）"。
- §4.3 (`:415`): "20 个随机程序差分测试 0 失配" → "随机程序差分测试（20 程序 × 3 变体 + 30 程序 × 9 变体）0 失配"。

---

## Item 6 — Audit / variant-audit / behavioral-model numbers

Report: `report/build_report.py:336` ("独立审计 0 BLOCKER / 0 MAJOR（1 MINOR：HALT/非法指令后未冻结其后 1 条在途指令可能的访存，56 例未触发；另有 wb_hold 冗余转发源、store 完成判定依赖仿真器时序等 NOTE 级说明）"; "行为模型随机验证覆盖 2220 组合法参数与非整除掩码情形，周期精确；变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT"), §2.4 §3.3 §4.3 similar; §4.3 `:416` "独立 RTL 审计 0 BLOCKER/0 MAJOR" and "审计（行为模型随机参数验证）0 BLOCKER/0 MAJOR".

Evidence:
- `results/lab2_1/audit_report.md:96` — "按严重级别统计：BLOCKER 0，MAJOR 0，MINOR 1（F-01），NOTE 7（F-02…F-08）"; F-01 at `:87` (HALT/illegal does not freeze younger instructions; not triggered by 56 tests, with per-case reasoning). NOTE items cited by the report exist: F-04 `wb_hold` overlapping forwarding source (`:90`), F-03 store-completion depending on `mem.v` negedge timing (`:89`). **CONFIRMED**.
- `results/lab2_2/audit_report.md:106` — "all 5 public geometries × P_OC ∈ {1,2,3,4} passed, plus 2220 random legal parameter combinations (IN_H/W 1–4, IN_C 1–3, OUT_C 1–4, K_H/W 1–3, STRIDE 1–3, PAD 0–3, P_OC 1–5, including 1×1×1 kernels, OUT_H/W=1, OUT_C=1, P_OC>OUT_C)"; `:107` — "Protocol stress (5 public geometries × P_OC 1–4 = 120 frames + 40 aborts): random backpressure and stall-stability… reset abort mid-CALC and while stalled in EMIT…" → 2220 / 120 frames / 40 aborts all **CONFIRMED**. Minor nuance: the source says "40 aborts" with reset-abort as the described abort mechanism; report says "40 次复位取消" — acceptable paraphrase, not a contradiction.
- `results/lab2_2/audit_report.md:183` — "BLOCKER: 0, MAJOR: 0, MINOR: 4 (F1–F4), NOTE: 6 (F5–F10)". The report only claims "0 BLOCKER/0 MAJOR" for lab2_2 (no "0 MINOR" claim), so **CONFIRMED**; note the 4 MINORs are process/artifact-class (F1 params not recorded via `--param`, F2 `@*` sensitivity portability, F3 missing `mapped.v/sdc/genus.log` in P_OC{1,2,3} dirs, F4 report/report pending + extra P_K variants), not functional. Post-audit addendum (`:195-208`, appended 21:40:29, after the report's 21:40:05 build) does not change any severity; it records report written, all 9 configs synthesized/MET, hidden 1×1×1 test passed (`results/verify/hidden22/`), and F1/F3/F5-F10 remain observations. So the report's audit numbers are consistent with the current file.
- `results/lab2_2/audit_variants.md:7,27,28` — "Variants reviewed: 9/9. SUSPECT: 0"; "PASS-with-tests: 6 (P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5); PASS-with-notes: 3 (P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL); SUSPECT: 0"; `:218` "0 blockers, 0 majors". **CONFIRMED**.
- (§2.4 also claims lab2_1 variant audit results? It does not cite lab2_1 variant verdict counts; `results/lab2_1/audit_variants.md:46-48` = PASS-with-tests 2 + PASS-with-notes 10, SUSPECT 0 — not cited in the report, no conflict.)

Verdict: **CONFIRMED**. Optional precision (not required): for lab2_2 write "0 BLOCKER / 0 MAJOR（另有 4 项流程/记录类 MINOR、6 项 NOTE）" to parallel the lab2_1 parenthetical.

---

## Item 7 — §3.2 "60 B + 54 B"; §2.2 I-cache geometry

Report: `report/build_report.py` §3.2 "默认规模 60 B + 54 B"; §2.2 "icache 128 行×8 B 直接映射（cachemem128x64）".

Evidence:
- `results/lab2_2/rtl_P_OC1/conv_accel.v:11-18` (identical in `lab2/lab2_2/src/conv_accel.v`): `IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1`; `:40` `NUM_X = IN_H*IN_W*IN_C` = 60 bytes; `:41` `NUM_W = OUT_C*K_H*K_W*IN_C` = 54 bytes. Also `report/notes/lab22_dse_analysis.md:177` ("xmem = 5×6×2 = 60 字节 = 480 bit；wmem = 3×3×3×2 = 54 字节 = 432 bit；合计 912 bit"). **CONFIRMED**.
- `lab2/lab2_1/verilog/cachemem.v:1,23-24` — `module cachemem128x64`, `reg [63:0] data [127:0]`, `reg [21:0] tags [127:0]` → 128 lines × 64-bit (8 B), direct-mapped. `lab2/lab2_1/verilog/icache.v:47,57,60` — `current_index [6:0]` and `assign {current_tag, current_index} = proc2Icache_addr[31:3]` → 7-bit line index = 128 lines. **CONFIRMED**. (Note: `icache.v:2-3` contain stale unused macros `ICACHE_IDX_BITS 5 / ICACHE_LINES 32`, and `report/notes/lab21_case_cpi_analysis.md:30,103,118,180` repeat "32 行" — the note is wrong, the report is right; already flagged in `results/verify/report_numbers_audit.md:151`.)

Verdict: **CONFIRMED**.

---

## Item 8 — §2.4 test-result numbers

Report: `report/build_report.py` §2.4: "mean CPI = 3.160133088（总指令数 169,659；4 例以非法指令终止的用例不计非法指令，HALT 计入）"; "00-halt 和 halt 只有一条 HALT 指令，CPI 就是 10"; "03-mult-add-parallel 总共 40115 拍，其中约 30078 拍都在等取指".

Recomputed from `results/lab2_1/sim_pipe-fwd/summary.json` (56 cases):
- `mean_cpi = 3.160133088038037`; arithmetic mean of the 56 per-case `cpi` = 3.160133088038037 (`cpi_metric = "arithmetic mean of the 56 individual case CPIs"`). **CONFIRMED** (56-case equal weight).
- `sum(instructions) = 169659`. **CONFIRMED**.
- `terminal_status` counts: `2` ×52, `3` ×4 (`badnewarr.s`, `badsub.s`, `bubble.s`, `char_at_test.s`); `instruction_count_rule = "one per checked commit record; HALT included; illegal instruction excluded"`. **CONFIRMED**.
- `00-halt.s`: cycles 10, instructions 1, CPI 10.0; `halt.s`: cycles 10, instructions 1, CPI 10.0. **CONFIRMED**.
- `03-mult-add-parallel.s`: cycles 40115, instructions 10028. Fetch-miss attribution: `report/notes/lab21_case_cpi_analysis.md:158` ("30078* | 5013 次行缺失×6（占 75%）"), `:174`; independently the exact formula `cycles = I + 9 + 6*(ceil(I/2)-1)` gives 10028+9+6×5013 = 40115, so 30078 is exact for 5013 line misses × 6 cycles (model-based attribution, not a hardware counter; "约" is appropriate). **CONFIRMED**.

Verdict: **CONFIRMED**.

---

## Item 9 — §4.3 given-file hash bullet

Report: `report/build_report.py:415` ("22 个给定文件…在工作区与节点均与原始包 SHA-256 一致；golden_result 文件数 280、test_progs 112 个文件未变").

Evidence:
- `results/verify/given_files_integrity.md:18` (1a: 137/137 workspace given identical; golden_result 0 present, 280 in orig; 6/6 student differ), `:19-21` (node 417/417 incl. 112/112 test_progs and 280/280 golden_result; 10/10 golden spot hashes MATCH), `:48,53` (`ls test_progs | wc -l` = 112, `ls golden_result | wc -l` = 280), `:130` (summary: 0 mismatches across 417 lab2_1 + 14 lab2_2 given files).
- My independent recompute vs `C:\Users\DELL\Downloads\lab2\lab2\lab2_1`: `golden_result` in original = **280** files; `test_progs` in original = **112** files; workspace `test_progs` = 112 files, all identical; the 22 non-doc given files all identical. **CONFIRMED**.
- Note: `golden_result` is not present in the workspace tree (absent by design), so "golden_result … 未变" is verified on the node/original only (`given_files_integrity.md:19-21`).

Verdict: **CONFIRMED**.

---

## Item 10 — §4.1 submission package contents vs zip

Report: `report/build_report.py:385-390`:
- "lab2_1/rtl/：六个学生模块（pipeline.v…wb_stage.v，最终基线版本）与 dse_rtl.f（与原始一致）；给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改（哈希校验记录于 GIVEN_SUPPORT_NOTES.txt）"
- "lab2_1/configs/<cfg>/：… rtl/ 下完整 9 个 .v 文件、sim_summary.json、sim_cases.csv、dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt"
- "lab2_2/rtl/：conv_accel.v（P_OC=1 最终版）、run_conv.f、dse_rtl.f（后两者与原始一致）"
- "lab2_2/configs/<cfg>/：conv_accel.v 快照、sim.log、frame_cycles.txt、dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt"

Zip inspection (`submission/Lab2_Report_team12.zip`, 394 entries, SHA-256 recomputed per member):
- `lab2_1/rtl/` = `pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v, dse_rtl.f, GIVEN_SUPPORT_NOTES.txt`. **`GIVEN_SUPPORT_NOTES.txt` does exist in the zip** (2,050 bytes; contents list the SHA-256 matches for regfile/icache/cachemem/sys_defs.vh/dse/rtl.f and state the support modules are "intentionally not duplicated at lab2_1/rtl/ top level").
- Hash matches: 6 student modules == `results/lab2_1/rtl_pipe-fwd/*.v` == workspace `lab2/lab2_1/verilog/*.v`; `dse_rtl.f` == original `lab2_1/dse/rtl.f` (`2342b07e…`).
- `lab2_2/rtl/` = `conv_accel.v` (== `results/lab2_2/rtl_P_OC1/conv_accel.v`, `760e008e…`), `run_conv.f` (== original `lab2_2/run/conv.f`, `85bc6f87…`), `dse_rtl.f` (== original `lab2_2/dse/rtl.f`, `a9f24860…`).
- `lab2_1/configs/`: 14 config dirs (all 14 DSE configs incl. `pipe-fwd`), each with 9 `.v` under `rtl/` + `sim_summary.json, sim_cases.csv, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt`; 42/42 support-module copies in zip == Downloads originals.
- `lab2_2/configs/`: 9 config dirs, each with `conv_accel.v, sim.log, frame_cycles.txt, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt`.
- `MANIFEST.txt` contains "PENDING - expected items not yet present (0)"; `manifest.json` present.

Verdict: **CONFIRMED**. One optional clarification: the given support modules are *not* inside `lab2_1/rtl/` in the zip (only documented/verified in `GIVEN_SUPPORT_NOTES.txt`); the report sentence is literally true but the bullet layout could be misread. Suggested optional wording: "…与 dse_rtl.f（与原始一致）；给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改、未随包重复（哈希校验记录于 GIVEN_SUPPORT_NOTES.txt）"。

---

## Item 11 — §4.2 reproduction commands and note

Report: `report/build_report.py:396-410`.

| Command / statement | Actual file | Verdict |
|---|---|---|
| `ssh -p 11136 s2400012891@10.129.70.17`; `source /etc/profile.d/eda.sh` | `report/notes/repro_guide.md:11-13`; `results/lab2_1/cleanroom_repro/README.txt:64`; `results/lab2_2/cleanroom_repro/README.txt:48` | CONFIRMED |
| lab2_1 `make xrun` → ALL TEST CASES PASSED (56/56), Mean CPI 3.160133088 | `lab2/lab2_1/Makefile:30-31` (`run/run_tests.py --simulator xrun …`); `lab2/lab2_1/run/run_tests.py:290-291` prints exactly those two lines (`.9f` → 3.160133088) | CONFIRMED |
| `make dse SIM_SUMMARY=build/sim/xrun/<run>/summary.json DSE_ARGS='--name pipe-fwd'` | `lab2/lab2_1/Makefile:33-34` (`dse/dse.py run [--sim-summary] $(DSE_ARGS)`); `lab2/lab2_1/dse/dse.py:305-311` (`run` subcommand; `--name`, `--sim-summary`); sim output dir is `build/sim/<simulator>/<name>_<stamp>_<uuid>/summary.json` (`run_tests.py:247,297`); `--sim-summary` validated (56-case full suite + `rtl_fingerprint` + `validation_fingerprint`, `dse.py:118-136`) | CONFIRMED |
| lab2_2 `make xrun` → ALL TEST CASES PASSED (10/10), C09/C10 1710 cycles | `lab2/lab2_2/Makefile:55-63` (xrun target; `PASS_LINE = ALL TEST CASES PASSED (10/10)`); `results/lab2_2/sim_P_OC1/sim.log` | CONFIRMED |
| `make dse DSE_ARGS='--name P_OC1'` | `lab2/lab2_2/Makefile:16-17` (`dse/dse.py run $(DSE_ARGS)`); `lab2/lab2_2/dse/dse.py:265-271` (`run`, `--name`, `--param`, …) | CONFIRMED |
| Note: "综合入口校验 rtl_fingerprint 与仿真 summary 一致性" | `lab2/lab2_1/dse/dse.py:125-131` does this, but **only lab2_1**: `lab2/lab2_2/dse/dse.py` has no `--sim-summary`/fingerprint check (grep "fingerprint" = 0 hits in `dse.py`/`dse_lib.py`; argparse lines 262-271) | **MINOR inaccuracy (scope)** |
| Note: "单例调试会覆盖 build/xrun/sim.log" | true for lab2_2 (`Makefile:42,58` `rm -f build/xrun/sim.log`); for lab2_1 every run goes to a unique `build/sim/<sim>/<name>_<stamp>_<uuid>/` (`run_tests.py:247`), so single-case debugging does not overwrite earlier runs | **MINOR inaccuracy (scope)** |
| Note: "node 内存 8 GB，综合建议顺序或至多 2–3 路并行" | 8 GB appears only in author notes (`report/notes/repro_guide.md:17` "节点内存 8 GB，不要并发太多综合", `:169` "不要同时开多个 make dse（每个占用数 GB），一次只跑一个配置"; `report/notes/paper_scout_arch.md:81,149`). No raw `free`/`/proc/meminfo` capture is archived. Genus itself is capped at 2 CPUs per run (`lab2/lab2_1/dse/dse.py:36`, `lab2/lab2_2/dse/dse.py:36` `'max_cpus': 2`). "至多 2–3 路并行" is looser than the note's "一次只跑一个" | **NOTE (doc-only evidence; looser than source)** |

Verdict: **Commands CONFIRMED runnable as written** (targets, flags, output path pattern, expected output strings all match the actual Makefiles/scripts). Note block: **3 MINOR wording/scoping issues**.

Suggested replacement note (`build_report.py:409`):
> 注意：修改 RTL 后必须重新运行仿真与综合（lab2_1 的综合入口会用 --sim-summary 校验 rtl_fingerprint 与仿真 summary 一致）；lab2_2 单例调试（+case=）会覆盖 build/xrun/sim.log，切换配置前先保存全量日志（lab2_1 每次运行写入独立的 build/sim/<sim>/<run>/ 目录）；节点内存约 8 GB（据复现记录），为避免内存不足建议综合顺序执行（一次一个配置，Genus 已限 2 CPU）。

---

## Item 12 — §2.5 / §3.5 counts and timing

Report: §2.5 "仅将 56/56 全通过且 timing_met=true 的配置计入比较。共完成 14 个配置的综合（另有仿真完成但尚未综合的配置：无）"; §3.5 "仅 10/10 通过且 10 ns 时序满足的配置纳入比较。共综合 9 个配置。"

Evidence (recomputed over `results/lab2_1/dse_*/summary.json` and `results/lab2_2/dse_*/summary.json`):
- 14 `results/lab2_1/dse_*` dirs, 14 `summary.json`: every one has `status=ok`, `eligible=true`, `timing_met=true`, `functional_test=passed_56_of_56`, `eligibility_reasons=[]`, `clock_period_ns=30.0`. 15 `results/lab2_1/sim_*` dirs = 14 configs + `sim_pipe-fwd_vcs` (cross-check, not a config) → "另有仿真完成但尚未综合的配置：无" **CONFIRMED**. Also `results/verify/fingerprints_lab21.md:6,38` ("Configs audited (14)", "Every DSE summary has status=ok, eligible=true, timing_met=true, functional_test=passed_56_of_56, eligibility_reasons=[]").
- 9 `results/lab2_2/dse_*` dirs, 9 `summary.json`: all `status=ok`, `timing_met=true`, `clock_period_ns=10.0`; all 9 have `timing.rpt` and `frame_cycles.txt`. Each of the 9 `results/lab2_2/sim_*/sim.log` contains exactly one `ALL TEST CASES PASSED (10/10)` line. Note: lab2_2 DSE summaries carry `eligible=None` and `functional_test='not_run_by_dse'` (the lab2_2 DSE script does not gate on simulation), so the "10/10 通过" half of the eligibility sentence is evidenced by the separate `sim_*/sim.log` files, not by the DSE summary itself.
- `report_numbers_audit.md:51-69` reached the same counts and values (all 9 tables rows MET, 14 lab2_1 rows MET).

Verdict: **CONFIRMED**.

---

## Prioritized fix list

### P1 — wording correction (recommended before delivery)

1. **§1 cleanroom sentence (`build_report.py:304`)** — remove the unsupported "面积" confirmation from the cleanroom claim; replace with the Item 1 wording above:
   > …两个实验都做了洁净室复现（只把提交的模块覆盖回原始包，其余保持原样、重跑公开测试）：测试结果与周期数都与提交逐例一致（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧 1710 周期一致）。面积未在洁净室重新综合，而是由同一份 RTL 快照（rtl_fingerprint 校验一致）的提交综合结果给出。

### P2 — accuracy / completeness (should fix; low effort)

2. **§4.2 note (`build_report.py:409`)** — scope the fingerprint check to lab2_1, scope the `sim.log` overwrite to lab2_2, align the node-memory/parallel guidance with `repro_guide.md`:
   > 注意：修改 RTL 后必须重新运行仿真与综合（lab2_1 的综合入口会用 --sim-summary 校验 rtl_fingerprint 与仿真 summary 一致）；lab2_2 单例调试（+case=）会覆盖 build/xrun/sim.log，切换配置前先保存全量日志（lab2_1 每次运行写入独立的 build/sim/<sim>/<run>/ 目录）；节点内存约 8 GB（据复现记录），为避免内存不足建议综合顺序执行（一次一个配置，Genus 已限 2 CPU）。

3. **Difftest2 omission (§2.3 `:329`, §2.4 `:336`, §4.3 `:415`)** — claims are true as written; add the stronger follow-up:
   - §2.3 insert after "…零失配": `此后又把随机差分扩展到 30 个程序（原 20 个 + 10 个新生成）与 9 个较新变体（含 pipe-combo），共 270 组对比，writeback.out / memory.out / 终止状态 / 指令数全部一致，0 失配（results/verify/difftest2_summary.md）。`
   - §4.3: `20 个随机程序差分测试 0 失配` → `随机程序差分测试（20 程序 × 3 变体 + 30 程序 × 9 变体）0 失配`。

4. **Git/GitHub final revision (§4.3 版本管理 `:415-417`)** — preferred: commit + push final `report/`, `submission/`, `results/verify/` so GitHub matches the delivered PDF/zip (HEAD `64e7afc` predates the 21:40 report/PDF/zip/audit addendum, and `git_final_audit.md:113-122` confirms uncommitted post-HEAD edits are not on GitHub). If committing is not possible, amend wording:
   > 版本管理：本地 git 仓库 + GitHub 远端（ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2），关键里程碑已提交并推送（最新提交 64e7afc），关键里程碑提交记录可回滚（最终报告修订版在本文件生成后提交）。

### P3 — optional clarifications (no factual error)

5. **§2.3 iteration log (`:320-327`) and footer (`:419`)** — numbers 39→56 are unarchived development history (UNVERIFIABLE, internally consistent). Optional footnote:
   > （表中通过数为开发过程中当时的调试记录；首版与中间版本的失败日志未单独归档，最终版证据见 results/lab2_1/。）
   Footer optional: `…除 §2.3 迭代记录为开发过程记录外，全部数值来自各配置实际仿真/综合产物；未完成项以“—”标注。`

6. **§4.1 lab2_1/rtl bullet (`:385`)** — avoid implying given support modules are packaged in `lab2_1/rtl/`:
   > …与 dse_rtl.f（与原始一致）；给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改、未随包重复打包（哈希校验记录于 GIVEN_SUPPORT_NOTES.txt）。

7. **§4.3 lab2_2 audit sentence (`:416`)** — parallel the lab2_1 parenthetical:
   > 审计（行为模型随机参数验证）0 BLOCKER/0 MAJOR（4 项流程/记录类 MINOR、6 项 NOTE）。

8. **§4.3 "22 个给定文件" (`:415`)** — optional: `22 个非文档给定文件（…）` (the verified set is larger: 137 workspace / 417 node / 14 lab2_2, see `given_files_integrity.md`).

### Not report errors (for awareness)

- `report/notes/lab21_case_cpi_analysis.md:30,103,118,180` says I-cache is "32 行" — wrong (given RTL is 128 lines); the report's "128 行×8 B" is correct.
- `results/verify/git_final_audit.md` F3 (13/14 top-level `configs/lab2_1`) is now stale: `configs/lab2_1/pipe-fwd/` exists (untracked).
- `results/lab2_1/audit_report.md` F-07 (workspace `pipeline.v` = no-forwarding variant) was a 20:52 transient; workspace now equals `rtl_pipe-fwd` baseline (`03b0386f…`).
