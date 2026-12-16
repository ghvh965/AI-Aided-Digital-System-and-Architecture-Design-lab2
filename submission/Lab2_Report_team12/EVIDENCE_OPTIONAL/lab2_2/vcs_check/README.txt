Lab 2.2 conv_accel (P_OC = 1) -- independent Synopsys VCS cross-check
=====================================================================
Purpose : Cross-validate the canonical P_OC=1 conv_accel RTL on Synopsys VCS
          (primary runs used Cadence Xcelium) in an isolated remote scratch
          directory, without modifying the main lab directories.

Inputs
------
RTL snapshot   : results/lab2_2/rtl_P_OC1_check/conv_accel.v
                 (copy of lab2/lab2_2/src/conv_accel.v with the single line
                 "parameter integer P_OC = 1"; md5 582205296e70ebe1c4a5154a37bf8c88)
Testbench      : lab2/lab2_2/src/conv_accel_tb.sv (public, unmodified copy)
Remote scratch : ~/var_vcs22 on s2400012891@10.129.70.17:11136
Simulator      : Synopsys VCS Q-2020.03-SP2-7_Full64
Command        : source /etc/profile.d/eda.sh
                 cd ~/var_vcs22 && make vcs

Full-suite result (VCS): ALL TEST CASES PASSED (10/10), 0 [FAIL] lines
---------------------------------------------------------------------
Summary line in sim.log:
  ALL TEST CASES PASSED (10/10)

[PASS] lines in sim.log (10 entries; printed in completion order because
all 10 testbench instances run concurrently):
  [PASS] C01 tiny_signed
  [PASS] C02 signed_extremes
  [PASS] C05 reset_and_recovery
  [PASS] C04 rectangular_stride_and_busy
  [PASS] C08 signed_cancellation
  [PASS] C09 dense_seed37
  [PASS] C10 dense_reload_seed83_109
  [PASS] C07 sparse_corner_channels
  [PASS] C03 padding_and_backpressure
  [PASS] C06 zero_after_nonzero

[FRAME] lines in sim.log (VCS, verbatim):
  [FRAME] C01 frame 1: 4 outputs in 12 cycles
  [FRAME] C05 frame 1: reset during a stall after 2/12 outputs
  [FRAME] C02 frame 1: 2 outputs in 66 cycles
  [FRAME] C05 frame 2: 12 outputs in 108 cycles
  [FRAME] C04 frame 1: 18 outputs in 342 cycles
  [FRAME] C04 frame 2: 18 outputs in 342 cycles
  [FRAME] C08 frame 1: 90 outputs in 1710 cycles
  [FRAME] C09 frame 1: 90 outputs in 1710 cycles
  [FRAME] C10 frame 1: 90 outputs in 1710 cycles
  [FRAME] C03 frame 1: 90 outputs in 1973 cycles
  [FRAME] C06 frame 1: 90 outputs in 1973 cycles
  [FRAME] C07 frame 1: 90 outputs in 1973 cycles
  [FRAME] C10 frame 2: 90 outputs in 1710 cycles
  [FRAME] C07 frame 2: 90 outputs in 1710 cycles
  [FRAME] C03 frame 2: 90 outputs in 1973 cycles
  [FRAME] C06 frame 2: 90 outputs in 1973 cycles

Frame-cycle comparison with the Xcelium (xrun) reference (P_OC = 1)
-------------------------------------------------------------------
  Case / frame     VCS      xrun (expected)   result
  C09 frame 1      1710     1710              match
  C10 frame 1      1710     1710              match
  C10 frame 2      1710     1710              match
  Pass/fail status: VCS 10/10 PASS vs xrun 10/10 PASS -> match.
  No discrepancy was observed in pass/fail status or in the reported frame
  cycle counts.

Waveform run (single case C03 with VCD, VCS)
--------------------------------------------
  Command : cd ~/var_vcs22 && make vcs CASE=C03 WAVES=1
  Result  : TEST CASE C03 PASSED
            [FRAME] C03 frame 1: 90 outputs in 1973 cycles
            [FRAME] C03 frame 2: 90 outputs in 1973 cycles
  Sim log : results/lab2_2/vcs_check/sim_C03_waves.log (single-case log)
  VCD     : results/vcd/lab22_C03.vcd
            (736564 bytes, md5 d0f2e98590dbb0bd4678dd296baf473c,
             Synopsys VCS version Q-2020.03-SP2-7_Full64, $timescale 1ps,
             scope conv_accel_tb.c03, dumped via $dumpvars(0, c03))
  Plot    : report/vcd_plot_lab22.py -> report/assets/lab22_wave_C03.png
            Window = C03 frame 1, cycles 1945..2004 (60 cycles, 10 ns each;
            frame 1 starts at t = 1195 ns and ends at t = 20925 ns = 1973
            cycles; the final handshake rising edge is at cycle 1973).
            - STALL 1: cycles 1948-1950, out_valid=1 & out_ready=0,
              out_data held at 0x0000034E (846); accepted at edge 1951.
            - STALL 2 (final beat): cycles 1970-1972, out_data held at
              0x000003AC (940); accepted at edge 1973, which is the final
              output handshake: busy falls 1->0, done pulses 0->1 for one
              cycle (cycle 1974), state returns to IDLE.

Notes
-----
- results/lab2_2/vcs_check/sim.log is the full-suite VCS log with tool
  warning lines filtered out (grep -v -i warning); all [PASS]/[FRAME]/
  summary lines are preserved verbatim.
- sim_C03_waves.log is the single-case C03 (+vcd) log fetched after the
  WAVES=1 run overwrote the node's build/vcs/sim.log.
- Local main lab directories (lab2/lab2_2/...) and the node copy
  ~/ai-design-2026/lab2/lab2_2 were not modified.
