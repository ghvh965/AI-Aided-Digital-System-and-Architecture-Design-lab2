# Wave-5 Final Git Readiness Audit (`v5_git`)

- **Repo:** `C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab`
- **Branch:** `main` -> tracks `origin/main` (`git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`)
- **HEAD:** `64e7afc51682b69376af40bbea8529551e62a1e9` (`64e7afc`) == local `origin/main` == remote `refs/heads/main` (0 ahead / 0 behind; verified with `git ls-remote` in `GIT_TERMINAL_PROMPT=0` mode)
- **Snapshot window:** 2026-12-16 22:15-22:22 +0800 (14:15-14:22 UTC). Other agents were still writing under `results/verify/` (v5 repro logs appeared 22:18-22:19), so **re-run `git status --short` right before staging**.
- **Method / read-only guarantee:** only `git status`, `log`, `ls-remote`, `ls-files`, `rev-parse`, `rev-list`, `count-objects`, `diff`, `config`, `check-attr`, `hash-object` (no `-w`), `cat-file`, `add --dry-run`, `sha256sum`, `unzip`-via-Python, `diff -rq`, `find`. **No git write commands were run.** The only file written by this audit is `results/verify/v5_git.md`.

---

## 1. Verdict

**READY** - the working tree is in a commit-ready state subject to the guardrails below (use the explicit pathspec in section 3; never `git add -A` / `git add .`).

| Gate | Result |
|---|---|
| Final artifact hashes (PDF / HTML / ZIP) | **PASS** - all three match the designated final values |
| Submission zip == staging dir == `v5_repro_zip/extracted` | **PASS** - 399/399 entries SHA-256 identical, 0 mismatch / 0 missing / 0 extra |
| MUST-EXCLUDE extracted sandboxes | **PRESENT (1180 untracked files, ~18.6 MB)** -> must be excluded; `.gitignore` rule recommended (not yet applied) |
| Temp junk (`_tmp*`, `*.tmp`, `__pycache__`, `*.pyc`, `report/_*.py`, `*.bak`, `*.swp`, `.DS_Store`) | **NONE found** |
| Stray dirs (`paper-review-repro`) | **Outside this repo** (sibling dir `../paper-review-repro`, has its own `.git`); nothing matching inside the repo; no symlinks in index |
| Secrets in modified/untracked text | **0 real secrets** (only benign code identifiers and the pre-existing "passwordless ssh" note with an internal node address) |
| Huge files (>5 MB) among untracked/modified | **NONE** (largest untracked = 1.99 MB extracted PDF; largest working-tree file = tracked `lab2/lab2_2/ref/Eyeriss.pdf` 5.42 MB, pre-existing) |
| git user config | **PASS** - `ghvh965 <3347108601@qq.com>` from `C:/Users/DELL/.gitconfig` |
| CRLF vs `.gitattributes` | **Benign** - CRLF warnings on `git add` are expected; blobs are LF-normalized (matches existing repo convention) |

Guardrails / things to know before committing:

1. **Concurrent writes:** `results/verify/v5_repro_zip/` was being populated while this audit ran (logs at 22:18-22:19; `v5_repro_zip/lab2_1_*.{csv,log,json}` and `lab2_2_*.log` present; no `results/verify/v5_repro_zip.md` report yet). Take a last `git status --short` snapshot immediately before `git add` so late-arriving v5 evidence files are picked up in the same commit.
2. **`.gitignore` rule not applied:** this audit is read-only; the one-line addition in section 5 is recommended before staging (it is optional because the pathspec below already excludes the extracted dirs, but it protects against `git add -A` later and cuts `git status` noise from ~1377 to ~197 entries).
3. **`report/polish_prose.py` (untracked, 19 KB):** a one-off prose-rewrite patch script that has already been applied to `report/build_report.py`. It is referenced by no manifest/report. The recommended pathspec excludes it; add it explicitly if you want the edit provenance in history.
4. **Hash caveat for the HTML:** `report/lab2_report.html` on disk is CRLF and hashes to `d0405101...` (the designated value). Because `.gitattributes` has `* text=auto eol=lf`, the *blob* committed is the LF-normalized variant (`sha256 27caec5dafcc6d39f87d2fbf3ec0359426aab296f1fea8b1eec3ce42544c55fc`, 42611 B). This is consistent with every earlier commit (`HEAD:report/lab2_report.html` is LF). PDF, PNG and ZIP are stored byte-identical (auto-detected binary / `binary` attr), so their committed blobs match the final hashes exactly.
5. **Report content:** the stale "+1.68 ns" prose flagged by the lab2_2 config audit is already fixed in the final HTML (0 hits for `1.68 ns`, `0.521 ns` present), and the PDF/HTML/ZIP mtimes (22:15) confirm they were regenerated from the polished `build_report.py`.

