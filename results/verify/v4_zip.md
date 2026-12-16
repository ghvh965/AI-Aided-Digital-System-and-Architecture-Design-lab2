# Final Submission Zip Audit (v4) — `Lab2_Report_team12.zip`

- Date (local): 2026-12-16
- Auditor: wave-4 verification agent (read-only audit; **no git command run**, no submission/report/evidence file modified; the only file written is `results/verify/v4_zip.md`)
- Target: `submission/Lab2_Report_team12.zip`
  - size `4,150,124` bytes (expected `4,150,124`) ✓
  - sha256 `09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5` (matches expected) ✓
- Reference files in workspace (checked):
  - `report/Lab2_Report_team12.pdf` — `1,985,546` B, sha256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` (matches expected) ✓, 12 pages
  - `report/lab2_report.html` — sha256 `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587` (not required in zip; not present in zip — by design)
- Method: Python 3.14.4 `zipfile` / `hashlib` / `json` / `re` + PyMuPDF 1.27.2 (`fitz`) — `testzip()`, full decompress + sha256 of every entry, both manifests parsed and cross-checked against the archive, PDF text extracted, no scratch files created.

## Verdict

**PASS — the final zip is complete, hash-verified, self-consistent and free of blocking defects. 0 BLOCKER / 0 MAJOR.**

- Archive integrity OK (`testzip()` = `None`), **399** entries (expected 399), single top-level folder `Lab2_Report_team12/`, 0 duplicates, 0 absolute/drive/backslash/traversal paths, no `PENDING.txt`, no `.git`/`.pyc`/secrets, max file 1,985,546 B (PDF, well under the 5 MB VCD policy limit).
- Staging tree `submission/Lab2_Report_team12/` is **399/399 set-equal and byte-identical** to the zip contents.
- `MANIFEST.txt` and `manifest.json` both parse; **397/397** payload entries hash+size-match the archive in **both** manifests (0 mismatches, 0 missing, 0 extra); `pending = []` (`pending_items: 0`, MANIFEST `PENDING ... (0)`).
- All 4 new evidence files are present and byte-identical to the workspace (`lab2_1/audit_variants.md`, `lab2_2/audit_variants.md`, `lab2_1/difftest2/difftest2_summary.md/.json`); clean-room records (lab2_1 + lab2_2) and root `README.txt` are present.
- Zip PDF is **byte-identical** to `report/Lab2_Report_team12.pdf` (sha256 `7a8b05ff…dd31d`), 12 pages, every footer `第 N 页 / 共 12 页`; contains `0.521` (p9 table `0.521 MET`, p10 prose `…只剩 0.521 ns…`), `图 3-4` (p10 caption), **no standalone `1.68`** (only `71.68%`), **no `（自定义变体）` / `自定义变体`**.
- Config completeness 14/14 (lab2_1, 16 files each, `rtl/` 9 `.v`) and 9/9 (lab2_2, 8 files each, `sim.log` = `ALL TEST CASES PASSED (10/10)`); report §4.1 claims match the actual layout/names (every path it names exists; nothing it claims is absent or misnamed).
- README.txt layout counts (14/9), paths, key results (56/56 CPI 3.160133088; pipe-combo 2.824732 / 148,249.8; iter-mul1 141,910.8; lab2_2 10/10 1710; P_OC3_TK9 150; OVL 303 / 33,151.4; Pareto 7 / 8) all verified accurate; only wording nits flagged (Issues M3, N1–N3).
- Non-blocking issues only (see Issue List): stale, addendum-less `audit_variants.md` files (lab2_1 one also predates and omits `pipe-combo`, and claims variants were not synthesized; lab2_2 one claims TK/OVL variants were not synthesized) — contradicted by the artifacts actually in the zip and (for lab2_2) covered by its audit report addendum; one misleading README phrase (`GIVEN_SUPPORT_NOTES.txt` called an "unchanged given file"); static `PENDING.txt` layout line in MANIFEST header.

## Snapshot Metrics

| Item | Value |
|---|---|
| Zip size / sha256 | 4,150,124 B / `09157351…404c5` (matches expected) |
| Entries | 399 file entries, 0 directory entries, 0 duplicates, empty zip comment |
| Prefix check | all 399 start with `Lab2_Report_team12/`; 0 leading `/`, drive letter, backslash, `..`, `//` |
| `testzip()` | `None` (all CRCs OK, all entries decompressed) |
| Payload files (hashed in manifests) | 397 (= 399 − `MANIFEST.txt` − `manifest.json`), `totals.payload_files = 397` ✓ |
| Payload bytes (manifest) | 9,976,984; + MANIFEST.txt 87,431 + manifest.json 134,885 = **10,199,300** = unpacked total ✓ |
| Uncompressed total | 10,199,300 B (9.73 MiB); compressed data 4,071,308 B + 78,816 overhead; ratio 0.399 (2.51×) |
| Largest entry | `Lab2_Report_team12.pdf` 1,985,546 B; largest VCD `lab21_04-branch.vcd` 1,447,607 B; none > 5 MB (`vcd_max_bytes = 5,242,880`) |
| Compression / flags | deflate (type 8) for all 399; encrypted flags all false; create_system all 0 (FAT) |
| Entry timestamps | all `2026-12-16 22:00:46` (single build burst; manifest `generated_utc 2026-12-16T14:00:47Z`) |
| Extension census | `.v` 178, `.json` 65, `.rpt` 46, `.csv` 39, `.s` 20, `.txt` 18, `.log` 12, `.png` 6, `.md` 5, `.vcd` 4, `.f` 3, `.py` 2, `.pdf` 1 (Σ = 399) |
| Staging tree `submission/Lab2_Report_team12/` | 399/399 files set-equal and byte-identical to zip contents |
| Embedded PDF | 1,985,546 B, sha256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d`, 12 pages, title `Lab 2 实验报告（第 12 组）`, creation `D:20261216140028+00'00'` |

### Size by group

| Group | Files | Uncompressed bytes |
|---|---:|---:|
| (root) `Lab2_Report_team12.pdf`, `README.txt`, `MANIFEST.txt`, `manifest.json` | 4 | 2,211,169 |
| `lab2_1/rtl/` | 8 | 36,638 |
| `lab2_1/configs/` (14 configs × 16) | 224 | 1,821,130 |
| `lab2_2/rtl/` | 3 | 8,009 |
| `lab2_2/configs/` (9 configs × 8) | 72 | 275,232 |
| `EVIDENCE_OPTIONAL/` | 88 | 5,847,122 |
| **Total** | **399** | **10,199,300** |

## 1. Archive integrity & hygiene

| Check | Result |
|---|---|
| `zipfile.testzip()` | `None` → OK |
| Entry count | 399 (expected 399; 397 payload + 2 manifests) ✓ |
| Duplicate entry names | 0 ✓ |
| Absolute / drive / backslash / traversal paths | 0 ✓ |
| Single top-level folder | `Lab2_Report_team12/` ✓ (root files: PDF, README.txt, MANIFEST.txt, manifest.json) |
| Directory entries | 0 (all files) ✓ |
| Empty (0-byte) files | 0 ✓ |
| Unpacked size sane | 10,199,300 B total (9.73 MiB), ratio 0.399, max file 1.99 MB (PDF), VCDs 0.26–1.45 MB — plausible ✓ |
| Symlinks / unusual modes / encryption | none (FAT create_system, deflate, no encryption flags, empty comment) ✓ |
| Staging dir equals zip | 399/399 set-equal, 0 hash diffs ✓ |

## 2. Manifests

| Check | `MANIFEST.txt` (87,431 B, 547 lines) | `manifest.json` (134,885 B) |
|---|---|---|
| Parses | 547 lines, 397 hash lines parsed with regex | valid JSON, keys `schema,package,team,generated_utc,generator,workspace,original_package_dir,policy,lab2_1,lab2_2,optional_evidence,pending,notes,totals,files` |
| Payload entries | 397 | 397 (`files` list) |
| Entries hash+size-match zip | 397/397 ✓ | 397/397 ✓ (each re-read and re-hashed) |
| `MANIFEST.txt` ≡ `manifest.json` payload set | **identical** (path → size, sha256) ✓ | — |
| Unlisted zip entries | — | 0 payload entries unlisted; only `manifest.json` + `MANIFEST.txt` excluded from self-hash (`policy.manifests_excluded_from_self_hash`) ✓ |
| Missing entries | 0 | 0 |
| Pending | `PENDING - expected items not yet present (0)` | `pending: []`, `totals: {payload_files: 397, payload_bytes: 9,976,984, pending_items: 0}` ✓ |
| Metadata | `team12`, generated `2026-12-16T14:00:47Z` | `team: team12`, `package: Lab2_Report_team12`, `optional_evidence`: 88/88 `included`, 1 note (pipe-nofwd 8-file baseline fill) |
| `README.txt` / PDF in payload | yes | yes (`README.txt`, `Lab2_Report_team12.pdf` among the 397) |

Required new/changed evidence entries (all present, hashes verified in manifest and byte-equal to workspace source):

| Entry | Size | Workspace source | Equal |
|---|---:|---|---|
| `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` | 50,020 | `results/lab2_1/audit_variants.md` | ✓ |
| `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` | 32,939 | `results/lab2_2/audit_variants.md` | ✓ |
| `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md` | 8,836 | `results/verify/difftest2_summary.md` | ✓ |
| `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.json` | 91,458 | `results/verify/difftest2_summary.json` | ✓ |
| `EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/{README.txt,cases.csv,summary.json}` | 75,900 (3) | `results/lab2_1/cleanroom_repro/` | ✓ |
| `EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/{README.txt,sim.log}` | 11,342 (2) | `results/lab2_2/cleanroom_repro/` | ✓ |
| `README.txt` (root) | 3,307 | — | ✓ (UTF-8, first line `Lab 2 submission package - 第 12 组 (Team 12)`) |

## 3. `Lab2_Report_team12/README.txt` accuracy

| README statement | Actual zip | Verdict |
|---|---|---|
| PDF `12 pages, Chinese` | 1,985,546 B, 12 pages, title `Lab 2 实验报告（第 12 组）` | ✓ |
| `lab2_1/rtl/` 6 student modules (final baseline pipe-fwd) `pipeline/if/id/ex/mem/wb` + `dse_rtl.f` + `GIVEN_SUPPORT_NOTES.txt` | 8 files exactly; 6 `.v` byte-identical to `configs/pipe-fwd/rtl/`; `pipeline.v` sha `03b0386f…` = audited baseline; `dse_rtl.f` sha `2342b07e…` = original `lab2_1/dse/rtl.f` | ✓ (wording nit M3) |
| `lab2_1/configs/<cfg>/` **14** configs (`iter-mul1/2/4/8/16/32`, `pipe-alusub`, `pipe-bid`, `pipe-combo`, `pipe-earlyld`, `pipe-fwd`, `pipe-nofwd`, `pipe-nohaz`, `serial`) | exactly those 14, each 16 files: `rtl/` 9 `.v` + `sim_summary.json/.csv` + `dse_summary.json/.csv` + `run_manifest.json` + `area.rpt` + `timing.rpt` | ✓ |
| `lab2_2/rtl/` `conv_accel.v` (final `P_OC=1`), `run_conv.f`, `dse_rtl.f` | 3 files; `conv_accel.v` sha `760e008e…` = `configs/P_OC1/conv_accel.v`; `.f` files byte-identical to Downloads originals | ✓ |
| `lab2_2/configs/<cfg>/` **9** configs (`P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL`) | exactly those 9, each 8 files: `conv_accel.v, sim.log, frame_cycles.txt, dse_summary.json/.csv, run_manifest.json, area.rpt, timing.rpt` | ✓ |
| `EVIDENCE_OPTIONAL/` audit reports (with post-audit addenda), variant audits, clean-room records, VCS logs, difftest summaries, VCDs + PNGs, report figures | 88 files: both `audit_report.md` carry post-audit addenda; both `audit_variants.md` present (but no addendum — see M1/M2); both cleanrooms; both VCS dirs; `difftest/` + `difftest2/`; 4 VCDs + `waveforms/README.txt`; 6 PNGs under `report_assets/` | ✓ with caveat M1/M2/N2 |
| `MANIFEST.txt / manifest.json ... PENDING count: 0` | 397 payload entries each, `pending []`, `PENDING ... (0)` | ✓ |
| Key results lab2_1: 56/56, mean CPI `3.160133088` (pipe-fwd); 14 configs at 30 ns all timing MET; best CPI pipe-combo `2.824732` (`148,249.8 µm²`); smallest area iter-mul1 `141,910.8 µm²`; Pareto 7 | pipe-fwd 56/56 CPI `3.160133088038037`; all 14 `clock_period_ns=30.0`, `status=ok`, `timing_met=true`; pipe-combo CPI `2.824731775` = 2.824732, area `148249.758` → 148,249.8; iter-mul1 area `141910.848` → 141,910.8; recomputed Pareto front = {iter-mul1, iter-mul2, iter-mul4, iter-mul8, iter-mul16, pipe-alusub, pipe-combo} = **7** | ✓ |
| Key results lab2_2: 10/10, C09f1/C10f1/C10f2 = 1710/1710/1710 (P_OC1); 9 configs at 10 ns all timing MET; fastest P_OC3_TK9 150; balanced P_OC3_TK2_OVL 303 cycles `33,151.4 µm²`; Pareto 8 | all 9 `ALL TEST CASES PASSED (10/10)`, 10 PASS / 0 FAIL; P_OC1 frame cycles 1710/1710/1710; all `clock_period_ns=10.0`, `timing_met=true`; TK9 150; OVL 303, area `33151.36` → 33,151.4; recomputed Pareto front = {P_OC1, P_OC2, P_OC3, P_OC3_TK2, OVL, TK3, TK5, TK9} = **8** | ✓ |
| Quick-start: lab2_1 copy 6 `.v` over `lab2_1/verilog/`, `make xrun` → 56/56 CPI 3.160133088; lab2_2 copy `conv_accel.v` over `src/`, `make xrun` → 10/10, 1710 cycles; `source /etc/profile.d/eda.sh` | sensible and consistent with report §4.2 / Makefiles / clean-room READMEs | ✓ (nit N1/N3) |

## 4. Embedded PDF

| Check | Result |
|---|---|
| Zip PDF sha256 / size | `7a8b05ff…dd31d` / 1,985,546 B — **byte-identical** to `report/Lab2_Report_team12.pdf` ✓ |
| Page count | 12 ✓ |
| Footers | `第 1 页 / 共 12 页` … `第 12 页 / 共 12 页` on pages 1–12 ✓ |
| `0.521` | 2 occurrences: p9 `0.521 MET` (P_OC3_TK2 slack row); p10 prose `…P_OC3_TK2 只剩 0.521 ns…` ✓ |
| `图 3-4` | p10: `图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★）` ✓ |
| `第 12 页 / 共 12 页` | p12 ✓ |
| `1.68` | only inside `71.68%` (1 occurrence) ✓ |
| `（自定义变体）` / `自定义变体` | 0 occurrences ✓ |
| `teamXX`, `待补`, `TODO`, `TBD`, `placeholder`, `共 11/13 页` | 0 occurrences ✓ |
| `PENDING` | 1 benign occurrence on p11 §4.1: `…并内置缺失项（PENDING）清单，本次为 0 项` ✓ |
| Title / team | `Lab 2 实验报告（第 12 组）`, body contains `第 12 组` and `Team 12` ✓ |

## 5. Config completeness & report §4.1

| Check | Result |
|---|---|
| lab2_1 configs | 14/14, each exactly 16 files: `rtl/` with 9 `.v` (`cachemem, ex_stage, icache, id_stage, if_stage, mem_stage, pipeline, regfile, wb_stage`) + `sim_summary.json` + `sim_cases.csv` + `dse_summary.json` + `dse_summary.csv` + `run_manifest.json` + `area.rpt` + `timing.rpt` ✓ |
| lab2_1 sim | all 14 `all_cases_passed=true`, `test_count=56`, `sim_cases.csv` 57 lines (header+56), `simulator=xrun` ✓ |
| lab2_1 DSE | all 14 `status=ok`, `timing_met=true`, `clock_period_ns=30.0`, `cell_area_um2`/`worst_slack_ns` populated, `dse_summary.csv` 2 lines, `area.rpt` 1.2–1.4 KB, `timing.rpt` 10.8–21.9 KB ✓ |
| lab2_1 manifest↔RTL | `run_manifest.json` `input_files` hashes for 126 `.v` entries (14 × 9) all match the archived `rtl/` files ✓; all `cachemem/icache/regfile.v` across all 14 configs equal the given originals ✓ |
| lab2_2 configs | 9/9, each exactly 8 files: `conv_accel.v`, `sim.log`, `frame_cycles.txt`, `dse_summary.json`, `dse_summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt` ✓ |
| lab2_2 sim | all 9 `sim.log` contain `ALL TEST CASES PASSED (10/10)` (10 `[PASS]`, 0 `[FAIL]` each) ✓ |
| lab2_2 DSE | all 9 `status=ok`, `timing_met=true`, `clock_period_ns=10.0`, `dse_summary.csv` 2 lines; `run_manifest` conv_accel sha matches archived `conv_accel.v` for all 9 ✓ |
| lab2_2 frame cycles | `frame_cycles.txt` C09f1/C10f1/C10f2 equal in all 3: P_OC1 1710, P_OC2 1170, P_OC3 630, P_OC3_TK2 390, P_OC3_TK2_OVL 303, P_OC3_TK3 270, P_OC3_TK5 210, P_OC3_TK9 150, P_OC2_TK2 690 ✓ |
| Report §4.1 vs actual | `lab2_1/rtl/` (6 student `.v` + `dse_rtl.f`; given `regfile/icache/cachemem/sys_defs.vh` unmodified, hashes recorded in `GIVEN_SUPPORT_NOTES.txt` — verified present & accurate); `lab2_1/configs/<cfg>/` (9 `.v` snapshot + 7 sim/DSE records); `lab2_2/rtl/` (`conv_accel.v` P_OC=1 + `run_conv.f` + `dse_rtl.f`, latter two original ✓); `lab2_2/configs/<cfg>/` (8 files); `EVIDENCE_OPTIONAL/` (audits, VCS logs, difftest summaries, VCD+PNG, cleanroom records for both labs); `MANIFEST.txt/manifest.json` PENDING 0 — **every named path exists with that exact name; no inaccurate claim** (N6: README.txt and `report_assets/` figures are not enumerated in §4.1, omission only) ✓ |

### lab2_1 config table (from archived summaries)

| Config | sim | mean CPI | area µm² | cells | slack ns | MET | files |
|---|---:|---:|---:|---:|---:|---|---:|
| iter-mul1 | 56/56 | 7.817825 | 141,910.848 | 31,388 | 19.352 | ✓ | 16 |
| iter-mul2 | 56/56 | 5.425227 | 142,421.001 | 31,479 | 19.336 | ✓ | 16 |
| iter-mul4 | 56/56 | 4.228927 | 143,467.196 | 31,775 | 19.356 | ✓ | 16 |
| iter-mul8 | 56/56 | 3.630778 | 144,848.474 | 32,208 | 19.354 | ✓ | 16 |
| serial | 56/56 | 4.996970 | 145,943.806 | 32,544 | 17.571 | ✓ | 16 |
| iter-mul16 | 56/56 | 3.347306 | 146,476.044 | 32,663 | 19.361 | ✓ | 16 |
| pipe-alusub | 56/56 | 3.160133 | 147,743.906 | 32,774 | 19.194 | ✓ | 16 |
| pipe-combo (★ best CPI) | 56/56 | **2.824732** | 148,249.758 | 32,996 | 12.356 | ✓ | 16 |
| pipe-nofwd | 56/56 | 3.545851 | 148,890.615 | 33,604 | 19.931 | ✓ | 16 |
| iter-mul32 | 56/56 | 3.254401 | 149,609.926 | 33,493 | 19.331 | ✓ | 16 |
| pipe-bid | 56/56 | 3.056454 | 150,440.969 | 34,239 | 11.773 | ✓ | 16 |
| pipe-nohaz | 56/56 | 3.097330 | 150,444.150 | 34,254 | 18.916 | ✓ | 16 |
| pipe-fwd (baseline) | 56/56 | 3.160133 | 150,491.320 | 34,294 | 18.944 | ✓ | 16 |
| pipe-earlyld | 56/56 | 2.966699 | 150,775.779 | 34,406 | 18.039 | ✓ | 16 |

### lab2_2 config table (from archived summaries)

| Config | sim log | C09f1/C10f1/C10f2 | area µm² | cells | slack ns | MET | files |
|---|---|---|---:|---:|---:|---:|---:|
| P_OC1 (baseline) | 10/10 | 1710/1710/1710 | 14,198.258 | 3,896 | 2.467 | ✓ | 8 |
| P_OC2 | 10/10 | 1170/1170/1170 | 16,009.644 | 4,610 | 2.441 | ✓ | 8 |
| P_OC3 | 10/10 | 630/630/630 | 18,146.982 | 5,488 | 2.273 | ✓ | 8 |
| P_OC2_TK2 | 10/10 | 690/690/690 | 25,149.483 | 7,995 | 0.005 | ✓ | 8 |
| P_OC3_TK2 | 10/10 | 390/390/390 | 30,123.360 | 9,827 | 0.521 | ✓ | 8 |
| P_OC3_TK2_OVL | 10/10 | 303/303/303 | 33,151.360 | 11,000 | 0.023 | ✓ | 8 |
| P_OC3_TK3 | 10/10 | 270/270/270 | 39,591.946 | 13,788 | 0.002 | ✓ | 8 |
| P_OC3_TK5 | 10/10 | 210/210/210 | 58,228.074 | 21,674 | 0.000 | ✓ | 8 |
| P_OC3_TK9 (★ fastest) | 10/10 | 150/150/150 | 95,090.133 | 37,150 | 0.000 | ✓ | 8 |

Pareto recomputation (minimise area, minimise CPI/avg cycles, strict dominance): lab2_1 front = 7 configs (as README); lab2_2 front = 8 configs (as README; `P_OC2_TK2` is dominated by `P_OC3`).

## 6. Evidence checks

### Audit reports

| File | Post-audit addendum / pointer | Content |
|---|---|---|
| `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` (21,378 B, 124 lines) | **Yes** — `## Post-audit addendum (2026-12-16, appended after final packaging)` at end | resolves F-07 (workspace `pipeline.v` restored to audited `03b0386f…`), explains missing `golden_result` (symlink), states no RTL changes after audit; body findings F-01 (MINOR) / F-02..F-08 (NOTE) remain; verdict `PASS with notes`, 0 BLOCKER / 0 MAJOR |
| `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` (31,007 B, 210 lines) | **Yes** — body-level `> Post-audit note (2026-12-16)` pointer (L151) **and** `## Post-audit addendum (2026-12-16, appended after DSE sweep completed)` at end | addendum supersedes the pending/not-yet notes in F4 and the DSE table: report written, DSE complete for all 9 configs (10/10 sim, 10 ns synthesis, `summary.*` + `run_manifest.json` + `frame_cycles.txt` + RTL snapshot, all timing-MET); F2 exercised by hidden 1×1×1 test; verdict `PASS`, 0 BLOCKER / 0 MAJOR, 4 MINOR (F1–F4) / 6 NOTE (F5–F10) |

