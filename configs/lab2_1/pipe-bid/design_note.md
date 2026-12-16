# pipe-bid — branch/jump resolution in ID

Variant of the lab2_1 Alpha-subset 5-stage pipeline (`pipe-fwd` baseline) that moves
branch/jump outcome and target computation from EX to the ID stage, reducing the
taken-branch penalty from 2 bubbles to 1.

## RTL changes

- `pipeline.v`
  - Computes branch condition (`id_cond_true`) in ID from `if_id_IR_reg[31:26]` and the
    branch source (`Ra`) for BLBC/BEQ/BLT/BLE/BLBS/BNE/BGE/BGT.
  - `id_taken = id_uncond_branch || (id_cond_branch && id_cond_true)`.
  - `id_target_pc = (opcode == JSR_GRP) ? id_rb_forwarded : if_id_NPC + sext(disp21)<<2`.
  - ID-stage operand forwarding for branch sources:
    `id_ex` (ALU/link result `ex_alu_result_w`) > `ex_mem` (`mem_result_w`) >
    regfile read (which already forwards the WB write). Zero register is never
    forwarded (`dest != 31`).
  - `id_redirect` asserts in the branch's ID cycle when taken, valid, and neither
    `load_use_stall` nor `mem_stall_w` is active. It drives `if_stage` PC redirect and
    flushes IF/ID to a bubble. The branch itself advances normally into ID/EX, flows
    EX->MEM->WB and commits (link forms BR/BSR/JSR still write `PC+4` from EX's
    `id_ex_NPC` result).
  - EX-stage redirect is removed: only the IF/ID flush uses `id_redirect`; the ID/EX
    bubble is inserted only for `load_use_stall`, so the branch is not squashed.
- `if_stage.v`: redirect/target ports renamed `branch_redirect`/`branch_target_pc`
  (functionality unchanged, same PC priority over `front_stall`/`Imem_valid`).
- `id_stage.v`, `ex_stage.v`, `mem_stage.v`, `wb_stage.v`, `regfile.v`, `icache.v`,
  `cachemem.v`: unchanged from baseline.

## Hazard handling

- Branch source produced by an ALU/link instruction in EX: forwarded combinationally
  from `ex_alu_result_w` in the same ID cycle (no stall).
- Branch source produced by an instruction in MEM: forwarded from `mem_result_w`
  (including load data on the cycle it becomes ready; while the load is pending,
  `mem_stall_w` freezes IF/ID, ID/EX, EX/MEM and suppresses `id_redirect`).
- Branch source produced in WB: regfile internal write-through forwarding supplies it
  in the ID read (`wb_reg_wr_en`), so no stall.
- Branch source produced by a load in EX: cannot be forwarded, so the existing
  `load_use_stall` holds the branch in IF/ID and PC while bubbling ID/EX; the branch
  resolves once the load result is available in MEM/WB.
- BR/BSR/JSR group have no Ra source dependency (JSR uses Rb) and redirect
  immediately; JSR target uses the same forwarding network on Rb.
- Wrong-path instruction in IF is discarded by the IF/ID flush and PC redirect; no
  extra pipeline flush is needed since the branch is only one stage ahead of IF.
- `mem_stall_w` freezes the pipeline and suppresses ID redirect; the branch resolves
  on the stall-release cycle when its operands are ready.

## Results (xrun, 56 unchanged test cases)

- Pass: 56/56 (`ALL TEST CASES PASSED (56/56)`)
- Mean CPI: 3.056454164 (baseline 3.160133088)
- Delta: -0.103678924 CPI (-3.28% relative), no individual test regressed; total
  cycles 509943 -> 489607 (instructions unchanged at 169659).
