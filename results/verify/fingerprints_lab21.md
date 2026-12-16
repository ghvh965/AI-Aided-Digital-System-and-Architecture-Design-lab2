# Lab2_1 RTL <-> simulation <-> synthesis fingerprint consistency audit

- Date (UTC): 2026-12-16 (verification run completed ~13:31 UTC)
- Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Verdict: **PASS** — no mismatches found across all 14 lab2_1 DSE configs and both cross-check artifacts (`sim_pipe-fwd_vcs`, `cleanroom_repro`)
- Configs audited (14): iter-mul1, iter-mul2, iter-mul4, iter-mul8, iter-mul16, iter-mul32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd, pipe-nofwd, pipe-nohaz, serial
- Pending configs: none (`dse_iter-mul2/summary.json` arrived during polling at 13:30:38 UTC and was verified)

## Method

Fingerprints were recomputed independently with the exact algorithms in `lab2/lab2_1/run/common.py` (`load_design`) and `lab2/lab2_1/dse/dse.py` (`object_hash`):

- For each config, assembled the 9-file RTL set the config represents: files from `configs/lab2_1/<cfg>/*.v` overlaid on baseline `results/lab2_1/rtl_pipe-fwd/*.v` for missing files. `pipe-fwd` uses `results/lab2_1/rtl_pipe-fwd` directly (no configs dir). `pipe-nofwd` has only `configs/lab2_1/pipe-nofwd/pipeline.v`, so the other 8 files are taken from baseline.
- Computed SHA-256 of the assembled 9 `.v` files plus local `lab2/lab2_1/sys_defs.vh` and local `lab2/lab2_1/dse/rtl.f`. `rtl.f` lists exactly the 9 `verilog/*.v` files; no `.vh`/`.svh` headers exist in the RTL directories, so `input_files` has 11 records: `dse/rtl.f`, `sys_defs.vh`, and 9x `verilog/<file>.v`.
- Built the sorted `input_files` record list and hashed its canonical JSON (`sort_keys=True`, `separators=(",",":")`) to obtain `rtl_fingerprint`.
- Recomputed `comparison_fingerprint` from each `run_manifest.json` comparison dict (`conditions`, `constraint_sha256`, `wrapper_sha256`, `synthesis_script_sha256`, `library_sha256`).
- Recomputed `validation_inputs` canonical hash and compared to `validation_fingerprint` in each sim summary.

## Summary table

| cfg | sim 56/56 | dse eligible/MET | rtl_fp match(sim↔dse) | files match | notes |
| --- | --- | --- | --- | --- | --- |
| iter-mul1 | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, ex_stage.v; support modules == originals |
| iter-mul2 | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, ex_stage.v; support modules == originals; DSE summary arrived 13:30:38 UTC |
| iter-mul4 | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, ex_stage.v; support modules == originals |
| iter-mul8 | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, ex_stage.v; support modules == originals |
| iter-mul16 | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, ex_stage.v; support modules == originals |
| iter-mul32 | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, ex_stage.v; support modules == originals |
| pipe-alusub | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: ex_stage.v; support modules == originals |
| pipe-bid | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, if_stage.v; support modules == originals |
| pipe-combo | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, if_stage.v, ex_stage.v, mem_stage.v; support modules == originals |
| pipe-earlyld | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v, mem_stage.v; support modules == originals |
| pipe-fwd | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | baseline rtl_pipe-fwd (no configs dir); support modules == originals |
| pipe-nofwd | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v only; other 8 files = baseline; support modules == originals |
| pipe-nohaz | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v; support modules == originals |
| serial | PASS 56/56 | PASS eligible=true, MET=true | PASS (computed=sim=dse=manifest) | PASS 11/11 exact | override: pipeline.v; support modules == originals |

All 14 config rows pass every check. Every DSE summary has `status=ok`, `eligible=true`, `timing_met=true`, `functional_test=passed_56_of_56`, `eligibility_reasons=[]`.

## Per-config fingerprints and DSE metrics

