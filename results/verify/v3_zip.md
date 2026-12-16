# Final Submission Zip Audit (v3) — `Lab2_Report_team12.zip`

- Date (local): 2026-12-16
- Auditor: verification agent (read-only audit; **no git command run**, no submission/report file modified)
- Target: `submission/Lab2_Report_team12.zip`
  - size `3,197,746` bytes (matches expected `3,197,746`)
  - sha256 `00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255` (matches expected)
- Expected matching workspace files (checked):
  - `report/Lab2_Report_team12.pdf` — `1,569,913` B, sha256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` → **match**, 12 pages
  - `report/lab2_report.html` — `36,532` B, sha256 `e217cd65bd2db53454ce07ffba4ac6a207cc6bb9c8ddd92c96bf00f9d03846b7` → **match** (used as the §4.1 source of truth)
- Method: Python 3.14 `zipfile` / `hashlib` / `json` / `csv` / `pymupdf 1.27.2` — `testzip()`, full decompress + sha256 of every entry, both manifest formats parsed and cross-checked, PDF text extraction. Scratch files written only to the OS temp dir; the only workspace file written by this audit is `results/verify/v3_zip.md`.

## Verdict

**PASS — final zip is complete, self-consistent, hash-verified and free of blocking defects. 0 BLOCKER / 0 MAJOR.**

- Archive integrity OK (`testzip()` = `None`), 394 entries, single top-level folder `Lab2_Report_team12/`, no duplicates, no absolute/parent-traversal paths, no `PENDING.txt`, no junk (`__pycache__`, `.pyc`, `.tmp`, `.git`, dotfiles), no file > 5 MB, no secrets.
- `MANIFEST.txt` and `manifest.json` both parse; **392/392** payload entries hash+size-match in **both** manifests (`0` mismatches, `0` unlisted, `0` extra); `pending` list is empty (`[]`, `pending_items: 0`, MANIFEST prints `PENDING ... (0)`).
- The PDF embedded in the zip is **byte-identical** to `report/Lab2_Report_team12.pdf` (sha256 `4dd36978…df97`, 12 pages) — i.e. the post-fix version, not the older 14-page or pre-fix 12-page build. Extracted text contains `0.521` (P_OC3_TK2 slack) on PDF p9 (table row) and p10 (prose), contains caption `图 3-4`, and contains **no standalone `1.68`**.
- Structure complete: `lab2_1` 14/14 configs × 16 files, `lab2_2` 9/9 configs × 8 files, `lab2_1/rtl` 6 student modules + `dse_rtl.f` + support notes, `lab2_2/rtl` `conv_accel.v` (sha256 `760e008e…37f4` ✓) + `run_conv.f` + `dse_rtl.f`.
- All 310 file paths named or implied by report §4.1 exist under exactly the claimed names; the 84 `EVIDENCE_OPTIONAL` items match the 84 `[included]` manifest events.
- Non-fatal notes only (see Issue List): the stale `pending` sentences that remain in the **pre-addendum body** of `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` (superseded by the present `Post-audit addendum`), a static `PENDING.txt` layout mention in the `MANIFEST.txt` header, the benign substring `1.68` inside `71.68%` on PDF p5, and the transparent `pipe-nofwd` 8-file baseline fill note (verified benign).

## Snapshot Metrics

| Item | Value |
|---|---|
| Zip size / sha256 | 3,197,746 B / `00081f14…2255` (matches expected) |
| Entries | 394 file entries, 0 directory entries, 0 duplicates, 0 zip comment |
| Prefix check | all 394 start with `Lab2_Report_team12/`; 0 entries with leading `/`, drive letter, backslash, `..`, `//` |
| `testzip()` | `None` (all CRCs OK, all entries decompressed) |
| Payload files (hashed in manifests) | 392 (= 394 − 2 manifests), manifest `totals.payload_files = 392` ✓ |
| Payload bytes (manifest) | 8,855,490 = 9,074,329 − 86,019 (`MANIFEST.txt`) − 132,820 (`manifest.json`) ✓ |
| Uncompressed total | 9,074,329 B (8.65 MiB); compressed 3,119,912 B; ratio 2.91 |
| Largest entry | `Lab2_Report_team12.pdf` 1,569,913 B; largest VCD 1,447,607 B; **none > 5 MB** |
| Compression / flags | deflate (type 8) for all 394; encrypted flags all false; create_system all 0 (FAT) |
| Entry timestamps | 2026-12-16 21:40:32 – 21:40:34 (single build burst) |
| Extension census | `.v` 178, `.json` 64, `.rpt` 46, `.csv` 39, `.s` 20, `.txt` 17, `.log` 12, `.png` 6, `.vcd` 4, `.f` 3, `.md` 2, `.py` 2, `.pdf` 1 (Σ = 394) |
| Staging tree `submission/Lab2_Report_team12/` | 394/394 files set-equal and byte-identical to zip contents |
| Embedded PDF | 1,569,913 B, sha256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97`, 12 pages, title `Lab 2 实验报告（第 12 组）` |

### Size by group

| Group | Files | Uncompressed bytes |
|---|---:|---:|
| (root) `Lab2_Report_team12.pdf`, `MANIFEST.txt`, `manifest.json` | 3 | 1,788,752 |
| `lab2_1/rtl/` | 8 | 36,638 |
| `lab2_1/configs/` (14 configs) | 224 | 1,821,130 |
| `lab2_2/rtl/` | 3 | 8,009 |
| `lab2_2/configs/` (9 configs) | 72 | 275,232 |
| `EVIDENCE_OPTIONAL/` | 84 | 5,144,568 |
| **Total** | **394** | **9,074,329** |

## 1. Archive integrity & hygiene

| Check | Result |
|---|---|
| `zipfile.testzip()` | `None` → OK |
| Entry count | 394 (expected 394) ✓ |
| Duplicate entry names | 0 ✓ |
| Absolute / drive / backslash / traversal paths | 0 ✓ |
| Single top-level folder | `Lab2_Report_team12/` ✓ |
| Directory entries | 0 (all files) ✓ |
| Unpacked size reasonable | 9.07 MB total, max file 1.57 MB (PDF), VCDs 0.26–1.45 MB — plausible for this lab ✓ |
| Symlinks / unusual modes | none (FAT create_system, no symlink flags) |

## 2. Manifests

| Check | `MANIFEST.txt` | `manifest.json` |
|---|---|---|
| Present / parses | 86,019 B, 538 lines ✓ | 132,820 B, valid JSON, schema 1 ✓ |
| Hashed file records | 392 hash lines, all parsed (0 unparsed hash-like lines) | `files` array: 392 objects (keys `path,size,sha256,source`) |
| Path set vs zip payload | equal (0 missing, 0 extra) ✓ | equal (0 missing, 0 extra) ✓ |
| sha256 + size recomputed from zip | **392/392 match, 0 mismatch** ✓ | **392/392 match, 0 mismatch** ✓ |
| Duplicate records | 0 ✓ | 0 ✓ |
| `pending` | L49 `PENDING - expected items not yet present (0)`; L51 `(none - all expected items present)` | `"pending": []`, `"totals": {"payload_files": 392, "payload_bytes": 8855490, "pending_items": 0}` ✓ |
| `PENDING.txt` inside zip | absent ✓ | n/a |
| Optional evidence accounting | `[included]` tag on 84 lines, 0 `[excluded]/[missing]` | 84 events, all `status: "included"`, = 84 files present under `EVIDENCE_OPTIONAL/` ✓ |
| Notes | 1 note (pipe-nofwd, see Issue N3); L10 contains the static layout phrase `report PDF (PENDING.txt placeholder if not yet produced)` (see Issue N2) | same 1 note, `"notes": [...]`, `"policy": {"vcd_max_bytes": 5242880, "manifests_excluded_from_self_hash": ["MANIFEST.txt","manifest.json"]}` |

Manifest summary numbers cross-checked against the per-config JSONs (spot-check of all 23 configs): lab2_1 rows `sim=56 cases`, `mean_cpi`, `area`, `slack`, `timing_met=True`, `eligible=True` and lab2_2 rows `ALL_PASSED(10/10)`, `avg_cycles`, `area`, `slack` all equal to the values in `lab2_1/configs/*/sim_summary.json`+`dse_summary.json` and `lab2_2/configs/*/dse_summary.json`+`frame_cycles.txt`.

## 3. PDF check

| Check | Result |
|---|---|
| Zip PDF sha256 / size | `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` / 1,569,913 B ✓ |
| Byte-identical to `report/Lab2_Report_team12.pdf` | **True** (byte compare of full payload) ✓ |
| Same as expected workspace hash | ✓ |
| Page count | **12** ✓ (not the older 14-page build, not the pre-fix 12-page build) |
| Text length | 16,004 chars over 12 pages; 6 embedded images on p3, p5, p7(×2), p8, p10 |
| `0.521` present | **yes** — p9 (P_OC3_TK2 row: `30,123.4 / 9827 / 0.521 / MET / 390`) and p10 (`P_OC3 还有 2.273 ns，TK2 只剩 0.521 ns`) |
| `1.68` present | **no standalone occurrence** (`(?<![\d.])1\.68(?!\d)` → 0 hits). The only literal substring is inside `71.68%` on p5 (a CPI-reduction percentage for iter-mul2), unrelated to the TK2 slack — Issue N4 |
| Captions | `图 2-1, 图 2-2, 图 3-1, 图 3-2, 图 3-3, 图 3-4`; `图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★）` on p10 ✓ |
| lab2_2 DSE table completeness | all 9 configs present across p9–p10 with slacks `2.467 / 2.441 / 0.005 / 2.273 / 0.521 / 0.023 / 0.002 / 0.000 / 0.000` ✓ |
| Stale markers in PDF text | no `teamXX`, `待补`, `TODO`, `placeholder`, `占位`, `PENDING.txt`. `pending` on p2 = RTL signal `imem_fill_pending`; `PENDING` on p11 = §4.1 text "内置缺失项（PENDING）清单，本次为 0 项" — both benign |

## 4. `lab2_1` structure

`lab2_1/rtl/` (8 files): `pipeline.v` (19,005 B, sha256 `03b0386f…ca9c`), `if_stage.v`, `id_stage.v`, `ex_stage.v`, `mem_stage.v`, `wb_stage.v` = the 6 student modules; `dse_rtl.f` (321 B, sha256 `2342b07efe74…`, byte-identical to workspace original `lab2/lab2_1/dse/rtl.f`); `GIVEN_SUPPORT_NOTES.txt` (2,050 B, documents the 6 modules, the unchanged `dse/rtl.f`, and the SHA-256 of `regfile.v` / `icache.v` / `cachemem.v` / `sys_defs.vh`).
The submitted 6 modules are **byte-identical** to `lab2_1/configs/pipe-fwd/rtl/` (the §2.2 baseline); support-module hashes inside the config snapshots equal the ones recorded in `GIVEN_SUPPORT_NOTES.txt` (`regfile.v 1b83b2e1…`, `icache.v c2b46862…`, `cachemem.v 36ee837a…`, single distinct hash each across all 14 configs).

`lab2_1/configs/` — 14/14 configs, each with exactly 16 files (9 `.v` under `rtl/` + 7 top-level: `sim_summary.json`, `sim_cases.csv`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`); no missing, no extra. File names match report §4.1 wording exactly.