---

## 2. Check details

### 2.1 `git status --short` (snapshot 2026-12-16T14:20Z / 22:20 +0800)

- `39` modified (tracked), `1377` untracked files (non-ignored, expanded with `-uall`), `20` ignored files on disk (all `*.vcd`).
- `git diff --check` -> exit 0 (no whitespace errors; only CRLF notices).
- No renames, no deletions, no staged entries.

### 2.2 Log / remote / branch

```
64e7afc 2026-12-16 21:31:33 +0800 ghvh965 <3347108601@qq.com> feat(lab2): final DSE results (14 CPU + 9 conv configs), team12 report PDF and submission package; verification evidence
332d447 2026-12-16 20:57:34 +0800 ghvh965 <3347108601@qq.com> feat(lab2): DSE variants, verification evidence (VCS/cleanroom/audit/difftest), waveforms, report generator
520a059 2026-12-16 20:25:52 +0800 ghvh965 <3347108601@qq.com> feat(lab2_1): 5-stage Alpha-subset CPU RTL passes 56/56 tests (mean CPI 3.160)
dbbe69f 2026-12-16 20:04:07 +0800 ghvh965 <3347108601@qq.com> chore: enforce LF line endings in repo
351dc15 2026-12-16 20:03:53 +0800 ghvh965 <3347108601@qq.com> chore: import lab2 materials (excluding golden_result) and lab-demo counter
```

- `remote.origin.url` = `git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git` (fetch + push).
- `origin/main` remote HEAD = `64e7afc...` -> push will be a fast-forward of one new commit; no force needed. No stashes.
- `git count-objects -vH`: 482 loose objects (7.59 MiB), 1 pack (6.55 MiB), `.git` dir = 16 MB on disk.

### 2.3 Final artifact hashes (all PASS)

| File | Size (B) | SHA-256 | Expected |
|---|---|---|---|
| `report/Lab2_Report_team12.pdf` | 1,967,218 | `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` | MATCH |
| `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` | 1,967,218 | `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` | MATCH (== report PDF) |
| `report/lab2_report.html` | 42,772 | `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f` | MATCH |
| `submission/Lab2_Report_team12.zip` | 4,147,553 | `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52` | MATCH |

Build order by mtime: HTML 22:15:37 -> PDF 22:15:39 -> ZIP 22:15:51 (+0800), all after the final `build_report.py` / `package_submission.py` edits (22:17 mtime on `build_report.py` is from a later CRLF/touch, content already reflected; hashes are the designated final ones).

### 2.4 Staging dir == ZIP == v5 extracted

- `submission/Lab2_Report_team12.zip`: 399 file entries, single top-level prefix `Lab2_Report_team12/`, 0 dir entries.
- `submission/Lab2_Report_team12/`: 399 files on disk. Per-entry SHA-256 comparison: **399 matching, 0 mismatched, 0 missing, 0 extra**.
- `results/verify/v5_repro_zip/extracted/Lab2_Report_team12/`: `diff -rq` against the staging dir -> exit 0, no differences.
- Git-tracked subset nuance (pre-existing, unchanged by this wave): of the 399 staging files, 385 are already tracked, 10 are untracked (will be added: `README.txt`, `EVIDENCE_OPTIONAL/lab2_{1,2}/audit_variants.md`, `EVIDENCE_OPTIONAL/lab2_{1,2}/cleanroom_repro/*` = 3+2 files, `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.{json,md}`) and **4 are ignored `*.vcd`** (`EVIDENCE_OPTIONAL/waveforms/lab{21_04-branch,21_05-loop,21_12-copy,22_C03}.vcd`). After the commit the staging tree in git will hold 395 files; the 4 VCDs live only on disk inside the zip. Do not `git add -f` them.

