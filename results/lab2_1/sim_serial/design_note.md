# lab2_1 serial (non-pipelined multi-cycle) variant

## Architecture
- Single active instruction, FSMs in `pipeline.v`: `S_IF -> S_EX -> [S_MEM] -> S_WB -> S_IF`.
  - `S_IF`: drive `pc_reg` to `icache`; wait for `icache_valid`; latch `ir_reg` and `npc_reg = pc + 4`; PC holds on I-cache misses.
  - `S_EX`: decode via `id_stage` (which contains the original `regfile`), execute/branch/link via `ex_stage`. ALU/branch/JSR ops latch result, destination and `next_pc_reg`, then go to `S_WB`. LDQ/STQ latch effective address (`ex_alu_result`), store data (`Ra`), and go to `S_MEM`.
  - `S_MEM`: drives the original `mem_stage` until `mem_stall_w` deasserts, then latches `mem_result_out` and goes to `S_WB`.
  - `S_WB`: drives the `regfile` write port and the commit record (`completed_insts=1`, `commit_NPC=npc_reg`) in the same cycle; updates `pc_reg <= next_pc_reg` and returns to `S_IF`.
  - `S_HALT` / `S_ILL`: terminal states. `call_pal 0x555` reports one committed instruction and `HALTED_ON_HALT` in the same cycle; illegal instructions report `completed_insts=0` and `HALTED_ON_ILLEGAL`.
- External memory/cache wiring is unchanged from the baseline: original `icache.v`, `cachemem.v`, `regfile.v`; same shared-bus arbitration (dmem priority, gated imem response) and I-cache fill tracking (`imem_fill_pending/tag/line` + `cachemem_wr_en`).
- Only `pipeline.v` was rewritten; `id_stage.v`, `ex_stage.v`, `mem_stage.v`, `regfile.v`, `icache.v`, `cachemem.v` are baseline originals, and `if_stage.v` / `wb_stage.v` remain present but uninstantiated.

## Why area is smaller
- Removes the four-deep pipeline registers (IF/ID, ID/EX, EX/MEM, MEM/WB including all 64-bit operands/results and store data) and the forwarding/select mux network (`ex_ra_fwd`, `ex_rb_fwd`, `wb_hold`).
- Replaces them with a single set of instruction-state registers (`pc`, `IR`, `NPC`, `next_pc`, `result`, `mem_addr`, `store_data`, destination/control) and a small 3-bit FSM state register.
- Datapath blocks (regfile, I-cache/cachemem, ALU, mem FSM) are unchanged.

## Why CPI is larger
- No overlap between fetch, execute and writeback: each instruction spends at least 3 cycles (IF, EX, WB) even on an I-cache hit; LDQ/STQ add the memory request/response cycles plus WB (store ~4 cycles, load ~9+ cycles).
- I-cache misses and memory latency are fully exposed because nothing else executes during the stall.
- Measured on the full 56-case suite: `ALL TEST CASES PASSED (56/56)`, mean CPI = **4.996969954** (vs. 3.160133 for the 5-stage baseline).

## Run artifacts
- Node run directory: `/home/s2400012891/var_serial/build/sim/xrun/serial_20261216T125041Z_9122836b`
- Local results: `results/lab2_1/sim_serial/summary.json`, `cases.csv`
