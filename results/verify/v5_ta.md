# Wave-5 FINAL strict-grader pass (v5) — Lab 2 submission, Team 12

Auditor role: strict, skeptical TA reading the package as a grader would. Scope: the three artifacts named
in the task, exactly as they stood on disk at audit start. Read-only on the workspace; the only file written
is this one (`results/verify/v5_ta.md`). No git command was run (`.git/HEAD`, `refs/`, `logs/HEAD` were read
as plain files only). Scratch work was done in `%TEMP%\w5\` only.

## 0. Artifacts under audit (hashes re-measured at audit start) and a concurrency warning

| Item | Measured at audit start | Expected | Status |
|---|---|---|---|
| `submission/Lab2_Report_team12.zip` | 4,147,553 B, 399 entries, sha256 `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52` | same | match |
| `report/Lab2_Report_team12.pdf` | 1,967,218 B, 12 pages, sha256 `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` | same | match; byte-identical to `Lab2_Report_team12/Lab2_Report_team12.pdf` inside the zip |
| `report/lab2_report.html` | sha256 `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f` | same | match |
| Zip integrity | `testzip()=None`, 0 dir entries, 0 duplicates, 0 dotfiles / `__pycache__` / `build/` / PDK / sim dirs / `.git`; single top folder `Lab2_Report_team12/` | — | clean |
| Manifest (snapshot A) | 397 payload files; **397/397** size+SHA-256 match in `manifest.json` (`pending=[]`, `pending_items=0`, payload_bytes 9,969,749) and in `MANIFEST.txt` (397 hash lines); 0 unlisted / 0 listed-but-absent | — | OK |

**Concurrency warning (important for the caller):** the workspace is live and was rebuilt twice while this
audit ran. All findings below refer to **snapshot A** (the hashes above) unless stated; snapshots B/C were
also frozen and diffed:

| Snapshot | Time (+0800) | Zip sha256 / B | PDF sha256 / B | HTML sha256 |
|---|---|---|---|---|
| **A (audited; task hashes)** | 22:15:38–51 | `1cca8bff…` / 4,147,553 | `777d9b17…` / 1,967,218 | `d0405101…` / 42,772 |
| B | 22:24:24–28 | `b20ae1a8…` / 4,147,943 | `8d2e365c…` / 1,967,591 | `8c4d4ad1…` / 43,082 |
| C (on disk at 22:31) | 22:29:26–29 | `6ef02669…` / 4,132,673 | `0ccd5c85…` / 1,952,756 | `a4e04f6b…` / 43,023 |

All three have 399 zip entries, 397/397 manifest matches, `pending=[]`, 12 PDF pages with footers
`第 X 页 / 共 12 页`, and staged `submission/Lab2_Report_team12/` byte-identical to the zip. What changed:
- **A → B**: 6 zip files changed (`Lab2_Report_team12.pdf`, manifests, `GIVEN_SUPPORT_NOTES.txt` timestamp,
  `EVIDENCE_OPTIONAL/waveforms/README.txt` — now lists `lab22_C03.vcd` 736,564 B and fixes `vcd_plot_lab21.py`
  34,804 B / `wave_lab21_mem.png` 2400×1812; `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/README.txt` — now notes
  "3 testbench *W lines remain"). PDF text: 3 prose hunks — §2.3 difftest2 path split, §2.4 "pipe-nohaz 省的是
  load-use 气泡" (was "访存停顿"), §3.5 P_K timing sentence broadened (+0.005 ns P_OC2_TK2, no-power caveat).
- **B → C**: only the PDF (and manifest timestamps) changed. Fixes: removed dangling "表 2.3 中记作 fn2" and
  renamed `fn2` → "低位功能码"; fixed the p3 char-stretched justified line; fixed the p10 formula-line gaps;
  tightened punctuation spacing; fixed the backpressure sentence to "多数帧…更长，C07 帧 2 无停顿、等于模型值"
  (verified true: C07 f2 = 1710/1170/630/690/390/303/270/210/150 = model on all 9 configs); removed the
  `# （iter-mul* 还需同步…）` hint line from the §4.2 block.

## 1. Verdict

**PASS / SHIP — 0 BLOCKER, 0 MAJOR, 6 MINOR (all documentation/polish, none affects data, RTL or
reproducibility), ~16 NOTE.**

Every number I recomputed from the zip reproduces the report exactly: all 14 lab2_1 rows, all 9 lab2_2 rows,
the 7+8 Pareto stars, the cycle model, baseline case statistics, area deltas, VCD-derived figure captions, the
330 differential comparisons and the 397 manifest hashes. The §4.2 command block reproduces literally on the
zip + original-package layout (no wrapped line; verified independently by `results/verify/v5_repro_zip.md`,
a fresh node run from the zip alone). What a harsh grader can still quote in snapshot A is listed in §3;
three of those items are already fixed in the later rebuilds B/C, four are not (see the disposition column).

## 2. Answers to the six focus questions

### 2.1 §4.2 / README quick-start / code-block wrapping → executable, no wrap; only the `ssh` line is a fault

