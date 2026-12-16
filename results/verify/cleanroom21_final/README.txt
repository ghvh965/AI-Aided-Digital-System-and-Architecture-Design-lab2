Clean-room reproduction of FINAL submitted lab2_1 RTL
=====================================================

Date (run created_utc): 20261216T133000Z
Node scratch: /home/s2400012891/vfy_clean21 (fresh; main lab dirs untouched, read-only)
Local evidence dir: results/verify/cleanroom21_final/
Files saved here: summary.json (new run), cases.csv (new run), README.txt (this file)

1. Setup commands (node 10.129.70.17:11136, user s2400012891)
--------------------------------------------------------------
# Fresh scratch from verified originals in node main lab2_1
ssh ... 'set -e; rm -rf ~/vfy_clean21; mkdir -p ~/vfy_clean21/verilog; cd ~/ai-design-2026/lab2/lab2_1; \
  cp -r run dse testbench test_progs tools sys_defs.vh Makefile run_tests.sh ~/vfy_clean21/; \
  rm -rf ~/vfy_clean21/run/__pycache__ ~/vfy_clean21/dse/__pycache__; \
  ln -s ~/ai-design-2026/lab2/lab2_1/golden_result ~/vfy_clean21/golden_result'

# Copy 3 given support modules from local Downloads ORIGINALS and the 6 student modules
# from local baseline snapshot results/lab2_1/rtl_pipe-fwd/
scp -P 11136 \
  C:/Users/DELL/Downloads/lab2/lab2/lab2_1/verilog/{cachemem.v,icache.v,regfile.v} \
  results/lab2_1/rtl_pipe-fwd/{pipeline.v,if_stage.v,id_stage.v,ex_stage.v,mem_stage.v,wb_stage.v} \
  s2400012891@10.129.70.17:~/vfy_clean21/verilog/

# Tree check: ~/vfy_clean21/verilog has exactly 9 .v files; dse/rtl.f lists the same 9
# (pipeline, regfile, icache, if_stage, id_stage, ex_stage, mem_stage, wb_stage, cachemem), all OK/present.

# Full suite
ssh ... 'source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/vfy_clean21 && \
  timeout 280 python3 run/run_tests.py --simulator xrun --name vfyclean'
# Run dir: /home/s2400012891/vfy_clean21/build/sim/xrun/vfyclean_20261216T133000Z_598f91fd
# Fetch: ssh cat <rundir>/summary.json, <rundir>/cases.csv  (piped through grep -v warning)

2. Result lines (run_rc=0, 56 [PASS] lines)
-------------------------------------------
ALL TEST CASES PASSED (56/56)
Mean CPI (56 equally weighted cases): 3.160133088
Summary: /home/s2400012891/vfy_clean21/build/sim/xrun/vfyclean_20261216T133000Z_598f91fd/summary.json

Exact mean CPI (JSON float): 3.160133088038037 (identical to baseline: True)
Recomputed arithmetic mean of 56 case CPIs: 3.160133088038037

3. SHA-256 hashes
-----------------
Student modules (6): local lab2/lab2_1/verilog == local snapshot results/lab2_1/rtl_pipe-fwd == node main lab2_1/verilog == new node scratch ~/vfy_clean21/verilog
  pipeline.v  03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c
  if_stage.v  f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0
  id_stage.v  5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa
  ex_stage.v  15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe
  mem_stage.v a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559
  wb_stage.v  bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4

Given support modules (3): new scratch == node main lab2_1/verilog == local Downloads/lab2/lab2/lab2_1/verilog originals == local lab2/lab2_1/verilog (identical hashes)
  cachemem.v  36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508
  icache.v    c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1
  regfile.v   1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa

Compile inputs (new scratch == node main lab2_1 == local Downloads originals):
  testbench/mem.v         6eca0b10dd1bfe7f49dad4111aa3a14c8646ebb5227ddcb0c701744f14e1812e
  testbench/testbench.sv  5976c20d8ac5ba5edfb22d1aa145cdd4cfd171826bc56b5655393eabe6cc9085
  sys_defs.vh             4a241796b13fb1bbeee31ffe29cf52e5e4f2f24b0011c43721b7255bb16e8983
  dse/rtl.f               2342b07efe742242c136c60a1a9c6808726f2bbc12a0342a38bdd7adb0df4417
  (dse/rtl.f hash equals the input_files entry in baseline summary.json; 9 listed = 9 present)

Local evidence file hashes:
  summary.json 7cce1d858390e4dd81a5fab98a501cd81baa0bf15f39e0d5de590ba4348b7f05
  cases.csv    dc2df03f21600dc40fa3c909b1e1be4dd2105c8d247b8fcc107ad7c7e6ac6f5d

4. Comparison vs baseline snapshot results/lab2_1/sim_pipe-fwd
---------------------------------------------------------------
Compared: results/verify/cleanroom21_final/summary.json vs results/lab2_1/sim_pipe-fwd/summary.json
- mean_cpi: exact float match 3.160133088038037 == 3.160133088038037
- test_count=56, full_suite=True, all_passed=True, all_cases_passed=True, eligible_for_comparison=True (same)
- selected_cases: identical list and order (56)
- per-case comparison: 56 vs 56 cases, same name set, 0 field mismatches across
  status/passed/cycles/instructions/cpi/terminal_status/expected_terminal_status/error
- cases.csv: byte-identical to results/lab2_1/sim_pipe-fwd/cases.csv (2780 bytes, 57 lines,
  56 PASS rows, 0 csv-vs-json mismatches)
- rtl_fingerprint: identical 06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d
- input_files (11 entries, incl. all 9 verilog module hashes and dse/rtl.f): identical
- validation_fingerprint: identical bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67
- validation_inputs (284 golden_result hashes): identical (golden_result symlinked to node main lab2_1/golden_result)
Only expected differences: created_utc (20261216T133000Z vs 20261216T122451Z) and run_directory (new scratch path).

Local lab2/lab2_1/verilog six student module hashes == results/lab2_1/rtl_pipe-fwd snapshot: MATCH (all 6).

Conclusion: clean-room reproduction reproduces the baseline submission exactly: 56/56 PASS,
mean CPI 3.160133088038037, all per-case metrics, fingerprints, and compile input hashes identical.
No discrepancy found.
