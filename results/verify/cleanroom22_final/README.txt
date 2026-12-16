Clean-room reproduction of FINAL submitted lab2_2 RTL
=====================================================
Date (UTC): 2026-12-16
Node: s2400012891@10.129.70.17 -p 11136
Scratch dir on node: ~/vfy_clean22 (fresh, created with rm -rf + mkdir)
Main lab2_2 and lab2_1 untouched (read-only copies only).
Final RTL source: local C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab\lab2\lab2_2\src\conv_accel.v
  P_OC parameter check: line 19 -> "    parameter integer P_OC   = 1"

1. Commands executed
-------------------
# Fresh scratch + copy given files from node main lab2_2
ssh -p 11136 s2400012891@10.129.70.17 'set -e; rm -rf ~/vfy_clean22; \
  mkdir -p ~/vfy_clean22/src ~/vfy_clean22/run ~/vfy_clean22/dse; \
  cp ~/ai-design-2026/lab2/lab2_2/Makefile ~/vfy_clean22/Makefile; \
  cp ~/ai-design-2026/lab2/lab2_2/src/conv_accel_tb.sv ~/vfy_clean22/src/conv_accel_tb.sv; \
  cp ~/ai-design-2026/lab2/lab2_2/run/conv.f ~/vfy_clean22/run/conv.f; \
  cp ~/ai-design-2026/lab2/lab2_2/dse/rtl.f ~/vfy_clean22/dse/rtl.f; \
  chmod -R u+rwX ~/vfy_clean22'

# Copy final submitted RTL from local workspace to scratch
scp -P 11136 lab2/lab2_2/src/conv_accel.v s2400012891@10.129.70.17:~/vfy_clean22/src/conv_accel.v

# Run simulation
ssh -p 11136 s2400012891@10.129.70.17 'source /etc/profile.d/eda.sh >/dev/null 2>&1; \
  cd ~/vfy_clean22 && timeout 200 make xrun 2>&1 | tail -25'

# Fetch full simulator log
ssh -p 11136 s2400012891@10.129.70.17 'cat ~/vfy_clean22/build/xrun/sim.log' \
  2>&1 | grep -v "post-quantum\|vulnerable\|upgraded" | grep -v warning > sim.log
# sim_raw.log = same ssh cat without the "grep -v warning" filter (111 lines vs 108)

2. SHA256 hashes
----------------
RTL (final submitted, all 4 copies identical: local lab2_2/src, local results/lab2_2/rtl_P_OC1,
     local configs/lab2_2/P_OC1, node ai-design-2026/lab2/lab2_2/src, and node ~/vfy_clean22/src):
  760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4  conv_accel.v (7841 bytes)

Given files (local Downloads original == node main lab2_2 == node ~/vfy_clean22, all match):
  11a14b2dd4305155dfe8728590da8d9d58061768da96f46577acf2c48b1a921b  Makefile
  1d3a1c727dbca0bf558ed2532de3a9be40818a88e40281815c2e0c22d5f1803b  src/conv_accel_tb.sv
  85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd  run/conv.f
  a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a  dse/rtl.f

3. Result: PASS 10/10
---------------------
ALL TEST CASES PASSED (10/10)

Required frame lines (all 1710 cycles):
  [FRAME] C10 frame 1: 90 outputs in 1710 cycles
  [FRAME] C09 frame 1: 90 outputs in 1710 cycles
  [FRAME] C10 frame 2: 90 outputs in 1710 cycles

All frame/pass lines:
  [FRAME] C01 frame 1: 4 outputs in 12 cycles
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

(Exact C06/C03/C07 frame lines: C06 f1/f2, C03 f1/f2, C07 f1 = 1973 cycles; C07 f2 = 1710 cycles.)

4. Notes / discrepancies
-----------------------
- No discrepancies in RTL or given-file hashes (local final RTL == rtl_P_OC1 snapshot == configs P_OC1
  snapshot == node main lab2_2 src; given files match Downloads originals).
- Compile stats in raw log: conv_accel.v (0 errors, 0 warnings), conv_accel_tb.sv modules
  conv_accel_case / conv_accel_tb (0 errors, 0 warnings).
- Raw xrun log contains 2 benign elaboration warnings (present in sim_raw.log; filtered from sim.log):
  * xmelab *W,DSEMEL: IEEE 1800-2009 simulation semantics notice.
  * xmelab *W,BNDMEM (./src/conv_accel_tb.sv,345|20): Memory index out of declared bounds on
    TB line `image[(IN_H*IN_W-1)*IN_C+1] = 47;` (testbench code, not DUT).
- The `grep -v warning` filter also removes the 3 "errors: 0, warnings: 0" summary lines;
  see sim_raw.log for the complete unfiltered transcript.
