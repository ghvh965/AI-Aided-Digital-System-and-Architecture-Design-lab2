Final independent Synopsys VCS cross-run of submitted lab2_1 and lab2_2 RTL
==========================================================================

Date (UTC): 2026-12-16 (lab2_1 run created_utc 20261216T133334Z; lab2_2 sim finished 13:33:50 UTC)
Node: s2400012891@10.129.70.17 -p 11136, Synopsys VCS Q-2020.03-SP2-7_Full64
      (every node command prefixed with: source /etc/profile.d/eda.sh >/dev/null 2>&1;)
Scratch dirs (fresh, created with rm -rf + mkdir): ~/vfy_vcs21, ~/vfy_vcs22
Main lab dirs (~/ai-design-2026/lab2/lab2_1, ~/ai-design-2026/lab2/lab2_2) only read
(cp) from, never modified; local main lab dirs not touched; no git used.
Local evidence dir: results/verify/vcs_final/ (the only local dir written).

1. Inputs (SHA-256)
-------------------
lab2_1: 9 files scp'd from local results/lab2_1/rtl_pipe-fwd/*.v into ~/vfy_vcs21/verilog/
(node scratch hashes == local snapshot hashes, all match):
  03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c  pipeline.v (student)
  f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0  if_stage.v (student)
  5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa  id_stage.v (student)
  15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe  ex_stage.v (student)
  a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559  mem_stage.v (student)
  bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4  wb_stage.v (student)
  36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508  cachemem.v (given)
  c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1  icache.v (given)
  1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa  regfile.v (given)
  Given harness copied from node main lab2_1: run, dse, testbench, test_progs, tools,
  sys_defs.vh, Makefile, run_tests.sh; golden_result symlink -> node main lab2_1/golden_result.
  dse/rtl.f lists exactly those 9 modules.

lab2_2: conv_accel.v scp'd from local results/lab2_2/rtl_P_OC1/conv_accel.v -> ~/vfy_vcs22/src/
  760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  conv_accel.v (7841 bytes, P_OC=1)
  (node scratch hash == local snapshot hash)
  Given files copied from node main lab2_2: Makefile, src/conv_accel_tb.sv, run/conv.f, dse/rtl.f.

