# Lab 2-2 `conv_accel` Variant Lint / Synthesis-Risk Review

- Review date: 2026-12-16
- Workspace root: `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- Scope: static lint / synthesis-risk review of the 9 lab2_2 RTL variants under
  `configs/lab2_2/<variant>/conv_accel.v`, checked against
  `lab2/lab2_2/README.md` (§1, §2, §3), `lab2/lab2_2/DSE_AREA.md`, and
  `lab2/lab2_2/src/conv_accel_tb.sv`.
- Method: manual code review plus read-only inline Python scans (parameter extraction,
  comment-stripped sequential/comb assignment scans, tap-block and output-group coverage
  checks, geometry checks). No `git`, no HDL simulator/synthesiser run, no file edits other
  than this report. Existing `results/lab2_2/sim_*/sim.log` and `dse_*/summary.json` were
  inspected only as corroboration; the review is independent of
  `results/lab2_2/audit_report.md` (and `audit_variants.md` was absent at review time).
- Paths in citations are relative to the workspace root unless absolute.

## 0. Variants and Review Coverage

| Variant | `conv_accel.v` | Lines | SHA-256 (first 16) | Existing xrun sim log | Existing DSE synthesis |
| --- | --- | ---: | --- | --- | --- |
| P_OC1 | `configs/lab2_2/P_OC1/conv_accel.v` | 217 | `760e008effed8e5d` | `results/lab2_2/sim_P_OC1/sim.log`: 10/10 PASS | `dse_P_OC1`: status ok, 14198.258 um2, slack +2.467 ns, MET |
| P_OC2 | `configs/lab2_2/P_OC2/conv_accel.v` | 217 | `9fe39e5a0c7966de` | `sim_P_OC2/sim.log`: 10/10 PASS | `dse_P_OC2`: status ok, 16009.644 um2, slack +2.441 ns, MET |
| P_OC3 | `configs/lab2_2/P_OC3/conv_accel.v` | 217 | `90cad8622098e7e4` | `sim_P_OC3/sim.log`: 10/10 PASS | `dse_P_OC3`: status ok, 18146.982 um2, slack +2.273 ns, MET |
| P_OC2_TK2 | `configs/lab2_2/P_OC2_TK2/conv_accel.v` | 234 | `1fd158ba35ae8734` | `sim_P_OC2_TK2/sim.log`: 10/10 PASS | not present at review time |
| P_OC3_TK2 | `configs/lab2_2/P_OC3_TK2/conv_accel.v` | 234 | `a2bc4e0f899ab1f9` | `sim_P_OC3_TK2/sim.log`: 10/10 PASS | not present at review time |
| P_OC3_TK3 | `configs/lab2_2/P_OC3_TK3/conv_accel.v` | 234 | `2704d799c59cc911` | `sim_P_OC3_TK3/sim.log`: 10/10 PASS | not present at review time |
| P_OC3_TK5 | `configs/lab2_2/P_OC3_TK5/conv_accel.v` | 234 | `8a9aff69ea66c5ad` | `sim_P_OC3_TK5/sim.log`: 10/10 PASS | not present at review time |
| P_OC3_TK9 | `configs/lab2_2/P_OC3_TK9/conv_accel.v` | 234 | `8752bcb80221a212` | `sim_P_OC3_TK9/sim.log`: 10/10 PASS | not present at review time |
| P_OC3_TK2_OVL | `configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v` | 307 | `c61518fcd718572e` | `sim_P_OC3_TK2_OVL/sim.log`: 10/10 PASS | not present at review time (only `frame_cycles.txt`) |

All 9 requested variants were present; none were pending. `P_OC3_TK2_OVL` has 307 lines
(`P_OC1/2/3` = 217, all TK variants = 234), all files newline-terminated.

---

## 1. Parameter Consistency and Generic Parameterisation

### 1.1 Extracted parameter defaults

Inline Python extraction of all `parameter integer` declarations:

| Variant | Functional params (defaults) | Architecture params | Defined at |
| --- | --- | --- | --- |
| P_OC1 | IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1 | P_OC=1 | `P_OC1/conv_accel.v:11-19` |
| P_OC2 | same | P_OC=2 | `P_OC2/conv_accel.v:11-19` |
| P_OC3 | same | P_OC=3 | `P_OC3/conv_accel.v:11-19` |
| P_OC2_TK2 | same | P_OC=2, P_K=2 | `P_OC2_TK2/conv_accel.v:15-24` |
| P_OC3_TK2 | same | P_OC=3, P_K=2 | `P_OC3_TK2/conv_accel.v:15-24` |
| P_OC3_TK3 | same | P_OC=3, P_K=3 | `P_OC3_TK3/conv_accel.v:15-24` |
| P_OC3_TK5 | same | P_OC=3, P_K=5 | `P_OC3_TK5/conv_accel.v:15-24` |
| P_OC3_TK9 | same | P_OC=3, P_K=9 | `P_OC3_TK9/conv_accel.v:15-24` |
| P_OC3_TK2_OVL | same | P_OC=3, P_K=2 | `P_OC3_TK2_OVL/conv_accel.v:22-31` |

### 1.2 Diff verification

- `diff -u P_OC1 P_OC2` and `diff -u P_OC1 P_OC3`: exactly one changed line each, the
  `P_OC` integer at `conv_accel.v:19`. No logic, width, or comment differences. Verified.
- `diff -u P_OC2_TK2 P_OC3_TK2`: only the `P_OC` integer (`:23`) and the comment on `:10`
  (TK2/TK3/TK5 comment text only).
- `diff -u P_OC3_TK2 P_OC3_TK3|TK5|TK9`: only the `P_K` integer (`:24`) plus the `:10`
  comment on TK3/TK5; TK9 has the same logic but a stale comment (see F-11). All TK variants
  therefore contain identical structural logic apart from `P_K` defaults.
- `P_OC3_TK2_OVL` is a structural extension of the TK variant: same combinational tap/OC
  datapath, replaced 3-state FSM with two concurrent engines and two accumulator banks
  (`accA`, `accB`, `full[1:0]`, `calc_*`, `emit_*`, `bank_last0/1`). Confirmed by full diff.

### 1.3 Loop bounds, masking, and guard genericness

- **Baseline P_OC1/2/3** (`configs/lab2_2/P_OC1/conv_accel.v` and identical line numbering in
  P_OC2/P_OC3):
  - Arrays/loops sized by `P_OC`: `acc [0:P_OC-1]` (`:56`), `w_val [0:P_OC-1]` (`:61`),
    `prod_c [0:P_OC-1]` (`:62`); loops `pc = 0; pc < P_OC` (`:79`, `:93`, `:116`, `:132`,
    `:147`, `:173`); reset/start/clear loops use `ps < P_OC`.
  - Active-channel masking: `oc_i = oc_base + pc` with weight guard `oc_i < OUT_C`
    (`:80-84`), `active_c = min(P_OC, OUT_C - oc_base)` (`:88-90`), emission end test
    `emit_p == active_c - 1` (`:171`), last-group test `oc_base + P_OC >= OUT_C` (`:179`).
  - No hard-coded `OUT_C`, `K_H`, `K_W`, `IN_C`, `P_OC`, or geometry constants; all addresses
    derive from `IN_H/IN_W/IN_C/K_H/K_W/OUT_C/STRIDE/PAD` (`:67-85`).
- **TK variants** (same line numbering for all five `P_OC*_TK*` files; citations are to
  `configs/lab2_2/P_OC3_TK2/conv_accel.v`):
  - Arrays sized by `P_OC`/`P_K`: `acc [0:P_OC-1]` (`:63`), `x_val [0:P_K-1]` (`:67`),
    `w_val`/`prod_c [0:P_K*P_OC-1]` (`:68-69`), `sum_c [0:P_OC-1]` (`:70`); nested loops
    `j < P_K` and `p < P_OC` (`:76`, `:79`, `:96`, `:118`).
  - Tap flattening `tj = tbase + j`, `kyj = tj / K_W`, `kxj = tj % K_W` (`:80-82`), with
    tail-tap guards `tj < NTAPS` in both the input bounds condition (`:86`) and the weight
    condition (`:98`). Taps beyond `NTAPS` read `x_val=0`, `w_val=0`, accumulate 0.
  - `tbase` advances in blocks of `P_K` (`:175-181`, `:195`, `:296` equivalent in OVL) and
    terminates on `tbase + P_K >= NTAPS`, so partial last blocks are handled for any
    `P_K >= 1`, including `P_K > NTAPS`.
  - OC masking identical in structure to baseline: `active_c` (`:113-115`), weight guard
    `tj < NTAPS && oc_i < OUT_C` (`:98`), emission end `:189`, last-group `:196`.
- **OVL variant** (`configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v`):
  - Same tap/OC combinational logic and guards (`:98-137`).
  - Group count `NB_OC = (OUT_C + P_OC - 1)/P_OC`, `NGROUPS = OUT_H*OUT_W*NB_OC`
    (`:55-56`); `calc_left`/`emit_left` initialised to `NGROUPS` (`:184`, `:188`), decremented
    once per completed/emitted group (`:268`, `:222`).
  - Group coordinate advance mirrors baseline/TK order `[oy][ox][oc_base]` (`:273-284`) and
    per-group last-beat index is latched per bank from `active_c - 1` (`:264-267`).
- Python scan verification (no files written):
  - Tap block decomposition covers `tj = 0..NTAPS-1` exactly once for every TB kernel shape
    (1x2, 2x2, 2x3, 3x3) and every `P_K` in {2, 3, 5, 9}.
  - `NB_OC` group decomposition covers `OUT_C = 1, 2, 3` exactly with `active_c` sums equal
    to `OUT_C` for `P_OC` in {2, 3}.
  - Geometry formulas reproduce TB OUT_H/OUT_W: C01 2x2 (4 outputs), C02 1x1 (2 outputs),
    C03/C06-C10 5x6 (90 outputs), C04 3x3 (18 outputs), C05 2x3 (12 outputs).

### 1.4 Testbench configuration coverage

TB configurations exercised by the public suite: K = 1x2, 2x2, 2x3, 3x3; IN_C = 1, 2, 3, 8;
OUT_C = 1, 2, 3; STRIDE = 1, 2; PAD = 0, 1. Each variant's default parameter set was run
against all ten cases in `results/lab2_2/sim_<variant>/sim.log` (xrun, all 10 `[PASS]` and
`ALL TEST CASES PASSED (10/10)` for all 9 variants). Static trace of the generic logic above
matches those results and extends to parameter combinations not simulated:
- P_OC > OUT_C masking is exercised by C01 (OUT_C=1, P_OC=2/3), C02/C04/C05 (OUT_C=2, P_OC=3).
- Non-divisible OUT_C group wrap (P_OC=2, OUT_C=3) is exercised by P_OC2 and P_OC2_TK2 on
  C03/C06-C10.
- `P_K > NTAPS` tail masking is exercised by P_OC3_TK3/TK5/TK9 on C01 (NTAPS=2) and C02
  (NTAPS=4); `P_K=5` partial last block is exercised on C04 (NTAPS=6).
- Coverage note: OVL's default `P_OC=3` means `NB_OC=1` for all TB cases (OUT_C <= 3), so OVL
  multi-OC-group (`NB_OC>=2`) behaviour, and OVL with `P_K != 2`, are statically reviewed as
  correct but were not simulated. The two-bank ping-pong overlap itself is exercised by the
  30-group C03/C06/C07/C09/C10 frames under backpressure and pass.
- Parameter-bound finding F-01: P_OC/P_K are assumed >= 1 but not enforced; see finding
  register.

---

## 2. Latches, Inferred Memory, and Multiple Drivers

### 2.1 Combinational `always @(*)` assignment coverage

- **Baseline** (`P_OC1/2/3/conv_accel.v:66-96`):
  - `xy_i`, `xw_i` assigned unconditionally (`:67-68`); `xpos_c` in both `if/else` branches
    (`:70`, `:72`); `x_val_c` in both branches (`:75`, `:77`).
  - `oc_i`, `w_val[pc]`, `prod_c[pc]` assigned every iteration of `for (pc=0; pc<P_OC; pc++)`
    (`:79-86`); loop executes at least once for `P_OC >= 1`.
  - `active_c` assigned then optionally clamped (`:88-90`); `out_data_c` default `acc[0]`
    (`:92`) plus optional override loop `pc=1..P_OC-1` (`:93-95`); always assigned for
    `P_OC >= 1` (loop skipped when `P_OC=1`).
- **TK variants** (`P_OC3_TK2/conv_accel.v:75-121`; identical line numbers in all TK files):
  - `sum_c[p]` zero-initialised for all `p < P_OC` (`:76-77`), then updated (`:109`).
  - `tj`, `kyj`, `kxj`, `xy_i`, `xw_i`, `xpos_c`, `x_val[j]` assigned for every
    `j = 0..P_K-1` (`:79-94`); `oc_i`, `wpos_c`, `w_val[j*P_OC+p]`, `prod_c[...]` assigned for
    every `(j,p)` (`:96-110`); loops execute at least once for `P_K >= 1`, `P_OC >= 1`.
  - `active_c` (`:113-115`) and `out_data_c` (`:117-120`) unconditionally assigned.
- **OVL** (`P_OC3_TK2_OVL/conv_accel.v:97-143`): identical coverage to TK (`:98-137`, `:139-142`);
  additionally `out_data_c` muxes `emit_bank ? accB : accA`, both arrays indexed only by
  `0`/`p < P_OC` as emitted.
- Caveat: for the illegal `P_OC = 0` (baseline/TK/OVL) or `P_K = 0` (TK/OVL), some loop
  bodies never execute and the combinational regs above would be unassigned (latch risk);
  `P_OC=0` also makes `acc[0]` out of range and `NB_OC` divide by zero in OVL (`:55`).
  This is finding F-01 (Low, implicit contract; all delivered configurations use >= 1).
- Verified no latch cells in the available synthesis reports: grep for latch/DLH/DLL cell
  names in `results/lab2_2/dse_P_OC1/gates.rpt`, `dse_P_OC2/gates.rpt`, `dse_P_OC3/gates.rpt`
  returned none.

### 2.2 Sequential block style and inferred storage

- Python scan (comments stripped, sequential block delimited by outer `begin`/`end`) found
  **zero blocking assignments** in the `always @(posedge clk)` block and **zero nonblocking
  assignments** in the combinational region for all 9 files. Loop-header increments such as
  `for (ps = 0; ...; ps = ps + 1)` are the only `=` tokens in sequential blocks.
- Storage `xmem`/`wmem` are unpacked reg arrays written only inside the clocked load path
  (baseline `:135-142`; TK `:158-166`; OVL `:200-208`), never assigned in the combinational
  block, and intentionally not reset (baseline `:104-117`, TK `:129-141`, OVL `:154-176`).
  No reset-only or combinational writers exist, so no multi-driver conflict.
- Accumulator arrays: baseline `acc[]` written only in the single clocked block
  (reset/start/CALC/group finish); TK `acc[]` same; OVL `accA[]`/`accB[]` written only in the
  single clocked block (reset/start/CALC). No multiple drivers.
- Combinational regs and integer loop indices are written only in the combinational block;
  `pc` (baseline comb) / `ps` (sequential) and `j,p` (TK/OVL comb) / `ps` (sequential) are
  distinct variables, so loop-index sharing does not create cross-always races.
- Sequential same-reg multiple NBAs exist and are deterministic last-assignment-wins:
  - Baseline/TK `S_IDLE`: `busy_r <= 1'b0` then `if (start) busy_r <= 1'b1`
    (P_OC1 `:122`, `:124`; TK `:145`, `:148`).
  - OVL: `done_r <= 1'b0` (`:211`) then final handshake `done_r <= 1'b1` (`:226`); also
    `done_r <= 1'b0` before `if (start)` in idle (`:178`).
  - OVL `full[1:0]`: `full[emit_bank] <= 1'b0` (`:218`) and `full[calc_bank] <= 1'b1`
    (`:263`) in the same clocked block; both can be active in the same cycle on different
    banks by construction (proof in §4.3). This is legal but lint-tool-visible; see F-07.
  All are within one always block, not multiple drivers; synthesis implements the intended
  last-wins priority (and the OVL cases are provably non-overlapping per bit or intentionally
  ordered).

