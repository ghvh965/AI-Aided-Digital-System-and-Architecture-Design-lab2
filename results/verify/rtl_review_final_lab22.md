# Fresh Independent Adversarial RTL Review — Lab 2-2 `conv_accel` Final Submission

- Review time: 2026-12-16 21:31–21:38 (local workspace `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`).
- Scope: read-only review of the final submitted `lab2/lab2_2/src/conv_accel.v` (P_OC=1) against `lab2/lab2_2/README.md` (§1 computation rules, §2 interface/timing rules 1–5, §3 public TB, §4 deliverables) and `DSE_AREA.md`; brief review of the 8 DSE variants in `configs/lab2_2/`; hash/artifact consistency against `C:\Users\DELL\Downloads\lab2\lab2\lab2_2\`.
- Methods: (a) line-by-line static review and hash comparison; (b) independent in-memory Python cycle-accurate models of the P_OC1 RTL and of the `P_OC3_TK2_OVL` variant (no HDL simulator available locally; no files written except this report); (c) cross-check of real xrun and VCS logs, synthesis summaries/manifests, and submission-package hashes.
- Workspace snapshot note: during this review the submission was being repackaged concurrently. At 21:30 `submission/Lab2_Report_teamXX*` was replaced by `submission/Lab2_Report_team12/` + `Lab2_Report_team12.zip` (with `Lab2_Report_team12.pdf` and all 9 lab2_2 configs). All statements below reflect the 21:30 package and the unchanged `lab2/lab2_2/src/conv_accel.v` hash.
- Prior audits skimmed to avoid repetition: `results/lab2_2/audit_report.md`, `audit_variants.md`, `lint_report.md`. Their findings were re-verified independently; this report only calls out where status changed or where an independent check adds evidence.

## Verdict (summary)

**PASS — no functional RTL defect found in the submitted P_OC=1 RTL; no fix required before submission.** All five timing rules, computation rules, generic-parameter corners, reset/reload behavior, and synthesis readiness check out; the submitted file/hash, filelists, simulation logs, synthesis manifests, and repackaged submission all agree. DSE variants are functionally clean with only coverage/documentation/timing-margin notes.

Finding counts (this review): **BLOCKER 0, MAJOR 0, MINOR 2 (R2, R3), NOTE 5 (R1, R4, R5, R6, R7)** — 7 findings, none requiring an RTL change for the P_OC1 submission.

---

## 1. Submission integrity and hashes

All paths in this section are under `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab\` unless absolute.

| Item | Evidence | Verdict |
| --- | --- | --- |
| Final RTL `lab2/lab2_2/src/conv_accel.v` | 217 lines, md5 `582205296e70ebe1c4a5154a37bf8c88`, sha256 `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` | canonical P_OC=1 |
| Copies equal to final RTL | `results/lab2_2/rtl_P_OC1/conv_accel.v`, `results/lab2_2/rtl_P_OC1_check/conv_accel.v`, `configs/lab2_2/P_OC1/conv_accel.v`, `submission/Lab2_Report_team12/lab2_2/rtl/conv_accel.v`, `submission/Lab2_Report_team12/lab2_2/configs/P_OC1/conv_accel.v` — all sha256 `760e008e…` | MATCH |
| `run/conv.f` | sha256 `85bc6f878fa57607ecb844f2f79c12251d2f3103b1e8beef491776ee21dbe9cd`, identical to Downloads original; contents `src/conv_accel.v`, `src/conv_accel_tb.sv` | UNCHANGED, valid |
| `dse/rtl.f` | sha256 `a9f2486047505aa661de9633af32499ea0c9d00ba7ed7af6d941bba0c3429e0a`, identical to Downloads original; contents comments + `src/conv_accel.v`; testbench not listed | UNCHANGED, valid |
| Rest of `lab2/lab2_2/` | File set identical to Downloads original; every file hash-equal except `src/conv_accel.v` (the deliverable) | OK, no extra helper files required |
| P_OC1 sim evidence | `results/lab2_2/sim_P_OC1/sim.log`: xrun, `errors: 0, warnings: 0`, 10 `[PASS]`, 0 `[FAIL]`, `ALL TEST CASES PASSED (10/10)`, cycles 1710 (C09/C10 f1/f2), C01 12, C02 66, C04 342, C05 f2 108, stalled C03/C06/C07 f1 1973. `results/lab2_2/vcs_check/sim.log`: VCS Q-2020.03, same 10/10 and cycle counts; `vcs_check/README.txt` records RTL snapshot md5 `582205…` = final. `results/lab2_2/cleanroom_repro/README.txt` records sha256 `760e…` = final and 10/10 PASS. | PASS (two simulators + clean room) |
| P_OC1 synthesis | `results/lab2_2/dse_P_OC1/summary.json`: status ok, timing_met true, slack +2.467 ns, 3896 cells, 14198.258 µm²; `run_manifest.json` input sha256 `760e008e…` matches final RTL; `gates.rpt`: only `DFFQXL` 251 + `SDFFQX1` 921 = 1172 flops (exact: 912 storage + 32 acc + 7×32 integer counters + 4 state/busy/done), no latch cells. | PASS, RTL hash matches |
| All 9 variant DSE manifests | Each `results/lab2_2/dse_<cfg>/run_manifest.json` input sha256 equals `configs/lab2_2/<cfg>/conv_accel.v`; all sim logs 10/10 PASS with 0 errors/0 warnings; cycle fingerprints 1710/1170/630/390/270/210/150/690/303 match parameters. | PASS |
| Repackaged submission (21:30) | `submission/Lab2_Report_team12/lab2_2/rtl/{conv_accel.v,run_conv.f,dse_rtl.f}` hashes = final RTL / original filelists; all 9 `lab2_2/configs/<cfg>/{conv_accel.v,sim.log,dse_summary.json}` hashes match `configs/lab2_2/` and `results/lab2_2/sim_<cfg>/sim.log`; PDF `Lab2_Report_team12.pdf` present; no `PENDING.txt`. | OK (supersedes earlier teamXX package) |

No cheating/hardcoding found: `conv_accel.v` uses only the eight spec parameters (plus DSE parameter `P_OC`, default 1) in all sizes, addresses, loops, and bounds; no test-specific constants, no `initial`, no `#` delays, no `$` tasks, no `readmemh`/`force`.

