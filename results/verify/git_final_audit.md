# Git Final Audit — Lab 2 (Team 12)

- Repo: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Remote: `origin = git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`
- Branch: `main` (tracks `origin/main`; only branch besides `remotes/origin/main`)
- Audited HEAD: `64e7afc51682b69376af40bbea8529551e62a1e9` (`64e7afc`)
- Snapshot window: 2026-12-16 21:31–21:34 +0800 (13:31–13:34 UTC); final status snapshot at `2026-12-16T13:34:51Z`
- Method: read-only git commands only (`status`, `log`, `show`, `ls-files`, `ls-tree`, `ls-remote` with `BatchMode=yes`, `rev-parse`, `count-objects`, `git grep`, `diff`, `cat-file`/blob reads). No fetch, no writes to the repo except this file.

---

## 1. Verdict

**Committed & pushed baseline: PASS.** HEAD `64e7afc` is identical to `origin/main`, contains the final RTL, all DSE/sim evidence, report PDF/HTML, and the submission package (zip + staging dir); no build artifacts, no `golden_result`, no VCDs, and no secrets are tracked; all key file hashes match.

**Working tree at audit time: NOT clean — one concurrent prose-polish edit outside `results/verify/` appeared at 21:33–21:34 (+0800), after the 21:31:33 HEAD commit:**

- ` M report/build_report.py` (12 insertions / 13 deletions; working copy has CRLF line endings, HEAD blob is LF; `.gitattributes` will normalize on commit)
- `?? report/polish_prose.py` (new helper script, "hand-written prose polish pass … de-AI-tone rewrite")

The committed `report/lab2_report.html`, `report/Lab2_Report_team12.pdf` and `submission/Lab2_Report_team12.zip` were built at 21:30 from the **pre-polish** `build_report.py`, so if the polish is kept, the HTML/PDF/zip/manifest must be regenerated and committed/pushed. Otherwise the edit should be reverted and `polish_prose.py` removed.

**Second (minor, pre-existing) finding:** `configs/lab2_1/` holds **13** of the 14 CPU variants — `pipe-fwd` (the baseline/final config) is absent there. It is available as tracked final RTL in `lab2/lab2_1/verilog/` and `results/lab2_1/rtl_pipe-fwd/`, and it **is** present in the submission staging dir/zip (`submission/Lab2_Report_team12/lab2_1/configs/pipe-fwd/`, 14 dirs). This gap is already documented in `report/notes/compliance_checklist.md` (item A03, marked ⚠️).

---

## 2. Check 1 — `git status --short` (uncommitted / untracked)

Snapshots taken during the audit (other agents were actively writing under `results/verify/` and `report/`):

**First snapshot (~21:31–21:32 +0800) — only verify-agent outputs:**
```
?? results/verify/fingerprints_lab21.md
?? results/verify/fingerprints_lab22.md
```

**Final snapshot (`2026-12-16T13:34:51Z` / 21:34:51 +0800):**
```
 M report/build_report.py
?? report/polish_prose.py
?? results/verify/difftest2_summary.json
?? results/verify/difftest2_summary.txt
?? results/verify/fingerprints_lab21.md
?? results/verify/fingerprints_lab22.md
?? results/verify/hidden22/
?? results/verify/vcs_final/
```
- Tracked modifications: 1 unstaged (`report/build_report.py`), 0 staged, 0 deleted.
- Untracked: 7 entries = 6 under `results/verify/` (expected concurrent verification outputs) + `report/polish_prose.py` (concurrent report-polish artifact).
- `git diff --cached --stat`: empty at every snapshot. `git diff --stat` was empty until 21:33 +0800 (showcasing that all deterministic repo content outside `results/verify/` and the new polish edit equals HEAD).
- `git status -sb` header: `## main...origin/main` (no ahead/behind markers).

**Ignored untracked files on disk** (`git status --ignored --short`, all matched by `.gitignore` `*.vcd`):
```
!! results/vcd/lab21_04-branch.vcd
!! results/vcd/lab21_05-loop.vcd
!! results/vcd/lab21_12-copy.vcd
!! results/vcd/lab22_C03.vcd
!! submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/lab21_04-branch.vcd
!! submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/lab21_05-loop.vcd
!! submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/lab21_12-copy.vcd
!! submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/waveforms/lab22_C03.vcd
```
`results/vcd/` on disk is 3.5 MB. These 4 VCDs are inside the submission zip (see §6) but intentionally untracked in git.

