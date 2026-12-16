# v4 Repro from Final Submission ZIP — Lab 2 (team 12)

Date: 2026-12-16 (UTC). Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
Node: `ssh -p 11136 -o BatchMode=yes s2400012891@10.129.70.17`; fresh scratch dirs `~/v4_zip22` and `~/v4_zip21` created for this run.
All EDA commands on the node were prefixed with `source /etc/profile.d/eda.sh >/dev/null 2>&1;`.
No git commands were run; main lab dirs (`~/ai-design-2026/lab2/**`) were not modified.

## Verdict: PASS

The final submission ZIP alone (plus the unchanged original lab files on the node) reproduces every head-line result bit-for-bit:
- lab2_2: `ALL TEST CASES PASSED (10/10)` with the three required frame-cycle sentinels `C09 f1=1710`, `C10 f1=1710`, `C10 f2=1710`.
- lab2_1: `ALL TEST CASES PASSED (56/56)`, `Mean CPI 3.160133088`, `mean_cpi == 3.160133088038037` exactly, `rtl_fingerprint` / `validation_fingerprint` identical to `results\lab2_1\sim_pipe-fwd\summary.json`, `cases.csv` identical after newline normalization (CRLF vs LF only), all 56 per-case values identical.
- Report §4.2 shared DSE command sequence is valid: `ls -t build/sim/xrun | head -1` yields the fresh run dir, `make dse SIM_SUMMARY=... DSE_ARGS='--name pipe-fwd'` expands to valid argparse options, and a no-synthesis dry run (with `/bin/false` substituted for `genus`) completed the entire pre-synthesis pipeline (library prep, RTL snapshot, simulation-summary validation, manifest/config generation) and failed only at the stubbed genus executable, as expected.

---

## Step 1 — Local extraction and hash verification

```
sha256sum submission/Lab2_Report_team12.zip
09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5 *submission/Lab2_Report_team12.zip
```
Matches the expected `09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5`; size `4,150,124 B`; `unzip -l` reports `399 files`.

Extracted fresh with:
```
rm -rf results/verify/v4_repro_zip/extracted
unzip -q -o submission/Lab2_Report_team12.zip -d results/verify/v4_repro_zip/extracted
```
`find ... -type f | wc -l` = `399`. Top-level: `EVIDENCE_OPTIONAL/`, `Lab2_Report_team12.pdf`, `MANIFEST.txt`, `README.txt`, `lab2_1/`, `lab2_2/`, `manifest.json`.
`lab2_1/rtl/` contains exactly 6 `.v` student modules (+ `dse_rtl.f`, `GIVEN_SUPPORT_NOTES.txt`); `lab2_2/rtl/` contains 1 `.v` (+ `dse_rtl.f`, `run_conv.f`).

### RTL hashes (extracted zip vs `results/lab2_1/rtl_pipe-fwd` and MANIFEST.txt)

| File | size | sha256 (extracted zip) | MANIFEST line | ref `rtl_pipe-fwd` |
|---|---|---|---|---|
| lab2_1/rtl/ex_stage.v | 3381 | `15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe` | match | match |
| lab2_1/rtl/id_stage.v | 8234 | `5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa` | match | match |
| lab2_1/rtl/if_stage.v | 966 | `f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0` | match | match |
| lab2_1/rtl/mem_stage.v | 1935 | `a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559` | match | match |
| lab2_1/rtl/pipeline.v | 19005 | `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c` | match | match |
| lab2_1/rtl/wb_stage.v | 746 | `bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4` | match | match |
| lab2_2/rtl/conv_accel.v | 7841 | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | match | expected `760e008e...6337f4` — match |