---

## 2. Interface contract vs README §2 timing rules 1–5

| Rule | RTL evidence (`lab2/lab2_2/src/conv_accel.v`) | Independent check | Verdict |
| --- | --- | --- | --- |
| 1. Synchronous reset cancels frame; clears `busy/out_valid/done`; storage may remain | 103–117: `if (!rst_n)` is first priority; sets `state<=S_IDLE`, `busy_r<=0`, `done_r<=0`, zeroes counters and `acc[]`; `xmem/wmem` not touched. `out_valid = (state == S_EMIT)` (100) → 0 after edge. | Model: 1-cycle reset mid-CALC/mid-EMIT-stall → `(busy,done,out_valid)=(0,0,0)` and `state=IDLE`; `xmem/wmem` hashes preserved; restart without reload produces exact frame (10 configs incl. P_OC 1–4). C05 abort passes in xrun/VCS logs. | PASS |
| 2. Load accepted only when `rst_n=1, busy=0, start=0`; load layout; out-of-range guard | 123–143: load only in `S_IDLE` (`else if (load_we)` after `if (start)`); address mapping 70/82; bounds guards 137 `load_addr < NUM_W`, 140 `load_addr < NUM_X`; reset branch priority 104. Invariant `state==S_IDLE ⟺ busy_r==0` holds on every path (reset 106–107, start 124/134, final 185–187, default 206–209). | Model drives `load_we`/`start` during busy at random with random data/addresses and out-of-range `addr=NUM_X/NUM_W` before start: storage mirror unchanged, frame outputs exact. C04 probes pass. | PASS |
| 3. Start accepted at idle edge; `busy` rises after that edge and stays until final beat edge; start/load ignored while busy; busy=0 edge gives next accept | 123–134 start path sets `busy_r<=1`, zeroes counters/acc, `state<=S_CALC`; `busy_r` holds 1 through CALC (146–167, not assigned) and EMIT until final handshake 185–187; `start` read only in IDLE. | Model checks after every edge: `busy=1,done=0` throughout frame; probes while busy ignored; start at `busy=0` accepted; C01/C04 logs. | PASS |
| 4. Output order `[oy][ox][oc]` (`oc` fastest), exactly `OUT_H*OUT_W*OUT_C` beats, handshake on `out_valid&&out_ready`, `out_valid` independent of `out_ready`, hold `out_valid/out_data` while stalled, `out_valid=0` when `busy=0`, gaps allowed | `out_valid=(state==S_EMIT)` (100) is a pure state decode independent of `out_ready`; EMIT 169–203 only advances on `out_ready`, else holds `emit_p/acc`; output mux 92–95 by `emit_p`; group end 171–203 advances `emit_p`→`oc_base`→`ox`→`oy`; final 181–187 exits on last beat; group end clears `acc` (173–174); IDLE/CALC imply `out_valid=0`. | Model asserts exact expected sequence on every valid beat, no extra beats, stall hold (`out_valid=1`, `out_data` identical next cycle) under random `out_ready` for 5 public + 9 edge + 231 random legal configs (P_OC=1) and 36 random P_OC 1–4 configs; all pass. Public logs 10/10. | PASS |
| 5. After final handshake: `busy=0`, `done=1` for exactly one cycle; next edge clears done; reuse/reload without reset retains storage | Final handshake 185–187 sets `busy_r<=0,done_r<=1,state<=S_IDLE`; in IDLE line 121 clears `done_r<=0` unconditionally (also reset 108 / default 209); loads at 135–142 work in done cycle because `busy=0,state=IDLE`; `xmem/wmem` untouched by frame control. | Model: final handshake flags exact; next edge `done=0`; start in done cycle (`busy=1,done=0`), load in done cycle accepted, reset+start in done cycle → reset wins; back-to-back frames and reloads without reset exact. C03/C06/C07/C10 and model. | PASS |

