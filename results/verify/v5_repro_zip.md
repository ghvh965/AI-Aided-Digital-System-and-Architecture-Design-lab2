# v5 Final Reproduction from Submission ZIP — Lab 2 (team 12)

Date: 2026-12-16 (UTC). Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
Node: `ssh -p 11136 -o BatchMode=yes s2400012891@10.129.70.17`; fresh scratch dirs `~/v5_zip22` and `~/v5_zip21` created for this run.
All EDA commands on the node were prefixed with `source /etc/profile.d/eda.sh >/dev/null 2>&1;`.
No git commands were run; main lab dirs (`~/ai-design-2026/lab2/**`) were not modified.

## Verdict: PASS

The final submission ZIP alone (plus the unchanged original lab files on the node) reproduces every head-line result exactly:
- lab2_2: `ALL TEST CASES PASSED (10/10)` with the three required frame-cycle sentinels `C09 f1=1710`, `C10 f1=1710`, `C10 f2=1710`.
- lab2_1: `ALL TEST CASES PASSED (56/56)`, `Mean CPI 3.160133088`, `mean_cpi == 3.160133088038037` exactly, `rtl_fingerprint` / `validation_fingerprint` identical to `results\lab2_1\sim_pipe-fwd\summary.json` and the zip config snapshot, `cases.csv` identical after newline normalization (CRLF vs LF only), all 56 per-case values identical.
- MANIFEST.txt hashes verified for all 6 lab2_1/rtl `.v` student modules and `lab2_2/rtl/conv_accel.v`; README.txt present with the corrected wording.
- Node main lab dirs unmodified (no files newer than run start; `conv_accel.v` sha256 `760e008e...` unchanged).

---

## Step 1 — Local extraction and hash verification

```
sha256sum submission/Lab2_Report_team12.zip
1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52 *submission/Lab2_Report_team12.zip
```
Matches expected `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52`; size `4,147,553 B`; `unzip -l` reports `399 files`.

Extracted fresh with:
```
rm -rf results/verify/v5_repro_zip/extracted
unzip -q -o submission/Lab2_Report_team12.zip -d results/verify/v5_repro_zip/extracted
```
`find results/verify/v5_repro_zip/extracted -type f | wc -l` = `399`. Single top-level folder `Lab2_Report_team12/` containing `EVIDENCE_OPTIONAL/`, `Lab2_Report_team12.pdf`, `MANIFEST.txt`, `README.txt`, `lab2_1/`, `lab2_2/`, `manifest.json`.

### RTL hashes (extracted zip vs MANIFEST.txt vs workspace reference)

| File | size | sha256 (extracted zip) | MANIFEST line | ref (`results/lab2_1/rtl_pipe-fwd`, `results/lab2_2/rtl_P_OC1`) |
|---|---|---|---|---|
| lab2_1/rtl/ex_stage.v | 3381 | `15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe` | match | match |
| lab2_1/rtl/id_stage.v | 8234 | `5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa` | match | match |
| lab2_1/rtl/if_stage.v | 966 | `f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0` | match | match |
| lab2_1/rtl/mem_stage.v | 1935 | `a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559` | match | match |
| lab2_1/rtl/pipeline.v | 19005 | `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c` | match | match |
| lab2_1/rtl/wb_stage.v | 746 | `bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4` | match | match |
| lab2_2/rtl/conv_accel.v | 7841 | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | match | match |