| cfg | rtl `.v` | sim cases / all_passed | mean_cpi | area µm² | slack ns | timing_met |
|---|---|---:|---:|---:|---:|---|
| iter-mul1 | 9 | 56 / True | 7.8178 | 141910.848 | 19.352 | True |
| iter-mul2 | 9 | 56 / True | 5.4252 | 142421.001 | 19.336 | True |
| iter-mul4 | 9 | 56 / True | 4.2289 | 143467.196 | 19.356 | True |
| iter-mul8 | 9 | 56 / True | 3.6308 | 144848.474 | 19.354 | True |
| iter-mul16 | 9 | 56 / True | 3.3473 | 146476.044 | 19.361 | True |
| iter-mul32 | 9 | 56 / True | 3.2544 | 149609.926 | 19.331 | True |
| pipe-alusub | 9 | 56 / True | 3.1601 | 147743.906 | 19.194 | True |
| pipe-bid | 9 | 56 / True | 3.0565 | 150440.969 | 11.773 | True |
| pipe-combo | 9 | 56 / True | 2.8247 | 148249.758 | 12.356 | True |
| pipe-earlyld | 9 | 56 / True | 2.9667 | 150775.779 | 18.039 | True |
| pipe-fwd | 9 | 56 / True | 3.1601 | 150491.320 | 18.944 | True |
| pipe-nofwd | 9 | 56 / True | 3.5459 | 148890.615 | 19.931 | True |
| pipe-nohaz | 9 | 56 / True | 3.0973 | 150444.150 | 18.916 | True |
| serial | 9 | 56 / True | 4.9970 | 145943.806 | 17.571 | True |

