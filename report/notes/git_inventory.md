# Git Inventory — Lab 2 Submission & Push

Snapshot (read-only): 2026-12-16 20:58:55 +08:00 (12:58:55 UTC), immediately before writing this file.
Repo: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab` — no git write commands were run; no source files modified. Counts exclude this file itself.
> 说明（终态复核 21:45）：本文件主体为 20:58:55 的历史快照（文件数/大小/untracked 列表等未更新）；其中与最终提交包矛盾的条目已就地标注或更新（见 §3 相关条目与 §4 第 4 条）。未运行 git，当前 git 状态未复核。

## 1. Repo overview
- Branch/remote: `main`; `origin` fetch/push = `git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`.
- Latest commits (`git log --oneline --decorate`):
  - `332d447` (`HEAD -> main, origin/main`) feat(lab2): DSE variants, verification evidence (VCS/cleanroom/audit/difftest), waveforms, report generator
  - `520a059` feat(lab2_1): 5-stage Alpha-subset CPU RTL passes 56/56 tests (mean CPI 3.160)
  - `dbbe69f` chore: enforce LF line endings in repo
  - `351dc15` chore: import lab2 materials (excluding golden_result) and lab-demo counter
- Tracking: local `origin/main` ref also points to `332d447`; `git branch -vv` shows no ahead/behind. Another agent committed during this inventory; confirm actual GitHub state before pushing (only local refs inspected).
- Tracked: 584 files in index (580 present on disk, 4 deleted-unstaged), 17.06 MiB present. `git count-objects -vH`: 277 loose (3.00 MiB), 169 in-pack, 1 pack (6.55 MiB), garbage 0.
- `.gitattributes`: `* text=auto eol=lf`; PNG/JPG/PDF binary. (Given support RTL `cachemem.v`, `icache.v`, `regfile.v` are CRLF on disk but LF/clean in git.)

## 2. Read-only status snapshot
`git status --short -uall`: 1 modified, 4 deleted (tracked), 14 untracked, 7 ignored on disk.

| Top-level dir | Modified (M) | Deleted (D) | Untracked | Ignored |
|---|---:|---:|---:|---:|
| configs | 1 | 0 | 0 | 0 |
| report | 0 | 4 | 2 | 0 |
| results | 0 | 0 | 12 | 4 |
| submission | 0 | 0 | 0 | 3 |
| lab2 / lab-demo / root | 0 | 0 | 0 | 0 |
| **Total** | **1** | **4** | **14** | **7** |

Tracked changes still in the worktree (uncommitted):
- `M configs/lab2_1/pipe-earlyld/pipeline.v` — +3/-3 lines: moves `dmem_eff_command/addr/data` wire declarations above first use (compile-order fix for the early-load DSE variant). Worktree SHA-256 `b52d33ab...` vs HEAD `e8236c1e...`. Not the final lab2_1 baseline; validate or revert before commit.
- `D report/assets/_crop_branch_left.png`, `_crop_mem_left.png`, `_crop_mem_low.png`, `_crop_mem_right.png` — 4 temp crop PNGs tracked in `332d447`, now removed from worktree (report cleanup). Stage deletions if unreferenced, else restore.
- Final RTL is clean: all six authored `lab2/lab2_1/verilog/` modules match `results/lab2_1/rtl_pipe-fwd/`; `lab2/lab2_2/src/conv_accel.v` is clean with `P_OC=1`.

## 3. Ignored / large-file check
- `git check-ignore -v` confirms: `lab2/lab2_1/golden_result/...` -> `.gitignore:12:lab2/lab2_1/golden_result/`; `build/...` -> `lab2/lab2_1/.gitignore:1` / `lab2/lab2_2/.gitignore:1:/build/` (root `.gitignore:2:build/` covers elsewhere); `*.vcd` -> `.gitignore:5`; `__pycache__/` line 3; `*.pyc` line 4; `csrc/` line 6; `*.daidir/` line 7; `xcelium.d/` line 8; `simv*` line 9. No `build/`, `golden_result/`, `csrc/`, `*.daidir/`, `xcelium.d/`, `simv*`, or `__pycache__` tree exists on disk now.
- Ignored on disk: 7 files, 6,077,943 B (5.80 MiB), all `*.vcd`; keep all ignored: `results/vcd/{lab21_04-branch 1,447,607; lab21_05-loop 1,181,835; lab22_C03 736,564; lab21_12-copy 263,883}` plus 3 duplicates under `submission/Lab2_Report_teamXX/EVIDENCE_OPTIONAL/waveforms/` (same sizes for 04-branch, C03, 12-copy). The duplicates sit inside the stale `submission/` package.（历史：旧 `submission/Lab2_Report_teamXX/` 已移除，最终包为 终版 生成的 `submission/Lab2_Report_team12.zip`。）
- Top untracked files at snapshot (only 14 exist; all small text, no untracked binary, none > 40 KB; recommendation: **track** as DSE/audit evidence, then re-scan):

| Bytes | Path | Rec |
|---:|---|---|
| 39,691 | `results/lab2_2/lint_report.md` | track |
| 32,939 | `results/lab2_2/audit_variants.md` | track |
| 16,119 | `report/notes/cpi_analysis.py` | track |
| 12,059 | `results/lab2_1/dse_iter-mul8/timing.rpt` | track |
| 5,576 | `results/vcd/README.txt` | track |
| 3,577 | `report/collect_dse.py` | track |
| 3,350 | `results/lab2_1/dse_serial/run_manifest.json` | track |
| 3,348 | `results/lab2_1/dse_pipe-nohaz/run_manifest.json` | track |
| 3,346 | `results/lab2_1/dse_iter-mul1/run_manifest.json` | track |
| 3,346 | `results/lab2_1/dse_iter-mul8/run_manifest.json` | track |
| 1,389 | `results/lab2_2/dse_P_OC3_TK5/run_manifest.json` | track |
| 1,380 | `results/lab2_1/dse_iter-mul8/area.rpt` | track |
| 878 | `results/lab2_1/dse_iter-mul8/summary.json` | track |
| 431 | `results/lab2_1/dse_iter-mul8/summary.csv` | track |

- Already tracked binary/generated risk:
  - `lab2/lab2_2/ref/Eyeriss.pdf` 5,421,809 B (5.17 MiB) is the only file > 5 MiB in the repo (pre-existing from `351dc15`, already in history); no new/untracked file > 5 MiB. Pre-existing tool binaries `gas-alpha` (2,510,497 B) and `objdump-alpha` (2,238,969 B) are also tracked.
  - `report/Lab2_Report_teamXX.pdf` 1,466,078 B (1.40 MiB, tracked in `332d447`) — **历史**：该文件已不存在；最终交付为 `report/Lab2_Report_team12.pdf`（终版，1,967,591 B）。
  - `submission/Lab2_Report_teamXX.zip` 432,007 B — **历史**：旧 teamXX 压缩包/目录已移除；当前为 `submission/Lab2_Report_team12.zip`（4,147,943 B，终版，399 条目）。原建议的 `submission/*.zip` ignore 规则仍可参考。
  - 6 tracked report PNGs: 299,269 (`lab22_wave_C03.png`), 276,063 (`wave_lab21_mem.png`), 171,223 (`wave_lab21_branch.png`), 76,108 (`fig_lab21_cpi_cases.png`), 74,831 (`fig_lab22_pareto.png`), 74,499 (`fig_lab21_pareto.png`) — keep tracked if referenced. The 4 `_crop_*` PNGs (147,384 B total) are deleted in worktree; keep deleted.
- Suggested `.gitignore` additions (NOT applied): `submission/*.zip`; optionally ignore the generated `submission/Lab2_Report_teamXX/` output too if treated as a build artifact (already-tracked files need `git rm -r --cached`). Current VCD/pycache rules already work; do not add `golden_result`/`build` exceptions.

## 4. Pre-commit / push checklist for caller (NOT executed)
1. RTL baseline already restored: all six authored `lab2/lab2_1/verilog/` modules match `results/lab2_1/rtl_pipe-fwd/` (`pipeline.v` 19,005 B, SHA `03b0386f...`; no longer the 18,007 B `pipe-nofwd` variant `7755ae25...`). If later edits disturb it, restore the six modules from the snapshot: `for f in if_stage.v id_stage.v ex_stage.v mem_stage.v wb_stage.v pipeline.v; do cp results/lab2_1/rtl_pipe-fwd/$f lab2/lab2_1/verilog/$f; done`.
2. Verified `lab2/lab2_2/src/conv_accel.v`: line 19 is `parameter integer P_OC   = 1`; SHA `760e008e...` matches `configs/lab2_2/P_OC1/conv_accel.v` and `results/lab2_2/rtl_P_OC1/conv_accel.v` (clean/tracked). Keep.
3. Resolve worktree edits before staging: validate/synthesize `configs/lab2_1/pipe-earlyld/pipeline.v` (+3/-3 wire move) and commit with matching evidence, or revert; stage the 4 `_crop_*` PNG deletions if intended. Re-scan first — other agents are still adding DSE files (this inventory note will add one more untracked file).
4. **提交包（终态更新 21:45）**：原 20:58 快照中的 `submission/Lab2_Report_teamXX/PENDING.txt` 与旧 zip 已不存在（旧 teamXX 目录/压缩包及 `report/Lab2_Report_teamXX.pdf` 均已移除）。当前交付为 `submission/Lab2_Report_team12.zip`（4,147,943 B，终版，399 条目）及 `submission/Lab2_Report_team12/`：含 `Lab2_Report_team12.pdf`（1,967,591 B，与 `report/` 同名 PDF sha256 一致）、lab2_1 14 个配置、lab2_2 9 个配置、`MANIFEST.txt`、`manifest.json`（`pending=[]`）、无 `PENDING.txt`。原“PENDING 包不可作为最终提交”的问题已消解。
5. Stage and review only intended changes: `git add -A` (or explicit paths), then `git status --short`, `git diff --cached --stat`, `git diff --cached --check`. Confirm no `lab2_1/verilog` drift, no VCD/force-added `*.vcd`, no new > 5 MiB binary, and no local-path leaks such as the MANIFEST examples.
6. Commit and push after review: `git commit -m "..."` then `git push origin main` (non-force). Local `main` == local `origin/main` at `332d447`; if no cleanup commit is made there is nothing new to push locally, otherwise only new cleanup commit(s) push. Finish with `git log --oneline --decorate -n 2` and `git status --short`.

## 5. File count / size by top-level dir (snapshot; excludes this file)
| Top-level dir | Tracked (index) | Deleted tracked | Untracked | Ignored | On-disk files | Tracked KB (present) | On-disk MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| `.gitignore`, `.gitattributes` | 2 | 0 | 0 | 0 | 2 | 0.2 | 0.00 |
| `configs/` | 113 | 0 | 0 | 0 | 113 | 551.1 | 0.54 |
| `lab-demo/` | 3 | 0 | 0 | 0 | 3 | 4.1 | 0.00 |
| `lab2/` | 159 | 0 | 0 | 0 | 159 | 11,557.3 | 11.29 |
| `report/` | 19 | 4 | 2 | 0 | 17 | 2,591.8 | 2.55 |
| `results/` | 153 | 0 | 12 | 4 | 169 | 1,483.0 | 5.01 |
| `submission/` | 135 | 0 | 0 | 3 | 138 | 1,279.2 | 3.58 |
| **Total** | **584** | **4** | **14** | **7** | **601** | **17,466.7** | **22.98** |

Totals use unrounded bytes: tracked present 17.06 MiB + untracked 124.4 KiB + ignored 5.80 MiB = 22.98 MiB on disk. On-disk files = 580 tracked-present + 14 untracked + 7 ignored; the 4 deleted-unstaged tracked files account for the 584 index entries.
