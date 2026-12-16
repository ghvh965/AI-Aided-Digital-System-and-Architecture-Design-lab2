# Wave-4 verification — waveform figures, scripts and captions (final lab2 build)

Scope: wave-4 check of the three waveform figures, the two plot scripts and the three figure
captions in the final lab2 build at `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`.
Only this file (`results/verify/v4_wavecheck.md`) was written. No other workspace file was
modified by this check; `git` was not run. All scratch work (independent VCD parser, mirrored
copy of the plot scripts, regenerated PNGs, print-scale copies, crops) was done outside the
repo in `C:\Users\DELL\AppData\Local\Temp\v4check\`.

## 0. Verdict

**PASS WITH FIXES**

* Figures, scripts, captions, PDF and zip payload are all consistent and factually correct
  against the raw VCDs (see §3–§6). The three current PNGs are reproduced **byte-for-byte** by
  the current scripts + VCDs run from a temp mirror; every statement in the rendered notes and
  in captions 图 3-1 / 图 3-2 / 图 3-3 is reproduced by the VCDs; the PDF embeds the current
  assets pixel-identically and its captions equal the HTML captions verbatim; the zip's VCDs,
  README, PNGs and PDF are byte-identical to the workspace files.
* **One fix required (Low, documentation only):** `results/vcd/README.txt` §4 has two stale
  numbers (also mirrored in the zip's `EVIDENCE_OPTIONAL/waveforms/README.txt`):
  * line 67 `report/vcd_plot_lab21.py   34737  (791 lines)` → actual **34804 B** (791 lines);
  * line 70 `report/assets/wave_lab21_mem.png  506560  (2400 x 1813 px, 150 dpi)` → actual
    **2400 x 1812 px** (byte size 506560 is correct).
  Fix: correct these two values in `results/vcd/README.txt` and re-run the packager so the zip
  carries the corrected README. No figure, script, caption, HTML or PDF change is needed.
* **Build revision observed during the check:** a concurrent process revised the build at
  22:11:43–22:15:51 while this check was running. The task-context values (mem PNG 498417 B,
  PDF sha256 `7a8b05ff…`) belong to the 22:00 build; the final build (snapshot below, stable
  from 22:15:51) has mem PNG 506560 B and PDF sha256 `777d9b17…`. The revised note 4 and the
  revised 图 3-3 caption were re-verified against the VCDs and are correct (§4.2, §5.3). See I9.

## 1. Artifacts checked (final snapshot, stable from 22:15:51)

| Artifact | Bytes | Mtime (2026-12-16) | sha256 |
|---|---|---|---|
| `report/assets/wave_lab21_branch.png` | 288173 | 21:58:10 | `ccf2d19102a797c564b720d42549867de603b730835b0a25453ac7c179dace0a` |
| `report/assets/wave_lab21_mem.png` | 506560 | 22:11:45 | `0504500770f56f40e18c2bf62cf915f26fd7ccb753b55f6a5eef1a98baa6be09` |
| `report/assets/lab22_wave_C03.png` | 478083 | 21:57:50 | `4194648330510d03022149742a2155a415d1e06813d596d9f11419a2e516a99a` |
| `report/vcd_plot_lab21.py` | 34804 (791 lines) | 22:11:43 | `7c8e164365ccde82aba0f99b7b0bc0a108b0461baa0e22631f8a8996b14d7a29` |
| `report/vcd_plot_lab22.py` | 34439 (889 lines) | 21:57:04 | `e0f879b338d9f933b7af3af69e293cf73254962de4a2ece2507a264419218502` |
| `results/vcd/README.txt` | 5874 (81 lines, CRLF) | 22:11:57 | `09bfafb8e1de737475909bf17d2263b04b591ead48e4e4e5a9e94c6fe0def372` |
| `report/lab2_report.html` | 42772 | 22:15:37 | `d0405101eb1bfcb6eff8c3846d9a56464431daf13b4f0d49977cced07d203c1f` |
| `report/Lab2_Report_team12.pdf` | 1967218 (12 pages) | 22:15:39 | `777d9b179a40cac072a6f388a130317d0df2ab22bf8d5015f2513dbc61e0ed9c` |
| `submission/Lab2_Report_team12.zip` | 4147553 (399 entries) | 22:15:51 | `1cca8bffab23426e61edabfa8fcfeb29093277f7173522550e53bb559df44f52` |
| `results/vcd/lab21_04-branch.vcd` | 1447607 | 20:47 | `e9fc7784ec357d2849e68c82926497b764cc15401e796a79611bb3cfa4d26892` |
| `results/vcd/lab21_05-loop.vcd` | 1181675 | 21:31 | `b8808b5589959ad545c6fea23a36b2c5992d6b176d3e2de40f6a30f76118473f` |
| `results/vcd/lab21_12-copy.vcd` | 263724 | 21:31 | `a249dc386da388ce56832749b316cc0b526cee112f68eeaac387cfdc727d3e9d` |
| `results/vcd/lab22_C03.vcd` | 736564 | 20:48 | `6808e209cffa4491d13d466436c1b441c3c2bc8a09e8b9b830c47a51d2c2969b` |

Other assets embedded in the PDF/zip (not waveform figures): `fig_lab21_cpi_cases.png` 76108 B
`fde6e206…`, `fig_lab21_pareto.png` 78957 B `305babe7…` (changed in the 22:15 rebuild),
`fig_lab22_pareto.png` 84984 B `c00c9054…`.

What changed vs the 22:00 build (task context: branch 288173 / mem 498417 / C03 478083 B, PDF
`7a8b05ff…`):

* `vcd_plot_lab21.py` (34737 → 34804 B, same 791 lines): only note 4 text (cycles 51-55 load
  stall; cycles 52-55 MEM/WB bubble).
* `wave_lab21_mem.png` (498417 → 506560 B, still 2400 × 1812): pixel diff vs the 22:00 PNG is
  confined to rows y = 1602–1661, x = 75–1789, i.e. the two wrapped lines of note 4; all
  traces, labels, badges, shading and notes 1–3, 5–6 are pixel-identical.
* `results/vcd/README.txt` (5801 → 5874 B, 80 → 81 lines): mem "Shows" paragraph and §4 mem
  PNG row updated; §4 lab21 script row left at the old size (L1) and the mem PNG height set
  to 1813 (L2).
* `build_report.py` caption 图 3-3 updated; HTML/PDF/zip rebuilt at 22:15:37–22:15:51
  (branch PNG, lab22 script/PNG and all four VCDs unchanged).

Provenance by mtime and by re-render:

* `vcd_plot_lab22.py` (21:57:04) < `lab22_wave_C03.png` (21:57:50);
  `vcd_plot_lab21.py` (22:11:43) < `wave_lab21_mem.png` (22:11:45);
  README (22:11:57) < HTML (22:15:37) < PDF (22:15:39) < zip (22:15:51).
* Re-render in a fresh temp mirror (`Temp\v4check\root2\report\vcd_plot_lab21.py` + copies of
  the VCDs), run at 22:16:
  * `python report/vcd_plot_lab21.py` → exit 0, both figures written (288173 / 506560 B)
  * `python report/vcd_plot_lab21.py branch` → exit 0
  * `python report/vcd_plot_lab21.py mem` → exit 0
  * `python report/vcd_plot_lab21.py --info results/vcd/lab21_05-loop.vcd` → exit 0
  * both lab21 outputs are **byte-identical** to the workspace PNGs (sha256 above).
* `python report/vcd_plot_lab22.py --vcd results/vcd/lab22_C03.vcd --out <temp>\lab22_wave_C03.png`
  → exit 0; output 478083 B, sha256 `41946483…a99a`, **byte-identical** to the workspace PNG.

## 2. Cycle conventions and independent recomputation

An independent stdlib VCD parser (`Temp\v4check\vcdlib.py`) was written for this check; the
scripts' own numbers were only used for comparison.

* lab21 VCDs: `$timescale 100 ps`; clock posedges every **50 units** at `t = 50c + 25`
  (first posedge 25); cycle *c* value sampled at `t = 50c + 49` (x = c + 0.48); figure x axis
  `x = t/50 − 0.5`, so tick *c* is the rising edge that **starts** cycle *c*.
  Posedges: 04-branch 2015, 05-loop 1039, 12-copy 280 → 2011 / 1035 / 276 testbench cycles
  (4 extra posedges each for reset/drain), matching the README PASS lines.
* lab22 VCD: `$timescale 1 ps`; clock period **10000 ps (10 ns)**, posedges at 5000 + 10000n.
  Frame 1: `start` accepted at `t_start = 1195000 ps` (1195 ns, busy 0→1), frame end at
  `t_end = 20925000 ps` (busy 1→0, done 0→1) → **1973 cycles**. Frame cycle *k* = k-th clock
  period after start acceptance (x ∈ (k−1, k] with `x = (t − t_start)/10000`); values sampled
  at `t_start + k·10000 − 1 ps`; tick *k* is the rising edge that **ends** frame cycle *k*.
  (Convention note, by design: lab22 ticks mark cycle ends, lab21 ticks mark cycle starts;
  both are stated on the x-axis of each figure and followed consistently by caption/figure.)

## 3. Figures — visual inspection

Each current PNG was viewed with the Read tool at full resolution, as a 975-px-wide
print-scale copy (≈ 165 mm at 150 dpi, LANCZOS; the HTML embeds lab21 at 92 % = 167.4 mm and
lab22 at 95 % = 172.9 mm), and as 1:1/2× crops of the dense regions. All three are RGBA with
alpha min = max = 255 (opaque), PNG pHYs 150.01 dpi.

| Figure | Pixels | Ink margins L/R/T/B (px) | Notes lines | Max right of notes | Legend | Result |
|---|---|---|---|---|---|---|
| `wave_lab21_branch.png` | 2400 × 1187 | 26 / 17 / 18 / 15 | 5 (script: 5) | x = 2335 (64 px margin) | none (subtitle key + numbered notes) | PASS |
| `wave_lab21_mem.png` (new) | 2400 × 1812 | 27 / 16 / 18 / 14 | 10 (script: 10) | x = 2343 (56 px margin) | none (subtitle key + numbered notes) | PASS |
| `lab22_wave_C03.png` | 2550 × 1729 | 31 / 22 / 18 / 15 | 8 (script: 8) | x = 2477 (72 px margin) | 2 × 2 box, complete | PASS |

No text is cut at any border; the last sentence of the lab21 mem note 6 ("…belong to this
load/store.") is complete. (PNG pixel dims verified from the IHDR: branch 2400 × 1187,
mem 2400 × 1812, C03 2550 × 1729.)

### 3.1 `wave_lab21_branch.png` (source `lab21_05-loop.vcd`)

* Title 1 line, subtitle 2 lines ("cycles 21-60 (40 cycles)", "always-taken loop branch `bgt`
  at PC 0x8 -> target 0x4", shading key) and x-axis caption 2 lines complete.
* Ticks 21…61; bus row `if_stage_pc` labels `0x8, 0xc, 0x10, 0x4, 0x8, …` in every 1-cycle
  cell (40 cells, all drawn, fit-clamped bold; smallest text in the three figures but readable
  at 975 px). Values match the VCD per-cycle: 21:0x8, 22:0xc, 23:0x10, 24:0x4, 25:0x8 …,
  59:0x10, 60:0x4.
* Yellow shading on exactly `[23,24), [27,28), …, [59,60)` (10 redirect pulses); blue shading
  on `[24,25), [28,29), …, [60,61)` (10 flush cycles). Bit rows `redirect`,
  `if_valid_inst_out`, `if_id_valid_inst`, `id_ex_valid_inst`, `ex_mem_valid_inst`,
  `mem_wb_valid_inst` match the VCD; `mem_stall_w` and `load_use_stall` are flat 0.
* Badges: 1 above the redirect pulse at 23.5; 2 between the `if_id_valid_inst` /
  `id_ex_valid_inst` rows at 24.5 (in the bubble gap, touches no trace); 3 above the PC bus
  at 24.5. Digits legible; no overlap.

### 3.2 `wave_lab21_mem.png` (source `lab21_12-copy.vcd`, final revision 506560 B)

* Ticks 47…57; title/subtitle/x-axis caption complete. Rows and labels verified against the
  per-cycle table in §4.2: `if_stage_pc` 0xc / 0x10 / 0x14 / 0x18 (50–56) / 0x1c (56–57);
  `dmem_command` and `proc2mem_command` NONE / STORE (50–51) / LOAD (51–52) / NONE;
  `proc2mem_addr` 0x8 / 0x10 / 0x1008 (50–52) / 0x18 (52–57); `proc2mem_data` 0x0 / 0xa (50–51)
  / 0x0; `mem2proc_response` 0x0, 0x1 cell [50.7,51.7), 0x2 cell [51.7,52.7), 0x0 (label
  "0x1" centred at x ≈ 51.2, "0x2" at x ≈ 52.2); `mem2proc_tag` 0x1 [49.7,50.7), 0x0,
  0x2 [55.7,56.7), 0x0; `mem2proc_data` 0x555 [49.7,50.7), 0xa [55.7,56.7), x elsewhere;
  `mem_stall_w` high [50.0,50.7) and [51.0,55.7); `load_use_stall` high [50.0,51.0);
  valid bits and commit rows as in the table. Red shading = the two high spans of
  `mem_stall_w` (slight 0.3-cycle white gap at 50.7–51.0).
* Badges 1 (50.5, STORE), 2 (51.5, LOAD), 3 (52.2, response=2), 4 (54.0, mem_stall_w high),
  5 (56.2, tag 2 / data 0xa), 6 (56.5, commit) are all visible and correctly placed. Cosmetic:
  at 1:1 zoom the bottom rims of badges 1/2 graze the tops of the STORE/LOAD glyphs (both
  words remain fully legible; no glyph is cut). Badge 6 belongs to note 5 (commit); note 6
  (shared bus) has no badge — see I3.
* Notes block: 10 lines, all complete; the revised note 4 is rendered as two lines ("4. Cycles
  51-55: mem_stall_w = 1 (load stall: request cycle 51 + wait cycles 52-55) freezes the
  pipeline: if_stage_pc holds 0x18, / IF/ID and EX/MEM hold (ex_mem_valid_inst = 1); during
  cycles 52-55 MEM/WB is forced to a bubble (mem_wb_valid_inst = 0)."). This is the only
  pixel region that differs from the 22:00 revision.

### 3.3 `lab22_wave_C03.png` (source `lab22_C03.vcd`)

* Title 1 line, subtitle 2 lines (window 1945–2004, 60 cycles; 90 outputs in 1973 cycles;
  start at t = 1195 ns; scope `conv_accel_tb.c03`), x-axis label with the cycle convention.
* Callouts: "STALL 1: cycles 1948–1950 … out_data=0x0000034E (846) held" (arrow to x ≈ 1949),
  "STALL 2 (final beat): cycles 1970–1972 … out_data=0x000003AC (940) held" (arrow to
  x ≈ 1971), "FINAL HANDSHAKE at rising edge k = 1973 … busy 1->0, done 0->1, state -> IDLE;
  done is high for one cycle (cycle 1974)" (arrow to the dashed green line at k = 1973). All
  three blocks are mutually clear and clear of the dashed line; no text touches a border.
* Rows verified: `rst_n`=1, `start`=0 throughout; `busy` high to 1973 then 0; `out_valid`
  high [1947,1951) and [1969,1973); `out_ready` low [1947.5,1950.5), [1958.5,1961.5),
  [1969.5,1972.5); `done` high [1973,1974); `state` CALC [1944,1947), EMIT [1947,1951),
  CALC [1951,1969), EMIT [1969,1973), IDLE [1973,2004); `out_data` 0x0000034E (846) until
  1951, transition glyphs, 0x000003AC (940) [1961,1973), 0x00000000 (0) [1973,2004).
  In-bus labels are fit-clamped (`state` 15.0 pt, `out_data` 13.3 pt) and sit fully inside
  their cells; the first label `0x0000034E (846)` (7-cycle cell starting at the left axis
  edge x = 1944) is complete, not clipped.
* Orange stall shading is drawn on the exact raw spans [1947.5,1950.5) and [1969.5,1972.5);
  the callout cycle ranges 1948–1950 / 1970–1972 are the per-cycle samples (see §5.1 note).
* Ticks 1945, 1950, …, 2000 (step 5); the left edge 1944 and right edge 2004 are unlabeled
  axis limits (the subtitle gives the cycle range 1945–2004).
* Legend (2 columns × 2 rows: back-pressure stall, final handshake edge, out_data bus, state
  bus) is fully visible between the x-axis label and the notes; 8 note lines complete.

## 4. Scripts — assertions, console output and rendered note lines vs VCD

### 4.1 `vcd_plot_lab21.py` — branch figure (`lab21_05-loop.vcd`)

Independent recomputation (sample at t = 50c + 49):

* `redirect = 1` in the window at **23, 27, 31, 35, 39, 43, 47, 51, 55, 59** (10 pulses, each
  raw width 50 units = 1 cycle, gap always 4). Whole dump: **254** sampled pulses at cycles
  19, 23, …, 1031 (plus one zero-width delta glitch at t = 51775, x = 1035.0, which belongs
  to no cycle — it is the final not-taken iteration).
* At every redirect cycle c in the window: `id_ex_IR = 0xfc1ffffe` (the `bgt`),
  `id_ex_valid_inst = 1`, `ex_take_branch_w = 1`, `ex_branch_target_w = 0x4`,
  `if_stage_pc = 0x10`, `if_valid_inst_out = 0` (fetch beyond the 4-instruction program).
* At c+1: `if_id_valid_inst = 0`, `id_ex_valid_inst = 0`, `if_stage_pc = 0x4`,
  `if_id_IR = 0`, `if_id_NPC = 0` (IF/ID cleared); raw spans `if_id_valid_inst = 0` on
  [c+1, c+2), `id_ex_valid_inst = 0` on [c+1, c+3). PC sequence c, c+1, c+2, c+3, c+4 =
  0x10, 0x4, 0x8, 0xc, 0x10 (refill 0x8, 0xc, 0x10).
* `mem_stall_w` and `load_use_stall` have only `x` (t=0) and `0` in the whole dump.
* Console: `redirect cycles in window 21..60: [23, 27, 31, 35, 39, 43, 47, 51, 55, 59]`,
  `branch checks OK: every redirect=1 at cycle c gives if_id_valid=0, id_ex_valid=0 and
  if_stage_pc=0x4 at cycle c+1`. Assertion matches the VCD.
* RTL agrees (`lab2/lab2_1/verilog/pipeline.v`): `redirect = id_ex_valid_reg &&
  ex_take_branch_w && !mem_stall_w`; on redirect `if_id_* <= 0` and `id_ex_valid_reg <= 0`
  plus control fields cleared. Two wrong-path slots are squashed per taken branch
  (`call_pal` at 0x0c in IF/ID, fetch at 0x10 in IF); loop period is 4 cycles for a
  2-instruction loop → 2-cycle penalty.

| Figure text (rendered notes / subtitle) | Recomputed from VCD | Result |
|---|---|---|
| Note 1: redirect = 1 every 4 cycles (23, 27, 31, …, 59); taken branch in ID/EX; `ex_take_branch_w = 1`; `ex_branch_target_w = 0x4` | 10 pulses at 23…59 step 4; `id_ex_IR`=bgt, `id_ex_valid`=1, `ex_take_branch_w`=1, `ex_branch_target_w`=0x4 at all 10 | PASS |
| Note 2: flush cycle (24, 28, …, 60) `if_id_valid_inst = 0`, `id_ex_valid_inst = 0`; `if_valid_inst_out = 0` already in the redirect cycle | confirmed at all 10 flush cycles; `if_valid_inst_out`=0 at all 10 redirect cycles | PASS |
| Note 3: one cycle after redirect, `if_stage_pc` jumps from 0x10 (wrong-path) to 0x4 and refills 0x8, 0xc, 0x10; 10 taken branches in window | PC(c)=0x10, PC(c+1)=0x4, 0x8, 0xc, PC(c+4)=0x10; 10 redirects in 21–60 | PASS |
| Note 4 / subtitle: `mem_stall_w` and `load_use_stall` stay 0 throughout; bubbles purely branch-induced | both signals constant 0 over the whole dump | PASS |
| Subtitle: "always-taken loop branch `bgt` at PC 0x8 -> target 0x4" | 254 taken redirects + final not-taken fall-through (cycle 1035, `call_pal` at 0x0c halts); within the plotted window all 10 are taken | PASS (see I4) |

### 4.2 `vcd_plot_lab21.py` — mem figure (`lab21_12-copy.vcd`)

Independent per-cycle values (sample t = 50c + 49; `resp`=`mem2proc_response`,
`tag`=`mem2proc_tag`, `din`=`mem2proc_data`):

| c | if_stage_pc | dmem/proc2mem cmd | proc2mem addr / data | resp | tag | din | stall | load_use | if_id | id_ex | ex_mem | mem_wb | commit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 47 | 0xc | 0 / 0 | 0x8 / 0x0 | 0 | 0 | x | 0 | 0 | 1 | 0 | 0 | 1 | en=0, data=0x..ffe1 |
| 48 | 0x10 | 0 / 0 | 0x10 / 0x0 | 0 | 0 | x | 0 | 0 | 1 | 1 | 0 | 0 | en=0, data=0x..ffe1 |
| 49 | 0x14 | 0 / 0 | 0x10 / 0x0 | 0 | 0 | x | 0 | 0 | 1 | 1 | 1 | 0 | en=0, data=x |
| 50 | 0x18 | **2 STORE / 2** | 0x1008 / **0xa** | 0 | 1 | 0x555 | **1** | **1** | 1 | 1 | 1 | 1 | en=1, data=0xa |
| 51 | 0x18 | **1 LOAD / 1** | 0x1008 / 0x0 | 1 | 0 | x | **1** | 0 | 1 | **0** | 1 | 1 | en=0, data=0x1008 |
| 52 | 0x18 | 0 / 0 | 0x18 / 0x0 | **2** | 0 | x | **1** | 0 | 1 | 0 | 1 | **0** | en=0, data=0x1008 |
| 53 | 0x18 | 0 / 0 | 0x18 / 0x0 | 0 | 0 | x | **1** | 0 | 1 | 0 | 1 | **0** | en=0, data=0x1008 |
| 54 | 0x18 | 0 / 0 | 0x18 / 0x0 | 0 | 0 | x | **1** | 0 | 1 | 0 | 1 | **0** | en=0, data=0x1008 |
| 55 | 0x18 | 0 / 0 | 0x18 / 0x0 | 0 | 0 | x | **1** | 0 | 1 | 0 | 1 | **0** | en=0, data=0x1008 |
| 56 | 0x1c | 0 / 0 | 0x18 / 0x0 | 0 | **2** | **0xa** | **0** | 0 | 1 | 1 | 0 | **1** | **en=1, data=0xa** |
| 57 | 0x20 | **2 STORE / 2** | 0x1108 / 0xa | 0 | 0 | x | 1 | 0 | 1 | 1 | 1 | 0 | en=0, data=0x1008 |

So **`mem_stall_w` = 1 at cycles 50, 51, 52, 53, 54, 55 and 0 at cycle 56** — confirmed.

Raw transitions (x = t/50 − 0.5):

* `mem_stall_w`: 1 on **[50.0, 50.7)**, 0 on [50.7, 51.0), 1 on **[51.0, 55.7)**, 0 from 55.7
  (next pulse [57.0, 57.7)). README's "50.0–50.7 and 51.0–55.7" verified.
* `load_use_stall`: 1 on [50.0, 51.0), else 0.
* `dmem_command` / `proc2mem_command`: STORE [50.0,51.0), LOAD [51.0,52.0), NONE [52.0,57.0),
  STORE [57.0,58.0) at addr 0x1108 data 0xa.
* `mem2proc_response`: 0x1 on [50.7,51.7), 0x2 on [51.7,52.7), then 0 (memory model updates on
  the clock negedge + 1 time unit, hence transitions at c+0.7).
* `mem2proc_tag` / `mem2proc_data`: tag 1 / 0x555 on [49.7,50.7); tag 0 on [50.7,55.7);
  tag 2 / 0xa on [55.7,56.7).
* `mem_stage_0.state` / `mem_stage_0.tag` (RTL: `S_IDLE=0`, `S_WAIT=1`): WAIT / tag 2 on
  [52.0,56.0), IDLE / tag 0 otherwise. `mem_stage_0.accepted` = 1 continuously on
  [50.7, 52.0): 50.7–51.0 for the store (`done`=1 → `mem_stall_w` dips to 0 at 50.7);
  51.0–51.7 on the lingering response=1 while the load sits in EX/MEM (no posedge inside that
  interval); 51.7–52.0 with response=2 → at posedge 52.0 (`accepted && ex_mem_rd_mem`)
  `state`←S_WAIT and `tag`←2. `data_ready` = `done` = 1 on [55.7, 56.0).
* Pipeline-register hold check (for note 4 / caption): `if_stage_pc` = 0x18 raw [50.0,56.0);
  `if_id_IR` = 0x..100 and `if_id_NPC` = 0x18 constant raw [50.0,56.0) (constant through
  cycles 51–55); `id_ex_valid_inst` = 0 raw [51.0,56.0); `ex_mem_valid_inst` = 1 raw
  [49.0,56.0) with `ex_mem_alu_result` = 0x1008 held from 50.0; `mem_wb_valid_inst` = 0 raw
  [52.0,56.0) (it is 1 at cycles 50 and 51). On `mem_stall_w` the RTL (pipeline.v) holds
  IF/ID, ID/EX and EX/MEM and clears MEM/WB valid/control; the stall edges are 52.0–55.0.
* Pinpointing the origin of tag 1 / 0x555: `imem_command = LOAD` at addr 0x28 during cycle 45,
  `imem_accept = 1` at x = 45.7 (response 1), `imem_fill_pending = 1` / `imem_fill_tag = 1`
  from x = 46.0 to 50.0 → the tag 1 / data 0x555 cell at cycle 50 is the I-cache fill for the
  fetch of PC 0x28, not the store.
* Console: `mem_stall_w=1 cycles in window 47..56: [50, 51, 52, 53, 54, 55]`;
  `mem checks OK: store c50 -> load c51 -> response tag 2 c52 -> stall c50-c55 -> tag 2/data
  0xa c56 (commit)`. All programmatic assertions in the script (listed in the code) match the
  VCD.

| Rendered note (final script, 34804 B) | Recomputed from VCD | Result |
|---|---|---|
| 1. Cycle 50: `dmem_command = BUS_STORE`: store 0xa to 0x1008; `mem_stall_w = 1` for this cycle until the memory accepts it (`mem2proc_response = 1` in cycle 51) | STORE, addr 0x1008, data 0xa, raw [50,51); `mem_stall_w`=1 at the cycle-50 sample, dips 0.7–1.0 when the store is accepted (`accepted`/`done` at x=50.7); response=1 sampled at cycle 51 (raw pulse [50.7,51.7)) | PASS |
| 2. Cycle 51: `dmem_command = BUS_LOAD`: load from 0x1008; load-use hazard already inserted an ID/EX bubble (`load_use_stall = 1` in cycle 50, `id_ex_valid_inst = 0` in cycles 51-55) | LOAD, addr 0x1008, raw [51,52); `load_use_stall` raw [50.0,51.0) (= cycle 50 only); `id_ex_valid_inst = 0` sampled 51,52,53,54,55 and 1 at 56 (raw [51.0,56.0)) | PASS |
| 3. Cycle 52: `mem2proc_response = 0x2`: load accepted with tag 2 (`mem_stage_0.state = S_WAIT`, `tag = 2`); response then returns to 0 while the memory counts latency | response=2 sampled at 52 (raw [51.7,52.7)); state=WAIT, tag=2 raw [52.0,56.0); response=0 sampled 53–55 | PASS |
| 4. **Cycles 51-55**: `mem_stall_w = 1` (load stall: request cycle 51 + wait cycles 52-55) freezes the pipeline: `if_stage_pc` holds 0x18, IF/ID and EX/MEM hold (`ex_mem_valid_inst = 1`); during cycles 52-55 MEM/WB is forced to a bubble (`mem_wb_valid_inst = 0`) | sampled 51–55: `mem_stall_w`=1, PC=0x18, `if_id_IR/NPC` constant (50.0–56.0), `ex_mem_valid_inst`=1 held, `mem_wb_valid_inst`=0 at 52–55 and 1 at 50/51; cycle 51 is the load request cycle (BUS_LOAD at 51, response=2 at 51.7), 52–55 are S_WAIT cycles; RTL holds IF/ID, ID/EX, EX/MEM and bubbles MEM/WB on `mem_stall_w` (ID/EX is also held; `id_ex_valid_inst`=0 per note 2) | PASS |
| 5. Cycle 56: `mem2proc_tag = 0x2` returns `mem2proc_data = 0xa`: `mem_stall_w = 0`, the load enters MEM/WB and commits (`pipeline_commit_wr_en = 1`, `pipeline_commit_wr_data = 0xa`); the next store begins in cycle 57 | tag 2 / data 0xa raw [55.7,56.7), sampled at 56; `mem_stall_w` fell at 55.7 (0 at 56); `mem_wb_valid_inst`=1, commit en=1, data=0xa at 56 (raw [56,57)); STORE 0xa → 0x1108 at cycle 57 | PASS |
| 6. `proc2mem_*` is the shared I/D bus: mem2proc response/tag events not aligned with `dmem_command` (e.g. tag 1 / data 0x555 at cycle 50) are background I-cache line fills; only the `dmem_command`-aligned events belong to this load/store | tag 1 / 0x555 at cycle 50 traced to the I-cache fill for fetch 0x28 (imem LOAD cycle 45 → response at 45.7 → fill_pending/tag=1 46.0–50.0). Load's own response=2 (raw [51.7,52.7)) and tag 2/0xa ([55.7,56.7)) both belong to the D-side sequence; see nuance I6 | PASS |

#### 4.2.1 The "51-55" vs "52-55" wording (resolved in the final build)

* `mem_stall_w` sampled = 1 at 50, 51, 52, 53, 54, 55 and 0 at 56 (raw [50.0,50.7) and
  [51.0,55.7)); the complete high interval is cycles **50–55**. The script's assertion
  (`[50, 51, 52, 53, 54, 55]`), its console line (`stall c50-c55`), README §3 ("mem_stall_w is
  high over cycles 50-55 (continuous intervals 50.0-50.7 and 51.0-55.7)") and the final note 4
  ("Cycles 51-55: mem_stall_w = 1 (load stall: request cycle 51 + wait cycles 52-55)") are
  mutually consistent: cycle 50 belongs to the store wait, cycles 51–55 to the load
  (request 51 + wait 52–55).
* The freeze / MEM-WB bubble effect applies to cycles 52–55 only: in cycles 50 and 51
  `mem_wb_valid_inst = 1`; at the posedge ending cycle 51 (x = 52.0) the first `mem_stall_w`-
  induced hold/bubble edge occurs. Hence "during cycles 52-55 MEM/WB is forced to a bubble"
  (note 4) and "其中 cycles 52–55 给 MEM/WB 插气泡" (caption) are exact; "冻结前三级
  （IF/ID、ID/EX、EX/MEM）" applies to 51–55 as stated.
* No stale "52-55 only" statement remains: the final caption, note 4 and README all give
  cycles 51–55 for the load stall/freeze and 52–55 for the MEM/WB bubble.

### 4.3 `vcd_plot_lab22.py` (`lab22_C03.vcd`)

Independent recomputation:

* Clock period 10000 ps; posedges first 5000, last 41305000 (4131 edges, 2 busy pulses).
  Frame 1: `t_start` = 1195000 ps, `t_end` = 20925000 ps → 1973 cycles; 90 output handshakes
  in frame 1 (handshake cycles 22, 41, 60, 81, 103, …, 1929, 1951, 1973).
* `rst_n` = 1 from t = 30000 ps; `start` = 0 for the whole window (last start change at
  1200000 ps). Window x ∈ [1944, 2004] = frame cycles 1945–2004 (60 cycles).
* Stall groups (sampled): 88 groups / 263 cycles in frame 1 (87 groups of 3 + one of 2 at
  79–80); in the window exactly **[1948, 1949, 1950]** and **[1970, 1971, 1972]**; raw stall
  condition spans [1947.5,1950.5) and [1969.5,1972.5).
* `out_data`: 0x0000034E = **846** constant through 1945–1951 (accepted at edge 1951,
  handshake span [1950.5,1951.0)); 0x000003AC = **940** constant from 1961 through 1973
  (accepted at edge 1973, handshake span [1972.5,1973.0)). No raw `out_data` changes inside
  either stall span.
* At edge k = 1973 (t = 20925000 ps): `out_valid`=1, `out_ready`=1, `busy` 1→0, `done` 0→1,
  `state` 10 (EMIT) → 00 (IDLE), `out_valid` falls at x = 1973. `done` is high exactly
  [1973, 1974) = 1 clock period (= frame cycle 1974); the only other `done` pulse in the VCD
  is frame 2 at [4009, 4010).
* Console: window `cycles 1945..2004 (x in [1944, 2004])`; stall groups `[[1948, 1949, 1950],
  [1970, 1971, 1972]]`; stall spans `[(1947.5, 1950.5), (1969.5, 1972.5)]`; final handshake
  cycle 1973, out_data `0x000003AC (940)`, done high during cycle 1974; "In-bus label fs:
  state 15.0 pt, out_data 13.3 pt"; figure 17.00 × 11.53 in. All match the VCD.

| Rendered note / callout | Recomputed from VCD | Result |
|---|---|---|
| Cycle convention: frame cycle k = k-th clock period after start acceptance, ending rising edge at k; frame 1 spans k = 1..1973; rst_n stays 1, start stays 0 in window | frame_cycles = 1973; rst_n=1, start=0 over [1944,2004] | PASS |
| STALL 1, cycles 1948–1950: out_valid=1, out_ready=0, out_data holds 0x0000034E (846); accepted at rising edge k = 1951 | sampled stall 1948/1949/1950; out_data=0x34E on all; handshake at 1951 | PASS |
| STALL 2 (final beat), cycles 1970–1972: out_valid=1, out_ready=0, out_data holds 0x000003AC (940); accepted at edge k = 1973, which also ends the frame | sampled stall 1970/1971/1972; out_data=0x3AC; handshake at 1973 = frame end | PASS |
| FINAL HANDSHAKE at rising edge k = 1973: accepted (0x000003AC (940)); busy 1->0, done 0->1, state -> IDLE; done high one cycle (cycle 1974) | busy falls, done rises at 1973 and falls at 1974, state 10→00, out_valid falls | PASS |
| "During CALC (state=01) out_data follows the accumulator acc[0] and updates every clock, so only output-beat and idle values carry labels; state encoding 00=IDLE, 01=CALC, 10=EMIT" | RTL `conv_accel.v`: S_IDLE=0, S_CALC=1, S_EMIT=2; `out_data_c = acc[0]` (P_OC=1); acc updates every clock but the bus value only changes when the product is non-zero (holds 0xfffff27a on 1955–1958 and 0x3AC 1961–1973). Labels are drawn only for segments ≥ 4 cycles: 0x34E (7), 0x3AC (12), 0 (31) — all output-beat/idle values | PASS (wording nit I5) |

## 5. Captions in HTML/PDF vs raw VCDs

HTML captions were extracted from `report/lab2_report.html` (42772 B, 22:15:37); PDF text was
extracted with PyMuPDF (12 pages, 1967218 B, 22:15:39). After stripping page footers and
whitespace, **all six captions (图 2-1, 2-2, 3-1, 3-2, 3-3, 3-4) occur verbatim in the PDF**
(图 3-3 is 318 characters). HTML `<img>` tags reference the six current asset files.

### 5.1 图 3-1 (lab2.2 C03, `lab22_C03.vcd`)

Caption: *"图 3-1 卷积加速核 C03 波形（P_OC=1，窗口 cycles 1945–2004）：两次反压停顿（out_valid=1 且
out_ready=0，out_data 保持 0x34E=846 与 0x3AC=940）与最终握手沿 1973（busy 1→0，done 单拍脉冲）"*

| # | Claim | Recomputed | Verdict |
|---|---|---|---|
| 1 | P_OC=1, case C03 | RTL default `P_OC = 1`; testbench C03 = `padding_and_backpressure`; VCD scope `conv_accel_tb.c03` | PASS |
| 2 | window cycles 1945–2004 | x ∈ [1944, 2004] = frame cycles 1945–2004, 60 cycles (subtitle, ticks 1945…2000) | PASS |
| 3 | two back-pressure stalls, out_valid=1 & out_ready=0 | sampled stall cycles 1948–1950 and 1970–1972 only; raw spans [1947.5,1950.5), [1969.5,1972.5) | PASS |
| 4 | out_data held at 0x34E=846 and 0x3AC=940 | 0x34E = 846 on out_data for the whole stall-1 span and its acceptance sample (k = 1951); raw change to 0x0 at x = 1951.0. 0x3AC = 940 from x = 1961.0 through the final handshake k = 1973 (raw change to 0x0 at x = 1973.0), covering stall 2 | PASS |
| 5 | final handshake edge 1973 | last handshake cycle = 1973 = frame_cycles; t_end = 20925000 ps = t_start + 1973·10 ns | PASS |
| 6 | busy 1→0 | busy falls exactly at x = 1973; 0 afterwards | PASS |
| 7 | done one-cycle pulse | done high exactly [1973, 1974) = 10 ns = 1 cycle (frame cycle 1974) | PASS |

Note (convention, Info): stall callouts quote the per-cycle samples (ending-edge samples) while
the orange shading uses the exact raw span, which is shifted −0.5 cycle because `out_ready`
changes on the falling clock edge (x = c+0.5). Both are consistent with the figure's x-axis
convention and footnote.

### 5.2 图 3-2 (lab2.1 branch, `lab21_05-loop.vcd`)

Caption: *"图 3-2 lab2_1 波形（05-loop，cycles 21–60）：bgt 指令每 4 拍 taken 一次（redirect=1，黄底），
下一拍 IF/ID 清零、ID/EX 有效位清零（气泡，蓝底），PC 由错误路径 0x10 跳到目标 0x4 并重新填充，这就是
EX 解析分支的 2 拍惩罚"*

| # | Claim | Recomputed | Verdict |
|---|---|---|---|
| 1 | 05-loop, cycles 21–60 | script `start,end = 21,60`, 40 cycles, ticks 21…61 | PASS |
| 2 | `bgt` taken once every 4 cycles, redirect=1, yellow | redirect=1 at 23, 27, …, 59 (10 pulses, spacing 4, width 1); `id_ex_IR` = `bgt` at every pulse; yellow shading on those cycles | PASS |
| 3 | next cycle IF/ID cleared, ID/EX valid cleared (bubble, blue) | at c+1: `if_id_valid_inst`=0 (and `if_id_IR`/`if_id_NPC` = 0), `id_ex_valid_inst`=0; blue shading on 24, 28, …, 60 | PASS |
| 4 | PC goes from wrong-path 0x10 to target 0x4 and refills | `if_stage_pc` = 0x10 at c (beyond program, `if_valid_inst_out`=0), 0x4 at c+1, 0x8, 0xc, 0x10 at c+2..c+4 | PASS |
| 5 | EX-resolved branch, 2-cycle penalty | 2 wrong-path slots squashed (c and c+1 bubbles in the two front slots); loop takes 4 cycles for 2 instructions → 2 penalty cycles per taken branch; RTL resolves branch in EX (`ex_take_branch_w`) and `redirect` is driven from ID/EX | PASS |

### 5.3 图 3-3 (lab2.1 memory, `lab21_12-copy.vcd`)

Final caption (HTML 22:15:37, PDF p. 8, character-identical):

*"图 3-3 lab2_1 波形（12-copy，cycles 47–56）：cycle 50 STORE 0xa→0x1008（mem_stall_w=1 等待 store 被
接受）；cycle 51 BUS_LOAD 0x1008（mem_stall_w=1 等待 tag 2）；cycle 52 mem2proc_response=2 接受并记录
tag，cycles 51–55 mem_stall_w=1（请求拍 51 + 等待拍 52–55）冻结前三级（IF/ID、ID/EX、EX/MEM），其中
cycles 52–55 给 MEM/WB 插气泡；cycle 56 mem2proc_tag=2 返回 0xa，停顿撤销并提交（注：cycle 50 的
tag 1/0x555 为后台 I-cache 填充）"*

| # | Claim | Recomputed | Verdict |
|---|---|---|---|
| 1 | 12-copy, cycles 47–56 | script `start,end = 47,56`, 10 cycles, ticks 47…57 | PASS |
| 2 | cycle 50 STORE 0xa→0x1008 | dmem/proc2mem command = 2 (STORE) raw [50,51), addr 0x1008, data 0xa | PASS |
| 3 | (mem_stall_w=1 等待 store 被接受) | `mem_stall_w`=1 at cycle 50 (raw [50.0,50.7)); store accepted at x=50.7 (`accepted`/`done`, response=1 visible [50.7,51.7)); `mem_stall_w` dips 0.3 cycle 50.7–51.0 | PASS |
| 4 | cycle 51 BUS_LOAD 0x1008 | dmem/proc2mem command = 1 (LOAD) raw [51,52), addr 0x1008 | PASS |
| 5 | (mem_stall_w=1 等待 tag 2) | `mem_stall_w`=1 at cycle 51 (raw [51.0,55.7)); the load's response=2 arrives at x=51.7 and is recorded as tag 2 at x=52.0 (data with tag 2 returns at 55.7) | PASS |
| 6 | cycle 52 mem2proc_response=2 接受并记录 tag | response=2 sampled at 52 (raw [51.7,52.7)); at posedge x=52.0 `state`←S_WAIT and `tag`←2 (hold [52.0,56.0)) | PASS |
| 7 | cycles 51–55 mem_stall_w=1（请求拍 51 + 等待拍 52–55）冻结前三级（IF/ID、ID/EX、EX/MEM） | sampled 51–55: `mem_stall_w`=1; 51 = load request cycle (BUS_LOAD), 52–55 = S_WAIT wait cycles; `if_stage_pc`=0x18 held, `if_id_IR/NPC` constant (50.0–56.0), `id_ex_valid_inst`=0 held (51–55), `ex_mem_valid_inst`=1 held (51–55); RTL holds IF/ID, ID/EX, EX/MEM on `mem_stall_w` | PASS |
| 8 | 其中 cycles 52–55 给 MEM/WB 插气泡 | `mem_wb_valid_inst`=0 at 52–55 (raw [52.0,56.0)); it is 1 at cycles 50 and 51; RTL clears MEM/WB valid on `mem_stall_w` (edges 52.0–55.0) | PASS |
| 9 | cycle 56 mem2proc_tag=2 返回 0xa，停顿撤销并提交 | tag=2, data=0xa raw [55.7,56.7); `mem_stall_w`=0 (fell 55.7); `mem_wb_valid_inst`=1; `pipeline_commit_wr_en`=1 and `pipeline_commit_wr_data`=0xa at 56 (raw [56,57)) | PASS |
| 10 | note: cycle 50 tag 1/0x555 is background I-cache fill | tag 1 / 0x555 raw [49.7,50.7), traced to `imem_command`=LOAD 0x28 in cycle 45 → `imem_fill_pending`/`imem_fill_tag`=1 (46.0–50.0) | PASS |

No wrong statement and no relevant omission remains in the final 图 3-3 caption: it now names
`mem_stall_w=1` for cycle 51 ("等待 tag 2"), the complete load stall (cycles 51–55 = request
51 + wait 52–55), the three frozen pipeline register sets (IF/ID, ID/EX, EX/MEM) and the
MEM/WB bubble range (cycles 52–55). Together with cycle 50 (store wait) the full
`mem_stall_w=1` span is cycles 50–55, which the figure shading, the script assertion
(`[50, 51, 52, 53, 54, 55]` / `stall c50-c55`) and README §3 state.

## 6. Packaging consistency: zip, README, PDF

### 6.1 Zip vs workspace (`submission/Lab2_Report_team12.zip`, 399 unique entries, testzip OK)

| Zip entry | Workspace file | Bytes ws / zip | sha256 ws = zip | Pixels |
|---|---|---|---|---|
| `EVIDENCE_OPTIONAL/waveforms/lab21_04-branch.vcd` | `results/vcd/lab21_04-branch.vcd` | 1447607 / 1447607 | `e9fc7784…26892` = | — |
| `EVIDENCE_OPTIONAL/waveforms/lab21_05-loop.vcd` | `results/vcd/lab21_05-loop.vcd` | 1181675 / 1181675 | `b8808b55…8473f` = | — |
| `EVIDENCE_OPTIONAL/waveforms/lab21_12-copy.vcd` | `results/vcd/lab21_12-copy.vcd` | 263724 / 263724 | `a249dc38…d3e9d` = | — |
| `EVIDENCE_OPTIONAL/waveforms/lab22_C03.vcd` | `results/vcd/lab22_C03.vcd` | 736564 / 736564 | `6808e209…2969b` = | — |
| `EVIDENCE_OPTIONAL/waveforms/README.txt` | `results/vcd/README.txt` | 5874 / 5874 | `09bfafb8…def372` = | — |
| `EVIDENCE_OPTIONAL/report_assets/wave_lab21_branch.png` | `report/assets/wave_lab21_branch.png` | 288173 / 288173 | `ccf2d191…ce0a` = | identical 2400×1187 |
| `EVIDENCE_OPTIONAL/report_assets/wave_lab21_mem.png` | `report/assets/wave_lab21_mem.png` | 506560 / 506560 | `05045007…be09` = | identical 2400×1812 |
| `EVIDENCE_OPTIONAL/report_assets/lab22_wave_C03.png` | `report/assets/lab22_wave_C03.png` | 478083 / 478083 | `41946483…a99a` = | identical 2550×1729 |
| `EVIDENCE_OPTIONAL/report_assets/fig_lab21_cpi_cases.png` | `report/assets/fig_lab21_cpi_cases.png` | 76108 / 76108 | `fde6e206…a9b46` = | identical |
| `EVIDENCE_OPTIONAL/report_assets/fig_lab21_pareto.png` | `report/assets/fig_lab21_pareto.png` | 78957 / 78957 | `305babe7…` = | identical |
| `EVIDENCE_OPTIONAL/report_assets/fig_lab22_pareto.png` | `report/assets/fig_lab22_pareto.png` | 84984 / 84984 | `c00c9054…b8c0a` = | identical |
| `Lab2_Report_team12/Lab2_Report_team12.pdf` | `report/Lab2_Report_team12.pdf` | 1967218 / 1967218 | `777d9b17…ed9c` = | — |

All entries above are byte-identical between zip, workspace and the extracted
`submission/Lab2_Report_team12/` directory. `MANIFEST.txt` / `manifest.json` list the current
sizes and sha256 for the VCDs, PNGs, README (5874 B, `09bfafb8…`) and PDF (1967218 B,
`777d9b17…`). The zip's README is the workspace README and therefore carries the same two
stale §4 values L1/L2.

### 6.2 `results/vcd/README.txt` (§4 sizes/lines vs actual files)

| README §4 row (line) | README value | Actual | Verdict |
|---|---|---|---|
| `results/vcd/lab21_04-branch.vcd` (63) | 1447607 | 1447607 B | PASS |
| `results/vcd/lab21_05-loop.vcd` (64) | 1181675 | 1181675 B | PASS |
| `results/vcd/lab21_12-copy.vcd` (65) | 263724 | 263724 B | PASS |
| `results/vcd/README.txt` (66) | "this file" (no size) | 5874 B, 81 lines | PASS (info I7) |
| `report/vcd_plot_lab21.py` (67) | **34737** (791 lines) | **34804 B**, 791 lines | **FAIL → L1** |
| `report/vcd_plot_lab22.py` (68) | 34439 (889 lines) | 34439 B, 889 lines | PASS |
| `report/assets/wave_lab21_branch.png` (69) | 288173 (2400 x 1187 px, 150 dpi) | 288173 B, 2400×1187, 150.01 dpi | PASS |
| `report/assets/wave_lab21_mem.png` (70) | 506560 (**2400 x 1813 px**, 150 dpi) | 506560 B, **2400×1812**, 150.01 dpi | **FAIL → L2** (size ok, height wrong) |
| `report/assets/lab22_wave_C03.png` (71) | 478083 (2550 x 1729 px, 150 dpi) | 478083 B, 2550×1729, 150.01 dpi | PASS |

README text re-checked against the VCDs (all PASS): scope `testbench.pipeline_0` (+ children),
timescale 100 ps, period 50 units = 5 ns; PASS lines (2011/502, 1035/512, 276/131) consistent
with posedges 2015/1039/280; 04-branch `redirect`/`mem_stall_w`/`load_use_stall` never 1
(whole dump); 05-loop bgt PC 0x8 → target 0x4, 254 taken branches (redirect 19, 23, …, 1031
step 4; window shows 23…59), flush cycles, `if_valid_inst_out=0` in redirect cycle, PC
restart 0x4 → 0x8/0xc/0x10, stalls 0; 12-copy store c50 / load c51 / response 1 in c51 /
response 2 & tag 2 & S_WAIT c52 / cycles 51–55 `mem_stall_w=1` for the load (request 51 +
wait 52–55), PC 0x18 held, IF/ID and EX/MEM held 51–55, `mem_wb_valid_inst=0` bubble 52–55 /
c56 tag 2 & 0xa, stall 0, commit wr_en=1 data 0xa / tag 1 & 0x555 at c50 = I-cache fill /
`mem_stall_w` high over cycles 50–55 (raw 50.0–50.7, 51.0–55.7); bus encoding 0=NONE, 1=LOAD,
2=STORE matches `sys_defs.vh` (`BUS_NONE 2'h0`, `BUS_LOAD 2'h1`, `BUS_STORE 2'h2`). Row lists
for both figures and all §3 descriptions match the rows actually drawn.