### 2.5 Modified tracked files - 39 total

| Group | Count | Notes |
|---|---|---|
| `report/` (root: PDF, HTML, `build_report.py`, `package_submission.py`, `vcd_plot_lab21.py`, `vcd_plot_lab22.py`) | 6 | PDF binary 1.56 -> 1.97 MB; HTML 134 lines changed; scripts reworked |
| `report/assets/` (5 PNGs: `fig_lab21_pareto`, `fig_lab22_pareto`, `lab22_wave_C03`, `wave_lab21_branch`, `wave_lab21_mem`) | 5 | regenerated waveforms/figures |
| `report/notes/` (`compliance_checklist.md`, `cpi_analysis.py`, `git_inventory.md`, `lab21_case_cpi_analysis.md`, `lab21_dse_analysis.md`, `lab22_dse_analysis.md`, `repro_guide.md`) | 7 | text |
| `configs/lab2_1/` (`pipe-alusub`, `pipe-combo`, `pipe-earlyld` `design_note.md`) | 3 | text |
| `results/lab2_1/` (`audit_report.md`, `audit_variants.md`) | 2 | text |
| `results/lab2_2/` (`audit_report.md`, `audit_variants.md`) | 2 | text |
| `results/vcd/README.txt` | 1 | text |
| `submission/Lab2_Report_team12.zip` | 1 | 3.16 -> 4.15 MB |
| `submission/Lab2_Report_team12/` (PDF, `MANIFEST.txt`, `manifest.json`, `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt`, `EVIDENCE_OPTIONAL/lab2_{1,2}/audit_report.md`, 5 `EVIDENCE_OPTIONAL/report_assets/*.png`, `EVIDENCE_OPTIONAL/waveforms/README.txt`) | 12 | text + binaries |

Diff totals: 39 files changed, 1373 insertions(+), 551 deletions(-); working-tree size of modified files = 11.75 MB.

### 2.6 Untracked files - 1377 total (197 outside extracted sandboxes, 1180 inside)

**Non-extracted (197 files, 2.41 MB) - all intended evidence / new sources:**

| Group | Count | Size |
|---|---|---|
| `results/verify/` top-level files (`v3_*.md` x16, `v4_*.md` x15, `v4b_*.md` x4, `git_final_audit.md`, `assets_sanity.md`-style md, `difftest2_summary.{json,md,txt}`, `fingerprints_lab2{1,2}.md`, `pareto_recompute.md`, `pdf_check.md`, `report_*_audit.md`, `notes_consistency_audit.md`, `rtl_review_final_lab2{1,2}.md`, `zip_*audit.md`, ...) | 52 | 1404.5 KB |
| `results/verify/hidden21/` (hidden-test harness: `run_hidden.py`, `verify_hidden.py`, `isa_ref.py`, progs, mem dumps, logs, `verify_results.json`, `hidden_report.md`) | 80 | 100.9 KB |
| `results/verify/hidden22/` | 13 | 81.9 KB |
| `results/verify/vcs_final/` (VCS cross-check summaries/logs) | 9 | 97.3 KB |
| `results/verify/zip_repro_lab21/` | 4 | 81.5 KB |
| `results/verify/zip_repro_lab22/` | 3 | 15.0 KB |
| `results/verify/v3_repro_zip/` non-extracted (`lab2_1_cases.csv`, `lab2_1_sim_tail.log`, `lab2_1_summary.json`, `lab2_2_sim_tail.log`) | 4 | 71.9 KB |
| `results/verify/v4_repro_zip/` non-extracted (same 4 names) | 4 | 70.6 KB |
| `results/verify/v5_repro_zip/` non-extracted (`lab2_1_cases.csv`, `lab2_1_full.log`, `lab2_1_sim_tail.log`, `lab2_1_summary.json`, `lab2_2_full.log`, `lab2_2_sim_tail.log`) | 6 | 79.7 KB |
| `configs/lab2_1/pipe-fwd/` (final baseline RTL: 9 `.v` files, closes the 13/14 config gap) | 9 | 40.0 KB |
| `report/notes/paper_scout_arch.md`, `paper_scout_circuit.md` | 2 | 74.8 KB |
| `report/polish_prose.py` (one-off prose patch script - see guardrail 3) | 1 | 19.1 KB |
| `submission/Lab2_Report_team12/` new files (`README.txt`; `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md`; `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/{README.txt,cases.csv,summary.json}`; `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.{json,md}`; `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md`; `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/{README.txt,sim.log}`) | 10 | 277.2 KB |

