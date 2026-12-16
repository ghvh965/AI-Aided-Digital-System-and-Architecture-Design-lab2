# v5_claims — Wave-5 FINAL claim & consistency audit of the Lab 2 submission

- Date: 2026-12-16 (wave 5, final)
- Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Final artifacts (hashes match the task statement):
  - `report/Lab2_Report_team12.pdf` = sha256 `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` (identical to `Lab2_Report_team12.pdf` inside the zip; 12 pages)
  - `report/lab2_report.html` = sha256 `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f`
  - `submission/Lab2_Report_team12.zip` = sha256 `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52` (399 entries = 397 payload files + `MANIFEST.txt` + `manifest.json`; all 397 payload entries re-verified: 0 missing, 0 size mismatch, 0 sha256 mismatch; `pending: []`, `totals.pending_items: 0`)
- Evidence read: the zip extracted to a temp dir outside the workspace (all paths below without a workspace prefix are zip-internal under `Lab2_Report_team12/`), plus `report/lab2_report.html`, `report/build_report.py`-independent checks on the PDF (`fitz`/PyMuPDF 1.27.2 + PIL), `lab2/lab2_1/**`, `lab2/lab2_2/**`, `report/assets/*.png`, `results/verify/given_files_integrity.md`.
- Mode: read-only. **Only this file (`results/verify/v5_claims.md`) was written. No git command was run; no other file was modified.** Original course package (`C:\Users\DELL\Downloads\lab2\lab2`) was only hashed, never modified.
- PDF⇄HTML parity: stripped of the footer (`第 X 页 / 共 12 页`) and the one repeated page-5 table header (`配置微架构说明面积µm²单元数最差裕量ns时序平均CPI面积ΔCPIΔPareto`, 41 non-ws chars), the PDF non-whitespace text (16,379 chars) equals the final HTML body text (16,338 chars) **exactly** (`pn_wo == hn` True). Every edited claim below was additionally confirmed verbatim in both HTML and PDF.

## 0. Verdict summary

