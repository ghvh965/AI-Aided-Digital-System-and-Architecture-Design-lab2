# Lab 2-2 (conv_accel) Cycle-Count Model Note

Scope: verified analytic cycle model for the `lab2_2` DSE configurations, derived from RTL and checked against every `[FRAME]` line in `results/lab2_2/sim_<cfg>/sim.log`. Local-only; no lab/result files modified. Reproducible helper: `report/notes/cycle_model.py`.

Configurations covered (all 9 with logs present):

| Config | P_OC | P_K | Structure |
|---|---:|---:|---|
| P_OC1 | 1 | 1 | IDLE/CALC/EMIT FSM, one MAC channel-group per cycle |
| P_OC2 | 2 | 1 | same FSM |
| P_OC3 | 3 | 1 | same FSM |
| P_OC3_TK2 | 3 | 2 | same FSM, P_K kernel taps per CALC cycle |
| P_OC3_TK3 | 3 | 3 | same FSM |
| P_OC3_TK5 | 3 | 5 | same FSM |
| P_OC3_TK9 | 3 | 9 | same FSM |
| P_OC2_TK2 | 2 | 2 | same FSM |
| P_OC3_TK2_OVL | 3 | 2 | double-buffered (ping-pong) accumulator banks: EMIT overlaps CALC |

Pending: none (TK9, P_OC2_TK2 and OVL logs appeared before the note was finalized).

---

## 1. Timing derivation from RTL and testbench

### 1.1 Output geometry and ordering
```
OUT_H = (IN_H + 2*PAD - K_H)/STRIDE + 1
OUT_W = (IN_W + 2*PAD - K_W)/STRIDE + 1
S     = OUT_H * OUT_W                    (spatial positions)
```
Outputs are delivered in `[oy][ox][oc]` order, `oc` fastest, so each spatial position `(oy,ox)` produces `OUT_C` results.

### 1.2 Non-overlapped FSM (`P_OC*`, `P_OC*_TK*`)
From `configs/lab2_2/P_OC1/conv_accel.v` (and identical structure in the other non-OVL variants):

- **Start edge (edge 0):** `S_IDLE` with `start=1` sets `busy_r=1`, `state=S_CALC`, clears accumulator and loop indices. No extra startup cycle.
- **CALC:** Every subsequent rising edge while in `S_CALC` performs one accumulation step (`acc[ps] <= acc[ps] + prod/sum`) and advances the loop index. Indices run over `ic = 0..IN_C-1` and kernel taps. On the last edge of the group (`ic==IN_C-1` and last tap/tap-tile) the same edge that performs the final accumulation also sets `state <= S_EMIT` and `emit_p <= 0`. Therefore `out_valid` (`state==S_EMIT`) is already high in the cycle immediately after the last CALC edge: **zero CALC→EMIT bubble**.
- **Kernel tap tiling (`P_K`):** `tbase` increments by `P_K`; the group finishes on the edge where `tbase + P_K >= K_H*K_W`. Taps with `tj >= NTAPS` are masked to zero. Thus the number of tap steps per input channel is `ceil(K_H*K_W / P_K)`. For `P_K=1` this is exactly `K_H*K_W`.
  ```
  CALC_cycles_per_group = IN_C * ceil(K_H*K_W / P_K)
  ```
- **EMIT:** `out_valid=1` while in `S_EMIT`. On each rising edge with `out_ready=1` one result is transferred (`emit_p` advances). The last active result of the group transfers on an edge that also clears accumulators, advances `oc_base`/`ox`/`oy`, and returns to `S_CALC` for the next group. **Zero EMIT→CALC bubble** between groups. Output channels are grouped by `P_OC`:
  ```
  G = ceil(OUT_C / P_OC)                    groups per spatial position
  active(g) = min(P_OC, OUT_C - g*P_OC)     channels emitted in group g
  sum_g active(g) = OUT_C                   total EMIT cycles per spatial position (out_ready=1)
  ```
  On the final group of the final spatial position, the last handshake edge clears `busy_r` and raises `done_r` for one cycle.