MANIFEST.txt entries verified programmatically (size + sha256):
```
lab2_1/rtl/ex_stage.v    size=3381  manifest_size=3381 manifest_sha=15e55cf0...37dfe  match=True
lab2_1/rtl/id_stage.v    size=8234  manifest_size=8234 manifest_sha=5e413519...59d6aa match=True
lab2_1/rtl/if_stage.v    size=966   manifest_size=966  manifest_sha=f09f6072...4b1c0  match=True
lab2_1/rtl/mem_stage.v   size=1935  manifest_size=1935 manifest_sha=a56914a1...d8559  match=True
lab2_1/rtl/pipeline.v    size=19005 manifest_size=19005 manifest_sha=03b0386f...8ca9c match=True
lab2_1/rtl/wb_stage.v    size=746   manifest_size=746  manifest_sha=bf6e0a08...7b7e4  match=True
lab2_2/rtl/conv_accel.v  size=7841  manifest_size=7841 manifest_sha=760e008e...6337f4 match=True
```

### README.txt wording (new vs v4 zip, 3,505 B)

README.txt exists (`Lab2_Report_team12/README.txt`, 3,505 B) and contains the updated wording identified in the v4 audit:
- `lab2_1/rtl/`: `plus dse_rtl.f (unchanged given file) and GIVEN_SUPPORT_NOTES.txt (generated hash notes for the given support files)` (previously "unchanged given files").
- `lab2_1/configs/<cfg>/`: `sim_summary.json, sim_cases.csv, dse_summary.json, dse_summary.csv,` (all 4 records named explicitly; previously abbreviated `sim_summary.json/.csv, dse_summary.json/.csv`).
- Synthesis note: `see the PDF report section 4.2 for the exact make dse invocation (lab2_1 needs SIM_SUMMARY=<run>/summary.json; lab2_2 uses make dse DSE_ARGS='--name <cfg>').`

All other README content unchanged (diff against `results/verify/v4_repro_zip/extracted/Lab2_Report_team12/README.txt` showed only these three hunks).

---

## Step 2 — lab2_2 clean-room reproduction on node

`~/v5_zip22` built fresh from ONLY the original given files copied from `~/ai-design-2026/lab2/lab2_2`:
`Makefile`, `src/conv_accel_tb.sv`, `run/conv.f`, `dse/rtl.f`; then `src/conv_accel.v` scp'd from the extracted zip (`lab2_2/rtl/conv_accel.v`).

On-node hashes after setup:
```
760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  /home/s2400012891/v5_zip22/src/conv_accel.v
11a14b2dd4305155dfe8728590da8d9d58061768da96f46577acf2c48b1a921b  /home/s2400012891/v5_zip22/Makefile
1d3a1c727dbca0bf558ed2532de3a9be40818a88e40281815c2e0c22d5f1803b  /home/s2400012891/v5_zip22/src/conv_accel_tb.sv
85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd  /home/s2400012891/v5_zip22/run/conv.f
a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a  /home/s2400012891/v5_zip22/dse/rtl.f
```