### Variant audits

| File | Verdict counts | Expected | Notes |
|---|---|---|---|
| `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` (32,939 B, 233 lines) | **PASS-with-tests: 6** (`P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5`); **PASS-with-notes: 3** (`P_OC3_TK9, P_OC2_TK2, P_OC3_TK2_OVL`); SUSPECT: 0 | 6 + 3 ✓ **matches** | 9/9 variants covered; all have real 10/10 logs, cycles match closed-form model. **Stale in-file lines, no addendum (M2):** TK2/TK3/TK5/TK9/P_OC2_TK2 rows say `synthesis not yet run`; finding V4 says only `frame_cycles.txt` present, no `summary.json` for the six TK/OVL variants — contradicted by the 9/9 DSE summaries in the zip; superseded by `lab2_2/audit_report.md` post-audit addendum, not by this file |
| `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` (50,020 B, 577 lines) | **PASS-with-tests: 2** (`pipe-alusub`, `serial`); **PASS-with-notes: 10** (`pipe-nofwd, iter-mul1/2/4/8/16/32, pipe-nohaz, pipe-bid, pipe-earlyld`); SUSPECT: 0; + `pipe-fwd` reference | (6+3 is the lab2_2 expectation; lab2_1 is a different set) | Covers **12 of 13** non-baseline configs — **`pipe-combo` is absent** (L19-21 say "All 12 variants"; pipe-combo is covered only by `difftest2` 30/30 match and the report/DSE archives). **Stale lines, no addendum (M1):** L42 `no synthesis run yet`; L391-392 `synthesis/DSE was not run for variants (see §9) so the area claim is not yet measured` (dangling ref — §9 is `serial`); N-08 `no synthesis/DSE run yet for variants ... area claim is unverified`; N-10 `Only dse_pipe-fwd/ has a synthesis summary; there are no dse_<cfg> area/timing results yet`. All contradicted by the 14/14 DSE results in the zip; `audit_report.md` addendum does **not** mention this |