---

## 3. Signedness, Width, and Index Bounds

### 3.1 Products and accumulation widths

- Storage and operand declarations: `reg signed [7:0] xmem/wmem` (baseline `:48-49`,
  TK `:54-55`, OVL `:59-60`), `reg signed [7:0] x_val_c` / `x_val[]`, `w_val[]`
  (baseline `:60-61`, TK `:67-68`, OVL `:88-89`).
- Products: `prod_c[...] = x_val * w_val` with LHS `reg signed [15:0]`
  (baseline `:62`, `:85`; TK `:69`, `:108`; OVL `:90`, `:130`). Both operands are signed
  8-bit, LHS is signed 16-bit, so in the assignment context the expression is 16-bit signed
  and both operands are sign-extended before multiply (IEEE 1364/1800 context-determined
  sizing). Range of an 8x8 signed product is [-16256, +16384], which fits exactly in signed
  16-bit ([-32768, 32767]); the `-128 * -128 = +16384` extreme is included in C02 and passes
  in all variant logs. No truncation bug. Lint tools may still request explicit casts; see
  F-03.
- Adder tree in TK/OVL: `sum_c[p]` is initialized with `32'sd0` (`TK :76-77`,
  `OVL :98-99`) and accumulated with blocking `sum_c[p] = sum_c[p] + prod_c[...]`
  (`TK :109`, `OVL :131`). Both operands are 32-bit signed (`sum_c` signed [31:0],
  `prod_c` signed [15:0]), so `prod_c` is sign-extended to 32 bits at each add. Max
  `|sum_c| <= P_K * 16384`; for `P_K=9` this is 147456, far below 2^31. For `P_K=9`,
  `P_OC=3`, 27 products are combined per cycle without overflow.
