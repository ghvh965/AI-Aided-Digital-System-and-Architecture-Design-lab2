#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lab2_1 VCD evidence -> timing-diagram PNG figures.

Parses Cadence Xcelium VCD dumps with the Python standard library only and
renders matplotlib timing diagrams (English/ASCII labels, no special fonts).

Default outputs (no arguments):
  report/assets/wave_lab21_branch.png   taken-branch flush + target fetch (05-loop)
  report/assets/wave_lab21_mem.png      load/store memory handshake + stall (12-copy)

Usage:
  python report/vcd_plot_lab21.py [branch] [mem]
  python report/vcd_plot_lab21.py --info results/vcd/lab21_05-loop.vcd

Notes on the waveform model
---------------------------
* VCD time is converted to clock cycles: one cycle = 50 VCD time units
  (timescale 100 ps -> 5 ns clock period). The rising clock edge of cycle c
  is at t = 50*c + 25; the plot x axis uses x = t / 50 - 0.5 so that the
  rising edge of cycle c sits exactly on x = c and pipeline-register updates
  at the posedge line up with the integer cycle grid.
* A signal value is considered to belong to cycle c when sampled at
  t = 50*c + 49 (x = c + 0.48), i.e. after the posedge updates and before the
  next negedge.
* All plotted signals live in scope ``testbench.pipeline_0`` of the testbench
  dump (``$dumpvars(0, pipeline_0)`` in testbench.sv).