### 6.3 PDF embedding (`report/Lab2_Report_team12.pdf`, 12 pages, 1967218 B)

PyMuPDF extracted 6 images; each was decoded and compared pixel-by-pixel (full array
equality) against the current workspace asset:

| Page | xref | Size | Matches current asset (pixels) |
|---|---|---|---|
| 3 | 11 | 1350 × 840 | `fig_lab21_cpi_cases.png` — identical |
| 5 | 18 | 1230 × 780 | `fig_lab21_pareto.png` — identical (current 78957 B file) |
| 7 | 23 | 2550 × 1729 | `lab22_wave_C03.png` — identical (current 478083 B file) |
| 8 | 26 | 2400 × 1187 | `wave_lab21_branch.png` — identical (current 288173 B file) |
| 8 | 27 | 2400 × 1812 | `wave_lab21_mem.png` — identical (current 506560 B final file) |
| 10 | 33 | 1230 × 780 | `fig_lab22_pareto.png` — identical |

(The PDF stores re-encoded PNG streams, so stream byte counts differ, but the decoded pixmaps
are pixel-identical to the current assets.) Captions 图 3-1 (p. 7), 图 3-2 and 图 3-3 (p. 8)
are present as text and equal the HTML captions character-for-character after whitespace
normalisation, including the revised 图 3-3 wording.