- Accumulator: baseline `acc[ps] <= acc[ps] + prod_c[ps]` (`:147-148`), TK
  `acc[ps] <= acc[ps] + sum_c[ps]` (`:170-171`), OVL `accA/B <= accA/B + sum_c`
  (`:244-256`), all signed 32-bit + signed 32-bit. Spec bound: at most 65536 tensor
  elements x 16384 max product = 2^30 < 2^31-1, so exact 32-bit signed accumulation cannot
  overflow. No saturation/truncation logic, matching README §1.
- OVL first-cycle overwrite `acc <= sum_c` when `ic == 0 && tbase == 0` (`:246-249`,
  `:252-255`) avoids stale partial sums from two groups earlier. For `P_K >= NTAPS` and
  `IN_C = 1`, the single CALC cycle satisfies `ic==0 && tbase==0` and overwrites with the
  complete group sum (verified in trace for C01/C02/C04/C05-style shapes).
- Output path: `out_data_c` is `reg signed [31:0]` (baseline `:63`, TK `:71`, OVL `:92`),
  assigned from signed 32-bit accumulators (`baseline :92-95`, `TK :117-120`,
  `OVL :139-142`), continuous `assign out_data = out_data_c` with matching signed 32-bit
  port (`baseline :101`, `TK :126`, `OVL :148`). No accidental unsigned conversion.