"""

from __future__ import annotations

import bisect
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VCD_DIR = ROOT / "results" / "vcd"
ASSET_DIR = ROOT / "report" / "assets"

CLOCK_PERIOD = 50.0          # VCD time units per clock cycle
SAMPLE_OFFSET = 49           # sample point inside a cycle (before next negedge)
PIPELINE = "testbench.pipeline_0."

# --- colours ---------------------------------------------------------------
HI_COL = "#1d4ed8"           # logic 1
LO_COL = "#334155"           # logic 0
X_COL = "#dc2626"            # x / z
BUS_COL = "#0f172a"          # bus outline
BUS_LABEL_COL = "#0f172a"
BADGE_COL = "#b45309"
GRID_COL = "#e2e8f0"
ROW_BAND = "#f8fafc"
NOTE_COL = "#1e293b"
SUB_COL = "#475569"

# --- typography and layout (figure inches / points) ------------------------
# Print scale: the PNG is placed at 92% of the 182 mm A4 text column
# (~167 mm = 6.59 in), so effective print size = fontsize * 6.59 / FIG_WIDTH.
FIG_WIDTH = 16.0
DPI = 150
TEXT_LEFT_IN = 0.25
TEXT_RIGHT_IN = 0.25
FS_TITLE = 17.2        # ~7.1 pt effective in print (bold)
FS_SUBTITLE = 13.8     # ~5.7 pt effective
FS_NOTES = 13.0        # ~5.4 pt effective
FS_YTICK = 15.8        # ~6.5 pt effective (signal names, monospace)
FS_XTICK = 14.2        # ~5.9 pt effective
FS_XLABEL = 14.2       # ~5.9 pt effective
FS_BADGE = 11.5        # ~4.7 pt effective (bold digit inside a circle)
FS_BUS = 15.0          # ~6.2 pt effective (clamped per row to fit its cells)
ROW_IN = 0.415         # inches per waveform row


class _Measurer:
    """Measure rendered text widths in inches so lines can be wrapped/fitted."""

    def __init__(self):
        self._fig = plt.figure(figsize=(2.0, 1.0), dpi=100)
        self._renderer = self._fig.canvas.get_renderer()
        self._cache = {}

    def width_in(self, s, fontsize, family="DejaVu Sans", weight="normal"):
        if not s:
            return 0.0
        key = (s, round(fontsize, 3), family, weight)
        val = self._cache.get(key)
        if val is None:
            t = self._fig.text(0.0, 0.0, s, fontsize=fontsize, family=family,
                               fontweight=weight)
            val = t.get_window_extent(self._renderer).width / 100.0
            t.remove()
            self._cache[key] = val
        return val

    def close(self):
        plt.close(self._fig)


def _wrap_balanced(text, fontsize, max_in, meas, family="DejaVu Sans",
                   weight="normal", cont_indent="    "):
    """Wrap text into the minimum number of lines <= max_in, then rebalance.

    With cont_indent=None the text is a free paragraph (title/subtitle/xlabel);
    with cont_indent="    " leading numbering/indent is preserved and wrapped
    continuation lines are indented to line up with the note body.
    """
    if cont_indent is not None:
        m = re.match(r"^(\s*\d+\.\s+|\s+)", text)
        prefix = m.group(1) if m else ""
        body = text[len(prefix):]
    else:
        prefix = ""
        body = text
    words = body.split()
    if not words:
        return [prefix.rstrip()]
    width = lambda s: meas.width_in(s, fontsize, family, weight)
    if width(prefix + " ".join(words)) <= max_in:
        return [prefix + " ".join(words)]

    def lines_at(limit):
        indent = cont_indent or ""
        lines = []
        cur = prefix
        started = False
        for w in words:
            if not started:
                cur = prefix + w
                started = True
            elif cur == prefix or cur == indent:
                cur = cur + w
            else:
                cand = cur + " " + w
                if width(cand) <= limit:
                    cur = cand
                else:
                    lines.append(cur)
                    cur = indent + w
        lines.append(cur)
        return lines

    k = len(lines_at(max_in))
    lo, hi = 0.0, max_in
    for _ in range(24):
        mid = 0.5 * (lo + hi)
        if len(lines_at(mid)) <= k:
            hi = mid
        else:
            lo = mid
    res = lines_at(hi)
    if len(res) > k:
        res = lines_at(max_in)
    return res


def _wrap_pipes(text, fontsize, max_in, meas, family="DejaVu Sans",
                weight="normal"):
    """Wrap at '  |  ' clause boundaries first; fall back to balanced words."""
    sep = "  |  "
    parts = text.split(sep)
    lines = []
    cur = None
    for part in parts:
        cand = part if cur is None else cur + sep + part
        if meas.width_in(cand, fontsize, family, weight) <= max_in:
            cur = cand
        else:
            if cur is not None:
                lines.append(cur)
            if meas.width_in(part, fontsize, family, weight) <= max_in:
                cur = part
            else:
                sub = _wrap_balanced(part, fontsize, max_in, meas, family,
                                     weight, cont_indent=None)
                lines.extend(sub[:-1])
                cur = sub[-1]
    if cur is not None:
        lines.append(cur)
    return lines


def _fit_bus_font(segs, fmt, unit_in, target):
    """Largest fontsize <= target for which every cell label fits its segment."""
    max_fit = target
    for ta, tb, v in segs:
        res = fmt(v)
        label, is_x = res[0], res[1]
        if is_x or not label or label == "x":
            continue
        w_in = (tb - ta) / CLOCK_PERIOD * unit_in
        avail = w_in - 0.03
        if avail <= 0:
            max_fit = 0.0
            break
        fit = avail * 72.0 / (len(label) * 0.602)
        if fit < max_fit:
            max_fit = fit
    return max(target * 0.0, min(target, max_fit * 0.995))


# ---------------------------------------------------------------------------
# Minimal VCD parser
# ---------------------------------------------------------------------------
class VCD:
    """VCD container: hierarchical name -> id plus per-id (time, value) lists."""

    def __init__(self, path):
        self.path = str(path)
        self.name_to_id = {}
        self.id_to_names = {}
        self.times = {}
        self.values = {}
        self.end_time = 0
        self._parse()

    def _parse(self):
        scope = []
        in_header = True
        in_comment = False
        t = 0
        tmp = {}
        name_to_id = self.name_to_id
        with open(self.path, "r", errors="replace") as fh:
            for raw in fh:
                line = raw.strip()
                if not line:
                    continue
                if in_comment:
                    if "$end" in line:
                        in_comment = False
                    continue
                if in_header:
                    if line.startswith("$comment"):
                        in_comment = "$end" not in line
                    elif line.startswith("$scope"):
                        parts = line.split()
                        if len(parts) >= 3:
                            scope.append(parts[2])
                    elif line.startswith("$upscope"):
                        if scope:
                            scope.pop()
                    elif line.startswith("$var"):
                        parts = line.split()
                        if len(parts) >= 5:
                            vid = parts[3]
                            full = ".".join(scope + [parts[4]])
                            name_to_id[full] = vid
                            self.id_to_names.setdefault(vid, []).append(full)
                    elif line.startswith("$enddefinitions"):
                        in_header = False
                    continue
                if line[0] == "$":
                    continue  # $dumpvars / $end / $dumpall ...
                if line[0] == "#":
                    t = int(line[1:])
                    if t > self.end_time:
                        self.end_time = t
                    continue
                c = line[0]
                if c in "bB":
                    parts = line[1:].split()
                    if len(parts) >= 2:
                        tmp.setdefault(parts[1], []).append((t, parts[0].lower()))
                elif c in "rR":
                    continue  # real values are not used in this design
                else:
                    # scalar change: <value><id>
                    tmp.setdefault(line[1:], []).append((t, c.lower()))
        for vid, lst in tmp.items():
            self.times[vid] = [x[0] for x in lst]
            self.values[vid] = [x[1] for x in lst]

    # -- lookup helpers -----------------------------------------------------
    def resolve(self, name):
        for cand in (name, PIPELINE + name, "testbench." + name):
            if cand in self.name_to_id:
                return self.name_to_id[cand]
        hits = [k for k in self.name_to_id if k.endswith("." + name)]
        if len(hits) == 1:
            return self.name_to_id[hits[0]]
        raise KeyError("signal not found in VCD: %s" % name)

    def value_at(self, name, t):
        vid = self.resolve(name) if not self._is_id(name) else name
        times = self.times.get(vid)
        if not times:
            return None
        i = bisect.bisect_right(times, t) - 1
        return self.values[vid][i] if i >= 0 else None

    def cycle_value(self, name, cycle):
        return self.value_at(name, int(cycle * CLOCK_PERIOD) + SAMPLE_OFFSET)

    def _is_id(self, token):
        return token in self.values

    def segments(self, name, t0, t1):
        """Return [(ta, tb, value), ...] covering [t0, t1] for a signal."""
        vid = self.resolve(name)
        times = self.times.get(vid, [])
        vals = self.values.get(vid, [])
        if not times:
            return [(t0, t1, "x")]
        i = bisect.bisect_right(times, t0) - 1
        cur = vals[i] if i >= 0 else "x"
        segs = []
        start = t0
        j = i + 1
        while j < len(times) and times[j] < t1:
            tj = times[j]
            if tj > start:
                segs.append((start, tj, cur))
                start = tj
            cur = vals[j]
            j += 1
        segs.append((start, t1, cur))
        return segs

    def describe(self):
        print("VCD: %s" % self.path)
        print("  signals: %d names, %d ids, end_time=%d VCD units"
              % (len(self.name_to_id), len(self.id_to_names), self.end_time))
        print("  top-level (pipeline_0) signals:")
        for full in sorted(self.name_to_id):
            if full.startswith(PIPELINE) and full.count(".") == 2 \
                    and "[" not in full:
                print("    %-45s id=%s" % (full[len(PIPELINE):], self.name_to_id[full]))


# ---------------------------------------------------------------------------
# Value formatters for bus rows
# ---------------------------------------------------------------------------
def fmt_hex(v):
    """Binary string -> (hex label, is_x). Long values keep low 16 bits."""
    if v is None or any(ch not in "01" for ch in v):
        return ("x", True)
    n = int(v, 2)
    if n > 0xFFFF:
        return ("0x..%x" % (n & 0xFFFF), False)
    return ("0x%x" % n, False)


CMD_NAMES = {0: "NONE", 1: "LOAD", 2: "STORE"}
CMD_COLORS = {"NONE": "#64748b", "LOAD": "#1d4ed8", "STORE": "#b45309"}


def fmt_cmd(v):
    """2-bit lab bus encoding: 0=BUS_NONE, 1=BUS_LOAD, 2=BUS_STORE."""
    if v is None or any(ch not in "01" for ch in v):
        return ("x", True, X_COL)
    n = int(v, 2)
    label = CMD_NAMES.get(n, "CMD%d" % n)
    return (label, False, CMD_COLORS.get(label, BUS_LABEL_COL))


def _norm_key(v):
    if v is None:
        return "x"
    if any(ch not in "01" for ch in v):
        return "x"
    return format(int(v, 2), "b")


# ---------------------------------------------------------------------------
# Waveform renderer
# ---------------------------------------------------------------------------
def _draw_bit(ax, segs, cy, period):
    y_hi, y_lo = cy - 0.28, cy + 0.28
    prev_y = None
    prev_key = None
    for ta, tb, v in segs:
        xa = ta / period - 0.5
        xb = tb / period - 0.5
        v = v.lower()
        key = v if v in "01" else "x"
        if key == prev_key:
            y = prev_y
        elif key == "1":
            y = y_hi
        elif key == "0":
            y = y_lo
        else:
            y = cy
        if prev_y is not None and y != prev_y:
            ax.plot([xa, xa], [prev_y, y], color="#475569", lw=1.8, zorder=3,
                    solid_capstyle="butt")
        if key == "1":
            ax.plot([xa, xb], [y, y], color=HI_COL, lw=3.2, zorder=3,
                    solid_capstyle="butt")
        elif key == "0":
            ax.plot([xa, xb], [y, y], color=LO_COL, lw=2.1, zorder=3,
                    solid_capstyle="butt")
        else:
            ax.plot([xa, xb], [y, y], color=X_COL, lw=1.9, ls=(0, (3, 2)),
                    zorder=3)
        prev_y = y
        prev_key = key


def _draw_bus(ax, segs, cy, period, fmt, unit_in, fsize=FS_BUS, weight="normal"):
    y_top, y_bot = cy - 0.22, cy + 0.22
    prev_kind = None          # None | "x" | "known"
    prev_key = None
    first_known = None        # (x, is_known)
    last_known = None
    label_jobs = []
    for ta, tb, v in segs:
        xa = ta / period - 0.5
        xb = tb / period - 0.5
        res = fmt(v)
        label, is_x = res[0], res[1]
        color = res[2] if len(res) > 2 else BUS_LABEL_COL
        key = _norm_key(v)
        first_known = (xa, not is_x) if first_known is None else first_known
        last_known = (xb, not is_x)
        if is_x:
            if prev_kind == "known":
                ax.plot([xa, xa], [y_top, cy], color=X_COL, lw=1.6, zorder=3)
                ax.plot([xa, xa], [y_bot, cy], color=X_COL, lw=1.6, zorder=3)
            ax.plot([xa, xb], [cy, cy], color=X_COL, lw=1.9, ls=(0, (3, 2)),
                    zorder=3)
            prev_kind = "x"
            prev_key = "x"
        else:
            if prev_kind == "x":
                ax.plot([xa, xa], [cy, y_top], color=BUS_COL, lw=1.7, zorder=3)
                ax.plot([xa, xa], [cy, y_bot], color=BUS_COL, lw=1.7, zorder=3)
            ax.plot([xa, xb], [y_top, y_top], color=BUS_COL, lw=1.9, zorder=3,
                    solid_capstyle="butt")
            ax.plot([xa, xb], [y_bot, y_bot], color=BUS_COL, lw=1.9, zorder=3,
                    solid_capstyle="butt")
            prev_kind = "known"
            prev_key = key
            label_jobs.append((xa, xb, label, color))
    # close the bus outline at the window edges
    if first_known and first_known[1]:
        ax.plot([first_known[0], first_known[0]], [y_top, y_bot],
                color=BUS_COL, lw=1.9, zorder=3)
    if last_known and last_known[1]:
        ax.plot([last_known[0], last_known[0]], [y_top, y_bot],
                color=BUS_COL, lw=1.9, zorder=3)
    # hex / text labels where they fit inside the stable segment
    for xa, xb, label, color in label_jobs:
        if not label or label == "x" or fsize <= 0:
            continue
        need_in = len(label) * 0.602 * (fsize / 72.0) + 0.03
        if (xb - xa) * unit_in + 1e-9 >= need_in:
            ax.text((xa + xb) / 2.0, cy, label, ha="center", va="center",
                    fontsize=fsize, family="DejaVu Sans Mono", color=color,
                    fontweight=weight, zorder=5)


def render_waveform(vcd, rows, start, end, out_png, title, subtitle, notes,
                    spans=None, badges=None, fig_width=FIG_WIDTH, dpi=DPI):
    """Render one timing diagram.

    rows   : list of dicts {name, label, kind ('bit'|'bus'), fmt?}
    start  : first cycle shown (inclusive)
    end    : last cycle shown (inclusive); x-axis runs start .. end+1
    notes  : list of strings printed under the x-axis (already numbered)
    spans  : list of (x0, x1, colour, alpha) vertical event shading
    badges : list of (number, x_cycle, y_rowcoord, colour) circular markers
    """
    nrows = len(rows)
    period = CLOCK_PERIOD
    t0 = start * period + period / 2.0          # rising edge of cycle `start`
    t1 = (end + 1) * period + period / 2.0      # rising edge after cycle `end`

    fig_width = float(fig_width)
    dpi = int(dpi)
    meas = _Measurer()
    text_max_in = fig_width - TEXT_LEFT_IN - TEXT_RIGHT_IN

    # --- wrap all long text blocks using measured widths -------------------
    title_lines = _wrap_balanced(title, FS_TITLE, text_max_in, meas,
                                 weight="bold", cont_indent=None)
    subtitle_lines = _wrap_pipes(subtitle, FS_SUBTITLE, text_max_in, meas)
    xlabel_text = ("Cycle number  (tick c = rising clock edge of cycle c; "
                   "1 cycle = 50 VCD units = 5 ns; VCD timescale 100 ps; "
                   "signals sampled per cycle from scope testbench.pipeline_0)")
    note_lines = []
    for n in notes:
        note_lines.extend(_wrap_balanced(n, FS_NOTES, text_max_in, meas,
                                         cont_indent="    "))

    # --- geometry (inches) -------------------------------------------------
    max_lab = max(len(r["label"]) for r in rows)
    left_in = max_lab * 0.602 * FS_YTICK / 72.0 + 0.26
    right_in = 0.22
    ax_w_in = fig_width - left_in - right_in
    unit_in = ax_w_in / float(end + 1 - start)      # inches per cycle
    ax_h_in = ROW_IN * nrows + 0.36

    ax_center_in = left_in + ax_w_in / 2.0
    xlabel_max_in = 2.0 * min(ax_center_in, fig_width - ax_center_in) - 0.20
    xlabel_lines = _wrap_balanced(xlabel_text, FS_XLABEL, xlabel_max_in, meas,
                                  cont_indent=None)

    title_h = len(title_lines) * FS_TITLE * 1.12 / 72.0
    sub_h = len(subtitle_lines) * FS_SUBTITLE * 1.18 / 72.0
    top_in = 0.12 + title_h + 0.07 + sub_h + 0.13

    tick_region_in = (8.0 + FS_XTICK * 1.08 + 6.0) / 72.0
    xlabel_h = len(xlabel_lines) * FS_XLABEL * 1.18 / 72.0
    notes_h = len(note_lines) * FS_NOTES * 1.40 / 72.0
    bottom_in = tick_region_in + xlabel_h + 0.13 + notes_h + 0.10

    fig_h = ax_h_in + top_in + bottom_in

    fig = plt.figure(figsize=(fig_width, fig_h), dpi=dpi)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([left_in / fig_width, bottom_in / fig_h,
                       ax_w_in / fig_width, ax_h_in / fig_h])

    # row geometry: row i centre at y = 0.65 + i (y axis inverted: down = larger y)
    def row_y(i):
        return 0.65 + i

    # alternating row background bands
    for i in range(nrows):
        ax.axhspan(row_y(i) - 0.5, row_y(i) + 0.5,
                   color=ROW_BAND if i % 2 == 0 else "#ffffff",
                   lw=0, zorder=0)

    # event shading spans
    for x0, x1, col, alpha in (spans or []):
        ax.axvspan(x0, x1, color=col, alpha=alpha, lw=0, zorder=0.5)

    # vertical cycle grid + cycle ticks
    for c in range(start, end + 2):
        ax.axvline(c, color=GRID_COL, lw=0.9, zorder=1)

    # signals
    ytick_pos = []
    ytick_lab = []
    for i, row in enumerate(rows):
        cy = row_y(i)
        ytick_pos.append(cy)
        ytick_lab.append(row["label"])
        segs = vcd.segments(row["name"], t0, t1)
        if row["kind"] == "bus":
            fmt = row.get("fmt", fmt_hex)
            fsize = _fit_bus_font(segs, fmt, unit_in, FS_BUS)
            weight = "bold" if fsize < 0.80 * FS_BUS else "normal"
            _draw_bus(ax, segs, cy, period, fmt, unit_in, fsize, weight)
        else:
            _draw_bit(ax, segs, cy, period)

    # numbered event badges
    for num, x, y, col in (badges or []):
        ax.text(x, y, str(num), ha="center", va="center", fontsize=FS_BADGE,
                fontweight="bold", color="white", zorder=8,
                bbox=dict(boxstyle="circle,pad=0.08", fc=col, ec="white",
                          lw=1.2))

    # axes cosmetics
    ax.set_xlim(start, end + 1)
    ax.set_ylim(nrows + 0.18, 0.05)          # inverted: row 0 at the top
    ax.set_yticks(ytick_pos)
    ax.set_yticklabels(ytick_lab, fontsize=FS_YTICK, family="DejaVu Sans Mono",
                       color="#0f172a")
    ax.tick_params(axis="y", length=0, pad=8)
    ax.set_xticks([c for c in range(start, end + 2)])
    ax.set_xticklabels([str(c) for c in range(start, end + 2)],
                       fontsize=FS_XTICK, color="#334155")
    ax.tick_params(axis="x", length=3.2, pad=3.5, colors="#94a3b8")
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#94a3b8")
    ax.spines["bottom"].set_linewidth(1.0)

    # title / subtitle / x-axis label / notes (figure coordinates)
    fig.text(TEXT_LEFT_IN / fig_width, 1.0 - 0.12 / fig_h,
             "\n".join(title_lines), fontsize=FS_TITLE, fontweight="bold",
             color="#0f172a", va="top", ha="left", linespacing=1.12)
    fig.text(TEXT_LEFT_IN / fig_width,
             1.0 - (0.12 + title_h + 0.07) / fig_h,
             "\n".join(subtitle_lines), fontsize=FS_SUBTITLE, color=SUB_COL,
             va="top", ha="left", linespacing=1.18)
    fig.text(ax_center_in / fig_width, (0.10 + notes_h + 0.13) / fig_h,
             "\n".join(xlabel_lines), fontsize=FS_XLABEL, color="#334155",
             va="bottom", ha="center", linespacing=1.18)
    if note_lines:
        fig.text(TEXT_LEFT_IN / fig_width, 0.10 / fig_h,
                 "\n".join(note_lines), fontsize=FS_NOTES, color=NOTE_COL,
                 va="bottom", ha="left", linespacing=1.40,
                 family="DejaVu Sans")

    meas.close()
    out_png = Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(out_png), dpi=dpi, facecolor="white")
    plt.close(fig)
    size = out_png.stat().st_size
    print("wrote %s (%d bytes, %d x %d px)" %
          (out_png, size, int(round(fig_width * dpi)), int(round(fig_h * dpi))))
    print("  layout: fig %.2f x %.2f in, left %.2f in, ax %.2f x %.2f in, "
          "row %.3f in; title %d sub %d xlabel %d note lines %d"
          % (fig_width, fig_h, left_in, ax_w_in, ax_h_in, ROW_IN,
             len(title_lines), len(subtitle_lines), len(xlabel_lines),
             len(note_lines)))
    return out_png


# ---------------------------------------------------------------------------
# Figure 1: taken-branch flush + target fetch (05-loop)
# ---------------------------------------------------------------------------
def make_branch_figure():
    vcd_path = VCD_DIR / "lab21_05-loop.vcd"
    vcd = VCD(vcd_path)
    start, end = 21, 60            # 40 cycles

    # ---- sanity checks on the plotted evidence ---------------------------
    red_cycles = [c for c in range(start, end + 1)
                  if vcd.cycle_value("redirect", c) == "1"]
    print("branch: redirect cycles in window %d..%d: %s"
          % (start, end, red_cycles))
    assert red_cycles == list(range(23, end + 1, 4)), red_cycles
    for c in red_cycles:
        nxt = c + 1
        assert vcd.cycle_value("if_id_valid_inst", nxt) == "0", c
        assert vcd.cycle_value("id_ex_valid_inst", nxt) == "0", c
        assert fmt_hex(vcd.cycle_value("if_stage_pc", nxt))[0] == "0x4", c
    print("branch checks OK: every redirect=1 at cycle c gives if_id_valid=0, "
          "id_ex_valid=0 and if_stage_pc=0x4 at cycle c+1")

    rows = [
        dict(name="clock", label="clock", kind="bit"),
        dict(name="if_stage_pc", label="if_stage_pc [63:0]", kind="bus"),
        dict(name="redirect", label="redirect", kind="bit"),
        dict(name="if_valid_inst_out", label="if_valid_inst_out", kind="bit"),
        dict(name="if_id_valid_inst", label="if_id_valid_inst", kind="bit"),
        dict(name="id_ex_valid_inst", label="id_ex_valid_inst", kind="bit"),
        dict(name="ex_mem_valid_inst", label="ex_mem_valid_inst", kind="bit"),
        dict(name="mem_wb_valid_inst", label="mem_wb_valid_inst", kind="bit"),
        dict(name="mem_stall_w", label="mem_stall_w", kind="bit"),
        dict(name="load_use_stall", label="load_use_stall", kind="bit"),
    ]

    # exact event shading straight from the VCD timelines
    t0 = start * CLOCK_PERIOD + CLOCK_PERIOD / 2.0
    t1 = (end + 1) * CLOCK_PERIOD + CLOCK_PERIOD / 2.0
    spans = []
    for ta, tb, v in vcd.segments("redirect", t0, t1):
        if v == "1":
            spans.append((ta / CLOCK_PERIOD - 0.5, tb / CLOCK_PERIOD - 0.5,
                          "#fde68a", 0.80))          # redirect = 1 cycle
    for ta, tb, v in vcd.segments("if_id_valid_inst", t0, t1):
        if v == "0":
            spans.append((ta / CLOCK_PERIOD - 0.5, tb / CLOCK_PERIOD - 0.5,
                          "#bfdbfe", 0.75))          # flush bubble cycle

    # row indices (0-based): 0 clock, 1 pc, 2 redirect, 3 if_valid,
    # 4 if_id_valid, 5 id_ex_valid, ...
    ry = lambda i: 0.65 + i
    badges = [
        ("1", 23.5, ry(2) - 0.45, BADGE_COL),   # redirect=1 pulse
        ("2", 24.5, ry(4) + 0.50, BADGE_COL),   # IF/ID + ID/EX bubbles
        ("3", 24.5, ry(1) - 0.47, "#1d4ed8"),   # target fetch PC=0x4
    ]

    title = ("lab2_1 pipeline waveform: taken-branch redirect, IF/ID + ID/EX flush "
             "bubbles, and target fetch (test 05-loop)")
    subtitle = ("Source: results/vcd/lab21_05-loop.vcd  |  cycles %d-%d (%d cycles)  |  "
                "05-loop: always-taken loop branch `bgt` at PC 0x8 -> target 0x4  |  "
                "shading: yellow = redirect=1, blue = flush bubble cycle"
                % (start, end, end - start + 1))
    notes = [
        "1.  redirect = 1 every 4 cycles (23, 27, 31, ..., 59): the taken branch is in ID/EX, ex_take_branch_w = 1 and ex_branch_target_w = 0x4.",
        "2.  Flush cycle (24, 28, ..., 60): if_id_valid_inst = 0 and id_ex_valid_inst = 0, i.e. IF/ID and ID/EX are turned into bubbles; if_valid_inst_out = 0 already in the redirect cycle.",
        "3.  Target fetch: one cycle after redirect = 1, if_stage_pc jumps from 0x10 (wrong-path) to 0x4 and refills 0x8, 0xc, 0x10; the 4-cycle loop pattern repeats for all 10 taken branches in this window.",
        "    mem_stall_w and load_use_stall stay 0 throughout: the flush bubbles are caused purely by the branch redirect, not by a memory or load-use stall.",
    ]

    return render_waveform(vcd, rows, start, end,
                           ASSET_DIR / "wave_lab21_branch.png",
                           title, subtitle, notes, spans=spans, badges=badges)


# ---------------------------------------------------------------------------
# Figure 2: load/store memory handshake + pipeline stall (12-copy)
# ---------------------------------------------------------------------------
def make_mem_figure():
    vcd_path = VCD_DIR / "lab21_12-copy.vcd"
    vcd = VCD(vcd_path)
    start, end = 47, 56            # 10 cycles

    # ---- sanity checks on the plotted evidence ---------------------------
    stall_cycles = [c for c in range(start, end + 1)
                    if vcd.cycle_value("mem_stall_w", c) == "1"]
    print("mem: mem_stall_w=1 cycles in window %d..%d: %s"
          % (start, end, stall_cycles))
    assert stall_cycles == [50, 51, 52, 53, 54, 55], stall_cycles
    assert fmt_hex(vcd.cycle_value("dmem_command", 50)) == ("0x2", False)   # BUS_STORE
    assert fmt_hex(vcd.cycle_value("dmem_command", 51)) == ("0x1", False)   # BUS_LOAD
    assert fmt_hex(vcd.cycle_value("mem2proc_response", 52)) == ("0x2", False)
    assert fmt_hex(vcd.cycle_value("mem2proc_tag", 56)) == ("0x2", False)
    assert fmt_hex(vcd.cycle_value("mem2proc_data", 56)) == ("0xa", False)
    assert vcd.cycle_value("mem_stall_w", 56) == "0"
    assert vcd.cycle_value("pipeline_commit_wr_en", 56) == "1"
    assert fmt_hex(vcd.cycle_value("pipeline_commit_wr_data", 56)) == ("0xa", False)
    print("mem checks OK: store c50 -> load c51 -> response tag 2 c52 -> "
          "stall c50-c55 -> tag 2/data 0xa c56 (commit)")

    rows = [
        dict(name="clock", label="clock", kind="bit"),
        dict(name="if_stage_pc", label="if_stage_pc [63:0]", kind="bus"),
        dict(name="dmem_command", label="dmem_command [1:0]", kind="bus", fmt=fmt_cmd),
        dict(name="proc2mem_command", label="proc2mem_command [1:0]", kind="bus", fmt=fmt_cmd),
        dict(name="proc2mem_addr", label="proc2mem_addr [63:0]", kind="bus"),
        dict(name="proc2mem_data", label="proc2mem_data [63:0]", kind="bus"),
        dict(name="mem2proc_response", label="mem2proc_response [3:0]", kind="bus"),
        dict(name="mem2proc_tag", label="mem2proc_tag [3:0]", kind="bus"),
        dict(name="mem2proc_data", label="mem2proc_data [63:0]", kind="bus"),
        dict(name="mem_stall_w", label="mem_stall_w", kind="bit"),
        dict(name="load_use_stall", label="load_use_stall", kind="bit"),
        dict(name="if_id_valid_inst", label="if_id_valid_inst", kind="bit"),
        dict(name="id_ex_valid_inst", label="id_ex_valid_inst", kind="bit"),
        dict(name="ex_mem_valid_inst", label="ex_mem_valid_inst", kind="bit"),
        dict(name="mem_wb_valid_inst", label="mem_wb_valid_inst", kind="bit"),
        dict(name="pipeline_commit_wr_en", label="pipeline_commit_wr_en", kind="bit"),
        dict(name="pipeline_commit_wr_data", label="pipeline_commit_wr_data [63:0]", kind="bus"),
    ]

    t0 = start * CLOCK_PERIOD + CLOCK_PERIOD / 2.0
    t1 = (end + 1) * CLOCK_PERIOD + CLOCK_PERIOD / 2.0
    spans = []
    for ta, tb, v in vcd.segments("mem_stall_w", t0, t1):
        if v == "1":
            spans.append((ta / CLOCK_PERIOD - 0.5, tb / CLOCK_PERIOD - 0.5,
                          "#fecaca", 0.55))

    # row indices: 0 clock, 1 pc, 2 dmem_cmd, 3 proc2mem_cmd, 4 addr, 5 data,
    # 6 response, 7 tag, 8 mem2proc_data, 9 mem_stall, 10 load_use,
    # 11 if_id_v, 12 id_ex_v, 13 ex_mem_v, 14 mem_wb_v, 15 wr_en, 16 wr_data
    ry = lambda i: 0.65 + i
    badges = [
        ("1", 50.5, ry(2) - 0.47, BADGE_COL),      # BUS_STORE
        ("2", 51.5, ry(3) - 0.47, "#1d4ed8"),      # BUS_LOAD
        ("3", 52.2, ry(6) - 0.47, "#1d4ed8"),      # response = tag 2
        ("4", 54.0, ry(9) - 0.45, "#b91c1c"),      # mem_stall_w high
        ("5", 56.2, ry(7) - 0.47, "#047857"),      # tag 2 / data 0xa return
        ("6", 56.5, ry(16) - 0.47, BADGE_COL),     # load commits
    ]

    title = ("lab2_1 pipeline waveform: data-memory store/load handshake, mem_stall_w "
             "freeze and write-back (test 12-copy)")
    subtitle = ("Source: results/vcd/lab21_12-copy.vcd  |  cycles %d-%d (%d cycles)  |  "
                "dmem/proc2mem command encoding: 0=NONE, 1=LOAD, 2=STORE (BUS_NONE/BUS_LOAD/BUS_STORE)  |  "
                "shaded red: mem_stall_w = 1" % (start, end, end - start + 1))
    notes = [
        "1.  Cycle 50: dmem_command = BUS_STORE: store 0xa to 0x1008; mem_stall_w = 1 for this cycle until the memory accepts it (mem2proc_response = 1 in cycle 51).",
        "2.  Cycle 51: dmem_command = BUS_LOAD: load from 0x1008; the load-use hazard already inserted an ID/EX bubble (load_use_stall = 1 in cycle 50, id_ex_valid_inst = 0 in cycles 51-55).",
        "3.  Cycle 52: mem2proc_response = 0x2: load accepted with tag 2 (mem_stage_0.state = S_WAIT, tag = 2); response then returns to 0 while the memory counts latency.",
        "4.  Cycles 51-55: mem_stall_w = 1 (load stall: request cycle 51 + wait cycles 52-55) freezes the pipeline: if_stage_pc holds 0x18, IF/ID and EX/MEM hold (ex_mem_valid_inst = 1); during cycles 52-55 MEM/WB is forced to a bubble (mem_wb_valid_inst = 0).",
        "5.  Cycle 56: mem2proc_tag = 0x2 returns mem2proc_data = 0xa: mem_stall_w = 0, the load enters MEM/WB and commits (pipeline_commit_wr_en = 1, pipeline_commit_wr_data = 0xa); the next store begins in cycle 57.",
        "6.  proc2mem_* is the shared I/D bus: mem2proc response/tag events not aligned with dmem_command (e.g. tag 1 / data 0x555 at cycle 50) are background I-cache line fills; only the dmem_command-aligned events belong to this load/store.",
    ]

    return render_waveform(vcd, rows, start, end,
                           ASSET_DIR / "wave_lab21_mem.png",
                           title, subtitle, notes, spans=spans, badges=badges)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main(argv):
    if len(argv) >= 2 and argv[0] == "--info":
        VCD(argv[1]).describe()
        return 0
    targets = argv if argv else ["branch", "mem"]
    for t in targets:
        if t == "branch":
            make_branch_figure()
        elif t == "mem":
            make_mem_figure()
        else:
            print("unknown target: %s (use 'branch' or 'mem')" % t)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
