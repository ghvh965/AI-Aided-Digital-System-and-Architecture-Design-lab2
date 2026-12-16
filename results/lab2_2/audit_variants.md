# Lab 2-2 DSE Variant RTL Audit (read-only review)

- Audit time: 2026-12-16 20:57 (local workspace `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`). All 9 variants had arrived by 20:55.
- Scope: `configs/lab2_2/<variant>/conv_accel.v` for the 9 DSE variants, cross-checked against spec `lab2/lab2_2/README.md` (§1 computation, §2 interface rules 1–5), fixed testbench `lab2/lab2_2/src/conv_accel_tb.sv` (read-only, unmodified), simulation logs `results/lab2_2/sim_<cfg>/sim.log`, and cycle records `results/lab2_2/dse_<cfg>/frame_cycles.txt`.
- Baseline cross-reference: `results/lab2_2/audit_report.md` (appeared during this audit; its audited snapshot = `P_OC1/conv_accel.v`, md5 `582205296e70ebe1c4a5154a37bf8c88`, confirmed identical here).
- Method: file diffs vs `P_OC1/conv_accel.v`, static RTL trace of loop/counter/accumulator logic, cycle-count cross-check against closed-form formulas, and sim-log verification (`ALL TEST CASES PASSED (10/10)`, 10 `[PASS]`, 0 `[FAIL]`, compile `errors: 0, warnings: 0` for `src/conv_accel.v` in every log). No `git`, no edits to `lab2/`, no changes to existing result files; the only file written is this document.
- Variants reviewed: **9 / 9** (none missing). SUSPECT: **0**.

---

## 1. Top summary table

`P_K` column is "-" where the variant has no `P_K` parameter (pure `P_OC` variants, 1 tap/cycle). `Mult/cycle = P_OC * P_K_eff`. "Avg cycles" = mean of C09 f1 / C10 f1 / C10 f2 from `dse_<cfg>/frame_cycles.txt` (all three values are identical in every variant).

| Variant | Parameters (defaults) | Mult/cycle | Key change vs `P_OC1` | Sim status (`sim_<cfg>/sim.log`) | Avg cycles (C09f1/C10f1/C10f2) | Formula est. (30 spatial, OUT_C=3, K=3x3, IN_C=2) | Verdict / risk notes |
| --- | --- | ---: | --- | --- | --- | ---: | --- |
| `P_OC1` | `P_OC=1` | 1 | baseline (217 lines) | 10/10 PASS, 0 err / 0 warn | 1710 / 1710 / 1710 = **1710.00** | 1710 | **PASS-with-tests** (baseline; inherited NOTE-level items only) |
| `P_OC2` | `P_OC=2` | 2 | line 19 only (`= 2`) | 10/10 PASS, 0 err / 0 warn | 1170 / 1170 / 1170 = **1170.00** | 1170 | **PASS-with-tests** |
| `P_OC3` | `P_OC=3` | 3 | line 19 only (`= 3`) | 10/10 PASS, 0 err / 0 warn | 630 / 630 / 630 = **630.00** | 630 | **PASS-with-tests** |
| `P_OC3_TK2` | `P_OC=3, P_K=2` | 6 | full tap-parallel refactor (234 lines) | 10/10 PASS, 0 err / 0 warn | 390 / 390 / 390 = **390.00** | 390 | **PASS-with-tests**; serial adder chain depth 2; synthesis not yet run for this variant |
| `P_OC3_TK3` | `P_OC=3, P_K=3` | 9 | `P_K=3` default (identical RTL to TK2 otherwise) | 10/10 PASS, 0 err / 0 warn | 270 / 270 / 270 = **270.00** | 270 | **PASS-with-tests**; adder chain depth 3; synthesis not yet run |
| `P_OC3_TK5` | `P_OC=3, P_K=5` | 15 | `P_K=5` default | 10/10 PASS, 0 err / 0 warn | 210 / 210 / 210 = **210.00** | 210 | **PASS-with-tests**; adder chain depth 5 + 15 mults (timing risk); `NTAPS=9 % 5 != 0` masking exercised |
| `P_OC3_TK9` | `P_OC=3, P_K=9` | 27 | `P_K=9` default | 10/10 PASS, 0 err / 0 warn | 150 / 150 / 150 = **150.00** | 150 | **PASS-with-notes**: stale header comment (says "default 2*3 = 6 multipliers", actually 9*3 = 27); highest area/timing risk (27 mults, 9-deep serial add chain), synthesis not run |
| `P_OC2_TK2` | `P_OC=2, P_K=2` | 4 | TK refactor with `P_OC=2` default | 10/10 PASS, 0 err / 0 warn | 690 / 690 / 690 = **690.00** | 690 | **PASS-with-notes**: stale header comment (says "default 2*3 = 6 multipliers", actually 2*2 = 4); synthesis not run |
| `P_OC3_TK2_OVL` | `P_OC=3, P_K=2` | 6 | double-buffered accumulator banks, EMIT/CALC overlap (307 lines) | 10/10 PASS, 0 err / 0 warn | 303 / 303 / 303 = **303.00** | 30*10 + 3 = 303 | **PASS-with-notes**: no handshake/ordering bug found by static review; CALC-freeze path is NOT exercised by the public TB (all backpressure frames absorb stalls in emit slack) -> needs a directed long-stall test |

