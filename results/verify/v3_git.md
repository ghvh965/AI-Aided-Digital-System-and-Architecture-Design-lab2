# v3 Git Readiness Audit — Lab 2 final commit/push (team12)

- Audit type: **READ-ONLY** (only read-only git commands were run; the only file written is this report).
- Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Repo HEAD: `64e7afc feat(lab2): final DSE results (14 CPU + 9 conv configs), team12 report PDF and submission package; verification evidence`
- Snapshot time (UTC): **2026-12-16T13:45:21Z** (local 21:45:21, UTC+8)
- **Live-write warning**: wave-3 agents were still writing during this audit. Between 13:42Z and 13:45Z, `report/notes/compliance_checklist.md` (21:44:59), `report/notes/repro_guide.md` (21:45:xx), `results/verify/v3_htmlpdf.md` (21:44:01), `results/verify/_tmp_report.txt` (21:44:07), `results/verify/v3_repro_zip/*` (21:45:10), `papers/*` (21:44:02–20) and `report/build_report.py` (21:43:16) all changed or appeared. All counts below are a snapshot at 13:45:21Z; **re-run `git status --short` immediately before committing.**

---

## 0. Verdict

**READY WITH NOTES**

- All three required final artifacts exist and match the expected SHA-256 exactly.
- Branch `main` == `origin/main` (0 ahead / 0 behind); committer identity is set; remote is SSH.
- No secrets, no tracked junk, no broken symlinks, no stale old-team submissions.
- 3 things must be handled with the *explicit* add scope below (do **not** use `git add -A` / `git add .`):
  1. `results/verify/_tmp_report.txt` — temp file, not ignored, would be swept in.
  2. `papers/` — 2.1 MB third-party arXiv PDF + extracted text, unrelated to the deliverable.
  3. `results/verify/v3_repro_zip/extracted/` — 394-file / 5.2 MiB duplicate of the tracked zip, still being written.
- **1 HIGH-priority note (provenance drift, not a hash failure)**: `report/build_report.py` (mtime 21:43:16) is **newer** than `report/lab2_report.html` (21:40:05) and `report/Lab2_Report_team12.pdf` (21:40:06), and already contains report-numbers-audit fixes (D2 `P_OC3_TK5` wording, D3 `MUL_CYCLES`/EX-occupancy wording, 2-decimal Δ% formatting) that are **not** in the committed HTML/PDF. See §5.3 / §8.

---

## 1. Git state (read-only commands)

| Command | Result |
|---|---|
| `git status --short` | 16 modified (tracked) + untracked (list in §2); see below |
| `git log --oneline -8` | `64e7afc` final DSE/PDF/package · `332d447` DSE variants + verification evidence · `520a059` lab2_1 CPU 56/56 · `dbbe69f` enforce LF · `351dc15` import lab2 materials (excluding golden_result) + lab-demo (5 commits total) |
| `git remote -v` | `origin git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git` (fetch + push, SSH) |
| `git diff --stat HEAD` | 16 files changed, 296 insertions(+), 168 deletions(-) |
| `git ls-files \| wc -l` | **962** tracked files |
| `git count-objects -vH` | count 482, size 7.59 MiB; in-pack 169; size-pack 6.55 MiB; packs 1; prune-packable 0; **garbage 0** |
| branch tracking | `* main 64e7afc [origin/main]`; `git rev-list --left-right --count origin/main...HEAD` → **0 0** (in sync; the whole diff is uncommitted work) |
| `git config user.name / user.email` | `ghvh965` / `3347108601@qq.com` — both from `C:/Users/DELL/.gitconfig` (global, **not** repo-local); `core.autocrlf=true` from system gitconfig |

### 1.1 What the next commit would contain (worktree only; index is clean)

**Modified tracked files (16)** — all intentional, all text diffs reviewed:

| # | Path | Change | Purpose |
|---|---|---|---|
| 1 | `configs/lab2_1/pipe-combo/design_note.md` | +5/−3 | fill in Genus result (148,249.758 µm², 32,996 cells, +12.356 ns MET) replacing "synthesis not run" |
| 2 | `report/Lab2_Report_team12.pdf` | Bin 1,559,561 → 1,569,913 B | final 12-page report (14 lab2_1 + 9 lab2_2 configs) |
| 3 | `report/build_report.py` | 78 lines | report generator: prose polish + table fixes (see §5.3 drift) |
| 4 | `report/lab2_report.html` | 59 lines | regenerated HTML matching the new PDF |
| 5 | `report/notes/compliance_checklist.md` | 39+/39− | checklist refreshed to final state (all ✅ / one ⚠️ A03) |
| 6 | `report/notes/cpi_analysis.py` | 1 line | fix case name `03-mult-add_short.s` → `00-mult-add_short.s` (KeyError fix) |
| 7 | `report/notes/lab21_case_cpi_analysis.md` | 2 lines | same case-name fix (2 tables) |
| 8 | `report/notes/repro_guide.md` | 67 lines | upgrade snapshot → terminal state, `teamXX` → `team12` |
| 9 | `report/package_submission.py` | +6 | add `EVIDENCE_OPTIONAL/<lab>/cleanroom_repro` tree |
| 10 | `results/lab2_2/audit_report.md` | +17 | post-audit addendum (DSE sweep complete, hidden22 test) |
| 11 | `submission/Lab2_Report_team12.zip` | Bin 3,159,799 → 3,197,746 B | rebuilt package (394 entries) |
| 12 | `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_report.md` | +17 | same addendum, packaged copy |
| 13 | `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` | Bin → 1,569,913 B | PDF inside package (sha256 == `report/` PDF) |
| 14 | `submission/Lab2_Report_team12/MANIFEST.txt` | 32 lines | regenerated manifest |
| 15 | `submission/Lab2_Report_team12/lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` | 2 lines | regenerated given-support note |
| 16 | `submission/Lab2_Report_team12/manifest.json` | 95 lines | regenerated JSON manifest (+25 `cleanroom_repro` refs) |

**Untracked (538 files, 8.25 MiB raw at snapshot; 393 of them are `v3_repro_zip`)** — see §2.

Header of the next commit would be: 16 modified + up to 538 new files; after applying the recommended exclusions in §9, it is **16 modified + 140 new files ≈ 1.0 MiB**, total new tracked footprint ≈ 1.0 MiB (predominantly the 0.9 MiB wave-3 audit `*.md`/JSON).

---

## 2. Untracked / modified inventory

### 2.1 Untracked summary by path (non-ignored; from `git ls-files --others --exclude-standard`)

