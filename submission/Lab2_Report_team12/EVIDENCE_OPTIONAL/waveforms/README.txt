lab2_1 waveform evidence (baseline rtl_pipe-fwd, 9 RTL files) - VCD dumps + timing-diagram PNGs
================================================================================================
Generated 2026-12-16 with Cadence Xcelium (xrun 21.09) on the XLAB node in an isolated scratch
copy (~/var_wave1/). The main lab directory ~/ai-design-2026/lab2/lab2_1 was not modified.
All VCD signals live in scope testbench.pipeline_0 (and its children); dumped by testbench
$dumpvars(0, pipeline_0). VCD timescale: 100 ps; clock period = 50 VCD units = 5 ns.

1. Waveform simulations (run/run_tests.py --simulator xrun --name wave --case <case> --waves)
   Every selected case passed: "SELECTED TEST CASES PASSED (1/1)".
   case        PASS line                                                                 VCD file
   04-branch   [PASS] 04-branch.s cycles=2011 instructions=502 CPI=4.005976              lab21_04-branch.vcd
   05-loop     [PASS] 05-loop.s cycles=1035 instructions=512 CPI=2.021484                lab21_05-loop.vcd
   12-copy     [PASS] 12-copy.s cycles=276  instructions=131 CPI=2.106870                lab21_12-copy.vcd

2. Important note on 04-branch (why 05-loop is used for the branch figure)
   04-branch.s is "Test simple branch never-taken logic" (lda $r0,0; bne $r0,loop ...).
   In the baseline RTL, redirect = id_ex_valid_reg && ex_take_branch_w && !mem_stall_w stays
   0 for the entire 04-branch dump (redirect, mem_stall_w, load_use_stall are constant 0 across
   all 2011 cycles), so 04-branch contains no taken-branch flush to show.
   The dedicated always-taken branch test 05-loop (subq/bgt loop, 254 taken branches) was
   therefore additionally run with --waves in the same scratch directory and is used for the
   taken-branch flush figure. 12-copy supplies the load/store memory-handshake figure.

3. Figures (rendered by report/vcd_plot_lab21.py: stdlib-only VCD parser + matplotlib)
   X axis: x = t/50 - 0.5, so tick c is the rising clock edge of cycle c; a signal is
   considered to belong to cycle c when sampled at t = 50*c + 49.

   report/assets/wave_lab21_branch.png   source: results/vcd/lab21_05-loop.vcd
     Cycle window chosen: cycles 21-60 (40 cycles).
     Rows: clock, if_stage_pc[63:0], redirect, if_valid_inst_out, if_id_valid_inst,
           id_ex_valid_inst, ex_mem_valid_inst, mem_wb_valid_inst, mem_stall_w,
           load_use_stall.
     Shows: taken branch bgt at PC 0x8 -> target 0x4. redirect=1 at cycles 23,27,31,...,59
            (yellow), ex_branch_target_w=0x4. In the following flush cycles 24,28,...,60
            (blue) if_id_valid_inst=0 and id_ex_valid_inst=0: IF/ID and ID/EX are squashed
            to bubbles, if_valid_inst_out=0 in the redirect cycle, and if_stage_pc restarts
            at target 0x4 one cycle after redirect=1, then refills 0x8, 0xc, 0x10.
            mem_stall_w = load_use_stall = 0 throughout (bubbles are purely branch-induced).

   report/assets/wave_lab21_mem.png      source: results/vcd/lab21_12-copy.vcd
     Cycle window chosen: cycles 47-56 (10 cycles).
     Rows: clock, if_stage_pc[63:0], dmem_command[1:0], proc2mem_command[1:0],
           proc2mem_addr[63:0], proc2mem_data[63:0], mem2proc_response[3:0],
           mem2proc_tag[3:0], mem2proc_data[63:0], mem_stall_w, load_use_stall,
           if_id/id_ex/ex_mem/mem_wb valid bits, pipeline_commit_wr_en,
           pipeline_commit_wr_data[63:0].
     Bus encoding: 0=NONE (BUS_NONE), 1=LOAD (BUS_LOAD), 2=STORE (BUS_STORE).
     Shows: cycle 50 dmem BUS_STORE 0x1008 <- 0xa, mem_stall_w=1 until accepted
            (mem2proc_response=1 in cycle 51); cycle 51 dmem BUS_LOAD 0x1008 (load-use
            hazard already gave load_use_stall=1 in cycle 50 and id_ex_valid_inst=0 in
            cycles 51-55); cycle 52 mem2proc_response=2 -> load accepted with tag 2
            (mem_stage_0.state=S_WAIT, tag=2); cycles 51-55 mem_stall_w=1 for the load
            (cycle 51 request + cycles 52-55 wait): if_stage_pc=0x18 held, IF/ID and
            EX/MEM held (cycles 51-55), mem_wb_valid_inst=0 bubble (cycles 52-55);
            cycle 56 mem2proc_tag=2 returns mem2proc_data=0xa, mem_stall_w=0 and
            the load commits (pipeline_commit_wr_en=1, pipeline_commit_wr_data=0xa).
            In the waveform mem_stall_w is high over cycles 50-55 (continuous intervals
            50.0-50.7 and 51.0-55.7; it dips for 0.3 cycle at the end of the store when the
            store is accepted). proc2mem_* is the shared I/D bus: events not aligned with
            dmem_command (e.g. tag 1 / data 0x555 in cycle 50) are I-cache line fills.

4. Files and sizes (bytes)
   results/vcd/lab21_04-branch.vcd          1447607
   results/vcd/lab21_05-loop.vcd            1181675
   results/vcd/lab21_12-copy.vcd             263724
   results/vcd/lab22_C03.vcd                 736564  (Synopsys VCS dump; provenance in EVIDENCE_OPTIONAL/lab2_2/vcs_check/README.txt)
   results/vcd/README.txt                    this file
   report/vcd_plot_lab21.py                   34804  (791 lines)
   report/vcd_plot_lab22.py                   34439  (889 lines)
   report/assets/wave_lab21_branch.png       288173  (2400 x 1187 px, 150 dpi)
   report/assets/wave_lab21_mem.png          506560  (2400 x 1812 px, 150 dpi)
   report/assets/lab22_wave_C03.png          478083  (2550 x 1729 px, 150 dpi)

5. Regeneration
   python report/vcd_plot_lab21.py             # both figures (also runs sanity assertions)
   python report/vcd_plot_lab21.py branch      # branch figure only
   python report/vcd_plot_lab21.py mem         # memory figure only
   python report/vcd_plot_lab21.py --info results/vcd/lab21_05-loop.vcd
   Remote scratch on node: ~/var_wave1/ ; raw VCD paths:
     ~/var_wave1/build/sim/xrun/wave_*/cases/04-branch/pipeline.vcd
     ~/var_wave1/build/sim/xrun/wave_*/cases/05-loop/pipeline.vcd
     ~/var_wave1/build/sim/xrun/wave_*/cases/12-copy/pipeline.vcd