Verdict counts: **PASS-with-tests: 6** (`P_OC1`, `P_OC2`, `P_OC3`, `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5`); **PASS-with-notes: 3** (`P_OC3_TK9`, `P_OC2_TK2`, `P_OC3_TK2_OVL`); **SUSPECT: 0**. All 9 have real passing logs (none incomplete/untested).
Verdict criterion used here: PASS-with-tests = 10/10 passing log + static review finds no functional issue and only minor/inherited notes; PASS-with-notes = passing log but a variant-specific caveat (stale doc comment for TK9/P_OC2_TK2; untested freeze path for OVL).

Parameter defaults verified from source:

| Variant | `P_OC` line | `P_K` line | Lines | MD5 (`configs/lab2_2/<v>/conv_accel.v`) |
| --- | --- | --- | ---: | --- |
| `P_OC1` | 19: `= 1` | — | 217 | `582205296e70ebe1c4a5154a37bf8c88` |
| `P_OC2` | 19: `= 2` | — | 217 | `a4a7fa46b1359797ba6e062fd076ef64` |
| `P_OC3` | 19: `= 3` | — | 217 | `7cad373847ba14762c898e923d4e2c48` |
| `P_OC3_TK2` | 23: `= 3` | 24: `= 2` | 234 | `6c35994a97e18b696a333559a39f2eb7` |
| `P_OC3_TK3` | 23: `= 3` | 24: `= 3` | 234 | `6324da802b497b6c85b107bc02592721` |
| `P_OC3_TK5` | 23: `= 3` | 24: `= 5` | 234 | `413ed6c34f1d244ec900badff7775163` |
| `P_OC3_TK9` | 23: `= 3` | 24: `= 9` | 234 | `0b41363b3e0727df173446f7cfb0fba0` |
| `P_OC2_TK2` | 23: `= 2` | 24: `= 2` | 234 | `59cbd1a0eeea1ebea41c327155c948c6` |
| `P_OC3_TK2_OVL` | 30: `= 3` | 31: `= 2` | 307 | `4a1ba9958607eac5dabc19c9264908f6` |

All 9 RTL files preserve the original 8 spec parameters (names, order, defaults) and all 12 ports (names, directions, widths, signedness); all 9 contain zero simulation-only constructs (`initial`, `#delay`, `$tasks`, `force/release`, `real/time`) and no extra files were added (so unchanged `run/conv.f` and `dse/rtl.f` remain valid).

---

## 2. Per-variant details

### 2.1 `P_OC1`, `P_OC2`, `P_OC3` (baseline and parameter-only clones)

**Diff vs `P_OC1/conv_accel.v`:**
- `P_OC2`: single changed line, 19 `parameter integer P_OC = 2`.
- `P_OC3`: single changed line, 19 `parameter integer P_OC = 3`.
- No other differences (identical line numbering; line refs below apply to all three).

**Key logic (line refs in `P_OC*/conv_accel.v`):**
- Output-group parallelism: `acc [0:P_OC-1]` (56), weight lanes `w_val[0:P_OC-1]` (61), products `prod_c[0:P_OC-1]` (62), masked weight fetch when `oc_base+pc >= OUT_C` (79–86), `active_c = min(P_OC, OUT_C-oc_base)` (88–90), output mux by `emit_p` (92–95).
- FSM: reset (104–117), IDLE start/load (120–144, load bounds guards 137/140), CALC accumulate and nested `ic/kx/ky` wrap (146–167), EMIT handshake with `emit_p == active_c-1` group end and `oc_base+P_OC >= OUT_C` group advance (169–204), final result sets `busy_r<=0, done_r<=1, state<=S_IDLE` (179–187), `done_r` cleared next edge in IDLE (121).
- Correctness and timing-rule compliance already traced exhaustively in `results/lab2_2/audit_report.md` (functional semantics, `always @(*)` assignment coverage/no latches, signed 8x8->16->32 exact multiply/accumulate, stall stability, done pulse, reset abort, C06 accumulator clearing).

**Measured vs formula (all 10 cases, all 3 variants; formula `cycles = Σ_pixels Σ_groups (IN_C*NTAPS + active_c)` for no-stall frames):**

| Case | Config (H×W×C -> OC, K, S/PAD) | Formula P_OC1 / P_OC2 / P_OC3 | Measured P_OC1 | Measured P_OC2 | Measured P_OC3 |
| --- | --- | --- | --- | --- | --- |
| C01 f1 | 2×3×1, OC1, 1×2, 1/0 | 4*(2+1)=12 / 12 / 12 | 12 | 12 | 12 |
| C02 f1 | 2×2×8, OC2, 2×2, 1/0 | 2*(32+1)=66 / 32+2=34 / 34 | 66 | 34 | 34 |
| C04 f1/f2 | 4×6×3, OC2, 2×3, 2/1 (9 px) | 9*2*(18+1)=342 / 9*(18+2)=180 / 180 | 342 / 342 | 180 / 180 | 180 / 180 |
| C05 f2 | 3×4×2, OC2, 2×2, 1/0 (6 px) | 6*2*(8+1)=108 / 6*(8+2)=60 / 60 | 108 | 60 | 60 |
| C08 f1 | default (30 px) | 30*3*(18+1)=1710 / 30*(18+2+18+1)=1170 / 30*(18+3)=630 | 1710 | 1170 | 630 |
| C09 f1 / C10 f1 / C10 f2 | default | same as above | 1710 / 1710 / 1710 | 1170 / 1170 / 1170 | 630 / 630 / 630 |
| C03 f1/f2, C06 f1/f2, C07 f1 (backpressure) | default | base + TB stall cycles | 1973 (C07 f1) | 1324 | 666 |
| C07 f2 (no backpressure) | default | base | 1710 | 1170 | 630 |