**Tracked `results/verify/` files committed in HEAD (8):** `assets_sanity.md`, `given_files_integrity.md`, `cleanroom21_final/{README.txt,cases.csv,summary.json}`, `cleanroom22_final/{README.txt,sim.log,sim_raw.log}`. New verify outputs listed above are post-commit.

**Deterministic workspace state (excluding `results/verify/` and the 21:33 report edit): clean.** Note `report/build_report.py`'s CRLF working-copy encoding triggers `warning: CRLF will be replaced by LF` on git diff; `.gitattributes` (`* text=auto eol=lf`) normalizes it on commit.

---

## 3. Check 2 — `git log --oneline -8` / `git show --stat HEAD`

Repository has **5 commits** total (`git rev-list --count HEAD` = 5):

```
64e7afc 2026-12-16 21:31:33 +0800 feat(lab2): final DSE results (14 CPU + 9 conv configs), team12 report PDF and submission package; verification evidence
332d447 2026-12-16 20:57:34 +0800 feat(lab2): DSE variants, verification evidence (VCS/cleanroom/audit/difftest), waveforms, report generator
520a059 2026-12-16 20:25:52 +0800 feat(lab2_1): 5-stage Alpha-subset CPU RTL passes 56/56 tests (mean CPI 3.160)
dbbe69f 2026-12-16 20:04:07 +0800 chore: enforce LF line endings in repo
351dc15 2026-12-16 20:03:53 +0800 chore: import lab2 materials (excluding golden_result) and lab-demo counter
```
(HEAD timestamp 21:31:33 +0800 = 13:31:33 UTC.)

**HEAD `64e7afc` change summary:** 532 name-status entries (adds/modifies/deletes/renames). Key contents verified via `git show --stat HEAD`:

| Artifact | Status in HEAD |
|---|---|
| `report/Lab2_Report_team12.pdf` | Added, 1,559,561 B (replaces deleted `report/Lab2_Report_teamXX.pdf`) |
| `submission/Lab2_Report_team12.zip` | Added, 3,159,799 B (replaces deleted `Lab2_Report_teamXX.zip`) |
| `submission/Lab2_Report_team12/` staging | 385 files added (PDF, MANIFEST.txt, manifest.json, lab2_1 configs, lab2_2 configs, EVIDENCE_OPTIONAL) |
| `submission/Lab2_Report_teamXX/` + `PENDING.txt` | Deleted (placeholders removed) |
| `report/assets/_crop_*.png` | Deleted (4 temp crop images removed) |
| `report/assets/fig_lab21_pareto.png`, `fig_lab22_pareto.png` | Updated |
| `report/lab2_report.html`, `report/build_report.py`, `report/collect_dse.py`, `report/finalize.py` | Added/updated |
| `report/notes/` (7 files: compliance_checklist, cpi_analysis.py, cycle_model.py, git_inventory, isa_table, lab21_case_cpi_analysis, lab21_dse_analysis, lab22_cycle_model, lab22_dse_analysis, repro_guide) | Added |
| `configs/lab2_1/pipe-combo` (+ renamed baseline modules), `pipe-earlyld` | Added |
| `results/lab2_1/dse_pipe-combo/`, `sim_pipe-combo/` | Added |
| `results/lab2_2/dse_P_OC2_TK2/` | Added |
| `results/vcd/README.txt` (1 file), `results/verify/` (8 files) | Added |

Files touched per top-level dir in HEAD: `submission/Lab2_Report_team12` 385, `results/lab2_1` 70, `results/lab2_2` 32, `configs/lab2_1` 12, `results/verify` 8, `report/notes` 7, `report/assets` 6, plus report/zip/deletion entries. Key artifacts traced with `git log --oneline -- <paths>`: `report/Lab2_Report_team12.pdf`, `submission/Lab2_Report_team12.zip`, `results/lab2_2/dse_P_OC2_TK2`, `results/lab2_1/dse_pipe-combo`, `configs/lab2_1/pipe-combo` → all only in `64e7afc`. Earlier `332d447` holds the prior DSE variant/evidence/waveform/report-generator work; `520a059` holds the lab2_1 final RTL.