| Path | Files | Bytes | Type / purpose | Verdict |
|---|---:|---:|---|---|
| `configs/lab2_1/pipe-fwd/*.v` | 9 | 39,957 | 6 student modules + cachemem/icache/regfile; byte-identical to tracked `results/lab2_1/rtl_pipe-fwd/*.v` (verified 9/9 `cmp` SAME) | optional — harmless, redundant; include or skip |
| `report/polish_prose.py` | 1 | 19,107 | one-shot prose-polish migration script (see §6) | optional — include as provenance |
| `report/notes/paper_scout_arch.md` | 1 | 24,738 | literature note (MAESTRO/architecture review), workspace note, not in zip | optional — workspace note |
| `papers/maestro_micro2019_arxiv1805.02566.pdf` | 1 | 2,046,135 | downloaded third-party arXiv paper | **EXCLUDE** |
| `papers/maestro_text.txt` | 1 | 98,004 | extracted text of that paper | **EXCLUDE** |
| `results/verify/_tmp_report.txt` | 1 | 27,568 | **temp** dump of report text (mtime 21:44:07) | **EXCLUDE (junk)** |
| `results/verify/*.md/.json/.txt` (top level, audit reports) | 17 | ~372 KB | wave-3 audit reports: `difftest2_summary.{json,md,txt}`, `fingerprints_lab21/22.md`, `git_final_audit.md`, `notes_consistency_audit.md`, `pareto_recompute.md`, `pdf_check.md`, `report_content_audit.md`, `report_numbers_audit.md`, `rtl_review_final_lab21/22.md`, `v3_htmlpdf.md`, `zip_audit.md`, `zip_lab21_configs_audit.md`, `zip_lab22_configs_audit.md` | include (all ≤ 92 KB) |
| `results/verify/hidden21/` | 80 | 100,874 | hidden-test harness: `isa_ref.py`, `run_hidden.py`, `verify_hidden.py`, `verify_results.json`, `hidden_report.md`, `progs/*.s` (9), `mems/*.mem` (9), `logs/<case>/{console,sim}.log+metrics.json+memory.out+writeback.out` (45), `logs/_build/*` (12: assembler/compile logs + `summary_node.json`) | include (text only, tiny); `logs/_build/` is log output only — no binaries/csrc/simv |
| `results/verify/hidden22/` | 13 | 81,871 | hidden conv tests: `golden.py`, `tb_hidden.sv`, `run_cases.sh`, `run.log` (26,909 B), `hidden_report.md`, `logs/*.log` (8) | include |
| `results/verify/vcs_final/` | 9 | 97,313 | VCS cross-check evidence: `README.txt`, `compare_lab21.py`, `lab2_1/{cases.csv,summary.json(65,993),compile_console.log,run_tests_stdout.log}`, `lab2_2/{compile.log,make_vcs_stdout.log,sim.log}` | include |
| `results/verify/zip_repro_lab21/` | 4 | 81,462 | clean-room repro from unpacked zip (lab2_1): `README.txt`, `cases.csv`, `summary.json`, `zipcheck.log` | include |
| `results/verify/zip_repro_lab22/` | 3 | 15,025 | clean-room repro (lab2_2): `README.txt`, `sim.log`, `xrun_full.log` | include |
| `results/verify/v3_repro_zip/` | 393 | 5.26 MiB | `extracted/` = **full 394-file extraction of the tracked zip** (incl. PDF 1.57 MB, 6 PNGs, 4 VCDs(ignored), 390 non-ignored files = 5.19 MiB) + 3 fresh repro outputs (`lab2_1_cases.csv`, `lab2_1_sim_tail.log`, `lab2_1_summary.json`, 69 KB, 21:45:10) | **EXCLUDE `extracted/`** (duplicate blob); the 3 top-level outputs are optional/optional-defer |
| `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/` | 3 | 76 KB | `README.txt` (6,898), `cases.csv` (2,780), `summary.json` (66,222) — new packaged evidence, already in zip + manifest | **include** (keeps `submission/` tree == zip) |
| `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/` | 2 | 11 KB | `README.txt` (7,012), `sim.log` (4,330) — in zip + manifest | **include** |
| **Total** | **538** | **8.25 MiB** | | after exclusions: **145 − 5 = 140 files, ≈ 1.0 MiB** |

### 2.2 Junk / temp / backup scan (whole worktree, excl. `.git`)

`find` for `*.tmp *.bak _tmp* __pycache__ *.pyc node_modules .DS_Store Thumbs.db *.orig *~ *.swp desktop.ini *.log.old` → **0 hits** in worktree, **0 hits** in tracked files.
Tracked-file scan for `__pycache__/node_modules/simv/csrc/*.daidir/*.o/*.pyc/*.bak/*.tmp` → **0 hits**.
Only temp-ish artifact found: **`results/verify/_tmp_report.txt`** (untracked, not ignored by current `.gitignore` → would be swept by `git add -A`). Exclude it (or add `_tmp*` to `.gitignore`).
No stray screenshots: images are only the 6 intentional report figures (3 tracked in `report/assets/` + 6 in `EVIDENCE_OPTIONAL/report_assets/`) and the 4 waveform VCDs (ignored, present in staging + zip by design).
Build output dirs: none tracked; `results/verify/hidden21/logs/_build/` contains text logs only (no `csrc/`, `simv*`, `.daidir`, binaries). Acceptable as evidence.

### 2.3 Large files (> 5 MB)

| File | Size | Status | Note |
|---|---:|---|---|
| `lab2/lab2_2/ref/Eyeriss.pdf` | 5,421,809 B (5.17 MiB) | **tracked** (since initial import `351dc15`) | course-provided reference paper, part of the given package — pre-existing, far below GitHub's 100 MB limit; no action required (could be moved to LFS but not for this submission) |

- Untracked files > 5 MB: **none** (largest untracked: `report` copy inside `v3_repro_zip/extracted` 1,569,913 B; `papers/*.pdf` 2,046,135 B < 5 MB).
- Ignored `*.vcd` (not committed by design): `results/vcd/` and `submission/.../waveforms/` — 1,447,607 / 1,181,675 / 263,724 / 736,564 B each (identical sets in both dirs; README.txt 5,576 B is the only tracked file in `results/vcd/`). These 4 VCDs are inside the tracked zip, so waveform evidence is archived; the staging-dir copies stay untracked-ignored (documented, not a defect).
- Tracked set: 962 files, 25.05 MiB total. Largest tracked: zip 3.20 MB, `gas-alpha` 2.51 MB, `objdump-alpha` 2.24 MB, PDFs 1.57 MB ×2, `cuDNN.pdf` 291 KB, `Winograd.pdf` 155 KB, 6 PNGs (76–299 KB each).