MANIFEST.txt entries verified programmatically (size + sha256, payload section `<-` lines):
```
lab2_1/rtl/ex_stage.v    manifest_size=3381  manifest_sha=15e55cf0...37dfe  manifest_match=True  ref_match=True
lab2_1/rtl/id_stage.v    manifest_size=8234  manifest_sha=5e413519...59d6aa manifest_match=True  ref_match=True
lab2_1/rtl/if_stage.v    manifest_size=966   manifest_sha=f09f6072...4b1c0  manifest_match=True  ref_match=True
lab2_1/rtl/mem_stage.v   manifest_size=1935  manifest_sha=a56914a1...d8559  manifest_match=True  ref_match=True
lab2_1/rtl/pipeline.v    manifest_size=19005 manifest_sha=03b0386f...8ca9c  manifest_match=True  ref_match=True
lab2_1/rtl/wb_stage.v    manifest_size=746   manifest_sha=bf6e0a08...7b7e4  manifest_match=True  ref_match=True
lab2_2/rtl/conv_accel.v  manifest_size=7841  manifest_sha=760e008e...637f4  manifest_match=True  expect_match=True
```
Support filelists also match MANIFEST:
- `lab2_1/rtl/dse_rtl.f` = `2342b07efe742242c136c60a1a9c6808726f2bbc12a0342a38bdd7adb0df4417`
- `lab2_2/rtl/dse_rtl.f` = `a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a`
- `lab2_2/rtl/run_conv.f` = `85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd`

---

## Step 2 — lab2_2 clean-room reproduction on node

`~/v4_zip22` built fresh from ONLY the original given files copied from `~/ai-design-2026/lab2/lab2_2`:
`Makefile`, `src/conv_accel_tb.sv`, `run/conv.f`, `dse/rtl.f`; then `src/conv_accel.v` scp'd from the extracted zip (`lab2_2/rtl/conv_accel.v`).

On-node hashes after setup:
```
760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  /home/s2400012891/v4_zip22/src/conv_accel.v
11a14b2dd4305155dfe8728590da8d9d58061768da96f46577acf2c48b1a921b  /home/s2400012891/v4_zip22/Makefile
1d3a1c727dbca0bf558ed2532de3a9be40818a88e40281815c2e0c22d5f1803b  /home/s2400012891/v4_zip22/src/conv_accel_tb.sv
85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd  /home/s2400012891/v4_zip22/run/conv.f
a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a  /home/s2400012891/v4_zip22/dse/rtl.f
```

Command (node):
```
source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/v4_zip22 && timeout 300 make xrun 2>&1 | tail -30
```
Verbatim tail (full capture in `results\verify\v4_repro_zip\lab2_2_sim_tail.log`):
```
[PASS] C01 tiny_signed
[FRAME] C05 frame 1: reset during a stall after 2/12 outputs
[FRAME] C02 frame 1: 2 outputs in 66 cycles
[PASS] C02 signed_extremes
[FRAME] C05 frame 2: 12 outputs in 108 cycles
[PASS] C05 reset_and_recovery
[FRAME] C04 frame 1: 18 outputs in 342 cycles
[FRAME] C04 frame 2: 18 outputs in 342 cycles
[PASS] C04 rectangular_stride_and_busy
[FRAME] C10 frame 1: 90 outputs in 1710 cycles
[FRAME] C09 frame 1: 90 outputs in 1710 cycles
[PASS] C09 dense_seed37
[FRAME] C08 frame 1: 90 outputs in 1710 cycles
[PASS] C08 signed_cancellation
[FRAME] C06 frame 1: 90 outputs in 1973 cycles
[FRAME] C03 frame 1: 90 outputs in 1973 cycles
[FRAME] C07 frame 1: 90 outputs in 1973 cycles
[FRAME] C10 frame 2: 90 outputs in 1710 cycles
[PASS] C10 dense_reload_seed83_109
[FRAME] C07 frame 2: 90 outputs in 1710 cycles
[PASS] C07 sparse_corner_channels
[FRAME] C03 frame 2: 90 outputs in 1973 cycles
[PASS] C03 padding_and_backpressure
[FRAME] C06 frame 2: 90 outputs in 1973 cycles
[PASS] C06 zero_after_nonzero
ALL TEST CASES PASSED (10/10)
Simulation complete via $finish(1) at time 41396 NS + 1
./src/conv_accel_tb.sv:499         $finish;
xcelium> exit
TOOL:	xrun(64)	21.09-s013: Exiting on Dec 16, 2026 at 14:03:44 UTC  (total: 00:00:03)
```

