# lab2_2 DSE Fingerprints & Result-Integrity Verification

- Date: 2026-12-16
- Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Scope: read-only verification of all 9 lab2_2 DSE configurations (`P_OC1`, `P_OC2`, `P_OC3`, `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5`, `P_OC3_TK9`, `P_OC2_TK2`, `P_OC3_TK2_OVL`): RTL/SHA fingerprints, sim logs, frame-cycle formula, `summary.json` / `summary.csv` / `area.rpt` / `timing.rpt` / `gates.rpt` consistency, and path-portability scan.
- Method: inline Python (hashlib/re/json/csv/difflib) + shell inspection; no `git`; no lab/result files modified; only this file written.

## 0. Overall verdict

**PASS — all 9 configs consistent; 0 blockers, 0 hard mismatches.**

- 9/9 config SHA-256 == RTL SHA-256 in `run_manifest.json` (`input_files[0]`, `src/conv_accel.v`).
- 9/9 sim logs: `ALL TEST CASES PASSED (10/10)`, 10 `[PASS]` lines, 0 `[FAIL]`; frame cycles match `frame_cycles.txt` exactly and match the closed-form cost model.
- 9/9 `summary.json` values match `summary.csv`, `area.rpt`, and `timing.rpt`; all 9 `timing_met = true` / `MET`; `clock_period_ns = 10.0` (10000 ps).
- All core artifacts (`summary.json`, `summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`, `frame_cycles.txt`, `sim.log`) are present for every config; only `gates.rpt` is partial (P_OC1/2/3 only).
- No `C:/Users/...` or drive-letter paths in any `run_manifest.json` (or any `dse_*` file). Only non-blocking notes (see Findings): stale comments in 2 configs, zero/tiny slack margins in 5 variants, `architecture_params: {}` traceability, remote Linux `/home/...` run directories, TB-side BNDMEM warning.

## 1. Main per-config table

| cfg | sim 10/10 | cycles sim (C09f1 / C10f1 / C10f2 = avg) vs `frame_cycles.txt` | area (um^2) / cells | worst slack / timing | sha256 cfg vs manifest | csv + manifest present | notes |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| P_OC1 | PASS 10/10, 0 FAIL | 1710 / 1710 / 1710 = 1710.00 vs 1710 / 1710 / 1710, avg 1710.00 (match) | 14198.258 / 3896 | +2.467 ns (2467 ps) MET | match `760e008e...` | yes / yes | gates.rpt present, sums match; canonical hash |
| P_OC2 | PASS 10/10, 0 FAIL | 1170 / 1170 / 1170 = 1170.00 vs 1170 / 1170 / 1170, avg 1170.00 (match) | 16009.644 / 4610 | +2.441 ns (2441 ps) MET | match `9fe39e5a...` | yes / yes | gates.rpt present (sum 16009.643 vs 16009.644 rounding only) |
| P_OC3 | PASS 10/10, 0 FAIL | 630 / 630 / 630 = 630.00 vs 630 / 630 / 630, avg 630.00 (match) | 18146.982 / 5488 | +2.273 ns (2273 ps) MET | match `90cad862...` | yes / yes | gates.rpt present, sums match |
| P_OC3_TK2 | PASS 10/10, 0 FAIL | 390 / 390 / 390 = 390.00 vs 390 / 390 / 390, avg 390.00 (match) | 30123.360 / 9827 | +0.521 ns (521 ps) MET | match `a2bc4e0f...` | yes / yes | gates.rpt absent; TB recompiled (BNDMEM warning, TB-side) |
| P_OC3_TK3 | PASS 10/10, 0 FAIL | 270 / 270 / 270 = 270.00 vs 270 / 270 / 270, avg 270.00 (match) | 39591.946 / 13788 | +0.002 ns (2 ps) MET | match `2704d799...` | yes / yes | very thin slack (2 ps); TB recompiled (BNDMEM warning, TB-side) |
| P_OC3_TK5 | PASS 10/10, 0 FAIL | 210 / 210 / 210 = 210.00 vs 210 / 210 / 210, avg 210.00 (match) | 58228.074 / 21674 | 0.000 ns (0 ps) MET | match `8a9aff69...` | yes / yes | zero-margin MET |
| P_OC3_TK9 | PASS 10/10, 0 FAIL | 150 / 150 / 150 = 150.00 vs 150 / 150 / 150, avg 150.00 (match) | 95090.133 / 37150 | 0.000 ns (0 ps) MET | match `8752bcb8...` | yes / yes | zero-margin MET; stale comment line 10; TB recompiled (BNDMEM) |
| P_OC2_TK2 | PASS 10/10, 0 FAIL | 690 / 690 / 690 = 690.00 vs 690 / 690 / 690, avg 690.00 (match) | 25149.483 / 7995 | +0.005 ns (5 ps) MET | match `1fd158ba...` | yes / yes | thin slack (5 ps); stale comment line 10 |
| P_OC3_TK2_OVL | PASS 10/10, 0 FAIL | 303 / 303 / 303 = 303.00 vs 303 / 303 / 303, avg 303.00 (match) | 33151.360 / 11000 | +0.023 ns (23 ps) MET | match `c61518fc...` | yes / yes | gates.rpt absent; OVL formula 30*10+3 = 303 |

