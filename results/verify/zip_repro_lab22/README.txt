TA acceptance-workflow reproduction: FINAL submission zip -> lab2_2 rebuild
==========================================================================
Date (UTC): 2026-12-16
Zip:        submission/Lab2_Report_team12.zip
Zip sha256: 8e5bd14eec1721de7bd011f67872db56040586b2341e5ee4462034e5d5ec3f53
Node:       s2400012891@10.129.70.17:11136
Scratch:    ~/vfy_zip22/{x,run_lab}   (main lab dirs untouched, read-only)
Evidence:   results/verify/zip_repro_lab22/{sim.log,xrun_full.log,README.txt}

VERDICT: PASS
- `make xrun` on pristine given tree + ONLY zip's lab2_2/rtl/conv_accel.v:
  exit 0, "ALL TEST CASES PASSED (10/10)"
  [FRAME] C09 frame 1: 90 outputs in 1710 cycles
  [FRAME] C10 frame 1: 90 outputs in 1710 cycles
  [FRAME] C10 frame 2: 90 outputs in 1710 cycles
- Extracted rtl/conv_accel.v default P_OC = 1 (line 19: `parameter integer P_OC   = 1`).
- No issues blocking TA reproduction.

1) Commands executed
-------------------
# local
sha256sum submission/Lab2_Report_team12.zip
  -> 8e5bd14eec1721de7bd011f67872db56040586b2341e5ee4462034e5d5ec3f53

# to node
ssh ... 'mkdir -p ~/vfy_zip22/x ~/vfy_zip22/run_lab'
scp -P 11136 submission/Lab2_Report_team12.zip s2400012891@10.129.70.17:~/vfy_zip22/sub.zip
# on node
sha256sum ~/vfy_zip22/sub.zip   # matches local hash above
unzip -q ~/vfy_zip22/sub.zip -d ~/vfy_zip22/x

# build pristine tree: given files from ~/ai-design-2026/lab2/lab2_2 + zip's conv_accel.v
SRC=~/ai-design-2026/lab2/lab2_2 ; Z=~/vfy_zip22/x/Lab2_Report_team12/lab2_2/rtl/conv_accel.v ; R=~/vfy_zip22/run_lab
cp $SRC/Makefile $R/Makefile
cp $SRC/src/conv_accel_tb.sv $R/src/conv_accel_tb.sv
cp $SRC/run/conv.f $R/run/conv.f
cp $SRC/dse/rtl.f $R/dse/rtl.f
cp $Z $R/src/conv_accel.v

# run
cd ~/vfy_zip22/run_lab && timeout 200 make xrun > ~/vfy_zip22/xrun_full.log 2>&1 ; echo $?  # -> 0
tail -25 ~/vfy_zip22/xrun_full.log
# -> [FRAME] C09 frame 1: 90 outputs in 1710 cycles ; C10 f1/f2 1710 ; ALL TEST CASES PASSED (10/10)

2) Zip layout for lab2_2 (as extracted)
---------------------------------------
Lab2_Report_team12/
  MANIFEST.txt, manifest.json, Lab2_Report_team12.pdf
  lab2_2/
    rtl/
      conv_accel.v          (7841 B)  <- final canonical, P_OC default = 1
      run_conv.f            (38 B)    <- copy of given run/conv.f (content identical)
      dse_rtl.f             (130 B)   <- copy of given dse/rtl.f (content identical)
    configs/                (8 configs: P_OC1, P_OC2, P_OC2_TK2, P_OC3, P_OC3_TK2,
                             P_OC3_TK2_OVL, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9)