Required sentinels confirmed present:
- `[FRAME] C09 frame 1: 90 outputs in 1710 cycles`
- `[FRAME] C10 frame 1: 90 outputs in 1710 cycles`
- `[FRAME] C10 frame 2: 90 outputs in 1710 cycles`
- Overall: `ALL TEST CASES PASSED (10/10)`

---

## Step 3 — lab2_1 clean-room reproduction on node

`~/v4_zip21` built fresh from ONLY the original given files copied from `~/ai-design-2026/lab2/lab2_1`:
`run/`, `dse/`, `testbench/`, `test_progs/`, `tools/`, `sys_defs.vh`, `Makefile`, `run_tests.sh`;
`golden_result -> ~/ai-design-2026/lab2/lab2_1/golden_result` symlink (280 entries visible);
`verilog/` = 3 given modules (`regfile.v`, `icache.v`, `cachemem.v`) + 6 student modules scp'd from the extracted zip `lab2_1/rtl/`.
Confirmed `~/v4_zip21/verilog/*.v | wc -l` = `9`.

On-node 9-file hashes:
```
36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508  cachemem.v
15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe  ex_stage.v
c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1  icache.v
5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa  id_stage.v
f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0  if_stage.v
a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559  mem_stage.v
03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c  pipeline.v
1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa  regfile.v
bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4  wb_stage.v
```
(Match the 6 zip student modules, the 3 given modules, and `results/lab2_1/rtl_pipe-fwd` full 9-file set.)

Command (node):
```
source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/v4_zip21 && timeout 400 python3 run/run_tests.py --simulator xrun --name v4zip 2>&1 | tail -12
```
Verbatim tail (full capture in `results\verify\v4_repro_zip\lab2_1_sim_tail.log`):
```
[PASS] parsort.s cycles=17093 instructions=11107 CPI=1.538939
[PASS] power_JL.s cycles=8642 instructions=2496 CPI=3.462340
[PASS] queue_mod.s cycles=67 instructions=13 CPI=5.153846
[PASS] saxpy.s cycles=452 instructions=186 CPI=2.430108
[PASS] simplew.s cycles=816 instructions=280 CPI=2.914286
[PASS] sort.s cycles=3038 instructions=1350 CPI=2.250370
[PASS] strcmpw.s cycles=556 instructions=211 CPI=2.635071
[PASS] strcpyw.s cycles=8256 instructions=2725 CPI=3.029725
[PASS] strlenw.s cycles=475 instructions=105 CPI=4.523810
ALL TEST CASES PASSED (56/56)
Mean CPI (56 equally weighted cases): 3.160133088
Summary: /home/s2400012891/v4_zip21/build/sim/xrun/v4zip_20261216T140436Z_a0547e93/summary.json
```

Pulled to `results\verify\v4_repro_zip\lab2_1_summary.json` and `results\verify\v4_repro_zip\lab2_1_cases.csv`.

Comparison against reference `results\lab2_1\sim_pipe-fwd`:
```
mean_cpi new = 3.160133088038037  ref = 3.160133088038037
mean_cpi == 3.160133088038037 exactly: True
SAME rtl_fingerprint        = 06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d
SAME validation_fingerprint = bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67
top-level diffs excluding created_utc/run_directory: []
cases: 56 new / 56 ref; statuses Counter({'PASS': 56}); cases identical ignoring 'directory': True
test_count 56/56; all_cases_passed True/True; eligible_for_comparison True/True
```
Only environment-dependent differences: `created_utc` (`20261216T140436Z` vs `20261216T122451Z`), `run_directory` (clean scratch path vs main-tree baseline path), and per-case `directory` field. `input_files`, `validation_inputs`, `validation_fingerprint`, `rtl_fingerprint` are identical.