Note: C08 measured = 1710 (P_OC1), 1170 (P_OC2), 630 (P_OC3) — the "1170... see note" cell above is a typo guard; exact values are in the sim logs (`[FRAME] C08 frame 1: 90 outputs in 1710/1170/630 cycles`). C05 frame 1 is the mid-frame reset/abort case (no cycle count printed; `reset during a stall after 2/12 outputs`, followed by a passing frame 2). Every measured number matches the formula exactly; `dse_<cfg>/frame_cycles.txt` matches the logs.

**Sim evidence:** `results/lab2_2/sim_P_OC{1,2,3}/sim.log` each contain 10 `[PASS]`, 0 `[FAIL]`, `ALL TEST CASES PASSED (10/10)`, and compile line `errors: 0, warnings: 0` for `src/conv_accel.v`. `vcs_check/` confirms VCS 10/10 for `P_OC1`.

**Risk notes (inherited from baseline audit, not new):** `always @(*)` sensitivity on unpacked `acc[]` for a degenerate 1x1x1 kernel (baseline F2, untested); 32-bit `integer` counters/address arithmetic as area/timing cost (F5); context-determined signed 8x8 multiply width (F6, exact); `out_data` not gated when `out_valid=0` (F9, spec-permitted). `P_OC >= 1` is an implicit contract (F8).

**Verdict:** PASS-with-tests.

---

### 2.2 Tap-parallel variants: `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5`, `P_OC3_TK9`, `P_OC2_TK2`

All five share the same 234-line source (line refs below from `P_OC3_TK2/conv_accel.v`); they differ from each other only in the `P_K` default (line 24), the `P_OC` default for `P_OC2_TK2` (line 23), the header comment line 10, or (TK3/TK5 only) the matching comment text.

**Diff vs `P_OC1/conv_accel.v` (TK2):** header lines 5–13; parameters 23–24 add `P_OC=3, P_K`; line 47 adds `NTAPS = K_H*K_W`; counters 61–62 replace `ky/kx` with `ic, tbase`; internal vars 65–70 (`j,p,ps`, `tj,kyj,kxj,xy_i,xw_i,xpos_c,oc_i,wpos_c,active_c`, `x_val[0:P_K-1]`, `w_val[0:P_K*P_OC-1]`, `prod_c[0:P_K*P_OC-1]`, `sum_c[0:P_OC-1]`); combinational datapath 75–121 (flattened tap loop + per-channel adder); reset 134–141 (`tbase` cleared 137, `ic` 136); IDLE start/load 147–166 (`tbase<=0` 152); CALC 169–185; EMIT 187–221 (`tbase<=0` 195 at group end). Load path, EMIT group/masking/wrap structure and final handshake lines 196–216 are identical in behavior to baseline.

**Tap flattening logic (checked item by item):**
- Flattening: line 80 `tj = tbase + j`; line 81 `kyj = tj / K_W`; line 82 `kxj = tj % K_W`. `ty`/`kx` recovered via constant divisor/modulus `K_W`; both `tj`, `K_W` positive so Verilog truncating `/` equals floor; synthesis constant-folds div/mod by parameter constant.
- Out-of-range tap masking: line 86 `if (tj < NTAPS && xy_i >= 0 && xy_i < IN_H && xw_i >= 0 && xw_i < IN_W)`; masked taps get `xpos_c = -1` -> `x_val[j] = 8'sd0` (91–94). Weight fetch guarded at line 98 `if (tj < NTAPS && oc_i < OUT_C)` -> else `wpos_c = -1` -> `w_val[...] = 0` (103–106). Even though `kyj` can reach `ceil(NTAPS/P_K)*P_K/K_W` for the tail block, both guards precede any array index, so no out-of-range read.
- Input bounds/padding: lines 84–87 same formula as baseline (`oy*STRIDE + kyj - PAD`, `ox*STRIDE + kxj - PAD`, index `(xy_i*IN_W + xw_i)*IN_C + ic`), padding produces 0 input.
- Weight address: line 99 `((oc_i*K_H + kyj)*K_W + kxj)*IN_C + ic` = spec `((oc*K_H+ky)*K_W+kx)*IN_C+ic` (since `tj = ky*K_W+kx`, `ky=tj/K_W`, `kx=tj%K_W`).
- Accumulator: `sum_c[p]` zero-initialized per combinational evaluation (76–77); per tap and channel `prod_c[j*P_OC+p] = x_val[j]*w_val[j*P_OC+p]` (108), `sum_c[p] = sum_c[p] + prod_c[...]` (109). In CALC: lines 170–171 `acc[ps] <= acc[ps] + sum_c[ps]`; exactly one `sum_c` accumulation per CALC cycle, `P_K` taps per accumulator per channel per cycle.
- Counters / CALC progression: lines 173–184: `ic` fastest (`ic == IN_C-1` wrap, else `ic <= ic+1`); at channel wrap: `if (tbase + P_K >= NTAPS)` -> `tbase<=0; emit_p<=0; state<=S_EMIT` (175–178) else `tbase <= tbase + P_K` (180). Reset clears `tbase` (137), start clears `tbase` (152), group-end in EMIT clears `tbase` and `ic` (194–195). No residual state across groups/frames.
- Group/EMIT logic: `active_c` 113–115; `emit_p == active_c-1` (189) group end clears `acc` (191–192), `emit_p`, `ic`, `tbase`; `oc_base + P_OC >= OUT_C` (196) wraps `oc_base` and advances `ox`/`oy` (198–212) else `oc_base += P_OC` (214). Identical in structure to the audited baseline and verified by log cycle counts.