| cfg | rtl_fingerprint | mean_cpi (sim == DSE) | cell_count | cell_area_um2 | worst_slack_ns |
| --- | --- | --- | --- | --- | --- |
| iter-mul1 | `8db66b9a4ccf4f64f80409d004a1e1043676468ada0c41bc5830ede348ed91d1` | 7.817824853556272 | 31388 | 141910.848 | 19.352 |
| iter-mul2 | `2a33fcf4d472385fba6a287eb5989a9a1bcc09dd46c5b20e6eb43804cb2ad7b0` | 5.42522650072754 | 31479 | 142421.001 | 19.336 |
| iter-mul4 | `e16bc1f7d141c1a63f8c6c1e343bc58674c4ec189f1e88b3eadf029c41b784b5` | 4.228927324313173 | 31775 | 143467.196 | 19.356 |
| iter-mul8 | `14f3b7f0d67e5c674fe119002f06d7c3c4e5422e1ea67abe0333400c06d6300c` | 3.6307777361059905 | 32208 | 144848.474 | 19.354 |
| iter-mul16 | `c0141fe6a61fd8e9dff0f942c4cda378b67cf00e65cf0b1b3dfcbe2000cfbe5e` | 3.3473055811729924 | 32663 | 146476.044 | 19.361 |
| iter-mul32 | `4616360d5dff98203f7f88aeb788766a7fbab0a8447d1f166bde85a1bed2725b` | 3.254401350040793 | 33493 | 149609.926 | 19.331 |
| pipe-alusub | `f86a995557e134045504838cd7de9fbd268f644740856774b2b2961ecb5e6805` | 3.160133088038037 | 32774 | 147743.906 | 19.194 |
| pipe-bid | `97fe2202e36854960b5b8e2f54d368d72f06e1e98f6c114bfadee410e8058ce5` | 3.0564541642784797 | 34239 | 150440.969 | 11.773 |
| pipe-combo | `a204d8271ade45c6fe13d404d04cfc0bbb017ab5c11abb22137c515f67483d6a` | 2.824731775204645 | 32996 | 148249.758 | 12.356 |
| pipe-earlyld | `a606adf0a0682612c31da46bdbc2f4b0b2b1474139795a707a26aab9186ecec6` | 2.9666991483607688 | 34406 | 150775.779 | 18.039 |
| pipe-fwd | `06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d` | 3.160133088038037 | 34294 | 150491.32 | 18.944 |
| pipe-nofwd | `bb091cd690826e367a2aae03254a9736949ea0034fb51906524940d88841214d` | 3.5458507843832296 | 33604 | 148890.615 | 19.931 |
| pipe-nohaz | `4a8c5538b13c222f79d0579ed44b5fd817c2ff80a9b1abcad63d3b25b91115bc` | 3.0973296658432132 | 34254 | 150444.15 | 18.916 |
| serial | `037d2bfefeac99738ab7bb69415de41a44e5e6b3f9758d0d565819aea28cafab` | 4.996969954025212 | 32544 | 145943.806 | 17.571 |

- Distinct `rtl_fingerprint` values across the 14 configs: 14 (no aliasing between configs).
- Shared `validation_fingerprint` (all 16 simulation summaries = 14 configs + `sim_pipe-fwd_vcs` + `cleanroom_repro`, and all 14 DSE summaries): `bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67`
- Shared `comparison_fingerprint` (all 14 DSE summaries): `93bc617972ec7ed8107d6d33767297c5fc3ff5a202b526f07903b3e59f45b085`

## Check 1: assembled 9-file RTL set vs sim `input_files` vs DSE/manifest fingerprints

- `sim summary input_files` exact set match against recomputed hashes: 14/14 configs (154/154 path+sha256 records equal: 11 records each).
- `run_manifest.json input_files` exact set match against recomputed hashes: 14/14 configs (154/154 records).
- Recomputed `rtl_fingerprint` == sim summary == DSE summary == run_manifest: 14/14 configs.
- `dse/rtl.f` sha256 = `2342b07efe742242c136c60a1a9c6808726f2bbc12a0342a38bdd7adb0df4417` (identical in all 14 sim summaries and all 14 manifests).
- `sys_defs.vh` sha256 = `4a241796b13fb1bbeee31ffe29cf52e5e4f2f24b0011c43721b7255bb16e8983` (identical in all 14 sim summaries and all 14 manifests).
- `pipe-nofwd`: assembled from `configs/lab2_1/pipe-nofwd/pipeline.v` plus baseline 8 files; only `pipeline.v` differs from baseline; computed fingerprint `bb091cd690826e367a2aae03254a9736949ea0034fb51906524940d88841214d` matches `sim_pipe-nofwd`, `dse_pipe-nofwd`, and its manifest exactly.
- `pipe-fwd` (no configs dir): 9 files in `results/lab2_1/rtl_pipe-fwd` produce `06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d`, matching `sim_pipe-fwd`, `dse_pipe-fwd`, and its manifest.
- Baseline `rtl_pipe-fwd` file hashes (all configs inherit these unless overridden): pipeline.v `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c`, regfile.v `1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa`, icache.v `c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1`, if_stage.v `f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0`, id_stage.v `5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa`, ex_stage.v `15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe`, mem_stage.v `a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559`, wb_stage.v `bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4`, cachemem.v `36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508`.

## Check 2: sim / DSE status fields and shared validation/comparison fingerprints