**Extracted sandboxes (1180 non-ignored files + 12 ignored `*.vcd`, ~18.6 MB) - MUST-EXCLUDE:**

| Dir | Untracked non-ignored | Ignored VCD | Size |
|---|---|---|---|
| `results/verify/v3_repro_zip/extracted/` | 390 | 4 | 5.44 MB |
| `results/verify/v4_repro_zip/extracted/` | 395 | 4 | 6.57 MB |
| `results/verify/v5_repro_zip/extracted/` | 395 | 4 | 6.56 MB |

**Ignored files on disk (20, none staged by the recommended pathspec):** 4 `results/vcd/*.vcd`; 4 `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/*.vcd`; 12 extracted-sandbox `*.vcd`. `lab2/lab2_1/golden_result/` rule exists in `.gitignore` but the directory is not on disk (0 files).

### 2.7 MUST-EXCLUDE list (verbatim)

```
results/verify/v3_repro_zip/extracted/
results/verify/v4_repro_zip/extracted/
results/verify/v5_repro_zip/extracted/
```

- No `_tmp*`, `*.tmp`, `__pycache__`, `*.pyc`, `*.bak`, `*~`, `*.swp`, `.DS_Store`, `Thumbs.db` anywhere in the worktree (excluding `.git`).
- No `report/_*.py` scratch scripts exist (`report/` contains only the 8 intended scripts + assets/notes/PDF/HTML).
- `git add --dry-run` with the pathspec in section 3 yields **234 paths and 0 paths containing `extracted`**; without the excludes it yields 1415 paths (i.e. the sandboxes would sneak in) - the excludes are load-bearing.
- `lab2/`, `lab-demo/`, `lab2/lab2_1/verilog/`, `lab2/lab2_2/` have **no** modified or untracked files -> nothing to add there.

### 2.8 Stray dirs

- `paper-review-repro`: confirmed to be `C:/Users/DELL/Documents/Qoder/2026-12-16/paper-review-repro` - a **sibling of the repo root, outside the git working tree**, with its own `.git`, `.gitignore`, `docs/`, `karimi_mult/`, `maestro_lite/`, `papers/`, `research/`. Nothing named `*paper-review*` exists inside the repo. No tracked or untracked symlinks (`git ls-files -s | grep ^120000` -> none).
- No other stray directories at repo root: only `.git/`, `configs/`, `lab-demo/`, `lab2/`, `report/`, `results/`, `submission/` plus tracked `.gitattributes` / `.gitignore`.

### 2.9 Secrets scan (modified + untracked text; extracted sandboxes, binaries and files >3 MB skipped)

Scanned 183+ text files (modified text + all untracked text outside the extracted sandboxes) for: password / passwd, secret, token / access_token / `ghp_` / `github_pat_`, api_key / `AKIA...`, `BEGIN ... PRIVATE KEY`, `sk-...`, AWS keys, `Bearer <long>`, `xox[baprs]-`, `ssh-rsa AAAA...`, `glpat-...`; plus suspicious filenames (`.env`, `id_rsa*`, `id_ed25519*`, `*.pem/.key/.p12/.pfx`, `credential*`, `htpasswd`, `token.json`, `.netrc`).

- **Suspicious filenames: 0.**
- **Hits outside `results/verify/*.md` (all benign):**
  - `report/vcd_plot_lab22.py:173,174,179` - `token` is a VCD timescale string parameter (`parse_timescale_ps(token)`).
  - `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/README.txt:4` - `Remote node: s2400012891@10.129.70.17 -p 11136 (passwordless ssh)` (key-based login note; internal XLab host:port, same class of info already present in ~18 tracked README/notes files per `git_final_audit.md` F4; no credential material).
- **Hits inside `results/verify/*.md` (self-referential):** 25 matches across `git_final_audit.md` (7), `v3_git.md` (7), `v3_zip.md` (4), `v4_git.md` (4), `v4_zip.md`, `v4b_evidence.md`, `pdf_check.md`, `v3_evidence.md` - these are the prior audits' own pattern tables / scan logs (e.g. the literal string `password|secret|token`), not secrets.
- **Real secrets: 0.**