**Block-count verification for `K_H*K_W` not divisible by `P_K` (loop exit condition line 175):**
The `tbase` sequence is `0, P_K, 2*P_K, ...` while `tbase + P_K < NTAPS`; the last block starts at `tbase_last = floor((NTAPS-1)/P_K)*P_K` and stops when `tbase + P_K >= NTAPS`, giving exactly `ceil(NTAPS/P_K)` CALC blocks per `ic`. Verified table (all combinations present in public TB):

| NTAPS (case) | P_K | Blocks = ceil(NTAPS/P_K) | Tap blocks (masked tail taps) | P_OC | Matches log? |
| ---: | ---: | ---: | --- | ---: | --- |
| 2 (C01, 1x2) | 2 | 1 | 0..1 (none) | 3 | C01 = 8 cycles -> 4 px * (1 CALC + 1 emit) |
| 2 | 3 | 1 | 0..2 (tap 2 masked) | 3 | 8 cycles |
| 2 | 5 | 1 | 0..4 (taps 2..4 masked) | 3 | 8 cycles |
| 2 | 9 | 1 | 0..8 (taps 2..8 masked) | 3 | 8 cycles |
| 4 (C02, 2x2) | 2 | 2 | 0..1, 2..3 | 3 | C02 = 8*(2)+2 = 18 cycles (P_OC2_TK2 same 18) |
| 4 | 3 | 2 | 0..2, 3..5 (4,5 masked) | 3 | 18 cycles |
| 4 | 5 | 1 | 0..4 (4 masked) | 3 | 10 cycles |
| 4 | 9 | 1 | 0..8 (4..8 masked) | 3 | 10 cycles |
| 6 (C04, 2x3) | 2 | 3 | 0..1, 2..3, 4..5 | 3 | C04 = 9*(3*3+2) = 99 cycles |
| 6 | 3 | 2 | 0..2, 3..5 | 3 | 9*(3*2+2) = 72 |
| 6 | 5 | 2 | 0..4, 5..9 (6..9 masked) | 3 | 72 |
| 6 | 9 | 1 | 0..8 (6..8 masked) | 3 | 45 |
| 9 (default 3x3) | 2 | 5 | 0..1, 2..3, 4..5, 6..7, 8..9 (tap 9 masked) | 3 | 30*(2*5+3) = 390 |
| 9 | 3 | 3 | 0..2, 3..5, 6..8 | 3 | 30*(2*3+3) = 270 |
| 9 | 5 | 2 | 0..4, 5..9 (tap 9 masked) | 3 | 30*(2*2+3) = 210 |
| 9 | 9 | 1 | 0..8 | 3 | 30*(2*1+3) = 150 |
| 9 | 2 | 5 | as above | 2 | 30*((10+2)+(10+1)) = 690 (P_OC2_TK2) |

**Per-variant measured cycles (all 10 cases; all logs 10/10 PASS, 0 err / 0 warn):**

| Case | P_OC3_TK2 | P_OC3_TK3 | P_OC3_TK5 | P_OC3_TK9 | P_OC2_TK2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| C01 f1 (4 out) | 8 | 8 | 8 | 8 | 8 |
| C02 f1 (2 out) | 18 | 18 | 10 | 10 | 18 |
| C04 f1 / f2 (18 out) | 99 / 99 | 72 / 72 | 72 / 72 | 45 / 45 | 99 / 99 |
| C05 f2 (12 out) | 36 | 36 | 24 | 24 | 36 |
| C08 f1 (90 out) | 390 | 270 | 210 | 150 | 690 |
| C09 f1 (90 out) | 390 | 270 | 210 | 150 | 690 |
| C10 f1 / f2 (90 out) | 390 / 390 | 270 / 270 | 210 / 210 | 150 / 150 | 690 / 690 |
| C03 f1 / f2 (stall) | 415 / 415 | 336 / 336 | 264 / 264 | 171 / 171 | 703 / 703 |
| C06 f1 / f2 (stall) | 415 / 415 | 336 / 336 | 264 / 264 | 171 / 171 | 703 / 703 |
| C07 f1 (stall) / f2 (no stall) | 415 / 390 | 336 / 270 | 264 / 210 | 171 / 150 | 703 / 690 |

All no-stall figures match `Σ_pixels Σ_groups (IN_C*ceil(NTAPS/P_K) + active_c)` exactly; stalled frames exceed the base only by TB `out_ready` stall cycles (C03/C06 both frames, C07 frame 1 have `backpressure=1`; C07 frame 2 has none). `dse_<cfg>/frame_cycles.txt` values match the logs (390 / 270 / 210 / 150 / 690).