- All 16 simulation summaries (14 configs + `sim_pipe-fwd_vcs` + `cleanroom_repro`): `test_count=56`, `full_suite=true`, `all_cases_passed=true`, `all_passed=true`, `eligible_for_comparison=true`, and all 56 per-case rows have `status=PASS`, `passed=true`.
- All 14 DSE summaries: `status=ok`, `eligible=true`, `timing_met=true`, `functional_test=passed_56_of_56`, `eligibility_reasons=[]`, `clock_period_ns=30.0`.
- `validation_fingerprint`: 1 distinct value across all 16 sim summaries and all 14 DSE summaries = `bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67`. In every sim summary, the canonical hash of the 284-record `validation_inputs` list equals this same value (16/16).
- `validation_fingerprint` in each DSE summary equals its corresponding sim summary (14/14); `run_manifest.simulation_summary.validation_fingerprint` equals it too (14/14).
- `comparison_fingerprint`: 1 distinct value across all 14 DSE summaries = `93bc617972ec7ed8107d6d33767297c5fc3ff5a202b526f07903b3e59f45b085`.
- Recomputed `object_hash` of the run_manifest comparison dict matches each DSE `comparison_fingerprint` (14/14).
- Comparison component uniformity across all 14 manifests: `conditions` distinct=1, `constraint_sha256` distinct=1, `wrapper_sha256` distinct=1, `synthesis_script_sha256` distinct=1, `library_sha256` distinct=1 (`c74ba5e309a8dcdf73d3ee303b1a367b6d798d82fdd480cca7f8b5c055dbe2af`).
- Manifest component hashes match local given files: `ideal_clock.sdc` `4c330f073429f2e7c6caa5190c9c8aaa218af5ca979c0f86498db3cc5d72a1d3`; `core_area.v` `b1e23271183a8a33e29fb2edb7df30e74ad05bf82a54e110009cf1ad51c37017`; `synth_area.tcl` `3cb4a2f138777221b26637869220655d7bb0902ee435982199388bc303d49ab4`; `dse.py` (runner_sha256) `0bcf27db4837312142164d1cad92e6ed975f2c60076f2c3f3e957036006fcb86`.
- DSE `simulation_summary_sha256` and `run_manifest.simulation_summary.sha256` match the actual local sim `summary.json` bytes: 14/14.
- DSE `mean_cpi` equals sim summary `mean_cpi` exactly in all 14 configs (values in the per-config table above).

## Check 3: given support modules vs Downloads originals

Reference originals in `C:\Users\DELL\Downloads\lab2\lab2\lab2_1\verilog\`:

- `regfile.v` sha256 = `1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa`
- `icache.v` sha256 = `c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1`
- `cachemem.v` sha256 = `36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508`

Results:

- Full 9-file config dirs checked (12): iter-mul1, iter-mul2, iter-mul4, iter-mul8, iter-mul16, iter-mul32, pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-nohaz, serial. All 3 support hashes match the Downloads originals in every dir (36/36 file comparisons).
- Baseline `results/lab2_1/rtl_pipe-fwd`: all 3 support hashes match originals (3/3), covering `pipe-fwd` and the 8 inherited files of `pipe-nofwd`.

## Cross-check artifacts (`sim_pipe-fwd_vcs`, `cleanroom_repro`)

| artifact | simulator | tests | all passed | rtl_fp == sim_pipe-fwd | val_fp == sim_pipe-fwd | input_files == baseline | validation_inputs == baseline | mean_cpi == baseline | per-case core fields == baseline |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sim_pipe-fwd_vcs | vcs | 56 | True | True | True | True | True | True | True |
| cleanroom_repro | xrun | 56 | True | True | True | True | True | True | True |

- Baseline `sim_pipe-fwd` rtl_fingerprint = `06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d`; validation_fingerprint = `bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67`; mean_cpi = `3.160133088038037`.
- Both cross-check summaries have identical `rtl_fingerprint`, `validation_fingerprint`, `input_files` (11/11 records), `validation_inputs` (284 records), and `mean_cpi` to `sim_pipe-fwd`, plus `test_count=56` and `all_cases_passed=true`.
- All 56 per-case rows match baseline on `case`, `status`, `passed`, `cycles`, `instructions`, `cpi`, `terminal_status`, `expected_terminal_status`; only the per-run `directory` field differs (and top-level `created_utc`, `run_directory`, and `simulator` for VCS), as expected for separate runs/simulators. `cases.csv` equivalence was previously documented in the artifact READMEs.

## Pending / notes

- Pending configs: none. At 13:29 UTC `dse_iter-mul2/summary.json` was absent (only `run_manifest.json`); polling detected it at 13:30:38 UTC. The synced DSE summary/manifest correspond to run directory `/home/s2400012891/var_mul2b/build/dse/runs/iter-mul2_20261216T132355Z_34bb280d` (created_utc `20261216T132355Z`); `rtl_fingerprint` `2a33fcf4d472385fba6a287eb5989a9a1bcc09dd46c5b20e6eb43804cb2ad7b0` matches sim and manifest, `eligible=true`, `timing_met=true`, `cell_count=31479`, `cell_area_um2=142421.001`, `worst_slack_ns=19.336`.
- `dse_pipe-combo/summary.json` was already present at audit start (synced 13:28 UTC) and was verified.
- Read-only ssh was used only to observe remote iter-mul2 progress while polling; no remote or local lab/result files were modified, and no git commands were run.

## FINDINGS

- None. **PASS**: all 14 lab2_1 DSE configs and both cross-check artifacts are fingerprint-consistent across RTL, simulation, and synthesis records.