- **No wrapped line in the PDF code block (A, B, C).** Extracted text of p.11 gives one rendered line per
  source line (17 lines in A/B, 16 in C); the widest Consolas line ends at x = 503.1 pt inside a box ending
  at 555.7 pt (page width 595 pt). Copy-paste yields intact commands:
  `make xrun`, `RUN=$(ls -t build/sim/xrun | head -1)`,
  `make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'`,
  `make dse DSE_ARGS='--name P_OC1'`. v4 M6 (wrapped comment lines) is fixed.
- **§4.2 commands match the tools.** `lab2_1/Makefile` `xrun` → `run/run_tests.py --simulator xrun`, which
  creates `build/sim/xrun/<name>_<UTCstamp>_<hex>/summary.json` (nothing else in `build/sim/xrun/`);
  `make dse SIM_SUMMARY=… DSE_ARGS='--name pipe-fwd'` → `dse/dse.py run --sim-summary … --name pipe-fwd`
  (argparse accepts both). Console strings match: `ALL TEST CASES PASSED (56/56)`,
  `Mean CPI (56 equally weighted cases): 3.160133088` (`%.9f`), `Summary: <path>`.
  `lab2_2 make xrun` greps `ALL TEST CASES PASSED (10/10)`; `make dse DSE_ARGS='--name P_OC1'` →
  `dse/dse.py run --name P_OC1`. The amber note (`--sim-summary` fingerprint check, `+case=` overwrites
  `build/xrun/sim.log`, ~8 GB / 2 CPU) matches the Makefiles and `dse.py`.
- **Paths vs zip layout.** README quick-start's overlay instructions match the zip
  (`lab2_1/rtl/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v` → `…/lab2_1/verilog/`, keeping
  `regfile.v/icache.v/cachemem.v`; `lab2_2/rtl/conv_accel.v` → `…/lab2_2/src/`) and the node paths
  (`~/ai-design-2026/lab2/lab2_1|lab2_2`) are the course-README convention and the archived `run_directory`
  paths. Per-config overlay (`configs/<cfg>/rtl/` 9 `.v`, or `configs/<cfg>/conv_accel.v`) also works because
  all 14 config `rtl/` dirs contain all 9 files (support modules hash-identical to the originals; pipe-nofwd's
  8 filler files are from baseline and disclosed in `manifest.json.notes` and `MANIFEST.txt`).
- **Fault (A, B, C — unfixed):** the first command in §4.2 is still the team's private node
  `ssh -p 11136 s2400012891@10.129.70.17` (also in HTML). A grader cannot run line 1, the block never says
  "use your own node / adjust the path", and the team's node user/IP/port is printed in the submitted PDF.
  Root `README.txt` does **not** contain the ssh line and is portable. See M1.
- **README quick-start synthesis:** no longer omits `SIM_SUMMARY` — it says "see the PDF report section 4.2
  for the exact make dse invocation (lab2_1 needs SIM_SUMMARY=<run>/summary.json; lab2_2 uses make dse
  DSE_ARGS='--name <cfg>')". It does not print the literal command (a grader must open §4.2), but the
  information is correct. Without `SIM_SUMMARY` lab2_1 dse would record `mean_cpi: null`, `eligible: false`,
  `eligibility_reasons: ["full_56_case_result_not_attached"]`, as the README warns.

### 2.2 Root README.txt claims vs zip → accurate except one wording nit

Verified true against the zip: 12-page PDF; 6 student modules + `dse_rtl.f` (sha `2342b07e…` = original
`dse/rtl.f`) + `GIVEN_SUPPORT_NOTES.txt` (generated hash notes, 5 hashes match originals); 14 lab2_1 configs
(each `rtl/` 9 `.v` + `sim_summary.json`, `sim_cases.csv`, `dse_summary.json/.csv`, `run_manifest.json`,
`area.rpt`, `timing.rpt` = 17 files); 9 lab2_2 configs (each `conv_accel.v`, `sim.log`, `frame_cycles.txt`,
`dse_summary.json/.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` = 8 files); lab2_2 `rtl/` 3 files
(`run_conv.f` = original `run/conv.f`, `dse_rtl.f` = original `dse/rtl.f`); key results (3.160133088 /
pipe-combo 2.824732 / 148,249.8 µm² / iter-mul1 141,910.8 µm² / 7-point Pareto; 1710/1710/1710 /
P_OC3_TK9 150 / P_OC3_TK2_OVL 303 / 33,151.4 µm² / 8-point Pareto); "PENDING count: 0"; `dse_rtl.f`
"unchanged given file" and `GIVEN_SUPPORT_NOTES.txt` "generated" (v4 M8 fixed).
Nit (still present, A/B/C): "waveforms (VCD + PNG)" — `EVIDENCE_OPTIONAL/waveforms/` holds VCDs + README
only; the PNGs live in `EVIDENCE_OPTIONAL/report_assets/` (mentioned separately in the same sentence).
Also "Other DSE configs: overlay the config's rtl files" is loose for lab2_2 (the config file is
`conv_accel.v`, no `rtl/` subfolder). See N5/N6.