- The testbench `run_frame` reports `cycle+1`, where `cycle` is its loop index starting at 0 after the `start` rising edge. A handshake detected in iteration `c` occurs on the rising edge `c+1`. Because the DUT leaves `S_CALC` on the `start` edge itself and has no bubbles between states, the reported count equals the number of clock periods from the start-accept edge (edge 0) to the last handshake edge, i.e. **the edge-index difference; there is no `+1` constant offset**.

### 1.3 Master formula (non-OVL)
```
T_ideal(S, OUT_C, IN_C, K, P_OC, P_K)
  = S * [ G * IN_C * ceil(K_H*K_W / P_K) + OUT_C ]
  = OUT_H * OUT_W * ( ceil(OUT_C/P_OC) * IN_C * ceil(K_H*K_W/P_K) + OUT_C )
```
For `P_K=1` variants, `ceil(K_H*K_W/1) = K_H*K_W`.

Breakdown per spatial position: `G` groups × `CALC_cycles_per_group` CALC edges + `OUT_C` EMIT edges = `G*IN_C*ceil(NTAPS/P_K) + OUT_C`. Multiply by `S`.

### 1.4 Fit to measured P_OC1 numbers (all 10 cases, ideal/ready=1 frames)

| Case | Dimensions (IN_H×IN_W×IN_C, OUT_C, K, STRIDE/PAD) | OUT_H×OUT_W → S | G | CALC/group | Formula `S*(G*CALC+OUT_C)` | Measured | Δ |
|---|---|---|---:|---:|---:|---:|---:|
| C01 | 2×3×1, OUT_C=1, K=1×2, 1/0 | 2×2 → 4 | 1 | 1×2=2 | 4×(2+1)=**12** | 12 | 0 |
| C02 | 2×2×8, OUT_C=2, K=2×2, 1/0 | 1×1 → 1 | 2 | 8×4=32 | 1×(2×32+2)=**66** | 66 | 0 |
| C03 | 5×6×2, OUT_C=3, K=3×3, 1/1 | 5×6 → 30 | 3 | 2×9=18 | 30×(3×18+3)=**1710** (ideal); bp 1973 | 1973 | bp +263 (Sec. 4) |
| C04 | 4×6×3, OUT_C=2, K=2×3, 2/1 | 3×3 → 9 | 2 | 3×6=18 | 9×(2×18+2)=**342** | 342 | 0 |
| C05 f1 | 3×4×2, OUT_C=2, K=2×2, 1/0 | 2×3 → 6 | 2 | 2×4=8 | abort during stall after 2/12 outputs | `reset during a stall after 2/12 outputs` | n/a |
| C05 f2 | same | 6 | 2 | 8 | 6×(2×8+2)=**108** | 108 | 0 |
| C06 | same as C03 | 30 | 3 | 18 | **1710** (ideal); bp 1973 | 1973 | bp +263 |
| C07 f1 | same as C03 | 30 | 3 | 18 | **1710** (ideal); bp 1973 | 1973 | bp +263 |
| C07 f2 | same as C03, no bp | 30 | 3 | 18 | **1710** | 1710 | 0 |
| C08 | same as C03 | 30 | 3 | 18 | **1710** | 1710 | 0 |
| C09 | same as C03 | 30 | 3 | 18 | **1710** | 1710 | 0 |
| C10 f1/f2 | same as C03 | 30 | 3 | 18 | **1710** | 1710/1710 | 0 |

For the TK variants, same formula on C03/C06/C07 dimensions (`S=30, OUT_C=3, P_OC=3 → G=1, IN_C=2`):
- `P_K=2`: `CALC=2*ceil(9/2)=10` → `30*(10+3)=390` (measured 390)
- `P_K=3`: `CALC=2*3=6` → `30*(6+3)=270` (measured 270)
- `P_K=5`: `CALC=2*2=4` → `30*(4+3)=210` (measured 210)
- `P_K=9`: `CALC=2*1=2` → `30*(2+3)=150` (measured 150)
- `P_OC2_TK2` (`G=ceil(3/2)=2`): `CALC=10` → `30*(2*10+3)=690` (measured 690)