`pipe-nofwd` check (manifest note, Issue N3): its `rtl/` differs from `pipe-fwd` **only** in `pipeline.v`; the other 8 files are byte-identical to the baseline. The `pipeline.v` diff removes the `ex_mem`/`mem_wb`/`wb_hold` forwarding muxes (`assign ex_ra_fwd = id_ex_rega_reg; assign ex_rb_fwd = id_ex_regb_reg;`) and extends `load_use_stall` to EX/MEM hazards — i.e. a genuine no-forwarding variant, consistent with its 3.5459 CPI (vs 3.1601) and with the disclosure note.

## 5. `lab2_2` structure

`lab2_2/rtl/`: `conv_accel.v` 7,841 B sha256 `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` ✓ (expected), `run_conv.f` 38 B (`src/conv_accel.v` + `src/conv_accel_tb.sv`, byte-identical to `lab2/lab2_2/run/conv.f`), `dse_rtl.f` 130 B (byte-identical to `lab2/lab2_2/dse/rtl.f`).

`lab2_2/configs/` — 9/9 configs, each with exactly 8 files (`conv_accel.v`, `sim.log`, `frame_cycles.txt`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`); no missing, no extra.

| cfg | `conv_accel.v` sha256 (12) | `sim.log` `ALL TEST CASES PASSED (10/10)` | frame cycles (C09 f1) | area µm² | slack ns | timing_met | run_manifest input hash = config RTL |
|---|---|---|---:|---:|---:|---|---|
| P_OC1 | `760e008effed` (= canonical) | yes | 1710 | 14198.258 | 2.467 | True | yes |
| P_OC2 | `9fe39e5a0c79` | yes | 1170 | 16009.644 | 2.441 | True | yes |
| P_OC2_TK2 | `1fd158ba35ae` | yes | 690 | 25149.483 | 0.005 | True | yes |
| P_OC3 | `90cad8622098` | yes | 630 | 18146.982 | 2.273 | True | yes |
| P_OC3_TK2 | `a2bc4e0f899a` | yes | 390 | 30123.360 | **0.521** | True | yes |
| P_OC3_TK2_OVL | `c61518fcd718` | yes | 303 | 33151.360 | 0.023 | True | yes |
| P_OC3_TK3 | `2704d799c59c` | yes | 270 | 39591.946 | 0.002 | True | yes |
| P_OC3_TK5 | `8a9aff69ea66` | yes | 210 | 58228.074 | 0.000 | True | yes |
| P_OC3_TK9 | `8752bcb80221` | yes | 150 | 95090.133 | 0.000 | True | yes |

`frame_cycles.txt` values agree with the `[FRAME] C09/C10` lines of the matching `sim.log` and with the report's cycle model. `P_OC3_TK2` slack `0.521` = the value quoted in the PDF.

## 6. `EVIDENCE_OPTIONAL/`

| Item | Path(s) | Status |
|---|---|---|
| Audit reports | `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` (20,465 B), `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` (30,692 B) | both present, non-empty; lab2_1 = "PASS with notes", lab2_2 = "PASS" + addendum |
| Clean-room lab2_1 | `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/{README.txt (6,898 B), summary.json (66,222 B), cases.csv (2,780 B)}` | all present; JSON parses (`test_count 56, all_passed true, all_cases_passed true, mean_cpi 3.160133, simulator xrun`); CSV 57 rows (header + 56 cases), header `case,status,cycles,instructions,cpi,terminal_status,expected_terminal_status,error` |
| Clean-room lab2_2 | `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/{README.txt (7,012 B), sim.log (4,330 B)}` | present; `sim.log` contains `ALL TEST CASES PASSED (10/10)` |
| difftest | `EVIDENCE_OPTIONAL/lab2_1/difftest/` (60 files: `difftest.py`, `gen_progs.py`, `difftest_summary.json/.txt`, 20 `progs/*.s`, `rtl_snap/{base,mul1,mul8,nofwd}/verilog/*.v`) | present; summary JSON parses; 20 programs; `variant_totals`: nofwd 20/20 matched, mul8 20/20, mul1 20/20, 0 mismatched |
| VCS dirs | `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs/{README.txt, cases.csv, summary.json}`; `EVIDENCE_OPTIONAL/lab2_2/vcs_check/{README.txt, sim.log, sim_C03_waves.log}` | present; VCS sim logger summary `test_count 56, all_passed true, simulator vcs`; lab2_2 VCS `sim.log` contains `ALL TEST CASES PASSED (10/10)` |
| VCDs | `EVIDENCE_OPTIONAL/waveforms/{lab21_04-branch.vcd (1,447,607 B), lab21_05-loop.vcd (1,181,675 B), lab21_12-copy.vcd (263,724 B), lab22_C03.vcd (736,564 B)}` + `README.txt` | **all 4 start with `$date`** (no stray shell-output line); xmsim 21.09 / VCS Q-2020.03 headers; ≤ 5 MB |
| Report figures | `EVIDENCE_OPTIONAL/report_assets/{fig_lab21_cpi_cases.png, fig_lab21_pareto.png, fig_lab22_pareto.png, lab22_wave_C03.png, wave_lab21_branch.png, wave_lab21_mem.png}` | **6 PNGs**, all valid PNG signature + IHDR + IEND; 76–299 KB each |

`EVIDENCE_OPTIONAL/lab2_2/audit_report.md` addendum: heading `## Post-audit addendum (2026-12-16, appended after DSE sweep completed)` at **L195**, body L196–L208 (states the report is written, the DSE sweep is complete for all 9 configs, and that the addendum supersedes the pending notes). → the stale statements are **not** the only content. See Issue N1 for the residual pre-addendum lines.

## 7. Forbidden / stale content scan (all text entries: `.md .txt .csv .json .py .s .v .log .rpt .f`)

| Pattern | Hits | Assessment |
|---|---|---|
| `teamXX` / `team XX` | **0** | clean |
| `待补` / `待填` / `TODO` / `FIXME` / `TBD` | **0** | clean |
| Testbench / golden files **inside** `rtl/` dirs | **0 files**: `lab2_1/rtl` contains only 6 `.v` + `dse_rtl.f` + `GIVEN_SUPPORT_NOTES.txt`; `lab2_1/configs/*/rtl/` only the 9 `.v`; no `*golden*`, `*_tb*`, `*testbench*`, `.mem`, `.hex`, `.sv` filenames anywhere in the zip | clean (textual mentions only: `golden_result/…` paths and `sample.sha256` entries inside `sim_summary.json`/`run_manifest.json` `validation_inputs`, `conv_accel_tb.sv` in `run_conv.f`/logs/manifests — references, not copies) |
| `.git` / dotfiles | **0** | clean |
| Secrets (private keys, `ssh-rsa AAAA…`, `ghp_…`, `sk-…`, `AKIA…`, `xox…-`, `password=`/`api_key=`) | **0** | clean — no key material or credential token anywhere. Provenance fields do carry the XLab UID/node (`/home/s2400012891/…`, `s2400012891@10.129.70.17:11136`) and PDF p11 §4.2 shows the login command `ssh -p 11136 s2400012891@10.129.70.17` (no password/key) — see Issue N6 |
| Temp / `.pyc` / `__pycache__` / `.bak` / `.swp` / `~` | **0** | clean |
| Files > 5 MB | **0** (max 1.57 MB) | clean |
| Old `1.68` slack outside `71.68%` | **0** | clean |
| `pending` word (case-insensitive) | 7 hits, all benign: `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` L164 + L198 (Issue N1); `lab2_2/configs/P_OC3_TK2_OVL/conv_accel.v` ×2 (RTL comments `// Pending-bank flags…`); `manifest.json` `"pending": []`; `MANIFEST.txt` L10 static layout phrase + L49 `PENDING … (0)` (Issue N2) | non-fatal |

## 8. Report §4.1 claimed files — existence check

§4.1 read from `report/lab2_report.html` (section `4.1 提交包内容（Lab2_Report_team12.zip）`). Programmatic existence check of every claimed name (310 paths) → **0 missing**.

| §4.1 claim | Zip path(s) | Found |
|---|---|---|
| `lab2_1/rtl/`: 6 student modules + `dse_rtl.f`; given support modules unmodified, hashes in `GIVEN_SUPPORT_NOTES.txt` | `lab2_1/rtl/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v`, `lab2_1/rtl/dse_rtl.f`, `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` | all 8 present; notes contain the 4 hashes; hashes match the snapshots ✓ |
| `lab2_1/configs/<cfg>/`: `rtl/` with 9 `.v`; `sim_summary.json`, `sim_cases.csv`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` | 14 configs × 16 files | 224/224 present, names exact ✓ |
| `lab2_2/rtl/`: `conv_accel.v` (P_OC=1 final), `run_conv.f`, `dse_rtl.f` | `lab2_2/rtl/{conv_accel.v,run_conv.f,dse_rtl.f}` | present; both `.f` files byte-identical to originals ✓ |
| `lab2_2/configs/<cfg>/`: `conv_accel.v`, `sim.log`, `frame_cycles.txt`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` | 9 configs × 8 files | 72/72 present ✓ |
| `EVIDENCE_OPTIONAL/`: audit reports, VCS cross-check logs, random difftest summary, waveform VCDs + waveform PNGs, clean-room records for lab2_1 and lab2_2 | 84 files (§6 table) | all present ✓ |
| `MANIFEST.txt` / `manifest.json`: per-file size + SHA-256, built-in PENDING list = 0 this time | root manifests | verified, 392/392, 0 pending ✓ |

Note: §4.1 does not claim `lab2_report.html` in the package, and the zip indeed contains no `.html` — consistent. `report/lab2_report.html` in the workspace matches the expected sha256 `e217cd65…646b7`.

## Issue List

| ID | Severity | Path / location | Finding | Impact / required action |
|---|---|---|---|---|
| — | — | — | **No BLOCKER / MAJOR issues. No fix required before submission.** | — |
| N1 | NOTE (non-fatal) | `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_report.md` (pre-addendum body) | Stale pre-addendum sentences still say the report/DSE variants are pending. Exact residual lines: **L151** `Snapshot of results/lab2_2/ and configs/lab2_2/ at audit time (background agent was still producing variant runs, so late-arriving files may exist beyond this table):`; **L153–L158** DSE table covering only P_OC1/P_OC2/P_OC3; **L163** `…At audit close, TK2/TK3/TK5 had 10/10-passing sim logs and only frame_cycles.txt (390 cycles for TK2) — no DSE summary.json/run_manifest.json yet.`; **L164** `- report/ currently contains only assets/lab22_wave_C03.png, package_submission.py, vcd_plot_lab22.py — the README §4 experiment report document (… ) is **pending**. See F4.`; **L175 (F4)** `(a) Experiment report document not yet written (only assets/scripts in report/). (b) Extra P_K variant configs/results exist: TK2/TK3/TK5 have sim logs (10/10 PASS) and frame_cycles.txt but no synthesis summary.json/run_manifest.json; …`. All are explicitly superseded by the addendum at **L195–L208** (`## Post-audit addendum (2026-12-16, appended after DSE sweep completed)`, L198: `supersede the "pending / not yet available" notes in F4 and the DSE table.`), which confirms the report is written, all 9 configs are complete with 10/10 sims, 10 ns synthesis and timing-MET, and that F2 was exercised by a hidden test. | None required — the addendum is present and the stale sentences are the intended, explicitly-labelled original snapshot. Optional cosmetic cleanup if a totally addendum-free evidence file is desired. |
| N2 | NOTE (non-fatal) | `Lab2_Report_team12/MANIFEST.txt` L10 | Static layout description still reads `Lab2_Report_team12.pdf   report PDF (PENDING.txt placeholder if not yet produced)`. This is generator boilerplate, not a pending claim: L49 says `PENDING - expected items not yet present (0)` and L51 `(none - all expected items present)`; no `PENDING.txt` exists in the zip. | None required. |
| N3 | NOTE (non-fatal) | `Lab2_Report_team12/lab2_1/configs/pipe-nofwd/rtl/` (+ manifest `notes[0]`, MANIFEST.txt L55) | `pipe-nofwd` RTL snapshot was assembled from the baseline snapshot for 8 of 9 files. Verified benign: only `pipeline.v` differs from `pipe-fwd`, and that diff genuinely removes forwarding (`ex_ra_fwd/ex_rb_fwd` tied to the ID/EX registers, `wb_hold` logic deleted) and widens `load_use_stall` to EX/MEM hazards — consistent with its `mean_cpi 3.5459`, area 148,890.615 µm² and slack 19.931 ns. Support files (`regfile.v`, `icache.v`, `cachemem.v`) are byte-identical to the course originals across all 14 configs. | None required; the fill is disclosed in both manifests. |
| N4 | NOTE (informational) | `Lab2_Report_team12/Lab2_Report_team12.pdf` p5 | The literal substring `1.68` occurs once, inside `71.68%` (iter-mul2 CPI-reduction column, row `iter-mul2 / 142,421.0 / 31479 / 19.336 / MET / 5.425227 / -5.36% / 71.68%`). It is **not** the stale TK2 slack: `(?<![\d.])1\.68(?!\d)` has 0 hits in the whole 12-page text, while `0.521` appears on p9 and p10. | None required. |
| N5 | NOTE (informational) | `Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/difftest/rtl_snap/{base,mul1,mul8,nofwd}/verilog/` (36 files) and `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` F-07 | The difftest evidence snapshots embed copies of the given support modules (`regfile.v`, `icache.v`, `cachemem.v`) plus a `base` snapshot; the lab2_1 audit F-07 notes the workspace `lab2/lab2_1/verilog/pipeline.v` is the no-forward variant, while the audited/packaged `pipeline.v` (`03b0386f…`) matches the pipe-fwd snapshot. These are evidence artifacts (not `lab2_1/rtl` or `lab2_1/configs`), and the packaged RTL was confirmed identical to `lab2_1/configs/pipe-fwd/rtl/`. | None required. |
| N6 | NOTE (informational / privacy) | Provenance fields in `lab2_1/configs/*/{sim_summary.json,dse_summary.json,dse_summary.csv,run_manifest.json}`, `lab2_2/configs/*/dse_summary.{json,csv}`, `EVIDENCE_OPTIONAL/lab2_1/{cleanroom_repro,difftest,sim_pipe-fwd_vcs}/…`, `EVIDENCE_OPTIONAL/lab2_2/{cleanroom_repro,vcs_check}/…`, and PDF p11 §4.2 | Run directories / log commands expose the course-server account and node: `/home/s2400012891/…`, `s2400012891@10.129.70.17` port `11136`; PDF p11 shows `ssh -p 11136 s2400012891@10.129.70.17` (key-based login, no password or key material included). This is the student's own XLAB account used for the course runs, not a credential leak; the previous VCD stray-line issue that leaked the same UID is gone (all 4 VCDs now start with `$date`). | None required; if the package is to be shared publicly, the UID/node paths could be redacted, but for course submission they are expected provenance. |
