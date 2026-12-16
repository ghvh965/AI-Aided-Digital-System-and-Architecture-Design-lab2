# pipe-combo — four-way DSE combination (lab2_1, 5-stage Alpha-subset pipeline)

## Result (xrun, unchanged testbench / memory / test programs / golden)

- Tests: **ALL TEST CASES PASSED (56/56)**
- Mean CPI (56 equally weighted cases): **2.824731775**
- Baseline `pipe-fwd` mean CPI: 3.160133088
- Delta: **-0.335401313 (-10.61% relative)**
- Total cycles: 509943 -> 396368 (instructions unchanged at 169659)
- Per-case vs baseline: 47 strictly faster, 9 equal, **0 slower/regressed**
- Run directory on node: `~/var_combo/build/sim/xrun/combo_20261216T131702Z_1af785dc/`
- Local results: `results/lab2_1/sim_pipe-combo/{summary.json,cases.csv}`
- Synthesis (Genus, 30 ns, GPDK045): Cell Area 148,249.758 um^2, 32,996 cells,
  worst slack +12.356 ns (MET), eligible=true. Local results: results/lab2_1/dse_pipe-combo/.
  Area is slightly below baseline (150,491.32 um^2): alusub removes area, earlyld/bid add
  only small registers and comparators.

## Features merged (all four kept; none dropped)

1. **pipe-alusub** (`ex_stage.v` replaced by `pipe-alusub/ex_stage.v`, ports
   identical): shared 65-bit add/sub/comparator, unified 64-bit right barrel
   shifter (SLL via bit reversal), shared bitwise unit. Functionally/cycle
   identical to baseline EX.
2. **pipe-bid** (`if_stage.v` + bid's ID-stage branch resolution in `pipeline.v`
   kept as the base): branch/jump outcome and target computed in ID with ID
   forwarding (`id_ex` -> `ex_mem` -> regfile); `id_redirect` flushes IF/ID and
   redirects PC (1-cycle taken penalty); EX redirect removed; branches still
   flow through EX/MEM/WB for commit and link writes.
3. **pipe-earlyld** (`mem_stage.v` from `pipe-earlyld`; EX early dmem issue ported
   into `pipeline.v`): LDQ/STQ in EX presents its dmem request combinationally on
   the shared bus when MEM is not requesting; bus arbitration, `imem_accept`,
   `imem_resp_gated`, `dmem_resp_gated` all use `dmem_eff_command`;
   `ex_mem_pre_issued_reg`/`ex_mem_pre_tag_reg` and
   `ex_iss_valid_reg`/`ex_iss_tag_reg` track acceptance; `mem_stage` skips
   re-requesting pre-issued ops, finishes pre-issued stores immediately, and
   waits on the carried tag for pre-issued loads. HALT/illegal guard
   (`retire_stop_in_mem`/`retire_stop_in_wb`) retained unchanged.
4. **pipe-nohaz** (hazard simplification in `pipeline.v`): general load-use
   interlock removed for non-branch consumers; they enter EX, freeze on
   `mem_stall_w`, and receive the load data via EX/MEM `mem_result_w` forwarding
   on the stall-release cycle.

## Hazard / redirect handling specific to the 4-way combination

- **Load -> branch in ID**: branch resolution is in ID and there is no EX
  redirect, so a branch cannot be allowed to leave ID while its source load is
  still in EX. `load_use_stall` is therefore kept **only** when
  `id_is_branch` (IF/ID holds a valid conditional/unconditional branch/jump)
  and its `id_uses_rs1`/`id_uses_rs2` source matches an `id_ex` load's
  destination (`id_ex_rd_mem_reg`, non-zero dest). This holds the branch in
  IF/ID, bubbles ID/EX, and suppresses `id_redirect` (as in pipe-bid). Once the
  load reaches EX/MEM the branch is frozen in ID by `mem_stall_w`; on the
  release cycle ID forwarding picks `mem_result_w` and the branch resolves.
  Branches consuming a load in MEM/WB or an ALU result in EX/MEM/EX use the
  existing bid forwarding with no extra stall.
- **Load -> non-branch consumer (nohaz)**: no stall; the consumer enters ID/EX
  alongside the load entering EX/MEM, is frozen in EX during `mem_stall_w`,
  and its ALU result / store data / address is computed from `mem_result_w` on
  the release cycle.
- **Combination-specific guard — EX early issue vs. nohaz-frozen dependent
  consumer**: with the stall removed, a younger LDQ/STQ consumer can be sitting
  in EX while its producer load is still waiting in EX/MEM. Issuing it early
  would sample `Dmem2proc_data` before the load returns (`x`/stale) for its
  address or store data. `ex_req` is therefore additionally gated by
  `ex_dep_on_ex_mem_load`: suppress early issue when EX holds a LDQ whose base
  (`Rb`) matches a valid `ex_mem` load destination, or an STQ whose data
  (`Ra`) or base (`Rb`) matches it. Such an op advances to EX/MEM with
  `pre_issued = 0` and issues normally from `mem_stage` in the same cycle the
  old earlyld load-use-stall scheme would have issued it from EX. This also
  avoids a false `ex_req_accept` from a mid-cycle `mem_stall_w` release while
  an I-cache request occupies the bus at the preceding negedge.
  Independent back-to-back memory ops still pre-issue from EX while held during
  an older load's MEM wait, preserving earlyld's main CPI gain.
- **Branch redirect vs. mem_stall / early issue**: `id_redirect` remains
  suppressed while `mem_stall_w` or `load_use_stall` is active, and has
  priority over `front_stall` in `if_stage` when active. In bid, wrong-path
  instructions after a taken branch exist only in IF, so they are flushed at
  the redirect posedge and never reach EX; no wrong-path dmem request can be
  generated. An older LDQ/STQ in EX may issue/pre-issue in the same cycle a
  branch redirects in ID, which is correct (the memory op is older and on the
  correct path).
- **HALT/illegal boundary**: early issue remains suppressed while an older
  valid HALT/illegal is in EX/MEM or WB, so speculative post-HALT stores are
  not issued early (objsort.s behavior preserved).
- **I-cache**: fill gating/line matching unchanged; `imem_accept` and response
  gating use `dmem_eff_command` as in pipe-earlyld.

## Files

- `pipeline.v`: bid base + earlyld early-issue/pre-issue logic + earlyld×nohaz
  dependent-memory early-issue guard + branch-only `load_use_stall`.
- `if_stage.v`: pipe-bid redirect/target port names (unchanged logic).
- `ex_stage.v`: pipe-alusub shared ALU/shifter/bitwise.
- `mem_stage.v`: pipe-earlyld pre-issued load/store handling.
- `id_stage.v`, `regfile.v`, `wb_stage.v`, `icache.v`, `cachemem.v`: baseline
  (byte-identical to `rtl_pipe-fwd`).

## Reproduction

Node scratch: `~/var_combo/` (same copied `run,dse,testbench,test_progs,tools`,
`sys_defs.vh`, `Makefile`, `run_tests.sh`, `golden_result` symlink; 9 RTL files
in `verilog/`). Command:
`python3 run/run_tests.py --simulator xrun --name combo`
(56/56 pass, summary in `build/sim/xrun/combo_20261216T131702Z_1af785dc/`).
