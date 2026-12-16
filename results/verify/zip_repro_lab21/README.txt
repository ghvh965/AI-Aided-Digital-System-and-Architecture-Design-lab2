ZIP REPRO VERIFICATION — lab2_1 from FINAL submission zip (TA acceptance simulation)
====================================================================================
Date (UTC): 2026-12-16
Local workspace: C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab
Zip under test:  submission\Lab2_Report_team12.zip
Zip sha256:      8e5bd14eec1721de7bd011f67872db56040586b2341e5ee4462034e5d5ec3f53 (local == node copy)
Node scratch:    ~/vfy_zip21/  (x/ extracted zip, run_lab/ pristine tree + zip overlay)
Main lab dirs and lab2_2 were NOT modified. No git commands were run. No resynthesis was run.

VERDICT
-------
PASS. Using ONLY the files inside the zip overlaid onto a pristine original lab2_1 tree,
the full official suite reproduces:
  ALL TEST CASES PASSED (56/56)
  Mean CPI (56 equally weighted cases): 3.160133088
summary.json mean_cpi = 3.160133088038037, all_cases_passed=true, test_count=56.
56/56 PASS rows in cases.csv (57 lines incl. header).

COMMANDS RUN (node; prefix `source /etc/profile.d/eda.sh`; ssh filtered with grep -v post-quantum/vulnerable/upgraded)
--------------------------------------------------------------------------------------------------------------------
1) mkdir -p ~/vfy_zip21
   scp -P 11136 submission\Lab2_Report_team12.zip s2400012891@10.129.70.17:~/vfy_zip21/sub.zip
   cd ~/vfy_zip21 && mkdir -p x && cd x && unzip -q ../sub.zip
   sha256sum ../sub.zip  -> 8e5bd14eec1721de7bd011f67872db56040586b2341e5ee4462034e5d5ec3f53

2) Build pristine tree:
   Z=~/vfy_zip21/run_lab; M=~/ai-design-2026/lab2/lab2_1
   mkdir -p $Z/verilog
   cp -r $M/run $M/dse $M/testbench $M/test_progs $M/tools $M/sys_defs.vh $M/Makefile $M/run_tests.sh $Z/
   (removed __pycache__ dirs from the copies)
   ln -sfn $M/golden_result $Z/golden_result
   cp $M/verilog/{regfile.v,icache.v,cachemem.v} $Z/verilog/        # given support modules
   cp ~/vfy_zip21/x/Lab2_Report_team12/lab2_1/rtl/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v $Z/verilog/  # ONLY student modules from zip

3) cd ~/vfy_zip21/run_lab && timeout 250 python3 run/run_tests.py --simulator xrun --name zipcheck
   (exit code 0; full log saved as zipcheck.log; summary at
    build/sim/xrun/zipcheck_20261216T133620Z_19a556b5/{summary.json,cases.csv})
   Tail:
     [PASS] simplew.s cycles=816 instructions=280 CPI=2.914286
     [PASS] sort.s cycles=3038 instructions=1350 CPI=2.250370
     [PASS] strcmpw.s cycles=556 instructions=211 CPI=2.635071
     [PASS] strcpyw.s cycles=8256 instructions=2725 CPI=3.029725
     [PASS] strlenw.s cycles=475 instructions=105 CPI=4.523810
     ALL TEST CASES PASSED (56/56)
     Mean CPI (56 equally weighted cases): 3.160133088
     Summary: /home/s2400012891/vfy_zip21/run_lab/build/sim/xrun/zipcheck_20261216T133620Z_19a556b5/summary.json

ZIP EXTRACTION LAYOUT (Lab2_Report_team12/)
-------------------------------------------
  Lab2_Report_team12.pdf, MANIFEST.txt, manifest.json
  lab2_1/rtl/                  pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v
                               dse_rtl.f, GIVEN_SUPPORT_NOTES.txt
  lab2_1/configs/<cfg>/        14 configs (iter-mul1/2/4/8/16/32, pipe-alusub/bid/combo/earlyld/fwd/nofwd/nohaz, serial),
                               each = rtl/ (9 .v), sim_summary.json, sim_cases.csv, dse_summary.json/.csv,
                               run_manifest.json, area.rpt, timing.rpt
  lab2_2/rtl/, lab2_2/configs/<cfg>/ (9 configs), EVIDENCE_OPTIONAL/...
Layout is intentionally overlay-style: only student RTL + config artifacts are shipped;
no given tree (run/, dse/, testbench/, test_progs/, tools/, sys_defs.vh, Makefile,
run_tests.sh) and no golden_result are bundled. This is documented in MANIFEST.txt and
lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt, and applies cleanly onto the original package.