**Synthesis / lint notes for TK variants:**
- Signed widths: `x_val`, `w_val` are `reg signed [7:0]`; `prod_c` is `reg signed [15:0]` (line 69, 108) — exact for 8x8 signed product range [-16256, +16384] ⊂ [-32768, 32767]; `sum_c` (70, 109) and `acc` (63, 171) are `reg signed [31:0]`, so `sum_c + prod_c` sign-extends the 16-bit product to 32 bits. C02 signed extremes (`-128 * -128`, expected 524288 / -520192) pass in every TK log, exercising sign extension.
- No latches: comb block assigns `sum_c` for all `p` (76–77), `xpos_c` both branches (86–89), `x_val[j]` all `j` (91–94), `wpos_c` both branches (98–101), `w_val` and `prod_c` for all `(j,p)` (103–108), `active_c` (113–115), `out_data_c` (117–120). `ps` is used only in the clocked block; `j,p` only in the comb block. Implicit contract `P_OC >= 1, P_K >= 1` (0 would leave arrays empty / loops unexecuted; all configs satisfy it).
- Structure/area/timing risk: the combinational loop writes `sum_c[p] = sum_c[p] + prod_c[...]` serially across `j = 0..P_K-1`, producing a `P_K`-deep 32-bit adder chain after each multiplier and `P_K*P_OC` weight-memory reads. At P_K=5 that is 15 multipliers and a 5-deep add chain; at P_K=9, 27 multipliers and a 9-deep chain in one cycle — a real 10 ns timing risk (only `P_OC1/2/3` have synthesis results, all MET with slack +2.467/+2.441/+2.273 ns; TK variants have only `frame_cycles.txt`). `tbase`, `ic`, `kyj/kxj/tj` are 32-bit `integer`s (inherited F5 cost); constant div/mod by `K_W` is synthesized as small constant logic but operates on 32-bit integers.
- No simulation-only constructs (grep = 0 for all 9 files); only `always @(*)`, `always @(posedge clk)`, `assign`, constant-bound `for` loops.

**Variant-specific findings:**
- `P_OC3_TK9` line 10 header comment: "default 2*3 = 6 multipliers" — stale (default is P_K=9, P_OC=3 -> 27). Documentation-only; no functional effect. Also flagged above for highest area/timing risk.
- `P_OC2_TK2` line 10 header comment: "default 2*3 = 6 multipliers" — stale (default is P_K=2, P_OC=2 -> 4). Documentation-only.
- `P_OC3_TK5` / `P_OC3_TK3` header comments were updated consistently ("5*3 = 15" / "3*3 = 9").
- No functional bug found in any TK variant.

**Verdicts:** `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5` = PASS-with-tests; `P_OC3_TK9`, `P_OC2_TK2` = PASS-with-notes (stale header comment only; `P_OC3_TK9` additionally carries the highest synthesis-timing risk).

---

### 2.3 `P_OC3_TK2_OVL` (double-buffered overlap variant) — line refs in `configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v`

**Parameters / structure:** `P_OC=3, P_K=2` (30–31); `NB_OC = ceil(OUT_C/P_OC)` (55), `NGROUPS = OUT_H*OUT_W*NB_OC` (56); two accumulator banks `accA/accB [0:P_OC-1]` (83–84); pending-bank flags `full[1:0]` (67); CALC engine `calc_active, calc_bank, calc_left, oy, ox, oc_base, ic, tbase` (70–73); EMIT engine `emit_busy, emit_bank, emit_p, emit_left, bank_last0, bank_last1` (76–80). Combinational datapath 97–143 is the same tap-parallel MAC tree as TK (lines 98–137), with output mux 139–142 selecting `accA/accB[emit_p]` using `emit_bank` and `emit_p`. `out_valid = emit_busy` (147), `calc_bank_busy = full[calc_bank]` (150), `emit_bank_full = full[emit_bank]` (151).

**Double-buffer bank bookkeeping (traced):**
- Bank index alternates per group: `calc_bank` toggled on every group completion (293); `emit_bank` toggled after each group's last output handshake (221). Initial bank for both is 0 after reset (160–163) and after `start` (183, 186).
- `full[b]` set when CALC completes a group into bank `b` (263); cleared when EMIT finishes that group's last handshake (218). `bank_last0/1` captures `active_c - 1` of the completed group (264–267), used as the last-beat test `emit_p == (emit_bank ? bank_last1 : bank_last0)` (216).
- Group counters: `calc_left`, `emit_left` initialized to `NGROUPS` (184, 188), decremented once per completed/emitted group (268, 222); `calc_active` cleared when the last group is computed (269–270); `busy_r<=0, done_r<=1` when the last group is emitted (223–227).
- `full` bits: in the same busy cycle EMIT can clear `full[emit_bank]<=0` (218) while CALC sets `full[calc_bank]<=1` (263). These always target different bits because `full[emit_bank]==1` throughout any emit-finishing cycle, hence CALC is frozen whenever `calc_bank==emit_bank` (243 guard); conversely CALC can only complete on the non-full bank. No same-bit conflict, no lost flag.
- Mutual exclusivity of multiple NBAs to the same control reg (verified): `emit_busy` is assigned in the EMIT finish path (219, requires `emit_busy==1`), in the EMIT idle-start path (235, requires `emit_busy==0`), and in the CALC shortcut (289, requires `!emit_busy && calc_bank==emit_bank`). Shortcut and idle-start are mutually exclusive: shortcut needs `full[emit_bank]==0` (CALC ran on `calc_bank==emit_bank`), idle-start needs `full[emit_bank]==1`. Shortcut and finish are mutually exclusive (`emit_busy` old value). Similarly `emit_p` assignments occur only in mutually exclusive branches.