`git ls-tree HEAD` confirms `report/Lab2_Report_team12.pdf`, `submission/Lab2_Report_team12.zip`, `report/lab2_report.html`, `report/build_report.py`, `lab2/lab2_2/src/conv_accel.v` are all in the HEAD tree; working tree matches HEAD for all of them (clean status).

---

## 4. Check 3 — HEAD vs origin/main, history, repo size

| Item | Value |
|---|---|
| `git rev-parse HEAD` | `64e7afc51682b69376af40bbea8529551e62a1e9` |
| local ref `origin/main` | `64e7afc51682b69376af40bbea8529551e62a1e9` |
| `GIT_SSH_COMMAND="ssh -o BatchMode=yes" git ls-remote origin refs/heads/main` | `64e7afc51682b69376af40bbea8529551e62a1e9 refs/heads/main` |
| Push status | **Up to date — HEAD == origin/main, no push pending for `64e7afc`** |
| Branch tracking | `main...origin/main`, no ahead/behind |
| Commits | 5 (all ancestors of HEAD, hence all on remote) |
| Tracked files (`git ls-files \| wc -l`) | 962 |
| `git count-objects -vH` | count 482, size 7.59 MiB; in-pack 169, size-pack 6.55 MiB; prune-packable 0, garbage 0 |
| `.git` directory size | ~16 MB |

Note: the remote comparison covers the committed state only. The 21:33–21:34 working-tree changes (§2) are uncommitted and therefore not on GitHub.

Tracked file distribution: `submission` 386, `results` 264, `lab2` 159, `configs` 124, `report` 24, `lab-demo` 3, `.gitattributes` 1, `.gitignore` 1 = 962.

---

## 5. Check 4 — Tracked file risk scan

### 5.1 Largest tracked files (`git ls-files -z | xargs -0 stat -c '%s %n' | sort -rn`)

| Size (bytes) | Path | Assessment |
|---:|---|---|
| 5,421,809 | `lab2/lab2_2/ref/Eyeriss.pdf` | **Only file > 5 MB** (5.17 MiB). Given reference paper, imported in initial commit `351dc15`. Not a build artifact; low risk, optional to keep as lab reference. |
| 3,159,799 | `submission/Lab2_Report_team12.zip` | Final deliverable (expected) |
| 2,510,497 | `lab2/lab2_1/tools/assembler/gas-alpha` | Given toolchain binary, initial commit `351dc15` |
| 2,238,969 | `lab2/lab2_1/tools/assembler/objdump-alpha` | Given toolchain binary, initial commit `351dc15` |
| 1,559,561 | `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` | Final deliverable |
| 1,559,561 | `report/Lab2_Report_team12.pdf` | Final deliverable |
| 299,269 | `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/report_assets/lab22_wave_C03.png` | Report asset |
| 299,269 | `report/assets/lab22_wave_C03.png` | Report asset |
| 291,068 | `lab2/lab2_2/ref/cuDNN.pdf` | Given reference |
| 276,063 | `submission/.../report_assets/wave_lab21_mem.png` (+ `report/assets/wave_lab21_mem.png`) | Report asset |
| 212,542 | `lab2/lab2_1/test_progs/03-mult-add-parallel.s` | Given test program |
| 171,223 | `.../wave_lab21_branch.png` (+ report copy) | Report asset |
| 155,322 | `lab2/lab2_2/ref/Winograd.pdf` | Given reference |

No file other than `Eyeriss.pdf` exceeds 5 MB. Total tracked payload is modest (largest contributors: reference PDFs, the 3.16 MB zip, the 2.2–2.5 MB given assembler binaries, the 1.56 MB report PDF stored twice, and report assets).

### 5.2 Build artifacts / golden_result / VCDs

