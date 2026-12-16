# pipe-earlyld — early data-memory issue from EX stage (lab2_1, 5-stage Alpha subset)

## Result

- Full suite: **ALL TEST CASES PASSED (56/56)** (xrun, `run/run_tests.py`, unchanged testbench/memory/golden)
- Mean CPI (56-case equal weight): **2.966699148**
- Baseline `pipe-fwd` mean CPI: 3.160133088
- Delta: **-0.193433940 (-6.12%)**
- 30/56 cases strictly faster; 9 cases are 1 cycle slower (cycle-phase/halt-boundary effects), none fail.
- Files changed vs `rtl_pipe-fwd`: `pipeline.v`, `mem_stage.v`. The other 7 RTL files are byte-identical.

## Baseline load timing (for reference)

A LDQ enters EX/MEM at posedge of cycle T0. `mem_stage` presents the request
during T0 (`S_IDLE`), memory accepts at the negedge inside T0, data returns at
the negedge inside T4, and the pipeline releases at posedge T5: a load occupies
MEM for 5 cycles. A store is accepted at the negedge of its MEM cycle and
completes at the following posedge (1 cycle).

## What changed

### 1. EX-stage bus request (`pipeline.v`)

While a decoded LDQ/STQ is in EX (`id_ex_valid_reg && (id_ex_rd_mem_reg || id_ex_wr_mem_reg)`),
its data-memory request is presented combinationally during the EX cycle:

- command: `BUS_LOAD` for LDQ, `BUS_STORE` for STQ
- address: `{ex_alu_result_w[63:3], 3'b000}` (the existing EX ALU result, already
  forwarding-resolved; same low-bit alignment as `mem_stage`)
- store data: `ex_ra_fwd` (forwarded store data, same value captured into
  `ex_mem_store_data_reg`)

The EX request is muxed onto the shared bus with `mem_stage` having priority:

```
dmem_eff_command = mem_stage_issuing ? dmem_command : ex_req ? ex_req_cmd : BUS_NONE
proc2mem_command = dmem_eff_command != NONE ? dmem_eff_command : imem_command
```

`imem_resp_gated`, `dmem_resp_gated` and `imem_accept`/I-cache fill tracking all
use `dmem_eff_command`, so an EX data request wins over I-cache exactly like a
normal MEM data request and the I-cache never mistakes the data response for its
own fill.

`ex_req` conditions:
- `mem_stage_issuing == 0` (MEM stage is not currently presenting its own request)
- `!ex_iss_valid_reg` (this EX instruction has not already been accepted)
- `!retire_stop_in_mem && !retire_stop_in_wb` (an older valid HALT/illegal is in
  EX/MEM or WB; instructions behind it are never executed in order)
- `!reset`

### 2. Acceptance capture and request-while-stalled tracking (`pipeline.v`)

`ex_req_accept = ex_req && (mem2proc_response != 0)` — the memory's response at
the posedge reflects the request sampled at that cycle's negedge.

- `ex_iss_valid_reg` / `ex_iss_tag_reg`: if the EX instruction is held in EX by
  `mem_stall_w` (older memory op still waiting in MEM), an accepted EX request
  is recorded here once and not re-issued while held.
- `ex_mem_pre_issued_reg` / `ex_mem_pre_tag_reg`: carried with EX/MEM. On the
  EX→EX/MEM posedge they capture `ex_iss_valid_reg || ex_req_accept` and the
  corresponding tag (`ex_iss_tag_reg` or `mem2proc_response`). Both are reset to 0.
- If the memory returns response 0 (could not accept), the instruction advances
  with `pre_issued = 0` and `mem_stage` falls back to the original issue path.

### 3. `mem_stage.v`

- New inputs `ex_mem_pre_issued`, `ex_mem_pre_tag`.
- `req` (the only source of `proc2Dmem_command` from MEM) is gated by
  `!ex_mem_pre_issued`, so an early-issued operation is never presented again.
- A pre-issued store is considered done immediately in MEM (it was written by
  the memory at its acceptance negedge): `mem_stall_out = 0`, 1-cycle MEM pass.
- A pre-issued load starts waiting directly on `ex_mem_pre_tag` (via `pre_wait`
  in the first MEM cycle, then `S_WAIT/tag`), skipping the `S_IDLE` request
  cycle. Data-return check compares `Dmem2proc_tag` against the carried tag
  (also handles data returning during the first MEM cycle).
