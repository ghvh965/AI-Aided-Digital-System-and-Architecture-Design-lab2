lab2_1 clean-room reproduction check (student submission rtl_pipe-fwd)
=====================================================================
Date: 2026-12-16 (UTC run timestamp 20261216T125414Z)
Remote node: s2400012891@10.129.70.17 -p 11136 (passwordless ssh)
Node scratch: /home/s2400012891/var_clean21
Node run dir: /home/s2400012891/var_clean21/build/sim/xrun/cleanroom_20261216T125414Z_4a508117

RESULT
------
ALL TEST CASES PASSED (56/56)
Mean CPI (56 equally weighted cases): 3.160133088
Full precision mean_cpi (summary.json): 3.160133088038037
Baseline local run (results/lab2_1/sim_pipe-fwd/summary.json): 3.160133088038037
Per-case (status, cycles, instructions, cpi) identical to baseline: True
cases.csv byte-identical to baseline cases.csv: True (diff exit 0)

Clean-room layout (node: ~/var_clean21/)
-----------------------------------------
~ = /home/s2400012891
~/var_clean21/
  run/           copied from ~/ai-design-2026/lab2/lab2_1/run           (given, original)
  dse/           copied from ~/ai-design-2026/lab2/lab2_1/dse           (given, original; rtl.f unmodified)
  testbench/     copied from ~/ai-design-2026/lab2/lab2_1/testbench     (given, original)
  test_progs/    copied from ~/ai-design-2026/lab2/lab2_1/test_progs    (given, original)
  tools/         copied from ~/ai-design-2026/lab2/lab2_1/tools         (given, original)
  sys_defs.vh    copied from ~/ai-design-2026/lab2/lab2_1/sys_defs.vh   (given, original)
  Makefile       copied from ~/ai-design-2026/lab2/lab2_1/Makefile      (given, original)
  run_tests.sh   copied from ~/ai-design-2026/lab2/lab2_1/run_tests.sh  (given, original)
  golden_result  symlink -> ~/ai-design-2026/lab2/lab2_1/golden_result
  verilog/       9 .v files only:
                   given originals (copied from node main lab tree, hash-verified):
                     cachemem.v, icache.v, regfile.v
                   student submission (overlaid from local snapshot
                     results/lab2_1/rtl_pipe-fwd/):
                     pipeline.v, if_stage.v, id_stage.v, ex_stage.v,
                     mem_stage.v, wb_stage.v
  NOTE: the node main lab tree's experimental verilog/pipeline.v etc. were NOT
        copied; only the three given support modules regfile/icache/cachemem
        were copied from ~/ai-design-2026/lab2/lab2_1/verilog/.
        Node main lab dir and lab2_2 were never modified.

COMMANDS EXECUTED
-----------------
1) Create clean room (node):
   rm -rf ~/var_clean21 && mkdir -p ~/var_clean21/verilog && cd ~/var_clean21 \
     && cp -r ~/ai-design-2026/lab2/lab2_1/{run,dse,testbench,test_progs,tools} . \
     && cp ~/ai-design-2026/lab2/lab2_1/{sys_defs.vh,Makefile,run_tests.sh} . \
     && ln -sfn ~/ai-design-2026/lab2/lab2_1/golden_result golden_result \
     && cp ~/ai-design-2026/lab2/lab2_1/verilog/{regfile.v,icache.v,cachemem.v} verilog/

2) Overlay six student modules (local -> node):
   cd results/lab2_1/rtl_pipe-fwd
   scp -P 11136 pipeline.v if_stage.v id_stage.v ex_stage.v mem_stage.v wb_stage.v \
       s2400012891@10.129.70.17:~/var_clean21/verilog/

3) Verify tree: `ls -1 ~/var_clean21/verilog/*.v | wc -l` -> 9 (exactly the 9 expected).
   `diff ~/var_clean21/dse/rtl.f ~/ai-design-2026/lab2/lab2_1/dse/rtl.f` -> identical.
   dse/rtl.f lists exactly:
     verilog/pipeline.v, verilog/regfile.v, verilog/icache.v, verilog/if_stage.v,
     verilog/id_stage.v, verilog/ex_stage.v, verilog/mem_stage.v, verilog/wb_stage.v,
     verilog/cachemem.v

4) Run full suite (node, xrun):
   source /etc/profile.d/eda.sh
   cd ~/var_clean21 && timeout 250 python3 run/run_tests.py --simulator xrun --name cleanroom
   Tail output:
     [PASS] simplew.s cycles=816 instructions=280 CPI=2.914286
     [PASS] sort.s cycles=3038 instructions=1350 CPI=2.250370
     [PASS] strcmpw.s cycles=556 instructions=211 CPI=2.635071
     [PASS] strcpyw.s cycles=8256 instructions=2725 CPI=3.029725
     [PASS] strlenw.s cycles=475 instructions=105 CPI=4.523810
     ALL TEST CASES PASSED (56/56)
     Mean CPI (56 equally weighted cases): 3.160133088
     Summary: /home/s2400012891/var_clean21/build/sim/xrun/cleanroom_20261216T125414Z_4a508117/summary.json

5) Evidence pulled via ssh cat (filtered) into this directory:
   summary.json  (66,222 bytes; 56 cases, all_passed=true, mean_cpi=3.160133088038037)
   cases.csv     (57 lines incl. header, 56 PASS rows)

SHA256 VERIFICATION (local snapshot vs node clean-room copies)
--------------------------------------------------------------
All verified identical between local snapshot/original and node ~/var_clean21 copies:
  03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c  verilog/pipeline.v   (student)
  f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0  verilog/if_stage.v   (student)
  5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa  verilog/id_stage.v   (student)
  15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe  verilog/ex_stage.v   (student)
  a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559  verilog/mem_stage.v  (student)
  bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4  verilog/wb_stage.v   (student)
  1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa  verilog/regfile.v    (given original, == Downloads original)
  c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1  verilog/icache.v     (given original, == Downloads original)
  36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508  verilog/cachemem.v   (given original, == Downloads original)
  4a241796b13fb1bbeee31ffe29cf52e5e4f2f24b0011c43721b7255bb16e8983  sys_defs.vh          (given original)
  fc2ca28729731222f89b97643e46850b6b1e36bd50f9ea816c86b8efd085d074  Makefile             (given original)
  39c7f4b91b27ecd736ab9d3f709a37d8090df4600e97d75a5bb3e78c366991b0  run_tests.sh         (given original)
  6eca0b10dd1bfe7f49dad4111aa3a14c8646ebb5227ddcb0c701744f14e1812e  testbench/mem.v      (given original)
  5976c20d8ac5ba5edfb22d1aa145cdd4cfd171826bc56b5655393eabe6cc9085  testbench/testbench.sv (given original)
  2342b07efe742242c136c60a1a9c6808726f2bbc12a0342a38bdd7adb0df4417  dse/rtl.f            (given original; node copy == node main copy)

Note: the snapshot regfile.v/icache.v/cachemem.v hashes equal the Downloads
originals, confirming the snapshot's support modules were the given originals;
nevertheless the clean room used the node main tree's given support modules
(not the snapshot) as required.

CONCLUSION
----------
Clean-room reproduction succeeds: overlaying ONLY the six submitted student RTL
modules onto an unmodified original lab2_1 tree yields 56/56 PASS and mean CPI
3.160133088 (full precision 3.160133088038037), with per-case results identical
to the baseline. No discrepancy found. No modifications were made to the node
main lab directory, local main lab directory, or lab2_2.
