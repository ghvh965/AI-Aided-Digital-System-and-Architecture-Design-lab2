# Hidden/Exotic Parameter Verification Report — lab2_2 `conv_accel.v` (P_OC=1)

**Date:** 2026-12-16 (node xrun runs completed 13:36 UTC)
**Verdict:** **PASS — 8/8 hidden cases passed (7 required exotic parameter sets + 1 backpressure variant). No DUT bug found.**

## 1. DUT under test

| Item | Value |
| --- | --- |
| Local RTL | `results\lab2_2\rtl_P_OC1\conv_accel.v` |
| SHA-256 | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` |
| Identity check | Same SHA-256 as `lab2\lab2_2\src\conv_accel.v` and as the copy uploaded to node `~/vfy_hidden22/conv_accel.v` |
| P_OC | `1` (module default, also passed explicitly as `.P_OC(1)` in the testbench instance) |
| Simulator | Cadence Xcelium `xrun(64) 21.09-s013` on node `10.129.70.17:11136` (user `s2400012891`) |
| Node scratch | `~/vfy_hidden22/` (only location written on node) |
| Local output dir | `results\verify\hidden22\` |

Neither the local `lab2\lab2_2`, `lab2\lab2_1`, node `~/ai-design-2026/lab2/lab2_2`, nor lab2_1 was modified; no git commands were run. The DUT was tested strictly through its public port interface.

## 2. Hidden/exotic cases and results

Data formula (identical in SV `gen_val` and Python `golden.py`, seeds fixed):
`val(idx, seed) = ((idx*37 + seed*11) % 251) - 125`, with `SEED_X=3` for inputs and `SEED_W=7` for weights.
Load order: weights `0..NUM_W-1`, then inputs `0..NUM_X-1`; `out_ready=1` throughout unless `BP=1`.

| Case | IN_H | IN_W | IN_C | OUT_C | K_H | K_W | STRIDE | PAD | OUT_H×OUT_W | NUM_OUT | Cycles | Stalls | TB `[RESULT]` | Golden check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| a_1x1x1 (degenerate 1×1×1) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1×1 | 1 | 2 | 0 | PASS | PASS |
| b_1d_row (single-row image, 1D kernel) | 1 | 4 | 1 | 1 | 1 | 3 | 1 | 0 | 1×2 | 2 | 8 | 0 | PASS | PASS |
| c_stride3 (stride 3 > kernel 2) | 3 | 3 | 1 | 1 | 2 | 2 | 3 | 0 | 1×1 | 1 | 5 | 0 | PASS | PASS |
| d_pad2_outc2 (PAD=2 ≥ input dims, OUT_C=2) | 2 | 2 | 1 | 2 | 1 | 1 | 1 | 2 | 6×6 | 72 | 144 | 0 | PASS | PASS |
| e_moderate (moderate PAD/stride1) | 4 | 4 | 2 | 2 | 3 | 3 | 1 | 1 | 4×4 | 32 | 608 | 0 | PASS | PASS |
| f_tall_kernel (K_H=3 > K_W=1, IN_C=4, stride 2) | 3 | 2 | 4 | 1 | 3 | 1 | 2 | 1 | 2×2 | 4 | 52 | 0 | PASS | PASS |
| g_outc3 (OUT_C=3, IN_C=1) | 2 | 3 | 1 | 3 | 2 | 2 | 1 | 0 | 1×2 | 6 | 30 | 0 | PASS | PASS |
| e_moderate_bp (bonus: same as e, out_ready stalls 2 of every 5 cycles) | 4 | 4 | 2 | 2 | 3 | 3 | 1 | 1 | 4×4 | 32 | 638 | 30 | PASS | PASS |

**Total: 8 passed, 0 failed.** No value mismatches, no protocol errors, no X/Z on `out_valid`, no timeouts.

### Expected vs got (all beats matched exactly)

- **a_1x1x1**: expected/got `4416` (= X[0]·W[0] = (-92)·(-48)).
- **b_1d_row**: expected/got `4553 3332`.
- **c_stride3**: expected/got `9043`.
- **d_pad2_outc2** (72 beats; only oy=2,3 and ox=2,3 have valid taps since PAD=2 ≥ IN=2, rest all-zero):
  `0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 4416 1012 2640 605 0 0 0 0 0 0 0 0 864 198 -912 -209 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0`
- **e_moderate** (32 beats): `6824 16568 24447 -28932 -31391 -382 -11197 39111 10681 6576 -11915 -23430 -25907 26159 340 1108 7907 -10046 -1117 -12822 -22388 29488 10818 1754 -2651 -6351 -11202 -6686 -14682 11221 12592 -15804`
- **f_tall_kernel**: expected/got `0 -6078 0 -8639` (oy=0/1, ox=0 are 0 because ix = ox*2 - 1 = -1 is out of range; nonzero on ox=1).
- **g_outc3**: expected/got `9043 -6633 5803 10153 -11480 13573` (oc fastest).
- **e_moderate_bp**: identical value sequence to e_moderate, with 30 stall cycles inserted; 32/32 beats matched.

Per-beat DUT values (signed decimal + hex) are in `logs/<case>.log` (`[BEAT]` lines) and concatenated in `run.log`.

## 3. Testbench (`tb_hidden.sv`) notes

- Self-contained SystemVerilog TB driving only public ports (`clk`, `rst_n`, `load_we`, `load_sel`, `load_addr`, `load_data`, `start`, `busy`, `done`, `out_valid`, `out_ready`, `out_data`), modeled on the public TB's negedge-drive / sample-1ns-before-posedge / check-1ns-after-posedge discipline.
- Compile-time configuration via preprocessor macros (`-define P_IN_H=...` etc.): `P_IN_H, P_IN_W, P_IN_C, P_OUT_C, P_K_H, P_K_W, P_STRIDE, P_PAD, P_SEED_X, P_SEED_W`; `P_OC` hard-wired to 1. Defaults = public C03 dimensions.
- Sequence per case: 2 reset edges → load all weights then all inputs via `load_we/load_sel/load_addr/load_data` → 1-cycle `start` pulse → collect `NUM_OUT` beats in order with `out_ready=1` (or periodic 2-of-5 stall with `+bp`) → verify `done` one-cycle pulse and return to idle.
- Checks performed every cycle: `busy=1, done=0` during frame (pre-edge and post-edge); `out_valid` not X/Z; if stalled (`out_valid=1,out_ready=0`) then next cycle `out_valid=1` and `out_data` unchanged; after the last transfer edge `busy=0, done=1, out_valid=0`; `done` clears on the following edge; idle checks during reset/load/post-frame; 100000-cycle timeout; exactly `NUM_OUT` beats.
- Each accepted transfer prints `[BEAT] idx=<n> val=<signed> hex=<8hex>`; stalled valid cycles print `[STALL]` and are not counted as beats; final `[SUMMARY]` and `[RESULT] PASS/FAIL`.
- `xrun` compile of `conv_accel.v` and `tb_hidden.sv`: **0 errors, 0 warnings** (only the default `DSEMEL`/`DSEM2009` IEEE-1800-2009 notices).

## 4. Python golden model (`golden.py`) notes

- Implements the README exact signed cross-correlation untouched by DUT dataflow assumptions:
  `OUT_H = (IN_H + 2*PAD - K_H)//STRIDE + 1`, `OUT_W = (IN_W + 2*PAD - K_W)//STRIDE + 1`;
  `Y[oy][ox][oc] = sum_{ky,kx,ic} X[oy*STRIDE+ky-PAD][ox*STRIDE+kx-PAD][ic] * W[oc][ky][kx][ic]`, with out-of-range X indices contributing 0; output order `[oy][ox][oc]` (oc fastest).