Additional interface checks:
- `start` and `load_we` in the same cycle: `if (start)` at 123 precedes `else if (load_we)` at 135, so start wins and the load is dropped. Spec says upstream never asserts both (§2 rule 3), so this is compliant; only an out-of-spec hidden test expecting the load would see a difference.
- `out_valid`/`busy`/`done` are always known after reset; `out_data` is driven from `acc[0]`/`acc[emit_p]`, which is reset to 0 and only updated from loaded memories; `out_data` when `out_valid=0` is not gated to zero but README §2 rule 1/4 explicitly does not check `out_data` when `out_valid=0`. No X observed on outputs after reset in the model.
- Storage preservation across reset and frames: arrays written only in IDLE load path (135–142), never cleared in reset or frame start; verified by model mirror checks and C03/C04/C06/C07/C10 logs.

---

## 3. Computation rules and generic parameter handling

| Item | RTL evidence | Verdict |
| --- | --- | --- |
| Output size formulas integer floor | 38–39 `(IN_H + 2*PAD - K_H)/STRIDE + 1`, `(IN_W + 2*PAD - K_W)/STRIDE + 1`; numerator ≥ 0 per spec, so Verilog integer truncation = floor. | OK |
| Cross-correlation (no kernel flip) | 67–68 `xy_i = oy*STRIDE + ky - PAD`, `xw_i = ox*STRIDE + kx - PAD`; 69–77 zero when out of range; weight index 82 same `ky,kx` orientation as input; C01 expected −8/13/23/−28 and README example consistent. | OK |
| Exact signed 8×8 → 16 → 32 accumulation, no bias/activation/saturation | 48–49 signed 8-bit storage; 61–63 signed 8-bit `w_val`, signed 16-bit `prod_c`, signed 32-bit `acc`; 85 `prod_c[pc] = x_val_c * w_val[pc]` (both signed 8-bit, signed 16-bit LHS context ⇒ exact sign-extended product, range [-16256, +16384]); 147–148 `acc[ps] <= acc[ps] + prod_c[ps]` (32-bit signed + sign-extended 16-bit); C02 extremes (`-128 * -128`, expected 524288/-520192) pass xrun/VCS. | OK |
| 32-bit overflow bound | Spec bounds weight elements `OUT_C*K_H*K_W*IN_C ≤ 65536`, so terms per output `K_H*K_W*IN_C ≤ 65536`; max positive sum `65536*16384 = 2^30 = 1,073,741,824 < 2^31−1`; min `≈ -1.065e9 > -2^31`; no wrap possible for spec-legal tensors. | OK |
| Input address `(y*IN_W+x)*IN_C+ic`, weight address `((oc*K_H+ky)*K_W+kx)*IN_C+ic` | 70 and 82 exact; bounds guard prevents out-of-range reads; `oc_i < OUT_C` guard 81–84 (for P_OC>1 lanes). | OK |
| Accumulator clear for zero-image-after-nonzero / groups / frames | 116–117 reset, 132–133 start, 173–174 every EMIT group end; C06 passes; model mode with zero image after nonzero random frame exact. | OK |
| Generic corners | Verified by static trace + model: 1×1×1 geometry (IN_H=IN_W=IN_C=K_H=K_W=OUT_C=1), IN_C=1, OUT_C=1, K_H≠K_W (e.g., 1×2, 2×3, 3×1), STRIDE 1–3, PAD 0–3, OUT_H/W=1, P_OC>OUT_C masking (36 random P_OC 1–4 configs), shuffled/reversed loads. `P_OC=0` would be illegal (empty `acc[0:-1]`, latches) but no delivered config uses it; `P_OC>=1`, `P_K>=1`, `K_W>=1` is an implicit contract. | OK |