All 9 `frame_cycles.txt` files contain exactly the three required `[FRAME]` lines (`C09 frame 1`, `C10 frame 1`, `C10 frame 2`, each "90 outputs in N cycles") plus `average = N.00 cycles`; every value is byte-equal to the corresponding sim-log extraction and recomputed average.

## 2. Canonical P_OC1 source & given-file originals

| File | SHA-256 | Result |
| --- | --- | --- |
| `lab2/lab2_2/src/conv_accel.v` | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | identical |
| `results/lab2_2/rtl_P_OC1/conv_accel.v` | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | identical |
| `configs/lab2_2/P_OC1/conv_accel.v` | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | identical |
| `results/lab2_2/rtl_P_OC1_check/conv_accel.v` | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | identical |
| `C:/Users/DELL/Downloads/lab2/lab2/lab2_2/src/conv_accel.v` | `990e1481f5580784d2ebf34fb2dfbb0959474bf785b600dbfee153307c8d37fe` | original 41-line stub template (1348 B); differs as expected |

- All 4 canonical files are byte-identical (SHA-256 `760e008e...`, 7841 B, 217 lines).
- Full tree compare `Downloads/lab2/lab2/lab2_2` vs `lab2/lab2_2`: 15 files each, same file set; 14/15 SHA-identical; the only DIFF is the deliverable `src/conv_accel.v` (template stub 990e1481... vs solution 760e008e...).
- Testbench `src/conv_accel_tb.sv` SHA-256 = `1d3a1c727dbca0bf558ed2532de3a9be40818a88e40281815c2e0c22d5f1803b` in `lab2/lab2_2/src`, in the Downloads original, and in every `run_manifest.json` `input_files` entry.
- Other given files (Downloads == lab2/lab2_2 == manifest where applicable): `dse/dse.py` `5ae1c0a0...`, `dse/ideal_clock.sdc` `00912f34...`, `dse/synth_area.tcl` `cb6a1597...`, `run/conv.f` `85bc6f87...`, `dse/rtl.f` `a9f24860...`, `Makefile` `11a14b2d...`.

## 3. Config SHA-256 vs `run_manifest.json`

All 9 match `input_files[0]` (`path = "src/conv_accel.v"`). `rtl_files = ["src/conv_accel.v"]` in all 9; manifest also records the TB hash (matches, see §2).

| cfg | config file SHA-256 | manifest `input_files[0].sha256` | match |
| --- | --- | --- | --- |
| P_OC1 | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | same | YES |
| P_OC2 | `9fe39e5a0c7966de3e010d977a2883aac41d226210dcd51577c04d07ac00c40b` | same | YES |
| P_OC3 | `90cad8622098e7e4fece24e4911c212e53e7f11e1055fa816f2aff69cc6ffc4c` | same | YES |
| P_OC3_TK2 | `a2bc4e0f899ab1f9cf985546859e7218e30dcf1c0fbd4bedb1035960799cb106` | same | YES |
| P_OC3_TK3 | `2704d799c59cc91154df5caee8a649b60a9e85649462dda83660d6a3c907786f` | same | YES |
| P_OC3_TK5 | `8a9aff69ea66c5ad4690557081e80e4d564bd499b13c3156363a79e405de5ebb` | same | YES |
| P_OC3_TK9 | `8752bcb80221a212e9d85ac2dabda0364b551d2543d5116ded43582a5d06a154` | same | YES |
| P_OC2_TK2 | `1fd158ba35ae87349640e2eec9c2ee7f45780d1a9f3cd816b91a119567c12928` | same | YES |
| P_OC3_TK2_OVL | `c61518fcd718572e597fe7c9e697e03571d5badcaa952c24a1aec5728c7cb588` | same | YES |

