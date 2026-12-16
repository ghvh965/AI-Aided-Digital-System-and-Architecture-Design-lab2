# Wave-4 READ-ONLY Git Readiness Audit (pre final commit+push)

Date: 2026-12-16 ~22:08 local (+0800). Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`.
Scope: read-only audit; **no git write command was run** (no add/commit/push/reset/checkout/stash/clean). Only this file was written.
Note: other wave-4 agents were still writing `results/verify/v4_*.md` and `results/verify/v4_repro_zip/*` during this audit (new files appeared 22:02–22:08); counts below are a snapshot and must be re-checked immediately before `git add`.

## Verdict: **READY WITH NOTES**

The tree is safe to commit after (a) excluding the two duplicate `extracted/` directories, (b) waiting for wave-4 agents to finish writing `v4_*` files, and reviewing the notes/CRLF caveats below. No blocking contamination (no temp/secret/oversized untracked files, artifacts match expected hashes, zip == staging dir).

---

## 1. Repo state

| Item | Value |
|---|---|
| Branch / upstream | `main` tracking `origin/main`; ahead 0 / behind 0 (`64e7afc` == origin/main) |
| Remote | `origin git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git` (ssh host/user expected) |
| Staged changes | none (`git diff --cached` empty) |
| Stash | none |
| `git diff --stat` | 37 files changed, 1299 insertions(+), 528 deletions(-) |
| `git status --short` | 39 ` M` (modified), 56 `??` entries (top-level dirs collapsed; 954+ untracked files with `-uall`), 0 deleted |
| Last 5 commits | `64e7afc` final DSE results + team12 PDF/submission (21:31), `332d447` DSE variants/verification evidence, `520a059` lab2_1 RTL 56/56, `dbbe69f` LF enforcement, `351dc15` import lab2 materials |
| Tracked files | 962 |

### Modified by top-level dir (39 files)
- `configs/lab2_1/` 3 (`pipe-alusub`, `pipe-combo`, `pipe-earlyld` `design_note.md`)
- `report/` 16 (`Lab2_Report_team12.pdf`, `lab2_report.html`, `build_report.py`, `package_submission.py`, `vcd_plot_lab21.py`, `vcd_plot_lab22.py`, 5 PNG assets, 7 `notes/*`)
- `results/` 3 (`lab2_1/audit_report.md`, `lab2_2/audit_report.md`, `vcd/README.txt`)
- `submission/` 17 (`Lab2_Report_team12.zip` + 16 files inside `submission/Lab2_Report_team12/`)

### Untracked by top-level dir (snapshot)
- `results/verify/` 932+ entries (~785 of them are the two `extracted/` trees; rest are `.md/.py/.json/.log` evidence + `hidden21/`, `hidden22/`, `vcs_final/`, `cleanroom{21,22}_final/`, `zip_repro_lab2{1,2}/`, `v3_repro_zip/` non-extracted logs, `v4_repro_zip/` non-extracted logs, `v3_*.md`, `v4_*.md` in progress)
- `submission/Lab2_Report_team12/` 10 new staged files (`README.txt`, `EVIDENCE_OPTIONAL/lab2_{1,2}/audit_variants.md`, `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/{README.txt,cases.csv,summary.json}`, `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.{json,md}`, `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/{README.txt,sim.log}`)
- `configs/lab2_1/pipe-fwd/` 9 `.v` files (39 KB)
- `report/notes/` 2 (`paper_scout_arch.md`, `paper_scout_circuit.md`)
- `report/polish_prose.py` 1 (18.7 KB)

---

## 2. Must NOT be committed / cleanup

### Exclude (duplicate extracted-zip copies — untracked, not gitignored)
- `results/verify/v3_repro_zip/extracted/` — 394 files, 9.8 MB on disk (5.4 MB git-visible); duplicate of submission zip v3 content
- `results/verify/v4_repro_zip/extracted/` — 399 files, 11 MB on disk (6.5 MB git-visible); duplicate of current submission zip content
- Keep the small non-extracted files beside them (v3: 4 files ~70 KB; v4: 4 files ~71 KB) and the `v3_repro_zip.md` / `v4_repro_zip.md` reports.

### Hidden test dirs: OK to commit (real evidence, small)
- `results/verify/hidden21/` 301 KB on disk / 98.5 KB git-visible (80 files: report, scripts, logs, mems, progs, verify_results.json)
- `results/verify/hidden22/` 116 KB on disk / 80 KB git-visible (13 files: golden.py, tb_hidden.sv, logs, run.log)
- Also small and committable: `cleanroom21_final/` 84 KB, `cleanroom22_final/` 28 KB, `vcs_final/` 116 KB, `zip_repro_lab21/` 92 KB, `zip_repro_lab22/` 28 KB.

### Temp / cache / leftovers
- `_tmp*`, `*.tmp`, `*_apply*`, `_tmp_report.txt`, `report/_apply*.py`: **none exist** on disk (checked repo-wide). Nothing to delete.
- `report/__pycache__/` (`vcd_plot_lab21.cpython-314.pyc`, `vcd_plot_lab22.cpython-314.pyc`): ignored by `.gitignore` (`__pycache__/`, `*.pyc`), will not be committed; optional local `rm -rf report/__pycache__`.
- Ignored VCDs: `results/vcd/*.vcd` and `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/*.vcd` are ignored (`*.vcd`), untracked by design (waveforms are delivered inside the zip, not in git; only README.txt tracked). Pre-existing pattern, no action.

### papers/ directory
- Confirmed **absent** from workspace and from git index (`ls papers` fails; no `papers/` path in `git ls-files`). Only `report/notes/paper_scout_{arch,circuit}.md` exist (small notes, fine to commit).

### Large files (>2 MB)
- Untracked >2 MB: **none** (largest untracked outside extracted: 91 KB `submission/.../difftest2_summary.json`; largest including extracted: 1.89 MB extracted PDF copy, which is excluded anyway).
- Untracked >5 MB: **none**.
- Modified >2 MB: `submission/Lab2_Report_team12.zip` 4,150,124 B (~3.96 MiB).
- Pre-existing tracked >2 MB (already in history, not new): `lab2/lab2_2/ref/Eyeriss.pdf` 5,421,809 B (only tracked file >5 MB; committed in `351dc15`), `lab2/lab2_1/tools/assembler/gas-alpha` 2,510,497 B, `lab2/lab2_1/tools/assembler/objdump-alpha` 2,238,969 B, `submission/Lab2_Report_team12.zip` (this commit updates it).

### Secrets scan (untracked + modified text files, 969 text files scanned, 27 binary skipped)
- **0 real secrets.** Filename scan (`.env`, `id_rsa*`, `id_ed25519*`, `*.pem/.p12/.pfx/.key`, `credentials*`, `token.json`, `.netrc`, `htpasswd`): 0 hits.
- 12 regex matches are self-references in audit docs documenting the scan patterns: `results/verify/git_final_audit.md:179`, `results/verify/v3_git.md:111`, `results/verify/v3_zip.md:166`, `results/verify/v4_zip.md:240` (benign).
- ssh hits: `git@github.com:ghvh965` (remote URL; expected) in `report/notes/git_inventory.md` and 5 verify `.md` files. Internal student node `s2400012891@10.129.70.17` (passwordless, no key material) appears in notes/READMEs as previously documented — not a secret.

---

## 3. Final artifact verification

| Artifact | Expected SHA-256 | Actual | Match |
|---|---|---|---|
| `report/Lab2_Report_team12.pdf` | `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` | same | YES |
| `report/lab2_report.html` | `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587` | same | YES |
| `submission/Lab2_Report_team12.zip` | `09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5` | same | YES |

- `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` sha256 = `7a8b...` (identical to report PDF); zip's embedded `Lab2_Report_team12.pdf` sha256 = `7a8b...` as well.
- Zip integrity: `unzip -tq` OK, 399 file entries. Staging dir `submission/Lab2_Report_team12/` has exactly 399 files; **0 only-in-zip, 0 only-on-disk, 0 content mismatches** (all 399 sha256 equal). `lab2_report.html` is not inside the zip.
- Manifest: `MANIFEST.txt` header `Generated (UTC): 2026-12-16T14:00:47Z` (=22:00:47 +0800), matches rebuilt package timestamp; `manifest.json` LF.
- Stale `teamXX` files: none. Filename scan for `*team*` returns only `Lab2_Report_team12.pdf` / `Lab2_Report_team12.zip` / `submission/Lab2_Report_team12/`. `teamXX` text only appears as historical/negative-check mentions in notes and audit docs (e.g., "teamXX 已移除"), never as a placeholder in the report HTML/PDF.
- `configs/lab2_1/pipe-fwd/` present: 9 `.v` files (cachemem, ex_stage, icache, id_stage, if_stage, mem_stage, pipeline, regfile, wb_stage), untracked, ready to add.
- `report/notes` refreshed after last commit (`64e7afc`, 21:31): mtimes 21:40–21:58, 7 modified + 2 new `paper_scout_*.md`.
  - **Stale-numbers note (non-blocking for git):** `compliance_checklist.md`, `git_inventory.md`, `repro_guide.md` still quote the 21:40 package snapshot — zip `3,197,746 B` / `394` entries / PDF `1,569,913 B` — whereas final artifacts (22:00) are `4,150,124 B` / `399` entries / PDF `1,985,546 B`. (`git_inventory.md` also still describes the 20:58 snapshot: 584 index entries vs current 962 tracked files; it carries a "historical snapshot" disclaimer.) Cosmetic only; fix if time permits, not a commit blocker.

---

## 4. Recommended commit scope

### Add
```
git add report submission configs results
git add ':!results/verify/v3_repro_zip/extracted' ':!results/verify/v4_repro_zip/extracted'
```
(or single command: `git add -A -- . ':!results/verify/v3_repro_zip/extracted' ':!results/verify/v4_repro_zip/extracted'`)
- Includes: all 39 modified tracked files (`report/`, `submission/`, `results/lab2_{1,2}/audit_report.md`, `results/vcd/README.txt`, `configs/lab2_1/*/design_note.md`), plus new `configs/lab2_1/pipe-fwd/` (9 `.v`), `report/notes/paper_scout_{arch,circuit}.md`, `report/polish_prose.py`, all `results/verify/*` evidence (`hidden21/`, `hidden22/`, `vcs_final/`, `cleanroom*_final/`, `zip_repro_lab2*`, `difftest2_summary.*`, `fingerprints_*`, `v3_*`, `v4_*`, non-extracted `v3_repro_zip/`+`v4_repro_zip/` logs, `v4_git.md`), and the 10 new files under `submission/Lab2_Report_team12/` (keeps staging dir == zip).
- `report/polish_prose.py`: keep — workspace script (18.7 KB), no absolute paths / no internal host / no secrets.

### Exclude
- `results/verify/v3_repro_zip/extracted/` (394 files)
- `results/verify/v4_repro_zip/extracted/` (399 files)
- (already ignored, nothing to do: `report/__pycache__/`, `*.vcd`, `lab2/lab2_1/golden_result/`)

### .gitignore / .gitattributes
- `.gitignore` covers `build/`, `__pycache__/`, `*.pyc`, `*.vcd`, `csrc/`, `*.daidir/`, `xcelium.d/`, `simv*`, `lab2/lab2_1/golden_result/`. **Does not cover** `results/verify/*_repro_zip/extracted/`, `*.tmp`, `_tmp*`, `*.bak`, `*.swp` — none of the tmp patterns exist today, but the `extracted/` dirs do; either rely on the pathspec exclusion above or append (recommended, non-required) to `.gitignore` before staging:
  - `results/verify/*_repro_zip/extracted/`
  - `*.tmp` / `_tmp*`
- `.gitattributes`: `* text=auto eol=lf`, `*.png binary`, `*.jpg binary`, `*.pdf binary`. Safe (`.zip` is auto-detected binary by Git; no binary corruption risk).
- CRLF warning on 17 modified/untracked text files (working copy CRLF; `core.autocrlf=true`): they will be stored LF in the commit as intended. Consequence: `report/lab2_report.html` on disk (CRLF, 41,473 B) hashes to `78ab15...`; the committed blob will be the LF form (`sha256 d92c5a335ff56ab5272f9d78541f97e8fd733705956599cca9510ad7e0e97f29`). On this Windows repo (`autocrlf=true`) checkout restores CRLF so the expected hash reproduces; on a Linux clone with `autocrlf=false` the HTML file hash would differ. PDFs and the zip are binary and unaffected.

### Commit size estimate
- Modified working-tree bytes: 11.17 MiB (zip 3.96 MiB, PDFs 1.89 MiB ×2, PNG assets ~1.55 MiB, text ~0.4 MiB).
- Untracked to add excluding `extracted/`: ~1.9 MiB and growing slightly as `v4_*.md` finish (~2.0 MiB at audit end).
- **Estimated commit payload ≈ 13–14 MiB raw (~12 MiB packed delta).** Acceptable; no new file approaches 5 MiB besides the 4.15 MB zip (and only pre-existing Eyeriss.pdf exceeds 5 MiB repo-wide).

---

## 5. Leftover-edits check
- `report/_apply*.py`, `report/_tmp_report.txt`, `results/verify/_tmp*`, `*.tmp`, `*.bak`, `*.orig`, `*.rej`, `*.swp`: **none found**.
- `report/polish_prose.py`: fine to keep (no absolute paths, no host/user strings, no secrets).
- `report/__pycache__/`: generated after `package_submission.py` imports; ignored, harmless (optional delete).
- Transient observation: a `research/maestro_digest.md` entry briefly appeared in an intermediate `git ls-files --others` listing and disappeared within seconds (concurrent agent temp output); `research/` does not exist now — re-check status right before add and exclude if it reappears.

---

## 6. Risks
1. **Concurrent wave-4 writes**: `results/verify/v4_*.md` and `v4_repro_zip/` were still being created during the audit (22:02–22:08). Re-run `git status --short` immediately before staging; ensure all wave-4 reports are finished, and ensure `results/verify/v4_repro_zip/extracted/` is excluded.
2. **Accidental staging of extracted dirs**: plain `git add results/verify` would stage 785 duplicate files (~12 MB). Use the pathspec exclusions or extend `.gitignore`.
3. **HTML hash is CRLF-dependent** (see §4); PDF and zip hashes are EOL-independent.
4. **Stale package numbers in 3 notes files** (21:40 vs 22:00 snapshot); cosmetic, does not affect artifacts or hashes.
5. **Submission staging dir VCDs are gitignored** while included in the tracked zip; pre-existing behavior, staging dir == zip verified on disk, no action needed.
6. Do not commit before wave-3/wave-4 final artifact freeze: any repack would change zip/PDF hashes.

### Suggested pre-commit command sequence (for the executing agent, not run here)
```
git status --short
git add -A -- . ':!results/verify/v3_repro_zip/extracted' ':!results/verify/v4_repro_zip/extracted'
git status --short            # confirm no extracted/, no __pycache__, no research/, no >5MB new files
git diff --cached --stat
git commit -m "chore(lab2): refresh final report/package, DSE notes, verification evidence (wave-3/4)"
git push
```