| Pattern | Tracked files found | Notes |
|---|---|---|
| `golden_result` | **0** | `git ls-files \| grep -c golden_result` = 0. `lab2/lab2_1/golden_result/` is ignored in `.gitignore` (~560 MB reference data stays out of git). |
| `*.vcd` | **0** | All 4 VCDs exist only on disk (ignored) and inside the zip. |
| `csrc/`, `simv*`, `*.daidir`, `xcelium.d/`, `__pycache__/`, `build/` | **0** | None tracked. |
| `.log` files tracked | 18 | Text simulation logs only: `lab-demo/logs/xrun.log`, `results/lab2_2/*/sim.log` (10+), `results/lab2_2/vcs_check/*.log`, `results/verify/cleanroom22_final/*.log`, and copies inside `submission/.../sim.log`. Largest tracked `.log`/`.txt` is `submission/Lab2_Report_team12/MANIFEST.txt` (84,318 B); logs are small text. |
| Other tracked artifacts | 1 zip (`submission/Lab2_Report_team12.zip`) + PDFs/PNGs | Legitimate deliverables/evidence. |

`.gitignore` contents confirmed:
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
`.gitattributes`: `* text=auto eol=lf`, `*.png binary`, `*.jpg binary`, `*.pdf binary`.

### 5.3 Secrets scan

| Scan | Pattern | Result |
|---|---|---|
| Tracked file names | `id_rsa\|id_ed25519\|\.pem$\|\.key$\|secret\|credential\|\.env\|token\|passwd\|password` | **0 hits** |
| Tracked content (repo-wide, incl. submission) | `id_rsa\|id_ed25519\|AKIA[0-9A-Z]{16}\|BEGIN [A-Z ]*PRIVATE KEY\|connectionToken\|ghp_[A-Za-z0-9]{20,}\|github_pat_` | **0 hits** |
| Tracked content (extra) | `Bearer [A-Za-z0-9._-]{10,}\|glpat-\|x-access-token\|oauth\|authorization:\|sk-[A-Za-z0-9]{20,}\|-----BEGIN` | **0 hits** |
| Keyword scan (non-submission) | `password\|passwd\|secret\|token\|api[_-]?key` | 14 hits, all benign code/doc identifiers: Python variable `token` in `lab2/lab2_{1,2}/dse/dse_lib.py`, `report/vcd_plot_lab2{1,2}.py`; word "token" in `results/lab2_1/lint_report.md` / `results/lab2_2/lint_report.md`; `results/lab2_1/cleanroom_repro/README.txt:4` "passwordless ssh". No `connectionToken` anywhere in tracked logs (golden_result is not tracked). |

**Non-secret privacy note (non-blocking):** internal lab node credentials-free address `s2400012891@10.129.70.17` (port 11136, "passwordless ssh", `BatchMode=yes`) appears in tracked files: `report/notes/repro_guide.md` (L10, L63), `report/build_report.py:388`, `report/collect_dse.py:9`, `report/finalize.py:10`, `report/lab2_report.html:118`, `results/lab2_1/cleanroom_repro/README.txt` (L4, L54), `results/lab2_1/sim_pipe-fwd_vcs/README.txt:17`, `results/lab2_2/cleanroom_repro/README.txt` (L4, L34, L44, L47), `results/lab2_2/vcs_check/README.txt:13`, `results/verify/cleanroom21_final/README.txt`, `results/verify/cleanroom22_final/README.txt`, `results/verify/given_files_integrity.md:4`, plus submission staging READMEs under `EVIDENCE_OPTIONAL/`. This is a student ID + internal host, no key/password material. Fine to keep for reproducibility; scrub only if the course requires it.

---

## 6. Check 5 — Working-tree key files & hashes

### 6.1 Final lab2_1 RTL: `lab2/lab2_1/verilog/` vs `results/lab2_1/rtl_pipe-fwd/` (9 `.v` files, all SHA-256 identical)

| File | SHA-256 (identical in both dirs) |
|---|---|
| `cachemem.v` | `36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508` |
| `ex_stage.v` | `15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe` |
| `icache.v` | `c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1` |
| `id_stage.v` | `5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa` |
| `if_stage.v` | `f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0` |
| `mem_stage.v` | `a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559` |
| `pipeline.v` | `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c` |
| `regfile.v` | `1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa` |
| `wb_stage.v` | `bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4` |

