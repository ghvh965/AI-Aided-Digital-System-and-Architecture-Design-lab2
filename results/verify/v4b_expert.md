# v4b Expert Review — `Lab2_Report_team12.pdf` (Team 12, Lab 2)

- Reviewer role: senior digital-architecture / EDA instructor-style review of the FINAL report.
- Artifacts reviewed:
  - `report/Lab2_Report_team12.pdf` (12 pages, SHA-256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d`, 1,985,546 B).
  - `report/lab2_report.html` (source of the PDF; extracted PDF text equals HTML text except the 12 page footers; 6 figures embedded; figure captions 2-1, 2-2, 3-1, 3-2, 3-3, 3-4 are unique and match the assets).
- Cross-check sources (read-only):
  - `C:\Users\DELL\Downloads\lab2\lab2\README.md`, `lab2_1/README.md`, `lab2_1/DSE_AREA.md`, `lab2_2/README.md`, `lab2_2/DSE_AREA.md`.
  - Given RTL: `lab2_1/verilog/{icache.v,cachemem.v,regfile.v}`, `testbench/mem.v`, `testbench/testbench.sv`, `lab2_2/src/conv_accel_tb.sv`.
  - Raw results: `results/lab2_1/{dse_*,sim_*}` (14 DSE + 14 sim + 1 VCS), `results/lab2_2/{dse_*,sim_*}` (9 + 9), `results/vcd/*`, `configs/lab2_{1,2}/*` RTL snapshots, `results/lab2_{1,2}/audit_*.md`, `results/verify/cleanroom*`.
  - Recomputed independently with Python: table values, deltas, Pareto sets, per-case CPI deltas, dynamic instruction mix from golden `*_pipeline.out`, Spearman rank correlation, VCD cycle parsing, timing-path cell categories.
- No files other than this one were modified; no git commands were run.

---

## 1. Overall verdict

**Grade: GOOD (upper end of "good", close to "excellent" but not there).**

The report is well above the typical lab-report standard: both designs are described at the right level and the descriptions match the RTL; every DSE table number, delta and Pareto star reproduces exactly from raw `summary.json`/`sim.log` outputs; the lab2_2 cycle model covers and matches all 9 configurations; verification depth (clean-room, VCS cross-check, differential tests, independent audits, X-propagation/VCD evidence) is unusually strong and disclosed honestly, including the 1 MINOR audit finding and the "model-derived" nature of the 30,078-cycle attribution.

It falls short of "excellent" because of two **MAJOR** issues in the lab2_2 DSE interpretation (a timing-bottleneck attribution that the raw timing reports contradict, and recommendations/eligibility claims that ignore near-zero-slack fragility and synthesis variability), plus several MINOR caveat/terminology gaps. None of these break correctness of the RTL, the functional results, or the Pareto sets, so no BLOCKER.

---

## 2. lab2_1 architecture description (§2.1–§2.2) — technically correct

Checked bullet-by-bullet against `configs/lab2_1/pipe-fwd/*.v` and the VCDs:

| Report claim (§) | RTL / VCD evidence | Verdict |
|---|---|---|
| 5 stages IF→ID→EX→MEM→WB; ID contains regfile with WB write-through | `if_stage.v`, `id_stage.v` (instance `regfile_0`), `regfile.v:36,47` (wr_en && idx match forwarded to read port) | Correct |
| EX 3-source forwarding: `mem_result_w` (EX/MEM, load data valid at stall release), `mem_wb_result_reg` (MEM/WB), `wb_hold` (last commit hold reg) | `pipeline.v:274-297`; priority EX/MEM > MEM/WB > wb_hold > id_ex operand; `wb_hold` captures `wb_reg_wr_en/idx/data` | Correct as described |
| load-use 1-cycle bubble; `mem_stall_w` freezes IF/ID, ID/EX, EX/MEM and bubbles MEM/WB | `pipeline.v:337-342, 374-502`; VCD 12-copy: `mem_stall_w=1` cycles 50, 51–55 | Correct |
| Branch resolved in EX, taken flushes IF/ID + ID/EX, penalty 2 cycles | `pipeline.v:335, 381-422`; VCD 05-loop: redirect every 4 cycles, next cycle both valid bits 0 | Correct |
| IF miss holds PC and injects IF/ID bubble | `if_stage.v:25-34` (pc advances only if `!front_stall && Imem_valid`); `id_ex` gets `if_id_valid_reg=0` | Correct |
| Single shared bus, dmem priority, `imem_resp_gated` only when imem actually granted | `pipeline.v:222-231` | Correct |
| icache 128 lines × 8 B direct-mapped (`cachemem128x64`), fill gating via `imem_fill_pending/tag/line`, write only if line still matches current fetch | `pipeline.v:194-220`; `cachemem.v` has `data/tags/valids[127:0]`; `icache.v` drives 7-bit `current_index` (addr[9:3]) | Correct (see N4 re given macro) |
| mem FSM S_IDLE/S_WAIT; request in S_IDLE; store completes in the accepted cycle; load records tag and waits `Dmem2proc_tag==tag`; load occupies MEM 5 cycles, store 1 | `mem_stage.v`; VCD 12-copy: store in `ex_mem` cycle 50 only; load in `ex_mem` cycles 51–55 (5 cycles, `mem_stall_w=1`), tag=2 returns at cycle 56 | Correct |
| Commits/termination: `completed_insts` 0/1, `commit_NPC=PC+4`, wr_en/idx/data; HALT commits (no writeback) and asserts `HALTED_ON_HALT` same cycle; illegal not committed, `HALTED_ON_ILLEGAL` | `pipeline.v:360-367`, `wb_stage.v:19-22`, `ex_stage.v`/`id_stage.v` (dest_we=0 for HALT/illegal), `if_stage.v` NPC=PC+4 | Correct |
| ISA details: literal zext8 `IR[20:13]`, disp16 sext, branch disp sext21<<2 + NPC, 0x1a group target=Rb/link=Ra(NPC) if Ra!=r31, BR/BSR link, `call_pal 0x555` HALT | `ex_stage.v:26-28, 83-89`, `id_stage.v` decode; matches `sys_defs.vh` | Correct |

Notes:
- The "icache 128 lines" statement is actually right for the hardware (7-bit index, `cachemem128x64`), even though the given `icache.v` macro `ICACHE_IDX_BITS=5` (comment "must update both") says 32. A TA comparing against the macro may flag the report as wrong; add a one-line footnote (N4).
- `MULQ` is combinational 64×64 (`ex_stage.v:58`), consistent with the table description "组合 64×64 乘法器".
- "load 在 MEM 级停留 5 拍、store 1 拍" is exactly verified against the 12-copy VCD (not an off-by-one).

---

## 3. lab2_1 AI/modification record (§2.3) and full results (§2.4)

- The 4-bug table is specific, each root cause maps to a visible RTL feature (`imem_fill_*` gating; `wb_hold`; unified 0x1a decoding via `link_inst`; `if_id_valid_inst` gating + `ex_mem_valid_reg` qualification of `rd_mem/wr_mem`), and the pass-count progression 39→40→47→48→56 is plausible and self-consistent.
- 56/56 for all 14 variants and baseline; VCS run per-case identical (`cases.csv` 0 diff rows, mean CPI 3.160133088038037); clean-room README and `cases.csv` byte-identical claim backed by artifacts; golden dynamic instruction mix re-derived from `*_pipeline.out` sums to 169,659 exactly; 52 HALT + 4 illegal terminations verified from `cases.csv`.
- §2.4 numeric claims re-verified:
  - Top-10 CPI cases contribute 60.640 / 3.160133 = **34.3%** of mean CPI ("大约三分之一") ✓.
  - `03-mult-add-parallel`: 40,115 cycles / 10,028 instr; 40,115 − 10,028 − 9 = **30,078** = 6 × (ceil(10028/2) − 1), exact for the straight-line fetch model (see N1: it is model-derived, not a hardware counter; "约" is acceptable).
  - `04-branch`: 502 instr / 2011 cycles = 502 + 9 + 6×250 exactly → 500 not-taken `bne` cost 0 extra ✓.
  - `iter-mul4` ΔCPI vs `mulq` share: Spearman ρ = +0.997 with static `.s` share (we get +0.9995 with dynamic share); claim supported ✓.
- Audit disclosure (1 MINOR post-HALT/illegal in-flight instruction; NOTE on `wb_hold` redundancy and store-accept timing dependence) is present and honest.

---

## 4. lab2_1 DSE (§2.5) — numbers/Pareto correct; one terminology imprecision

- All 14 rows reproduce exactly from `results/lab2_1/dse_*/summary.json` (area to 0.1 µm², cell count, slack, timing_met, mean CPI to 6 decimals, area Δ, CPI Δ). `comparison_fingerprint` (`93bc6179…`) and `validation_fingerprint` (`bedbd8b4…`) are identical for all 14; all are `eligible=true`, 56/56, timing met at 30 ns.
- Recomputed Pareto (minimise area, mean CPI): **{pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1}** — exactly the report's list, table stars and figure stars. Tie handling is right: `pipe-alusub` and `pipe-fwd` tie on CPI (3.160133) but alusub is 1.83% smaller, so `pipe-fwd` is dominated; report states this.
- Attribution checks against per-case data:
  - `pipe-earlyld`: total cycles saved **77,663** over 39 cases; 0 savings on non-memory cases; ratio saved/dynamic loads = 1.50 (more than 1 per load because it also reduces bus conflicts with I-cache fills, e.g. 13-matrix 3,069 saved vs 1,609 loads). "省的是访存停顿" is plausible and consistent with data.
  - `pipe-nohaz`: total saved **31,338** over 19 cases (≤ 51,833 dynamic loads), zero on cases without load-use pairs, top on load-heavy compiled programs. But what it removes is the **load-use hazard bubble** (1 cycle per dependency), not the memory-latency wait stall (which is 5 cycles and is what `earlyld` shortens). Lumping it with earlyld as "省的是访存停顿" in §2.4 is a terminology imprecision (m1), contradicted by the report's own table text in §2.5 ("取消 load-use 气泡").
  - `pipe-bid`: savings equal 1 cycle per taken branch (05-loop −254 = 254 taken; btest1 −63 etc.) ✓.
  - `pipe-nofwd`: −1.06% area, +12.21% CPI; dominated as stated. `serial` (5.0 CPI, 145,944 µm²) dominated by `iter-mul8` as stated ✓.
  - `pipe-combo`: dominates `earlyld`, `bid`, `nohaz`; not `alusub` ✓. Note the combo gain 0.3354 CPI is slightly sub-additive vs the sum of its three individual gains 0.3599 (interaction of −0.0245 CPI, ~7%) — not discussed (m8).
  - Storage share: `cachemem_0` 102,071.713 + `regfile_0` 21,475.163 = 123,546.876 / 150,491.320 = **82.10%** ✓ ("约 82%"; it rises to ~86.8% in iter-mul1 because the multiplier is removed — not stated).
  - "性价比很高" for `nohaz`/`bid`: both actually have *slightly lower* area (−0.03%) and lower CPI, i.e. they strictly dominate the baseline; the report's "几乎不增加面积" is conservative, not overstated. Justified.
- Missing caveat: at 30 ns every config has 11.8–19.9 ns of slack, so the constraint is completely non-binding; the report never says this or discusses what a tighter clock would change (m3).

---

## 5. lab2_2 description (§3.1–§3.4) — technically correct

Verified against `configs/lab2_2/*/conv_accel.v`, the README rules and the TB:

- Computation/IO rules (§3.1): cross-correlation, exact 32-bit accumulation, `OUT_H/OUT_W` integer floor, 5 public geometries, sync active-low reset cancelling a frame and clearing busy/out_valid/done while keeping storage, load accepted only when idle and `start=0`, busy ignores `start/load_we`, `out_valid` independent of `out_ready`, hold during stall, `[oy][ox][oc]` order, `done` one-cycle pulse, next cycle done=0, storage/frame reuse without clearing — all match RTL and `conv_accel_tb.sv` checks.
- Storage: `xmem` 5·6·2 = 60 B, `wmem` 3·3·3·2 = 54 B, out-of-range load addresses ignored (`load_addr < NUM_X/NUM_W`) ✓.
- FSM: IDLE/CALC/EMIT for baseline/P_OC/TK; OVL uses `calc_active`, `emit_busy`, `full[1:0]` flags (no 3-state enum); CALC freezes when target bank `full=1` (`calc_bank_busy`) ✓; output mux from the emitting bank and `out_data` stable while stalled ✓; optional shortcut launches EMIT the cycle after a group completes with no bubble ✓.
- P_K flattening: `tj = tbase + j`, `kyj = tj / K_W`, `kxj = tj % K_W`, `tj < NTAPS`, `oc_i < OUT_C` masks, `P_K×P_OC` 8×8 signed products, `sum_c[p]` accumulation, `tbase` steps by P_K in CALC and resets at `tbase + P_K >= NTAPS` ✓.
- `active_c = min(P_OC, OUT_C − oc_base)` bounds EMIT (`emit_p == active_c − 1`); note the actual CALC lane masking for the tail group is done by the `oc_i < OUT_C` weight-zero test (the lane still multiplies); the report's "active_c … 掩码支持 OUT_C 不被 P_OC 整除" is loosely worded but not wrong (m4).
- "输出驻留 (output-stationary)": acceptable as "partial-sum stationary in P_OC accumulators for the whole CALC phase", which is literally true. However, since the *entire* input and weight tensors are also flip-flop-resident, the axis is nominal; "同一权重在相邻空间位置间重复使用" only means the weight stays in `wmem` and is re-read at each position (OUT_H·OUT_W times), and the only non-trivial broadcast reuse is one `x_val` shared across the P_OC lanes per cycle. The report should quantify the reuse rather than imply a weight-stationary style reuse structure (m4).
- EMIT timing: for non-overlapped configs the model `CALC = IN_C·ceil(K_H·K_W/P_K)`, `EMIT = active_c`, `cycles/frame = 30·Σ_groups(CALC+active_c)` reproduces all 8 non-OVL configs exactly (verified against every `sim.log`), including the asymmetric `P_OC2` case 30×(18+2)+30×(18+1)=1170 and P_K=5 masked second step 30×(4+3)=210. OVL: 30×10+3 = 303 ✓. So the cycle model correctly covers all 9 configs and is not fitted per config.
- OVL backpressure statement: RTL freezes CALC only when the target bank is still `full`; EMIT stall keeps `out_valid/out_data` unchanged. TB back-pressure pattern (first 3 valid beats stalled, then `out_ready=0` when `cycle % 11 < 3`) is entirely absorbed by the 10-cycle CALC vs 3-cycle EMIT slack (up to 7 stall cycles per group hidden), so C03/C06/C07 = 303 is genuine, not a missing test. Two remarks:
  - The report states the 303 fact but does not explain why backpressure adds zero cycles (the 7-cycle hidden slack), which would be a nice insight (minor).
  - `audit_variants.md` explicitly notes the CALC-freeze path is **not exercised by the public TB**; the report only says "6 PASS-with-tests + 3 PASS-with-notes" without surfacing this specific caveat (m4b). The static review and Python model support it, but a directed long-stall test is missing.
- Waveform figure 3-1 caption matches the log (1973 cycles for C03) and the hold behavior.

---

## 6. lab2_2 DSE (§3.5) — numbers and Pareto correct; timing interpretation is the main weakness

- All 9 rows reproduce exactly from `dse_*/summary.json` and `sim_*/sim.log` (areas, cell counts, slacks 2.467/2.441/2.273/0.521/0.023/0.002/0.000/0.000/0.005 ns, frame cycles 1710/1170/630/390/303/270/210/150/690, all deltas). `run_manifest.json` `library_sha256`, `constraint_sha256`, `synthesis_script_sha256`, `runner_sha256` and functional params are identical across all 9; all 9 pass 10/10 and `timing_met=true`.
- Recomputed Pareto (minimise area, average cycles): **{P_OC1, P_OC2, P_OC3, P_OC3_TK2, P_OC3_TK2_OVL, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9}**; `P_OC2_TK2` (690, 25,149.5) is dominated by `P_OC3` (630, 18,147.0). Matches table stars, report list and figure.
- Area scaling: P_OC per-lane slope at P_K=1 = 1,811.3 and 2,137.4 → avg 1,974.4 ✓; at P_K=2 the single pair P_OC2_TK2→P_OC3_TK2 = 4,973.9 ✓ (wording should say "每加一路 P_OC" — m3). "P_OC=2 略亏 because OUT_C=3" ✓ (1170 vs ideal 30×(18+2)=600? Actually 1170 > 2×630/2=630; correct explanation).
- OVL step: 390→303 = −22.31%, area 30,123.36→33,151.36 = +10.05% ✓. "最划算的一步" is defensible if measured as area×cycles: OVL = 10.04e6 µm²·cyc, the minimum of all 9 (TK3 10.69e6, P_OC3 11.43e6, TK2 11.75e6, TK5 12.23e6, TK9 14.26e6, P_OC2 18.73e6, P_OC1 24.28e6). But the report never defines such a metric, so "最划算/性价比" remains qualitative (m3).

### MAJOR M1 — timing-cliff attribution is not supported by the raw timing reports

Report (§3.5): "每拍 P_K 深的串行累加链让时序裕量迅速变薄 … P_K≥3 后串行累加链已经顶到 10 ns 的边，想继续提速得把加法树改平衡或插流水级".

Raw `timing.rpt` shows the worst path for every TK/OVL config starts at `tbase_reg` (a 32-bit `integer`) and traverses:
`tbase + j` 32-bit add (`add_80_*`, ~1.3 ns) → constant `/ K_W` and `% K_W` decode (`div_81_*`, `rem_82_*`, ~0.7–1 ns) → index/address arithmetic (`csa_tree_sub_85_*`) → register-array read mux → 8×8 multiply → final accumulator add (`csa_tree_add_171_*`, ~0.95 ns carry-propagate tail; Genus already compresses the tap sum into a CSA tree, so the "P_K-deep serial chain" is not what dominates).

Decisive counter-evidence to the stated cause:
- At P_K=2 (depth 2), slack already collapses from 2.273 ns (P_OC3) to 0.521 ns (P_OC3_TK2), a 1.75 ns loss that cannot come from a 2-deep adder; P_OC1/2/3 paths start at `oy/ky/kx_reg` with no divide/modulo.
- `P_OC2_TK2` (P_K=2, only 4 multipliers) has slack **0.005 ns**, ~100× worse than `P_OC3_TK2` (P_K=2, 6 multipliers, 0.521 ns). Slack is not monotonic in P_K or multiplier count; it is governed by the `tbase` decode/address path plus synthesis-run variability (different scratch dirs `var_tapx/var_tap22/var_tap35/var_ovl22`).
- The report's "rapid thinning" sequence omits `P_OC2_TK2` (0.005) and `P_OC3_TK2_OVL` (0.023), which are the two configs where the narrative breaks down most.

Required fix: re-explain the bottleneck (flattened tap decode with 32-bit `integer` `/ %` and address recomputation on the critical path, plus timing-driven sizing), and change the remedy to include registering/replacing `tbase` decode with incremental `ky/kx` counters (or a small lookup), in addition to balancing/pipelining the accumulator.

### MAJOR M2 — near-zero-slack configs treated as robust "MET"/Pareto/recommended points

- `P_OC3_TK9` and `P_OC3_TK5` report `Path 1: MET (0 ps)` (slack exactly 0; Genus stopped optimizing at the constraint). Formally `timing_met=true` and eligible per the lab rule, so including them is *procedurally* correct; the report does mention "0.000 ns" and "顶到 10 ns 的边". But it still presents them as normal Pareto points and recommends `P_OC3_TK2_OVL` as "想要均衡就选" while its slack is **0.023 ns** (and `P_OC2_TK2` 0.005, `P_OC3_TK3` 0.002). Recommending a 23 ps-margin design as the balanced choice without a robustness caveat is an overstatement an instructor would flag.
- The report also does not note that area at a binding 10 ns constraint includes timing-closure upsizing: the 95,090 µm² of TK9 and 33,151 µm² of OVL are "area at 10 ns with ~0 margin", not pure architectural area, so comparing them to configs with 2.27–2.47 ns slack confounds architecture cost with closure cost. (By contrast, lab2_1's 30 ns is non-binding for all 14 configs, slack 11.8–19.9 ns; the report never discusses this asymmetry.)
- Fix: add an explicit robustness paragraph: 0 ps is a boundary result; state that these points may fail under a different seed/effort/constraint and that their areas include timing-closure sizing; qualify the OVL recommendation with its 23 ps slack, or prefer a config with real margin (e.g. P_OC3_TK2 at 0.521 ns or P_OC3 at 2.273 ns) unless the 10 ns constraint is fixed and verified; report area×cycles as the explicit "性价比/均衡" metric.

---

## 7. Scientific soundness of the DSE methodology

| Aspect | Assessment |
|---|---|
| Same constraints/library/boundary | lab2_1: all 14 share identical `comparison_fingerprint`/`validation_fingerprint`; 30 ns ideal, GPDK045 typical, medium effort, core_area.v — fair. lab2_2: fixed 8 functional params, 10 ns ideal, top `conv_accel`, identical library/constraint/script hashes across all 9 — fair. (Report states the conditions but does not cite the fingerprints; raw data support it.) |
| Eligibility rule | 56/56 + `timing_met=true` (lab2_1) and 10/10 + timing_met (lab2_2) applied; all 14 / all 9 eligible; no excluded simulation-only configs. Correct per README. |
| Pareto definition | Matches README ("no other valid config ≤ in both and < in at least one"); tie handling (alusub vs pipe-fwd) correct; recomputed sets match tables, text and figures exactly. |
| Design-variable coverage | lab2_1: forwarding on/off, load-use interlock, branch stage, early load, ALU sharing, iterative multiplier (6 widths), serial FSM, combo — rich, isolates most mechanisms. lab2_2: P_OC {1,2,3}, P_K {1,2,3,5,9} at P_OC=3, OVL — adequate; grid is sparse (P_K only at P_OC=3 beyond 2; only one P_K=2 pair for the P_OC slope) so "P_OC 面积近似线性" is only weakly supported (3 points + 1 pair). |
| Confounding | (a) lab2_2 area at binding 10 ns includes timing-closure upsizing (M2); (b) non-monotonic slack (0.005 vs 0.521 ns at the same P_K) indicates synthesis variability not discussed; (c) lab2_1 small area deltas (nohaz/bid −0.03%, iter-mul32 −0.59%) are treated as real without noting they are near synthesis noise; (d) combo interaction not decomposed (m8). |
| Area-only, no power | Lab asks only area + performance, so omission of power is acceptable for grading; but the report uses "性价比/最划算" language without any energy or area–delay metric. Add a scope sentence ("power/energy not reported by the DSE flow") and ideally area×cycles or energy proxy (m3). |
| Area breakdown | lab2_1 gives a solid storage-share breakdown (82.1% from area.rpt hierarchy). lab2_2 has only flat area.rpt, so the claims "乘法器和权重读端口成倍增加" are unquantified; a gates.rpt-based multiplier/FF count comparison would substantiate the P_K area cost (m3). |
| "性价比最高/均衡/最划算" claims | lab2_1 nohaz/bid: justified (strictly dominate baseline). lab2_2 OVL "最划算": justified only as a marginal elasticity (+10.05% area for −22.31% cycles) and as ADP minimum (10.04e6), but the report does not state the criterion; "均衡" recommendation ignores 23 ps slack (M2). |

---

## 8. Coverage of lab / course requirements

| Requirement (README) | Covered? |
|---|---|
| lab2_1 design approach, AI generation/modification, interface & timing, full tests, waves, DSE (area vs mean CPI, Pareto, variable impact) | Yes: §2.1–§2.5; 4-bug AI iteration table is excellent; waves 3-2/3-3 serve the mechanism discussion. |
| lab2_2 design approach (dataflow, buffering/reuse), AI generation/modification, interface & timing, full tests, waves, DSE (area vs avg cycles, Pareto, trade-offs) | Design/interface/timing/cycle model/Pareto: yes. Dataflow/reuse: present but nominal (see m4). AI process: present but much thinner than lab2_1 (m5). |
| Report lists C09 f1, C10 f1/f2 cycles, average, area, timing per config | Yes (table, all 9, values verified). |
| Same functional scale/library/constraints | Yes (stated; fingerprints verified in raw). |
| Keep source/params, full logs, synthesis summaries for reproducibility | §4.1–§4.2 describe the layout and commands; configs/ snapshots + results exist. Note: lab2_2 `architecture_params` is `{}` for all 9 (RTL-default baking), so mapping config↔params relies on source sha256/snapshots (m5). |
| No modification of given files | Stated and evidenced by hash checks; consistent with `results/verify` evidence. |

---

## 9. Findings and concrete improvements

### BLOCKER
- None.

### MAJOR
1. **M1 (§3.5, timing-cliff cause).** "每拍 P_K 深的串行累加链" is not the dominant cause; raw `timing.rpt` shows the critical path starts at `tbase_reg` through 32-bit `tbase+j` add, `/K_W` and `%K_W` decode, 32-bit index arithmetic, FF-array mux, 8×8 multiply, and a ~0.95 ns accumulator tail. P_K=2 already loses 1.75 ns; P_OC2_TK2 (P_K=2) has 0.005 ns vs P_OC3_TK2 0.521 ns. Fix the explanation and add the index-decode remedy (incremental ky/kx or registered decode) alongside adder-tree/pipelining.
2. **M2 (§3.5, robustness/recommendation).** Add an explicit caveat that 0.000/0.002/0.005/0.023 ns slacks are boundary "MET" results with no margin; that these areas include timing-closure sizing at 10 ns; that slack is non-monotonic across runs (synthesis variability); and either qualify the "P_OC3_TK2_OVL 想要均衡就选" recommendation with its 23 ps slack or pick a margin-comfortable point. State the "性价比" metric (area×cycles: OVL is the minimum at 10.04e6).

### MINOR
3. **m1 (§2.4).** "earlyld 和 nohaz 省的是访存停顿": nohaz removes load-use hazard bubbles (31,338 cycles, 19 cases, ≤51,833 dynamic loads), not the 5-cycle memory wait stall; distinguish the two mechanisms (data support both as load-related).
4. **m2 (§2.2 vs §2.4).** `wb_hold` is presented as needed to keep the forwarding source alive during `mem_stall_w`, but §2.4 admits it is a "冗余转发源"; RTL shows `mem_wb_result_reg`/`mem_wb_dest_idx_reg` are retained during stalls (only valid/dest_we cleared). Reconcile the wording.
5. **m3 (scope caveats).** Add a short "limitations" paragraph: no power/energy (flow reports cell area and timing only); no lab2_2 area breakdown (flat area.rpt); lab2_1's 30 ns is non-binding (slack 11.8–19.9 ns) while lab2_2's 10 ns is binding for P_K≥2; small lab2_1 area deltas are near synthesis noise; "P_OC linearity" is from 3 points + 1 pair; clarify "每加一路 P_OC".
6. **m4 (§3.2, dataflow/reuse).** Because all of `xmem` and `wmem` are FF-resident, "output-stationary" is nominal; quantify reuse (each weight read OUT_H·OUT_W times from wmem; one x shared across P_OC lanes per cycle; no explicit weight/input stationary register reuse) and clarify that the tail channel masking is done by `oc_i < OUT_C` weight-zeroing in CALC while `active_c` bounds EMIT.
7. **m4b (§3.5/§3.4).** State that OVL's CALC-freeze path under deep backpressure is not exercised by the public TB (audit note; stalls are absorbed by the 10-vs-3 cycle slack), and add the explanation for why C03/C06/C07 stay at 303; ideally add a directed long-stall test.
8. **m5 (§3.3, AI process / reproducibility).** lab2_2's AI generation/modification narrative is one paragraph ("first try 10/10"); add what was generated/modified, how the 8 variants were created/debugged, and note that DSE params were baked into RTL defaults (`architecture_params: {}`), with a config↔(P_OC,P_K)↔sha256 table.
9. **m6 (§4.2/§1).** Remove/anonymize the personal SSH login (`s2400012891@10.129.70.17:11136`) and consider whether the GitHub account/repo name belongs in a course report.
10. **m7.** Add a footnote that the given `icache.v` macro `ICACHE_IDX_BITS=5` (ICACHE_LINES=32) is inconsistent with the actual 7-bit index / `cachemem128x64` (128 lines), so "128 行" is intentional and correct.
11. **m8 (§2.5).** Note that `pipe-combo`'s CPI gain (0.3354) is ~0.0245 CPI less than the sum of its three individual component gains (0.3599) — a small interaction worth one sentence.

### NOTE
12. **N1 (§2.4).** 30,078 "等取指" cycles is model-derived (`I + 9 + 6·(ceil(I/2)−1)`), not instrumented; "约" is fine, but say "按顺序取指模型推算" to avoid implying a hardware counter.
13. **N2.** The 56-test mean CPI includes 10 near-duplicate test pairs (e.g. `07-btest1`/`btest1`), effectively double-weighting them; the lab mandates equal weighting, so no change needed, but a one-line interpretation caveat would be rigorous.
14. **N3.** §4.1/§4.2 do not say which RTL is the final submitted design relative to the DSE winner (`pipe-fwd` baseline vs `pipe-combo`, `P_OC=1` vs `P_OC3_TK2_OVL`); clarify that the submitted baseline is the functionally verified implementation and DSE variants are exploratory (implies `pipe-combo` dominates the submitted baseline, which is fine if stated).
15. **N4.** §2.5 only quotes the "大程序取指受限" analysis for straight-line tests; noting that the given I-cache is unmodifiable and is the floor on mean CPI would frame the tiny area/CPI trade space better.
16. **N5.** Figures and tables are internally consistent (verified stars/labels against data; Pareto dots are order-consistent); no rendering/placeholder issues found in the 12-page PDF.

---

## 10. Final assessment

- **Technical correctness of RTL descriptions:** high. Every lab2_1 pipeline/forwarding/hazard/branch/memory/commit claim and every lab2_2 FSM/EMIT/cycle-model/masking/OVL claim checked against RTL, TB and VCDs and found accurate; the only wording wrinkles are `wb_hold` necessity, `nohaz` "访存停顿", and the nominal output-stationary/reuse framing.
- **DSE data integrity:** excellent. All 14 + 9 table rows, deltas, Pareto sets, figures and key derived statistics reproduce from raw artifacts; tie handling and eligibility are correct.
- **DSE interpretation:** strong for lab2_1; weak for lab2_2 timing (M1) and over-confident for near-zero-slack points/recommendation (M2).
- **Scientific method / caveats:** fair comparison conditions are met and (for lab2_1) fingerprinted; missing explicit discussion of power/energy, area breakdown for lab2_2, 10 ns vs 30 ns binding effects, synthesis variability, and robustness margins.
- **Requirement coverage:** complete, including AI-process disclosure, waves, full logs and reproducible commands; lab2_2 AI process and dataflow/reuse discussion could be fuller.

**Grade: Good** — a rigorous, reproducible, honestly audited report whose main deductions are the lab2_2 timing-bottleneck misattribution and the uncaveated recommendation of a 23 ps-slack configuration, plus several minor caveat/terminology gaps. Fixing M1/M2 and adding the limitation paragraph would move it to Excellent.