2. Commands executed
--------------------
# Scratch setup (node)
rm -rf ~/vfy_vcs21 ~/vfy_vcs22
mkdir -p ~/vfy_vcs21/verilog ~/vfy_vcs22/src ~/vfy_vcs22/run ~/vfy_vcs22/dse
cp -r <main lab2_1>/{run,dse,testbench,test_progs,tools,sys_defs.vh,Makefile,run_tests.sh} ~/vfy_vcs21/
rm -rf ~/vfy_vcs21/run/__pycache__ ~/vfy_vcs21/dse/__pycache__
ln -s ~/ai-design-2026/lab2/lab2_1/golden_result ~/vfy_vcs21/golden_result
cp <main lab2_2>/{Makefile,src/conv_accel_tb.sv,run/conv.f,dse/rtl.f} -> ~/vfy_vcs22/...
scp -P 11136 results/lab2_1/rtl_pipe-fwd/*.v            s2400012891@10.129.70.17:~/vfy_vcs21/verilog/
scp -P 11136 results/lab2_2/rtl_P_OC1/conv_accel.v      s2400012891@10.129.70.17:~/vfy_vcs22/src/conv_accel.v

# lab2_1 run (node)
source /etc/profile.d/eda.sh >/dev/null 2>&1
cd ~/vfy_vcs21 && timeout 500 python3 run/run_tests.py --simulator vcs --name vcsfinal \
    > ~/vfy_vcs21/vcsfinal_stdout.log 2>&1 ; echo RUN_RC=$?
# fetched: cat <rundir>/summary.json, <rundir>/cases.csv, <rundir>/compile/console.log,
#          cat ~/vfy_vcs21/vcsfinal_stdout.log  (each piped through grep -v "post-quantum|vulnerable|upgraded")

# lab2_2 run (node)
source /etc/profile.d/eda.sh >/dev/null 2>&1
cd ~/vfy_vcs22 && timeout 260 make vcs > ~/vfy_vcs22/vcs_stdout.log 2>&1 ; echo MAKE_RC=$?
# fetched: cat ~/vfy_vcs22/build/vcs/sim.log, compile.log, vcs_stdout.log

3. Results
----------
lab2_1 (run dir /home/s2400012891/vfy_vcs21/build/sim/vcs/vcsfinal_20261216T133334Z_4dcc7ed2):
  RUN_RC=0, 56 [PASS] lines
  ALL TEST CASES PASSED (56/56)
  Mean CPI (56 equally weighted cases): 3.160133088
  Exact mean_cpi in summary.json: 3.160133088038037 (recomputed arithmetic mean identical)
  summary: test_count=56, full_suite=true, all_passed=true, all_cases_passed=true,
           eligible_for_comparison=true.

lab2_2 (~/vfy_vcs22/build/vcs, sim.log):
  MAKE_RC=0, ALL TEST CASES PASSED (10/10)
  Required frame lines:
    [FRAME] C09 frame 1: 90 outputs in 1710 cycles
    [FRAME] C10 frame 1: 90 outputs in 1710 cycles
    [FRAME] C10 frame 2: 90 outputs in 1710 cycles
  All frame lines (identical set to xrun reference):
    C01 f1 12; C02 f1 66; C03 f1/f2 1973; C04 f1/f2 342; C05 f1 reset after 2/12, f2 108;
    C06 f1/f2 1973; C07 f1 1973, f2 1710; C08 f1 1710; C09 f1 1710; C10 f1/f2 1710
  $finish at 41396 ns (41396000 ps), CPU time 0.930 s, 10/10 PASS.

4. Comparison with xrun references
----------------------------------
lab2_1 vs results/verify/cleanroom21_final/summary.json (xrun) and
         results/lab2_1/sim_pipe-fwd/summary.json (baseline xrun):
  - mean_cpi exact float match: 3.160133088038037 == 3.160133088038037 (vcs == xrun == baseline)
  - selected_cases identical list/order (56); cases same set/order; 0 per-case field mismatches
    across status/passed/cycles/instructions/cpi/terminal_status/expected_terminal_status/error
  - rtl_fingerprint, input_files (11 entries incl. 9 verilog hashes + dse/rtl.f),
    validation_fingerprint, validation_inputs, schema_version: all identical to xrun ref
  - cases.csv: byte-identical to results/verify/cleanroom21_final/cases.csv
    (2780 bytes, sha256 dc2df03f21600dc40fa3c909b1e1be4dd2105c8d247b8fcc107ad7c7e6ac6f5d)
  - Only expected differences vs baseline summary.json: created_utc, run_directory, simulator
    ("vcs" vs "xrun"), and per-case "directory" path inside the cases entries (run scratch path);
    all other case fields identical. NO metric discrepancy.

lab2_2 vs results/verify/cleanroom22_final/sim.log (xrun):
  - Set of [FRAME]/[PASS] lines (sorted) is IDENTICAL to the xrun reference.
  - C09/C10 frame cycles 1710 == xrun 1710; ALL TEST CASES PASSED (10/10) in both.
  - Only difference: raw print interleaving order of lines from cases that print concurrently
    (C08/C10/C03 order in the log). Same lines, different scheduling order; no functional
    discrepancy. All numeric frame counts/cycles match exactly.

5. Compile notes / warnings
---------------------------
lab2_1 VCS compile: clean (0 errors, 0 warnings; "errorinf/lerrorinf" grep hits are linker libs).
lab2_2 VCS compile: 1 warning, same benign testbench issue xrun flagged (BNDMEM):
  Warning-[SIOB] Select index out of bounds, src/conv_accel_tb.sv line 345,
  "image[((((IN_H * IN_W) - 1) * IN_C) + 1)]" (index out of declared bounds [5:0]),
  in module instance c01. This is given testbench code, not the DUT (conv_accel.v);
  it also appears in the xrun reference as xmelab *W,BNDMEM at the same testbench line.
  No warnings from conv_accel.v.

6. Saved files (results/verify/vcs_final/)
------------------------------------------
lab2_1/summary.json          d2f4a95e65e2c0fae1e8a81a7b20bf1258053cf5d26d9a0f5c033b26a34b3c9b (65993 B)
lab2_1/cases.csv             dc2df03f21600dc40fa3c909b1e1be4dd2105c8d247b8fcc107ad7c7e6ac6f5d (2780 B, == xrun)
lab2_1/run_tests_stdout.log  2ee44f735e3a7d29f03fa679996688453b2e3b3a83a64b997625aaa009cf9f22 (3688 B)
lab2_1/compile_console.log   ebbbae9e1bbb6ab5a2b456434532d310f3cdbe7eacf885c6b77fc4454241207c
lab2_2/sim.log               a5f4d0c0e2539e05a405a7d0ed7189db0d8c30d6164ee9dfadef80ef8e6eb475 (37 lines)
lab2_2/make_vcs_stdout.log   2d819fbcae946960918e975820cc4cb779e765f894bfb0ff7ef966eff4152566 (78 lines)
lab2_2/compile.log           bc3d4803f2eaf8f179cf7db13eb6b542bd5bcaba58d363b9eecdf78e24b6730c (45 lines)
compare_lab21.py             208653eb334bc20b8f46f8cc6602f50dee26ce53cbb2e804f39409cec3e7fd81 (comparison helper)

Conclusion: both submitted RTL snapshots pass under Synopsys VCS exactly as under xrun.
lab2_1: 56/56 PASS, mean CPI 3.160133088038037 (identical to xrun and baseline).
lab2_2: 10/10 PASS, C09/C10 frames 1710 cycles (identical to xrun).
No discrepancies found.