### 2.4 Secret / credential scan (tracked + untracked text files, 1,403 candidates)

Patterns: `BEGIN (OPENSSH|RSA|EC|DSA|PGP) PRIVATE KEY`, `ghp_…`, `github_pat_…`, `AKIA[0-9A-Z]{16}`, `password=`, `passwd=`, `secret=`, `api_key=`, `token="…"`, `-----BEGIN CERTIFICATE-----`.
**Actual hits: 0.** The single regex match was `results/verify/git_final_audit.md:179`, which is the audit's own pattern table documenting a scan — self-reference, not a secret. Filename scan (`.env`, `id_rsa*`, `id_ed25519*`, `*.pem`, `*.p12`, `*.pfx`, `*.key`, `.ssh/`, `credentials*`, `token.json`, `.netrc`, `htpasswd`) → **0 hits** (tracked and untracked).

Benign strings worth knowing (not secrets, do not flag):
- `s2400012891@10.129.70.17` — appears in `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/README.txt:4` (and report §4.2); intentional student ID + node, per task.
- Windows local paths `C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab` and `C:/Users/DELL/Downloads/lab2/lab2` appear in `submission/.../manifest.json` (`workspace`, `original_package_dir`), `submission/.../MANIFEST.txt` header, several `EVIDENCE_OPTIONAL/**/README.txt`, `report/package_submission.py:47`, `results/verify/difftest2_summary.md:59`. No secrets; just local-path exposure — acceptable for a private course repo.
- No `golden_result` directory exists anywhere in the workspace (it lives in `Downloads`), and no tracked/untracked file is named `golden_result*` → nothing accidentally committed from the course golden data.

---

## 3. `.gitignore`, `.gitattributes`, EOL, symlinks

`.gitignore` (198 B):
```
build/
__pycache__/
*.pyc
*.vcd
csrc/
*.daidir/
xcelium.d/
simv*
lab2/lab2_1/golden_result/
```
`.gitattributes` (58 B):
```
* text=auto eol=lf
*.png binary
*.jpg binary
*.pdf binary
```

- **EOL safety: OK.** Repo already has commit `dbbe69f` "chore: enforce LF line endings in repo". `git ls-files --eol` shows **0 tracked text blobs with CRLF/mixed in the index** (all `i/lf` or `i/-text`). Working copies of 9 modified text files (`configs/lab2_1/pipe-combo/design_note.md`, `report/build_report.py`, `report/lab2_report.html`, `report/notes/*.{py,md}`, `report/package_submission.py`, `results/lab2_2/audit_report.md`, `submission/.../audit_report.md`, plus `compliance_checklist.md`, `repro_guide.md`) currently have CRLF on disk (editors on Windows); `git diff` prints the standard "CRLF will be replaced by LF" warning and the committed blobs will be LF. This is a normalization only — **not** corruption: `.v`, `.py`, `.html`, `.md` content is plain text with no byte-significant CR; no `.v`/`.py` blob is currently CRLF in HEAD, and `git diff` renders clean, line-based diffs. `core.autocrlf=true` (system) is subordinated to the attributes (`eol=lf` wins). `.zip`/`.vcd` are not declared binary but git detects binary (diff shows `Bin`, no text conversion) — the "CRLF" flags on `.zip`/`.pdf` in a naive grep are binary false positives; `.pdf` is explicitly `binary`, `.zip` is auto-detected.
- **Files needing `binary` that are missing it:** only cosmetic (`.zip`). No action needed.
- **Symlinks: none.** `find -type l` → 0; `git ls-files -s | awk '$1=="120000"'` → 0. `lab2/lab2_1/golden_result` does not exist in the worktree at all (not tracked, not a broken symlink) and is ignored proactively by `.gitignore`. No junction/symlink risk.
- Ignored-but-present: 8 `*.vcd` (see §2.3). `git status --ignored` shows nothing else ignored.

---

## 4. Repo size, largest tracked files, stale-submission duplicates

- `.git` = **16 MB** (pack 6.55 MiB + 482 loose objects 7.59 MiB, 0 garbage; `git gc` not needed but would shrink loose objects slightly). Working tree (excl. `.git`) ≈ 41.5 MiB tracked-content + 8.25 MiB untracked. Tracked content 25.05 MiB. Well within normal limits.
- Largest tracked files (top 12): zip 3,197,746 · `gas-alpha` 2,510,497 · `objdump-alpha` 2,238,969 · `report/…pdf` 1,569,913 · `submission/…/…pdf` 1,569,913 · `lab22_wave_C03.png` 299,269 ×2 · `wave_lab21_mem.png` 276,063 ×2 · `03-mult-add-parallel.s` 212,542 · `wave_lab21_branch.png` 171,223 ×2 · (then `Winograd.pdf` 155,322, `manifest.json` 132,820, `MANIFEST.txt` 86,019, `Eyeriss.pdf` 5,421,809 as the only >5 MB). The pairs are the `report/assets/` ↔ `EVIDENCE_OPTIONAL/report_assets/` mirror (expected).
- **Old submissions: none remain.** `submission/` contains only `Lab2_Report_team12/` and `Lab2_Report_team12.zip`. No `Lab2_Report_teamXX*` anywhere (`find -iname '*team[0-9][0-9]*'` → only `team12`); no tracked path matching `team[0-9]` other than `team12`; no `*_old*` / `*report*v1*` / `*final*v1*` files. `report/` contains only the current PDF (`21:40`), `lab2_report.html` (`21:40`), 6 PNGs (all 20:51–21:40), and the generator scripts (`build_report.py`, `collect_dse.py`, `finalize.py`, `package_submission.py`, `polish_prose.py`, `vcd_plot_lab21/22.py`). `report/notes/` = 12 workspace notes (not submitted). Compliance checklist R02/Z01/Z03 confirm the old `teamXX` files were already removed before this audit.
- Content duplicates that exist by design: `report/` PDF == `submission/.../PDF` == zip entry (same sha256); 6 report PNGs mirrored into `EVIDENCE_OPTIONAL/report_assets/`; `results/verify/cleanroom21_final/cases.csv` == new `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/cases.csv` (summary.json/README.txt differ — the new ones are the terminal versions); tracked `cleanroom22_final/{README.txt,sim.log}` differ from the new `lab2_2/cleanroom_repro/` versions (older snapshot). None are "old submissions"; leave as is.
- The only *unwanted* duplication is the untracked `results/verify/v3_repro_zip/extracted/` (394 files, 5.2 MiB, byte-mirror of the zip) — exclude from the commit (§9).