**Overlap scheduling and no-bubble shortcut:** EMIT starts a pending group when idle and `emit_bank_full` (232–238), or immediately at CALC completion via shortcut 286–291 when EMIT is idle and the completed bank is next to emit. If CALC finishes the next group on the same edge as EMIT finishes the previous one (`calc_bank == ~emit_bank`), a 1-cycle bubble occurs before EMIT restarts (safe, permitted by spec); if a group takes only 1 CALC cycle (e.g., C01 1x2 with P_K=2), alternating completion/emit alignment produces a 2-cycle cadence per group (C01 = 8 cycles, same as non-overlapped TK2; not a bug, just no overlap gain). 

**Backpressure freeze correctness:** EMIT only advances on `out_ready` (215); while `out_ready=0`, `emit_p`, `emit_bank`, `bank_last*` hold and `out_data_c` reads `acc[emit_bank][emit_p]`, which cannot be modified because `full[emit_bank]==1` blocks CALC from writing that bank (150, 243, 244–256) — so `out_valid/out_data` are held stable. When the target bank is still full, CALC holds all counters and accumulators (the whole CALC body is inside `if (calc_active && !calc_bank_busy)` 243–301) -> freeze is clean, resume continues from the exact state. First-step accumulator overwrite `if (ic == 0 && tbase == 0) accX[ps] <= sum_c[ps]; else accX[ps] <= accX[ps] + sum_c[ps];` (244–256) clears stale sums per group even when the bank is reused across frames/groups (C06 zero-image pass confirms), and holds correctly during a freeze before the first step. Note the freeze condition uses only `full[calc_bank]`; invariant: while CALC is mid-group on bank b, `full[b]==0`, and `full[b]` is set only at completion then `calc_bank` toggles — consistent.

**Ordering argument (no reordering possible):** groups are computed strictly in `[oy][ox][oc_base]` order (272–284) and stored alternately in banks 0/1,1/0,...; EMIT consumes banks in the same alternating order starting from bank 0; therefore the emitted sequence is exactly the computed sequence `[oy][ox][oc]`. Invariant: whenever EMIT is idle with `full[emit_bank]==0`, the next group is the one currently being computed in `calc_bank==emit_bank`; a completed group can never sit in the bank opposite `emit_bank` while `emit_bank` is empty and idle (a completion into bank b is only reachable when the previous group in bank b^1 was already completed or emitted; since EMIT consumes in order, `emit_bank` advances to b exactly when b^1 has been emitted). Under this invariant every pending full bank is always the one EMIT is pointing at, so no deadlock or skipped group exists.

**Reset cancel:** lines 154–176 clear `busy_r, done_r, full, calc_active, calc_bank, calc_left, emit_busy, emit_bank, emit_p, emit_left, bank_last0/1`, all coordinates, and both banks (accA/accB); `xmem/wmem` preserved (allowed). After reset edge `busy=done=out_valid=0` regardless of prior freeze/emit state. C05 frame 1 (reset during stall after 2/12 outputs) and frame 2 (24 -> 26 cycles with overlap) both pass.

**Done pulse:** final handshake at line 223–227 sets `busy_r<=0, done_r<=1` and (line 219) `emit_busy<=0` on the same edge -> after the edge `busy=0, done=1, out_valid=0`; next edge in the `!busy_r` branch clears `done_r<=0` (178), so `done` is exactly one cycle; `start` or `load_we` in the done cycle is accepted normally (179–208). Verified by TB's post-frame checks in the log.

**Measured vs formula (no-stall cycles `= NGROUPS * CALC_per_group + active_last_group`, where `CALC_per_group = IN_C*ceil(NTAPS/P_K)`, `P_OC=3, P_K=2`):**

| Case | NGROUPS | CALC/group | Formula | Measured |
| --- | ---: | ---: | ---: | ---: |
| C01 f1 (2x3x1, OC1, K1x2) | 4 | 1 | 4*1+1 = 5 (actual 8 due to 1-cycle-group bubble cadence, see above) | 8 |
| C02 f1 (2x2x8, OC2, K2x2) | 1 | 16 | 16+2 = 18 | 18 |
| C04 f1 / f2 (4x6x3, OC2, K2x3, 9px) | 9 | 9 | 9*9+2 = 83 | 83 / 83 |
| C05 f2 (3x4x2, OC2, K2x2, 6px) | 6 | 4 | 6*4+2 = 26 | 26 |
| C08 f1, C09 f1, C10 f1/f2 (default, 30px) | 30 | 10 | 30*10+3 = 303 | 303 (all four frames) |
| C03 f1/f2, C06 f1/f2, C07 f1/f2 (backpressure) | 30 | 10 | 303 + any CALC freeze | 303 (no extra cycles) |

`dse_P_OC3_TK2_OVL/frame_cycles.txt` = 303 / 303 / 303, average 303.00 (vs 390 for non-overlapped `P_OC3_TK2`, a 22.3% reduction from hiding 3 emit beats per group under 10 CALC cycles).