(`lab2/lab2_1/verilog` has 9 tracked `.v` files; the 6 student modules are `pipeline/if_stage/id_stage/ex_stage/mem_stage/wb_stage.v`, and the 3 given support modules `regfile/icache/cachemem.v` match the originals as recorded in `results/lab2_1/cleanroom_repro/README.txt`.) These hashes are also confirmed committed: working tree is clean for all of them.

### 6.2 Final lab2_2 RTL

- `lab2/lab2_2/src/conv_accel.v` = `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4`
- `results/lab2_2/rtl_P_OC1/conv_accel.v` = `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` — **match** (expected prefix `760e008e…`).

### 6.3 Report / submission deliverables

| File | Status | SHA-256 / details |
|---|---|---|
| `report/Lab2_Report_team12.pdf` | Exists, tracked, committed in HEAD, 1,559,561 B | `773bab714895d40842ebd2f493632f350607c23793b3c349358e1a0f4c04fda8` |
| `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` | Exists, tracked, 1,559,561 B | `773bab71…` (identical to report PDF) |
| Inside zip `Lab2_Report_team12/Lab2_Report_team12.pdf` | Present | `773bab71…` (identical) |
| `submission/Lab2_Report_team12.zip` | Exists, tracked, committed in HEAD, 3,159,799 B | `8e5bd14eec1721de7bd011f67872db56040586b2341e5ee4462034e5d5ec3f53` |
| Inside zip `Lab2_Report_team12/lab2_1/rtl/pipeline.v` | Present | `03b0386f…` (== final RTL) |
| Inside zip `Lab2_Report_team12/lab2_2/rtl/conv_accel.v` | Present | `760e008e…` (== final RTL) |
| `report/lab2_report.html` | Exists, tracked, committed in HEAD, 34,663 B | built 21:30 (pre-polish) |
| `submission/Lab2_Report_team12/` staging dir | Exists, 13 MB on disk, **385 files tracked** | Zip contains 389 files (385 staging files + 4 ignored `.vcd`), 8,971,416 B uncompressed. Diff of staging tracked list vs zip entries: staging-only = none; zip-only = the 4 `EVIDENCE_OPTIONAL/waveforms/*.vcd`. |

Zip integrity relative to staging: every tracked staging file is in the zip; zip adds only the 4 VCD waveforms (which are gitignored on disk but packaged in the zip). Zip has no entries outside `Lab2_Report_team12/`.

---

## 7. Configs & results inventory

| Location | Count | Contents |
|---|---:|---|
| `configs/lab2_1/` | **13** (115 files) | `iter-mul1/2/4/8/16/32` (9 `.v` each), `pipe-alusub`, `pipe-bid`, `pipe-combo`, `pipe-earlyld`, `pipe-nohaz`, `serial` (9 `.v` + `design_note.md` = 10 files each), `pipe-nofwd` (only `pipeline.v`, 1 file — depends on baseline for the other 8 files, documented in `report/notes/lab21_dse_analysis.md` / `repro_guide.md`). **`pipe-fwd` absent** from top-level `configs/lab2_1/`. |
| `lab2/lab2_1/verilog/` | 9 tracked `.v` | Canonical `pipe-fwd` final design (== `results/lab2_1/rtl_pipe-fwd/`) |
| `results/lab2_1/` | 14 `dse_*` dirs, 15 `sim_*` dirs | `dse_iter-mul1/2/4/8/16/32`, `dse_pipe-alusub/bid/combo/earlyld/fwd/nofwd/nohaz`, `dse_serial`; `sim_*` equivalent + `sim_pipe-fwd_vcs`. Evidence: `audit_report.md`, `audit_variants.md`, `lint_report.md`, `cleanroom_repro/`, `difftest/`, `rtl_pipe-fwd/`. |
| `configs/lab2_2/` | **9** (1 file each: `conv_accel.v`) | `P_OC1`, `P_OC2`, `P_OC2_TK2`, `P_OC3`, `P_OC3_TK2`, `P_OC3_TK2_OVL`, `P_OC3_TK3`, `P_OC3_TK5`, `P_OC3_TK9` |
| `results/lab2_2/` | 9 `dse_*` dirs, 9 `sim_*` dirs | Matching config names; plus `audit_report.md`, `audit_variants.md`, `lint_report.md`, `cleanroom_repro/`, `rtl_P_OC1/`, `rtl_P_OC1_check/`, `vcs_check/` |
| `submission/Lab2_Report_team12/lab2_1/configs/` | **14** dirs | Includes `pipe-fwd` (full RTL + sim/dse summaries) — i.e., the zip has all 14 CPU variants even though top-level `configs/lab2_1/` has 13. |
| `submission/Lab2_Report_team12/lab2_2/configs/` | 9 dirs | Full per-config evidence |
| `report/` | 24 tracked files | `Lab2_Report_team12.pdf`, `lab2_report.html`, `build_report.py`, `collect_dse.py`, `finalize.py`, `package_submission.py`, `vcd_plot_lab21.py`, `vcd_plot_lab22.py`, `notes/` (10 files), `assets/` (6 files) |