---

## 5. Final artifacts: existence, hashes, staging, verify dir

### 5.1 Required hashes — all three MATCH at snapshot 13:45:21Z (re-checked at 13:42, 13:44:20, 13:45:21)

| Artifact | Size | Expected sha256 | Measured sha256 | Result |
|---|---:|---|---|---|
| `report/Lab2_Report_team12.pdf` | 1,569,913 | `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` | `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97` | **PASS** |
| `report/lab2_report.html` | 36,532 | `e217cd65bd2db53454ce07ffba4ac6a207cc6bb9c8ddd92c96bf00f9d03846b7` | `e217cd65bd2db53454ce07ffba4ac6a207cc6bb9c8ddd92c96bf00f9d03846b7` | **PASS** |
| `submission/Lab2_Report_team12.zip` | 3,197,746 | `00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255` | `00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255` | **PASS** |
| `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` (in-package copy) | 1,569,913 | == report PDF | `4dd36978…df97` | **PASS** |

`unzip -tq` → "No errors detected". 12 pages per `v3_htmlpdf.md`.

### 5.2 Staging dir `submission/Lab2_Report_team12/` vs zip

- **394 files, all timestamped 21:40** (single packaging run; no stale-timestamp files).
- `unzip -Z1` (paths with top dir stripped, files only) **diff vs `find` of staging dir = empty → exact 1:1 match** (zip == staging, nothing extra, nothing missing).
- `manifest.json`: 392 hash entries → **392 checked, 0 missing in staging, 0 hash mismatches, 0 size mismatches, 0 staging files unlisted** (394 − 2 self-excluded manifests = 392). `pending: []`, `totals: {payload_files: 392, payload_bytes: 8855490, pending_items: 0}`, `generated_utc: 2026-12-16T13:40:34Z`, `policy.vcd_max_bytes: 5242880`, `notes` documents the `pipe-nofwd` baseline fill.
- No `PENDING.txt`, no placeholder files (a `find` for `PENDING*`/`*placeholder*` in `submission/`+`report/` → none; `MANIFEST.txt` mentions the word "PENDING.txt" once, only in the layout legend).
- No build/temp artifacts in zip: the only `*.log` entries are evidence logs (`EVIDENCE_OPTIONAL/lab2_2/{cleanroom_repro,vcs_check}/…`, `lab2_2/configs/*/sim.log`); the only `*.vcd` are the 4 waveforms; **0** `__pycache__/.pyc/_build/csrc/simv/.daidir/build/` entries.
- Zip top layout: `Lab2_Report_team12/{Lab2_Report_team12.pdf, MANIFEST.txt, manifest.json, lab2_1/{rtl,configs/14}, lab2_2/{rtl,configs/9}, EVIDENCE_OPTIONAL/{lab2_1,lab2_2,report_assets,waveforms}}` — consistent with report §4.1.

### 5.3 `results/verify/` and the `v3_*` files (snapshot 13:45:21Z)

- **Previously tracked in `results/verify/`** (committed in `332d447`/`64e7afc`): only `assets_sanity.md`, `given_files_integrity.md`, `cleanroom21_final/` (3 files), `cleanroom22_final/` (3 files). **There are no tracked `v3_*` files yet** — the v3 wave is entirely untracked, so this commit is where it enters the repo.
- **`v3_*` present now: 1 file + 1 dir**
  - `results/verify/v3_htmlpdf.md` — 15,983 B, 21:44:01 (HTML↔PDF parity: PASS, 12 pages, exact text parity; 2 MINOR: one table lacks thead/tbody, `<img>` without `alt`).
  - `results/verify/v3_repro_zip/` — created 21:42:14, **still growing** (last write 21:45:10): `extracted/Lab2_Report_team12/…` 394 files (5.19 MiB non-ignored; 4 `.vcd` ignored by `*.vcd`) **plus** 3 fresh top-level outputs `lab2_1_cases.csv` (2,837 B), `lab2_1_sim_tail.log` (704 B), `lab2_1_summary.json` (65,823 B). Likely more `lab2_2_*` outputs will appear.
- **Other untracked wave-3 audit files in `results/verify/` (17 top-level + 5 evidence dirs):** `difftest2_summary.json` (91,458) / `.md` (8,836, 21:36) / `.txt` (20,473); `fingerprints_lab21.md` (14,609), `fingerprints_lab22.md` (20,451); `git_final_audit.md` (25,418, 21:35); `notes_consistency_audit.md` (32,644); `pareto_recompute.md` (18,365); `pdf_check.md` (10,270); `report_content_audit.md` (30,339); `report_numbers_audit.md` (25,755, 21:42:11); `rtl_review_final_lab21.md` (25,830), `rtl_review_final_lab22.md` (29,102); `zip_audit.md` (16,078); `zip_lab21_configs_audit.md` (12,837); `zip_lab22_configs_audit.md` (19,140); plus dirs `hidden21/` (80 files), `hidden22/` (13), `vcs_final/` (9), `zip_repro_lab21/` (4), `zip_repro_lab22/` (3). Counts: **17 audit files + 109 evidence-dir files = 126 files ≈ 1.08 MB** (plus temp `_tmp_report.txt` to exclude).
- Two of the wave-3 audit files are already **stale snapshots** (they describe an intermediate state; not blocking, but they will be committed as-is):
  - `zip_lab21_configs_audit.md` line 34 says "workspace `configs/` has no pipe-fwd dir" — `configs/lab2_1/pipe-fwd/` now exists (created 21:35, byte-identical to `results/lab2_1/rtl_pipe-fwd/`, which is what the zip used anyway, so the zip content is unaffected).
  - `git_final_audit.md` (21:35) predates the 21:40 rebuild of PDF/zip/manifest and the `compliance_checklist.md`/`repro_guide.md` refresh.
- `scripts`/`README` under `results/verify/vcs_final/`, `zip_repro_lab21/`, `zip_repro_lab22/`, `hidden21/`, `hidden22/` are all small text/Python; only the `v3_repro_zip/extracted` tree contains binaries (PDF/PNG).

### 5.4 Generator drift (HIGH note)