`cases.csv`:
```
raw identical: False  len 2837 vs 2780  (new = CRLF, 57 x \r\n; ref = LF only)
normalized identical: True (57 lines each, header + 56 cases)
sha256 new: 949441838c7f669873644929a1f6a938421aaca6078c8fb42630d4b0053c6568
sha256 ref: dc2df03f21600dc40fa3c909b1e1be4dd2105c8d247b8fcc107ad7c7e6ac6f5d
```
Also cross-checked against the zip's own snapshot `lab2_1/configs/pipe-fwd/sim_summary.json` / `sim_cases.csv`:
`mean_cpi`, `rtl_fingerprint`, `validation_fingerprint`, `test_count`, all 56 per-case fields and newline-normalized cases.csv are identical; `simulation_summary_sha256` of the pulled JSON (`cb92329437587f3e796f79eb08ee9837b60e79a1b3b6db939f81041634766cba`) matches.

---

## Step 4 — Report §4.2 shared DSE command sequence (clean copy, no synthesis)

In `~/v4_zip21`, after the `make xrun`-equivalent run (`run/run_tests.py --simulator xrun --name v4zip`, same target the Makefile `xrun` recipe calls with `NAME=baseline`):

```
RUN=$(ls -t build/sim/xrun | head -1)
```
yields `RUN=v4zip_20261216T140436Z_a0547e93` (a directory; `ls -t` lists the fresh run dir), and:
```
ls -l build/sim/xrun/$RUN/summary.json
-rw-rw----+ 1 s2400012891 s2400012891 65823 Dec 16 14:05 build/sim/xrun/v4zip_20261216T140436Z_a0547e93/summary.json
```
`make -n dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'` expands (Makefile `dse` target wraps `SIM_SUMMARY` as `--sim-summary "$(SIM_SUMMARY)"` and appends `DSE_ARGS`) to:
```
python3 dse/dse.py run --sim-summary "build/sim/xrun/v4zip_20261216T140436Z_a0547e93/summary.json" --name pipe-fwd
```
`python3 dse/dse.py run --help` confirms the argument names exist:
```
usage: dse.py run [-h] [--name NAME] [--sim-summary SIM_SUMMARY]
                  [--rtl-filelist RTL_FILELIST] [--genus GENUS]

optional arguments:
  -h, --help            show this help message and exit
  --name NAME
  --sim-summary SIM_SUMMARY
                        successful full-suite simulation summary.json
  --rtl-filelist RTL_FILELIST
  --genus GENUS
```

No-synth validation (a) — exact argparse acceptance: running the same arguments with a deliberately nonexistent genus binary:
```
python3 dse/dse.py run --sim-summary "build/sim/xrun/$RUN/summary.json" --name pipe-fwd --genus no_such_genus_bin
-> DSE failed: Cannot find Genus; run: source /etc/profile.d/eda.sh   (exit=1)
```
This proves argparse accepted `--sim-summary` + `--name` and entered `run_area()` (genus lookup is its first statement).

No-synth validation (b) — `read_simulation` preflight on the actual produced summary (imported from `dse/dse.py`):
```
read_simulation OK: mean_cpi=3.160133088038037
rtl_fingerprint=06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d
validation_fingerprint=bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67
path=/home/s2400012891/v4_zip21/build/sim/xrun/v4zip_20261216T140436Z_a0547e93/summary.json
num rtl_files=9
```
All `read_simulation` checks pass (schema_version 1, full_suite, all_passed, test_count 56, eligible_for_comparison, rtl_fingerprint, input_files, validation_fingerprint, validation_inputs, 56 case rows, recomputed mean).