Independent model statistics (P_OC1 RTL translation, not HDL simulation): 5 public geometries × 3 frames, 9 edge geometries × 4 frames, 231 random legal geometries × 2 frames (IN_H/W 1–5, IN_C 1–3, OUT_C 1–4, K_H/W 1–3, STRIDE 1–3, PAD 0–3) with random stalls, busy-time start/load probes, out-of-range writes, reversed/shuffled loads, multi-frame reloads/zero-image/back-to-back starts/done-cycle actions; reset/restart tests on 10 configs (P_OC 1–4, 1-cycle reset, storage retention, restart without reload); 36 random P_OC 1–4 configs with stalls; done-cycle reset/start/load tests. All output sequences, flags, stall holds, and storage checks passed. Cycle counts match real logs (C01 12, C02 66, C04 342, C05 f2 108, default 1710/1170/630 etc.).

---

## 4. Adversarial corner-case checklist

| Corner case | Result | Evidence |
| --- | --- | --- |
| `START` asserted while busy | Ignored (only read in `S_IDLE`, 123; CALC/EMIT never assign start path) | 146–204; model probes; C04 |
| `load_we=1` while busy | Ignored; storage unchanged | 146–204; model random probes; C04 f2 |
| `start=1` and `load_we=1` same cycle | Start wins, load ignored (start branch precedes load branch 123 vs 135) | Spec says upstream won't do this; deterministic, no X |
| `rst_n=0` for exactly 1 cycle | Clears `state/busy/done` at that edge; `out_valid=0`; storage kept; re-start after deassert works | 103–117; model 1-cycle reset tests on 10 configs |
| `rst_n` deassert + `start=1` same edge | If `rst_n=1` at the edge, start accepted in IDLE; if `rst_n=0`, reset wins and start is ignored | 104 priority over 123; model reset+start same edge test |
| Start pulse in the cycle immediately following final beat (`done=1`) | Accepted; `done<=0`, `busy<=1`, new frame runs | 121–134; model done-cycle start test |
| Load during done cycle (`busy=0,start=0`) | Accepted and written, `done` cleared | 135–142; model load-in-done test |
| 1×1×1 kernel with IN_C=1/OUT_C=1 | Functional state machine output correct; only caveat is R1 (array-word `@*` sensitivity) | Model edge configs; static trace; see R1 |
| Reset asserted during done cycle with `start=1` | Reset wins; busy/done/out_valid clear; next-cycle start accepted | Model done-cycle reset test; 104–117 |
| Out-of-range `load_addr` | Ignored by `< NUM_W`/`< NUM_X` (unsigned 16-bit vs positive integer is unsigned comparison, correct 0..65535) | 137/140; model probes |
| Reload without reset / partial overwrite | Storage retained; only addressed words updated; new frame uses new data | C03/C06/C07/C10 logs; model storage mirror |
| Zero-image after nonzero frame | Accumulators cleared at start (132–133) and every group end (173–174); result 0 | C06 log; model |
| Back-to-back frames with no idle gap | Works (done-cycle start and load path) | Model; 121–143 |
| `out_data` when `out_valid=0` | Not gated to zero (shows `acc[0]`/`acc[emit_p]`, 0 after reset/group clear); README §2 explicitly does not check `out_data` when `out_valid=0`; never X after reset | 92–101; model; spec rule 1 |
| X on `busy`/`out_valid`/`done` after reset | None: all driven from reset state; `out_valid` is state decode; `done_r`/`busy_r` cleared | 104–117; xrun TB `!==` checks pass |
| Start held high across frame end (not a spec pulse) | Would start another frame at next IDLE edge; constant-high start while busy ignored | Not spec-required; no issue |