## 7. Issues and observations

### Required fix

| ID | Severity | Location | Finding | Fix |
|---|---|---|---|---|
| L1 | **Low** (documentation) | `results/vcd/README.txt` line 67; zip `EVIDENCE_OPTIONAL/waveforms/README.txt` | `report/vcd_plot_lab21.py   34737  (791 lines)` — the script grew to **34804 B** at 22:11:43 (791 lines unchanged); README was refreshed at 22:11:57 but kept the old size. | Change 34737 → 34804; re-run the packager so the zip README matches. |
| L2 | **Low** (documentation) | `results/vcd/README.txt` line 70; zip `EVIDENCE_OPTIONAL/waveforms/README.txt` | `report/assets/wave_lab21_mem.png  506560  (2400 x 1813 px, 150 dpi)` — the final PNG is **2400 × 1812 px** (IHDR verified; byte size 506560 is correct). The 1813 came from the script's rounded console print (`round(fig_h*dpi)`), not from the actual image. | Change `2400 x 1813 px` → `2400 x 1812 px` in README and re-zip. Optionally make the script print the actual saved canvas size (floor / image size) so branch prints 1187 (not 1188) and mem 1812 (not 1813). |

Neither fix touches figures, scripts, captions, HTML or PDF; only `results/vcd/README.txt`
and the zip (README member, zip hash) change.