- Same data generator as the TB: `gen_val(idx, seed) = ((idx*37 + seed*11) % 251) - 125`; Python's `%` is safe here because all operands are non-negative. All arithmetic is exact Python int (no overflow; max |accumulator| across these cases is ~4e4, far below 2^31−1).
- Self-tested against the README hand example `[[1,-2,3],[4,0,-1]]` × `[[2,-1]]` → `[4, -7, 8, 1]` (matched).
- Log checker parses `[CASE]` header (cross-checks all echoed DUT parameters/dims/counts/seeds against the requested case), every `[BEAT]` (checks sequential index, signed value, and hex equals `val & 0xFFFFFFFF`), `[ERROR]` lines, `[SUMMARY]`, and `[RESULT]`. On mismatch it reports beat index → `[oy][ox][oc]`, expected vs got (dec + hex), and the log line number. In this run it reported `ALL HIDDEN CASES PASSED`.

## 5. Findings

1. **No DUT bug found.** All 7 exotic parameter sets plus the backpressure variant produce exact golden-model outputs and obey the busy/done/out_valid/out_ready protocol.
2. **Lint F-05 / "always @(*) sensitivity" concern (degenerate 1×1×1):** case `a_1x1x1` exercises the worst case — only `xmem[0]`/`wmem[0]` exist, they are loaded while `oy/ox/ky/kx/ic` are all still 0, and there is a single CALC cycle. Under Xcelium 21.09 the `always @(*)` block re-evaluated correctly and produced `4416` (exact golden `X[0]*W[0]`). Note this validates Xcelium simulation semantics only; the lint recommendation to use `always_comb`/explicit sensitivity for cross-simulator portability still stands as a non-functional robustness note.
3. **Testbench-infra fix during development (not a DUT issue):** the first TB revision printed `[BEAT]` on every `out_valid=1` cycle, including stalled cycles with `out_ready=0`, so the first `e_moderate_bp` log contained duplicate beat indices and tripped the Python parser. The DUT itself had already passed all protocol checks in that run (`received=32, stalls=30, errors=0`). Fixed `tb_hidden.sv` to print `[BEAT]` only on actual handshakes and `[STALL]` on stall cycles; all 8 cases were then recompiled and re-run from scratch with the final TB (SHA-256 `e3c8c95dca3b155b7d36869cd1f0c56221ef7e0ee90a5a06b110bdad17f7e123`).