---

## 5. DSE variants — brief independent review

All variants preserve the eight spec parameters + all 12 ports; P_OC/P_K appended. All 9 xrun sim logs show 10/10 PASS, 0 errors, 0 warnings; all 9 DSE summaries status ok and timing_met true; config source sha256 matches each manifest. Cycle counts match closed-form models and `frame_cycles.txt`.

| Variant | Defaults | Independent structural check / line refs | DSE result (area µm² / cells / worst slack) | Notes / verdict |
| --- | --- | --- | --- | --- |
| `P_OC1` (submission) | P_OC=1 | Audited above; only line 19 differs from P_OC2/P_OC3 | 14198.258 / 3896 / +2.467 ns | PASS, robust margin |
| `P_OC2`, `P_OC3` | P_OC=2/3 | Diff vs P_OC1 is exactly line 19; masked weight lanes 81–84, `active_c` 88–90, group advance 179/197 correct; model tested P_OC 1–4 random configs | 16009.644 / 4610 / +2.441 ns; 18146.982 / 5488 / +2.273 ns | PASS, robust margin |
| `P_OC3_TK2` | P_OC=3, P_K=2 | Tap-parallel refactor: `tj=tbase+j`, `kyj=tj/K_W`, `kxj=tj%K_W` (80–82; non-negative ⇒ floor/remainder correct); guards `tj < NTAPS` before both input index (86–94) and weight index (98–106), so tail taps and `kyj>=K_H` never read memories; `tbase+P_K >= NTAPS` exit (175) gives ceil(NTAPS/P_K) blocks; products 16-bit signed (108), sums/acc 32-bit signed (70, 109, 171). Public tests exercise NTAPS 2,4,6,9 with P_K 2,3,5,9 including tail masking. | 30123.360 / 9827 / +0.521 ns | PASS; slack modest |
| `P_OC3_TK3`, `P_OC3_TK5`, `P_OC3_TK9`, `P_OC2_TK2` | P_OC/P_K combos | Same 234-line source as TK2; only `P_OC`/`P_K` default (and TK3/TK5 comment) differ; all diffs verified. | TK3 39591.946 / 13788 / +0.002 ns; TK5 58228.074 / 21674 / 0.000 ns; TK9 95090.133 / 37150 / 0.000 ns; P_OC2_TK2 25149.483 / 7995 / +0.005 ns | PASS functional; see R3 (near-zero slack) and R4 (stale header comment TK9/P_OC2_TK2:10) |
| `P_OC3_TK2_OVL` | P_OC=3, P_K=2 | Double-buffer reviewed independently: `NB_OC=ceil(OUT_C/P_OC)`, `NGROUPS=OUT_H*OUT_W*NB_OC` (55–56); banks accA/accB alternate by group production/consumption order (calc_bank/emit_bank start 0, toggle on completion/emit completion 293/221), so output order preserved. Invariant `emit_busy ⇒ full[emit_bank]=1`; CALC executes only if `!full[calc_bank]` (243), so CALC never writes an un-emitted bank and same-bit `full` set/clear (218/263) cannot collide (different banks whenever both occur). Freeze occurs only at a group boundary (`ic=0,tbase=0`), so first-step overwrite `accX<=sum_c` (246–255) restores stale bank data on resume; no partial-sum loss. Shortcut 286–291 only when EMIT idle and same bank; otherwise 1-cycle bubble allowed. Reset clears full/engines/banks (154–176), storage kept. Done pulse 223–227 sets busy=0/done=1 on final beat; next edge `!busy_r` clears done (177–178). | 33151.360 / 11000 / +0.023 ns | PASS static; independent Python model (10 targeted configs × 4 stall modes incl. long 30/47-cycle `out_ready=0` windows that force both banks full and freeze CALC, plus 29 random configs with OUT_C not divisible by P_OC / P_K > NTAPS) produced exact sequences, stall hold, and done pulses. R2: freeze still not observed in public xrun TB; R3 near-zero slack |