Manifest metadata consistency across all 9:

- `runner_sha256 = 5ae1c0a0...` == SHA-256 of `lab2/lab2_2/dse/dse.py`; `constraint_sha256 = 00912f34...` == SHA-256 of `dse/ideal_clock.sdc`; `synthesis_script_sha256 = cb6a1597...` == SHA-256 of `dse/synth_area.tcl`; `library_sha256 = d80ed67b...` identical in all 9.
- `conditions` identical across all 9: top `conv_accel`, corner `typical, 1.2 V, 25 C`, clock 10.0 ns ideal, input/output delay 1.0 ns, transition 0.1 ns, load 0.01 pF, effort medium, max_cpus 2, area unit `um^2`, power false.
- `functional_params` identical across all 9: `IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1`.
- `architecture_params = {}` in all 9 (see Findings note 4).
- `created_utc` is a substring of `summary.json`/`summary.csv` `run_directory` for all 9 (e.g. P_OC1 `20261216T124451Z_510ceca9`).

## 4. Parameter defaults and config diffs

| cfg | P_OC default (line) | P_K default (line) | lines | matches name? |
| --- | --- | --- | ---: | --- |
| P_OC1 | 1 (19) | - | 217 | YES |
| P_OC2 | 2 (19) | - | 217 | YES |
| P_OC3 | 3 (19) | - | 217 | YES |
| P_OC3_TK2 | 3 (23) | 2 (24) | 234 | YES |
| P_OC3_TK3 | 3 (23) | 3 (24) | 234 | YES |
| P_OC3_TK5 | 3 (23) | 5 (24) | 234 | YES |
| P_OC3_TK9 | 3 (23) | 9 (24) | 234 | YES |
| P_OC2_TK2 | 2 (23) | 2 (24) | 234 | YES |
| P_OC3_TK2_OVL | 3 (30) | 2 (31) | 307 | YES |

Diff verification (`difflib`):

- `P_OC1` vs `P_OC2` and `P_OC1` vs `P_OC3`: exactly 1 changed line each — line 19 `parameter integer P_OC = 1` -> `2` / `3`. All other lines byte-identical (verified requirement: only the P_OC default line differs).
- `P_OC3_TK2` vs `P_OC3_TK3` / `P_OC3_TK5`: only line 24 (`P_K`) and line 10 comment text (matching multiplier count) differ.
- `P_OC3_TK2` vs `P_OC3_TK9`: only line 24 (`P_K = 9`) differs; line 10 comment stays "default 2*3 = 6 multipliers" (stale, see Findings 1).
- `P_OC3_TK2` vs `P_OC2_TK2`: only line 23 (`P_OC = 2`) differs; line 10 comment stays "default 2*3 = 6 multipliers" (stale, actual 2*2 = 4).
- `P_OC3_TK2_OVL`: distinct 307-line double-buffered implementation (P_OC=3, P_K=2), not a clone of TK2.

## 5. Cycle-count formula verification

Model derived from the RTL FSM (S_CALC `IN_C * ceil(K_H*K_W / P_K)` cycles, then S_EMIT `min(P_OC, OUT_C - oc_base)` cycles per output-channel group; `OUT_H*OUT_W = 5*6 = 30` spatial output groups):

- Non-overlapped variants: `cycles = 30 * SUM_{g=0..NB_OC-1} ( IN_C * ceil(9 / P_K) + min(P_OC, OUT_C - g*P_OC) )`, where `NB_OC = ceil(OUT_C / P_OC)`, `P_K = 1` if absent, `IN_C = 2`, `OUT_C = 3`.
- OVL variant: `cycles = 30 * IN_C * ceil(9 / P_K) + P_OC = 30*10 + 3 = 303` (EMIT overlapped with CALC via double-buffered accumulator banks).