SHA-256 COMPARISONS
-------------------
Student six modules (zip lab2_1/rtl == overlay run_lab/verilog == node main lab2_1/verilog):
  pipeline.v 03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c
  if_stage.v f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0
  id_stage.v 5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa
  ex_stage.v 15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe
  mem_stage.v a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559
  wb_stage.v bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4

Given support modules (node main lab2_1/verilog == local original C:\Users\DELL\Downloads\lab2\lab2\lab2_1\verilog):
  regfile.v  1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa  MATCH original
  icache.v   c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1  MATCH original
  cachemem.v 36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508  MATCH original
  (student modules above differ from original as expected: original pipeline 6bfd21f1..., etc.)

Given top-level files copied into run_lab (== local originals):
  sys_defs.vh  4a241796b13fb1bbeee31ffe29cf52e5e4f2f24b0011c43721b7255bb16e8983  MATCH original
  Makefile     fc2ca28729731222f89b97643e46850b6b1e36bd50f9ea816c86b8efd085d074  MATCH original
  run_tests.sh 39c7f4b91b27ecd736ab9d3f709a37d8090df4600e97d75a5bb3e78c366991b0  MATCH original
  dse/rtl.f    2342b07efe742242c136c60a1a9c6808726f2bbc12a0342a38bdd7adb0df4417  MATCH original

File list check: zip lab2_1/rtl/dse_rtl.f sha256 = 2342b07e...417, byte-identical (diff empty) to
original dse/rtl.f; it lists exactly the 9 original sources (pipeline, regfile, icache, if_stage,
id_stage, ex_stage, mem_stage, wb_stage, cachemem). No extra modules/headers were added.

PIPE-COMBO CONFIG FROM THE ZIP (step 4)
---------------------------------------
Presence: lab2_1/configs/pipe-combo/ contains rtl/ (9 .v), sim_summary.json, sim_cases.csv,
dse_summary.json/.csv, run_manifest.json, area.rpt, timing.rpt, dse_summary.csv/json.
Zip pipe-combo RTL sha256 (all 9 compared against workspace configs\lab2_1\pipe-combo\*.v — 9/9 IDENTICAL):
  cachemem.v  36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508  = workspace
  regfile.v   1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa  = workspace
  icache.v    c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1  = workspace
  ex_stage.v  b2da9da787a9dcfbbf5a6dd281aa9d9ba5f197201276e63dea66564126dcc09a  = workspace (spot-check 1)
  if_stage.v  dc1e9b6dec457d6618d522d95d792104e89ac097f8b0bf32d2fddf7a7cea5beb  = workspace (spot-check 2)
  id_stage.v  5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa  = workspace
  mem_stage.v 563ad2ab9eea6e32b4ead6300fb127cfd82cb6d8e099b84f611618f033e85e66  = workspace
  pipeline.v  2a016a65909dbf92db3d76abc1655ade6a603a58df577c7f1aa1b3b640082cab  = workspace
  wb_stage.v  bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4  = workspace
Zip pipe-combo sim_summary.json: all_cases_passed=true, test_count=56, mean_cpi=2.824731775204645
(rounds to 2.8247 as claimed in MANIFEST.txt); its input_files sha256 entries match the 9 config
RTL files + dse/rtl.f + sys_defs.vh listed above (rtl_fingerprint a204d827...).
(No resynthesis performed.)

DISCREPANCIES / ISSUES
----------------------
- None blocking reproduction. Two layout notes for TA awareness:
  1) Zip is an overlay package (student RTL + config artifacts only); reproducing requires copying
     the six modules into an original lab2_1 tree that still has given support files
     (verilog/regfile.v, icache.v, cachemem.v, sys_defs.vh, run/, dse/, testbench/, tools/, golden_result).
     This is explicitly documented in GIVEN_SUPPORT_NOTES.txt / MANIFEST.txt and worked cleanly.
  2) Workspace configs\lab2_1\pipe-combo only stores rtl snapshots + design_note.md, whereas the zip
     config dirs additionally contain sim reports (sim_summary.json etc.); the RTL snapshot hashes
     match 9/9 and zip sim_summary mean_cpi 2.824731775204645 is consistent with the 2.8247 claim.
- final lab2_1/rtl modules differ from pipe-combo config RTL (expected: final submission = pipe-fwd
  variant, mean CPI 3.1601; pipe-combo is a DSE config with CPI 2.8247).

EVIDENCE FILES IN THIS DIRECTORY
--------------------------------
  summary.json  - copy of node zipcheck run summary.json (mean_cpi 3.160133088038037, 56/56)
  cases.csv     - copy of node zipcheck run cases.csv (56 PASS rows + header)
  zipcheck.log  - full node stdout log of the 56-case xrun run
  README.txt    - this file