Synthesizability cross-check: no latches (P_OC1/2/3 `gates.rpt` show only DFF cells, flop count matches storage + counters + acc + flags); all variants use only `always @(*)`, `always @(posedge clk)`, `assign`, constant-bound `for` loops, unpacked reg arrays; TK/OVL use constant `/`/`%` by `K_W` which synthesized successfully in Genus for all 9 configs with `status: ok`.

---

## 6. Findings table

Severity: BLOCKER = wrong function/interface or unsynthesizable; MAJOR = likely grading/hidden-test failure; MINOR = real risk/gap but bounded; NOTE = informational/robustness/documentation.

| ID | Severity | Location (file:line) | Description | Suggested action |
| --- | --- | --- | --- | --- |
| R1 | NOTE | `lab2/lab2_2/src/conv_accel.v:66-96` (esp. `:92`, `:101`); TK `configs/lab2_2/P_OC3_TK2/conv_accel.v:75-121`; OVL `configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v:97-143` | `always @(*)` output mux reads unpacked-array word `acc[0]` (and TK/OVL bank words). For the degenerate geometry `K_H=K_W=IN_C=1` (any IN_H/W, OUT_C, PAD, STRIDE), at the CALC→EMIT edge no comb-read counter changes, so `out_data` update relies solely on the simulator propagating memory-word updates into `@*` sensitivity. Xcelium/VCS are empirically proven to do this by the passing public logs: after reset/load/start from idle, the very first CALC product for every public case also depends on memory (xmem/wmem) writes triggering the comb block, because no comb-read reg changes on reset→load→start (counters already 0). C01 uses K=1×2 so no public case isolates a 1×1×1 kernel. Risk on VCS/xrun hidden tests is very low; non-standard/legacy simulators could differ. | No fix required for submission. Optional belt-and-suspenders: reference `state` inside the comb block (e.g., guard output mux with `state == S_EMIT`) so the CALC→EMIT transition always triggers evaluation, or use `always_comb` under the existing `-sv`/`read_hdl -sv` flows. Any edit changes RTL hash and requires re-running xrun/VCS/synthesis and re-archiving. |
| R2 | MINOR (coverage) | `configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v:243` (freeze guard), `:150-151`, `:218`/`:263`, `:286-291` | Public xrun TB never actually exercises the OVL borrow-freeze branch: stalled frames C03/C06/C07 report 303 cycles identical to no-stall frames (emit has enough slack per 11-cycle ready pattern). Static invariants are sound and the independent Python model exercised sustained 30/47-cycle `out_ready=0` windows (forcing both banks full/frozen) plus 29 random configs with exact output/order/stall/done, but real HDL simulation of freeze remains absent from archived evidence. Hidden grading likely reruns only P_OC1 public suite, so impact is limited. | If OVL is cited as a verified configuration, either keep the static/model caveat in the report or add a directed long-stall/hidden TB run (keep public TB unchanged); no RTL bug found. |
| R3 | MINOR (DSE timing margin) | `results/lab2_2/dse_P_OC3_TK3/timing.rpt` Slack 2 ps; `dse_P_OC3_TK5` 0 ps; `dse_P_OC3_TK9` 0 ps; `dse_P_OC2_TK2` 5 ps; `dse_P_OC3_TK2_OVL` 23 ps (`summary.json` worst_slack_ns 0.002/0.0/0.0/0.005/0.023) | All are reported `timing_met: true` at 10 ns, but margins are ≤23 ps for five variants; any re-synthesis variation (node/library/Genus ordering) could flip MET. P_OC1/2/3 margins are comfortable (+2467/+2441/+2273 ps); submitted P_OC1 is unaffected. | If variants are synthesized again by graders, caveat near-zero slack or improve TK adder chain (balanced tree/pipelining) and re-verify; do not claim robust margin for TK3/TK5/TK9/P_OC2_TK2/OVL. |
| R4 | NOTE (doc) | `configs/lab2_2/P_OC3_TK9/conv_accel.v:10`; `configs/lab2_2/P_OC2_TK2/conv_accel.v:10` | Header comment says "default 2*3 = 6 multipliers"; actual defaults are P_OC=3/P_K=9 → 27 multipliers (TK9) and P_OC=2/P_K=2 → 4 multipliers (P_OC2_TK2). Parameter defaults and RTL are self-consistent; documentation only. | Update comment if files are touched again; no functional effect. |
| R5 | NOTE (traceability/docs) | `results/lab2_2/dse_*/summary.json` (`"architecture_params": {}` for all 9); `results/lab2_2/dse_*/` (no `mapped.v`/`mapped.sdc`/`genus.log`; `gates.rpt` present for P_OC1/2/3 only); `report/notes/lab22_dse_analysis.md:41-42` vs final package | Variants were synthesized by editing the RTL default parameter rather than `--param`, so `architecture_params` is empty; traceability is via manifest `input_files[0].sha256` matching each archived config source (verified for all 9). README §4-required artifacts (sim.log, summary.json/csv, run_manifest.json, source) are present; optional DSE raw netlist/log files are not archived locally. Internal working note (21:17) still lists TK9/P_OC2_TK2 as "待补", whereas the 21:30 submission package/PDF now include their final DSE numbers; only internal notes are stale, final package tables match. | No RTL change. For future runs pass `--param P_OC=N`/`--param P_K=M` to record params; keep final PDF/package as source of truth; optionally archive raw DSE files. |
| R6 | NOTE (style/contracts) | P_OC1 `:56,61-62,92-95,137-141`, `:121-124`; TK/OVL analogous | Implicit contract `P_OC>=1` (TK/OVL also `P_K>=1`, `K_W>=1`); `P_OC=0` would produce illegal ranges/latches (no delivered config uses 0). `out_data` not gated when `out_valid=0` (spec-permitted). Multiple NBAs to `busy_r` in one clocked block (`busy_r<=0` line 122 then `<=1` line 124) are deterministic last-wins; signed 8×8 context width (85) is exact per IEEE; `load_addr` vs integer compare is unsigned-correct. | No change needed; optional comments/assertions documenting `P_OC>=1`, or gate `out_data` to 0 when invalid for cleaner waves. |
| R7 | NOTE (hidden performance) | P_OC1 `:146-204` (1 MAC/cycle, 1 output beat/group) | Frame latency ≈ `OUT_H*OUT_W*OUT_C*(K_H*K_W*IN_C + 1)`. Public default 1710 cycles (max 1973 with stalls, well under 100000). A hidden test with a much larger legal geometry could exceed the 100000-cycle per-frame cap used by the public TB (e.g., 16×16×4, 3×3, OUT_C=4 → 256×4×37 = 151,552 cycles), causing timeout despite functionally correct outputs. | No fix needed if hidden suite stays at public scale; larger hidden geometries would require a higher-parallelism variant (P_OC/P_K>1) not the P_OC1 submission. |