| Evidence | Value |
|---|---|
| `report/build_report.py` mtime | **21:43:16** (41,853 B) |
| `report/lab2_report.html` mtime | 21:40:05 (36,532 B) |
| `report/Lab2_Report_team12.pdf` mtime | 21:40:06 (1,569,913 B) |
| old marker in HTML | `MULQ 64 拍` present (1×), `64/MUL_BITS 拍` present (1×) — the D3 wording |
| new marker in `.py` | `MUL_CYCLES=64 次迭代（MULQ 在 EX 占 66 拍）` present (1×), `MUL_CYCLES` 6× |
| D2 fix in `.py` | `P_OC3_TK5` description now "第 2 步 4 个有效抽头 + 1 个越界抽头掩码为 0" |
| D1 (dominance claim) | HTML still contains `同时支配了它们`; `.py` no longer contains it and does not yet contain the replacement → **fix partially applied** |
| D4 (OVL backpressure note) | `OVL 例外` absent from both `.py` and HTML → not applied yet |
| Δ% formatting | `.py` now formats deltas with 2 decimals (`-100,2)`, 4 places); the 21:40 HTML/PDF were rendered with 1 decimal |

Consequence: with the hashes frozen at the expected values (21:40 artifacts), the committed `build_report.py` **does not reproduce** the committed HTML/PDF (it would emit the corrected iter-mul/`P_OC3_TK5` descriptions, 2-decimal Δ%, `<thead>/<tbody>` on both DSE tables, and the partially applied D1 edit). `v3_htmlpdf.md` (21:44) audits the 21:40 pair and confirms HTML↔PDF parity, so the pair itself is internally consistent — the mismatch is only *source vs output*. Rebuilding now would change `lab2_report.html` and `Lab2_Report_team12.pdf` hashes (away from the expected ones) and would also require re-running `package_submission.py` → new zip hash + new manifest → another round of manifest/zip audits. **Decision needed before commit** (see §8 R1).

---

## 6. `report/polish_prose.py` and `report/notes` stale items

- `report/polish_prose.py` (19,107 B, untracked, mtime 21:33): shebang `#!/usr/bin/env python3`, docstring "Apply a hand-written prose polish pass to report/build_report.py (de-AI-tone rewrite)". It opens `Path(__file__).resolve().parent / "build_report.py"`, applies ~20 `(old, new)` HTML-paragraph replacements, prints `MISS:` for any pair whose old text is not found, then writes the file back (UTF-8).
  - **No absolute paths, no temp/backup references, no `tempfile`/`/tmp`/`TEMP`/`AppData`/`Downloads`, no `.bak`, no `_tmp`.** (`grep -nE 'C:\\|/Users/|/tmp|AppData|Downloads|tempfile|TEMP|_tmp|\.bak'` → only the line-1 shebang matches the `^#!` part of the pattern.)
  - **Safe to commit** as a provenance/migration record; it is a one-shot helper (its edits are already baked into `build_report.py`: `grep -c 'Lab 2 分两部分'` → 1 in both `.py` and `.html`). Note: re-running it now would print `MISS` for every pair and rewrite `build_report.py` unchanged (idempotent no-op) — mildly misleading as a "live" tool, and it is not part of the build pipeline (`build_report.py`/`package_submission.py` do not import it). Optional to include; excluding it loses nothing.
- `report/notes/` (12 tracked files, workspace notes only) — **not submitted**: the zip contains no notes other than `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`; staging dir likewise; `package_submission.py` only packs `report/assets` + docs. Verified: `unzip -Z1 | grep -i notes` → 1 hit (`GIVEN_SUPPORT_NOTES.txt`).
  - Known stale notes (all workspace-only, none in the zip): `lab21_dse_analysis.md` still says "8 synthesized / 5 待补", `lab22_dse_analysis.md` "7/9 synthesized / 2 待补", both superseded by the final 14/9 results; `lab21_case_cpi_analysis.md` line 253 still claims no missing configs (pipe-combo absent from its §4 table — pre-existing, only the case-name typo was fixed here); "I-cache 32 行" inaccuracy flagged in `report_numbers_audit.md` §7; `lab21_dse_analysis.md` says `dse_pipe-fwd` has no `area.rpt` (now exists).
  - `notes_consistency_audit.md` already documents these; `compliance_checklist.md` and `repro_guide.md` were refreshed to the terminal state at 21:44–21:45. Nothing in `report/notes/` affects the submitted artifacts — just report.

---

## 7. Commit identity and remote

- `git config user.name` → `ghvh965`; `git config user.email` → `3347108601@qq.com`. `git config --show-origin` shows both come from **`C:/Users/DELL/.gitconfig` (global)**; the repo-local config has no `user.*` entries. That is sufficient for commits — no action needed (optional: set a GitHub noreply email for privacy, or `git config --local` to pin identity to this repo).
- Remote (fetch + push): `git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git` — **SSH**, so `git push` will use the SSH key, not HTTPS credentials. (This audit did not contact the network; read-only local commands only.)
- `core.autocrlf=true` from system gitconfig; overridden by `.gitattributes` `eol=lf`. `core.symlinks=false`, `core.ignorecase=true` (Windows) — fine for this repo (no symlinks, no case-colliding names observed).

---

## 8. Risks / notes register

