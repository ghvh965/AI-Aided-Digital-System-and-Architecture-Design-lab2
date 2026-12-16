# pipe-alusub — EX-stage ALU area optimization (lab2_1)

## Scope
Variant of the baseline `pipe-fwd` design (`results/lab2_1/rtl_pipe-fwd/`, 9 files).
Only `ex_stage.v` is modified; all other 8 files are bit-identical to the baseline
snapshot. Ports, branch target logic, link-instruction handling and the
combinational MULQ (`op_a * op_b`) are unchanged, so pipeline timing/cycle
behavior is untouched.

## Hardware sharing implemented in ex_stage.v

Baseline had independent hardware for every ALU op in one `case`: separate
add, subtract, five comparators, six bitwise ops, and three shifters
(`>>`, `<<`, `>>>`), plus the multiplier.

Optimized version:

1. **Single shared 65-bit adder/subtractor/comparator**
   - One 65-bit adder: `addsub = {1'b0,a} + {1'b0, sub_sel ? ~op_b : op_b} + sub_sel`.
   - `sub_sel = 1` for `SUBQ` and all `CMP*` ops; `0` for `ADDQ`.
   - `sum = addsub[63:0]` is ADDQ/SUBQ result and the comparison difference.
   - `cout = addsub[64]` is the borrow-free carry of `a - b`: `cout == (a >= b)` unsigned.
   - Derived flags (single shared comparator network instead of 5 comparators):
     - `eq = (sum == 0)`
     - unsigned lt = `~cout`; unsigned le = `~cout | eq`
     - signed lt = `(a[63] != b[63]) ? a[63] : sum[63]` (overflow-free);
       signed le = `signed_lt | eq`
   - `CMP*` results are `{63'b0, flag}` exactly like baseline.

2. **Unified 64-bit right log-barrel shifter**
   - One 6-stage 64-bit right shifter (shift by 1,2,4,8,16,32), each stage a
     2:1 mux per bit, with a single `fill` bit (sign of op_a for `SRA`, 0 otherwise)
     inserted in the upper bits of each selected stage.
   - `SRL` = plain logical right shift.
   - `SRA` = same shifter with `fill = op_a[63]` (each stage fills with sign).
   - `SLL` = bit-reverse `op_a`, shift right logically with the same barrel,
     bit-reverse the output. Eliminates the separate left shifter and the
     separate arithmetic shifter.

3. **Shared bitwise unit**
   - One conditional B-inversion (`b_eff = op_b ^ {64{inv_b}}`, `inv_b` for
     `BIC`/`ORNOT`) feeds common AND/OR/XOR gates:
     - `AND`/`BIC` share `op_a & b_eff`
     - `BIS`/`ORNOT` share `op_a | b_eff`
     - `XOR`/`EQV` share `(op_a ^ b_eff) ^ {64{inv_out}}` (`inv_out` for `EQV` = XNOR)

4. **MULQ** kept as baseline combinational `op_a * op_b`, selected only for
   `ALU_MULQ` (keeps DSE experiment isolated to ALU sharing and preserves CPI).

## Verification
- Simulator: xrun on node (`~/var_alusub/`, 56-test suite)
- Result: **56/56 PASS**, mean CPI = **3.160133088** (bit-identical per-case
  cycles/instructions to baseline `sim_pipe-fwd`, CPI identical)
- Results saved at `results/lab2_1/sim_pipe-alusub/{summary.json,cases.csv}`.

## Synthesis result (Genus, 30 ns, GPDK045: Cell Area 147,743.906 um^2, 32,774 cells, worst slack +19.194 ns, MET, eligible=true; results/lab2_1/dse_pipe-alusub/)
- Removes 4 of 5 dedicated comparators (~64-bit each), one dedicated subtractor
  mux, two of three barrel shifters (left + arithmetic), and duplicated bitwise
  gates; adds a small control/mux network and 65-bit adder width (+1 bit).
- Expected net reduction is dominated by the two eliminated 64-bit barrel
  shifters and duplicate comparators; multiplier unchanged. Timing has ample
  margin (30 ns target vs ~19 ns baseline slack).