### 2.3 Zip completeness, manifests, evidence reliability

- **Layout/naming:** single top folder `Lab2_Report_team12/`, 399 files, PDF named `Lab2_Report_team12.pdf`,
  team12 naming consistent in manifest/README/PDF metadata (`title Lab 2 实验报告（第 12 组）`,
  `author 第 12 组 (Team 12)`, `creator report/build_report.py`).
- **Manifests:** `manifest.json` (397 files, `pending=[]`, `team: team12`) and `MANIFEST.txt` (397 lines
  `<size> <sha256> <path> <- source`) both recompute 397/397 in A, B and C; the two manifest files exclude
  themselves as documented. `MANIFEST.txt:10` still carries the "(PENDING.txt placeholder if not yet
  produced)" boilerplate while line 49 says `PENDING … (0)` — harmless cosmetic (N9).
- **RTL hashes:** `lab2_1/rtl/*.v` (6) == `configs/pipe-fwd/rtl/*.v` == workspace `lab2/lab2_1/verilog/` ==
  audit snapshot hashes (`03b0386f…`, `f09f6072…`, `5e413519…`, `15e55cf0…`, `a56914a1…`, `bf6e0a08…`);
  `lab2_2/rtl/conv_accel.v` sha `760e008e…` == `configs/P_OC1/conv_accel.v` == cleanroom log == every lab2_2
  `run_manifest.json` input hash. In all 14 lab2_1 configs `run_manifest.input_files` match the packaged
  `rtl/` (0 mismatches) and the 3 support modules hash-equal the originals in all 14; all 9 lab2_2
  `run_manifest` `conv_accel.v` hashes match the packaged snapshots and the testbench hash `1d3a1c72…` =
  original.
- **Audit addenda present and consistent:** `lab2_1/audit_report.md` addendum resolves F-07 (workspace
  `lab2/lab2_1/verilog/pipeline.v` = `03b0386f…` restored, cleanroom/VCS ran on that baseline; verified);
  `lab2_2/audit_report.md` has a blockquote pointer at L151 before every stale line and an addendum at the
  end superseding F4/DSE-table pending text; both `audit_variants.md` carry "Post-audit addendum
  (2026-12-16…)" (lab2_1: 14 configs synthesized, `pipe-combo` noted as reviewed separately, N-08/N-10
  resolved; lab2_2: V3/V4 resolved with per-config slack/area, V1 restated as a known stale comment, V2
  untested corner kept). Zip copies = workspace `results/` copies byte-for-byte.
- **difftest1/2 and variant audits agree with the report:** difftest1 3 variants × 20 programs = 60 matched,
  0 mismatched; difftest2 JSON `variants_compared` = 9 (`earlyld, bid, nohaz, alusub, combo, mul16, mul32,
  mul4, mul2`), 30 programs, every `variant_totals[*] = {programs_run 30, matched 30, mismatched 0}` = 270
  comparisons → 330 total, "0 失配" ✓. `audit_variants.md` (lab2_2): "PASS-with-tests: 6 (P_OC1, P_OC2,
  P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5); PASS-with-notes: 3 (P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL);
  SUSPECT: 0"; cycle numbers 1710/1170/630/390/270/210/150/690/303 match the zip logs.
