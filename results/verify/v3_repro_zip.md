# v3 Repro from Final Submission ZIP — Lab 2 (team 12)

Date: 2026-12-16 (UTC). Workspace: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
Node: `ssh -p 11136 s2400012891@10.129.70.17`, scratch dirs `~/v3_zip22` and `~/v3_zip21` (fresh, created for this run).
All EDA commands were prefixed with `source /etc/profile.d/eda.sh >/dev/null 2>&1;`.

## Verdict: PASS

The final submission ZIP alone (plus the unchanged original lab files on the node) reproduces every head-line result:
lab2_2 10/10 PASS with the three required frame-cycle sentinels, and lab2_1 56/56 PASS with Mean CPI 3.160133088038037
(bit-identical `mean_cpi`, `rtl_fingerprint`, `validation_fingerprint` and identical per-case numbers vs `results\lab2_1\sim_pipe-fwd\summary.json`).

---

## Step 1 — Local extraction and hash comparison

```
sha256sum submission/Lab2_Report_team12.zip
00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255 *submission/Lab2_Report_team12.zip
```
Matches the expected `00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255`.

Extracted with `unzip -q -o submission/Lab2_Report_team12.zip -d results/verify/v3_repro_zip/extracted`
(scratch only; repo/main lab files untouched, no git commands run).

### lab2_1: extracted `Lab2_Report_team12/lab2_1/rtl/*.v` vs `results/lab2_1/rtl_pipe-fwd/`

| Module | sha256 (extracted zip) | sha256 (reference rtl_pipe-fwd) | Match |
|---|---|---|---|
| pipeline.v | 03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c | same | YES |
| if_stage.v | f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0 | same | YES |
| id_stage.v | 5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa | same | YES |
| ex_stage.v | 15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe | same | YES |
| mem_stage.v | a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559 | same | YES |
| wb_stage.v | bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4 | same | YES |

(Given modules in `rtl_pipe-fwd`: cachemem.v `36ee837a...`, icache.v `c2b46862...`, regfile.v `1b83b2e1...` — not in the submission, taken from the node main tree.)

### lab2_2: extracted `Lab2_Report_team12/lab2_2/rtl/conv_accel.v` vs `results/lab2_2/rtl_P_OC1/conv_accel.v`

Both `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` — MATCH.

### MANIFEST.txt cross-check (payload section, 6-digit size + sha256 + source)

```
    3381  15e55cf0...37dfe  lab2_1/rtl/ex_stage.v   <- results/lab2_1/rtl_pipe-fwd/ex_stage.v
    8234  5e413519...59d6aa  lab2_1/rtl/id_stage.v   <- results/lab2_1/rtl_pipe-fwd/id_stage.v
     966  f09f6072...4b1c0  lab2_1/rtl/if_stage.v   <- results/lab2_1/rtl_pipe-fwd/if_stage.v
    1935  a56914a1...d8559  lab2_1/rtl/mem_stage.v  <- results/lab2_1/rtl_pipe-fwd/mem_stage.v
   19005  03b0386f...8ca9c  lab2_1/rtl/pipeline.v   <- results/lab2_1/rtl_pipe-fwd/pipeline.v
     746  bf6e0a08...7b7e4  lab2_1/rtl/wb_stage.v   <- results/lab2_1/rtl_pipe-fwd/wb_stage.v
    7841  760e008e...637f4  lab2_2/rtl/conv_accel.v <- results/lab2_2/rtl_P_OC1/conv_accel.v
```
All 7 hashes and sizes match the actual extracted files and the reference result trees. The two support filelists also match the manifest:
`lab2_1/rtl/dse_rtl.f` = `2342b07efe742242c136c60a1a9c6808726f2bbc12a0342a38bdd7adb0df4417`,
`lab2_2/rtl/dse_rtl.f` = `a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a`,
`lab2_2/rtl/run_conv.f` = `85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd`.

Given files on node (pre-run, main tree; unchanged original lab files):

| Node file | sha256 |
|---|---|
| lab2_2/Makefile | 11a14b2dd4305155dfe8728590da8d9d58061768da96f46577acf2c48b1a921b |
| lab2_2/src/conv_accel_tb.sv | 1d3a1c727dbca0bf558ed2532de3a9be40818a88e40281815c2e0c22d5f1803b |
| lab2_2/run/conv.f | 85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd |
| lab2_2/dse/rtl.f | a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a |
| lab2_1/verilog/regfile.v | 1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa |
| lab2_1/verilog/icache.v | c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1 |
| lab2_1/verilog/cachemem.v | 36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508 |

Scratch dirs were built from ONLY these given files:
- `~/v3_zip22`: `Makefile`, `src/conv_accel_tb.sv`, `run/conv.f`, `dse/rtl.f` from the node main tree + submitted `conv_accel.v`
  scp'd to `src/conv_accel.v` (sha256 on node: `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4`).
- `~/v3_zip21`: `run/`, `dse/`, `testbench/`, `test_progs/`, `tools/`, `sys_defs.vh`, `Makefile`, `run_tests.sh` copied from the
  node main tree; `golden_result -> ~/ai-design-2026/lab2/lab2_1/golden_result` symlink; `verilog/` with the 3 given modules
  (`regfile.v icache.v cachemem.v`) + the 6 submitted modules scp'd from the extracted zip.
  Confirmed `~/v3_zip21/verilog` contains exactly 9 `.v` files; their hashes match the table above and the submitted set.