### 3.2 `load_addr < NUM_X` / `load_addr < NUM_W` comparison

- Locations: baseline `:137`, `:140`; TK `:160`, `:163`; OVL `:202`, `:205`.
- `load_addr` is unsigned 16-bit, `NUM_X`/`NUM_W` are `localparam integer` (signed 32-bit).
  Per IEEE 1364/1800, if any operand of a comparison is unsigned the comparison is unsigned;
  `load_addr` is zero-extended to 32 bits and the positive localparam is compared as an
  unsigned value. Therefore:
  - `load_addr` values 0..NUM-1 are accepted; values >= NUM are rejected.
  - For `load_addr >= NUM_X` and `load_addr > 32767` (e.g., 40000, 65535), the comparison is
    still an unsigned `32'd40000 < 32'dNUM`, which is false for any NUM <= 40000, i.e. the
    write is correctly ignored. There is no sign-extension trap from `load_addr[15]=1`.
  - Upper spec limit: each tensor has at most 65536 elements. If `NUM_X` or `NUM_W` is
    65536, `load_addr` 0..65535 is always `< 65536`, which is correct because all 16-bit
    addresses are valid array indices 0..65535. If NUM is smaller, the guard restricts the
    index to `0..NUM-1`.
- Conclusion: functionally correct for the full spec range. Mixed unsigned/signed operands
  are a common lint warning (F-02, Low). No out-of-range write can occur because array
  writes are behind the guard and all valid indices fit the array bounds `[0:NUM-1]`.

### 3.3 Array read/index guards

- Baseline: `xmem[xpos_c]` only when `xpos_c >= 0` (`:74-75`); `xpos_c` is set only after
  `0 <= xy_i < IN_H && 0 <= xw_i < IN_W` (`:69-70`), so `0 <= xpos_c <= NUM_X-1`.
  `wmem[...]` only when `oc_i < OUT_C` (`:81-82`) with loop counters always in
  `0..K_H-1`, `0..K_W-1`, `0..IN_C-1`, so index `<= NUM_W-1`.
- TK/OVL: `x_val[j] = xmem[xpos_c]` only when `xpos_c >= 0` (`TK :91-92`, `OVL :113-114`);
  `xpos_c` set only when `tj < NTAPS` plus bounds (`TK :86-87`, `OVL :108-109`).
  `w_val[...] = wmem[wpos_c]` only when `wpos_c >= 0` (`TK :103-104`, `OVL :125-126`);
  `wpos_c` set only when `tj < NTAPS && oc_i < OUT_C` (`TK :98-99`, `OVL :120-121`).
  For valid `tj < NTAPS`, `kyj = tj/K_W <= K_H-1` and `kxj = tj%K_W <= K_W-1`; with
  `oc_i < OUT_C` the index is <= NUM_W-1. For masked tail taps `tj >= NTAPS`, `kyj` may
  exceed `K_H-1`, but `xpos_c`/`wpos_c` are forced to -1 and the arrays are not indexed; the
  logical `&&` result is false regardless of the other comparisons. No out-of-range reads in
  simulation/synthesis.
- `acc` reads in baseline output mux (`acc[0]`, `acc[pc]` for `pc<P_OC`) and TK/OVL
  (`emit_bank ? accB : accA`, indices `0..P_OC-1`) are in range for all legal `P_OC >= 1`.

### 3.4 Width/sign lint items

| Item | Location | Assessment |
| --- | --- | --- |
| Mixed unsigned/signed comparison `load_addr < NUM_*` | baseline `:137,140`; TK `:160,163`; OVL `:202,205` | Correct per IEEE unsigned rule across full 0..65535 range; lint warning only (F-02) |
| Signed 8x8 product assigned to signed 16 without explicit cast | baseline `:85`; TK `:108`; OVL `:130` | Correct context-determined 16-bit signed multiply; verified by C02 `-128*-128`; explicit `$signed`/cast optional style (F-03) |
| 32-bit `integer` counters/intermediates used in address/control arithmetic | baseline `:55,59`; TK `:61-63,66`; OVL `:72-73,78-79,86-87` | Synthesizable, but wide flops/adders area overhead; no overflow for spec sizes (F-09) |
| OVL `bank_last0/1` 16-bit truncation of 32-bit `active_c-1` and mixed-width compare `emit_p == bank_last*` | OVL `:80,216,265-267` | Safe for `active_c <= P_OC <= 65536`; lint truncation/sign warning possible (F-08) |
| OVL `full[emit_bank] <= 0` and `full[calc_bank] <= 1` in same always block | OVL `:218,263` | Legal indexed NBAs; mutually exclusive bits by invariant; style/lint warning (F-07) |

