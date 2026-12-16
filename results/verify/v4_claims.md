# v4_claims — Wave-4 audit of factual claims in the FINAL Lab 2 report

- Date: 2026-12-16 (wave 4)
- Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Report audited: `report/lab2_report.html` (sha256 `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587`, 159 lines) and `report/Lab2_Report_team12.pdf` (sha256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d`, 12 pages). Both hashes match the task statement; the PDF inside `submission/Lab2_Report_team12.zip` (`Lab2_Report_team12/Lab2_Report_team12.pdf`) is the same file (`manifest.json` sha256 `7a8b05ff…`, 1 985 546 B).
- Evidence read: `results/**`, `report/notes/**`, `lab2/**`, `configs/**`, `submission/Lab2_Report_team12.zip` (399 entries = 397 payload files + 2 manifests; payload sizes and SHA-256 re-verified: 0 missing, 0 size mismatch, 0 hash mismatch), `.git/config`, `.git/refs/**`, `.git/logs/HEAD`.
- Mode: read-only. Only this file (`results/verify/v4_claims.md`) was written. No git command was run; git state was inspected by reading `.git/` metadata files only.
- Scope: the 10 revised-claim items listed in the task. Numbers in tables not listed as revised were not re-derived from scratch (they are covered by `results/verify/v3_numbers.md`, `report_numbers_audit.md`).

## 0. Verdict summary

| # | Claim (report line) | Verdict | One-line reason |
|---|---|---|---|
| 1 | §1 cleanroom wording + `rtl_fingerprint 校验一致` (html:39) | **MINOR** | Cleanroom facts all confirmed for both labs; `rtl_fingerprint` exists only for lab2_1 — lab2_2 summaries/manifests have no fingerprint field (`grep rtl_fingerprint results/lab2_2` = 0 hits); lab2_2 linkage is RTL SHA-256 (`760e008e…`) |
| 2 | §2.3 / §4.3 difftest counts (html:64, 71, 153) | **CONFIRMED** | 20×3 = 60 (nofwd/mul8/mul1, 20/20 matched each, 0 mismatch) + 30×9 = 270 (0 mismatch) = 330 comparisons |
| 3 | §2.4 / §3.3 audit counts (html:71, 99, 154) | **MINOR** | Counts all confirmed (lab2_1 0B/0M+1 MINOR+7 NOTE; lab2_2 0B/0M+4 MINOR+6 NOTE; variants 6+3, 0 SUSPECT, file in zip byte-identical); only the label "4 项流程/记录类 MINOR" is imprecise — F2 is an RTL robustness item, not process/records |
| 4 | §2.5 "没有只跑仿真、未做综合的配置" (html:73) | **CONFIRMED** | 14 sim == 14 dse == 14 configs (lab2_1); the only extra sim dir is `sim_pipe-fwd_vcs` (VCS re-run of pipe-fwd, which has `dse_pipe-fwd`); all 14 zip configs carry dse artifacts |
| 5 | §3.2 new bullets (html:91–95) | **CONFIRMED** (1 wording nit, MINOR) | Every RTL statement checked in `src/conv_accel.v`, `P_OC3_TK2/conv_accel.v`, `P_OC3_TK2_OVL/conv_accel.v`; only "每拍共享读一个输入值 x_val" is baseline/P_OC-only phrasing (TK reads P_K inputs/cycle, each shared across P_OC lanes) |
| 6 | §3.1 formulas/wording; §3.4; captions 3-2/3-3 (html:86–87, 102–106) | **CONFIRMED** | Formulas and rules match lab2_2 README §1–§2 and RTL; all captions pass `v3_wavecheck.md` claim-by-claim; revised 3-2/3-3 wording matches RTL/VCD (mem_stall_w high 50 and 51–55, freeze+bubble 52–55, ID/EX only valid+control cleared); optional NIT: 3-3 does not mention cycle 51 mem_stall_w=1 |
| 7 | §4.1 package contents (html:124–128) | **CONFIRMED** (+1 extra MINOR in §2.4 pointer) | Every listed path/file present in the zip exactly as described; root README.txt present; PENDING = 0; extra: §2.4 "分析摘要见 EVIDENCE_OPTIONAL/lab2_1/" has no matching analysis-summary file in the package |
| 8 | §4.2 commands literal check (html:132–149) | **CONFIRMED** | `build/sim/xrun/<name>_<stamp>_<hex>/summary.json` is exactly what `run_tests.py` writes (`run_tests.py:247,288`); `make dse` flags match both Makefiles and both `dse.py` CLIs; config paths match zip; iter-mul note matches RTL (MUL_BITS in `ex_stage.v:5` + `pipeline.v:300`) |
| 9 | §4.3 bullets incl. 22 / 14 files, 330 groups, GitHub (html:153–156) | **MINOR** | 330 groups and GitHub OK; "112 个 test_progs 和 280 个 golden_result 文件…在工作区与节点均与原始包一致" is wrong for golden_result: workspace `lab2/lab2_1/` has **no** `golden_result/` (absent by design, `.gitignore:30`); 280/280 was verified node-vs-original only |
| 10 | §1 "关键节点都有提交记录" & GitHub remote (html:38, 156) | **CONFIRMED** | `.git/config` origin URL = `git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`; local `main` == `origin/main` == `64e7afc…`; 5 milestone commits in `.git/logs/HEAD`; post-audit commit/push expected, so current uncommitted wave-4 files are not an error |

No MAJOR and no CONTRADICTED findings. Four MINOR wording fixes (items 1, 3, 5, 9) + one extra MINOR pointer (§2.4), all fixable by text edits / repackaging.

---

## 1. §1 cleanroom wording — MINOR

Report text (`report/lab2_report.html:39`):
> 两个实验都做了洁净室复现：只把提交的模块覆盖回原始包，其余保持原样，重跑公开测试，测试结果与周期数都与提交逐例一致（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧 1710 周期一致）。面积没有在洁净室里重新综合，来自同一份 RTL 快照（rtl_fingerprint 校验一致）的提交综合结果。

What is confirmed:
- lab2_1 cleanroom 56/56, `cases.csv` byte-identical, exact mean CPI match: `results/verify/cleanroom21_final/README.txt:35,39,71,76` (independent re-run in `~/vfy_clean21`), and the packaged record `zip:EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/README.txt` (earlier run in `~/var_clean21`, `created_utc 20261216T125414Z`): "ALL TEST CASES PASSED (56/56) … cases.csv byte-identical to baseline cases.csv: True"; its `summary.json` has `mean_cpi 3.160133088038037`, `rtl_fingerprint 06bee114…`, `validation_fingerprint` equal to baseline (`sim_pipe-fwd/summary.json`).
- lab2_2 cleanroom 10/10 with the three 1710-cycle frames: `results/verify/cleanroom22_final/README.txt:47,49-52` and `zip:EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/sim.log` (10 `[PASS]`, `ALL TEST CASES PASSED (10/10)`, `C09 f1 / C10 f1 / C10 f2 = 1710`).
- "面积没有在洁净室里重新综合": true — cleanroom records contain only simulation outputs (`cleanroom21_final/{README.txt,cases.csv,summary.json}`, `cleanroom22_final/{README.txt,sim.log,sim_raw.log}`, zip copies likewise); no synthesis artifacts there.
- "同一份 RTL 快照" for lab2_1: cleanroom `summary.json` `rtl_fingerprint` = `06bee114…` = `sim_pipe-fwd` = `dse_pipe-fwd` = manifest (`results/verify/fingerprints_lab21.md:5,21,59-60`, all 14 configs PASS).
- "同一份 RTL 快照" for lab2_2: cleanroom README states all 4 copies identical `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` (`results/verify/cleanroom22_final/README.txt:35-37,86`) = `lab2_2/src` = `results/lab2_2/rtl_P_OC1` = `configs/lab2_2/P_OC1`; and the P_OC1 DSE `run_manifest.json` records `input_files[0] = {path: src/conv_accel.v, sha256: 760e008e…}` (`results/lab2_2/dse_P_OC1/run_manifest.json:30-34`; all 9/9 configs match, `results/verify/fingerprints_lab22.md:12`).

Why MINOR: the field named `rtl_fingerprint` does not exist for lab2_2.
- `results/lab2_2/dse_P_OC1/summary.json` keys: `name, status, architecture_params, functional_params, clock_period_ns, run_directory, library_reused, functional_test, mapped_top, cell_count, cell_area_um2, worst_slack_ns, timing_met` — no fingerprint field.
- `grep -rn rtl_fingerprint results/lab2_2` → 0 hits; `grep -rl rtl_fingerprint results/lab2_1` → 59 files. `lab2/lab2_2/dse/dse.py:43-44,199,217-221` only records per-file `sha256` snapshots; it never computes an object/fingerprint hash.
- So "（rtl_fingerprint 校验一致）" as a parenthetical covering both labs overstates the lab2_2 evidence. The substance is still true (same RTL snapshot, verified by SHA-256), just not via an `rtl_fingerprint` field.

Suggested wording (see §11 fix P1-2).

## 2. §2.3 / §4.3 difftest numbers — CONFIRMED

- 20 programs × 3 variants = 60 comparisons, 0 mismatch: `results/lab2_1/difftest/difftest_summary.txt:3-4` (`programs: 20`, `variants: base, nofwd, mul8, mul1`) and `:12-14` (`nofwd/mul8/mul1 programs=20 matched=20 mismatched=0`). Variants are pipe-nofwd, iter-mul8, iter-mul1 as §2.4 (html:71) and §2.3 (html:64) say. Compared artifacts include writeback.out / memory.out (+ terminal status / instruction count).
- 30 programs × 9 variants = 270 comparisons, 0 mismatch: `results/verify/difftest2_summary.md:4` ("0 mismatches across 9 newer variants × 30 random programs (270 variant-vs-baseline comparisons)"), `:32` ("Mismatches / findings: none"); variants = `pipe-earlyld, pipe-bid, pipe-nohaz, pipe-alusub, pipe-combo, iter-mul16, iter-mul32, iter-mul4, iter-mul2` (includes `pipe-combo`, matching "含 pipe-combo"); programs = original 20 + 10 new (`:34-41`), statuses: 29 × terminal_status=2, `g20-cmp-branch-illegal` = 3.
- §4.3 "20 程序 × 3 变体 + 30 程序 × 9 变体，共 330 组": 60 + 270 = 330 ✓ (html:153).
- Evidence is inside the zip: `EVIDENCE_OPTIONAL/lab2_1/difftest/difftest_summary.{json,txt}`, `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.{md,json}` (md/json byte-identical to `results/verify/difftest2_summary.*`).
- §2.3 pointer "（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）" (html:64) resolves in the zip ✓.

## 3. §2.4 / §3.3 audit counts — MINOR (one label), rest CONFIRMED

lab2_1 (html:71): "独立审计 0 BLOCKER / 0 MAJOR（1 MINOR：HALT 或非法指令之后没有冻结紧随其后的 1 条在途指令，该指令仍可能发起访存，56 例中未触发；另有 wb_hold 冗余转发源、store 完成判定依赖仿真器时序等 NOTE 级说明）"
- `results/lab2_1/audit_report.md:96` "BLOCKER 0，MAJOR 0，MINOR 1（F-01），NOTE 7（F-02…F-08）"; `:110` PASS with notes.
- F-01 (`:87`): no freeze/flush of younger instructions at HALT/illegal; the next instruction in MEM may be a STQ that writes memory at the same negedge; not triggered by the 56 cases. The report's paraphrase is accurate.
- F-04 (`:90`) = `wb_hold` redundant forwarding source ✓; F-03 (`:89`) = store-accept depends on given `mem.v` timing ✓. **CONFIRMED**.

lab2_2 (html:154): "审计（行为模型随机参数验证）0 BLOCKER/0 MAJOR（另有 4 项流程/记录类 MINOR、6 项 NOTE）"
- Counts confirmed: `results/lab2_2/audit_report.md:185` "BLOCKER: 0, MAJOR: 0, MINOR: 4 (F1–F4), NOTE: 6 (F5–F10)". §3.3 (html:99) "没有 blocker 或 major 问题" ✓.
- §2.4 (html:71) "行为模型随机验证覆盖 2220 组合法参数与非整除掩码情形，周期精确" confirmed by `results/lab2_2/audit_report.md:106` (2220 random legal parameter combinations incl. `OUT_C 1–4, P_OC 1–5`, i.e. non-divisible masks; cycle-exact) and `:107` (120 frames + 40 aborts, matching §3.3's "120 帧…40 次复位取消").
- **MINOR**: "4 项流程/记录类 MINOR" mislabels F2. `results/lab2_2/audit_report.md:175` F2 is an RTL/portability item (`out_data_c` in `always @(*)` reads unpacked `acc[]`; for a degenerate `K_H=K_W=IN_C=1` geometry correctness depends on the tool tracking memory-word sensitivity — not exercised by C01–C10). F1 (`:174`, `architecture_params={}`), F3 (`:176`, `mapped.v/mapped.sdc/genus.log` not archived), F4 (`:177`, report not yet written + extra P_K variants not audited at that time) are the process/records items. Suggest "4 项 MINOR（3 项流程/记录类 + 1 项 RTL 健壮性提示）" (fix P2-1).

Variant audit (html:71): "变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT（见 EVIDENCE_OPTIONAL/lab2_2/audit_variants.md）"
- `results/lab2_2/audit_variants.md:27`: "PASS-with-tests: 6 (`P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5`); PASS-with-notes: 3 (`P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL`); SUSPECT: 0"; `:7` "Variants reviewed: 9 / 9 (none missing). SUSPECT: 0".
- File present in zip at `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` and byte-identical to `results/lab2_2/audit_variants.md` (sha256 compare True); zip copy carries the same counts (lines 18/27 of the packaged text). **CONFIRMED**.

## 4. §2.5 "没有只跑仿真、未做综合的配置" — CONFIRMED

- `results/lab2_1/sim_*` = 14 configs + `sim_pipe-fwd_vcs`; `results/lab2_1/dse_*` = the same 14 configs; set difference `sim − dse = {pipe-fwd_vcs}` only, `dse − sim = ∅`.
- `sim_pipe-fwd_vcs` is not a DSE configuration: it is the Synopsys VCS re-run of the baseline `pipe-fwd` RTL (`results/lab2_1/sim_pipe-fwd_vcs/README.txt`: "lab2_1 (pipe-fwd) Synopsys VCS independent cross-validation"), and `pipe-fwd` itself has `dse_pipe-fwd`. So there is no simulated-but-unsynthesized configuration.
- `configs/lab2_1` has the same 14 names; inside the zip each of the 14 `lab2_1/configs/<cfg>/` dirs has all 16 expected files (9 `rtl/*.v` + `sim_summary.json, sim_cases.csv, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt`), verified programmatically.
- lab2_2 for symmetry: 9 `sim_*` == 9 `dse_*` == 9 `configs/lab2_2/*`, each zip config has all 8 expected files.
- `results/verify/fingerprints_lab21.md:21-59`: all 14 configs `eligible=true, timing_met=true`.

## 5. §3.2 new bullet claims — CONFIRMED (one MINOR wording nit)

Checked against `lab2/lab2_2/src/conv_accel.v` (P_OC1, 217 lines), `configs/lab2_2/P_OC3_TK2/conv_accel.v` (234 lines), `configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v` (307 lines).

Storage bullet (html:91):
- `xmem [0:NUM_X-1]`, `wmem [0:NUM_W-1]`, 8-bit signed, `NUM_X = IN_H*IN_W*IN_C`, `NUM_W = OUT_C*K_H*K_W*IN_C` — `conv_accel.v:40-41,48-49`. Default 5·6·2 = **60 B**, 3·3·3·2 = **54 B** ✓.
- load write path with bounds guard (`load_addr < NUM_W` / `< NUM_X`) — `:135-143` (TK `:158-166`, OVL `:200-208`) ✓; reset/frame-change do not clear arrays — reset block `:104-117` touches no array element ✓.

FSM bullet (html:92):
- IDLE/CALC/EMIT 3-state enum (`conv_accel.v:43-45,51`) ✓; CALC accumulates P_OC lanes with one shared input read + P_OC weight reads + P_OC signed 32-bit accumulators (`:56,60-62,74-86,146-148`) ✓.
- TK variants: same 3-state FSM; flattened tap `t = ky*K_W + kx` stepped by P_K (`tbase + P_K`, `:80,175,180`); constant div/mod decode `kyj = tj / K_W; kxj = tj % K_W` (`:81-82`); out-of-range tap / oc mask to 0 (`:86,98,101,106`); P_K×P_OC signed 8×8 multiplies (`w_val[0:P_K*P_OC-1]`, `prod_c[0:P_K*P_OC-1]`, `:67-69,108`) ✓.

Output bullet (html:93):
- EMIT one handshake per cycle in oc order, `active_c = min(P_OC, OUT_C-oc_base)` (`:88-90,113-115,169-204`); `out_ready=0` freezes state/emit_p so `out_valid`/`out_data` hold (`:170`); final handshake sets `busy_r<=0, done_r<=1, state<=S_IDLE` (`:184-187`); `done_r` cleared next cycle in IDLE (`:121`) ✓.

Parameterization bullet (html:94):
- 8 functional parameters + all ports preserved; `P_OC` added with default 1 (`conv_accel.v:10-19`, P_OC1 line 19 `= 1`) ✓.
- TK variants `P_OC3_TK*` and `P_OC2_TK2` add `P_K` (TK2 lines 23-24; P_OC2_TK2 P_OC=2, P_K=2; same 234-line RTL, `results/verify/fingerprints_lab22.md` §4) ✓.
- OVL: second accumulator bank `accA/accB` (`:82-84`), `full[1:0]` (`:67`), `calc_active` (`:70`), `emit_busy` (`:76`), no state enum; CALC frozen while target bank full: `:150` `calc_bank_busy = calc_bank ? full[1] : full[0]`, `:243` `if (calc_active && !calc_bank_busy)` (counters/accumulators hold, no accumulation) ✓; group g EMIT overlaps group g+1 CALC (`:213-301`) ✓.

Dataflow/reuse bullet (html:95):
- Output-stationary: partial sums stay in the P_OC 32-bit signed accumulators through CALC and are emitted only after CALC ends (`conv_accel.v:5-8,56,157-204`) ✓.
- One shared input value `x_val_c` per cycle reused by all P_OC multiplies (`:60,74-77,85`) ✓ for P_OC-only variants.
- Weights read P_OC lanes/cycle (`:79-86`); TK P_K×P_OC lanes/cycle (TK2 `:96-110`) ✓.
- Same weight reused across adjacent spatial positions: wmem address depends only on `(oc, ky, kx, ic)` (`conv_accel.v:82`; TK2 `:99`), independent of `oy/ox`; wmem persists for the whole frame ✓.
- Default CALC/EMIT serial; OVL overlaps via two banks ✓.
- **NIT (MINOR)**: "每拍共享读一个输入值 x_val 供 P_OC 路乘法复用" is exact for the P_OC-only variants (incl. baseline), but the sentence's parenthetical only qualifies the weight reads; in TK variants there are P_K input values per cycle (`x_val[0:P_K-1]`, TK2 `:67,79-94`), each still shared across the P_OC lanes. Suggest scoping the sentence (fix P2-2).

## 6. §3.1 formulas/wording; §3.4; captions 3-2/3-3 — CONFIRMED (optional NIT on 3-3)

§3.1 (html:86–87):
- Cross-correlation (kernel not flipped): formula matches `lab2/lab2_2/README.md:27-30` and RTL `conv_accel.v:67-85` (index `X[oy*STRIDE+ky-PAD][ox*STRIDE+kx-PAD][ic] * W[oc][ky][kx][ic]`, out-of-range input = 0) ✓.
- `OUT_H=(IN_H+2·PAD−K_H)/STRIDE+1`, `OUT_W` likewise with integer floor: README `:24-25` ("整数除法（向下取整）"), RTL `:38-39` ✓.
- 8-bit signed inputs, exact signed 32-bit result, no bias/truncation/saturation: README §1 (line 11: "精确的有符号 32 位乘加结果，不做偏置、激活、截断或饱和") ✓ (report omits "激活", accurate subset).
- 5 public geometries incl. non-square kernels, STRIDE=2, PAD 0/1, IN_C 1/2/3/8: README §3 table lines 73-84 (C01 2×3×1 1×2; C02 2×2×8 2×2; C04 4×6×3 2×3 stride 2 pad 1; C05 3×4×2 2×2; C08–C10 default) ✓.
- Timing rules (reset cancels frame and clears busy/out_valid/done, storage intact; load only when idle and start=0; busy ignores start/load_we; out_valid independent of out_ready and held with out_data; order [oy][ox][oc] oc fastest, OUT_H·OUT_W·OUT_C beats; last handshake busy↓/done 1 cycle/out_valid↓ then done 0; frame reuse without reset, inputs/weights retained; accumulators cleared before each group's accumulation): README §2 rules 1–5 (`README.md:55-65`) and RTL `:104-117,120-143,169-204` ✓. Note: accumulators are zeroed at frame start and at each group's EMIT end (baseline `:132-133,173-174`), and OVL loads the first partial sum directly (`:246-255`); both satisfy "每个输出组开始累加前把累加器清零".

§3.4 (html:102–106):
- C01–C10 pass list matches README §3 table (C04 busy-ignore write/start, C05 mid-stall reset, C03/C06/C07 backpressure, C06 residual clear, C07 sparse corners, C08 cancellation) and cleanroom logs (`results/verify/cleanroom22_final/README.txt:56-80`) ✓.
- "P_OC=1 基线三帧平均 1710 周期（C09 帧 1 / C10 帧 1 / C10 帧 2 均为 1710）" ✓ (`cleanroom22_final/README.txt:49-52`; `results/verify/fingerprints_lab22.md` §5).
- "下面两张是 lab2_1 的波形回放（05-loop 的分支冲刷与 12-copy 的访存停顿），对应 §2.2 里的机制说明": acceptable — figures are rendered from the recorded VCDs and regenerate byte-identically (`results/verify/v3_wavecheck.md:195-200`); the sentence is a placement explanation only. No fix required (optional: "波形回放（由仿真 VCD 重绘）").

Captions (html:103, 105, 106) vs `results/verify/v3_wavecheck.md` and raw VCD facts:
- 图 3-1 (unchanged): all 8 caption claims PASS (`v3_wavecheck.md:58-66`, `:194-196`, `:250`).
- 图 3-2 revised wording "下一拍 IF/ID 清零、ID/EX 有效位清零（气泡，蓝底）": VCD — for all 254 redirects at cycle c, c+1 has `if_id_valid_inst=0` and `id_ex_valid_inst=0` (`v3_wavecheck.md:111-113`); RTL — on `redirect` the whole IF/ID register is cleared (`if_id_NPC_reg/if_id_IR_reg/if_id_valid_reg <= 0`, `results/lab2_1/rtl_pipe-fwd/pipeline.v:381-385`) while ID/EX clears only valid + control bits (`id_ex_valid_reg <= 0; rd_mem/wr_mem/dest_we/cond_branch/uncond_branch/halt/illegal <= 0`, `:414-423`), not IR/NPC/data. So the revised wording ("IF/ID 清零" vs "ID/EX 有效位清零") is accurate and more precise than the earlier "同时清零". Other claims (bgt every 4 cycles, 10 redirects 23…59, PC 0x10→0x4 refill, 2-cycle EX penalty) PASS (`v3_wavecheck.md:111-114`).
- 图 3-3 revised wording: STORE 0xa→0x1008 at cycle 50 with `mem_stall_w=1` waiting for store acceptance (`v3_wavecheck.md:150`); LOAD 0x1008 at cycle 51 (`:152`); `mem2proc_response=2` / S_WAIT tag=2 at cycle 52 (`:154` table c=52); `mem_stall_w=1` + IF/ID/EX frozen + MEM/WB bubble at cycles 52–55 (`:153`); `mem2proc_tag=2` returns 0xa, stall released and commit wr_en=1 data 0xa r3 at cycle 56 (`:155`); cycle 50 tag 1/0x555 = background I-cache fill of PC 0x28 (`:156`). All PASS.
- **NIT (optional, not an error)**: `mem_stall_w` is also 1 in cycle 51 (raw high interval is [50.0,50.7] and [51.0,55.7], sampled high at 50–55, `v3_wavecheck.md:175`; wavecheck N1 at `:236`). The revised caption states `mem_stall_w=1` for cycle 50 and cycles 52–55; it never claims 51 is low, so it is not contradicted, just silent on cycle 51. Optional refinement in fix P3-2.

## 7. §4.1 package contents — CONFIRMED

All checked against `submission/Lab2_Report_team12.zip` (root `Lab2_Report_team12/`):
- `lab2_1/rtl/`: exactly `pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v` (each sha256 == `results/lab2_1/rtl_pipe-fwd/*`, the audited baseline), `dse_rtl.f` (sha256 == `lab2/lab2_1/dse/rtl.f` `2342b07e…`, original), `GIVEN_SUPPORT_NOTES.txt` (lists SHA-256 match of workspace copies of `regfile.v/icache.v/cachemem.v/sys_defs.vh` and `dse/rtl.f` against originals; states support files are not duplicated at `lab2_1/rtl/` top level) ✓. Note the report wording "给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改（哈希校验记录于 GIVEN_SUPPORT_NOTES.txt）" is consistent with that file.
- `lab2_1/configs/<cfg>/` (14 cfgs: iter-mul1/2/4/8/16/32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd, pipe-nofwd, pipe-nohaz, serial): each has 16 entries = `rtl/` 9 `.v` + `sim_summary.json, sim_cases.csv, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt` — exactly the §4.1 list.
- `lab2_2/rtl/`: `conv_accel.v` (sha256 `760e008e…` == `results/lab2_2/rtl_P_OC1/conv_accel.v`, P_OC=1 final), `run_conv.f` (== `lab2/lab2_2/run/conv.f` `85bc6f87…`, original), `dse_rtl.f` (== `lab2/lab2_2/dse/rtl.f` `a9f24860…`, original) ✓.
- `lab2_2/configs/<cfg>/` (9 cfgs): each has 8 entries = `conv_accel.v, sim.log, frame_cycles.txt, dse_summary.json, dse_summary.csv, run_manifest.json, area.rpt, timing.rpt` ✓.
- `EVIDENCE_OPTIONAL/` (88 entries): `lab2_1/{audit_report.md, audit_variants.md, cleanroom_repro/{README.txt,cases.csv,summary.json}, difftest/*, difftest2/{difftest2_summary.json,difftest2_summary.md}, sim_pipe-fwd_vcs/{README.txt,cases.csv,summary.json}}`; `lab2_2/{audit_report.md, audit_variants.md, cleanroom_repro/{README.txt,sim.log}, vcs_check/{README.txt,sim.log,sim_C03_waves.log}}`; `waveforms/{README.txt,lab21_04-branch.vcd,lab21_05-loop.vcd,lab21_12-copy.vcd,lab22_C03.vcd}`; `report_assets/*.png` (6). Covers "审计报告、VCS 交叉验证日志、随机差分测试摘要、波形 VCD 与波形图、洁净室复现记录（lab2_1 与 lab2_2 各自一套）" ✓.
  - Provenance note (not a defect): the packaged cleanroom records are the earlier runs (`results/lab2_1/cleanroom_repro`, `results/lab2_2/cleanroom_repro`, node scratch `~/var_clean21` / `~/var_clean22`), not the later independent re-runs in `results/verify/cleanroom21_final` / `cleanroom22_final`. Both sets agree (56/56 + byte-identical cases.csv + rtl_fingerprint 06bee114…; 10/10 + 1710 frames) and each is a valid cleanroom record.
- Root: `README.txt` present (describes contents and key results), plus `Lab2_Report_team12.pdf, MANIFEST.txt, manifest.json` (4 files).
- `MANIFEST.txt` line 49 "PENDING - expected items not yet present (0)"; `manifest.json` `pending: []`, `totals: {payload_files: 397, payload_bytes: 9976984, pending_items: 0}`; all 397 payload files verified for size and SHA-256 inside the zip (0 mismatches) ✓.

Extra finding (outside §4.1, in §2.4, html:68): "逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv，分析摘要见 EVIDENCE_OPTIONAL/lab2_1/" — the first path exists in the zip; the second pointer is weak: `EVIDENCE_OPTIONAL/lab2_1/` contains `audit_report.md, audit_variants.md, cleanroom_repro/, difftest/, difftest2/, sim_pipe-fwd_vcs/` but **no** per-case CPI analysis summary; `report/notes/lab21_case_cpi_analysis.md` (28 101 B) is not packaged in the zip. MINOR (dangling pointer, already noted in `results/verify/v3_prose.md:344`, still in the final HTML).

## 8. §4.2 commands literal check — CONFIRMED

- Lab2_1 layout: `lab2/lab2_1/run/run_tests.py:247` sets `out = ROOT / 'build' / 'sim' / args.simulator / (args.name+'_'+stamp+'_'+uuid.uuid4().hex[:8])`, creates it (`:248`), and `:288` prints `Summary: <out>/summary.json` via `save_summary(out, summary)`. So after `make xrun` (Makefile `:31-32` → `run_tests.py --simulator xrun`), `build/sim/xrun/<name>_<stamp>_<hex>/summary.json` exists and `RUN=$(ls -t build/sim/xrun | head -1)` returns that directory name. ✓
- `make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'`: Makefile `:34-35` expands to `dse/dse.py run --sim-summary "build/sim/xrun/$RUN/summary.json" --name pipe-fwd`; CLI accepts `run --name` and `--sim-summary` (`lab2/lab2_1/dse/dse.py:307-309`). The note "lab2_1 的综合入口会用 --sim-summary 校验 rtl_fingerprint 与仿真 summary 一致" is literal: `dse.py:125-126` raises if `result['rtl_fingerprint'] != design['rtl_fingerprint']` ("RTL changed since the supplied simulation; rerun all 56 tests"). ✓
- `make xrun` expected output lines: `run_tests.py` prints `ALL TEST CASES PASSED (56/56)` and the next line `Mean CPI (56 equally weighted cases): {:.9f}` → `3.160133088` ✓ (verified in `results/verify/cleanroom21_final/README.txt:35-36`).
- Lab2_2: `make xrun` = Makefile `:49-59` (`mkdir -p build/xrun; rm -f build/xrun/sim.log; xrun … -l build/xrun/sim.log`), so `+case=` overwrites `build/xrun/sim.log` as the note says ✓. `make dse DSE_ARGS='--name P_OC1'` = Makefile `:12-13` → `dse/dse.py run --name P_OC1`, CLI at `lab2/lab2_2/dse/dse.py:266-267` ✓.
- Paths: "提交包 lab2_1/configs/<cfg>/rtl/" exists (9 `.v` in every one of the 14 configs) ✓; "lab2_2/configs/<cfg>/conv_accel.v" exists (all 9 configs) ✓.
- iter-mul comment "只需改 ex_stage.v 的 MUL_BITS 默认值与 pipeline.v 的实例化覆盖并保持同步": confirmed — `configs/lab2_1/iter-mul1/ex_stage.v:5` `parameter integer MUL_BITS = 1` and `configs/lab2_1/iter-mul1/pipeline.v:300` `ex_stage #(.MUL_BITS(1)) ex_stage_0` (same pattern in iter-mul8: `= 8` and `#(.MUL_BITS(8))`); `MUL_CYCLES = 64 / MUL_BITS` (`ex_stage.v:74`).
- Environment lines match all evidence READMEs: `ssh -p 11136 s2400012891@10.129.70.17`, `source /etc/profile.d/eda.sh`, `~/ai-design-2026/lab2/lab2_1`, `~/ai-design-2026/lab2/lab2_2` (`results/verify/cleanroom21_final/README.txt:9,12,28`, `cleanroom22_final/README.txt:4,13,25`, node paths in `results/lab2_2/dse_P_OC1/summary.json`).
- Note sentence "lab2_1 每次运行写入独立的 build/sim/<sim>/<run>/ 目录；lab2_2 单例调试（+case=）会覆盖 build/xrun/sim.log" ✓ (and matches README §3 of lab2_2: "单例调试也会覆盖上次全量日志").

## 9. §4.3 bullets — MINOR (golden_result scope); rest CONFIRMED

- 330 groups: CONFIRMED (see item 2).
- "给定文件哈希：lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、112 个 test_progs 和 280 个 golden_result 文件，以及 lab2_2 的 14 个给定文件，在工作区与节点均与原始包 SHA-256 一致。"
  - "22 个非文档给定文件": `results/verify/given_files_integrity.md:39-45` counts 25 "other given" lab2_1 files = `sys_defs.vh, Makefile, README.md, DSE_AREA.md, run_tests.sh, .gitignore`, 3 support `.v`, 2 testbench, 2 run, 6 dse, 6 tools; excluding the 3 documents (`README.md, DSE_AREA.md, .gitignore`) leaves **22** ✓.
  - 112 test_progs ✓ (`given_files_integrity.md:19-20,48`; workspace `lab2/lab2_1/test_progs` has 112 files).
  - lab2_2 14 given files ✓ (`given_files_integrity.md:22,62-64`).
  - **MINOR — inaccurate for golden_result**: the workspace `lab2/lab2_1/` does **not** contain `golden_result/` (directory listing has no such dir; `.gitignore` line "lab2/lab2_1/golden_result/"; `given_files_integrity.md:18` "golden_result intentionally absent: 0 present, 280 in orig, allowed"; `:130` "workspace: 137/137 and 14/14, golden_result absent by design"; also `results/lab2_1/audit_report.md` F-07). The 280 golden_result files were verified **node vs original only** (`given_files_integrity.md:19` 280/280, `:21,71` spot-check). So "在工作区与节点均与原始包 SHA-256 一致" overstates the workspace part for golden_result.
- "版本管理：本地 git 仓库 + GitHub 远端（ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2），关键里程碑提交记录可回滚。" ✓ `.git/config` remote `origin` URL = `git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`.

## 10. §1 "关键节点都有提交记录" & GitHub remote — CONFIRMED

- `.git/config`: `[remote "origin"] url = git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`, `[branch "main"] remote = origin, merge = refs/heads/main`. Matches the repo name in html:156.
- `.git/HEAD` → `ref: refs/heads/main`; `.git/refs/heads/main` == `.git/refs/remotes/origin/main` == `64e7afc51682b69376af40bbea8529551e62a1e9` (last push covers the current `main`).
- `.git/logs/HEAD` shows 5 commits: initial import (excluding golden_result) → LF enforcement → `feat(lab2_1): 5-stage Alpha-subset CPU RTL passes 56/56 tests (mean CPI 3.160)` → `feat(lab2): DSE variants, verification evidence (VCS/cleanroom/audit/difftest), waveforms, report generator` → `feat(lab2): final DSE results (14 CPU + 9 conv configs), team12 report PDF and submission package; verification evidence`. "关键节点都有提交记录" is supported.
- Per instructions, the wave-4 files written after the last commit (report html/PDF and zip at 22:00, `results/verify/v4_*.md`, etc.) are expected to be committed/pushed after this audit and are **not** flagged. After that commit, the statement stays true. Note `.gitignore` excludes `lab2/lab2_1/golden_result/` and `build/`, consistent with item 9's fix.

---

## 11. Prioritized fix list (exact Chinese wording)

P1 (must fix — factual scope errors, 2 items):

1. **§4.3 golden_result claim (html:155, item 9).**
   - Current: `给定文件哈希：lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、112 个 test_progs 和 280 个 golden_result 文件，以及 lab2_2 的 14 个给定文件，在工作区与节点均与原始包 SHA-256 一致。`
   - Replace with: `给定文件哈希：lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、112 个 test_progs 以及 lab2_2 的 14 个给定文件，在工作区与节点均与原始包 SHA-256 一致；lab2_1 的 280 个 golden_result 文件体积较大，未纳入工作区与 git（.gitignore 显式排除），在节点与本地原始包逐一比对同样 280/280 一致。`

2. **§1 cleanroom `rtl_fingerprint` parenthetical (html:39, item 1).**
   - Current: `面积没有在洁净室里重新综合，来自同一份 RTL 快照（rtl_fingerprint 校验一致）的提交综合结果。`
   - Replace with: `面积没有在洁净室里重新综合，来自同一份 RTL 快照的提交综合结果（lab2_1 的 rtl_fingerprint 在仿真、综合与洁净室复现的 summary 之间一致；lab2_2 的 conv_accel.v 在洁净室、提交 RTL 与综合 run_manifest 记录中的 SHA-256 一致）。`

P2 (should fix — misleading labels, 2 items):

3. **§4.3 lab2_2 MINOR label (html:154, item 3).**
   - Current: `（另有 4 项流程/记录类 MINOR、6 项 NOTE）`
   - Replace with: `（另有 4 项 MINOR：3 项流程/记录类，外加 1 项退化 1×1×1 几何下 out_data_c 组合敏感表的 RTL 健壮性提示；另有 6 项 NOTE）`
   - (Or shorter: `（另有 4 项 MINOR（3 项流程/记录类 + 1 项 RTL 健壮性提示）、6 项 NOTE）`.)

4. **§3.2 x_val sharing scope (html:95, item 5).**
   - Current: `每拍共享读一个输入值 x_val 供 P_OC 路乘法复用，权重每拍读 P_OC 路（TK 变体为 P_K×P_OC 路），同一权重在相邻空间位置间重复使用`
   - Replace with: `P_OC 并行配置每拍共享读一个输入值 x_val 供 P_OC 路乘法复用，权重每拍读 P_OC 路；TK 变体每拍读 P_K 个输入值、P_K×P_OC 路权重（每个输入值仍供 P_OC 路复用）；同一权重在相邻空间位置间重复使用`

P3 (optional polish, 2 items):

5. **§2.4 dangling pointer (html:68, extra).**
   - Current: `逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv，分析摘要见 EVIDENCE_OPTIONAL/lab2_1/`
   - Either add `report/notes/lab21_case_cpi_analysis.md` into `EVIDENCE_OPTIONAL/lab2_1/` (and re-run `report/package_submission.py`), or reword: `逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv，审计摘要见 EVIDENCE_OPTIONAL/lab2_1/audit_report.md`

6. **图 3-3 caption cycle-51 silence (html:106, item 6, NIT).**
   - Optional: `cycle 50 STORE 0xa→0x1008（mem_stall_w=1 等待 store 被接受）；cycle 51 BUS_LOAD 0x1008（mem_stall_w=1 等待 tag 2）；cycle 52 mem2proc_response=2 接受并记录 tag，cycles 52–55 mem_stall_w=1 冻结 IF/ID/EX 并给 MEM/WB 插气泡；…` (all other caption text unchanged; current text is already true as written).

No fix needed for items 2, 4, 7, 8, 10.