| cfg | derived formula | expected | sim (all 3 frames) | `frame_cycles.txt` avg | result |
| --- | --- | ---: | ---: | ---: | --- |
| P_OC1 | 30 * 3 groups * (18+1) = 30*57 | 1710 | 1710 | 1710.00 | OK |
| P_OC2 | 30 * [(18+2)+(18+1)] = 30*39 | 1170 | 1170 | 1170.00 | OK |
| P_OC3 | 30 * (18+3) = 30*21 | 630 | 630 | 630.00 | OK |
| P_OC3_TK2 | 30 * (2*5 + 3) = 30*13 | 390 | 390 | 390.00 | OK |
| P_OC3_TK3 | 30 * (2*3 + 3) = 30*9 | 270 | 270 | 270.00 | OK |
| P_OC3_TK5 | 30 * (2*2 + 3) = 30*7 | 210 | 210 | 210.00 | OK |
| P_OC3_TK9 | 30 * (2*1 + 3) = 30*5 | 150 | 150 | 150.00 | OK |
| P_OC2_TK2 | 30 * [(10+2)+(10+1)] = 30*23 | 690 | 690 | 690.00 | OK |
| P_OC3_TK2_OVL | 30*10 + 3 | 303 | 303 | 303.00 | OK |

No discrepancy in any of the 9 configs.

## 6. Sim-log verification details

For all 9 `results/lab2_2/sim_<cfg>/sim.log`:

- Contains `ALL TEST CASES PASSED (10/10)` exactly once; 10 `[PASS]` lines with 10 distinct IDs `C01..C10`; 0 `[FAIL]` lines; `errors: 0, warnings: 0` for `module worklib.conv_accel:v` in every log.
- `[FRAME]` C09 frame 1 / C10 frame 1 / C10 frame 2 all report `90 outputs in N cycles` with N equal to the expected table above and identical across the three frames.
- Finish times (for reference): P_OC1 41396 ns, P_OC2 28416 ns, P_OC3 15436 ns, P_OC3_TK2 10526 ns, P_OC3_TK3 8656 ns, P_OC3_TK5 7216 ns, P_OC3_TK9 5686 ns, P_OC2_TK2 16406 ns, P_OC3_TK2_OVL 8536 ns.
- `sim_P_OC3_TK2`, `sim_P_OC3_TK3`, `sim_P_OC3_TK9` logs include a testbench compile warning `xmelab: *W,BNDMEM (./src/conv_accel_tb.sv,345|20): Memory index out of declared bounds.` (TB C10 line `image[(IN_H*IN_W-1)*IN_C+1] = 47;` indexes element 60 of `image[0:59]`). These logs recompiled the unmodified public TB (`src/conv_accel_tb.sv` hash matches original); the other logs are incremental compiles where only `conv_accel.v` changed, so the TB warning is not repeated. RTL itself is 0 errors / 0 warnings in all logs. No functional effect (all 10 cases pass, C10 included).

## 7. `summary.json` / `summary.csv` / `area.rpt` / `timing.rpt` / `gates.rpt` consistency

| cfg | summary.json cell_count / area / slack / met | area.rpt row (cells / area) | timing.rpt (worst path, slack) | gates.rpt sum (inst / area) | summary.csv == summary.json |
| --- | --- | --- | --- | --- | --- |
| P_OC1 | 3896 / 14198.258 / 2.467 / true | 3896 / 14198.258 | MET 2467 ps, `Slack:= 2467` | 3896 / 14198.258 | YES |
| P_OC2 | 4610 / 16009.644 / 2.441 / true | 4610 / 16009.644 | MET 2441 ps, `Slack:= 2441` | 4610 / 16009.643 (0.001 rounding) | YES |
| P_OC3 | 5488 / 18146.982 / 2.273 / true | 5488 / 18146.982 | MET 2273 ps, `Slack:= 2273` | 5488 / 18146.982 | YES |
| P_OC3_TK2 | 9827 / 30123.36 / 0.521 / true | 9827 / 30123.360 | MET 521 ps, `Slack:= 521` | absent | YES |
| P_OC3_TK3 | 13788 / 39591.946 / 0.002 / true | 13788 / 39591.946 | MET 2 ps, `Slack:= 2` | absent | YES |
| P_OC3_TK5 | 21674 / 58228.074 / 0.0 / true | 21674 / 58228.074 | MET 0 ps, `Slack:= 0` | absent | YES |
| P_OC3_TK9 | 37150 / 95090.133 / 0.0 / true | 37150 / 95090.133 | MET 0 ps, `Slack:= 0` | absent | YES |
| P_OC2_TK2 | 7995 / 25149.483 / 0.005 / true | 7995 / 25149.483 | MET 5 ps, `Slack:= 5` | absent | YES |
| P_OC3_TK2_OVL | 11000 / 33151.36 / 0.023 / true | 11000 / 33151.360 | MET 23 ps, `Slack:= 23` | absent | YES |