layout note: zip does NOT mirror original tree paths (original: src/conv_accel.v,
run/conv.f, dse/rtl.f). It uses lab2_2/rtl/{conv_accel.v,run_conv.f,dse_rtl.f}.
MANIFEST.txt documents this mapping ("final canonical conv_accel.v (P_OC=1),
run_conv.f, dse_rtl.f (both original)"). Functional overlay target is unambiguous:
rtl/conv_accel.v -> src/conv_accel.v. run_conv.f content == run/conv.f,
dse_rtl.f content == dse/rtl.f, so semantics are preserved.

3) Hashes (sha256)
------------------
Given files (node ~/ai-design-2026/lab2/lab2_2, == Downloads originals, == run_lab copies):
  11a14b2dd4305155dfe8728590da8d9d58061768da96f46577acf2c48b1a921b  Makefile
  1d3a1c727dbca0bf558ed2532de3a9be40818a88e40281815c2e0c22d5f1803b  src/conv_accel_tb.sv
  85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd  run/conv.f
  a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a  dse/rtl.f
Submitted / overlay:
  760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  zip lab2_2/rtl/conv_accel.v
  760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  run_lab/src/conv_accel.v (overlay)
  760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  node main lab2_2/src/conv_accel.v (read-only sanity)
Config P_OC3_TK2_OVL:
  c61518fcd718572e597fe7c9e697e03571d5badcaa952c24a1aec5728c7cb588  zip configs/P_OC3_TK2_OVL/conv_accel.v
  c61518fcd718572e597fe7c9e697e03571d5badcaa952c24a1aec5728c7cb588  workspace configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v  (MATCH)
  (same hash recorded in zip config run_manifest.json input_files[src/conv_accel.v])

4) Reproduced sim result (default P_OC=1 rtl from zip)
------------------------------------------------------
[PASS] C01 tiny_signed
[PASS] C02 signed_extremes
[PASS] C05 reset_and_recovery
[PASS] C04 rectangular_stride_and_busy
[FRAME] C10 frame 1: 90 outputs in 1710 cycles
[FRAME] C09 frame 1: 90 outputs in 1710 cycles
[PASS] C09 dense_seed37
[PASS] C08 signed_cancellation
[FRAME] C10 frame 2: 90 outputs in 1710 cycles
[PASS] C10 dense_reload_seed83_109
[PASS] C07 sparse_corner_channels
[PASS] C03 padding_and_backpressure
[PASS] C06 zero_after_nonzero
ALL TEST CASES PASSED (10/10)
xrun compile/elab: errors: 0, warnings: 0; xrun exit code 0

5) Zip config P_OC3_TK2_OVL completeness spot-check
---------------------------------------------------
Files present in zip lab2_2/configs/P_OC3_TK2_OVL/ (all required + extras):
  conv_accel.v (11835 B), sim.log (3439 B), dse_summary.json (627 B),
  run_manifest.json (1389 B), frame_cycles.txt (162 B),
  plus dse_summary.csv, area.rpt, timing.rpt
frame_cycles.txt:
  [FRAME] C09 frame 1: 90 outputs in 303 cycles
  [FRAME] C10 frame 1: 90 outputs in 303 cycles
  [FRAME] C10 frame 2: 90 outputs in 303 cycles
  average = 303.00 cycles
sim.log contains "[PASS] ..." for all 10 cases, C09/C10 frames at 303 cycles,
and "ALL TEST CASES PASSED (10/10)".
dse_summary.json: status ok, cell_area_um2 33151.36, worst_slack_ns 0.023,
timing_met true, cell_count 11000.

6) Notes / discrepancies
------------------------
- Minor layout naming difference (rtl/run_conv.f, rtl/dse_rtl.f instead of
  run/conv.f, dse/rtl.f) documented in MANIFEST.txt; does not block reproduction
  because the TA overlay uses given originals and only conv_accel.v is overlaid.
- The 1710-cycle default (P_OC=1) vs 303-cycle P_OC3_TK2_OVL config sim.log is
  expected: the config snapshot is the P_OC=3 variant (different file,
  sha c61518fc...), whereas the submitted default rtl is P_OC=1.
- Workspace configs/lab2_2/P_OC3_TK2_OVL/ locally contains only conv_accel.v;
  the rest of the config evidence is produced at packaging time and present in
  the zip.