- Non-pre-issued ops (fallback) behave exactly like the baseline FSM.

## Behavior / timing summary

- Normal load: request accepted at the negedge of its EX cycle, enters EX/MEM
  one cycle later, data returns at the negedge of its 4th MEM cycle, releases at
  the next posedge → **4 MEM cycles instead of 5** (~1 cycle saved per load).
- A LDQ/STQ that is held in EX behind an older waiting memory op issues its
  request as soon as it is in EX and the bus is free (i.e., once, while the
  older op's MEM stage is not requesting). Because the memory model supports 15
  tags and returns responses in ascending tag order (acceptance order), the
  younger request returns no earlier than one cycle after the older one, and its
  data is consumed in its first MEM cycle when timing lines up → the second of
  back-to-back memory ops often occupies MEM for only 1 cycle. This is the main
  source of the CPI reduction beyond 1 cycle per load.
- Store: issued from EX (one cycle earlier on the bus); still completes in 1 MEM
  cycle, so no direct cycle change, but it overlaps with the following instruction.
- Request acceptance remains in program order (an older EX/MEM op that has not
  been accepted blocks the MEM stage from issuing and blocks the EX request via
  `mem_stage_issuing`), so load/store memory ordering is preserved: loads snapshot
  data at their acceptance negedge, older acceptances happen first.

## Corner cases handled / caveats

- **Frozen EX re-issue**: while `mem_stall_w` holds the same instruction in EX,
  `ex_iss_valid_reg` prevents repeat requests after the first acceptance; if the
  response was 0 the request is retried until accepted.
- **MEM fallback**: if the EX request was not accepted (`mem2proc_response == 0`)
  or was blocked by `mem_stage_issuing`, `ex_mem_pre_issued` is 0 and the
  original `mem_stage` S_IDLE request path is used unchanged.
- **I-cache arbitration**: EX dmem request has the same priority as MEM dmem
  request over imem; I-cache response gating and fill-pending acceptance use
  `dmem_eff_command`. Fill-tag/line gating is unchanged.
- **Forwarding**: EX request uses `ex_alu_result_w` and `ex_ra_fwd`, identical to
  what is latched into EX/MEM, so early-issued address/data equal MEM-stage
  values. Load-use stalls flush the consumer in ID as before; stores/loads held
  in EX during a stall are independent of the older load's result.
- **HALT/illegal boundary** (found by `objsort.s`): instructions after a HALT
  are fetched speculatively; in baseline a store two instructions after HALT
  never reaches MEM before the testbench stops when HALT is in WB. Issuing it
  from EX would write memory before the monitor dumps memory. Early issue is
  therefore suppressed whenever an older valid HALT/illegal is in EX/MEM or WB;
  the instruction immediately after HALT still reaches MEM in the HALT-WB cycle
  with `pre_issued = 0`, matching baseline behavior.
- **Address/data validity**: address low 3 bits are forced to 0 (same as
  baseline) and address range is assumed valid for architectural LDQ/STQ, as in
  baseline. `ex_req` is gated by `!reset`.
- **Memory model assumption**: out-of-order/overlapped EX pre-issue relies on the
  provided memory's tag allocation/return order (ascending tag index implies
  older request returned no later than a younger one, so a pre-issued younger
  load's data cannot be returned before it reaches EX/MEM and be lost). This holds
  for the fixed lab memory model (`NUM_MEM_TAGS = 15`, fixed 4-cycle latency).
- **Verify**: full 56/56 pass with unchanged testbench, `mem.v`, `sys_defs.vh`
  and golden traces (writeback and final memory match). Synthesis (Genus, 30 ns, GPDK045): Cell Area 150,775.779 um^2, 34,406 cells, worst slack +18.039 ns (MET), eligible=true (results/lab2_1/dse_pipe-earlyld/).

## Reproduction

Node scratch: `~/var_earlyld` (copies of `run,dse,testbench,test_progs,tools`,
`sys_defs.vh`, `Makefile`, `run_tests.sh`, `golden_result` symlink; 9 RTL files in
`verilog/`). Final run summary:
`~/var_earlyld/build/sim/xrun/earlyld_20261216T130035Z_b6f44874/` (summary.json,
cases.csv copied to `results/lab2_1/sim_pipe-earlyld/`).
