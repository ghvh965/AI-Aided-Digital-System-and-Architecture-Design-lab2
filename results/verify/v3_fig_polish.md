# v3_fig_polish — larger effective text for the three waveform figures

Scope: only `report/vcd_plot_lab21.py`, `report/vcd_plot_lab22.py` and the three regenerated
PNGs `report/assets/wave_lab21_branch.png`, `report/assets/wave_lab21_mem.png`,
`report/assets/lab22_wave_C03.png` were modified. `build_report.py`, lab2 RTL and `results/`
were not touched and `git` was not run.

Backup (outside the repo): `C:\Users\DELL\AppData\Local\Temp\lab2_fig_backup_347c81ab\`
contains the original three PNGs and both original scripts for compare/revert.

## Print scale used for estimates

* A4 content width = 210 mm - 2 x 14 mm = 182 mm.
* lab21 figures are embedded at 92% -> 167.4 mm = 6.592 in -> scale = 6.592 / 16.0 = 0.4120.
* lab22 figure is embedded at 95% -> 172.9 mm = 6.807 in -> scale = 6.807 / 17.0 = 0.4004.
* Effective print size = figure fontsize x scale. `fig_width` kept at 16 in (lab21) and 17 in
  (lab22); `dpi` stays 150.

## Before / after effective font sizes (pt in print)

### lab21 figures (branch + mem), scale 0.412

| Element | Old fig pt | Old eff pt | New fig pt | New eff pt | Ratio |
|---|---|---|---|---|---|
| Title (bold) | 12.6 | 5.19 | 17.2 | 7.09 | 1.37x |
| Subtitle (legend key) | 8.6 | 3.54 | 13.8 | 5.69 | 1.61x |
| Notes block | 8.1 | 3.34 | 13.0 | 5.36 | 1.60x |
| Signal names (y labels, mono) | 8.4 | 3.46 | 15.8 | 6.51 | 1.88x |
| Cycle tick labels (x) | 6.6 | 2.72 | 14.2 | 5.85 | 2.15x |
| X-axis caption | 8.8 | 3.63 | 14.2 | 5.85 | 1.61x |
| Bus cell labels — mem fig | 7.0 | 2.88 | 15.0 | 6.18 | 2.15x |
| Bus cell labels — branch PC row | 7.0 | 2.88 | 8.88 (bold, fit-clamped) | 3.66 | 1.27x |
| Badge digits (bold in circle) | 7.6 | 3.13 | 11.5 | 4.74 | 1.51x |

The branch `if_stage_pc` values ("0x10", 4 chars) sit in 1-cycle bus cells: 40 cycles across
~5.4 in of print width gives only ~9.8 pt per cell, so a 4-char label is geometrically capped
at ~3.7 pt effective; it is now rendered bold at the largest size that fits (fit is computed
from measured per-row segment widths, so no label is clipped or dropped). All other text is
5.4-7.1 pt effective.

### lab22 figure (C03), scale 0.4004

| Element | Old fig pt | Old eff pt | New fig pt | New eff pt | Ratio |
|---|---|---|---|---|---|
| Title (bold) | 13.5 | 5.41 | 18.8 | 7.53 | 1.39x |
| Subtitle | 9.2 | 3.68 | 14.4 | 5.77 | 1.57x |
| Notes block | 8.1 | 3.24 | 13.0 | 5.21 | 1.61x |
| Signal names (y labels, mono) | 10.5 | 4.20 | 16.5 | 6.61 | 1.57x |
| X tick labels | 9.0 | 3.60 | 14.2 | 5.69 | 1.58x |
| X-axis caption | 10.0 | 4.00 | 15.2 | 6.09 | 1.52x |
| STALL / handshake callouts | 8.3 | 3.32 | 13.6 | 5.45 | 1.64x |
| Legend keys | 8.4 | 3.36 | 13.4 | 5.37 | 1.60x |
| In-bus state labels | 8.6 | 3.44 | 15.0 | 6.01 | 1.75x |
| In-bus out_data labels | 9.0 | 3.60 | 13.3 (fit-clamped) | 5.32 | 1.48x |

The out_data beat label `0x0000034E (846)` spans a 7-cycle cell (~1.79 in in the figure);
its font size is clamped from the 14.2 pt target to 13.3 pt by measured text width so it
stays inside the 1944-1951 beat polygon without clipping.

## What changed

Common approach: all geometry is now computed from font sizes and measured text widths
(no hard-coded inch offsets tied to small fonts). A small `_Measurer` helper measures text
with the Agg renderer, `_wrap_balanced` word-wraps title/subtitle/xlabel/notes to the
available width and rebalances lines, `_wrap_pipes` keeps `|` clauses intact in subtitles.

`report/vcd_plot_lab21.py`:
* Font constants added at top (title 17.2, subtitle 13.8, notes 13.0, y labels 15.8,
  x ticks 14.2, xlabel 14.2, badges 11.5, bus 15.0) and row height 0.415 in/row.
* `left_in` is derived from the longest signal name x mono advance x 15.8 pt + 0.26 in
  (branch 2.64 in, previously 2.95 in; mem 4.22 in, previously 2.95 in), `right_in` 0.22 in.
* Title/subtitle/notes now left-aligned at 0.25 in figure margin (full-width text block
  instead of starting at the old 2.95 in axis offset); title 1 line, subtitle 2 lines,
  xlabel 2 lines (wrapped/balanced), notes wrapped to 5 lines (branch) / 10 lines (mem).
* Bus labels: `_fit_bus_font` picks the largest font <= 15 pt that fits the narrowest
  labelled segment of each row (0.03 in internal pad); branch PC row falls back to bold.
  Bus band half-height raised 0.21 -> 0.22 row units for the taller glyphs.
* Badges: circle pad 0.27 -> 0.08 and white edge lw 1.2; badge offsets -0.43 -> -0.45
  (bit rows, same slight overlap of the pulse top as the original) and -0.47 (badges above
  bus rows, cropped/measured to leave a clear gap to both bus outline and neighbouring row).
* Signal/bus/grid line widths scaled ~1.4-1.6x for print (e.g. logic-1 2.3 -> 3.2, bus
  outline 1.3 -> 1.9, grid 0.7 -> 0.9).

`report/vcd_plot_lab22.py`:
* Replaced `plt.subplots` + fractional margins with explicit inch layout (`add_axes`):
  left 1.52 in from mono signal names at 16.5 pt, row unit 0.54 in, 3.15 row units reserved
  above clk for callouts, notes/legend/title heights measured from wrapped line counts.
* Title 18.8 pt single line (measured 16.3 in wide, fits 16.5 in text width), subtitle
  14.4 pt wrapped to 2 lines, notes 13.0 pt wrapped to 8 lines, legend 13.4 pt anchored
  below the xlabel via computed offset (rendered legend height 0.62 in, reserved 0.72 in).
* In-bus label sizes are fit-clamped by measured text width `fit_row_fs` (state 15.0 pt,
  out_data 13.3 pt) so every beat label stays inside its bus segment.
* Callout layout: STALL 1 centered at its span (y +1.35 units); STALL 2 (final beat) raised
  to +2.05 units and shifted left by 6.0 cycles so its right edge (and the green dashed
  final-handshake line at k=1973) no longer cross the text; FINAL HANDSHAKE block moved to
  k+4.4, +1.15 units and stays inside the right axes edge. Arrows lw 1.6.
* Bit/bus line widths scaled (1.3 -> 1.8, 1.15 -> 1.6), handshake dashed line 2.2 -> 2.8.

Content is unchanged: same VCD inputs, cycle windows, signals, shading spans, badge
numbers/anchors, annotation values and note wording; only font sizes, spacing, and inserted
line breaks differ.

## Commands run

From repo root `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab` (README commands unchanged):

| Command | Exit | Result |
|---|---|---|
| `python report/vcd_plot_lab21.py` | 0 | sanity assertions OK, both figures written |
| `python report/vcd_plot_lab21.py branch` | 0 | branch figure only |
| `python report/vcd_plot_lab21.py mem` | 0 | mem figure only |
| `python report/vcd_plot_lab21.py --info results/vcd/lab21_05-loop.vcd` | 0 | CLI unchanged |
| `python report/vcd_plot_lab22.py` | 0 | case C03 figure written |

lab21 assertions printed:
* `branch checks OK: every redirect=1 at cycle c gives if_id_valid=0, id_ex_valid=0 and if_stage_pc=0x4 at cycle c+1`
* `mem checks OK: store c50 -> load c51 -> response tag 2 c52 -> stall c50-c55 -> tag 2/data 0xa c56 (commit)`

## Output sizes / dimensions / print height

| PNG | Old px | New px | Old bytes | New bytes | Aspect old -> new | Print height old -> new |
|---|---|---|---|---|---|---|
| `wave_lab21_branch.png` | 2400 x 999 | 2400 x 1187 | 171,223 (167 KB) | 288,173 (281 KB) | 2.40 -> 2.02 | 2.74 -> 3.26 in (+18.8%) |
| `wave_lab21_mem.png` | 2400 x 1468 | 2400 x 1812 | 276,063 (270 KB) | 498,417 (487 KB) | 1.64 -> 1.32 | 4.03 -> 4.98 in (+23.4%) |
| `lab22_wave_C03.png` | 2550 x 1410 | 2550 x 1729 | 299,269 (292 KB) | 478,083 (467 KB) | 1.81 -> 1.48 | 3.76 -> 4.62 in (+22.6%) |

All three are 150 dpi (PNG pHYs 150.01), all <= 600 KB, and all print heights are within
+25% of the originals (widths still 92%/95% in the HTML, so page height scales with the
aspect ratios above).

## Visual inspection

* Every PNG was viewed at full resolution and as a print-scale simulation resized to 975 px
  wide (= 165 mm at 150 dpi, LANCZOS) in the temp folder; badge, bus-label and callout
  regions were additionally cropped and inspected at 1:1.
* No clipped text at any figure border; measured non-white content margins:
  branch L/R/T/B = 26/17/18/15 px, mem 27/16/18/14 px, lab22 31/22/18/15 px.
* Print-scale check: titles, subtitles, signal names, tick labels, notes, legend keys and
  lab22 callouts are clearly legible (5.2-7.5 pt effective; original 2.7-5.4 pt). No
  overlapping labels: y labels clear the axes, badge circles no longer touch bus outlines or
  neighbouring rows, branch PC cell labels sit inside their cells, lab22 STALL 2 text is
  clear of the k=1973 dashed line, STALL 1/STALL 2/FINAL HANDSHAKE blocks do not overlap,
  legend box clears the xlabel above and the notes below.
* Residual tight spots (inherent to the fixed windows, verified non-overlapping): branch
  in-cell PC hex labels (~3.7 pt effective, bold) and lab22 in-bus out_data labels (~5.3 pt
  effective), both fit-clamped to their cell widths.

Note: `results/vcd/README.txt` (not in the allowed edit list) still lists the old PNG byte
sizes/dimensions and old script line count; its regeneration commands themselves are
unchanged and were verified above.