## 6. Reproduce commands

Local files were uploaded to node scratch:

```bash
ssh -p 11136 s2400012891@10.129.70.17 'mkdir -p ~/vfy_hidden22/logs'
scp -P 11136 conv_accel.v tb_hidden.sv golden.py run_cases.sh \
    s2400012891@10.129.70.17:~/vfy_hidden22/
```

(`conv_accel.v` uploaded = `results\lab2_2\rtl_P_OC1\conv_accel.v`, sha256 `760e008e...` verified on node.)

Run all cases on node (script sources `/etc/profile.d/eda.sh` and compiles/runs each case in its own `cases/<name>/` work dir):

```bash
ssh -p 11136 s2400012891@10.129.70.17 'bash ~/vfy_hidden22/run_cases.sh'
```

Equivalent single-case command (example `e_moderate_bp`):

```bash
cd ~/vfy_hidden22/cases/e_moderate_bp
source /etc/profile.d/eda.sh
xrun -64bit -sv -top tb_hidden \
  -define P_IN_H=4 -define P_IN_W=4 -define P_IN_C=2 -define P_OUT_C=2 \
  -define P_K_H=3 -define P_K_W=3 -define P_STRIDE=1 -define P_PAD=1 \
  -f files.f +bp -l run.log
```

Golden check after fetching `logs/` back locally:

```bash
python golden.py all logs
# or single case:
python golden.py check e_moderate_bp logs/e_moderate_bp.log
```

## 7. Files kept in `results\verify\hidden22\`

| File | Purpose |
| --- | --- |
| `tb_hidden.sv` | Parameterized hidden-case SystemVerilog testbench (final, sha256 `e3c8c95d...`) |
| `golden.py` | Python golden model + log parser/checker (`expected` / `check` / `all` subcommands) |
| `run_cases.sh` | Node-side runner for all 8 cases (per-case work dir, `-define` params, `+bp` for BP variant) |
| `run.log` | Combined xrun compile+simulation log for all 8 cases (8 × `[RESULT] PASS`) |
| `logs/<case>.log` | Per-case xrun compile+sim log (`a_1x1x1`, `b_1d_row`, `c_stride3`, `d_pad2_outc2`, `e_moderate`, `f_tall_kernel`, `g_outc3`, `e_moderate_bp`) |
| `hidden_report.md` | This report |