- `summary.csv` header is identical in all 9: `name,status,cell_count,cell_area_um2,worst_slack_ns,timing_met,clock_period_ns,architecture_params,run_directory`; single data row per file; every field equals the corresponding `summary.json` value (`status = ok`, `timing_met = True`, `clock_period_ns = 10.0`, `architecture_params = {}`, same `run_directory`; float text differences like `30123.36` vs `30123.360` are numerically equal).
- `timing.rpt` contains exactly one path (`Path 1: MET (N ps)`), `Slack:= N`, `Clock Edge: 10000` ps, 0 occurrences of `VIOLATED`; `|slack|` in ps equals `round(worst_slack_ns * 1000)` exactly for all 9; `timing_met == true` agrees with MET in all 9.
- `area.rpt`/`timing.rpt`/`gates.rpt` header `Module` is `conv_accel_IN_H5_IN_W6_IN_C2_OUT_C3_K_H3_K_W3_STRIDE1_PAD1` == `summary.json.mapped_top` for all 9. Report timestamps are after each config's manifest `created_utc` (e.g. P_OC1 created 12:44:51Z, reports 12:45:53; P_OC3_TK2_OVL created 13:03:36Z, reports 13:07:02; P_OC2_TK2 created 13:17:01Z, reports 13:19:07).
- File presence: all 9 configs have `summary.json`, `summary.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`, `frame_cycles.txt`, `sim.log`, and config RTL. `gates.rpt` exists only for P_OC1/P_OC2/P_OC3; no `mapped.v`/`mapped.sdc`/`genus.log` archived in any `dse_*` dir.

## 8. Path-portability scan (`run_manifest.json` and all `dse_*` text files)

- `C:/Users/...`, `C:\Users\...`, `Users\...`, or any Windows drive-letter path: **0 hits** in all 9 `run_manifest.json`, and 0 hits in all `dse_*` files (`summary.json`, `summary.csv`, `*.rpt`, `frame_cycles.txt`).
- `run_manifest.json` contains `"genus_executable": "/opt/eda/Cadence/GENUS191/bin/genus"` in all 9 (EDA tool path, not a local machine/user path; identical across configs).
- `summary.json` and `summary.csv` contain remote-host absolute `run_directory` paths under `/home/s2400012891/`:
  - P_OC1/P_OC2/P_OC3: `/home/s2400012891/ai-design-2026/lab2/lab2_2/build/dse/runs/<cfg>_<utc>_<id>`
  - P_OC3_TK2: `/home/s2400012891/var_tap22/build/dse/runs/...`
  - P_OC3_TK3, P_OC3_TK5: `/home/s2400012891/var_tap35/build/dse/runs/...`
  - P_OC3_TK9, P_OC2_TK2: `/home/s2400012891/var_tapx/build/dse/runs/...`
  - P_OC3_TK2_OVL: `/home/s2400012891/var_ovl22/build/dse/runs/...`
  These are remote Linux node paths (host/user-specific, non-portable in a strict sense) but not local Windows machine paths; flagged as a portability note only.

## 9. Supporting artifacts inspection (one-liners)

| Artifact | Exists | Summary |
| --- | --- | --- |
| `results/lab2_2/cleanroom_repro/` | yes (`README.txt`, `sim.log`) | Clean-room reproduction on remote node `~/var_clean22` overlaying only canonical P_OC1 RTL onto untouched originals; `sim.log` (SHA-256 `1d1e4111...`, matches README claim) has 10/10 PASS, 0 FAIL, 5x "90 outputs in 1710 cycles". |
| `results/lab2_2/vcs_check/` | yes (`README.txt`, `sim.log`, `sim_C03_waves.log`) | Synopsys VCS Q-2020.03-SP2-7_Full64 cross-check of P_OC1: full suite 10/10 PASS, 0 FAIL, 1710-cycle frames; single-case C03 + VCD log `TEST CASE C03 PASSED` with 1973-cycle frames, all matching the xrun reference. |
| `results/lab2_2/audit_report.md` | yes (29182 B, sha256 `cf41f257...`) | Static RTL audit of canonical P_OC1: PASS, 0 blockers/majors, 4 minor + 6 note findings (notably F1 `architecture_params {}`, F3 `mapped.v/sdc/genus.log` not archived, F4 report/TK DSE pending at audit time). |
| `results/lab2_2/audit_variants.md` | yes (32939 B, sha256 `18891a29...`) | Read-only audit of all 9 variants: 0 SUSPECT, 6 PASS-with-tests, 3 PASS-with-notes (stale comments TK9/P_OC2_TK2; untested OVL freeze path); written when TK/OVL synthesis was still pending — those DSE artifacts are now present and verified here. |
| `results/lab2_2/lint_report.md` | yes (39691 B, sha256 `396b236e...`) | Static lint / synthesis-risk review of all 9 variants: 0 Critical/High; 6 Medium (const div/mod in TK/OVL), 47 Low, 12 Info; documents stale comment F-11 in P_OC2_TK2/P_OC3_TK9; TK/OVL synthesis marked pending at review time. |