### difftest2

| Check | Result |
|---|---|
| `difftest2_summary.md` (8,836 B) | `Verdict: ALL MATCHED — 0 mismatches across 9 newer variants × 30 random programs (270 variant-vs-baseline comparisons)`; table 30 run / 30 matched / 0 mismatched for each of `pipe-earlyld, pipe-bid, pipe-nohaz, pipe-alusub, pipe-combo, iter-mul16, iter-mul32, iter-mul4, iter-mul2` ✓ |
| `difftest2_summary.json` (91,458 B) | `programs` len 30, `variants_compared` len 9, `variant_totals`: each `matched: 30, mismatched: 0` (Σ 270 comparisons, 0 mismatch) ✓; `baseline: base`; `compile` 10/10 ✓ |

### Clean-room & VCS records

| Record | Result |
|---|---|
| `lab2_1/cleanroom_repro/` (README 6,898 B, `cases.csv` 2,780 B, `summary.json` 66,222 B) | `ALL TEST CASES PASSED (56/56)`, `Mean CPI ... 3.160133088`; summary `all_passed=true, test_count=56, mean_cpi=3.160133088038037`; `cases.csv` byte-identical to baseline claimed, byte-equal to workspace record ✓ |
| `lab2_2/cleanroom_repro/` (README 7,012 B, `sim.log` 4,330 B) | `PASS 10/10 ("ALL TEST CASES PASSED (10/10)")`; sim.log contains `ALL TEST CASES PASSED (10/10)`, 3 `[FRAME] C09/C10` lines; canonical sha `760e008e…` ✓ |
| `lab2_1/sim_pipe-fwd_vcs/` (README, cases.csv, summary.json) | `simulator=vcs`, `all_passed=true`, `test_count=56`, `mean_cpi=3.160133088038037` ✓ |
| `lab2_2/vcs_check/` (README, sim.log, sim_C03_waves.log) | `sim.log` contains `ALL TEST CASES PASSED (10/10)`, 3 `[FRAME] C09/C10` lines ✓ |