Command (node):
```
source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/v5_zip22 && timeout 300 make xrun 2>&1
```
Verbatim tail (full capture 4,404 B in `results\verify\v5_repro_zip\lab2_2_full.log`; tail in `lab2_2_sim_tail.log`):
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
TOOL:	xrun(64)	21.09-s013: Exiting on Dec 16, 2026 at 14:18:28 UTC  (total: 00:00:03)
```

Required sentinels confirmed present (each count = 1 in full log):
- `[FRAME] C09 frame 1: 90 outputs in 1710 cycles`
- `[FRAME] C10 frame 1: 90 outputs in 1710 cycles`
- `[FRAME] C10 frame 2: 90 outputs in 1710 cycles`
- Overall: `ALL TEST CASES PASSED (10/10)`

---

## Step 3 — lab2_1 clean-room reproduction on node

`~/v5_zip21` built fresh from ONLY the original given files copied from `~/ai-design-2026/lab2/lab2_1`:
`run/`, `dse/`, `testbench/`, `test_progs/`, `tools/`, `sys_defs.vh`, `Makefile`, `run_tests.sh`;
`golden_result -> ~/ai-design-2026/lab2/lab2_1/golden_result` symlink (280 entries visible);
`verilog/` = 3 given modules (`regfile.v`, `icache.v`, `cachemem.v`) + 6 student modules scp'd from the extracted zip `lab2_1/rtl/`.
Confirmed `ls ~/v5_zip21/verilog/*.v | wc -l` = `9`.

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
source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/v5_zip21 && timeout 400 python3 run/run_tests.py --simulator xrun --name v5zip 2>&1
```
Verbatim tail (full capture 3,683 B in `results\verify\v5_repro_zip\lab2_1_full.log`; tail in `lab2_1_sim_tail.log`):
```
[PASS] char_at_test.s cycles=3362 instructions=962 CPI=3.494802
[PASS] copy.s cycles=276 instructions=131 CPI=2.106870
[PASS] copy_long.s cycles=841 instructions=591 CPI=1.423012
[PASS] evens.s cycles=162 instructions=83 CPI=1.951807
[PASS] evens_long.s cycles=494 instructions=319 CPI=1.548589
[PASS] factorial.s cycles=12017 instructions=4454 CPI=2.698024
[PASS] fib.s cycles=352 instructions=148 CPI=2.378378
[PASS] fib_long.s cycles=1010 instructions=628 CPI=1.608280
[PASS] fib_rec.s cycles=27641 instructions=12943 CPI=2.135595
[PASS] halt.s cycles=10 instructions=1 CPI=10.000000
[PASS] insertion.s cycles=1298 instructions=599 CPI=2.166945
[PASS] merge_sort.s cycles=95492 instructions=32203 CPI=2.965314
[PASS] mult.s cycles=447 instructions=326 CPI=1.371166
[PASS] mult_noLSQ_nobranch.s cycles=432 instructions=279 CPI=1.548387
[PASS] objsort.s cycles=73493 instructions=19705 CPI=3.729663
[PASS] parallel.s cycles=276 instructions=195 CPI=1.415385
[PASS] parallel_long.s cycles=1160 instructions=911 CPI=1.273326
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
Summary: /home/s2400012891/v5_zip21/build/sim/xrun/v5zip_20261216T141838Z_335bf379/summary.json
PY_EXIT=0
```

Pulled to `results\verify\v5_repro_zip\lab2_1_summary.json` (65,823 B, sha256 `f79005cd64851ce9a5bf519cc1f09c4ebb76dbc28e6e230e0a45e6c3738e4f1a`) and `results\verify\v5_repro_zip\lab2_1_cases.csv` (2,837 B, sha256 `949441838c7f669873644929a1f6a938421aaca6078c8fb42630d4b0053c6568`).

Comparison against reference `results\lab2_1\sim_pipe-fwd` and zip snapshot `lab2_1/configs/pipe-fwd/sim_summary.json` / `sim_cases.csv`:
```
mean_cpi new = 3.160133088038037  ref = 3.160133088038037  zip = 3.160133088038037
mean_cpi == 3.160133088038037 exactly: True
rtl_fingerprint        new/ref/zip = 06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d (all equal)
validation_fingerprint new/ref/zip = bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67 (all equal)
test_count 56/56/56; all_passed True/True/True; all_cases_passed True/True/True; eligible_for_comparison True/True/True
top-level diffs new vs ref excluding created_utc/run_directory: ['cases']  (only per-case 'directory' field)
top-level diffs new vs zip excluding created_utc/run_directory: ['cases']  (only per-case 'directory' field)
cases new vs ref: n=56/56 identical_ignoring_directory=True; statuses Counter({'PASS': 56})
cases new vs zip: n=56/56 identical_ignoring_directory=True
created_utc new=20261216T141838Z   ref=20261216T122451Z
run_directory new=/home/s2400012891/v5_zip21/build/sim/xrun/v5zip_20261216T141838Z_335bf379
              ref=/home/s2400012891/ai-design-2026/lab2/lab2_1/build/sim/xrun/baseline_20261216T122451Z_3fef5f7a
```
Only environment-dependent differences: `created_utc`, `run_directory`, and per-case `directory`. `input_files`, `validation_inputs`, `validation_fingerprint`, `rtl_fingerprint` are identical.

`cases.csv`:
```
raw identical new vs ref: False  len 2837 vs 2780  (new = CRLF, 57 x \r\n; ref = LF only)
normalized identical new vs ref: True (57 lines each, header + 56 cases)
raw identical new vs zip: False (zip snapshot = LF only, identical to ref)
normalized identical new vs zip: True
sha256 new: 949441838c7f669873644929a1f6a938421aaca6078c8fb42630d4b0053c6568
sha256 ref: dc2df03f21600dc40fa3c909b1e1be4dd2105c8d247b8fcc107ad7c7e6ac6f5d (equal to zip snapshot)
```

---

## Step 4 — Node main lab dirs unmodified

Post-run hashes on node:
```
760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  ~/ai-design-2026/lab2/lab2_2/src/conv_accel.v
36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508  ~/ai-design-2026/lab2/lab2_1/verilog/cachemem.v
15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe  ~/ai-design-2026/lab2/lab2_1/verilog/ex_stage.v
c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1  ~/ai-design-2026/lab2/lab2_1/verilog/icache.v
5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa  ~/ai-design-2026/lab2/lab2_1/verilog/id_stage.v
f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0  ~/ai-design-2026/lab2/lab2_1/verilog/if_stage.v
a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559  ~/ai-design-2026/lab2/lab2_1/verilog/mem_stage.v
03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c  ~/ai-design-2026/lab2/lab2_1/verilog/pipeline.v
1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa  ~/ai-design-2026/lab2/lab2_1/verilog/regfile.v
bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4  ~/ai-design-2026/lab2/lab2_1/verilog/wb_stage.v
```
`find ~/ai-design-2026/lab2 -newermt "2026-12-16 14:10 UTC" -type f` returns `0` files (no file under `~/ai-design-2026/lab2` modified during this run). Pre-run hashes (taken before creating the scratch dirs) were identical.

---

## Local artifacts written (scratch + report only)

- `results/verify/v5_repro_zip/extracted/` (399 files from zip, top folder `Lab2_Report_team12/`)
- `results/verify/v5_repro_zip/lab2_2_full.log` (sha256 `4089d0119283f5d40a1fd717ec44a962cdffb6e2ee55a0d1113efc40df447fe7`)
- `results/verify/v5_repro_zip/lab2_2_sim_tail.log` (sha256 `bf07f55149593a9c99c476317a55ddce125011dae36b7197eda84cd2a1d01db1`)
- `results/verify/v5_repro_zip/lab2_1_full.log` (sha256 `5a012fae1df6caf334989b47c3780cf536707ffd0e49e54b86b043066643b5d4`)
- `results/verify/v5_repro_zip/lab2_1_sim_tail.log` (sha256 `cf241fb1f540e4adcf74e1846c385a3da1b4885e4f24eb0112360a15b4876ed3`)
- `results/verify/v5_repro_zip/lab2_1_summary.json` (sha256 `f79005cd64851ce9a5bf519cc1f09c4ebb76dbc28e6e230e0a45e6c3738e4f1a`)
- `results/verify/v5_repro_zip/lab2_1_cases.csv` (sha256 `949441838c7f669873644929a1f6a938421aaca6078c8fb42630d4b0053c6568`)
- `results/verify/v5_repro_zip.md` (this file)

## Discrepancies

None material. Notes:
1. `cases.csv` differs from `results\lab2_1\sim_pipe-fwd\cases.csv` only in line endings (fresh run CRLF via Python `csv` default, reference LF); identical after newline normalization. Same for the zip config snapshot (LF there, identical normalized).
2. `summary.json` differs only in environment fields: `created_utc`, `run_directory`, per-case `directory`.
3. Node scratch dirs `~/v5_zip21` and `~/v5_zip22` left in place for inspection; main lab dirs untouched.
