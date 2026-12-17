Lab 2 submission package - 第 12 组 (Team 12)
================================================

This archive contains the Lab 2 deliverables: the experiment report (PDF),
the submitted RTL for both labs, the DSE configuration archives, and optional
verification evidence.  MANIFEST.txt / manifest.json list size and SHA-256 of
every payload file (PENDING count: 0 at packaging time).

Contents
--------
  Lab2_Report_team12.pdf            experiment report (12 pages, Chinese)
  lab2_1/verilog/               6 submitted student modules (final baseline pipe-fwd):
                            pipeline.v, if_stage.v, id_stage.v, ex_stage.v,
                            mem_stage.v, wb_stage.v and GIVEN_SUPPORT_NOTES.txt
  lab2_1/dse/rtl.f          original CPU synthesis and simulation file list
  lab2_1/configs/<cfg>/     14 DSE configs (iter-mul1/2/4/8/16/32, pipe-alusub,
                            pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd,
                            pipe-nofwd, pipe-nohaz, serial): rtl/ (9 .v),
                            sim_summary.json, sim_cases.csv, dse_summary.json, dse_summary.csv,
                            run_manifest.json, area.rpt, timing.rpt
  lab2_2/src/               conv_accel.v (final P_OC=1)
  lab2_2/run/conv.f         original simulation file list
  lab2_2/dse/rtl.f          original synthesis file list
  lab2_2/configs/<cfg>/     9 DSE configs (P_OC1, P_OC2, P_OC3, P_OC3_TK2,
                            P_OC3_TK3, P_OC3_TK5, P_OC3_TK9, P_OC2_TK2,
                            P_OC3_TK2_OVL): conv_accel.v, sim.log,
                            frame_cycles.txt, dse_summary.json/.csv,
                            run_manifest.json, area.rpt, timing.rpt
  EVIDENCE_OPTIONAL/        audit reports (with post-audit addenda), variant
                            audits, clean-room reproduction records, VCS
                            cross-check logs, difftest summaries, waveforms
                            (VCD + PNG), report figures
  MANIFEST.txt, manifest.json

Key results
-----------
  lab2_1  Xcelium 56/56, mean CPI 3.160133088 (pipe-fwd baseline); 14 configs
          synthesized with Genus/GPDK045 at 30 ns, all timing MET. Best CPI:
          pipe-combo 2.824732 (148,249.8 um^2); smallest area: iter-mul1
          141,910.8 um^2; Pareto frontier has 7 configs.
  lab2_2  Xcelium 10/10, C09 f1 / C10 f1 / C10 f2 = 1710 / 1710 / 1710 cycles
          (P_OC1 baseline); 9 configs synthesized at 10 ns, all timing MET.
          Fastest: P_OC3_TK9 150 cycles; balanced: P_OC3_TK2_OVL 303 cycles,
          33,151.4 um^2; Pareto frontier has 8 configs.

How to reproduce (XLAB node)
----------------------------
  source /etc/profile.d/eda.sh
  # lab2_1: copy lab2_1/verilog/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v
  #         over ~/ai-design-2026/lab2/lab2_1/verilog/ (keep given support files)
  cd ~/ai-design-2026/lab2/lab2_1
  make xrun          # expect ALL TEST CASES PASSED (56/56), mean CPI 3.160133088
  # lab2_2: copy lab2_2/src/conv_accel.v over ~/ai-design-2026/lab2/lab2_2/src/
  cd ~/ai-design-2026/lab2/lab2_2
  make xrun          # expect ALL TEST CASES PASSED (10/10), C09/C10 = 1710 cycles
  # Other DSE configs: overlay the config's rtl files and repeat.
  # Synthesis: see the PDF report section 4.2 for the exact make dse invocation
  # (lab2_1 needs SIM_SUMMARY=<run>/summary.json; lab2_2 uses make dse DSE_ARGS='--name <cfg>').

See the PDF report (sections 2-4) for the full method, DSE analysis and
verification summary.

Public copy: login and host identifiers in paths and logs have been replaced.
Set XLAB_TARGET and XLAB_PORT for the optional report collection scripts.