Note on docs consistency (non-git): `report/notes/repro_guide.md:30` still says the zip contains only `iter-mul1/iter-mul8/pipe-fwd/pipe-nofwd/serial` configs and `report/notes/compliance_checklist.md:21` (A03) flags the missing `configs/lab2_1/pipe-fwd`; the final zip actually contains all 14 CPU configs. Stale wording only; no functional impact.

---

## 8. Findings table

| # | Severity | Finding | Evidence | Recommended action |
|---|---|---|---|---|
| F1 | **HIGH (state in flux)** | Concurrent prose-polish pass modified tracked `report/build_report.py` (+12/−13) and added untracked `report/polish_prose.py` at 21:33–21:34 +0800, after the 21:31:33 HEAD commit. Committed HTML/PDF/zip were generated at 21:30 from the pre-polish script → committed deliverables do not reflect this edit. Working copy of `build_report.py` currently has CRLF line endings (HEAD blob is LF). | `git status --short`; `git diff --stat`; `file report/build_report.py`; `ls -la report/` (mtime 21:34) | Decide: **(a) keep polish** → re-run report generation (HTML/PDF) and re-package zip/manifest from the polished `build_report.py`, verify PDF/zip hashes + PDF opens, then `git add report/build_report.py report/polish_prose.py report/lab2_report.html report/Lab2_Report_team12.pdf submission/` and `git commit` + `git push origin main` (LF normalization will apply via `.gitattributes`). **(b) discard** → `git checkout -- report/build_report.py` and remove `report/polish_prose.py`. Either way, HEAD moves beyond `64e7afc` only if (a). |
| F2 | **LOW / expected** | Untracked verification outputs under `results/verify/`: `difftest2_summary.json`, `difftest2_summary.txt`, `fingerprints_lab21.md`, `fingerprints_lab22.md`, `hidden22/`, `vcs_final/` (other agents still writing during audit; earlier snapshot had only the 2 fingerprint files). | `git status --short` at 13:31Z vs 13:34:51Z | After all verification agents finish, either commit them as evidence in the final commit (same commit as F1 if applicable) or leave untracked / add to `.gitignore` if not meant for submission. Do not commit partially-written dirs. |
| F3 | **LOW (minor gap)** | Top-level `configs/lab2_1/` covers 13/14 CPU variants — `pipe-fwd` missing; `pipe-nofwd` only has `pipeline.v` (no `design_note.md` for `iter-mul*`/`pipe-nofwd`). Everything is available in `lab2/lab2_1/verilog/`, `results/lab2_1/rtl_pipe-fwd/`, and inside the submission staging/zip (`lab2_1/configs/pipe-fwd/`). Already flagged ⚠️ in `report/notes/compliance_checklist.md` A03. | `git ls-tree -d HEAD configs/lab2_1/` (13); `find` file counts; zip listing | Optional: copy `submission/Lab2_Report_team12/lab2_1/configs/pipe-fwd/` → `configs/lab2_1/pipe-fwd/` (or keep as-is, since the canonical `pipe-fwd` source is the final RTL and the zip is complete). If changed, commit+push. |
| F4 | **INFO** | Internal XLab node address `s2400012891@10.129.70.17:11136` ("passwordless ssh") in ~18 tracked files (READMEs, `repro_guide.md`, `collect_dse.py`, `finalize.py`, `lab2_report.html`). No password/key/token anywhere. | `git grep` IP/email scan | Accept as reproducibility evidence (recommended), or scrub if course policy forbids publishing student ID/internal host; would require regenerating HTML/PDF/zip. |
| F5 | **INFO** | Largest tracked file `lab2/lab2_2/ref/Eyeriss.pdf` = 5.17 MiB (>5 MB); `gas-alpha`/`objdump-alpha` 2.2–2.5 MB given binaries; zip 3.16 MB; PDF stored twice (report + submission + inside zip). All from initial import/deliverables; no build artifacts, no `golden_result`, no tracked VCDs. Repo `.git` ≈ 16 MB, pack 6.55 MiB + loose 7.59 MiB. | size scan; `git count-objects -vH` | None required. Optionally drop `Eyeriss.pdf` if the course doesn't require reference PDFs in-repo, not necessary. |
| F6 | **INFO** | Stale wording in `report/notes/repro_guide.md:30` (zip contents described as partial) vs actual zip containing all 14 CPU + 9 conv configs; compliance_checklist A03 checkbox wording "13 组（含 pipe-fwd）". | `grep` of report/notes | Optional doc touch-up if report is regenerated for F1. |
| — | **PASS** | HEAD `64e7afc` == `origin/main`; 5 commits; 962 tracked files; final RTL hashes match (`pipe-fwd` 9 files; `conv_accel.v` `760e008e…`); report PDF / submission PDF / zip-embedded PDF all `773bab71…`; zip = staging tracked + 4 ignored VCDs; no secrets; no `golden_result`/build artifacts/VCDs tracked; `.gitignore`/`.gitattributes` effective. | §§3–6 | None for committed baseline. |