### 1.5 Overlap variant (`P_OC3_TK2_OVL`)
Different structure (`configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v`): two accumulator banks A/B; a group is computed into bank `k mod 2`; EMIT runs concurrently from the other bank. A CALC step is skipped (frozen) only if the target bank is still full (pending/being emitted). EMIT starts on the cycle after a bank is filled (shortcut when EMIT idle and bank matches) or from the idle `else` branch.

With `out_ready=1` (and also for the TB backpressure frames here):
- `Cg = IN_C * ceil(K_H*K_W / P_K)` CALC cycles per group; `Eg(active)` EMIT handshakes.
- If `Cg > max active channels` (`Eg`), CALC runs back-to-back with no stalls; every group except the last overlaps its EMIT with the next group's CALC:
  ```
  T_OVL = NGROUPS * Cg + active_last,   NGROUPS = OUT_H*OUT_W*ceil(OUT_C/P_OC)
  ```
  The final bank's EMIT cannot overlap anything, so only its `active_last = OUT_C - (G-1)*P_OC` handshake cycles are exposed.
- For the uniform C09/C10 shape: `NGROUPS=30, Cg=2*ceil(9/2)=10, active_last=3` → `30*10+3 = 303` (measured 303). Compare non-OVL `P_OC3_TK2`: `390`; saving = `(NGROUPS-1)*Eg = 29*3 = 87` cycles (EMIT of groups 0..28 hidden).
- C05 f2: `NGROUPS=6, Cg=2*ceil(4/2)=4, active_last=2` → `6*4+2=26` (measured 26).
- C04: `NGROUPS=9, Cg=3*ceil(6/2)=9, active_last=2` → `9*9+2=83` (measured 83).
- C02: `NGROUPS=1, Cg=8*2=16, active_last=2` → `18` (measured 18).
- C01 corner case: `Cg=1, Eg=1` (`Cg == Eg`, `OUT_C=1, P_K=2, K=1x2`): the no-bubble shortcut misses because EMIT is still busy finishing the previous group on the edge the next group completes; one idle cycle is inserted per group, so `NGROUPS*(Cg+Eg) = 4*(1+1) = 8` (measured 8). This is the only tested case with `Cg <= Eg`; for `Cg > Eg` the formula above holds.

---

## 2. Prediction vs measurement for all available configs (DSE metric)

DSE metric (per `DSE_AREA.md`): average of C09 frame 1, C10 frame 1, C10 frame 2; `out_ready=1`; start-accept edge = beat 0, counted to last output handshake (no load/reset/idle time). All these frames have the C03 dimensions `IN=5×6×2, OUT_C=3, K=3×3, S=30`.

Prediction: non-OVL `T = 30*(ceil(3/P_OC)*2*ceil(9/P_K) + 3)`; OVL `T = 30*10 + 3 = 303`.