### Waveforms & figures

| Item | Zip size | README claim | Match |
|---|---:|---:|---|
| `waveforms/lab21_04-branch.vcd` | 1,447,607 | 1447607 | ✓ |
| `waveforms/lab21_05-loop.vcd` | 1,181,675 | 1181675 | ✓ |
| `waveforms/lab21_12-copy.vcd` | 263,724 | 263724 | ✓ |
| `waveforms/lab22_C03.vcd` | 736,564 | (not in lab2_1 README; present) | — |
| `report_assets/wave_lab21_branch.png` | 288,173 | 288173 (2400×1187, 150 dpi) | ✓ dims 2400×1187 |
| `report_assets/wave_lab21_mem.png` | 498,417 | 498417 (2400×1812) | ✓ dims 2400×1812 |
| `report_assets/lab22_wave_C03.png` | 478,083 | 478083 (2550×1729) | ✓ dims 2550×1729 |

- 4 VCDs all start with `$date` ✓ (`Dec 16, 2026 12:47:08` / `12:52:35` / `12:47:15`; lab22 `Wed Dec 16 12:48:33 2026`).
- 6 PNGs in `EVIDENCE_OPTIONAL/report_assets/` are **byte-identical to current workspace `report/assets/`** (the workspace has exactly those 6 PNGs):
  - `fig_lab21_cpi_cases.png` 76,108 sha `fde6e20665a6691e…` ✓
  - `fig_lab21_pareto.png` 79,521 sha `0faf4078d68cf618…` ✓
  - `fig_lab22_pareto.png` 84,984 sha `c00c905418922c24…` ✓
  - `lab22_wave_C03.png` 478,083 sha `4194648330510d03…` ✓
  - `wave_lab21_branch.png` 288,173 sha `ccf2d19102a797c5…` ✓ (enlarged PNG)
  - `wave_lab21_mem.png` 498,417 sha `e2efc06d7479d87f…` ✓ (enlarged PNG)