| ID | Severity | Item | Detail | Recommended action |
|---|---|---|---|---|
| R1 | **HIGH (pre-push)** | Generator drift: `build_report.py` (21:43:16) newer than HTML/PDF (21:40) | Source contains D2/D3 fixes, 2-decimal Δ% formatting, partial D1 edit that the frozen PDF/HTML lack; rebuilding changes the expected hashes of HTML+PDF and therefore the zip/manifest | Either (a) rebuild `build_report.py` → HTML → PDF → `package_submission.py` → zip, then **update the expected hashes** and re-run manifest/zip/htmlpdf audits, or (b) treat the 21:40 PDF/HTML as final and hold `build_report.py` at the revision that produced them. Do not commit the drifted `.py` alongside the frozen artifacts without recording which is authoritative. Re-read `report_numbers_audit.md` §5–§6 for the exact D1–D4 fixes. |
| R2 | MEDIUM | `results/verify/_tmp_report.txt` (27,568 B) is untracked and **not ignored** | `git add -A` / `git add .` would commit a temp file | Exclude it; optionally add `_tmp*` to `.gitignore` |
| R3 | MEDIUM | `results/verify/v3_repro_zip/extracted/` = full zip extraction (394 files, 5.19 MiB non-ignored, incl. PDF+PNGs) | Pure duplicate of the tracked zip; doubles the historical blobs (git does delta-compress, but repo size grows ~2 MiB pack); still being written at snapshot | Exclude `extracted/`; decide on the 3 (soon more) top-level `v3_repro_zip/*` repro outputs — either include only those or defer the whole dir to a follow-up commit once the agent finishes |
| R4 | MEDIUM | `papers/` (2,046,135 B arXiv PDF + 98,004 B txt) | Third-party paper, unrelated to deliverable, licensing/size; created 21:44 by a literature agent | Exclude (and add `papers/` to `.gitignore`) |
| R5 | LOW | Live writes in progress | `compliance_checklist.md`, `repro_guide.md`, `v3_repro_zip/*`, possibly more `v3_*.md` were modified after this snapshot (21:44–21:45) | Re-run `git status --short`, `sha256sum` of the 3 artifacts and the manifest check immediately before `git add`; expect the untracked list to grow |
| R6 | LOW | `configs/lab2_1/pipe-fwd/` (9 files) duplicates tracked `results/lab2_1/rtl_pipe-fwd/` byte-for-byte | Redundant but harmless; brings workspace `configs/` in line with `compliance_checklist.md` A03 ("14 groups incl. pipe-fwd") | Include (recommended, makes the checklist true) or skip |
| R7 | LOW | `results/verify/zip_lab21_configs_audit.md` / `git_final_audit.md` are stale snapshots (21:35) | Reference pre-rebuild state ("no pipe-fwd dir", old zip sizes) | Accept as point-in-time audit artifacts (they state their snapshot), or refresh before commit; not blocking |
| R8 | LOW | Local absolute paths & student ID in committed artifacts | `C:/Users/DELL/…` in `manifest.json`, `MANIFEST.txt`, several `README.txt`, `package_submission.py:47`; `s2400012891@10.129.70.17` in cleanroom README (intentional per §4.2) | No secrets; acceptable for a private course repo. No action. |
| R9 | LOW | `*.vcd` ignored while `EVIDENCE_OPTIONAL/waveforms/*.vcd` exist in staging dir + zip | After a fresh clone, the staging dir lacks the 4 VCDs (they live inside the tracked zip); `results/vcd/README.txt` is tracked, its VCDs are not | Intentional per `.gitignore`; note in hand-off. No action unless the course wants raw VCDs in git too (would add ~3.6 MB) |
| R10 | INFO | `user.name/user.email` are global | Not repo-local | Optional `git config --local` to pin |
| R11 | INFO | `lab2/lab2_2/ref/Eyeriss.pdf` 5.42 MB tracked | Pre-existing course material from initial import | No action |
| R12 | INFO | `report/notes/*` stale analysis snapshots | Workspace-only, never packaged | No action |

---

## 9. Recommended exact `git add` scope

Run from the workspace root. **Do not use `git add -A`, `git add .`, or `git add results/verify`** (they would pull in `_tmp_report.txt`, `v3_repro_zip/extracted/`, `papers/`).

**Include — modified tracked files (16):**
```bash
git add -- \
  configs/lab2_1/pipe-combo/design_note.md \
  report/Lab2_Report_team12.pdf \
  report/build_report.py \
  report/lab2_report.html \
  report/notes/compliance_checklist.md \
  report/notes/cpi_analysis.py \
  report/notes/lab21_case_cpi_analysis.md \
  report/notes/repro_guide.md \
  report/package_submission.py \
  results/lab2_2/audit_report.md \
  submission/Lab2_Report_team12.zip \
  submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/audit_report.md \
  submission/Lab2_Report_team12/Lab2_Report_team12.pdf \
  submission/Lab2_Report_team12/MANIFEST.txt \
  submission/Lab2_Report_team12/lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt \
  submission/Lab2_Report_team12/manifest.json
```
(`report/build_report.py` only once R1 is resolved; if held back, drop that one path.)

**Include — new untracked files/dirs (recommended set):**
```bash
git add -- \
  configs/lab2_1/pipe-fwd \
  report/polish_prose.py \
  report/notes/paper_scout_arch.md \
  submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro \
  submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro \
  results/verify/difftest2_summary.json \
  results/verify/difftest2_summary.md \
  results/verify/difftest2_summary.txt \
  results/verify/fingerprints_lab21.md \
  results/verify/fingerprints_lab22.md \
  results/verify/git_final_audit.md \
  results/verify/notes_consistency_audit.md \
  results/verify/pareto_recompute.md \
  results/verify/pdf_check.md \
  results/verify/report_content_audit.md \
  results/verify/report_numbers_audit.md \
  results/verify/rtl_review_final_lab21.md \
  results/verify/rtl_review_final_lab22.md \
  results/verify/v3_htmlpdf.md \
  results/verify/v3_git.md \
  results/verify/zip_audit.md \
  results/verify/zip_lab21_configs_audit.md \
  results/verify/zip_lab22_configs_audit.md \
  results/verify/hidden21 \
  results/verify/hidden22 \
  results/verify/vcs_final \
  results/verify/zip_repro_lab21 \
  results/verify/zip_repro_lab22
```
Optional (only if you want the fresh zip-repro outputs): `results/verify/v3_repro_zip/lab2_1_cases.csv results/verify/v3_repro_zip/lab2_1_sim_tail.log results/verify/v3_repro_zip/lab2_1_summary.json` — added individually, **never** the whole `v3_repro_zip/` dir.

**Exclude (must NOT be staged):**
- `results/verify/_tmp_report.txt` (temp)
- `papers/` (third-party PDF + text)
- `results/verify/v3_repro_zip/extracted/` (394-file duplicate of the tracked zip, 5.19 MiB)
- Any further `_tmp*` / `*.bak` / new scratch files that appear before commit (R5)

**Suggested `.gitignore` additions (not applied by this read-only audit):**
```
_tmp*
papers/
results/verify/v3_repro_zip/extracted/
```
(Optional, for evidence-freezing: `results/verify/v3_repro_zip/` in full if the repro outputs are not meant to be committed.)

**Scope math after exclusions:** 16 modified + 140 new files ≈ 1.0 MiB of new content (largest new files: `difftest2_summary.json` 91,458 B; `hidden21` 80 files/100,874 B; `hidden22` 13 files/81,871 B; `vcs_final` 9 files/97,313 B; `zip_repro_lab21` 4 files/81,462 B; `cleanroom_repro` 5 files/87,242 B). Projected repo state: 962 tracked → **1,102 tracked files**; tracked content 25.05 → ≈ 26.1 MiB; `.git` 16 MB → ≈ 17–18 MB after commit (no large blobs added).

**Post-add verification (read-only) before commit:**
1. `git status --short` → only the intended paths staged; nothing under `papers/`, no `_tmp_report.txt`, no `v3_repro_zip/extracted/`.
2. `sha256sum report/Lab2_Report_team12.pdf report/lab2_report.html submission/Lab2_Report_team12.zip` → still `4dd36978…df97`, `e217cd65…46b7`, `00081f14…2255`.
3. `git diff --cached --stat` → 16 modified + 140 new.
4. `git diff --cached | grep -c 'PRIVATE KEY\|ghp_\|AKIA'` → 0 (only the audit-doc regex lines should be visible, and only in added `.md` text).
5. After commit: `git push origin main` (SSH remote, main tracks `origin/main`, currently 0 ahead / 0 behind).