| # | Item | Verdict | One-line reason |
|---|---|---|---|
| 1 | §1 given-file SHA-256, cleanroom, area/RTL-snapshot wording | **CONFIRMED** (1 evidence-location NOTE) | All four sub-claims verified; workspace given files re-hashed by me: 137/137 non-golden given files (incl. 112 test_progs) + lab2_2 14/14 identical to original; cleanroom 56/56 + byte-identical `cases.csv`; cleanroom 22 10/10 + 1710×3 frames; `rtl_fingerprint 06bee114…` consistent sim/dse/manifest/cleanroom; `conv_accel.v 760e008e…` consistent cleanroom/submitted/P_OC1 run_manifest. Full per-file audit table lives in workspace `results/verify/given_files_integrity.md`, not in the zip (zip carries partial hash records) |
| 2 | §2.3 difftest2 sentence + §4.3 330 组 | **CONFIRMED** | 9 variants list = `difftest2_summary.md:9`; 30 programs (20 `g01..g20` + 10 `n21..n30`); 270 comparisons all `match=true`, `mismatches=[]`; `terminal_status`/`instructions` equal in all 270; first difftest 20×3 = 60 all matched; 60+270 = 330 |
| 3 | §3.2 dataflow/reuse bullet (final wording) | **CONFIRMED** | Base/TK/OVL RTL confirm per-tap `x_val[j]` shared by P_OC lanes (base: single `x_val_c`, P_K=1 default), P_OC / P_K×P_OC weight reads, `wpos_c` independent of `oy/ox` (weights reused at every spatial position), same-group CALC→EMIT ordering also in OVL (overlap is with next group's CALC and is explicitly stated) |
| 4 | §3.5 cycle-model paragraph | **CONFIRMED (1 MINOR wording nit)** | Model formulas, all 9 benchmark values (= sim logs), OVL `30×10+3=303` and "尾组 3 拍" all verified. Nit: "反压用例 C03/C06/C07 在其余 8 个配置上…比模型值更长" is true for C03 f1/f2, C06 f1/f2 and C07 f1, but **C07 frame 2 is exactly the model value** on all 8 non-OVL configs (C07 f2 has no backpressure); OVL all frames = 303 as stated |
| 5 | 图 3-3 caption vs VCD + in-figure note 4 | **CONFIRMED** (optional NIT: ID/EX is frozen holding a bubble) | Raw VCD samples 47–57 match every caption number (STORE c50 0xa→0x1008, LOAD c51 0x1008, response 2 c52, `mem_stall_w=1` c51–55, c56 tag 2/data 0xa/commit r3; c51 `mem_wb_valid=1`, c52–55 = 0; IF/ID, ID/EX, EX/MEM regs bit-constant 51–55; ID/EX `valid=0` from c51). PNG note 4 renders fully and matches the caption; PDF embeds the same PNG pixel-for-pixel |
| 6 | §4.2 commands/comments literal check + PDF wrapping | **CONFIRMED** (optional NIT on iter-mul comment wording) | All new comments/commands match Makefiles + `dse.py` + `run_tests.py` + zip config snapshots; iter-mul* `MUL_BITS`/`pipeline.v` override pairs verified for all 6 configs; PDF renders all 17 non-empty `<pre>` lines 1:1 with HTML, none wraps (max right edge 503.1 pt vs content right 555.5 pt) |
| 7 | §4.1 / §4.3 updated wording | **CONFIRMED** (optional NOTES) | All listed file names exist in zip with stated counts; PENDING = 0 (`MANIFEST.txt:49`, `manifest.json.pending=[]`); golden_result 280 files/564 MB, absent from workspace and `.gitignore` excludes it, 280/280 node-vs-original recorded in `given_files_integrity.md`; lab2_2 MINOR breakdown matches audit F1–F4; all 14+9 configs archived with complete records; `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` cited in §2.4 exists in zip with post-audit addendum (byte-identical to workspace copy) |
| 8 | Root `README.txt` (in zip) final wording | **CONFIRMED** | `GIVEN_SUPPORT_NOTES.txt` is indeed generated hash notes (UTC 2026-12-16T14:15:50Z); `sim_cases.csv` present in all 14 lab2_1 configs; synthesis hint matches Makefiles/§4.2; all key results re-derived from zip JSON/logs (14+9 timing MET; pipe-combo 2.824732 / 148,249.8; iter-mul1 141,910.8; Pareto 7; 1710×3; P_OC3_TK9 150; OVL 303 / 33,151.4; Pareto 8) |

No **MAJOR** and no **CONTRADICTED** findings. One MINOR wording fix (item 4) and three optional NITs (items 5, 6, 7) — exact replacement wording in §9.

---

## 1. §1 — given files, cleanroom, area/rtl_fingerprint wording — CONFIRMED

Report text (`report/lab2_report.html:39`):
> 给定文件一个都没改：… 节点与工作区里的给定文件逐个与原始包做了 SHA-256 比对，全部一致。两个实验都做了洁净室复现：只把提交的模块覆盖进原始包，其余保持原样，重跑公开测试，测试结果与周期数都与提交逐例一致（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧均为 1710 周期、与提交一致）。面积未在洁净室重新综合，数值取自提交时的综合结果；综合与洁净室复现用的是同一份 RTL 快照（lab2_1 的 rtl_fingerprint 在仿真、综合与洁净室复现的 summary 之间一致；lab2_2 的 conv_accel.v 在洁净室、提交 RTL 与综合 run_manifest 记录中的 SHA-256 一致）。

### 1a. Given files: "节点与工作区里的给定文件逐个与原始包做了 SHA-256 比对，全部一致"
- **Workspace vs original (re-hashed by me now, read-only)**: original `C:\Users\DELL\Downloads\lab2\lab2\lab2_1` has 423 files = 417 given + 6 student; workspace `lab2/lab2_1` has 143 = 137 given non-golden + 6 student. Given files **137/137 identical, 0 missing (besides golden), 0 extra, 0 mismatch**; golden_result: 280 in original, 0 in workspace (absent by design); student modules differ from templates (6/6) and equal the submitted snapshot (see also `results/verify/given_files_integrity.md` §1a/Check 5). `lab2/lab2_2`: original 15 = 14 given + 1 student; workspace 15 = 14 given + 1 student; **14/14 given identical, 0 missing/extra/mismatch**; `src/conv_accel.v` differs from template and equals the submitted hash (`760e008e…`).
- **Node (recorded in `results/verify/given_files_integrity.md`)**: node `~/ai-design-2026/lab2/lab2_1` = 423 files, 417/417 given identical incl. 112/112 test_progs and 280/280 golden_result (path set 423 == 423; extras only `build/`, `__pycache__/`); node lab2_2 14/14 given identical; node student modules 6/6 == `results/lab2_1/rtl_pipe-fwd/` (now also true of workspace `lab2/lab2_1/verilog/` — I re-hashed `pipeline.v = 03b0386f…`, matching the zip `lab2_1/rtl/pipeline.v`).
- **Evidence inside the zip** (partial but consistent):
  - `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` (generated UTC 2026-12-16T14:15:50Z): "SHA-256 check of workspace copies against the original course package" — `verilog/regfile.v MATCH`, `verilog/icache.v MATCH`, `verilog/cachemem.v MATCH`, `sys_defs.vh MATCH`, `dse/rtl.f MATCH` (hashes `1b83b2e1…`, `c2b46862…`, `36ee837a…`, `4a241796…`, `2342b07e…`; the three support hashes also re-verified by me on the workspace originals).
  - `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/README.txt:80-97`: node given originals hashed == Downloads originals for 10 lab2_1 given files (`regfile.v, icache.v, cachemem.v, sys_defs.vh, Makefile, run_tests.sh, testbench/mem.v, testbench/testbench.sv, dse/rtl.f`, plus student modules).
  - `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/README.txt:61-75`: node vs local Downloads originals: `conv_accel_tb.sv 1d3a1c72…`, `run/conv.f 85bc6f87…`, `dse/rtl.f a9f24860…`, `Makefile 11a14b2d…`, `dse/dse.py 5ae1c0a0…` all YES (I confirmed these four workspace-orignal hashes match the cleanroom hashes).
- **NOTE (evidence location, not a claim error)**: the exhaustive 137-file + 14-file node/workspace table is in workspace `results/verify/given_files_integrity.md`, which is **not packaged** in the zip. The zip only carries the partial hash records above. If in-zip proof of "逐个" is wanted, add `given_files_integrity.md` to `EVIDENCE_OPTIONAL/` (optional).

### 1b. "只把提交的模块覆盖进原始包"
- lab2_1: `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/README.txt:17-61`: clean room `~/var_clean21` = original given dirs (`run, dse, testbench, test_progs, tools, sys_defs.vh, Makefile, run_tests.sh`, `golden_result` symlink) + given `regfile.v/icache.v/cachemem.v` copied from node main tree + **only** the six student modules overlaid from `results/lab2_1/rtl_pipe-fwd/`; `verilog/` has exactly 9 `.v`. Its `summary.json.input_files` hashes re-verified by me: the six student hashes (`03b0386f… pipeline.v`, `f09f6072… if_stage.v`, `5e413519… id_stage.v`, `15e55cf0… ex_stage.v`, `a56914a1… mem_stage.v`, `bf6e0a08… wb_stage.v`) are **identical to zip `lab2_1/rtl/*.v`**, and the given-file hashes equal originals.
- lab2_2: `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/README.txt:11-44`: clean room `~/var_clean22` built from original `Makefile, src/conv_accel_tb.sv, run/conv.f, dse/rtl.f`; **only** `src/conv_accel.v` overlaid (`760e008e…`); the note at `:71-73` confirms the main dir's `conv_accel.v` was deliberately NOT copied.

### 1c. Cleanroom results "lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧均为 1710 周期、与提交一致"
- lab2_1: `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/summary.json`: `test_count=56, all_passed=true, all_cases_passed=true, mean_cpi=3.160133088038037, rtl_fingerprint=06bee114…, validation_fingerprint=bedbd8b4…` — identical to `lab2_1/configs/pipe-fwd/sim_summary.json`. `cmp EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/cases.csv lab2_1/configs/pipe-fwd/sim_cases.csv` → **byte-identical** (both sha256 `dc2df03f21600dc4…`, 56 PASS rows + header). README states "ALL TEST CASES PASSED (56/56)" and "cases.csv byte-identical to baseline cases.csv: True".
- lab2_2: `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/sim.log`: 10 `[PASS]` lines, `ALL TEST CASES PASSED (10/10)`, `[FRAME] C09 frame 1 … 1710`, `C10 frame 1 … 1710`, `C10 frame 2 … 1710`. Against `lab2_2/configs/P_OC1/sim.log`: all 27 `[FRAME]`/`[PASS]`/`ALL TEST` lines are identical as a set (the only diffs are the xrun start timestamp and compile/logging lines, byte 133 line 2). So "10/10 且三帧均为 1710 周期、与提交一致" is exact.

### 1d. "面积未在洁净室重新综合，数值取自提交时的综合结果；…（lab2_1 rtl_fingerprint 一致；lab2_2 conv_accel.v SHA-256 一致）"
- No synthesis artifacts in cleanroom dirs: `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/` = `README.txt, cases.csv, summary.json` (simulation only); `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/` = `README.txt, sim.log`. Statement is true.
- lab2_1 fingerprint: cleanroom `summary.json.rtl_fingerprint` = `06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d` = `lab2_1/configs/pipe-fwd/sim_summary.json` = `.../dse_summary.json` = `.../run_manifest.json`. (For all 14 lab2_1 configs sim==dse==manifest fingerprint too; each config has its own fingerprint, as expected.)
- lab2_2 SHA-256: cleanroom README `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` = `lab2_2/rtl/conv_accel.v` = `lab2_2/configs/P_OC1/conv_accel.v` = `lab2_2/configs/P_OC1/run_manifest.json.input_files[0].sha256` (`src/conv_accel.v`). All 9/9 lab2_2 configs: `run_manifest.input_files` sha256 == config `conv_accel.v` sha256 (re-verified full hashes).

---

## 2. §2.3 difftest2 sentence and §4.3 330 组 — CONFIRMED

Report text (`html:64`):
> 此后又把随机差分扩展到 30 个程序（原有 20 个加新生成 10 个）和另外 9 个变体（pipe-earlyld、pipe-bid、pipe-nohaz、pipe-alusub、pipe-combo、iter-mul16、iter-mul32、iter-mul4、iter-mul2），每个变体各与基线对比一遍，共 270 组；writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。

And §4.3 (`html:155`): "（20 程序 × 3 变体 + 30 程序 × 9 变体，共 330 组）0 失配".

- **Variant list**: `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md:4,9` gives exactly the same 9 names in the same order: `pipe-earlyld, pipe-bid, pipe-nohaz, pipe-alusub, pipe-combo, iter-mul16, iter-mul32, iter-mul4, iter-mul2`. JSON `variants_compared = [earlyld, bid, nohaz, alusub, combo, mul16, mul32, mul4, mul2]`.
- **30 programs (20+10)**: JSON `programs` length 30 = `g01-mixed…g12-mixed, g13-mul…g17-mul, g18-shift-edge, g19-mem-edge, g20-cmp-branch-illegal` (20 existing) + `n21-mixed…n28-mixed, n29-mul, n30-mul` (10 new, seed base 20261217; `md:34-41`).
- **270 groups = 30×9**: JSON has 30×9 = **270 comparisons, 270 `match: true`, 0 non-empty `mismatches`**; `variant_totals` each `programs_run=30, matched=30, mismatched=0, base_errors=0`.
- **"writeback.out、memory.out、终止状态和指令数全部一致，0 失配"**: `EVIDENCE_OPTIONAL/lab2_1/difftest/difftest.py:163-192` builds `match` from (a) `metrics.terminal_status` and `metrics.instructions` equality, (b) normalized line-by-line text equality of `writeback.out`, (c) `memory.out`. In the JSON, all 270 entries have `match=true`, `mismatches=[]`, and no `writeback_diff`/`memory_diff` fields; I additionally checked all 30 × 9 `variant_metrics.{instructions,terminal_status}` equal `base_metrics` (0 differences; `g20-cmp-branch-illegal` terminal_status=3, other 29 = 2). `md:32`: "Mismatches / findings: none. No program had a differing writeback.out line, differing memory.out line, differing terminal status, or differing instruction count."
- **First difftest (20×3)**: `EVIDENCE_OPTIONAL/lab2_1/difftest/difftest_summary.txt:3-4,12-14`: `programs: 20`, `variants: base, nofwd, mul8, mul1`; `nofwd/mul8/mul1 programs=20 matched=20 mismatched=0 base_errors=0`. 20×3 = 60; 60 + 270 = **330** ✓. `EVIDENCE_OPTIONAL/lab2_1/difftest/difftest2/difftest2_summary.md` exists in the zip (cited path resolves).

---

## 3. §3.2 dataflow/reuse bullet — CONFIRMED

Report text (`html:95`, final version):
> **数据流与复用**：整体是输出驻留（output-stationary）数据流：一组输出通道的部分和一直留在 P_OC 个 32 位累加器里，该组 CALC 全部结束后才进入 EMIT 逐拍送出；xmem、wmem 整帧常驻、按地址读出：每拍每个抽头读一个输入值，由 P_OC 路乘法共享（默认 P_K=1 时即每拍一个 x_val）；权重每拍读 P_OC 路（TK 变体读 P_K×P_OC 路），同一权重在整帧所有空间位置上重复使用；默认配置下 CALC 与 EMIT 串行，OVL 变体用两组 bank 让两者重叠。

Checked against zip RTL:
- **Base (`lab2_2/rtl/conv_accel.v`, P_OC=1 default, also P_OC2/P_OC3 clones)**: `x_val_c` single 8-bit read (`:60,75-77`) and reused by `P_OC` multiplies (`:79-85` `prod_c[pc] = x_val_c * w_val[pc]`); weights read `P_OC` lanes/cycle (`:79-84`); accumulators `acc[0:P_OC-1]` (`:56,148,173`) hold the group's partial sums; 3-state FSM makes CALC and EMIT strictly serial (`:143-221`).
- **TK (`lab2_2/configs/P_OC3_TK2/conv_accel.v`, identical structure in TK3/TK5/TK9/P_OC2_TK2)**: `reg signed [7:0] x_val [0:P_K-1]`, `w_val [0:P_K*P_OC-1]` (`:67-68`); per tap `j` one input read `x_val[j] = xmem[xpos_c]` (`:80-94`) shared by the `p=0..P_OC-1` multiplies (`:96-110`); weights `w_val[j*P_OC+p] = wmem[wpos_c]` → `P_K×P_OC` reads/cycle; `wpos_c = ((oc_i*K_H + kyj)*K_W + kxj)*IN_C + ic` (`:99`) depends only on `oc, ky, kx, ic` — **independent of `oy/ox`**; `wmem` persists all frame (`:53-55`, not cleared on reset/frame change).
- **OVL (`lab2_2/configs/P_OC3_TK2_OVL/conv_accel.v`)**: same TK fetch structure (`:88-126`, `x_val[j]` shared across P_OC; `wpos_c` has no `oy/ox`); two banks `accA/accB` (`:82-84`), `full[1:0]` marks a completed group (`:258-270`), EMIT engine only starts a group when its bank is full (`:232-238`) or via the next-cycle shortcut at completion (`:286-291`).
- **"每拍每个抽头读一个输入值，由 P_OC 路乘法共享（默认 P_K=1 时即每拍一个 x_val）"** — exact: base/P_OC-only variants have one `x_val_c` per cycle (P_K=1 default); TK/OVL have P_K `x_val[j]` per cycle, one per tap, each shared across the P_OC multiplies.
- **"同一权重在整帧所有空间位置上重复使用"** — exact: the weight address formula is independent of `oy/ox`, so the same weight word is re-read at every output spatial position where that `(oc,ky,kx,ic)` contributes; `wmem` stays resident for the whole frame.
- **"该组 CALC 全部结束后才进入 EMIT" / OVL judge**: accurate for **every** variant including OVL — a group's EMIT (same group g) starts only after its own CALC completed (`full[bank]` is set on the last CALC edge); what overlaps in OVL is **group g's EMIT with group g+1's CALC**, and the same sentence's final clause states this explicitly ("默认配置下 CALC 与 EMIT 串行，OVL 变体用两组 bank 让两者重叠"). Not misleading; no fix needed.

---

## 4. §3.5 cycle-model paragraph — CONFIRMED, 1 MINOR wording nit

Report text (`html:118`):
> 周期模型验证：每帧 30 个空间位置（OUT_H=5、OUT_W=6）；每空间位置分 G=⌈OUT_C/P_OC⌉ 组，每组 CALC 拍数 = IN_C·⌈K_H·K_W/P_K⌉，EMIT 拍数 = 该组有效通道数（out_ready=1 时）。按默认 benchmark 尺寸（out_ready=1）计算：P_OC1：30×3×(18+1)=1710；P_OC2：30×(18+2)+30×(18+1)=1170；P_OC3：30×(18+3)=630；P_OC3_TK2：30×(10+3)=390；P_OC3_TK3：30×(6+3)=270；P_OC3_TK5：30×(4+3)=210；P_OC3_TK9：30×(2+3)=150；P_OC2_TK2：30×(10+2+10+1)=690；P_OC3_TK2_OVL：30×10+3=303（EMIT 与下一组 CALC 重叠，只多出尾组 3 拍）。全部与实测值逐一吻合（模型按 out_ready=1 计；反压用例 C03/C06/C07 在其余 8 个配置上会因停顿而比模型值更长，见各配置 sim.log；P_OC3_TK2_OVL 的 C03/C06/C07 仍是 303 拍）。

- **"按默认 benchmark 尺寸（out_ready=1）计算"**: accurate — `lab2/lab2_2/DSE_AREA.md:75` fixes `IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1` "与 benchmark 的三帧一致"; `:108-113` defines the benchmark as C09 frame 1 + C10 frames 1/2 with `out_ready=1` during compute. Defaults in RTL (`conv_accel.v:15-22`) are the same.
- **Model formulas**: OUT_H=5, OUT_W=6 → 30 positions; G=⌈3/P_OC⌉; CALC = IN_C·⌈9/P_K⌉ = 18/10/6/4/2 for P_K=1/2/3/5/9; EMIT = `active_c` = 1/2/3 depending on group; matches RTL loops (`P_OC3_TK2/conv_accel.v:173-185`, `:187-221`; base `conv_accel.v:121-198`).
- **All 9 listed expressions evaluated**: 1710, 1170, 630, 390, 270, 210, 150, 690, 303 — all equal `dse_summary.json`/table values and the sim logs' C09 f1 / C10 f1 / C10 f2 (verified for all 9 configs: every config has C09 f1 = C10 f1 = C10 f2 = its model value, e.g. P_OC1 1710/1710/1710, P_OC2 1170×3, P_OC2_TK2 690×3, P_OC3 630×3, P_OC3_TK2 390×3, OVL 303×3, P_OC3_TK3 270×3, P_OC3_TK5 210×3, P_OC3_TK9 150×3).
- **OVL 303 = 30×10+3**: P_OC=3 → G=1 → 30 groups; 30×10 CALC cycles = 300; EMIT of each group overlaps the next group's CALC (3 ≤ 10), only the last group's 3-beat EMIT drains after the last CALC → 303. Matches OVL `sim.log` (C09 f1/C10 f1/C10 f2 = 303/303/303) and the RTL's shortcut/overlap (`P_OC3_TK2_OVL/conv_accel.v:213-301`).
- **Backpressure sentence, all 9 sim logs (C03/C06/C07 frame cycles)**:

| config | model | C03 f1 / f2 | C06 f1 / f2 | C07 f1 / f2 |
|---|---:|---|---|---|
| P_OC1 | 1710 | 1973 / 1973 | 1973 / 1973 | 1973 / **1710 (= model)** |
| P_OC2 | 1170 | 1324 / 1324 | 1324 / 1324 | 1324 / **1170 (= model)** |
| P_OC2_TK2 | 690 | 703 / 703 | 703 / 703 | 703 / **690 (= model)** |
| P_OC3 | 630 | 666 / 666 | 666 / 666 | 666 / **630 (= model)** |
| P_OC3_TK2 | 390 | 415 / 415 | 415 / 415 | 415 / **390 (= model)** |
| P_OC3_TK2_OVL | 303 | 303 / 303 | 303 / 303 | 303 / 303 |
| P_OC3_TK3 | 270 | 336 / 336 | 336 / 336 | 336 / **270 (= model)** |
| P_OC3_TK5 | 210 | 264 / 264 | 264 / 264 | 264 / **210 (= model)** |
| P_OC3_TK9 | 150 | 171 / 171 | 171 / 171 | 171 / **150 (= model)** |

  - "P_OC3_TK2_OVL 的 C03/C06/C07 仍是 303 拍" — **true for all frames** of C03/C06/C07 in OVL `sim.log`.
  - **MINOR nit**: for the other 8 configs the sentence "反压用例 C03/C06/C07 在其余 8 个配置上会因停顿而比模型值更长" overgeneralizes to C07 as a whole. In the public testbench (`lab2/lab2_2/src/conv_accel_tb.sv:288,292,316,321,340,352`): C03 f1+f2 and C06 f1+f2 are `run_frame(1,0,0)` (backpressure), C07 f1 is `run_frame(1,0,0)` (backpressure) but **C07 f2 is `run_frame(0,0,0)` (no backpressure)** — hence C07 f2 equals the model value in all 8 non-OVL configs. The substantive point (model is `out_ready=1`; stalled frames are longer; OVL absorbs stalls) is correct. Fix wording in §9 (F1).

---

## 5. 图 3-3 caption vs raw VCD + in-figure note — CONFIRMED (optional NIT)

Report caption (`html:106`, PDF p8, identical text):
> 图 3-3 lab2_1 波形（12-copy，cycles 47–56）：cycle 50 STORE 0xa→0x1008（mem_stall_w=1 等待 store 被接受）；cycle 51 BUS_LOAD 0x1008（mem_stall_w=1 等待 tag 2）；cycle 52 mem2proc_response=2 接受并记录 tag，cycles 51–55 mem_stall_w=1（请求拍 51 + 等待拍 52–55）冻结前三级（IF/ID、ID/EX、EX/MEM），其中 cycles 52–55 给 MEM/WB 插气泡；cycle 56 mem2proc_tag=2 返回 0xa，停顿撤销并提交（注：cycle 50 的 tag 1/0x555 为后台 I-cache 填充）

Raw VCD samples (`EVIDENCE_OPTIONAL/waveforms/lab21_12-copy.vcd` in zip; identical bytes to workspace `results/vcd/lab21_12-copy.vcd`; sampled per-cycle at t = 50c+49, scope `testbench.pipeline_0`; 1 cycle = 50 units = 5 ns, rising edge of cycle c at t = 50c+25):

| cycle | if_id_v | id_ex_v | ex_mem_v | mem_wb_v | if_stage_pc | mem_stall_w | load_use_stall | bus / response / tag / data / commit |
|---:|---|---|---|---|---|---|---|---|
| 47 | 1 | 0 | 0 | 1 | 0x0c | 0 | 0 | — |
| 48 | 1 | 1 | 0 | 0 | 0x10 | 0 | 0 | — |
| 49 | 1 | 1 | 1 | 0 | 0x14 | 0 | 0 | — |
| 50 | 1 | 1 | 1 | 1 | 0x18 | **1** | **1** | dmem=`STORE`, addr 0x1008, data 0xa; response 0; **tag=1, data=0x555**; commit wr_en=1 idx=2 data=0xa (mulq 0x4ca15402) |
| 51 | 1 | **0** | 1 | **1** | 0x18 | **1** | 0 | dmem=`LOAD` 0x1008, data 0; response=1 (store accept); tag 0 |
| 52 | 1 | 0 | 1 | **0** | 0x18 | **1** | 0 | dmem=NONE; **response=2**; tag 0 |
| 53 | 1 | 0 | 1 | 0 | 0x18 | **1** | 0 | response 0 |
| 54 | 1 | 0 | 1 | 0 | 0x18 | **1** | 0 | response 0 |
| 55 | 1 | 0 | 1 | 0 | 0x18 | **1** | 0 | response 0 |
| 56 | 1 | 1 | 0 | 1 | 0x1c | **0** | 0 | **tag=2, data=0xa**; **commit wr_en=1 idx=3 (r3) data=0xa** |
| 57 | 1 | 1 | 1 | 0 | 0x20 | 1 | 0 | next dmem=`STORE` 0x1008→? (r3→0x1108) |

- **Register holds 51–55 (bit-level check, all 15 checked registers)**: `if_id_valid_reg=1`, `if_id_IR_reg=0xb4610100`, `if_id_NPC_reg=0x18` constant; `ex_mem_valid_reg=1`, `ex_mem_IR_reg=0xa4610000` (LDQ), `ex_mem_NPC_reg=0x14`, `ex_mem_alu_result_reg=0x1008`, `ex_mem_store_data_reg=0` constant; `id_ex_valid_reg=0`, `id_ex_IR_reg=0xa4610000`, `id_ex_NPC_reg=0x14`, `id_ex_rega_reg=0`, `id_ex_regb_reg=0x1008` constant; `mem_wb_valid_reg`: **1 at 51, 0 at 52–55** (bubble starts at 52), `mem_wb_IR_reg=0xb4410000` (STQ) held.
- **Instruction decode (from `if_id/ID/ex_mem` IRs, and `lab2/lab2_1/test_progs/12-copy.mem`)**: `0xb4410000` opcode 0x2d STQ (`stq r2,0(r1)`, r1=0x1008, r2=0xa), `0xa4610000` opcode 0x29 LDQ (`ldq r3,0(r1)`), `0xb4610100` opcode 0x2d STQ (`stq r3,0x100(r1)`), `0x4ca15402` opcode 0x13 (INTM mulq).
- **Caption claim-by-claim**:
  - cycle 50 STORE 0xa→0x1008, `mem_stall_w=1` waiting for store acceptance: PASS (dmem_command=2, addr 0x1008, data 0xa, `mem_stall_w=1` sampled at 50; raw high interval `[50.0, 50.7]` then dips when accepted at the negedge, response=1 visible in c51).
  - cycle 51 BUS_LOAD 0x1008, `mem_stall_w=1`: PASS (dmem_command=1, addr 0x1008, data 0; stall=1; c51 response=1 is the store's acceptance, load's response=2 appears in c52 — "等待 tag 2" describes the load wait, and c52's claim is separately correct).
  - cycle 52 `mem2proc_response=2` accepts and records tag: PASS (response=2 at c52; v3/wavecheck: `mem_stage_0.state=S_WAIT`, `tag=2` from x=52.0).
  - `mem_stall_w=1` at cycles 51–55 ("请求拍 51 + 等待拍 52–55"): PASS (sampled 1 at 51–55; raw high `[51.0, 55.7]`, falls at 55.7 → c56 = 0).
  - "冻结前三级（IF/ID、ID/EX、EX/MEM）": PASS — RTL `lab2_1/rtl/pipeline.v:379-381, 412-413, 457-458` holds IF/ID, ID/EX, EX/MEM registers when `mem_stall_w=1`; VCD shows all bits of all three register sets constant 51–55. **Nuance**: `id_ex_valid_inst=0` already during 51–55 — the load-use hazard in cycle 50 (`load_use_stall=1` at c50, `pipeline.v:414-422` clears ID/EX valid+control at the 50→51 edge) put a bubble in ID/EX, which the stall then holds at 0. So the ID/EX register is frozen but carries a bubble; IF/ID (0xb4610100 STQ) and EX/MEM (0xa4610000 LDQ valid=1) hold real instructions. This matches the figure's notes (see below), not misleading; optional caption clarification in §9 (N2).
  - "cycles 52–55 给 MEM/WB 插气泡": PASS (mem_wb_valid = 1 at 51, 0 at 52–55, 1 at 56).
  - cycle 56 `mem2proc_tag=2` returns 0xa, stall released, commits: PASS (tag=2, data=0xa, stall=0, mem_wb_valid=1, commit_wr_en=1 idx=3, data=0xa).
  - note "cycle 50 的 tag 1/0x555 为后台 I-cache 填充": PASS — `imem_command=1`, `imem_addr=0x28` at c45; `imem_fill_pending=1, imem_fill_tag=1` during c46–c49; the fill returns at c50 as `mem2proc_tag=1, mem2proc_data=0x555` (= word at 0x28 in `12-copy.mem`, `0000000000000555`).
- **In-figure note check**: `report/assets/wave_lab21_mem.png` sha256 `0504500770f56f40…` = zip `EVIDENCE_OPTIONAL/report_assets/wave_lab21_mem.png`; embedded PDF page-8 image is pixel-identical (MAE 0.0) to this asset. Read visually: note 4 is fully rendered: "4. Cycles 51-55: mem_stall_w = 1 (load stall: request cycle 51 + wait cycles 52-55) freezes the pipeline: if_stage_pc holds 0x18, IF/ID and EX/MEM hold (ex_mem_valid_inst = 1); during cycles 52-55 MEM/WB is forced to a bubble (mem_wb_valid_inst = 0)." Note 2 states "the load-use hazard already inserted an ID/EX bubble (load_use_stall = 1 in cycle 50, id_ex_valid_inst = 0 in cycles 51-55)". Note 6 covers the tag 1 / 0x555 background I-cache fill. All consistent with the caption; the caption's "冻结前三级（IF/ID、ID/EX、EX/MEM）" is the RTL freeze set, while the figure's note 4 names the two stages holding valid instructions — no contradiction.

---

## 6. §4.2 commands/comments literal check + PDF line wrapping — CONFIRMED (optional NIT)

### 6a. Literal correctness against Makefiles / scripts / zip configs
- `# 环境` / `ssh -p 11136 s2400012891@10.129.70.17` / `source /etc/profile.d/eda.sh # 提供 xrun / VCS(可用 license) / Genus / python3` — matches cleanroom/VCS READMEs (same host/port/user, `/etc/profile.d/eda.sh`, tools).
- `# lab2_1：用提交包 lab2_1/rtl 的六个 .v 覆盖 lab2_1/verilog/（保留给定支持文件）` — zip `lab2_1/rtl/` has exactly six `.v` (`pipeline/if_stage/id_stage/ex_stage/mem_stage/wb_stage.v`); the three given support `.v` are not shipped there (`GIVEN_SUPPORT_NOTES.txt`), so overwriting the six in `lab2_1/verilog/` keeps the support files. ✓
- `cd ~/ai-design-2026/lab2/lab2_1`; `make xrun` → `Makefile:31-32` = `python3 run/run_tests.py --simulator xrun --name baseline --max-cycles 2000000 --timeout 60`; expected lines `ALL TEST CASES PASSED (56/56)` and `Mean CPI (56 equally weighted cases): 3.160133088` — confirmed in cleanroom/VCS records. ✓
- `RUN=$(ls -t build/sim/xrun | head -1) # 取本次生成的最新运行目录名` — `lab2/lab2_1/run/run_tests.py:246-248,288,297` writes `build/sim/<sim>/<name>_<stamp>_<8hex>/summary.json`, so this picks the just-created directory. ✓
- `make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'` — `lab2/lab2_1/Makefile:34-35` → `dse/dse.py run --sim-summary "build/sim/xrun/$RUN/summary.json" --name pipe-fwd`; `dse.py:307-309` accepts `run --name --sim-summary`; `dse.py:125-129` validates `full_suite/all_passed/test_count=56/eligible` and `rtl_fingerprint == design['rtl_fingerprint']` (and `input_files`, `validation_fingerprint`), matching the note "lab2_1 的综合入口会用 --sim-summary 校验 rtl_fingerprint 与仿真 summary 一致". ✓ (Without `--sim-summary`, `mean_cpi=None, eligible=False, functional_test='not_attached'` — so SIM_SUMMARY is indeed needed for a comparable result.)
- `# 其它配置：先备份现有 verilog/，用 lab2_1/configs/<cfg>/rtl/ 的 9 个 .v 覆盖 verilog/，` — all 14 `lab2_1/configs/<cfg>/rtl/` contain exactly 9 `.v` (6 student + regfile/icache/cachemem; the 42 support copies all equal originals), so backing up `verilog/` is sensible. ✓
- `# 再依次重新执行 make xrun、RUN=$(ls -t build/sim/xrun | head -1) 与 make dse（--name 改为 <cfg>）` — matches Makefile behavior; `--name` is the DSE run name; SIM_SUMMARY must point to the fresh `summary.json`. ✓
- `# （iter-mul* 还需同步 ex_stage.v 的 MUL_BITS 与 pipeline.v 的实例化覆盖）` — all 6 iter-mul configs: `ex_stage.v:5 parameter integer MUL_BITS = N` and `pipeline.v:300 ex_stage #(.MUL_BITS(N)) ex_stage_0` for N = 1, 2, 4, 8, 16, 32 (`MUL_CYCLES = 64/MUL_BITS`, `ex_stage.v:74`). The two files do have to agree. **NIT**: the config snapshots already ship both in sync, so "还需同步" could read as an extra manual step; optional rewording in §9 (N3). Not false.
- `# lab2_2：用最终 conv_accel.v（P_OC=1）覆盖 src/conv_accel.v` — `lab2_2/rtl/conv_accel.v` line 19 `parameter integer P_OC = 1`; `run/conv.f` = `src/conv_accel.v` + `src/conv_accel_tb.sv`. ✓
- `cd ~/ai-design-2026/lab2/lab2_2`; `make xrun` → `lab2/lab2_2/Makefile:49-59` (`mkdir -p build/xrun; rm -f build/xrun/sim.log; xrun ... -l build/xrun/sim.log; grep 'ALL TEST CASES PASSED (10/10)'`); expected `C09/C10 帧 1710 周期` matches `P_OC1/sim.log`. ✓
- `make dse DSE_ARGS='--name P_OC1'` — `lab2/lab2_2/Makefile:12-13` → `dse/dse.py run --name P_OC1`; CLI at `lab2/lab2_2/dse/dse.py:266-271`. ✓
- `# 其它配置：先保存 build/xrun/sim.log，再把 lab2_2/configs/<cfg>/conv_accel.v 覆盖到 src/conv_accel.v，然后重跑 make xrun 与 make dse（--name 改为 <cfg>）` — all 9 configs have `conv_accel.v`; `make xrun` deletes/rewrites `build/xrun/sim.log` (so save first); `+case=` uses `CASE_ARG := +case=$(CASE)` and still logs to `build/xrun/sim.log` — note's claim "lab2_2 单例调试（+case=）会覆盖 build/xrun/sim.log" is true. ✓
- Note `lab2_1 每次运行写入独立的 build/sim/<sim>/<run>/ 目录` ✓; `Genus 已限 2 CPU` ✓ (`dse.py:36` `'max_cpus': 2` in both labs); `修改 RTL 后必须重新运行仿真与综合` ✓ workflow rule (lab2_1 enforces fingerprint; §4.3/README require sim+synth of same config).

### 6b. PDF rendering / copy-paste wrapping
- HTML `<pre>` has 17 non-empty lines (19 total with 2 blank separators). Extracted from the PDF page 11 with PyMuPDF (`fitz`, spans/fonts `Consolas` 8.6 + `NSimSun` 8.6): **17 lines, 1:1 with the HTML lines after whitespace normalization** (all MATCH). No source line is split across two rendered lines → **no line wrapping in the PDF**.
- Right edges (pt) of the longest lines: `make xrun … # 期望 ALL TEST CASES PASSED (56/56)，Mean CPI 3.160133088` ends at x = 503.1; `# 再依次重新执行 make xrun、RUN=… 与 make dse（--name 改为 <cfg>）` ends at 499.2; `make xrun … (10/10)；C09/C10 帧 1710 周期` ends at 500.5. Content frame right edge is 555.5 pt (page 11 body spans x 56.2–555.5; the `<pre>` starts at x 47.2). Minimum slack ≈ 52 pt. Longest pure-ASCII command line `make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'` (80 chars) ends at 425.3 pt. → Copy-paste of commands from the PDF is not broken by wrapping.
- Side observation (pre-existing, not introduced by this edit): poppler `pdftotext` drops the CJK glyphs of this PDF (ASCII/numbers extract normally), while PyMuPDF extracts Chinese cleanly and every code line intact. ASCII command lines are complete in both.

---

## 7. §4.1 / §4.3 updated wording — CONFIRMED (optional NOTES)

### §4.1 (`html:124-128`)
- `lab2_1/rtl/`: six student modules (hashes == `configs/pipe-fwd/rtl/*.v`, final baseline), `dse_rtl.f` (`2342b07e…` == original `lab2/lab2_1/dse/rtl.f`), `GIVEN_SUPPORT_NOTES.txt` (exists at `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`; records SHA-256 MATCH for `regfile.v, icache.v, cachemem.v, sys_defs.vh` and `dse/rtl.f` against originals; notes support files are intentionally not duplicated at `lab2_1/rtl/` top level). Matches "给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改（哈希校验记录于 GIVEN_SUPPORT_NOTES.txt）". **Optional note**: the report names the file without its `lab2_1/rtl/` location; root README states it. Path exists in zip as stated.
- `lab2_1/configs/<cfg>/` (14 configs: iter-mul1/2/4/8/16/32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd, pipe-nofwd, pipe-nohaz, serial): each has exactly `rtl/` (9 `.v`) + `sim_summary.json, sim_cases.csv, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt` — matches the §4.1 list verbatim (checked programmatically, 14/14 ok).
- `lab2_2/rtl/`: `conv_accel.v` (P_OC=1 at line 19; sha `760e008e…`), `run_conv.f` (`85bc6f87…` == original `lab2/lab2_2/run/conv.f`), `dse_rtl.f` (`a9f24860…` == original `lab2/lab2_2/dse/rtl.f`). ✓
- `lab2_2/configs/<cfg>/` (9 configs): each has exactly `conv_accel.v, sim.log, frame_cycles.txt, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt` (9/9 ok). ✓
- `EVIDENCE_OPTIONAL/`: `lab2_1/{audit_report.md, audit_variants.md (both with post-audit addendum), cleanroom_repro/{README.txt,cases.csv,summary.json}, difftest/{difftest.py, difftest_summary.json/.txt, gen_progs.py, progs/20, rtl_snap/}, difftest2/{difftest2_summary.md, difftest2_summary.json}, sim_pipe-fwd_vcs/{README.txt,cases.csv,summary.json}}`; `lab2_2/{audit_report.md, audit_variants.md (both with addendum), cleanroom_repro/{README.txt,sim.log}, vcs_check/{README.txt,sim.log,sim_C03_waves.log}}`; `waveforms/{README.txt + 4 VCD}`; `report_assets/{6 PNG}` — covers "审计报告、VCS 交叉验证日志、随机差分测试摘要、波形 VCD 与波形图、洁净室复现记录（lab2_1 与 lab2_2 各自一套）". ✓
- `MANIFEST.txt / manifest.json … 本次为 0 项`: `MANIFEST.txt:49` "PENDING - expected items not yet present (0)"; `manifest.json` `pending: []`, `totals: {payload_files: 397, payload_bytes: 9969749, pending_items: 0}`; all 397 hashed entries verified. ✓

### §4.3 (`html:155-158`)
- Bullet 1: Xcelium 56/56 mean CPI 3.160133088 ✓ (`pipe-fwd/sim_summary.json` `mean_cpi 3.160133088038037`); VCS 56/56 and per-case identical ✓ (`EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs/summary.json` mean_cpi/fingerprints equal baseline; `cases.csv` **byte-identical** to baseline `sim_cases.csv`; README "PASS - ALL TEST CASES PASSED (56/56)"); cleanroom 56/56 + byte-identical cases.csv ✓; difftest 330 groups ✓ (item 2); independent audit 0 BLOCKER/0 MAJOR ✓ (`EVIDENCE_OPTIONAL/lab2_1/audit_report.md:96` "BLOCKER 0，MAJOR 0，MINOR 1（F-01），NOTE 7（F-02…F-08）").
- Bullet 2: lab2_2 Xcelium 10/10 ✓ (`P_OC1/sim.log`); VCS 10/10 & frame cycles consistent ✓ (`EVIDENCE_OPTIONAL/lab2_2/vcs_check/sim.log`: 10 `[PASS]`, `ALL TEST CASES PASSED (10/10)`, `[FRAME] C09 frame 1 … 1710`, `C10 frame 1 … 1710`, `C10 frame 2 … 1710`); cleanroom 10/10 ✓; audit 0 BLOCKER/0 MAJOR, **4 MINOR = 3 process/record + 1 RTL robustness, 6 NOTE** ✓ — `EVIDENCE_OPTIONAL/lab2_2/audit_report.md:185` "BLOCKER: 0, MAJOR: 0, MINOR: 4 (F1–F4), NOTE: 6 (F5–F10)", with F1 (DSE `architecture_params={}` record), F3 (`mapped.v/mapped.sdc/genus.log` not archived), F4 (report not yet written + extra P_K variants not yet audited) = 3 process/records, and F2 (`out_data_c` in `always @(*)` reading unpacked `acc[]`, degenerate 1×1×1 geometry sensitivity) = 1 RTL robustness; "全部配置记录均已按配置归档在 lab2_1/configs/ 与 lab2_2/configs/ 下，汇总证据在 EVIDENCE_OPTIONAL/" ✓ (14+9 config dirs complete; evidence files present). Note F2 addendum says F2 was later exercised by a hidden 1×1×1 test (`results/verify/hidden22/`) with no issue — the report wording still accurately describes the audit's MINOR categories.
- Bullet 3 (given-file hashes): "lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、112 个 test_progs 以及 lab2_2 的 14 个给定文件，在工作区与节点均与原始包 SHA-256 一致；lab2_1 的 280 个 golden_result 文件体积较大，未纳入工作区与 git（.gitignore 显式排除），在节点与本地原始包逐一比对同样 280/280 一致。"
  - 22 non-document given lab2_1 files = 25 non-test_progs given (`sys_defs.vh, Makefile, run_tests.sh, 3 support .v, testbench/2, run/2, dse/6, tools/6`) minus 3 documents (`README.md, DSE_AREA.md, .gitignore`); list matches "testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等" ✓. 112 test_progs ✓. lab2_2 14 given ✓.
  - Workspace + node vs original: verified by me for workspace (137/137, 14/14); node 417/417 & 14/14 per `results/verify/given_files_integrity.md`. (Same NOTE as item 1: the exhaustive table is not in the zip; zip has partial hash records.)
  - golden_result: 280 files, 564 MB in original; **absent in workspace** (0 present, .gitignore root line `lab2/lab2_1/golden_result/`) ✓; "在节点与本地原始包逐一比对同样 280/280 一致" matches `given_files_integrity.md` §1b/§1c/§1d (node 280/280 identical to local Downloads originals; 10/10 spot-hash). Fix from v4 is correctly applied (no longer claims workspace match for golden_result).
- Bullet 4: version-management sentence unchanged; no git command was run by this audit.
- **audit_variants citation path**: the only `audit_variants` path in the report is §2.4 "（见 EVIDENCE_OPTIONAL/lab2_2/audit_variants.md）" → zip has `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (sha256 `f741f47af3c395ed…` == workspace `results/lab2_2/audit_variants.md`), with "Post-audit addendum (2026-12-16, appended at final packaging)" at line 237+; counts at `:7,27` "PASS-with-tests: 6; PASS-with-notes: 3; SUSPECT: 0" match §2.4. `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` (sha `d3149b40481122a2…` == workspace) also has its addendum (`:581+`); `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` and `lab2_2/audit_report.md` have addenda too (`:116+`, `:197+`), all byte-identical to the workspace `results/` copies.

---

## 8. Root `README.txt` (in zip) — CONFIRMED

`README.txt` (3505 B, sha256 `0591252ddcac61ce…`) checked claim by claim:
- "Lab2_Report_team12.pdf experiment report (12 pages, Chinese)" — PDF 12 pages, Chinese text extractable via PyMuPDF. ✓
- `lab2_1/rtl/` "6 submitted student modules (final baseline pipe-fwd): pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v, plus dse_rtl.f (unchanged given file) and GIVEN_SUPPORT_NOTES.txt (generated hash notes for the given support files)" — exact dir content; `dse_rtl.f` == original; `GIVEN_SUPPORT_NOTES.txt` header "Generated (UTC): 2026-12-16T14:15:50Z", content = SHA-256 match notes for given support files (`regfile.v, icache.v, cachemem.v, sys_defs.vh`) + `dse/rtl.f`. ✓
- `lab2_1/configs/<cfg>/` "14 DSE configs (iter-mul1/2/4/8/16/32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd, pipe-nofwd, pipe-nohaz, serial): rtl/ (9 .v), sim_summary.json, **sim_cases.csv**, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt" — 14 dirs, 16 files each, lists match. ✓
- `lab2_2/rtl/` "conv_accel.v (final P_OC=1), run_conv.f, dse_rtl.f" — exact; both given files == originals. ✓
- `lab2_2/configs/<cfg>/` "9 DSE configs (P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL): conv_accel.v, sim.log, frame_cycles.txt, dse_summary.json/.csv, run_manifest.json, area.rpt, timing.rpt" — 9 dirs, 8 files each. ✓
- "EVIDENCE_OPTIONAL/ audit reports (with post-audit addenda), variant audits, clean-room reproduction records, VCS cross-check logs, difftest summaries, waveforms (VCD + PNG), report figures" — all present (see §7); both audit reports and both variant audits carry post-audit addenda. ✓
- "MANIFEST.txt / manifest.json list size and SHA-256 of every payload file (PENDING count: 0 at packaging time)" — 397 payload entries verified, pending 0; the two manifests themselves are excluded (MANIFEST.txt states this). ✓
- **Key results**:
  - lab2_1 "Xcelium 56/56, mean CPI 3.160133088 (pipe-fwd baseline); 14 configs synthesized with Genus/GPDK045 at 30 ns, all timing MET. Best CPI: pipe-combo 2.824732 (148,249.8 um^2); smallest area: iter-mul1 141,910.8 um^2; Pareto frontier has 7 configs." — from zip `lab2_1/configs/*/dse_summary.json`: 14/14 `timing_met=true`, `functional_test='passed_56_of_56'`, `eligible=true`; pipe-combo 2.824731775… / 148,249.758 µm²; iter-mul1 141,910.848 µm²; recomputed Pareto (minimize area, mean_cpi) = {iter-mul1, iter-mul16, iter-mul2, iter-mul4, iter-mul8, pipe-alusub, pipe-combo} = 7. ✓
  - lab2_2 "Xcelium 10/10, C09 f1 / C10 f1 / C10 f2 = 1710 / 1710 / 1710 cycles (P_OC1 baseline); 9 configs synthesized at 10 ns, all timing MET. Fastest: P_OC3_TK9 150 cycles; balanced: P_OC3_TK2_OVL 303 cycles, 33,151.4 um^2; Pareto frontier has 8 configs." — zip `lab2_2/configs/P_OC1/sim.log`: 1710/1710/1710; 9/9 `timing_met=true`, `status='ok'`; P_OC3_TK9 150; OVL 303, 33,151.36 µm² → 33,151.4; recomputed Pareto = 8 (all except P_OC2_TK2). ✓
- "How to reproduce (XLAB node)": `source /etc/profile.d/eda.sh`; lab2_1 copy six .v over `~/ai-design-2026/lab2/lab2_1/verilog/` (keep given support files), `make xrun` expect 56/56 & 3.160133088; lab2_2 copy `conv_accel.v` over `~/ai-design-2026/lab2/lab2_2/src/`, `make xrun` expect 10/10 & C09/C10 = 1710; "Other DSE configs: overlay the config's rtl files and repeat."; "Synthesis: see the PDF report section 4.2 for the exact make dse invocation (lab2_1 needs SIM_SUMMARY=<run>/summary.json; lab2_2 uses make dse DSE_ARGS='--name <cfg>')." — all literal and consistent with §4.2/Makefiles (lab2_1 without `--sim-summary` yields `mean_cpi=None, eligible=False, functional_test='not_attached'`, so "needs" is accurate for a valid/eligible result). ✓

---

## 9. Remaining fixes

### F1 — MINOR (item 4, §3.5 backpressure sentence; `html:118`, PDF p10)
- Current: `反压用例 C03/C06/C07 在其余 8 个配置上会因停顿而比模型值更长，见各配置 sim.log；P_OC3_TK2_OVL 的 C03/C06/C07 仍是 303 拍`
- Replace with: `反压用例 C03/C06/C07 的带反压帧在其余 8 个配置上会因停顿而比模型值更长（C03/C06 两帧均带反压；C07 仅帧 1 带反压，帧 2 等于模型值），见各配置 sim.log；P_OC3_TK2_OVL 的 C03/C06/C07 仍是 303 拍`
- (Everything else in the paragraph — formulas, 9 model values, OVL `30×10+3=303`, all benchmark sim values — is confirmed and needs no change.)

### Optional NITs (no error; only if a rebuild happens)
- **N2 (item 5, 图 3-3 caption; `html:106`)**: add the ID/EX bubble qualifier to align textually with figure note 2/4: `…冻结前三级（IF/ID、ID/EX、EX/MEM；其中 ID/EX 自 cycle 51 起为 load-use 气泡，id_ex_valid=0）…`. Current wording is accurate (RTL freezes all three registers) and the figure note already explains the bubble; not required.
- **N3 (item 6, §4.2 iter-mul comment; `html:143`)**: if desired, clarify that the config snapshots already keep them synchronized: `# （iter-mul* 的 ex_stage.v 中 MUL_BITS 默认值与 pipeline.v 的实例化覆盖需保持一致，配置快照中已同步）`. Current comment is not false.
- **N4 (items 1/7 evidence packaging, optional)**: the exhaustive given-file audit table (`137/137` non-golden lab2_1 + `14/14` lab2_2, node 417/417 incl. `280/280` golden_result) lives only in workspace `results/verify/given_files_integrity.md`; the zip carries partial hash records (`lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` for 5 files workspace-vs-original; cleanroom READMEs for 10 + 5 given files node-vs-original). Claims are accurate; adding `given_files_integrity.md` to `EVIDENCE_OPTIONAL/` would make the in-zip evidence exhaustive. No wording change needed.