---

## 4. Interface / Timing Semantics Static Re-check

### 4.1 README §2 rule-by-rule

| Rule | Baseline P_OC1/2/3 | TK variants (all 5) | OVL variant |
| --- | --- | --- | --- |
| 1. Sync reset cancels frame, clears busy/out_valid/done; storage may keep contents | Reset branch `:104-117` sets `state=S_IDLE`, `busy_r=0`, `done_r=0`, counters/acc cleared; `out_valid=(state==S_EMIT)` (`:100`) becomes 0; `xmem/wmem` untouched | Reset branch `:129-141` sets state IDLE, busy/done 0, counters/acc cleared; `out_valid=(state==S_EMIT)` (`:125`); storage untouched | Reset branch `:154-176` clears `busy_r`, `done_r`, `full`, `calc_*`, `emit_*`, banks/counters; `out_valid=emit_busy` (`:147`) becomes 0; storage untouched |
| 2. Load only when `rst_n=1 && busy=0 && start=0` | Load in `S_IDLE` after `if(start)` else-if `load_we` (`:120-143`); `state==S_IDLE <=> busy_r==0` invariant holds (reset `:106-107`, start `:124,134`, final `:185-187`, default `:206-209`); address guard `:137,140` | Same structure: `S_IDLE` `if(start) ... else if(load_we)` (`:144-166`); invariant holds across reset/start/final/default; guards `:160,163` | `else if (!busy_r)` branch (`:177-208`): `if(start)` priority, `else if(load_we)` with guards `:202,205`; start/load ignored when `busy_r=1` (busy branch `:209-302` never reads `start`/`load_we`) |
| 3. Start accepted when busy=0; busy rises after edge and stays until final handshake; start/load ignored while busy | `S_IDLE` start sets `busy_r<=1`, counters 0, `state<=S_CALC` (`:123-134`); `busy_r` only cleared on final handshake `:185`; busy branch ignores start/load | Start branch `:147-157`; busy_r only cleared on final emit `:202`; busy branch ignores start/load | Start branch `:179-199` sets `busy_r<=1`, initializes `calc_left`/`emit_left=NGROUPS`, `full=0`, banks cleared; `busy_r` only cleared on final emit handshake `:225`; while `busy_r` is 1, the `!busy_r` branch is not taken, so start/load ignored |
| 4. Output order `[oy][ox][oc]`, exact count, handshake only on valid&&ready, out_valid independent of out_ready, hold under stall, out_valid=0 when idle | EMIT `:169-204`: `out_valid=(state==S_EMIT)` (`:100`) independent of ready; advances only `if(out_ready)` (`:170`); `emit_p` over `active_c` beats, then `oc_base` then `ox` then `oy`; group finish clears acc/counters (`:171-199`); final exits to IDLE making out_valid 0 | EMIT `:187-221`: same registered-state decode `out_valid` (`:125`); advances on `out_ready` (`:188`); `emit_p`/`active_c` masking `:189`; `oc_base -> ox -> oy` (`:196-216`); final `:200-204` clears busy/state | `out_valid = emit_busy` (`:147`, registered); EMIT advances only on `out_ready` (`:215`); active beats bounded by `bank_last` latched from `active_c-1` (`:216,264-267`); groups emitted in strict order `emit_bank` toggling `:221`; final handshake `:223-227` clears `busy_r`, sets `done_r`, leaves `emit_busy<=0` |
| 5. After final handshake busy=0, done=1 for one cycle, out_valid=0, next edge done=0; restart without reset retains storage | Final handshake `:183-187`: `busy_r<=0, done_r<=1, state<=IDLE`; next edge in IDLE `done_r<=0` (`:121`); storage only written on load (`:135-142`) | Final handshake `:200-204`; IDLE `done_r<=0` (`:145`); storage only on load (`:158-166`) | Final handshake `:223-227` sets `busy_r<=0, done_r<=1`; busy branch next cycle not taken, `!busy_r` branch `done_r<=0` (`:178`); storage only on load (`:200-208`) |

### 4.2 Counter resets and emit masking details

- Baseline: reset clears `oy,ox,ky,kx,ic,oc_base,emit_p` and `acc` (`:109-117`); start resets
  same (`:125-133`); S_CALC final tap sets `ky=0,kx=0,ic=0,emit_p=0` (`:150-157`);
  S_EMIT group finish clears `acc`, `emit_p`, `ky,kx,ic` (`:173-178`). `emit_p` only
  increments on handshake while `< active_c-1` (`:171`, `:201`), so masked channels
  `emit_p >= active_c` are never emitted; masked weight lanes are forced 0 (`:81-84`) and
  their accumulators never reach the mux.
- TK: reset/start clear `oy,ox,ic,tbase,oc_base,emit_p,acc` (`:129-156`); S_CALC final tap
  block resets `ic=0,tbase=0,emit_p=0` (`:173-178`); S_EMIT group finish clears `acc`,
  `emit_p,ic,tbase` (`:191-195`). Same active_c masking.
- OVL: reset/start clear all engine state including `full`, `calc_left`, `emit_left`,
  `bank_last0/1`, both banks (`:154-199`). `ic`/`tbase` reset at each group completion
  (`:261-262`); `active_c` is sampled into `bank_last0/1` at completion (`:264-267`) before
  coordinates advance, so the bank keeps the correct beat count even if `oc_base` changes
  for the next group.

### 4.3 OVL double-buffer bank bookkeeping, deadlock, and unreachable-state review

Definitions: `full[b]` = bank b holds a completed, not-yet-fully-emitted group
(`:65-67`); `calc_bank_busy = full[calc_bank]` (`:150`); `emit_bank_full = full[emit_bank]`
(`:151`).