### 2.10 `.gitignore` recommendation

Current root `.gitignore` (tracked, unmodified): `build/`, `__pycache__/`, `*.pyc`, `*.vcd`, `csrc/`, `*.daidir/`, `xcelium.d/`, `simv*`, `lab2/lab2_1/golden_result/`.

**Recommended addition (NOT applied - read-only audit):**

```gitignore
# derived zip-extraction sandboxes (verification scratch; re-extract from submission/Lab2_Report_team12.zip)
results/verify/*_repro_zip/extracted/
```

- Matches all three sandbox dirs (`v3/v4/v5_repro_zip/extracted/`) and any future `<name>_repro_zip/extracted/`; the `*` does not cross `/`, so it is scoped to `results/verify/`.
- Effect: untracked (non-ignored) entries drop from 1377 to ~197; `git status --short` becomes reviewable at a glance; `git add -A` becomes safe.
- Does **not** hide anything already wanted: the non-extracted per-run files in `results/verify/v{3,4,5}_repro_zip/` (summaries, tails, cases.csv) stay visible and get committed.
- Not needed / not recommended: `submission/*.zip` (the zip is a tracked deliverable), `golden_result` exceptions, `*.vcd` already covered.
- Note the `.gitignore` change itself is a tracked-file modification, so include `.gitignore` in the `git add` pathspec.

### 2.11 Commit size estimate

- Staged set with the recommended pathspec: **234 files** (39 modified + 195 new; `report/polish_prose.py` excluded).
- Raw working-tree bytes: **~14.13 MB** = binaries ~10.95 MB (zip 4.15 MB, 2x PDF 1.97 MB, 10x PNG ~2.93 MB) + text ~3.18 MB (LF-normalized slightly smaller).
- Compressed blob estimate (zlib -6): **~11.1 MB** (binaries ~10.0 MB, text ~1.06 MB); packfile after delta packing of the paired PNG/PDF copies: **~10.5-11 MB**.
- `.git` grows from 16 MB to roughly **26-27 MB**. ZERO new files >5 MB (largest added blob = `submission/Lab2_Report_team12.zip` 4.15 MB; largest untracked non-ignored = `difftest2_summary.json` 91 KB).
- Working tree totals after commit: ~15-16 MB of new/changed content on disk.

### 2.12 Line endings / `.gitattributes`

`.gitattributes`: `* text=auto eol=lf`, `*.png binary`, `*.jpg binary`, `*.pdf binary`. Global `core.autocrlf=true` (from `C:/Program Files/Git/etc/gitconfig`), local config has no autocrlf. Working copies of modified `.md/.py/.html/.txt` files are CRLF, so `git add` will print `CRLF will be replaced by LF` warnings - harmless, same as the previous commits.

| File | Stored in git as | Blob note |
|---|---|---|
| `report/Lab2_Report_team12.pdf`, `submission/.../Lab2_Report_team12.pdf` | raw (binary) | sha256 `777d9b17...` preserved in blob |
| `submission/Lab2_Report_team12.zip` | raw (auto-detected binary) | sha256 `1cca8bff...` preserved in blob |
| `report/assets/*.png`, `submission/.../report_assets/*.png` | raw (binary) | unchanged bytes |
| `report/lab2_report.html` | LF-normalized | blob sha256 `27caec5d...` (42611 B), worktree file stays `d0405101...` |
| `report/build_report.py`, `report/notes/*.md`, `results/**/*.md`, `submission/.../MANIFEST.txt` | LF-normalized (MANIFEST is already LF) | text |

### 2.13 git user config

- `user.name = ghvh965`, `user.email = 3347108601@qq.com` (origin: `C:/Users/DELL/.gitconfig`). Matches the author of all 5 existing commits.
- Local repo config: only `core.*`, `remote.origin.*`, `branch.main.*` (no local overrides).

---

## 3. Exact recommended commands (suggested - NOT executed by this audit)

### Step 0 (recommended, one-time): add the sandbox ignore rule

Append to `C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab/.gitignore`:

```gitignore
# derived zip-extraction sandboxes (verification scratch; re-extract from submission/Lab2_Report_team12.zip)
results/verify/*_repro_zip/extracted/
```

### Step 1: final snapshot (concurrent v5 repro may still be writing)

```bash
git status --short
git status --porcelain -uall | grep -c '_repro_zip/extracted/'   # expect 0 once .gitignore is updated
git ls-files --others --exclude-standard | grep '_repro_zip/extracted/'   # expect empty
git diff --stat | tail -3
```

### Step 2: stage with explicit pathspec (validated via `git add --dry-run`: 234 paths, 0 extracted)

```bash
git add -- \
  .gitignore \
  configs/lab2_1 \
  report \
  submission \
  results/lab2_1 \
  results/lab2_2 \
  results/vcd/README.txt \
  results/verify \
  ':(exclude)results/verify/v3_repro_zip/extracted' \
  ':(exclude)results/verify/v4_repro_zip/extracted' \
  ':(exclude)results/verify/v5_repro_zip/extracted' \
  ':(exclude)report/polish_prose.py'
```

- `configs/lab2_1` picks up the 3 modified `design_note.md` + the new `pipe-fwd/` RTL (9 files).
- `report` picks up PDF/HTML/assets/notes/scripts; `report/polish_prose.py` is excluded on purpose (drop the last `:(exclude)` line to include it as provenance; it is 19 KB).
- `lab2/` is intentionally absent (no changes).
- `':(exclude)...extracted'` pathspecs are belt-and-braces: even without Step 0 nothing under the three sandboxes is staged (dry-run confirmed 0 matches). Never use `git add -A`, `git add .`, or `git add -f` here.
- Expect CRLF->LF notices for ~20 text files; that is normal.

### Step 3: pre-commit verification

```bash
git status --short                                   # staged set should be 235 paths incl. .gitignore (39 M + 196 A)
git diff --cached --stat | tail -5
git diff --cached --name-only | grep -c '_repro_zip/extracted/'    # MUST be 0
git diff --cached --name-only | grep -Ei '_tmp|\.tmp$|__pycache__|\.pyc$|polish_prose|golden_result|\.vcd$'   # MUST be empty
git diff --cached --name-only | wc -l
git diff --cached --name-only -- 'lab2/*' 'lab-demo/*'              # MUST be empty
git diff --cached --check                            # whitespace check (expect clean)
# hash verification: working-tree files for the deliverables, blobs for binaries
sha256sum report/Lab2_Report_team12.pdf report/lab2_report.html submission/Lab2_Report_team12.zip
git cat-file blob :report/Lab2_Report_team12.pdf | sha256sum         # 777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c
git cat-file blob :submission/Lab2_Report_team12.zip | sha256sum     # 1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52
# NOTE: :report/lab2_report.html blob is LF-normalized (27caec5d...), not d0405101... - verify the on-disk HTML instead
diff -rq results/verify/v5_repro_zip/extracted/Lab2_Report_team12 submission/Lab2_Report_team12   # expect no output
```

### Step 4: commit (suggested message)

```bash
git commit -m "feat(lab2): finalize report/submission refresh (polished prose, 399-entry zip), add pipe-fwd config, v3-v5 verification evidence"
git log --oneline --decorate -n 2
```

### Step 5: push (fast-forward, non-force)

```bash
git push origin main
git status -sb
git rev-parse HEAD origin/main
```

### Step 6: post-push confirmation (read-only)

```bash
GIT_TERMINAL_PROMPT=0 git ls-remote origin refs/heads/main
git status --short          # expect clean
```

### Rollback (if review finds a problem before commit)

```bash
git reset                       # unstage only; working tree untouched
```

---

## 4. Bottom line

- All final deliverable hashes match; staging dir, zip and v5 extracted sandbox are identical (399 entries).
- The working tree contains exactly the intended changes plus three sandbox copies of the zip and a one-off prose-patch script, which the pathspec excludes.
- No temp junk, no stray in-repo directories, no secrets, no >5 MB additions, git identity configured, push will fast-forward `origin/main` from `64e7afc`.
- **Verdict: READY** - apply the `.gitignore` line (Step 0), re-snapshot status (v5 repro was still writing at 22:19 +0800), then run Steps 2-5.