| Config | Model | Predicted | Measured C09f1 | C10f1 | C10f2 | Measured avg | Δ (avg−pred) |
|---|---|---:|---:|---:|---:|---:|---:|
| P_OC1 | non-OVL, P_OC=1,P_K=1 | 30*(3*18+3)=1710 | 1710 | 1710 | 1710 | 1710.0 | 0 |
| P_OC2 | non-OVL, P_OC=2,P_K=1 | 30*(2*18+3)=1170 | 1170 | 1170 | 1170 | 1170.0 | 0 |
| P_OC3 | non-OVL, P_OC=3,P_K=1 | 30*(1*18+3)=630 | 630 | 630 | 630 | 630.0 | 0 |
| P_OC3_TK2 | non-OVL, P_OC=3,P_K=2 | 30*(1*10+3)=390 | 390 | 390 | 390 | 390.0 | 0 |
| P_OC3_TK3 | non-OVL, P_OC=3,P_K=3 | 30*(1*6+3)=270 | 270 | 270 | 270 | 270.0 | 0 |
| P_OC3_TK5 | non-OVL, P_OC=3,P_K=5 | 30*(1*4+3)=210 | 210 | 210 | 210 | 210.0 | 0 |
| P_OC3_TK9 | non-OVL, P_OC=3,P_K=9 | 30*(1*2+3)=150 | 150 | 150 | 150 | 150.0 | 0 |
| P_OC2_TK2 | non-OVL, P_OC=2,P_K=2 | 30*(2*10+3)=690 | 690 | 690 | 690 | 690.0 | 0 |
| P_OC3_TK2_OVL | ping-pong overlay, P_OC=3,P_K=2 | 30*10+3=303 | 303 | 303 | 303 | 303.0 | 0 |

**No delta > 2 cycles anywhere; every delta is exactly 0.** The OVL variant is not a mismatch: it has a different structure (double-buffered banks with EMIT/CALC overlap), so its non-overlapped formula `30*(10+3)=390` does not apply; the overlapped formula `NGROUPS*Cg + active_last = 303` reproduces it exactly. C09/C10 frames are all `out_ready=1`, so data values (seeds) do not affect cycle counts; frame 2 reloads weights/inputs between frames (`C10`) but loading is excluded and the FSM starts identically each frame, so all three frames are equal for every config.

Cycle-accurate cross-check: `cycle_model.py` implements the exact FSM and TB `out_ready` driver and matches **all** logged `[FRAME]` counts (including backpressure frames and the C05 abort line) across all 9 configs.

---

## 3. Appendix: all 10 cases' frame cycles per config (parsed from logs)

`sim.log` files: `results/lab2_2/sim_<cfg>/sim.log`.

| Case | Frame | P_OC1 | P_OC2 | P_OC3 | P_OC3_TK2 | P_OC3_TK3 | P_OC3_TK5 | P_OC3_TK9 | P_OC2_TK2 | P_OC3_TK2_OVL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C01 | 1 | 12 | 12 | 12 | 8 | 8 | 8 | 8 | 8 | 8 |
| C02 | 1 | 66 | 34 | 34 | 18 | 18 | 10 | 10 | 18 | 18 |
| C03 | 1 | 1973 | 1324 | 666 | 415 | 336 | 264 | 171 | 703 | 303 |
| C03 | 2 | 1973 | 1324 | 666 | 415 | 336 | 264 | 171 | 703 | 303 |
| C04 | 1 | 342 | 180 | 180 | 99 | 72 | 72 | 45 | 99 | 83 |
| C04 | 2 | 342 | 180 | 180 | 99 | 72 | 72 | 45 | 99 | 83 |
| C05 | 1 | reset during a stall after 2/12 outputs | same | same | same | same | same | same | same | same |
| C05 | 2 | 108 | 60 | 60 | 36 | 36 | 24 | 24 | 36 | 26 |
| C06 | 1 | 1973 | 1324 | 666 | 415 | 336 | 264 | 171 | 703 | 303 |
| C06 | 2 | 1973 | 1324 | 666 | 415 | 336 | 264 | 171 | 703 | 303 |
| C07 | 1 | 1973 | 1324 | 666 | 415 | 336 | 264 | 171 | 703 | 303 |
| C07 | 2 | 1710 | 1170 | 630 | 390 | 270 | 210 | 150 | 690 | 303 |
| C08 | 1 | 1710 | 1170 | 630 | 390 | 270 | 210 | 150 | 690 | 303 |
| C09 | 1 | 1710 | 1170 | 630 | 390 | 270 | 210 | 150 | 690 | 303 |
| C10 | 1 | 1710 | 1170 | 630 | 390 | 270 | 210 | 150 | 690 | 303 |
| C10 | 2 | 1710 | 1170 | 630 | 390 | 270 | 210 | 150 | 690 | 303 |