---

## 9. Action list for caller

1. **Resolve F1 (blocking clean-tree state):** confirm with the report-polish agent whether the `report/build_report.py` rewrite is final.
   - If kept: regenerate `report/lab2_report.html` and `report/Lab2_Report_team12.pdf` from the polished script, re-run `report/package_submission.py` (zip + staging + manifest) so zip/staging/PDF stay consistent, then commit `report/build_report.py`, `report/polish_prose.py`, `report/lab2_report.html`, `report/Lab2_Report_team12.pdf`, `submission/` (and `results/verify/` outputs if desired) and `git push origin main`.
   - If dropped: `git checkout -- report/build_report.py` and delete `report/polish_prose.py`; no commit needed (HEAD remains `64e7afc` == origin/main).
2. **Resolve F2:** once verification agents finish, decide whether `results/verify/{difftest2_summary.json,difftest2_summary.txt,fingerprints_lab21.md,fingerprints_lab22.md,hidden22/,vcs_final/}` get committed as evidence (preferred if they are referenced by report/notes) or left untracked. If committed, add them in the same final commit and push.
3. **After any new commit:** `git push origin main`; verify `git rev-parse HEAD` == `git ls-remote origin refs/heads/main`; re-check `git status --short` shows only transient verify outputs (if left untracked).
4. **Optional F3:** add `configs/lab2_1/pipe-fwd/` (copy from `submission/Lab2_Report_team12/lab2_1/configs/pipe-fwd/`) for 14/14 top-level config coverage, then commit+push; otherwise leave as documented gap (A03).
5. **No action needed** for F4/F5/F6 unless course policy requires scrubbing internal host info or dropping reference PDFs; F6 only worth fixing if the report is regenerated anyway.

---

## 10. Audit method notes

- All git commands were read-only; no `fetch`, `add`, `commit`, `checkout`, or reset was run. Only file written: this report (`results/verify/git_final_audit.md`).
- `git ls-remote` was executed with `GIT_SSH_COMMAND="ssh -o BatchMode=yes"` and returned `64e7afc51682b69376af40bbea8529551e62a1e9 refs/heads/main` matching local HEAD.
- Working tree was actively changing during the audit window (verification agents writing under `results/verify/`, and the report-polish edit at 21:33–21:34 +0800); the final status snapshot timestamp is recorded at the top. Re-run `git status --short` before acting.