---

## Appendix A — Exact untracked file list at snapshot 13:45:21Z (145 entries, excluding the 393 files under `results/verify/v3_repro_zip/`)

```
configs/lab2_1/pipe-fwd/cachemem.v
configs/lab2_1/pipe-fwd/ex_stage.v
configs/lab2_1/pipe-fwd/icache.v
configs/lab2_1/pipe-fwd/id_stage.v
configs/lab2_1/pipe-fwd/if_stage.v
configs/lab2_1/pipe-fwd/mem_stage.v
configs/lab2_1/pipe-fwd/pipeline.v
configs/lab2_1/pipe-fwd/regfile.v
configs/lab2_1/pipe-fwd/wb_stage.v
papers/maestro_micro2019_arxiv1805.02566.pdf
papers/maestro_text.txt
report/notes/paper_scout_arch.md
report/polish_prose.py
results/verify/_tmp_report.txt
results/verify/difftest2_summary.json
results/verify/difftest2_summary.md
results/verify/difftest2_summary.txt
results/verify/fingerprints_lab21.md
results/verify/fingerprints_lab22.md
results/verify/git_final_audit.md
results/verify/hidden21/hidden_report.md
results/verify/hidden21/isa_ref.py
results/verify/hidden21/logs/_build/asm_h01-ble.log
results/verify/hidden21/logs/_build/asm_h02-jmp.log
results/verify/hidden21/logs/_build/asm_h03-shift-edge.log
results/verify/hidden21/logs/_build/asm_h04-cmp-edge.log
results/verify/hidden21/logs/_build/asm_h05-mem-negdisp.log
results/verify/hidden21/logs/_build/asm_h06-pseudos.log
results/verify/hidden21/logs/_build/asm_h07-large-branch.log
results/verify/hidden21/logs/_build/asm_h08-illegal-ldah.log
results/verify/hidden21/logs/_build/asm_h09-illegal-cmoveq.log
results/verify/hidden21/logs/_build/compile.console.log
results/verify/hidden21/logs/_build/compile.log
results/verify/hidden21/logs/_build/summary_node.json
results/verify/hidden21/logs/h01-ble/console.log
results/verify/hidden21/logs/h01-ble/memory.out
results/verify/hidden21/logs/h01-ble/metrics.json
results/verify/hidden21/logs/h01-ble/sim.log
results/verify/hidden21/logs/h01-ble/writeback.out
results/verify/hidden21/logs/h02-jmp/console.log
results/verify/hidden21/logs/h02-jmp/memory.out
results/verify/hidden21/logs/h02-jmp/metrics.json
results/verify/hidden21/logs/h02-jmp/sim.log
results/verify/hidden21/logs/h02-jmp/writeback.out
results/verify/hidden21/logs/h03-shift-edge/console.log
results/verify/hidden21/logs/h03-shift-edge/memory.out
results/verify/hidden21/logs/h03-shift-edge/metrics.json
results/verify/hidden21/logs/h03-shift-edge/sim.log
results/verify/hidden21/logs/h03-shift-edge/writeback.out
results/verify/hidden21/logs/h04-cmp-edge/console.log
results/verify/hidden21/logs/h04-cmp-edge/memory.out
results/verify/hidden21/logs/h04-cmp-edge/metrics.json
results/verify/hidden21/logs/h04-cmp-edge/sim.log
results/verify/hidden21/logs/h04-cmp-edge/writeback.out
results/verify/hidden21/logs/h05-mem-negdisp/console.log
results/verify/hidden21/logs/h05-mem-negdisp/memory.out
results/verify/hidden21/logs/h05-mem-negdisp/metrics.json
results/verify/hidden21/logs/h05-mem-negdisp/sim.log
results/verify/hidden21/logs/h05-mem-negdisp/writeback.out
results/verify/hidden21/logs/h06-pseudos/console.log
results/verify/hidden21/logs/h06-pseudos/memory.out
results/verify/hidden21/logs/h06-pseudos/metrics.json
results/verify/hidden21/logs/h06-pseudos/sim.log
results/verify/hidden21/logs/h06-pseudos/writeback.out
results/verify/hidden21/logs/h07-large-branch/console.log
results/verify/hidden21/logs/h07-large-branch/memory.out
results/verify/hidden21/logs/h07-large-branch/metrics.json
results/verify/hidden21/logs/h07-large-branch/sim.log
results/verify/hidden21/logs/h07-large-branch/writeback.out
results/verify/hidden21/logs/h08-illegal-ldah/console.log
results/verify/hidden21/logs/h08-illegal-ldah/memory.out
results/verify/hidden21/logs/h08-illegal-ldah/metrics.json
results/verify/hidden21/logs/h08-illegal-ldah/sim.log
results/verify/hidden21/logs/h08-illegal-ldah/writeback.out
results/verify/hidden21/logs/h09-illegal-cmoveq/console.log
results/verify/hidden21/logs/h09-illegal-cmoveq/memory.out
results/verify/hidden21/logs/h09-illegal-cmoveq/metrics.json
results/verify/hidden21/logs/h09-illegal-cmoveq/sim.log
results/verify/hidden21/logs/h09-illegal-cmoveq/writeback.out
results/verify/hidden21/mems/h01-ble.mem
results/verify/hidden21/mems/h02-jmp.mem
results/verify/hidden21/mems/h03-shift-edge.mem
results/verify/hidden21/mems/h04-cmp-edge.mem
results/verify/hidden21/mems/h05-mem-negdisp.mem
results/verify/hidden21/mems/h06-pseudos.mem
results/verify/hidden21/mems/h07-large-branch.mem
results/verify/hidden21/mems/h08-illegal-ldah.mem
results/verify/hidden21/mems/h09-illegal-cmoveq.mem
results/verify/hidden21/progs/h01-ble.s
results/verify/hidden21/progs/h02-jmp.s
results/verify/hidden21/progs/h03-shift-edge.s
results/verify/hidden21/progs/h04-cmp-edge.s
results/verify/hidden21/progs/h05-mem-negdisp.s
results/verify/hidden21/progs/h06-pseudos.s
results/verify/hidden21/progs/h07-large-branch.s
results/verify/hidden21/progs/h08-illegal-ldah.s
results/verify/hidden21/progs/h09-illegal-cmoveq.s
results/verify/hidden21/run_hidden.py
results/verify/hidden21/verify_hidden.py
results/verify/hidden21/verify_results.json
results/verify/hidden22/golden.py
results/verify/hidden22/hidden_report.md
results/verify/hidden22/logs/a_1x1x1.log
results/verify/hidden22/logs/b_1d_row.log
results/verify/hidden22/logs/c_stride3.log
results/verify/hidden22/logs/d_pad2_outc2.log
results/verify/hidden22/logs/e_moderate.log
results/verify/hidden22/logs/e_moderate_bp.log
results/verify/hidden22/logs/f_tall_kernel.log
results/verify/hidden22/logs/g_outc3.log
results/verify/hidden22/run.log
results/verify/hidden22/run_cases.sh
results/verify/hidden22/tb_hidden.sv
results/verify/notes_consistency_audit.md
results/verify/pareto_recompute.md
results/verify/pdf_check.md
results/verify/report_content_audit.md
results/verify/report_numbers_audit.md
results/verify/rtl_review_final_lab21.md
results/verify/rtl_review_final_lab22.md
results/verify/v3_htmlpdf.md
results/verify/vcs_final/README.txt
results/verify/vcs_final/compare_lab21.py
results/verify/vcs_final/lab2_1/cases.csv
results/verify/vcs_final/lab2_1/compile_console.log
results/verify/vcs_final/lab2_1/run_tests_stdout.log
results/verify/vcs_final/lab2_1/summary.json
results/verify/vcs_final/lab2_2/compile.log
results/verify/vcs_final/lab2_2/make_vcs_stdout.log
results/verify/vcs_final/lab2_2/sim.log
results/verify/zip_audit.md
results/verify/zip_lab21_configs_audit.md
results/verify/zip_lab22_configs_audit.md
results/verify/zip_repro_lab21/README.txt
results/verify/zip_repro_lab21/cases.csv
results/verify/zip_repro_lab21/summary.json
results/verify/zip_repro_lab21/zipcheck.log
results/verify/zip_repro_lab22/README.txt
results/verify/zip_repro_lab22/sim.log
results/verify/zip_repro_lab22/xrun_full.log
submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/README.txt
submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/cases.csv
submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/summary.json
submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/README.txt
submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/sim.log
```