Every config log ends with `ALL TEST CASES PASSED (10/10)`.

---

## 4. Backpressure frames (C03/C06/C07) and abort (C05)

### 4.1 Testbench ready pattern
From `conv_accel_tb.sv` `run_frame(backpressure, probe_busy, abort_frame)` for C03/C06/C07 (`backpressure=1`, `stall_after=0`, `first_stall=3`):

```
out_ready = (received < stall_after)
            || ((first_stall == 0) && (!backpressure || (cycle % 11 >= 3)))
```
- While `first_stall > 0`, `out_ready=0`. Each cycle where `out_valid=1 && out_ready=0` decrements `first_stall`. Thus the **first presented result is held for 3 extra cycles** (3 forced initial stall cycles).
- Once `first_stall == 0`, `out_ready` is a periodic function of the TB loop index `c`: **not ready for `c mod 11 ∈ {0,1,2}` (3 of 11 cycles), ready for `c mod 11 ∈ {3..10}`**. `out_ready` keeps toggling even when `out_valid=0`; stalls only occur when an output is actually pending (`out_valid=1 && out_ready=0`).
- Probe-busy writes/start pulses in C04 do not affect timing: while `busy=1` the DUT ignores `start`/`load_we` (S_IDLE load/start branches not reachable; `S_CALC`/`S_EMIT` ignore them), so C04 frame 1 (`probe_busy=1`) equals frame 2.

### 4.2 Non-overlap mechanism and numbers
In the non-OVL FSM, EMIT has no overlap with CALC: while `out_valid=1 && out_ready=0`, state stays `S_EMIT`, `emit_p` and `out_data` hold, and the next group's CALC cannot start. Each stall cycle therefore extends the frame by exactly 1:
```
T_bp = T_ideal + N_stall,   N_stall = 3 (initial) + N_periodic
```
Because `out_valid` is held during a stall, a pending output presented at residue 0, 1, or 2 waits 3, 2, or 1 cycles and handshakes at residue 3; if presented at residue ≥3 it handshakes immediately. Within a group, successive outputs occupy consecutive cycles (advance residue by +1). Between groups, the next group's first output is attempted `CALC+1` cycles after the previous group's last handshake (`c_first = c_last + CALC + 1`), so its residue advances by `(CALC+1) mod 11`. This deterministic residue map settles into a short periodic/fixed pattern, which is why inflation depends strongly on `CALC mod 11` rather than just on the number of outputs:

| Config | T_ideal | T_bp (C03/C06/C07) | Δ=T_bp−T_ideal | Initial stall cycles | Periodic stall cycles | Stalled groups / total groups | Notes (residue map) |
|---|---:|---:|---:|---:|---:|---:|---|
| P_OC1 | 1710 | 1973 | +263 | 3 | 260 | 87/90 | `CALC+1=19≡8 mod 11`; steady fixed point: first attempt at residue 0, 3 stalls, handshake at 3 → 3 stalls/group; 86 groups ×3 + 1 group ×2 = 260 |
| P_OC2 | 1170 | 1324 | +154 | 3 | 151 | 60/60 | groups alternate active 2/1; stalls 3 (31 groups) or 2 (29 groups) → 31×3+29×2=151 |
| P_OC3 | 630 | 666 | +36 | 3 | 33 | 30/30 | active 3; fixed point first handshake at residue 3 (outputs at 3,4,5), next group attempt at `5+8≡2` → 1 stall→residue 3; 28×1 + transient 2 + 3 = 33 |
| P_OC3_TK2 | 390 | 415 | +25 | 3 | 22 | 8/30 | `CALC=10 → Δ=0 mod 11`; phase preserved across groups; 7 groups ×3 + 1 group ×1 = 22 |
| P_OC3_TK3 | 270 | 336 | +66 | 3 | 63 | 30/30 | `CALC=6 → Δ=7 mod 11`; steady ~2 stalls/group: 27×2 + 3×3 = 63 |
| P_OC3_TK5 | 210 | 264 | +54 | 3 | 51 | 17/30 | `CALC=4 → Δ=5 mod 11`; 17 groups ×3 = 51 |
| P_OC3_TK9 | 150 | 171 | +21 | 3 | 18 | 15/30 | `CALC=2 → Δ=3 mod 11`; 13×1 + 1×2 + 1×3 = 18 |
| P_OC2_TK2 | 690 | 703 | +13 | 3 | 10 | 4/60 | `CALC=10 → Δ=0`, alternating active 2/1 drifts slowly into bad residues; 3×3 + 1×1 = 10 |
| P_OC3_TK2_OVL | 303 | 303 | **0** | 3 (on EMIT) | 28 (on EMIT) | n/a (overlapped) | CALC freeze cycles = **0**; see below |