### Informational (no fix required)

| ID | Severity | Location | Finding |
|---|---|---|---|
| I3 | Info (cosmetic) | mem figure badges | Badges 1/2 (11.5 pt, offset −0.47) have bottom rims that nearly touch the tops of the STORE/LOAD glyphs at 1:1 zoom (text fully legible, nothing cut). Badge 6 marks the commit (note 5 content) while note 6 (shared bus) has no badge. |
| I4 | Info | branch figure subtitle | "always-taken loop branch `bgt`": the dump has 254 taken iterations + 1 final not-taken iteration (falls through to `call_pal` at 0x0c, which halts); all 10 redirects inside the plotted window are taken. The caption itself does not say "always". A zero-width `redirect` delta glitch exists at t = 51775 (x = 1035.0) and is counted by no cycle. |
| I5 | Info (wording) | lab22 figure note 5 | "out_data follows the accumulator acc[0] and updates every clock": `acc[0]` is updated every CALC clock, but the bus value only changes when the product is non-zero (holds 0xfffff27a over x = 1955–1958 and 0x3AC from 1961 through the handshake). The figure's labelled cells (segments ≥ 4 cycles: 0x34E, 0x3AC, 0) are unaffected. Optional: "may change every clock". |
| I6 | Info (wording) | mem figure note 6 | "only the `dmem_command`-aligned events belong to this load/store": the load's data return tag 2 / 0xa at cycle 56 arrives after the command pulse (dmem_command = NONE then) and belongs to the load by tag match (tag 2 was recorded from the command-aligned response=2). The I-cache-fill example (tag 1 / 0x555 at cycle 50) is correct. Optional: "…events whose tag is not the recorded D-side tag are background I-cache line fills". |
| I7 | Info | `results/vcd/README.txt` | §4 covers the lab2_1 VCDs only (`lab22_C03.vcd`, 736564 B, is absent from that list and is documented in the zip's `EVIDENCE_OPTIONAL/lab2_2/vcs_check/README.txt`, whose window/stall/values were re-verified against the VCD and are correct); §4's README row says "this file" without size (5874 B, 81 lines); §5 regeneration lists the four lab21 commands but not `python report/vcd_plot_lab22.py`. |
| I8 | Info | `vcd_plot_lab21.py` console print | Prints "2400 x 1188 px" (branch) and "2400 x 1813 px" (mem) from `round(fig_h*dpi)`; actual PNGs are 2400 × 1187 and 2400 × 1812. Console-only rounding (it caused L2); files are correct. |
| I9 | Info (process) | build snapshot | The workspace was revised by a concurrent process during this check (script/PNG/README 22:11:43–22:11:57; HTML/PDF/zip 22:15:37–22:15:51; also `fig_lab21_pareto.png` and the 图 2-1 wording). All results in this report refer to the final snapshot of §1 (stable from 22:15:51). Task-context values for the 22:00 build (mem PNG 498417 B, PDF `7a8b05ff…`) are superseded by the final build (mem PNG 506560 B, PDF `777d9b17…`). |

Convention notes (by design, not issues): lab21 figures label cycle *c* at the rising edge
that starts cycle *c*; lab22 labels frame cycle *k* at the edge that ends it — each figure
states its convention on the x-axis, and every caption number follows its own figure. Memory
model outputs change at negedge + 1 tick (x = c + 0.7), so `mem2proc_response`/`tag`/`data`
cells straddle integer ticks by 0.2–0.3 cycle and are attributed to cycles by the sample
rule (x = c + 0.48), exactly as the notes and README describe. In lab22, `out_ready` changes
on the falling edge (x = c + 0.5), so the exact shaded stall spans are 1947.5–1950.5 and
1969.5–1972.5 while the callouts quote the sampled cycles 1948–1950 and 1970–1972.

## 8. Verdict

**PASS WITH FIXES**

All waveform facts and artifacts are correct: current PNGs are byte-identical re-renders of
the current scripts + VCDs; the figures are legible and correct at full and print scale; the
scripts' assertions, console lines and rendered notes (including the revised note 4) match the
raw VCDs; the final captions 图 3-1 / 图 3-2 / 图 3-3 match the raw VCDs and appear verbatim
in both HTML and the rebuilt PDF; the PDF embeds the six current assets pixel-identically; and
the zip/VCDs/README/submission directory are mutually byte-identical. The only open items are
the two Low-severity README §4 numbers L1 (`34737` → `34804`) and L2 (`2400 x 1813 px` →
`2400 x 1812 px`), mirrored in the zip; correcting the README and re-packaging makes the build
a clean PASS.
