# Wave-4b independent cross-artifact consistency audit — FINAL Lab 2 submission (Team 12)

- Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Audit time: 2026-12-16 22:08–22:21 (+0800). The workspace was being updated concurrently during this audit: the final package was rebuilt at **22:15:39–22:15:51** (PDF 1,967,218 B, HTML 42,772 B, zip 4,147,553 B, README 3,505 B), notes updated 22:16:08, `report/build_report.py` touched 22:17:39, and other agents added `results/verify/v5_repro_zip/` etc. up to ~22:21. All findings below refer to the state at **22:21** unless stated.
- Audited artifacts (read-only): `submission/Lab2_Report_team12.zip` (sha256 `1cca8bff…df44f52`, 399 entries), `submission/Lab2_Report_team12/` (byte-identical to zip extraction, 399 files), `report/Lab2_Report_team12.pdf` (sha256 `777d9b17…0ed9c`, identical to the PDF in the zip), `report/lab2_report.html`, zip `README.txt`, `report/notes/*.md|*.py`, `configs/lab2_1/*/design_note.md`, `configs/lab2_2/*/conv_accel.v`, `results/verify/v3_*/v4_*` (context only, not treated as ground truth), raw data (zip payloads, summaries, sim logs, frame_cycles, VCDs, course Makefiles/scripts, `C:/Users/DELL/Downloads/lab2/lab2` originals), read-only `git status/log/remote`.
- Only file written by this audit: `results/verify/v4b_cross2.md`. No git write commands; no other files modified. `report/notes/cycle_model.py` and `report/notes/cpi_analysis.py` were executed read-only (both **exit 0**).

## Verdict

**PASS — the final submitted package is internally consistent** (zip ↔ extracted tree ↔ manifest ↔ PDF ↔ HTML ↔ raw results ↔ README numbers/commands). **0 BLOCKER, 0 MAJOR, 2 MINOR, 5 NOTE.** All issues are documentation-level (two numeric/doc defects in the report/notes and several stale-in-comment/README/history nits); none affects the zip payload, RTL hashes, simulation/synthesis numbers, or reproducibility commands.

---

## 1. Root README.txt vs zip and raw results

Verified **correct** (current 22:15 zip):