No-synth validation (c) — full pre-synthesis pipeline with a stub genus executable (`/bin/false`, instant exit, no synthesis):
```
cd ~/v4_zip21 && RUN=$(ls -t build/sim/xrun | head -1) && timeout 180 python3 dse/dse.py run --sim-summary "build/sim/xrun/$RUN/summary.json" --name pipe-fwd --genus /bin/false
Prepared library: /home/s2400012891/v4_zip21/build/dse/lib/aiarch_lab2_1.lib
Run directory: /home/s2400012891/v4_zip21/build/dse/runs/pipe-fwd_20261216T140631Z_4a903734
DSE failed: Genus did not finish successfully; inspect genus.log
Reports: /home/s2400012891/v4_zip21/build/dse/runs/pipe-fwd_20261216T140631Z_4a903734
exit=1
```
The generated run dir contains the full pre-synthesis artifact set (`inputs/verilog/*.v` 9 files, `inputs/sys_defs.vh`, `inputs/dse`, `compilation_unit.sv`, `config.tcl`, `core_area.v`, `ideal_clock.sdc`, `synth_area.tcl`, `rtl.f`, `library_manifest.json`, `run_manifest.json`, `simulation_summary.json`, `summary.json`, `summary.csv`, `genus.log`), and its `summary.json` shows:
```
"name": "pipe-fwd", "mean_cpi": 3.160133088038037, "functional_test": "passed_56_of_56",
"rtl_fingerprint": "06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d",
"validation_fingerprint": "bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67",
"simulation_summary_sha256": "cb92329437587f3e796f79eb08ee9837b60e79a1b3b6db939f81041634766cba",
"error": "Genus did not finish successfully; inspect genus.log"
```
Full Genus synthesis was NOT run (per instructions; ~7 min). The only untested part of the §4.2 command chain is the real Genus invocation itself; everything before it resolved and executed correctly.

For lab2_2 §4.2 (`make dse DSE_ARGS='--name P_OC1'`): lab2_2 `Makefile` `dse` target is `$(PYTHON) dse/dse.py run $(DSE_ARGS)` (no `SIM_SUMMARY` variable, consistent with §4.2), and read-only inspection of `~/ai-design-2026/lab2/lab2_2/dse/dse.py` shows `run` subparser accepts `--name` (plus `--param`, `--rtl-filelist`, `--include-dir`, `--genus`), so that command is syntactically valid too (not executed; no synthesis run).

---

## Step 5 — Node main lab dirs unmodified

Post-run hashes on node:
```
760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  ~/ai-design-2026/lab2/lab2_2/src/conv_accel.v
36ee837a...  cachemem.v   15e55cf0...  ex_stage.v   c2b46862...  icache.v
5e413519...  id_stage.v   f09f6072...  if_stage.v   a56914a1...  mem_stage.v
03b0386f...  pipeline.v   1b83b2e1...  regfile.v    bf6e0a08...  wb_stage.v
```
`find ~/ai-design-2026/lab2 -newermt "2026-12-16 13:55 UTC" -type f` returns `recent_count=0` (no file under `~/ai-design-2026/lab2` modified during this run). Given-file hashes collected pre-run:
`lab2_2/Makefile 11a14b2d...`, `src/conv_accel_tb.sv 1d3a1c72...`, `run/conv.f 85bc6f87...`, `dse/rtl.f a9f24860...`;
`lab2_1/verilog/{regfile,icache,cachemem}.v` as above; `lab2_1/Makefile fc2ca28729731222f89b97643e46850b6b1e36bd50f9ea816c86b8efd085d074`, `run_tests.sh 39c7f4b91b27ecd736ab9d3f709a37d8090df4600e97d75a5bb3e78c366991b0`, `sys_defs.vh 4a241796b13fb1bbeee31ffe29cf52e5e4f2f24b0011c43721b7255bb16e8983`.

---

## Local artifacts written (scratch + report only)

- `results/verify/v4_repro_zip/extracted/` (399 files from zip)
- `results/verify/v4_repro_zip/lab2_2_sim_tail.log`
- `results/verify/v4_repro_zip/lab2_1_sim_tail.log`
- `results/verify/v4_repro_zip/lab2_1_summary.json` (sha256 `cb92329437587f3e796f79eb08ee9837b60e79a1b3b6db939f81041634766cba`)
- `results/verify/v4_repro_zip/lab2_1_cases.csv` (sha256 `949441838c7f669873644929a1f6a938421aaca6078c8fb42630d4b0053c6568`)
- `results/verify/v4_repro_zip.md` (this file)

## Discrepancies

None material. Notes:
1. `cases.csv` differs from `results\lab2_1\sim_pipe-fwd\cases.csv` only in line endings (fresh run CRLF via Python `csv` default, reference LF); identical after newline normalization. Same for the zip config snapshot (LF there, identical normalized).
2. `summary.json` differs only in environment fields: `created_utc`, `run_directory`, per-case `directory`.
3. §4.2 DSE only validated pre-synthesis (real Genus synthesis not run, per instructions).