### Other evidence in zip (counts)

`lab2_1/difftest/` 60 files (difftest.py, gen_progs.py, summaries, 20 `progs/*.s`, 4 RTL snapshots × 9 `.v`), `lab2_2/vcs_check/` 3, `lab2_2/cleanroom_repro/` 2, `report_assets/` 6, `waveforms/` 5 → total `EVIDENCE_OPTIONAL` 88 files / 5,847,122 B.

## 7. Forbidden / stale scan

| Pattern (all 399 entries decompressed and scanned; text + binary) | Hits |
|---|---|
| `teamXX` (case-insensitive) | 0 ✓ |
| `待补` | 0 ✓ |
| `BEGIN ... PRIVATE KEY`, `ssh-rsa/ed25519 AAAA…`, `password=`/`password:`, `ghp_…`/`github_pat_`/`AKIA…` | 0 ✓ |
| `.git` / `.pyc` mentions, and filenames matching `.pyc/.pyo/.git/.key/.pem/.exe/.dll/.so/.DS_Store/Thumbs.db` | 0 ✓ |
| `PENDING.txt` file in archive | absent ✓ (MANIFEST header only mentions it in static layout text — N4) |

Stale `pending` / `not run` / `not yet` lines found in evidence (all identified, with disposition):

| File | Line(s) | Stale statement | Superseded? |
|---|---|---|---|
| `lab2_1/audit_variants.md` | 42, 391-392, N-08, N-10 | `no synthesis run yet` / `synthesis/DSE was not run for variants ... not yet measured` / `no dse_<cfg> area/timing results yet` | **No in-file addendum.** Contradicted by 14/14 DSE results in zip; `lab2_1/audit_report.md` addendum does not address it → **M1** |
| `lab2_2/audit_variants.md` | 20-21, 23, 24, V4 | `synthesis not yet run` for TK2/TK3/TK9/P_OC2_TK2; V4 `Only frame_cycles.txt present; no summary.json ... for the six TK/OVL variants` | **No in-file addendum.** Contradicted by 9/9 DSE summaries in zip; superseded by `lab2_2/audit_report.md` post-audit addendum → **M2** |
| `lab2_2/audit_report.md` | body L151, L166, L177, F4(a) | audit-time snapshot `report ... pending`, `DSE sweep still running`, `TK2/TK3/TK5 ... no DSE summary yet` | **Yes** — explicitly flagged by body-level Post-audit note and superseded by the end-of-file Post-audit addendum ✓ |
| `lab2_1/audit_report.md` | L58 `imem_fill_pending` | RTL signal name, not stale | n/a |
| `difftest2_summary.md` | L105 `no synthesis run` | describes difftest only (correct — difftest does not synthesize) | n/a |
| `README.txt` | L7 `PENDING count: 0 at packaging time` | accurate (`pending []`) | n/a |
| PDF p11 | `缺失项（PENDING）清单，本次为 0 项` | accurate | n/a |
| `lab2_2/configs/P_OC3_TK2_OVL/conv_accel.v` | L65/L242 `pending-bank`, `pending/ongoing` | RTL comments, not stale | n/a |