- **lab2_2 audit body pending lines:** all stale "pending / not yet run / only frame_cycles" lines (F4, DSE
  table, verdict paragraph) sit after the L151 pointer and are named in the addendum ("supersede the
  'pending / not yet available' notes in F4 and the DSE table"). Acceptable. Residual: the addendum lists
  only F1/F3/F5–F10 as remaining (F4 closed, F2 exercised), while the body still summarises "MINOR: 4
  (F1–F4)" — see M5.
- **RTL comment typo (TK9 / P_OC2_TK2 "default 2*3 = 6 multipliers"):** still in
  `lab2_2/configs/P_OC3_TK9/conv_accel.v:10` and `P_OC2_TK2/conv_accel.v:10` (actual defaults 3×9=27 and
  2×2=4; TK2/TK3/TK5 have correct "2*3/3*3/5*3" comments). It is **not quoted in the report** — table 3.5
  correctly says 27 and 4 — and it **is documented** in the packaged `EVIDENCE_OPTIONAL/lab2_2/
  audit_variants.md` (V1 MINOR + addendum: "V1 … remains in the frozen RTL snapshots … The actual defaults
  (P_OC3_TK9: 3x9=27; P_OC2_TK2: 2x2=4) are correctly described in the report"). Severity: **NOTE only**
  (documented, behaviour 0 impact); do **not** hand-edit the snapshots (their sha256 is in
  `dse_summary.json`/`run_manifest.json`). Optional: one line in `README.txt` would make it discoverable.

### 2.4 Self-contradiction checks → none material in snapshot A

| Check | Result |
|---|---|
| §1 cleanroom vs §4.3 | Consistent. lab2_1 cleanroom `summary.json` mean CPI 3.160133088038037, rtl_fp `06bee114…`, cases.csv byte-identical to `pipe-fwd/sim_cases.csv`; lab2_2 cleanroom log 10/10 with C09 f1/C10 f1/C10 f2 = 1710/1710/1710. §1's "面积未在洁净室重新综合…同一份 RTL 快照" is supported by the identical fingerprints / `760e008e…` hashes. |
| §3.2 dataflow / parameterisation vs configs | Consistent. xmem 5·6·2 = 60 B, wmem 3·3·3·2 = 54 B; P_OC1 RTL has params `IN_H…PAD, P_OC=1` and `active_c = min(P_OC, OUT_C-oc_base)`; `P_OC3_TK*`/`P_OC2_TK2` add `parameter integer P_K` with flattened `tj = tbase + j`, `kyj = tj / K_W`, `kxj = tj % K_W`, masking `tj < NTAPS && oc_i < OUT_C`; OVL has `full[1:0]`, `calc_active`, `emit_busy` and no state enum; P_OC1/P_OC2/P_OC3 differ only at line 19. Path `lab2_2/configs/P_OC3_TK*` exists (v4 M12 fixed). |
| §3.5 cycle model vs backpressure | Model (out_ready=1): 1710 / 1170 / 630 / 390 / 270 / 210 / 150 / 690 / 303 — all equal the measured C09 f1/C10 f1/C10 f2. Backpressure frames: C03 f1/f2, C06 f1/f2, C07 f1 = 1973 / 1324 / 666 / 703 / 415 / 336 / 264 / 171 (8 configs) > model; **C07 f2 = model on all 9 configs** (e.g. P_OC1 1710); OVL C03/C06/C07 = 303. Snapshot A's sentence "C03/C06/C07 在其余 8 个配置上会因停顿而比模型值更长" is therefore slightly imprecise for C07 f2 — fixed in C. |
| Captions vs VCDs | 图 3-1 (C03 VCD, VCS, `$timescale 1ps`): frame 1 from 1,195 ns to 20,925 ns = 1973 cycles; beat `0x34E=846` held cycles 1948–1950, accepted edge 1951; `0x3AC=940` held 1970–1972, accepted edge 1973; busy 1→0, done high exactly 1 cycle (1974); window 1945–2004. 图 3-2 (05-loop): redirect = 1 at 23,27,…,59 with `ex_take_branch_w=1`, target `0x4`, PC 0x10→0x4 next cycle, IF/ID and ID/EX valid 0 in 24,28,…,60, stalls 0. 图 3-3 (12-copy): cyc 50 STORE 0xa→0x1008 (`mem_stall_w=1`), cyc 51 LOAD 0x1008 (resp 1 = store accepted), cyc 52 resp=2 → S_WAIT tag=2, stall cyc 51–55, IF/ID+EX/MEM held, MEM/WB bubble 52–55, cyc 56 tag=2 data 0xa, commit wr_en idx 3 data 0xa, cyc 50 tag 1/0x555 = I-cache fill. All match. |
| §2.5 dominance sentence vs table | Stars = {pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1} (7). pipe-combo (148,249.8, 2.824732) dominates pipe-earlyld, pipe-bid, pipe-nohaz (and fwd/mul32/nofwd); pipe-alusub (147,743.9, 3.160133) is not dominated; serial (145,943.8, 4.996970) is dominated by iter-mul8. Table stars match exactly. |
| Definitions vs tables | mean CPI = arithmetic mean of 56 case CPIs (matches `cpi_metric` in summary.json; values e.g. 2.824732, 3.160133, 7.817825 recomputed as fsum/56); avg cycles = (C09 f1 + C10 f1 + C10 f2)/3 (matches `frame_cycles.txt`); area = top-level Cell Area of `area.rpt` (equals `cell_area_um2` in `dse_summary.json`, cells equal `cell_count`); Pareto = not dominated in (area, CPI/cycles); all timing.rpt `Path 1: MET (… ps)` slacks equal `worst_slack_ns`. |

### 2.5 Claims verification (all recomputed from the zip + original package)

| Claim | Result |
|---|---|
| "22 个非文档给定文件 … 112 test_progs … 14 given files 均一致" | 112 and 14 correct; **"22" is off by one** on any natural reading. Original lab2_1 has 423 files = 6 student + 417 given (280 `golden_result` + 112 `test_progs` + 25 other). The 25 other = 2 docs (`README.md`, `DSE_AREA.md`) + 23 files (`.gitignore`, `Makefile`, `run_tests.sh`, `sys_defs.vh`, 3 support `.v`, 2 testbench, 2 run, 6 dse, 6 tools). 22 only arises if `.gitignore` is counted as a "doc", which contradicts the lab2_2 basis ("14 个给定文件" **includes** `.gitignore`, `README.md`, `DSE_AREA.md`). See M3. |
| New golden_result sentence: "280 个 golden_result … 未纳入工作区与 git（.gitignore 显式排除），在节点与本地原始包逐一比对同样 280/280 一致" | Accurate. Original package has 280 `golden_result` files; workspace `lab2/lab2_1/` has none; `.gitignore` has `lab2/lab2_1/golden_result/`; node-vs-original 280/280 + 10/10 spot hashes is recorded in `results/verify/given_files_integrity.md` (workspace only, not packaged). Workspace `lab2/` = 159 files, only the 7 student files differ from the original. |
| "280/280 node-original" | Consistent with `results/verify/given_files_integrity.md` (node 417/417 incl. 280/280 golden, 112/112 test_progs; 14/14 lab2_2). Not verifiable from the zip alone (no given-file hash manifest in the package beyond `GIVEN_SUPPORT_NOTES.txt`'s 5 hashes) — NOTE. |
| "2220 / 120 / 40" | Backed: `lab2_2/audit_report.md:106` "2220 random legal parameter combinations"; `:107` "5 public geometries × P_OC 1–4 = 120 frames + 40 aborts". Matches §2.4/§3.3. |
| "6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT" | Backed by `audit_variants.md` (lab2_2) verdict counts; cycle numbers agree. |
| "总指令数 169,659" / mean CPI / "3.160133088038037" | Recomputed: 56 cases, 509,943 cycles, 169,659 instructions, mean = 3.160133088038037; VCS and cleanroom summaries identical (cases.csv byte-identical); 4 illegal-terminal cases (`badnewarr`, `badsub`, `bubble`, `char_at_test`); `00-halt`/`halt` = 10 cycles / 1 instr / CPI 10; `03-mult-add-parallel` 40,115 cycles; top-10 CPI share 0.3427; 图 2-1 = exactly the 24 highest-CPI cases; `04-branch.s` has 500 `bne`. |
| "约 30,078 拍都在等取指" and "秩相关系数 0.997" | True but **not derivable from the zip alone** (0 hits for 30078 / 0.997 / Spearman in all 399 entries; the analysis lives only in workspace `report/notes/lab21_case_cpi_analysis.md`). I reproduced ρ = 0.9974 from the original `test_progs/*.s` static mnemonic mix + the zip's `sim_cases.csv` ΔCPI (iter-mul4 − pipe-fwd), and 30,078 = 5,013 line-misses × 6 is arithmetically consistent with 10,028 straight-line instructions (40,115 − 10,028 − 9 = 30,078). v4 M4 pointer was removed; the two numbers remain unbacked in-package. See M6. |
| "约 82%" storage share | Recomputed from `area.rpt` (pipe-fwd): (102,071.713 + 21,475.163) / 150,491.32 = 82.1%. |
| Tables 2.5 / 3.5 | 14/14 and 9/9 rows recomputed exactly (area, cells, slack, MET, CPI/cycles, area Δ%, CPI/cycle Δ%, ★). lab2_1 Δ% all within rounding; lab2_2 increments 1,811.4 / 2,137.3 / mean 1,974.4 / 4,973.9, OVL +10.05% area / −22.31% cycles. |
| §4.3 "330 组" | difftest1 20×3 = 60 (matched 20 each) + difftest2 30×9 = 270 (matched 30 each) = 330 ✓. |

### 2.6 What the lab README / DSE_AREA require → all covered

| Requirement | Status |
|---|---|
| Report: design idea, ISA/encoding, microarchitecture, interface/timing, commit semantics, AI generation & modification process, full test results, required waveforms, DSE conclusions with trade-offs | §2.1–2.5, §3.1–3.5, 6 figures (2-1, 2-2, 3-1…3-4), 2 tables — present. |
| lab2_2: dataflow, input/weight buffering & reuse, AI process, C09 f1 / C10 f1 / C10 f2 cycles + average + area + timing per config, Pareto | §3.1–3.5 + table 3.5 — present. |
| Per-config source/params, full sim summary, synthesis summary(.json/.csv), run_manifest | present for 14 + 9 configs; note the zip renames `summary.json/.csv` → `dse_summary.json/.csv` (and sim → `sim_summary.json`), documented in README.txt/manifest §4.1. |
| Repro commands for both labs | README quick-start + §4.2, verified literally by a fresh node run (`v5_repro_zip.md`); only the private `ssh` line is not portable. |
| Naming (`Lab2_Report_team12.pdf` / `.zip`), no build/PDK/sim/temp junk | OK. |
| lab2_2 DSE_AREA run-dir files | `area.rpt`/`timing.rpt`/`dse_summary.json/.csv`/`run_manifest.json`/RTL snapshot present; `gates.rpt`, `mapped.v`, `mapped.sdc`, `genus.log` omitted (README-required files all present; audit F3 MINOR) — NOTE N10. |

## 3. Issue list (remaining in snapshot A; disposition for B/C)

### MINOR

**M1 — §4.2 line 1 is the team's private XLAB node (`ssh -p 11136 s2400012891@10.129.70.17`).**
Still in A, B and C (PDF p.11 and HTML). A grader cannot execute it; the block never says to substitute;
the team account/IP/port is printed in the submitted report. README.txt is clean. Fix: replace with
`# 登录你自己的 XLAB 节点（路径按自己的上传位置调整）` (keep `source /etc/profile.d/eda.sh` as the first
command), rebuild PDF+HTML+zip+manifests.

**M2 — §4.3 "22 个非文档给定文件" undercounts by one / uses a different basis from lab2_2.**
Still in A, B and C. Original lab2_1 non-test_progs/non-golden given = 25 (2 docs + 23 files incl.
`.gitignore`); lab2_2's "14 个给定文件" includes `.gitignore`+2 docs. Fix: "lab2_1 的 25 个给定文件（含
README.md、DSE_AREA.md、.gitignore；其中 23 个为非文档文件）" or simply "23 个非文档给定文件".

**M3 — git/GitHub claim unbacked in the package and uncommitted at the moment of audit.**
Still in A, B and C. §1 "代码全程用 git 管理，本地仓库同步推送到 GitHub，关键节点都有提交记录" and §4.3
"本地 git 仓库 + GitHub 远端（ghvh965/…），关键里程碑提交记录可回滚". The zip has 0 git evidence
(`ghvh965` 0 hits; no git log/bundle/SHA). In the workspace `.git/HEAD` = `refs/heads/main` = `64e7afc…`
(21:31:33) and the local `refs/remotes/origin/main` = `64e7afc…`; the 22:15, 22:24 and 22:29 rebuilds are
working-tree state only, so the delivered PDF/zip is not what the last commit contains and the push cannot be
confirmed from files. Fix: commit+push the final package and add a one-page `git log --oneline --stat` +
`refs` excerpt under `EVIDENCE_OPTIONAL/` (or soften to "开发过程使用本地 git 管理里程碑提交").

**M4 — §4.3 lab2_2 audit wording vs the packaged addendum.**
Still in A, B and C: "另有 4 项 MINOR：3 项流程/记录类 + 1 项 RTL 健壮性提示，6 项 NOTE". That is the audit
body's summary (F1–F4), but the addendum closes F4 ("supersede the … notes in F4") and reports F2 exercised
by a hidden 1×1×1 test with no issue; per the addendum only F1 and F3 remain open. Fix: "审计正文记 4 项
MINOR（F1–F4；F4 已由 addendum 关闭、F2 已由隐藏用例验证），addendum 后剩 F1/F3 两项；6 项 NOTE".

**M5 — §2.4 derived numbers (30,078 fetch-wait cycles; ρ = 0.997) have no in-package backing.**
Still in A, B and C (the dangling "分析摘要见 EVIDENCE_OPTIONAL/lab2_1/" pointer was removed, but the
numbers stay and the paragraph now only cites `sim_cases.csv`, from which neither can be recomputed). Both
are true (I recomputed ρ = 0.9974; 30,078 = 5,013 × 6 is consistent). Fix: add
`EVIDENCE_OPTIONAL/lab2_1/notes_case_cpi.md` (or `cpi_analysis.py` + its output) with the two derivations,
or drop the two numbers.

**M6 — typography in snapshot A (cosmetic):** p.3 the line before the difftest2 path is justified with
per-character spacing (extracted as one character per line: `writeback.out 、 memory.out 、 终 止 状 态 …`),
and p.10 the cycle-model line has 4 gaps of ~22.5 pt around `P_OC3_TK9 ：` / `P_OC2_TK2 ：`. **Fixed in B/C**
(p.3 is a normal single line; the formula is one unbroken line). No action needed if B/C is the shipped state.

### NOTE (no points on their own)

- **N1 (A only, fixed in B/C):** §2.4 "pipe-nohaz 省的是访存停顿" — pipe-nohaz removes the load-use bubble.
- **N2 (A only, fixed in B/C):** §3.5 "反压用例 C03/C06/C07 在其余 8 个配置上会因停顿而比模型值更长" —
  C07 frame 2 equals the model value on all 9 configs.
- **N3:** §2.1 dangling "表 2.3 中记作 fn2" and the `fn2` label — **fixed in C** (removed; "低位功能码").
- **N4:** p.12 is ~75 % blank (3 bullets) in A/B/C; table 2.5 splits p.4–5 with repeated header but no
  "续表" marker — cosmetic.
- **N5:** root `README.txt` "waveforms (VCD + PNG)": PNGs are in `EVIDENCE_OPTIONAL/report_assets/`, not in
  `waveforms/` (which holds 4 VCDs + README). Wording only.
- **N6:** root `README.txt` defers the literal lab2_1 `make dse SIM_SUMMARY=…` command to PDF §4.2 (correct
  note present), and "overlay the config's rtl files" is loose for lab2_2 (`configs/<cfg>/conv_accel.v`).
- **N7:** both `audit_variants.md` files keep their pre-final body ("All 12 variants", "synthesis/DSE was not
  run for variants", "synthesis artifacts present? NO", "pipe-nofwd/ is a partial file set (1 file)") with the
  addendum only at the end and no top-of-file pointer (unlike `lab2_2/audit_report.md` L151). The addendum
  explicitly supersedes and `manifest.json.notes` explains pipe-nofwd, but a grader quoting the body out of
  context could misread it. `lab2_1/audit_report.md` addendum header says "appended after final packaging"
  although it is embedded in the package.
- **N8:** root `README.txt` "EVIDENCE_OPTIONAL/ … waveforms (VCD + PNG)" (same as N5) and `MANIFEST.txt:10`
  "(PENDING.txt placeholder if not yet produced)" boilerplate while `PENDING … (0)`.
- **N9:** `EVIDENCE_OPTIONAL` READMEs cite workspace paths (`results/…`, `configs/lab2_2/…`, `C:/Users/…`)
  and the team node (`s2400012891@10.129.70.17:11136`, "passwordless ssh"); the files exist in the zip under
  `EVIDENCE_OPTIONAL/` but paths do not resolve literally. `difftest2_summary.md` lists
  `difftest2_summary.txt` as an artifact that is not packaged (only `.json`/`.md` are). Provenance notes for
  the node-side `results/verify/hidden22/` (F2 hidden test) are not packaged.
- **N10:** `gates.rpt`, `mapped.v`, `mapped.sdc`, `genus.log` (DSE_AREA §4 run-dir contents) are not
  archived for any config; README-required files are all present (audit F3 MINOR). lab2_2 `dse_summary.json`
  `functional_test: "not_run_by_dse"` and `architecture_params: {}` for all 9 configs (params baked into
  each snapshot's defaults; traceability via `input_files` sha256) — the report does not explain the empty
  field (audit F1).
- **N11:** config DSE files are named `dse_summary.json/.csv` (not `summary.json/.csv`) and simulation
  summary `sim_summary.json` (not `summary.json`); documented in README.txt/§4.1/manifest, but a literal
  grader looking for `summary.json` will not find it by that name.
- **N12:** "icache 128 行×8 B" is correct (`icache.v` exports 7-bit index = PC[9:3], `cachemem128x64`), but
  the given `icache.v` header macro `ICACHE_IDX_BITS 5` (= 32 lines) is dead and misleading; no footnote.
- **N13:** `architecture_params: {}` / F1, and the `EVIDENCE_OPTIONAL` `audit_report.md` F2/F4 details — see
  M4/N10.
- **N14:** §4.2 `RUN=$(ls -t build/sim/xrun | head -1)` is right for the documented sequence but picks the
  newest dir; a leftover single-case `make xrun CASE=…` run would make `make dse` fail with
  "--sim-summary must be a successful full 56-case result".
- **N15:** root README.txt "Other DSE configs" / README quick-start is minimal (no note that a base
  `source /etc/profile.d/eda.sh` is required for `python3`/Genus); §4.2 has it.
- **N16:** workspace `report/notes/` (not packaged) still has stale bits flagged by peers (`git_inventory.md`
  historical sizes/HEAD; `repro_guide.md` one-line descriptions of pipe-nohaz/pipe-bid) — outside the package.

## 4. Recomputation evidence (numbers I recomputed myself)

- **lab2_1 (14 configs, all timing MET, 30 ns, 56/56, mean_cpi = dse.mean_cpi, rtl_fp = sim rtl_fp,
  dse sim-summary sha = packaged `sim_summary.json`, area.rpt/timing.rpt = dse_summary):**
  pipe-combo 148,249.758 / 32,996 / 12.356 / 2.824732 (−1.49 %, −10.61 %, ★); pipe-earlyld 150,775.779 /
  34,406 / 18.039 / 2.966699 (+0.19 %, −6.12 %); pipe-bid 150,440.969 / 34,239 / 11.773 / 3.056454
  (−0.03 %, −3.28 %); pipe-nohaz 150,444.150 / 34,254 / 18.916 / 3.097330 (−0.03 %, −1.99 %); pipe-alusub
  147,743.906 / 32,774 / 19.194 / 3.160133 (−1.83 %, 0.00 %, ★; cycles identical to baseline on all 56
  cases); pipe-fwd 150,491.320 / 34,294 / 18.944 / 3.160133 (0/0, baseline); iter-mul32 149,609.926 /
  33,493 / 19.331 / 3.254401 (−0.59 %, +2.98 %); iter-mul16 146,476.044 / 32,663 / 19.361 / 3.347306
  (−2.67 %, +5.92 %, ★); pipe-nofwd 148,890.615 / 33,604 / 19.931 / 3.545851 (−1.06 %, +12.21 %);
  iter-mul8 144,848.474 / 32,208 / 19.354 / 3.630778 (−3.75 %, +14.89 %, ★); iter-mul4 143,467.196 /
  31,775 / 19.356 / 4.228927 (−4.67 %, +33.82 %, ★); serial 145,943.806 / 32,544 / 17.571 / 4.996970
  (−3.02 %, +58.13 %); iter-mul2 142,421.001 / 31,479 / 19.336 / 5.425227 (−5.36 %, +71.68 %, ★);
  iter-mul1 141,910.848 / 31,388 / 19.352 / 7.817825 (−5.70 %, +147.39 %, ★). Pareto = 7 (as listed).
  §2.3 numbers: `iter-mul*` MULQ cycles 4/6/10/18/34/66 = 64/MUL_BITS + 2 ✓; 39→40→47→48→56 ✓.
- **lab2_2 (9 configs, all timing MET, 10 ns, 10/10, C09f1=C10f1=C10f2 = avg = frame_cycles.txt = sim.log,
  run_manifest sha = conv_accel.v):** P_OC3_TK9 95,090.133 / 37,150 / 0.000 / 150 (+569.73 %, −91.23 %, ★);
  P_OC3_TK5 58,228.074 / 21,674 / 0.000 / 210 (+310.11 %, −87.72 %, ★); P_OC3_TK2_OVL 33,151.360 / 11,000 /
  0.023 / 303 (+133.49 %, −82.28 %, ★); P_OC3_TK3 39,591.946 / 13,788 / 0.002 / 270 (+178.85 %, −84.21 %, ★);
  P_OC3_TK2 30,123.360 / 9,827 / 0.521 / 390 (+112.16 %, −77.19 %, ★); P_OC3 18,146.982 / 5,488 / 2.273 /
  630 (+27.81 %, −63.16 %, ★); P_OC2_TK2 25,149.483 / 7,995 / 0.005 / 690 (+77.13 %, −59.65 %, no star);
  P_OC2 16,009.644 / 4,610 / 2.441 / 1170 (+12.76 %, −31.58 %, ★); P_OC1 14,198.258 / 3,896 / 2.467 / 1710
  (0/0, ★). Pareto = 8 (all but P_OC2_TK2). Cycle model recomputed for all 9 = measured.
- **VCD spot-checks (independent parser):** lab22_C03.vcd (VCS, 1 ps, clk 10 ns, rises 5 ns + 10k): busy
  1,195,000 → 20,925,000 (1973 cycles) → 21,555,000 → 41,285,000 (1973); out_data 0x34e at 20,665,000,
  out_ready low 20,670,000–20,700,000; 0x3ac at 20,885,000, out_ready low 20,890,000–20,920,000; busy→0 and
  done 1 for 10 ns at 20,925,000. lab21_05-loop.vcd (clk 5 ns, rises 2.5 ns + 5k): redirect=1 at cycles
  23+4k with ex_take_branch_w=1, target 0x4, pc 0x10→0x4, IF/ID & ID/EX valid 0 next cycle, stalls 0.
  lab21_12-copy.vcd: mem_stage state 1/tag 2 from 262.5 ns to 282.5 ns; stall 252.5–256.0 and 257.5–281.0;
  commit 0xa idx 3 at cycle 56; dmem STORE 0x1008←0xa cycle 50; LOAD 0x1008 cycle 51; response 1→2→0.
- **Given/original package:** original `lab2_1` 423 files (112 `test_progs`, 280 `golden_result`, 25 other
  given, 6 student); original `lab2_2` 15 files (14 given, 1 student). Workspace `lab2/` 159 files, only the
  7 student files differ from the original. `GIVEN_SUPPORT_NOTES.txt` 5 hashes match originals.
- **Manifests:** A 397/397 (`payload_bytes` 9,969,749); B/C 397/397 (`9,970,423`), `pending=[]`.

## 5. Bottom line for the caller

**Snapshot A (the hashes in the task) is ship-ready: PASS — 0 BLOCKER / 0 MAJOR.** The submission is
internally consistent, self-reproducing from the zip, and every load-bearing number recomputes exactly.
If a final rebuild is still possible, do these in order (all prose-only):
1. **M1** drop `ssh -p 11136 s2400012891@10.129.70.17` from §4.2 (HTML `pre`) and put
   `# 登录你自己的 XLAB 节点（按实际上传位置调整路径）`; this is the only §4.2 line a TA cannot execute and
   the only privacy leak in the report.
2. **M2** "22 个非文档给定文件" → "23 个非文档给定文件（给定文件共 25 个，含 README.md/DSE_AREA.md/.gitignore）".
3. **M4** §4.3 lab2_2: "审计正文 4 项 MINOR（F1–F4；F4 已由 addendum 关闭、F2 已由隐藏用例验证），
   6 项 NOTE".
4. **M3** commit+push the final rebuild and ship a `git log --oneline` excerpt under `EVIDENCE_OPTIONAL/`,
   or soften the git/GitHub sentence; **M5** ship the short case-CPI note (30,078 / 0.997) or drop the two
   numbers.
5. Cosmetic: p.12 ~75 % blank, table 2.5 "续表", README "waveforms (VCD + PNG)", `MANIFEST.txt:10` PENDING
   boilerplate.

Note that snapshots B/C already fix M6 (p.3/p.10 typography), N1/N2 (pipe-nohaz wording, C07 f2 nuance),
N3 (表 2.3 / fn2) and the evidence-README nits (lab22_C03.vcd listing, script size, cleanroom warning note),
but **not** M1–M5. If the caller ships C, the remaining list is M1–M5 plus the NOTE items only.