Re-check of earlier audit findings: `audit_report.md` F2→R1, F1/F3→R5, F5/F6/F7/F8/F9/F10→R6 (all still accurate, none functional); `audit_variants.md` V1→R4, V2→R2, V3/V4→R3/R5 (V4 resolved: all 9 variants now have synthesis summaries in `results/` and in the 21:30 submission); `lint_report.md` F-01..F-11 re-verified against current sources, no new functional bug.

---

## 7. Hidden-test risk assessment

Expected grading path: copy `lab2/lab2_2/src/conv_accel.v` (or `submission/.../lab2_2/rtl/conv_accel.v`, same sha256) into pristine lab tree, run `make xrun`/`make vcs` (public 10/10), optionally extra functional tests and `make dse` on default parameters.

| Risk | Trigger | Likelihood | Impact | Assessment |
| --- | --- | --- | --- | --- |
| R1 memory-word `@*` sensitivity | Hidden test with `K_H=K_W=IN_C=1` on simulator whose `always @*` ignores array-word updates | Very low for VCS/xrun (logs prove memory-write sensitivity for every public case); zero for synthesis netlist | Wrong/stale `out_data` on first beat of each group if simulator lacks it | Accept as low; optional state-in-comb hardening only if RTL hash can be re-verified (currently do not change) |
| Hidden functional corners | 1-cycle reset, reset at start edge, start/load while busy, done-cycle start/load, reload/zero-image, out-of-range loads, non-square/stride/PAD/1×1×1/IN_C=1/OUT_C=1 | — | — | All pass static + independent model; real xrun/VCS public logs pass. No expected failure |
| Hidden geometry >100k cycles (R7) | P_OC1 1 MAC/cycle exceeds MAX_FRAME_CYCLES=100000 | Low (hidden tests usually public-scale; threshold ≈2600 output-MAC group units, e.g., 16×16×4/K3×3/OUT_C4) | Timeout | No action; note only |
| Hidden variant rerun | Grader runs sim/synthesis on `configs/lab2_2/P_OC3_TK*`/OVL | Low (hidden grading "may rerun only P_OC1"); if yes, R2/R3 apply | Sim logs already 10/10; synthesis slack of 5 variants ≤23 ps could flip MET on another run | P_OC1 submission robust (+2.467 ns); variants not blocking |
| Interface/parameter compatibility | Hidden TB instantiates with named or positional 8 spec params; compiles as Verilog-2001 or SV | Very low | None: extra `P_OC` appended after `PAD` with default 1, preserves positional order; file uses only Verilog-2001-compatible constructs (`always @(*)`, signed regs, constant loops) accepted by `-sv`/Genus | PASS |
| Spurious P_OC=0 override | Some hidden param sweep sets `P_OC=0` | Negligible (invalid; `P_OC` is not a spec parameter) | Elaboration/latch failure | Not a submission risk |
| Artifact mismatch | Grader cross-checks `src/conv_accel.v` hash vs logs/summary/submission | — | — | All hashes match final sha256 `760e008e…`; run_manifest, vcs README/cleanroom records, submission rtl/configs/sim logs verified |