## Issue List

### BLOCKER — 0
### MAJOR — 0

### MINOR

- **M1 — `EVIDENCE_OPTIONAL/lab2_1/audit_variants.md` is stale and incomplete (no addendum).**
  Written before the DSE sweep: L42 / L391-392 / N-08 / N-10 state that variant synthesis/DSE was "not run yet" and "there are no `dse_<cfg>` area/timing results yet", and L391-392 cross-reference "§9" which is actually the `serial` section. The zip contains complete 30 ns DSE results for all 14 configs. In addition the file reviews only 12 variants (2 PASS-with-tests / 10 PASS-with-notes) and **does not cover `pipe-combo`** (the best-CPI, README-highlighted config); `pipe-combo` is covered only by `difftest2` (30/30 match vs baseline) and the DSE archives. `lab2_1/audit_report.md`'s post-audit addendum does not mention this, and README's "audit reports (with post-audit addenda)" is therefore only true for the two `audit_report.md` files. Deliverable data unaffected (0 functional findings, package self-consistent), so non-blocking.
- **M2 — `EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` is stale (no addendum in file).**
  Rows L20/21/23/24 say synthesis "not yet run" for TK2/TK3/TK9/P_OC2_TK2 and finding V4 says the six TK/OVL variants have "Only `frame_cycles.txt` present; no `summary.json`/`summary.csv`/`run_manifest.json`/area-timing reports". The zip now contains all of those for 9/9 configs (all timing-MET). Mitigated: `lab2_2/audit_report.md` carries a body-level post-audit note and an end addendum stating the sweep is complete; this is the only stale-but-unmarked file pair issue. Verdict counts themselves (6 PASS-with-tests + 3 PASS-with-notes, SUSPECT 0) match the expected 6+3 and remain valid (RTL unchanged).