Plus, under `results/verify/v3_repro_zip/` (393 files, excluded from the recommended scope):
- `extracted/Lab2_Report_team12/**` — 390 non-ignored files (5.19 MiB) + 4 ignored `*.vcd`; exact mirror of `submission/Lab2_Report_team12.zip`.
- `lab2_1_cases.csv`, `lab2_1_sim_tail.log`, `lab2_1_summary.json` (69 KB combined; mtime 21:45:10, may still grow).

## Appendix B — Commands used (all read-only)

`git status --short`, `git status -sb`, `git status --ignored --short`, `git log --oneline -8`, `git log --oneline origin/main -1`, `git remote -v`, `git diff --stat HEAD`, `git diff -- <paths>`, `git ls-files`, `git ls-files --eol`, `git ls-files -s`, `git ls-files --others --exclude-standard`, `git ls-files --others --ignored --exclude-standard`, `git count-objects -vH`, `git branch -vv`, `git rev-parse --abbrev-ref --symbolic-full-name @{u}`, `git rev-list --left-right --count origin/main...HEAD`, `git config user.name|user.email|--local --list|--show-origin`, `sha256sum`, `unzip -l|-Z1|-tq|-p`, `find`, `ls`, `stat`, `du`, `cmp`, `grep`, and inline Python 3.14 for the manifest hash verification and the generator-drift literal check. No `git add/commit/push/reset/stash/clean/checkout`, no network access, no file modified other than this report.

---

## Addendum — late delta while this report was being written (snapshot 2026-12-16T13:46:38Z)

The wave-3 agents kept writing after the main snapshot (13:45:21Z). Everything below is a *delta*, all earlier findings and the verdict (**READY WITH NOTES**) stand, and the three required artifact hashes were re-checked and are **still exact** (`4dd36978…df97`, `e217cd65…46b7`, `00081f14…2255`).

- **Modified tracked files: 16 → 19.** Newly modified since 13:45:21Z (workspace notes only, none packaged in the zip):
  - `report/notes/git_inventory.md` (newly shown as modified)
  - `report/notes/lab21_dse_analysis.md` (171 lines changed — "待补" snapshot refreshed)
  - `report/notes/lab22_dse_analysis.md` (51 lines changed — same)
  - `report/notes/lab21_case_cpi_analysis.md` grew from 2 lines to 14 lines changed (pipe-combo row / stale-text fixes applied beyond the case-name typo)
- **Untracked: 538 → 543 files (8.5+ MiB).** New since the main snapshot:
  - `results/verify/v3_numbers.md` (18,948 B, 21:46:18)
  - `results/verify/v3_zip.md` (23,634 B, 21:46:18)
  - `results/verify/v3_repro_zip.md` (11,004 B, 21:46:28)
  - `results/verify/v3_repro_zip/lab2_2_sim_tail.log` (2,513 B, 21:46:15) → `v3_repro_zip/` now holds `extracted/` (394 files) + 4 top-level outputs (71 KB)
  - `results/verify/v3_git.md` (this report)
- **`v3_*` files in `results/verify/` at 13:46:38Z: 5 files + 1 dir** — `v3_git.md`, `v3_htmlpdf.md`, `v3_numbers.md`, `v3_repro_zip.md`, `v3_zip.md`, and `v3_repro_zip/` (394 non-ignored files + 4 ignored `.vcd`). Still none tracked. Expect this to keep growing until the wave-3 agents finish.
- **Add scope update**: also stage the 4 newly modified notes (`report/notes/git_inventory.md`, `lab21_dse_analysis.md`, `lab22_dse_analysis.md`, and the already-listed `lab21_case_cpi_analysis.md`) and the new `results/verify/v3_*.md` files (`v3_numbers.md`, `v3_zip.md`, `v3_repro_zip.md`, plus `v3_git.md` this report, and `v3_htmlpdf.md` already listed). Exclusions are unchanged: `results/verify/_tmp_report.txt`, `papers/`, `results/verify/v3_repro_zip/extracted/` (and, for now, the whole `results/verify/v3_repro_zip/` dir until the agent finishes).
- **Re-confirm before `git add`**: run `git status --short`, `sha256sum report/Lab2_Report_team12.pdf report/lab2_report.html submission/Lab2_Report_team12.zip`, and `git ls-files --others --exclude-standard results/verify | grep -E '^results/verify/v3_'` one last time; if `report/build_report.py` or any of the three artifacts changed again (R1/R5), resolve before committing.