**Bottom line for hidden tests:** the submitted P_OC1 RTL is expected to pass the public suite (already 10/10 on xrun and VCS for the exact final hash) and any spec-compliant extra functional test at public scale, including reset/reload/back-to-back/stall/1×1×1/edge-parameter cases, because its FSM and datapath are fully generic and were verified both by static trace and by the independent cycle model. The only theoretical simulator-portability caveat is R1; it does not require a fix for the documented VCS/xrun flow.

---

## 8. Final verdict

**PASS — submission-ready; no RTL fix required.**

- **BLOCKER 0 / MAJOR 0 / MINOR 2 (R2 OVL freeze coverage gap, R3 DSE variant near-zero slack) / NOTE 5 (R1, R4, R5, R6, R7).**
- Final `lab2/lab2_2/src/conv_accel.v` sha256 `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` matches `configs/lab2_2/P_OC1/conv_accel.v`, `results/lab2_2/rtl_P_OC1/conv_accel.v`, `results/lab2_2/rtl_P_OC1_check/conv_accel.v`, and the 21:30 submission package `rtl/conv_accel.v` + `configs/P_OC1/conv_accel.v`.
- `run/conv.f` and `dse/rtl.f` are byte-identical to the pristine Downloads originals; all other given lab2_2 files are unchanged; no extra helper RTL/files are needed.
- P_OC1 simulation (xrun 10/10, VCS 10/10), clean-room reproduction (10/10, sha256 documented), and synthesis (Genus, 10 ns MET, +2.467 ns slack, 14198.258 µm², 3896 cells, no latches) all correspond to the exact final RTL hash.
- Do **not** modify the RTL before submission unless you also rerun/re-archive all evidence; R1 is a low-risk portability note, not a functional defect.