| Claim in `README.txt` | Zip / raw check | Result |
|---|---|---|
| 12 pages, Chinese | `report/Lab2_Report_team12.pdf` = 12 pages, footer "第 N 页 / 共 12 页" on all 12 pages | OK |
| 6 student modules (pipe-fwd), `dse_rtl.f`, `GIVEN_SUPPORT_NOTES.txt` | `lab2_1/rtl/` has exactly `pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v, dse_rtl.f, GIVEN_SUPPORT_NOTES.txt`; 6 `.v` are byte-identical to `results/lab2_1/rtl_pipe-fwd/` and `lab2/lab2_1/verilog/`; `dse_rtl.f` identical to `lab2/lab2_1/dse/rtl.f` | OK |
| 14 lab2_1 configs, listed names/order | Zip `lab2_1/configs/` has exactly the 14 listed names (`iter-mul1/2/4/8/16/32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd, pipe-nofwd, pipe-nohaz, serial`); each has 16 files (rtl/9 `.v` + sim/dse summary json/csv + run_manifest + area/timing.rpt); `pipe-nofwd/rtl/` also has full 9 `.v` | OK |
| 9 lab2_2 configs, listed names/order | Zip `lab2_2/configs/` has exactly the 9 listed names; each 8 files (`conv_accel.v, sim.log, frame_cycles.txt, dse_summary.json/.csv, run_manifest.json, area.rpt, timing.rpt`) | OK |
| `lab2_2/rtl/`: conv_accel.v (P_OC=1), run_conv.f, dse_rtl.f | `conv_accel.v` defaults `P_OC=1` (line 19), byte-identical to `results/lab2_2/rtl_P_OC1/conv_accel.v` and `configs/lab2_2/P_OC1/conv_accel.v`; `run_conv.f`/`dse_rtl.f` identical to originals | OK |
| 56/56, mean CPI 3.160133088 | `lab2_1/configs/pipe-fwd/sim_summary.json`: `test_count=56, all_passed=true, mean_cpi=3.160133088038037`; `sim_cases.csv` 56 PASS rows, mean of per-case CPI = same value | OK |
| pipe-combo 2.824732, 148,249.8 µm²; iter-mul1 141,910.8 µm²; Pareto 7 | `dse_summary.json`: pipe-combo `mean_cpi=2.824731775…`, `cell_area_um2=148249.758`; iter-mul1 `141910.848`; Pareto recomputed = 7 (`iter-mul1/2/4/8/16, pipe-alusub, pipe-combo`) | OK |
| 14 configs synthesized 30 ns, all timing MET | All 14 `dse_summary.json`: `status=ok, clock=30.0, timing_met=true, eligible=true, functional_test=passed_56_of_56` | OK |
| 10/10, C09/C10 = 1710/1710/1710 | All 9 `sim.log` contain `ALL TEST CASES PASSED (10/10)`; `P_OC1/frame_cycles.txt` = 1710/1710/1710 | OK |
| P_OC3_TK9 150; P_OC3_TK2_OVL 303, 33,151.4 µm²; Pareto 8 | `frame_cycles.txt` 150 and 303; `dse_summary.json` 33151.36; Pareto recomputed = 8 (all except P_OC2_TK2, dominated by P_OC3: 25149.483>18146.982 and 690>630) | OK |
| MANIFEST/manifest hash every payload file, PENDING 0 | `manifest.json`: 397 payload files, `pending=[]`, `totals.pending_items=0`; all 397 size+sha256 recomputed against zip extraction = 0 mismatches; `MANIFEST.txt` says PENDING (0); 397 + `MANIFEST.txt` + `manifest.json` = 399 entries | OK |
| Quick-start commands/paths | `~/ai-design-2026/lab2/lab2_1/verilog/` and `~/ai-design-2026/lab2/lab2_2/src/` match course tree and `run_directory` paths in summaries; `Makefile` has `xrun`/`dse` targets; `make xrun` prints `ALL TEST CASES PASSED (56/56)` + `Mean CPI (56 equally weighted cases): 3.160133088` (run_tests.py L290-291); README's `make dse DSE_ARGS='--name <cfg>'` is valid (lab2_1 `--sim-summary` is optional in Makefile/dse.py; README now defers to report §4.2 for the `SIM_SUMMARY=…` form); `GIVEN_SUPPORT_NOTES.txt`, `README.txt` wording now accurate (`dse_rtl.f` = unchanged given file, notes = generated) | OK |

No `3,160` comma-misformatted CPI anywhere in README/report/HTML/PDF/notes (numbers are `3.160133088…`).

## 2. Report (PDF + HTML) path tokens vs zip layout

Extracted all path-like tokens from the current PDF text and HTML text (113 tokens each, identical sets). Every package-layout path resolves inside `Lab2_Report_team12/`:

- `EVIDENCE_OPTIONAL/`, `EVIDENCE_OPTIONAL/lab2_1/`, `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs` (dir), `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md`, `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` → exist.
- `lab2_1/rtl/`, `lab2_2/rtl/`, `lab2_1/configs/`, `lab2_2/configs/`, `lab2_1/configs/<cfg>/` (224 files), `lab2_1/configs/<cfg>/rtl/` (126 files), `lab2_2/configs/<cfg>/` (72), `lab2_2/configs/<cfg>/conv_accel.v` (9) → exist.
- `lab2_1/configs/pipe-fwd/sim_cases.csv` → exists. `lab2_2/configs/P_OC3_TK*` → 40 matches (the earlier `configs/lab2_2/...` wording was fixed in the 22:15 rebuild).
- `MANIFEST.txt`, `manifest.json`, `GIVEN_SUPPORT_NOTES.txt`, `dse_rtl.f`, `run_conv.f`, `dse_summary.json/.csv`, `sim_summary.json`, `sim_cases.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`, `frame_cycles.txt`, `sim.log` → exist at the documented locations.
- Remaining non-zip tokens are node/course-side paths used in context, not package paths: `lab2_1/verilog/`, `src/conv_accel.v`, `core_area.v`, `mem.v`, `build/sim/xrun`, `build/sim/<sim>/<run>/`, `build/xrun/sim.log`, `RUN/summary.json`, `sys_defs.vh` (intentionally not duplicated per `GIVEN_SUPPORT_NOTES.txt`), plus ratios/identifiers (`OUT_C/P_OC`, `P_OC3_TK3/TK5`, etc.).
- Report §4.1 description of zip contents (6 modules + `dse_rtl.f`; `configs/<cfg>/` 16 files lab2_1, 8 files lab2_2; `EVIDENCE_OPTIONAL`; manifests PENDING 0) matches the zip exactly. §4.2 commands match the course Makefiles/scripts (verified `lab2_2/dse.py --name` exists; `RUN=$(ls -t build/sim/xrun | head -1)` matches the `build/sim/xrun/<run>/summary.json` layout seen in summaries; `+case=` overwrite of `build/xrun/sim.log` matches lab2_2 Makefile).
- All report tables/claims re-verified against raw data (PDF and HTML numeric-token sets identical except PDF page-number "11"): 14 + 9 DSE rows (area, cells, slack, MET, CPI/cycles, area Δ%, CPI/cycle Δ%, ★ Pareto flags) all match recomputation; Pareto lists 7 / 8 match; lab2_1 §2.4 claims match `sim_cases.csv` (169,659 instructions; 4 illegal-terminated cases; `halt`/`00-halt` CPI 10; 03-mult-add-parallel 40,115 cycles; top-10 CPI = 34.3% ≈ 1/3; 04-branch 500 `bne`; regfile+icache area share = (21,475.163+102,071.713)/150,491.32 = 82.1%); lab2_2 §3.1–§3.5 claims match testbench/audit raw (5 public geometries, 2220 random params, 120 frames + 40 aborts, C01–C10 names, cycle formulas, OVL C03/C06/C07=303, area increments 1,811.4/2,137.3/avg 1,974.4, 4 OVL C03 stalls/values 0x34E=846 & 0x3AC=940/handshake 1973 and window ticks 1945–2004 verified in the raw C03 VCD); VCS 56/56 per-case rows and mean CPI match Xcelium bit-for-bit; cleanroom lab2_1 `cases.csv` is byte-identical to `pipe-fwd/sim_cases.csv` with matching fingerprints; cleanroom lab2_2 10/10 with 1710/1710/1710; difftest1 20×3=60 and difftest2 30×9=270 (all 9 variants listed, all matched, 0 mismatch; total 330) match; audit counts (lab2_1 0 BLOCKER/0 MAJOR/1 MINOR/7 NOTE; lab2_2 0/0/4 MINOR (3 process+1 RTL robustness)/6 NOTE; lab2_2 variant audit 6 PASS-with-tests + 3 PASS-with-notes, 0 SUSPECT) match `EVIDENCE_OPTIONAL` copies; given-file claim verified raw (only `lab2_2/src/conv_accel.v` differs from the original package; lab2_1 config support copies 39/39 match originals).

## 3. Configs design_note.md and variant RTL headers