- **Invariant I1: `emit_busy == 1` implies `full[emit_bank] == 1`.** `emit_busy` is set
  either (a) by the shortcut (`:288-291`) in the same cycle `full[calc_bank] <= 1` is issued
  with `calc_bank == emit_bank` (`:263`, `:288`) or (b) by `if (emit_bank_full)` when idle
  (`:234-237`), which requires `full[emit_bank]==1` already. `emit_busy` is cleared only on
  the final beat of that group (`:218-221`) in the same cycle `full[emit_bank] <= 0` is
  issued and `emit_bank` toggles. Therefore during an emit, the emitted bank's flag is 1
  until the clearing edge.
- **Invariant I2: CALC never writes a full bank; EMIT clears only a full bank.**
  CALC executes only when `calc_active && !calc_bank_busy` (`:243`), i.e.
  `full[calc_bank]==0`. EMIT enters the finishing branch only while `emit_busy=1`, so by I1
  its bank is full.
- **No same-bit conflict on `full`:** if EMIT clears `full[emit_bank]` and CALC sets
  `full[calc_bank]` in the same cycle, I1 gives `full[emit_bank]=1` while I2 gives
  `full[calc_bank]=0`, hence `emit_bank != calc_bank`. The two indexed assignments always
  target distinct bits; the last-wins ordering is never exercised for the same bit.
- **Ordering:** CALC groups are produced in order k=0..NGROUPS-1 into bank `k mod 2`
  (`calc_bank` toggles at each group completion `:293`, starting 0 `:183`/`:159`). EMIT
  consumes in order k=0..NGROUPS-1 from bank `k mod 2` (`emit_bank` toggles at each group
  completion `:221`, starting 0 `:186`/`:163`). `emit_busy` cannot start a group before its
  bank flag is set, and flags are set in production order, so output order is always
  `[oy][ox][oc]`.
- **No unreachable/deadlocked state under eventual `out_ready`:** If CALC is blocked, it is
  because the target bank is full; the EMIT engine either is emitting that bank or will
  start it on the next cycle via `emit_bank_full` (`:232-237`). With `out_ready=1`, each
  emit group completes in `active_c >= 1` handshakes and clears its flag, unblocking CALC.
  If CALC is inactive (`calc_active=0`, all groups completed), EMIT continues draining the
  one or two remaining flags until `emit_left==1` completes and sets `busy_r<=0, done_r<=1`
  (`:223-227`). `calc_active` becomes 0 exactly when `calc_left` decrements from 1 at the
  final group completion (`:268-270`), which occurs before that final group can be emitted
  (its bank must be full first), so `calc_active` is already 0 when the final emit finishes;
  there is no path where the frame sets done while CALC still has pending groups.
- **Counter consistency:** `calc_left`/`emit_left` both start at `NGROUPS` (`>=1`) and each
  decrement once per group; `bank_last0/1` are updated before any bank can be emitted
  (same-edge update with flag set; emit starts no earlier than the next cycle). Shortcut
  starting EMIT in the same cycle as CALC completion sees `bank_last` updated by the next
  cycle, when `emit_p=0` is first compared (`:216`).
- **Idle/done/start reuse:** while `!busy_r`, `start` reinitializes `full`, both engines,
  both bank last indices, counters, and both accumulator banks (`:179-199`), so no state
  from an aborted or completed previous frame can leak into a new frame. Reset also clears
  all of this (`:154-176`).
