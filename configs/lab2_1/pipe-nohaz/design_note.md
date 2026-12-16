# pipe-nohaz — load-use interlock removed

Parent design: `pipe-fwd` (5-stage Alpha-subset pipeline with EX/MEM forwarding,
baseline 56/56 pass, mean CPI 3.160133088038037).

## What changed
Single-file edit in `pipeline.v` (all other 8 RTL files byte-identical to baseline):

- Replaced the `load_use_stall` hazard-detect expression with
  `assign load_use_stall = 1'b0;` (line 340).
- Everything else is literally unchanged: `front_stall = mem_stall_w || load_use_stall`
  now reduces to `mem_stall_w`; the `if_id` / `id_ex` hold/bubble branches keyed on
  `load_use_stall` are dead code and never fire. Forwarding muxes (`mem_result_w`,
  `mem_wb_result_reg`, `wb_hold`), `mem_stall_w` freeze of IF/ID + ID/EX + EX/MEM,
  redirect mask `!mem_stall_w`, and WB bubble insertion on `mem_stall_w` are untouched.

## Why it is functionally safe
When a load enters MEM, `mem_stall_w` freezes IF/ID, ID/EX (the consumer) and EX/MEM
for the memory wait. At the release cycle the load data is combinationally available on
`mem_result_w`; the frozen EX instruction reads it through the existing EX/MEM
forwarding path and its ALU result / branch decision / store data is captured at the
release posedge. A consumer still in ID at release enters EX the next cycle when the
load is in MEM/WB and is covered by `mem_wb_result_reg` forwarding. The 1-cycle
load-use bubble added no correctness value, only a wasted cycle per load-consumer pair.

## Results (xrun, all 56 cases)
- Tests: `ALL TEST CASES PASSED (56/56)` — no new hazard corner case observed
  (load-dependent branches, load-to-store data, and load-use in loops all pass).
- Mean CPI: **3.0973296658432132** vs baseline 3.160133088038037
  (delta -0.062803422, -1.99%).
- 19 of 56 cases save cycles (e.g., objsort.s 73493 -> 67286, bubble_test.s
  60042 -> 53866, merge_sort.s 95492 -> 89920); total 31338 cycles saved across the suite.
  No case fails or regresses.

## Reproduction
Node scratch: `/home/s2400012891/var_nohaz/` (run dir
`build/sim/xrun/nohaz_20261216T125121Z_f26fe854/`). Local results:
`results/lab2_1/sim_pipe-nohaz/summary.json` and `cases.csv`.