---

## Step 2 — lab2_2 simulation (submitted conv_accel.v)

Command (node):
```
source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/v3_zip22 && timeout 300 make xrun 2>&1 | tail -30
```

Verbatim tail (full capture in `results\verify\v3_repro_zip\lab2_2_sim_tail.log`):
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
TOOL:	xrun(64)	21.09-s013: Exiting on Dec 16, 2026 at 13:44:19 UTC  (total: 00:00:02)
```

- ALL TEST CASES PASSED (10/10) — exit 0, 10 `[PASS]` lines.
- Required sentinels present:
  - `[FRAME] C09 frame 1: 90 outputs in 1710 cycles` — 1710
  - `[FRAME] C10 frame 1: 90 outputs in 1710 cycles` — 1710
  - `[FRAME] C10 frame 2: 90 outputs in 1710 cycles` — 1710

---

## Step 3 — lab2_1 simulation (submitted 6 modules)

Command (node):
```
source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/v3_zip21 && timeout 400 python3 run/run_tests.py --simulator xrun --name v3zip 2>&1 | tail -12
```

Verbatim tail (`results\verify\v3_repro_zip\lab2_1_sim_tail.log`):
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
Summary: /home/s2400012891/v3_zip21/build/sim/xrun/v3zip_20261216T134428Z_34a7862a/summary.json
```

- Exit 0; ALL TEST CASES PASSED (56/56); all 56 rows `status=PASS`.
- `summary.json` `mean_cpi` = `3.160133088038037` (full precision), printed rounded as `3.160133088`.
- Saved artifacts: `results\verify\v3_repro_zip\lab2_1_summary.json`, `results\verify\v3_repro_zip\lab2_1_cases.csv`.

### Comparison vs `results\lab2_1\sim_pipe-fwd\`

Semantic comparison (Python, after stripping run-volatile fields):
- `mean_cpi`: repro `3.160133088038037` == ref `3.160133088038037` — EXACT.
- `rtl_fingerprint`: both `06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d` — EXACT.
- `validation_fingerprint`: identical; `test_count` = 56 / 56; `all_cases_passed` = true / true.
- All 56 per-case records (case, status, passed, cycles, instructions, cpi, terminal_status, expected_terminal_status, simulator_exit_code) identical.
- The only differing JSON fields are the volatile run metadata: `created_utc` (`20261216T134428Z` vs `20261216T122451Z`),
  `run_directory` (scratch path vs main-tree baseline path) and each case's `directory` path. (Raw summary.json files therefore hash differently: repro `7a8b5bfa...`, ref `22f64f5d...`.)
- `cases.csv`: content rows identical (all 56 rows equal; `csv.DictReader` row lists compare equal). Raw bytes differ only in line terminator:
  the node/Linux repro file uses `\r\n` (Python csv default) = 2837 bytes (sha256 `94944183...`); the local reference file uses `\n` = 2780 bytes
  (sha256 `dc2df03f...`). After `tr -d '\r'`, `cmp` reports byte-identical.

No discrepancy affecting any result.

---

## Step 4 — Node main lab tree unmodified (re-hashed after the runs)

`~/ai-design-2026/lab2/lab2_2/src/conv_accel.v` = `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` (unchanged, matches expected and submitted).
All other pre-run hashes re-checked identically post-run: lab2_2 Makefile `11a14b2d...`, src/conv_accel_tb.sv `1d3a1c72...`,
run/conv.f `85bc6f87...`, dse/rtl.f `a9f24860...`; lab2_1 verilog/cachemem.v `36ee837a...`, ex_stage.v `15e55cf0...`,
icache.v `c2b46862...`, id_stage.v `5e413519...`, if_stage.v `f09f6072...`, mem_stage.v `a56914a1...`, pipeline.v `03b0386f...`,
regfile.v `1b83b2e1...`, wb_stage.v `bf6e0a08...`; sys_defs.vh `4a241796...`; run/run_tests.py `846c2bd2...`.
Main lab dirs were only read (copied out of); all builds ran in `~/v3_zip22` and `~/v3_zip21`.

---

## Local artifacts produced (all under `results\verify\v3_repro_zip\`)

- `extracted/` — unzipped submission zip (scratch copy)
- `lab2_2_sim_tail.log` — lab2_2 make xrun tail + all [FRAME]/[PASS]/ALL sentinel lines
- `lab2_1_sim_tail.log` — lab2_1 run_tests.py tail (12 lines)
- `lab2_1_summary.json`, `lab2_1_cases.csv` — fetched from `~/v3_zip21/build/sim/xrun/v3zip_20261216T134428Z_34a7862a/`
- `v3_repro_zip.md` — this report

## Verdict: PASS

Every head-line number is reproduced by the submission ZIP alone, with the expected original given files, and the node main lab tree is untouched.
The single cosmetic difference is CSV line-ending style (`\r\n` on the Linux node vs `\n` in the locally stored reference copy); row content is identical.