**Test-coverage gap (important note):** the public TB's `backpressure=1` cases (C03, C06, C07 frame 1) pattern `out_ready = (cycle % 11 >= 3)` stalls at most 3 cycles per 11-cycle window, while the emitter needs only 3 beats per 10-cycle CALC period, leaving 7 cycles of slack per group; the measured 303 cycles on all stalled frames is identical to the no-stall baseline, i.e. **the CALC freeze branch (line 243 `!calc_bank_busy` false) was never sustained in simulation**, and the "both banks full then release / reset while frozen" corner is untested. Static trace says it is correct, but recommend a directed test before citing OVL: (1) hold `out_ready=0` for `>= 2*CALC_per_group` cycles after the first `out_valid` (forces both banks full and CALC frozen for many cycles), then release with intermittent ready; check all 90 outputs in order, stall stability, and 1-cycle `done`; (2) assert `rst_n=0` while frozen with both `full` bits set, then load/start a new frame; (3) hold `out_ready=0` through the final beat, then release and check `busy/done/out_valid` on the final edge.

**Other notes (non-bugs):** `bank_last0/1` are 16-bit while `emit_p` needs only 2 bits (`P_OC=3`) — trivial area, harmless unsigned compare (line 216); `full` is hard-coded 2 banks (by design); the same inherited `always @(*)` sensitivity caveat (F2, 1x1x1 kernel) applies to the `accA/accB` output mux; `full` bit writes and `emit_busy` multi-path NBAs rely on the mutual-exclusion invariants above — consider adding a comment to that effect for future maintainers. No handshake, ordering, freeze, reset, or done-pulse bug found.

**Verdict:** PASS-with-notes (10/10 passing; static review clean; freeze corner untested).

---

## 3. Cross-cutting synthesizability summary

| Check | P_OC1/2/3 | TK2/TK3/TK5/TK9/P_OC2_TK2 | P_OC3_TK2_OVL |
| --- | --- | --- | --- |
| Signed 8x8 -> 16 -> 32 accumulation | `prod_c` 16-bit signed exact; sign-extend into 32-bit `acc` (83/148) | `prod_c` 16-bit signed exact; `sum_c` 32-bit signed add (108–109); `acc` 32-bit (171) | same tree (130–131), bank write 244–256 (32-bit) |
| Latch risk in comb `always @(*)` | none (all branches/loops fully assign; synthesis reports show no latch cells) | none statically (all `p`/`j` lanes assigned; `P_K>=1, P_OC>=1` contract) | none statically (same tree + all outputs assigned: `out_data_c` 139–142, `active_c` 135–137) |
| Out-of-range array index guards | `xpos_c>=0` (74), load bounds (137/140) | `tj<NTAPS` + spatial bounds (86) and `tj<NTAPS && oc_i<OUT_C` (98) before `xmem`/`wmem` access; load bounds 160/163 | same guards 108/120; load bounds 202/205 |
| Simulation-only constructs | none | none | none |
| Integer loop vars / counters | 7x32-bit `integer` counters (inherited F5) | + `tbase`, `ic`; `j,p,ps` loop ints; `kyj,kxj,tj,xy_i,xw_i,xpos_c,oc_i,wpos_c` 32-bit intermediates | same + `calc_left, emit_left, emit_bank, emit_p, calc_bank, full, calc_active, emit_busy, bank_last0/1`; all `integer` counters 32-bit |
| Combinational depth risk | 1 mult + 1 add (MET, slack +2.27..+2.47 ns) | 1 mult + serial `P_K`-deep 32-bit add chain per channel; `P_K*P_OC` wmem reads; P_K=9 -> 27 mults + 9-deep chain (untested in synthesis) | 1 mult + 2-deep chain + bank mux/enable + `full` freeze decode (untested in synthesis) |
| Synthesis artifacts present? | YES (`dse_P_OC1/2/3`: `summary.json`, `summary.csv`, `run_manifest.json`, area/gates/timing reports, all timing MET) | NO — `dse_P_OC*_TK*/` and `dse_P_OC2_TK2/` contain only `frame_cycles.txt` | NO — `dse_P_OC3_TK2_OVL/` contains only `frame_cycles.txt` |

Inherited from the baseline audit and still applicable: F2 (`always @(*)` relying on unpacked-array word sensitivity for a degenerate 1x1x1 kernel; not in C01–C10), F5 (32-bit `integer` counters/address arithmetic -> excess flops and critical-path width), F6 (context-determined signed multiply — exact, readability only), F8 (`P_OC>=1` contract; here also `P_K>=1`), F9 (`out_data` not gated when `out_valid=0`, spec-permitted), F10 (extra load bounds guard is correct).

Data integrity: every `sim_<cfg>/sim.log` shows `file: src/conv_accel.v ... errors: 0, warnings: 0`, 10 `[PASS]` lines, 0 `[FAIL]` lines, and `ALL TEST CASES PASSED (10/10)`. The only warnings in the logs come from the fixed testbench (`sim/conv_accel_tb.sv` `BNDMEM` on C07 line 345 and `DSEMEL` semantic notice) and are not RTL issues. Source mtimes precede their sim-log mtimes for all variants, and the frame-cycle fingerprints (1710/1170/630/390/270/210/150/690/303) uniquely match each variant's `P_OC`/`P_K` parameters, confirming each log was produced from its config RTL.

---

## 4. Findings and suggested fixes

Real RTL functional bugs found: **none** (0 blockers, 0 majors). Summary of notes/suggested fixes:

| ID | Severity | Location | Finding | Suggested fix |
| --- | --- | --- | --- | --- |
| V1 | MINOR (doc) | `P_OC3_TK9/conv_accel.v:10`, `P_OC2_TK2/conv_accel.v:10` | Header comment still says "default 2*3 = 6 multipliers"; actual defaults are 9*3=27 and 2*2=4. | Update comment text (or express as `P_OC*P_K` without hard-coded numbers, as TK3/TK5 do). |
| V2 | MINOR (coverage) | `P_OC3_TK2_OVL/conv_accel.v:243` (and 150, 218/263, 286–291) | CALC bank-busy freeze path is not exercised by C01–C10 (all stalled frames still complete in 303 cycles = zero freezes). Handshake/ordering/freeze logic verified only by static trace. | Add directed TB (separate, keep public TB untouched): sustained `out_ready=0` for >= 2*CALC/group cycles to fill both banks and freeze CALC, then release; reset while frozen; final-beat stall release. |
| V3 | NOTE (perf/timing) | TK variants `conv_accel.v:97–111`, OVL `97–133` | `sum_c[p]` accumulation is a serial `P_K`-deep chain per channel (5-deep at P_K=5, 9-deep at P_K=9) with 15/27 multipliers in one cycle; 10 ns timing may fail for TK5/TK9. | If synthesizing these variants for the report, use a balanced adder tree for `sum_c` (or register/pipeline taps); otherwise label TK*/OVL as simulation-only/front-end estimates. |
| V4 | NOTE (DSE artifacts) | `dse_P_OC3_TK*/`, `dse_P_OC2_TK2/`, `dse_P_OC3_TK2_OVL/` | Only `frame_cycles.txt` present; no `summary.json` / `summary.csv` / `run_manifest.json` / area-timing reports for the six TK/OVL variants (only P_OC1/2/3 are fully synthesized, all timing MET). | Complete synthesis for any variant cited in the experiment report; pass `--param P_OC=N --param P_K=M` so `architecture_params` is recorded (see baseline F1/F4). |
| V5 | NOTE (inherited) | all variants | Baseline notes F2 (1x1x1 kernel `@*` sensitivity), F5 (32-bit integer counters), F6 (signed multiply readability), F8 (`P_OC>=1`/`P_K>=1` contract), F9 (`out_data` when `out_valid=0`). | Carry forward as documented in `audit_report.md`; no functional change required. |
| V6 | NOTE (evidence) | `P_OC3_TK2_OVL/conv_accel.v:216, 286–291` | `bank_last0/1` 16-bit while `P_OC` needs 2 bits; 1-cycle bubble when CALC completes on the same edge EMIT finishes, and no overlap gain for single-CALC-cycle groups (C01 stays 8 cycles). | Optional: narrow `bank_last` width for area; document the bubble/cadence behavior in the report as an expected scheduling property, not a bug. |

---

## 5. Conclusion

All 9 requested variants (`P_OC1`, `P_OC2`, `P_OC3`, `P_OC3_TK2`, `P_OC3_TK3`, `P_OC3_TK5`, `P_OC3_TK9`, `P_OC2_TK2`, `P_OC3_TK2_OVL`) were present and each has a passing full-suite log (`ALL TEST CASES PASSED (10/10)`, 0 errors/warnings on the RTL). Cycle counts match the closed-form cost model in every case: `1710, 1170, 630, 390, 270, 210, 150, 690` for the non-overlapped variants (`Σ_pixels Σ_groups (IN_C*ceil(NTAPS/P_K) + active_c)`) and `303` for the overlapped OVL variant (`NGROUPS*CALC + active_last = 30*10 + 3`). The `P_OC2`/`P_OC3` clones differ from `P_OC1` only at line 19; the TK variants are a single clean parameterized tap-parallel refactor with correct masking/loop-exit for non-divisible `K_H*K_W` (9/2, 4/3, 6/5, 2/3, etc.); the OVL variant's double-buffer bookkeeping, ordering, freeze, reset-cancel and done-pulse logic are sound by static trace, with the freeze corner flagged as untested. No SUSPECT variants; remaining items are documentation (stale comments in TK9/P_OC2_TK2), test coverage (OVL freeze test), and pending synthesis artifacts/timing for the six TK/OVL variants.

---

## Post-audit addendum (2026-12-16, appended at final packaging)

This addendum records the state after the audit snapshot above; the audit body is kept as written.

- V3/V4 are resolved observationally: all six TK/OVL variants were synthesized with Genus/GPDK045 at 10 ns and are
  timing-MET (P_OC3_TK2 slack +0.521 ns, P_OC3_TK3 +0.002 ns, P_OC3_TK5 +0.000 ns, P_OC3_TK9 +0.000 ns,
  P_OC2_TK2 +0.005 ns, P_OC3_TK2_OVL +0.023 ns; areas 30,123.4 / 39,591.9 / 58,228.1 / 95,090.1 / 25,149.5 /
  33,151.4 um^2). Complete `dse_<cfg>/` archives exist for all 9 configurations, with 10/10-passing sim logs.
- V1 (stale header comment "default 2*3 = 6 multipliers" in P_OC3_TK9 and P_OC2_TK2) remains in the frozen RTL
  snapshots; we kept the RTL files byte-identical to the simulated/synthesized versions rather than editing comments
  after synthesis. The actual defaults (P_OC3_TK9: 3x9=27; P_OC2_TK2: 2x2=4) are correctly described in the report.
- V2 (OVL CALC bank-busy freeze path not exercised by the public 10-case suite) remains an untested corner in the
  public testbench; it is unchanged and documented, no functional failure was observed.
- V5/V6 remain as NOTE-level documentation observations. All 9 variants passed the full 10/10 suite.