Representative observed numbers: P_OC1 C03 frame 1/2 = 1973; P_OC2 = 1324; P_OC3 = 666; TK2 = 415; TK3 = 336; TK5 = 264; TK9 = 171; P_OC2_TK2 = 703; OVL = 303.

Frames with `backpressure=0` (C07 frame 2, and C08/C09/C10) equal `T_ideal` exactly (e.g., P_OC1 C07 f2 = 1710 vs C07 f1 = 1973). C03 and C06 run both frames with backpressure, so frames 1 and 2 are both inflated; C06 uses zero data in frame 2 but cycle counts are data-independent. C03/C06/C07 frames share identical dimensions and TB ready schedule, so all backpressured frames have the same count per config.

### 4.3 Why OVL shows zero inflation under backpressure
In `P_OC3_TK2_OVL`, CALC and EMIT work on separate banks. Although the TB still inserts 3 initial + 28 periodic stall cycles on the EMIT side during C03/C06/C07, the CALC engine never freezes: a bank is reused only two groups later (`2*Cg = 20` cycles for C09/C10 dims), while an EMIT group needs at most 3 handshakes plus its stalls, which finishes well before that. The frame end is determined by the final group's CALC completion (edge 300) followed by its 3 un-stalled outputs, presented at TB loop indices 300, 301, 302 (residues 3, 4, 5 mod 11, all ready) and handshaking on edges 301, 302, 303, so the last handshake remains at edge 303. Hence measured C03/C06/C07 frames are also 303, identical to the ideal value. (In the cycle-accurate model, `calc_freeze=0` confirms this.)

### 4.4 C05 frame 1 abort
C05 runs `run_frame(backpressure=1, probe_busy=0, abort_frame=1)` for frame 1: `stall_after=2`, `first_stall=3`. `out_ready = (received < 2) || ...`, so the first two results transfer (received=2), then `out_ready` is forced 0 with `first_stall=3`. The third result stalls; after 3 stalled cycles `first_stall` reaches 0 and the testbench calls `reset_core()` (`rst_n=0` for 2 edges) and prints
`[FRAME] C05 frame 1: reset during a stall after 2/12 outputs` (no cycle count is reported; the frame is cancelled, not completed). Frame 2 runs normally with `backpressure=0` and matches the formula (`P_OC1` 108, `P_OC2`/`P_OC3` 60, `TK2`/`TK3` 36, `TK5`/`TK9` 24, `P_OC2_TK2` 36, `OVL` 26).

---

## 5. Reproduction

```sh
cd C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab
python report/notes/cycle_model.py
```
The script parses all `results/lab2_2/sim_<cfg>/sim.log` files, checks the closed-form ideal formula and a cycle-accurate FSM+TB model against every frame, and prints `ALL LOGGED FRAMES MATCH MODEL: True`. No git commands were run and no lab/result files were modified; only this note and `report/notes/cycle_model.py` were written.