## 10. Findings

Hard mismatches: **none** (0 data/hash/summary/timing/sim-cycle discrepancies).

Non-blocking findings / notes:

1. **MINOR (documentation) — stale header comments.** `configs/lab2_2/P_OC2_TK2/conv_accel.v:10` says "default 2*3 = 6 multipliers" (actual defaults P_OC=2, P_K=2 -> 4); `configs/lab2_2/P_OC3_TK9/conv_accel.v:10` says "default 2*3 = 6 multipliers" (actual P_OC=3, P_K=9 -> 27). Parameter defaults, RTL behavior, SHA hashes, and sim/synthesis results are unaffected. (Same item already noted as V1 in `audit_variants.md` and F-11 in `lint_report.md`.)
2. **NOTE (timing margin) — very thin / zero slack in 5 variants.** Timing is `MET` and consistent in all 9, but margins are: TK5 0 ps, TK9 0 ps (exactly zero), TK3 2 ps, P_OC2_TK2 5 ps, OVL 23 ps (vs P_OC1 2467 ps, P_OC2 2441 ps, P_OC3 2273 ps, TK2 521 ps). Valid results, but fragile to any corner/library/effort variation; worth highlighting as a risk in the report.
3. **NOTE (portability) — remote absolute paths.** No `C:/Users/...` or Windows-local paths in any `run_manifest.json` (requirement satisfied). `run_manifest.json` embeds `/opt/eda/Cadence/GENUS191/bin/genus` and `summary.json`/`summary.csv` embed remote-host absolute `run_directory` (`/home/s2400012891/...`, differing scratch roots `ai-design-2026`, `var_tap22`, `var_tap35`, `var_tapx`, `var_ovl22`). Host/user-specific; not a local-machine leak, but non-portable if artifacts are redistributed as-is.
4. **NOTE (traceability) — `architecture_params = {}` everywhere.** `summary.json`, `summary.csv`, and `run_manifest.json` record empty architecture params for all 9 configs even though `P_OC`/`P_K` defaults differ; config identity is recoverable only via config SHA-256 == manifest `input_files[0].sha256` (verified equal for all 9). No internal inconsistency; weak explicit metadata. (Matches `audit_report.md` F1.)
5. **NOTE (artifact completeness).** `gates.rpt` present only for P_OC1/P_OC2/P_OC3 (sums match summary within 0.001 um^2 rounding); absent for the 6 TK/OVL variants. No `mapped.v`/`mapped.sdc`/`genus.log` archived in any `dse_*`. All README §4-required artifacts (`sim.log`, `summary.json`/`summary.csv`, `run_manifest.json`, RTL + params) are present for all 9.
6. **NOTE (TB-side warning in 3 sim logs).** `xmelab: *W,BNDMEM (./src/conv_accel_tb.sv,345|20)` appears only in `sim_P_OC3_TK2`, `sim_P_OC3_TK3`, `sim_P_OC3_TK9` (full TB recompiles). Cause is the fixed, unmodified public testbench (C10 `image` index 60 in array `[0:59]`), not the RTL; all RTL compiles are 0 errors / 0 warnings and all 10 tests pass.
7. **NOTE (rounding/format only).** P_OC2 `gates.rpt` instance-area sum = 16009.643 vs `cell_area_um2 = 16009.644` (per-gate 3-decimal summation rounding, 0.001 um^2); CSV float text `30123.36`/`33151.36` vs report `30123.360`/`33151.360` — numerically equal, not mismatches.

## 11. Final verdict

**PASS / CONSISTENT.** All 9 lab2_2 DSE configurations pass every integrity check: RTL-vs-manifest SHA match (9/9), sim 10/10 with exact frame-cycle agreement against `frame_cycles.txt` and the closed-form cost model (9/9), summary/CSV/area/timing report agreement with all timing MET (9/9), and no local Windows absolute paths in `run_manifest.json`. Remaining items are minor documentation, metadata, and timing-margin notes only.