- **No FSM encoding states exist** in OVL (unlike baseline/TK's 2-bit `state` with `2'd3`
  handled by `default` at `:206-210` / `:223-227`). All control is boolean/counter state
  covered above. Baseline/TK `default` branches recover `state` to IDLE and clear
  `busy_r`/`done_r`; unreachable encoding `2'd3` is handled.

---

## 5. Synthesizability

- Construct scan over all 9 files (comments stripped): `initial` = 0, `$display`/`$finish`/
  `$fatal`/`$readmem*` = 0, `#` delay controls = 0. Only `always @(*)`, `always @(posedge clk)`,
  continuous `assign`s, constant-bound `for` loops, unpacked reg arrays, and localparams are
  used. `timescale 1ns/1ps`, `default_nettype none`, and closing `default_nettype wire` are
  present in all files.
- Parameter-dependent constant expressions:
  - `OUT_H`, `OUT_W` integer division by `STRIDE` parameter (`baseline :38-39`, `TK :43-44`,
    `OVL :50-51`): constant at elaboration, synthesizable (baseline already synthesized).
  - `NB_OC = (OUT_C + P_OC - 1)/P_OC` (`OVL :55`): localparam constant division by parameter,
    evaluated at elaboration; requires `P_OC >= 1`.
  - TK/OVL `kyj = tj / K_W` and `kxj = tj % K_W` (`TK :81-82`, `OVL :103-104`) where `tj` is
    a runtime integer and `K_W` is a compile-time parameter: synthesizable as constant
    divider/modulo logic, instantiated per tap `j` (P_K copies). For the default synthesis
    geometry `K_W=3` (non-power-of-two), this is a multiplier/shift-network per tap and is an
    area/timing risk, especially for `P_K=5/9` and OVL; correctness holds because `tj >= 0`
    and `K_W >= 1`, so integer truncation division equals floor and `%` is the non-negative
    remainder. See F-06. (For `K_W=1` or power-of-two `K_W`, synthesis reduces to trivial
    wiring/shifts.)
- Loops: all `for` loops have constant bounds `P_OC`, `P_K`, or `P_OC*P_K` derived from
  parameters; fully unrollable by Genus. Baseline/P_OC variants already synthesized with
  `status: ok` and timing MET (`dse_P_OC1/2/3/summary.json`).
- Arrays: variable-index writes `wmem[load_addr]`, `xmem[load_addr]` (behind guards) and
  variable-index reads `xmem[xpos_c]`, `wmem[wpos_c]` are register-array flop muxes; this
  pattern is already present in the synthesized baseline/P_OC RTL and is supported by Genus
  `read_hdl -sv`. OVL adds a second bank of `P_OC` 32-bit registers (`accA`, `accB`).
- OVL specific:
  - `full` vector with two indexed NBAs (`:218`, `:263`): standard Verilog-2001 indexed
    part-select assignment; expected to synthesize to per-bit enable/next-state logic. No
    DSE synthesis result was present at review time to confirm, so this is a static
    assessment. See F-07.
  - `wire calc_bank_busy = ...; wire emit_bank_full = ...;` declarations with initializers
    appear after `assign` statements (`:150-151`). Module items may be interleaved in Verilog
    / SystemVerilog, and xrun accepted it; some strict style linters flag
    declaration-after-statement. Cosmetic (F-10).
- Synthesis status: P_OC1, P_OC2, P_OC3 have Genus summaries (ok, timing MET). The five TK
  variants and OVL had no `summary.json` at review time (only `frame_cycles.txt`), so their
  synthesizability is assessed statically as above; the constant-divider area/timing impact
  should be confirmed when their DSE runs complete. All 9 variants have xrun 10/10 pass logs.

---

## 6. Summary Table

Severity counts are per-variant instances of the findings in §7
(Critical / High / Medium / Low / Info). No variant has a Critical or High finding.

| Variant | Params (P_OC, P_K) | Lines | Combinational regs complete? | Width/sign warnings | Synthesizable? | Severity C/H/M/L/I |
| --- | --- | ---: | --- | --- | --- | --- |
| P_OC1 | (1, -) | 217 | Yes for P_OC>=1 (F-01 caveat) | F-02 mixed unsigned compare; F-03 implicit 8x8->16 signed context | Yes - Genus ok, MET (area 14198.258 um2, slack +2.467 ns) | 0/0/0/5/1 |
| P_OC2 | (2, -) | 217 | Yes for P_OC>=1 | F-02, F-03 | Yes - Genus ok, MET (16009.644 um2, +2.441 ns) | 0/0/0/5/1 |
| P_OC3 | (3, -) | 217 | Yes for P_OC>=1 | F-02, F-03 | Yes - Genus ok, MET (18146.982 um2, +2.273 ns) | 0/0/0/5/1 |
| P_OC2_TK2 | (2, 2) | 234 | Yes for P_OC,P_K>=1 | F-02, F-03; F-06 constant div/mod | Yes statically; DSE synthesis pending (no summary.json) | 0/0/1/5/2 |
| P_OC3_TK2 | (3, 2) | 234 | Yes for P_OC,P_K>=1 | F-02, F-03; F-06 constant div/mod | Yes statically; DSE synthesis pending | 0/0/1/5/1 |
| P_OC3_TK3 | (3, 3) | 234 | Yes for P_OC,P_K>=1 | F-02, F-03; F-06 constant div/mod | Yes statically; DSE synthesis pending | 0/0/1/5/1 |
| P_OC3_TK5 | (3, 5) | 234 | Yes for P_OC,P_K>=1 | F-02, F-03; F-06 constant div/mod | Yes statically; DSE synthesis pending | 0/0/1/5/1 |
| P_OC3_TK9 | (3, 9) | 234 | Yes for P_OC,P_K>=1 | F-02, F-03; F-06 constant div/mod | Yes statically; DSE synthesis pending | 0/0/1/5/2 |
| P_OC3_TK2_OVL | (3, 2) | 307 | Yes for P_OC,P_K>=1 | F-02, F-03; F-06; F-08 bank_last width/truncation | Yes statically; DSE synthesis pending (F-07 indexed NBAs) | 0/0/1/7/2 |

Per-variant instance totals: Critical 0, High 0, Medium 6, Low 47, Info 12
(11 distinct finding types F-01..F-11; global findings are counted once per variant they
apply to). Unique-code blockers: none.

---

## 7. Findings Register

| ID | Severity | Affected variants | Location (file:line) | Description / Recommendation |
| --- | --- | --- | --- | --- |
| F-01 | Low | All 9 (TK/OVL for P_K too; OVL NB_OC division) | P_OC1 `:56,61,62,79-95`; TK `:63,67-71,76-121`; OVL `:55,83-92,98-143` | Implicit contract `P_OC >= 1` and (TK/OVL) `P_K >= 1`, plus `K_W >= 1` and positive dimensions per spec. No elaboration-time check. `P_OC=0` gives illegal `acc[0:-1]`, out-of-range `acc[0]`, unassigned comb regs (latch risk) and OVL division by zero in `NB_OC`; `P_K=0` leaves comb arrays unassigned (latch risk) and makes `tbase + P_K >= NTAPS` never terminate in CALC/OVL. All delivered configs satisfy >= 1. Optional: add elaboration assertion/comment documenting the contract. |
| F-02 | Low | All 9 | Baseline `:137,140`; TK `:160,163`; OVL `:202,205` | Unsigned 16-bit `load_addr` compared with signed integer `NUM_X`/`NUM_W`. Per IEEE 1364/1800 the comparison is unsigned (zero-extend `load_addr` to 32 bits), so it is correct for all addresses 0..65535, including >= 32768 and >= NUM. Lint tools may emit signed/unsigned comparison warning. Optional: compare against `16'd`-sized or unsigned localparams / explicit casts for lint cleanliness. |
| F-03 | Low | All 9 | Baseline `:85`; TK `:108`; OVL `:130` | `prod_c = x_val * w_val` relies on assignment-context 16-bit signed sizing; both operands are signed 8-bit and LHS is signed 16-bit, so this is exact per IEEE. `-128*-128=16384` fits signed 16-bit and is tested by C02. Optional explicit 16-bit cast/signed intermediate for linter clarity. |
| F-04 | Low | All 9 | Baseline `:122,124`; TK `:145,148`; OVL `:178,211,226` | Multiple nonblocking assignments to the same reg inside one clocked always block (e.g. `busy_r<=0` then `busy_r<=1` in S_IDLE; `done_r<=0` then `done_r<=1` in OVL final handshake). Deterministic last-NBA-wins per IEEE; intentional priority. Some lint rules flag `multi-assigned`/order dependence; could be written as single if/else next-value assignment. |
| F-05 | Low | All 9 | Baseline `:66-96`; TK `:75-121`; OVL `:97-143` | `always @(*)` reads unpacked array words (`xmem`, `wmem`, `acc`/`accA`/`accB`) written in the clocked block; implicit sensitivity to memory-word updates is simulator-dependent in Verilog-2001 style. Xcelium xrun logs pass 10/10 for all variants, so the verified flow is fine, but degenerate single-cycle shapes (e.g. K=1x1, IN_C=1) where only memory changes could be fragile on other simulators. Hardware/synthesis unaffected. Recommend SystemVerilog `always_comb` or explicit sensitivity if portability matters. |
| F-06 | Medium | P_OC2_TK2, P_OC3_TK2, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9, P_OC3_TK2_OVL | TK `:80-82` (`/` and `%` by `K_W`; per `j < P_K`); OVL `:102-104` | Runtime signed 32-bit `tj` divided/modded by parameter constant `K_W` (`tj = tbase + j`, non-negative). Synthesizable as constant divider/modulo, but instantiates `P_K` copies of divider/mod logic (and 32-bit signed arithmetic), a combinational area/timing risk at 10 ns for `P_K=5/9` and OVL, especially with default `K_W=3`. Correct for `K_W>=1` because `tj>=0`. Consider replacing with a small `kxj` counter that wraps at `K_W-1` and increments `kyj`, or precomputing tap offsets in a constant lookup, if DSE shows area/timing pressure. |
| F-07 | Low | P_OC3_TK2_OVL | OVL `:218` and `:263` | Two indexed NBAs to the same 2-bit vector `full` in one clocked block; both can execute in the same cycle (EMIT clearing one bank, CALC setting the other). Proven to target different bits by invariant `emit_busy -> full[emit_bank]=1` and CALC runs only when `full[calc_bank]=0`. Legal and deterministic (line 263 set would win if ever same bit, which cannot happen). Lint tools may flag multiple assignment to `full`; splitting into `full0`/`full1` or explicit next-state combinational logic would make intent clearer and eliminate any tool concern. Synthesizability static-only (DSE summary not yet present). |
| F-08 | Low | P_OC3_TK2_OVL | OVL `:80, 216, 264-267` | `bank_last0/1` are 16-bit unsigned regs assigned from 32-bit signed `active_c - 1` (safe truncation for `active_c <= P_OC <= 65536`), then compared with 32-bit signed `emit_p` (`emit_p == (emit_bank ? bank_last1 : bank_last0)`), a mixed-width/signedness comparison. Values are small non-negative (0..P_OC-1), so behaviour is correct; lint may warn width mismatch/truncation. Could size `bank_last0/1` from `P_OC` or use integers consistently. |
| F-09 | Info | All 9 | Baseline `:55,58-59`; TK `:61-63,65-67`; OVL `:72-73,76-80,86-87` | Control counters and address intermediates are 32-bit `integer`s, synthesised as 32-bit registers/adders. Existing baseline audit and flop accounting show ~224 control flops; OVL adds 32-bit `calc_left`, `emit_left`, `emit_p` plus 2x`P_OC` accumulator bank. Synthesizable; area/power optimization opportunity, not a functional issue. Loop indices only used in constant-bound loops unroll away. |
| F-10 | Info | P_OC3_TK2_OVL | OVL `:150-151` | `wire calc_bank_busy = ...;` / `wire emit_bank_full = ...;` declarations with initializers appear after continuous `assign` statements (`:145-148`). Legal at module-item level and accepted by xrun; some style linters check declaration-before-statement. Cosmetic; move above assigns if desired. |
| F-11 | Info | P_OC2_TK2, P_OC3_TK9 | `configs/lab2_2/P_OC2_TK2/conv_accel.v:10`; `configs/lab2_2/P_OC3_TK9/conv_accel.v:10` | Stale header comment: both say "P_K*P_OC products per cycle (default 2*3 = 6 multipliers)". P_OC2_TK2 defaults are P_OC=2, P_K=2 -> 4 multipliers; P_OC3_TK9 defaults are P_OC=3, P_K=9 -> 27 multipliers. Functional RTL unaffected; update comment for documentation accuracy (`P_OC3_TK2` 2*3=6, `TK3` 3*3=9, `TK5` 5*3=15 already match). |

---

## 8. Concrete Bugs / Mismatches and Conclusions

- **Functional bugs or synthesis blockers found: none** across the 9 variants for the
  testbench-covered configurations and the spec-bounded generic parameter space. All
  interface rules, output ordering/masking, signed 16-bit products, 32-bit exact
  accumulation, load/start gating, reset/abort recovery, done pulse, and OVL double-buffer
  bookkeeping are statically consistent. This is corroborated by the existing xrun
  `10/10 PASS` logs for all 9 variants.
- **Concrete documentation mismatch found:** stale "default 2*3 = 6 multipliers" comments in
  `configs/lab2_2/P_OC2_TK2/conv_accel.v:10` (actual default 4) and
  `configs/lab2_2/P_OC3_TK9/conv_accel.v:10` (actual default 27). No RTL mismatch between
  parameter defaults and logic; all other variant diffs are purely the parameter integer
  (plus TK3/TK5 matching comment text and OVL structural extension).
- **Risks to track:** (1) constant `/` and `%` by `K_W` in the 5 TK variants and OVL
  (F-06, Medium) is synthesizable but area/timing-unverified since DSE `summary.json` files
  for TK/OVL were not present at review time; (2) OVL multiple indexed NBAs on `full`
  (F-07) are benign by the proven bank invariant but worth checking in the pending Genus run;
  (3) implicit `P_OC/P_K >= 1` contract (F-01) if these RTL files are reused with other
  parameter overrides.
- **No Critical/High findings.** Per-variant severity instance counts are in §6; distinct
  finding types are F-01..F-11 (11 types).