- `configs/lab2_1/*/design_note.md` (6 files: pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-nohaz, serial): grep for `synthesis not run|not run|pending|No synthesis|not yet|TBD|TODO` finds **no stale status text**; only legitimate technical uses of "pending" (pipe-bid L35 "load is pending", pipe-earlyld L108 "fill-pending", serial L10 `imem_fill_pending`). Design-note numbers match raw results (pipe-alusub 147,743.906 µm²/32,774/+19.194; pipe-combo 2.824731775, 47/9/0, cycles 509,943→396,368, area 148,249.758; pipe-bid 3.056454164, 489,607 cycles; pipe-earlyld 2.966699148, 30 faster/17 equal/9 slower; pipe-nohaz 3.0973296658432132, 19 faster, 31,338 cycles saved; serial 4.996969954).
- `configs/lab2_2/*/conv_accel.v` defaults were verified against config names (`P_OC`, `P_K`): P_OC1(1), P_OC2(2), P_OC3(3), P_OC2_TK2(2,2), P_OC3_TK2(3,2), P_OC3_TK3(3,3), P_OC3_TK5(3,5), P_OC3_TK9(3,9), P_OC3_TK2_OVL(3,2). All iter-mul* `ex_stage.v MUL_BITS` equal the `pipeline.v` override.
- **Stale header comments found only in frozen RTL (do NOT edit RTL — hashes must stay fixed):**
  - `configs/lab2_2/P_OC2_TK2/conv_accel.v:10` (same file in zip `lab2_2/configs/P_OC2_TK2/conv_accel.v:10`): "default 2*3 = 6 multipliers" vs actual `P_OC=2` (L23), `P_K=2` (L24) → **4** multipliers. Contradicts same file and report table ("4 乘法器/拍").
  - `configs/lab2_2/P_OC3_TK9/conv_accel.v:10` (same in zip): "default 2*3 = 6 multipliers" vs `P_OC=3` (L23), `P_K=9` (L24) → **27** multipliers. Contradicts same file and report ("27 乘法器/拍").
  - Others are numerically consistent: `P_OC3_TK2:10` "2*3 = 6" (P_K=2,P_OC=3 → 6, order swapped), `P_OC3_TK3:10` "3*3 = 9" ✓, `P_OC3_TK5:10` "5*3 = 15" ✓, `P_OC3_TK2_OVL` header makes no multiplier count claim ✓.
  - Already flagged in `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (V1 + addendum, which states RTL was intentionally kept byte-identical). Severity **NOTE** (comment-only; no RTL edit recommended).

## 4. report\notes current state vs final numbers

- Packaging numbers in notes were updated at 22:16 and now match the final 22:15 artifacts: `compliance_checklist.md`, `git_inventory.md`, `repro_guide.md` all cite `submission/Lab2_Report_team12.zip` 4,147,553 B / 399 条目 and PDF 1,967,218 B — verified equal to actual zip/PDF. No remaining references to the superseded 3,197,746 B / 394 entries / 1,569,913 B package were found outside other agents' verify drafts (the v3/v4/v5 `repro_zip/extracted` dirs contain old extracted copies).
- Pending/stale wording grep (`pending|not run|not yet|TBD|TODO|尚未|待补`): no stale "still pending" claims. Remaining hits are historical ("原 21:12/21:17 快照待补的配置已补齐"), benign `pending=[]`/`no PENDING.txt` statements, code snippets (`print("PENDING", …)`), table header "待补/备注", or technical uses ("pending output", "fill-pending").
- Scripts: `python report/notes/cycle_model.py` → **exit 0**, output `ALL LOGGED FRAMES MATCH MODEL: True`; `python report/notes/cpi_analysis.py` → **exit 0** (prints 56-case tables, Spearman ρ, iterative-multiplier deltas; no files written by either script).
- Stale/wrong notes found: see MINOR-2 (I-cache size 32 lines vs actual 128 lines) and NOTE (git_inventory historical HEAD/sizes, 21:45 headers).

## 5. Git status (read-only) and final-commit contents

- Remote: `origin = git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git` — **correct**, matches report §4.3. Branch `main...origin/main`; HEAD `64e7afc` (2026-12-16 21:31:33 +0800); all 2026-12-16 commits. Working tree has uncommitted final changes.
- `git status --porcelain`: **39 modified tracked** + **70 untracked entries** (**1,377 untracked files** expanded at 22:21, excluding ignored).
- Modified tracked (39): `configs/lab2_1/{pipe-alusub,pipe-combo,pipe-earlyld}/design_note.md`; `report/Lab2_Report_team12.pdf`, `report/lab2_report.html`, `report/build_report.py`, `report/package_submission.py`, `report/vcd_plot_lab21.py`, `report/vcd_plot_lab22.py`, 6 `report/assets/*.png`; `report/notes/{compliance_checklist,git_inventory,lab21_case_cpi_analysis,lab21_dse_analysis,lab22_dse_analysis,repro_guide}.md`, `report/notes/cpi_analysis.py`; `results/lab2_1/{audit_report,audit_variants}.md`, `results/lab2_2/{audit_report,audit_variants}.md`, `results/vcd/README.txt`; `submission/Lab2_Report_team12.zip`, `submission/Lab2_Report_team12/Lab2_Report_team12.pdf`, `MANIFEST.txt`, `manifest.json`, 2 `EVIDENCE_OPTIONAL/*/audit_report.md`, 6 `EVIDENCE_OPTIONAL/report_assets/*.png` (one already replaced content), `EVIDENCE_OPTIONAL/waveforms/README.txt`, `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`.
- Untracked that **should be committed** (needed to represent the final package/state): `configs/lab2_1/pipe-fwd/` (9 baseline `.v`, 64 KB; required for configs parity), `submission/Lab2_Report_team12/README.txt`, `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md`, `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`, `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/{README.txt,cases.csv,summary.json}`, `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/{README.txt,sim.log}`, `EVIDENCE_OPTIONAL/lab2_1/difftest2/{difftest2_summary.json,difftest2_summary.md}`.
- Untracked that should **NOT be committed** (extracted/temp duplicates, stale):
  - `results/verify/v3_repro_zip/extracted/` — 394 non-ignored files, 9.8 MB total dir; **stale** extraction of the 21:40 zip (old PDF 1,569,913 B; missing `README.txt`, both `audit_variants.md`, `difftest2/`). Also its loose `lab2_1_summary.json`, `lab2_1_cases.csv`, `*_sim_tail.log`.
  - `results/verify/v4_repro_zip/extracted/` — 399 non-ignored files, 11 MB total dir; full duplicate extraction of the current zip payload. Also loose repro logs/summary/cases.
  - `results/verify/v5_repro_zip/` — 401 untracked files, 11 MB (another agent's extracted copy, appeared ~22:21); treat the same way. Also check `v5_repro_zip.md`/`v5` dirs are verify-only, not package payload.
  - Consider adding `results/verify/*_repro_zip/extracted/` (or the whole extracted dirs) to `.gitignore` or deleting them before commit; each round currently re-adds ~400 files / ~10 MB of duplicated zip content.
- Untracked optional/stray (decide explicitly, not required by submission): `report/notes/paper_scout_arch.md`, `report/notes/paper_scout_circuit.md` (literature survey notes; contain 2021–2025 citation years, not template dates), `report/polish_prose.py` (one-off helper).
- Untracked verification evidence (fine to commit if desired, small): `results/verify/*.md` (v3_*, v4_*, v4b_*, earlier audits), `results/verify/difftest2_summary.{json,md,txt}`, `fingerprints_*.md`, `hidden21/` (80 files, 301 KB), `hidden22/` (13 files, 116 KB), `vcs_final/` (9 files, 116 KB), `zip_repro_lab21/` (4), `zip_repro_lab22/` (3), and (after this audit) `results/verify/v4b_cross2.md`. `results/verify/given_files_integrity.md`, `assets_sanity.md`, `cleanroom21_final/`, `cleanroom22_final/` are already tracked and unchanged.
- Ignored by `.gitignore`: `*.vcd` — note `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/*.vcd` (4 files) are ignored, so the extracted submission tree in git would lack VCDs while the tracked `submission/Lab2_Report_team12.zip` contains them (acceptable since zip is authoritative; force-add only if extracted-tree VCDs must be versioned). `report/__pycache__/` ignored. No `build/`, `csrc/`, `xcelium.d/`, `simv*` present in workspace.
- Large/stray check: largest untracked non-extracted file is ~95 KB (`difftest2_summary.json`) or 80 KB `hidden21` script; no untracked file > 2 MB except the extracted PDFs inside `*_repro_zip/extracted/`. **No `_tmp_report.txt`, `_tmp*`, `*.tmp`, `*.bak`, `*.orig` files exist anywhere in the workspace or in git history** (`find` + `git log --all --name-only` checked). No `report/Lab2_Report_teamXX.pdf` or old `submission/Lab2_Report_teamXX*` remain.

## 6. Dates / years

- All artifact dates are 2026-12-16: PDF creation 2026-12-16T14:15:38Z/14:15:39; HTML/report text only `2026-12-16`; `manifest.json generated_utc 2026-12-16T14:15:51Z`; `GIVEN_SUPPORT_NOTES.txt 2026-12-16T14:15:50Z`; all 23 `run_manifest.json` `created_utc` = `20261216T…`; VCD `$date` = Dec 16 2026; sim logs = Dec 16 2026; notes/design notes = 2026-12-16; git commits all 2026-12-16.
- No 2024/2025 template leftovers in report, README, notes, configs, or zip payload (only numeric value "2025 cycles" in `lab2_1/configs/pipe-combo/sim_cases.csv`/`sim_summary.json`, a cycle count, not a year; `paper_scout_*.md` untracked notes cite 2018–2025 publication years legitimately).

---

## Issue list by severity

### BLOCKER
- None.

### MAJOR
- None.

### MINOR

**MINOR-1 — Report §4.3 undercounts lab2_1 non-doc given files (22 vs 23).**
- Where: `report/lab2_report.html` (line 157), `report/Lab2_Report_team12.pdf` p.12, and its source `report/build_report.py:441` (not present in zip `README.txt`).
- Text: "lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）…、lab2_2 的 14 个给定文件".
- Raw fact: `lab2/lab2_1` and original package contain **25** non-test_progs/non-golden given files: `README.md`, `DSE_AREA.md` + **23 non-doc** (`.gitignore, Makefile, run_tests.sh, sys_defs.vh, dse/{core_area.v,dse.py,dse_lib.py,ideal_clock.sdc,rtl.f,synth_area.tcl}, run/{common.py,run_tests.py}, testbench/{mem.v,testbench.sv}, tools/{assemble.py,original_test_hashes.json,program_images.json,assembler/{gas-alpha,objdump-alpha,vs-asm}}, verilog/{regfile.v,icache.v,cachemem.v}`). Using the same counting basis as lab2_2 ("14 个给定文件" includes its `README.md`, `DSE_AREA.md`, `.gitignore`) lab2_1 would be 25 given (23 non-doc); the stated "22" matches neither. Low impact (all hashes verified identical); fix prose to "23 个非文档给定文件" or "25 个给定文件（含 2 个说明文档）" on next report rebuild.

**MINOR-2 — Notes claim a 32-line/256 B I-cache; actual RTL and report are 128 lines/1024 B.**
- Where: `report/notes/lab21_case_cpi_analysis.md:30` ("I-cache 32 行 × 8 B … `ICACHE_IDX_BITS=5`"), `:103` ("32 行=64 条指令"), `:162` ("559 行≫32 行缓存"), `:181` ("远超 32 行缓存"), `:295` ("给定 32×8B I-cache"); `report/notes/cpi_analysis.py:47` (`ICACHE_LINES = 32 # 32 x 8 B = 256 B (icache.v: ICACHE_IDX_BITS=5)`).
- Raw fact: `lab2/lab2_1/verilog/icache.v` uses `assign {current_tag, current_index} = proc2Icache_addr[31:3]` with `current_index[6:0]` (7 index bits → 128 lines) and `cachemem.v` is `cachemem128x64` (`data[127:0]`, 128×8 B = 1024 B, 256 instructions); the `ICACHE_IDX_BITS=5` macro in `icache.v` is declared but never used in the logic. Report §2.2/§2.4 correctly says "icache 128 行×8 B 直接映射（cachemem128x64）".
- Impact: notes only (not in zip/report); `cpi_analysis.py` output is not numerically affected because its fetch model uses only `MISS_COST=6` and instruction count (ICACHE_LINES is unused), and both scripts exit 0. But cache-residency reasoning in the note (e.g., "32 行=64 条指令") contradicts the report/RTL. Fix notes/comment only.

### NOTE

**NOTE-1 — Frozen lab2_2 variant RTL header comments contradict their own P_OC/P_K defaults (do not edit RTL).**
- `configs/lab2_2/P_OC2_TK2/conv_accel.v:10` (zip copy same): "default 2*3 = 6 multipliers"; actual `P_OC=2` (L23), `P_K=2` (L24) → 4.
- `configs/lab2_2/P_OC3_TK9/conv_accel.v:10` (zip copy same): "default 2*3 = 6 multipliers"; actual `P_OC=3` (L23), `P_K=9` (L24) → 27.
- `P_OC3_TK2:10` "2*3 = 6" is numerically right (2×3=6, order swapped); `P_OC3_TK3:10` (3×3=9), `P_OC3_TK5:10` (5×3=15), `P_OC3_TK2_OVL` header consistent.
- Already documented in `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (V1 + addendum: RTL intentionally kept byte-identical to simulated/synthesized versions). Report §3.5 lists the correct 4 and 27. No RTL edit recommended.

**NOTE-2 — `EVIDENCE_OPTIONAL/waveforms/README.txt` (and `results/vcd/README.txt`) small inaccuracies.**
- Lists `report/assets/wave_lab21_mem.png` as `506560 (2400 x 1813 px, 150 dpi)`; actual PNG IHDR is **2400 x 1812** (and PDF page 8 embedded image is 2400x1812).
- Lists `report/vcd_plot_lab21.py 34737 (791 lines)`; actual current file is **34,804 B** (791 lines).
- File-size list omits `lab22_C03.vcd` (present in `EVIDENCE_OPTIONAL/waveforms/` and `results/vcd/`, 736,564 B) and does not mention that it came from the **VCS** run (`$version Synopsys VCS Q-2020.03-SP2-7_Full64`, `$date Wed Dec 16 12:48:33 2026`, matching `EVIDENCE_OPTIONAL/lab2_2/vcs_check/sim_C03_waves.log`), while the README title/header describes only lab2_1 Xcelium waveforms. Cosmetic documentation gaps; raw waveform/caption values were verified against the VCD (stalls 846/940, handshake cycle 1973).

**NOTE-3 — Dangling "表 2.3" cross-reference in the 22:15 report.**
- `report/lab2_report.html` / PDF p.1: "fn 位（含 IR[1:0]，表 2.3 中记作 fn2）" (also in `report/build_report.py:327`). No table in the report carries a "表 2.3" label (only 图 2-1…3-4 are numbered; the §2.3 root-cause table is unnumbered and appears on PDF p.2–p.3). Minor reader-facing prose nit; does not affect facts (the `fn2` term is defined in that §2.3 table).

**NOTE-4 — Historical/label staleness in notes headers and `git_inventory.md`.**
- `report/notes/git_inventory.md` is explicitly self-labeled as a 20:58 snapshot with later annotations, and its packaging item was updated to final (4,147,553 B / 399 entries / 1,967,218 B), but its body still lists: latest commit `332d447` (actual HEAD `64e7afc`), ignored VCDs "7 files, 6,077,943 B" (actual 16 ignored `*.vcd` files: 4 `results/vcd` + 4 `submission/.../waveforms` + 8 in v3/v4 extracted, ≈14.5 MB total), tracked PNG sizes from HEAD (299,269 / 276,063 / 171,223 / 76,108 / 74,831 / 74,499 vs current 478,083 / 506,560 / 288,173 / 76,108 / 84,984 / 78,957), and "未运行 git，当前 git 状态未复核".
- `compliance_checklist.md:3` and `git_inventory.md:5,68` and `repro_guide.md:4` still carry "终态更新 21:45" timestamps (packaging numbers inside are the final 22:15 values); `compliance_checklist.md:3` has awkward "zip 已于 终版 重建". No contradiction of final numbers remains.

**NOTE-5 — Build/finalization timing & commit hygiene.**
- Final artifacts were rebuilt at 22:15:39–22:15:51 (PDF/HTML/zip/README/GIVEN notes + extracted `submission/` tree, verified in sync), notes at 22:16:08, but `report/build_report.py` mtime is 22:17:39 (newer than the packaged HTML/PDF by ~2 min). Spot-check of prose string literals in current `build_report.py` found no text absent from the packaged HTML, so it appears output-compatible, but before committing confirm no further report/script edits are pending; if any, rebuild PDF/HTML/zip together.
- Git commit: exclude the extracted `*_repro_zip` directories listed in §5 (stale/duplicate, ~793–1,200 files, ~20–30 MB); they are the only problematic untracked contents. Also note `.gitignore` `*.vcd` excludes the 4 VCDs in the extracted `submission/.../waveforms/` (they remain inside the tracked zip). No temp files (`_tmp_report.txt` etc.) exist.

---

## Bottom line

The FINAL submission package (`submission/Lab2_Report_team12.zip`, 399 entries, 4,147,553 B, sha256 `1cca8bff…df44f52`) is self-consistent and matches raw results, README, PDF (12 pages) and HTML: all numbers (148,249.8/2.824732, 141,910.8, 33,151.4, 3.160133088038037, 1710, 150,303, Pareto 7/8), config lists, paths, manifest hashes (397/397), dates (2026-12-16), and reproduction commands check out. Remaining items are documentation nits (MINOR-1 report given-file count 22 vs 23; MINOR-2 notes' 32-line I-cache claim vs actual 128-line RTL/report) plus NOTE-level comment/README/history staleness and git commit exclusions (extracted `*_repro_zip` dirs).