- **M3 — `README.txt` wording: `GIVEN_SUPPORT_NOTES.txt` described as an "unchanged given file".**
  Line reads: `… plus dse_rtl.f and GIVEN_SUPPORT_NOTES.txt (unchanged given files)`. In fact `GIVEN_SUPPORT_NOTES.txt` is a team-generated packaging note (`Generated (UTC): 2026-12-16T14:00:46Z`) documenting the hashes of the given files; only `dse_rtl.f` is an unchanged given file. Content of the note is accurate; only the README parenthetical is imprecise.

### NOTE (informational / nits)

- **N1 — README synthesis quick-start is abbreviated.** `make dse DSE_ARGS='--name <cfg>'` omits `SIM_SUMMARY=...` that report §4.2 uses (`make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'`). It still runs because the lab2_1 Makefile treats `SIM_SUMMARY` as optional (`$(if $(strip $(SIM_SUMMARY)),--sim-summary ...)`), but the fingerprint cross-check is skipped; README does point to report §4.2.
- **N2 — README "audit reports (with post-audit addenda)"**: only `audit_report.md` ×2 have addenda; `audit_variants.md` ×2 do not (see M1/M2).
- **N3 — README `# Other DSE configs: overlay the config's rtl files and repeat.`** is loose for lab2_2 (the only RTL file is `configs/<cfg>/conv_accel.v`, no `rtl/` subdir).
- **N4 — `MANIFEST.txt` layout header** contains the static line `Lab2_Report_team12.pdf  report PDF (PENDING.txt placeholder if not yet produced)`; no `PENDING.txt` exists in the zip and `PENDING ... (0)` confirms none missing. Harmless template text.
- **N5 — `pipe-nofwd` RTL fill (transparent, benign).** Original `configs/lab2_1/pipe-nofwd/` shipped only `pipeline.v`; the archive's `configs/pipe-nofwd/rtl/` completes the other 8 files from the audited baseline snapshot. Verified: only `pipeline.v` differs from `configs/pipe-fwd/rtl/`; all given-module hashes across all 14 configs equal the originals; declared in `manifest.json.notes`.
- **N6 — Report §4.1 enumeration** does not list `README.txt` or the 6 PNGs under `EVIDENCE_OPTIONAL/report_assets/` (PDF/§4.1 only says "波形图"), and §4.1's "EVIDENCE_OPTIONAL ... 洁净室复现记录（lab2_1 与 lab2_2 各自一套）" is accurate. Nothing claimed is missing; enumeration is simply not exhaustive.
- **N7 — PDF contains the word `PENDING` once** (p11, §4.1) in the accurate sentence "内置缺失项（PENDING）清单，本次为 0 项"; not a placeholder.

## Audit tooling note

Checks performed with `python` 3.14.4 (`zipfile`, `hashlib`, `json`, `struct`, `re`) and `fitz` (PyMuPDF 1.27.2). All reads were read-only; no temporary or workspace files other than `results/verify/v4_zip.md` were created. No git command was run.
