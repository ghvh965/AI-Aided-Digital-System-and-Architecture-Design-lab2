#!/usr/bin/env python3
"""Render a timing diagram for the Lab 2.2 convolution accelerator (P_OC = 1).

Parses the VCD written by Synopsys VCS for testbench case C03
(results/vcd/lab22_C03.vcd, scope conv_accel_tb.c03) using only the Python
standard library, then draws a ~60-cycle window at the end of frame 1 that
contains:
  * backpressure stalls (out_valid = 1, out_ready = 0, out_data held), and
  * the final output handshake whose rising edge clears busy and raises the
    one-cycle done pulse.

Output: report/assets/lab22_wave_C03.png

Conventions
-----------
x is measured in clock cycles relative to the rising clock edge that accepts
`start` (the edge where busy rises 0 -> 1):

    x = (t - t_start) / T_clk

Frame cycle k is the k-th clock period after start acceptance, so its ending
rising edge is at x = k.  C03 frame 1 uses 1973 cycles (the testbench reports
"90 outputs in 1973 cycles"), hence the final handshake edge is at x = 1973.
"""

from __future__ import annotations

import argparse
import bisect
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, Polygon, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
DEFAULT_VCD = HERE.parent / "results" / "vcd" / "lab22_C03.vcd"
DEFAULT_OUT = HERE / "assets" / "lab22_wave_C03.png"

STATE_NAMES = {"00": "IDLE", "01": "CALC", "10": "EMIT"}

# --- typography and layout (figure inches / points) ------------------------
# Print scale: the PNG is placed at 95% of the 182 mm A4 text column
# (~173 mm = 6.81 in), so effective print size = fontsize * 6.81 / FIG_W.
FIG_W = 17.0
TEXT_MARGIN_IN = 0.25
FS_TITLE = 18.8        # ~7.5 pt effective in print (bold)
FS_SUBTITLE = 14.4     # ~5.8 pt effective
FS_YTICK = 16.5        # ~6.6 pt effective (signal names, monospace)
FS_XTICK = 14.2        # ~5.7 pt effective
FS_XLABEL = 15.2       # ~6.1 pt effective
FS_ANN = 13.6          # ~5.4 pt effective (STALL / handshake callouts)
FS_LEGEND = 13.4       # ~5.4 pt effective
FS_NOTES = 13.0        # ~5.2 pt effective
FS_STATE = 15.0        # ~6.0 pt effective (in-bus state labels)
FS_DATA = 14.2         # ~5.7 pt effective target (clamped to fit 7-cycle beat)
ROW_UNIT_IN = 0.54     # inches per waveform row
ANN_UNITS = 3.15       # row units reserved above the top row for callouts
LEGEND_BOX_IN = 0.72   # vertical space reserved for the 2-row legend


class _Measurer:
    """Measure rendered text widths in inches so lines can be wrapped/fitted."""

    def __init__(self) -> None:
        self._fig = plt.figure(figsize=(2.0, 1.0), dpi=100)
        self._renderer = self._fig.canvas.get_renderer()
        self._cache: dict[tuple, float] = {}

    def width_in(self, s: str, fontsize: float, family: str = "DejaVu Sans",
                 weight: str = "normal") -> float:
        if not s:
            return 0.0
        key = (s, round(fontsize, 3), family, weight)
        val = self._cache.get(key)
        if val is None:
            t = self._fig.text(0.0, 0.0, s, fontsize=fontsize, family=family, fontweight=weight)
            val = t.get_window_extent(self._renderer).width / 100.0
            t.remove()
            self._cache[key] = val
        return val

    def close(self) -> None:
        plt.close(self._fig)


def _wrap_balanced(text: str, fontsize: float, max_in: float, meas: _Measurer,
                   family: str = "DejaVu Sans", weight: str = "normal",
                   cont_indent: str | None = "    ") -> list[str]:
    """Wrap text into the minimum number of lines <= max_in, then rebalance."""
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

    def lines_at(limit: float) -> list[str]:
        indent = cont_indent or ""
        lines: list[str] = []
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


def _wrap_pipes(text: str, fontsize: float, max_in: float, meas: _Measurer,
                family: str = "DejaVu Sans", weight: str = "normal") -> list[str]:
    """Wrap at '  |  ' clause boundaries first; fall back to balanced words."""
    sep = "  |  "
    parts = text.split(sep)
    lines: list[str] = []
    cur: str | None = None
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
                sub = _wrap_balanced(part, fontsize, max_in, meas, family, weight, cont_indent=None)
                lines.extend(sub[:-1])
                cur = sub[-1]
    if cur is not None:
        lines.append(cur)
    return lines


# --------------------------------------------------------------------------
# Minimal VCD reader (stdlib only)
# --------------------------------------------------------------------------
def parse_timescale_ps(token: str) -> float:
    token = token.strip().lower()
    units = {"s": 1e12, "ms": 1e9, "us": 1e6, "ns": 1e3, "ps": 1.0, "fs": 1e-3}
    for suffix in ("ms", "us", "ns", "ps", "fs", "s"):
        if token.endswith(suffix):
            return float(token[: -len(suffix)]) * units[suffix]
    raise ValueError(f"Unsupported timescale token: {token!r}")


class VCD:
    def __init__(self) -> None:
        self.vars: dict[str, tuple[str, int, str]] = {}  # full name -> (id, width, type)
        self.changes: dict[str, list[tuple[int, str]]] = {}  # id -> [(time, bits)]
        self.timescale_ps = 1.0
        self.end_time = 0


def parse_vcd(path: Path) -> VCD:
    vcd = VCD()
    scope: list[str] = []
    in_header = True
    pending_tscale = False
    time = 0
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            line = raw.strip()
            if not line:
                continue
            if in_header:
                if pending_tscale:
                    if line == "$end":
                        pending_tscale = False
                    else:
                        vcd.timescale_ps = parse_timescale_ps(line.split()[0])
                    continue
                if line.startswith("$timescale"):
                    toks = [t for t in line.split()[1:] if t != "$end"]
                    if toks:
                        vcd.timescale_ps = parse_timescale_ps(toks[0])
                    else:
                        pending_tscale = True
                elif line.startswith("$scope"):
                    scope.append(line.split()[2])
                elif line.startswith("$upscope"):
                    scope.pop()
                elif line.startswith("$var"):
                    parts = line.split()
                    typ, width, vid, name = parts[1], int(parts[2]), parts[3], parts[4]
                    vcd.vars[".".join(scope + [name])] = (vid, width, typ)
                elif line.startswith("$enddefinitions"):
                    in_header = False
                continue
            # value-change section
            if line[0] == "#":
                time = int(line[1:])
                if time > vcd.end_time:
                    vcd.end_time = time
            elif line[0] == "$":
                continue  # $dumpvars / $end / $comment
            elif line[0] in "01xzXZ":
                vcd.changes.setdefault(line[1:], []).append((time, line[0].lower()))
            elif line[0] in "bBrR":
                parts = line.split()
                if len(parts) == 2:
                    vcd.changes.setdefault(parts[1], []).append((time, parts[0][1:].lower()))
    return vcd


class Signal:
    """Piecewise-constant VCD signal; value changes at time t are applied at t."""

    def __init__(self, name: str, width: int, changes: list[tuple[int, str]]) -> None:
        self.name = name
        self.width = width
        self.changes = changes
        self.times = [c[0] for c in changes]

    def bits_at(self, t: int) -> str | None:
        i = bisect.bisect_right(self.times, t) - 1
        if i < 0:
            return None
        v = self.changes[i][1]
        if len(v) == 1:
            return v
        if len(v) < self.width:
            pad = v[0] if v[0] in "xz" else "0"
            v = v.rjust(self.width, pad)
        return v[-self.width :]

    def int_at(self, t: int) -> int | None:
        b = self.bits_at(t)
        if b is None or any(c not in "01" for c in b):
            return None
        return int(b, 2)


def get_signal(vcd: VCD, full_name: str) -> Signal:
    vid, width, _typ = vcd.vars[full_name]
    return Signal(full_name, width, vcd.changes.get(vid, []))


def high_spans(sig: Signal, t0: int, t1: int) -> list[tuple[int, int]]:
    """Return sub-intervals of [t0, t1] where a 1-bit signal is '1'."""
    spans: list[tuple[int, int]] = []
    cur = sig.bits_at(t0)
    start = t0 if cur == "1" else None
    for t, v in sig.changes:
        if t <= t0:
            continue
        if t > t1:
            break
        if v == "1" and cur != "1":
            start = t
        elif v != "1" and cur == "1" and start is not None:
            spans.append((start, t))
            start = None
        cur = v
    if start is not None:
        spans.append((start, t1))
    return spans


def condition_spans(sig_a: Signal, sig_b: Signal, t0: int, t1: int, cond) -> list[tuple[int, int]]:
    """Intervals inside [t0, t1] where cond(bits_a, bits_b) holds."""
    pts = {t0, t1}
    for sig in (sig_a, sig_b):
        for t, _v in sig.changes:
            if t0 < t < t1:
                pts.add(t)
    ordered = sorted(pts)
    spans: list[tuple[int, int]] = []
    for a, b in zip(ordered, ordered[1:]):
        if cond(sig_a.bits_at(a), sig_b.bits_at(a)):
            if spans and spans[-1][1] == a:
                spans[-1] = (spans[-1][0], b)
            else:
                spans.append((a, b))
    return spans


# --------------------------------------------------------------------------
# VCD analysis: locate frame 1, its stalls and its final handshake
# --------------------------------------------------------------------------
def analyse(vcd: VCD, case_scope: str):
    prefix = case_scope + "."
    s = {
        name: get_signal(vcd, prefix + name)
        for name in ("clk", "rst_n", "start", "busy", "out_valid", "out_ready", "done", "out_data")
    }
    s["state"] = get_signal(vcd, prefix + "dut.state")

    # Clock rising edges and period.
    posedges = [a for a, _b in high_spans(s["clk"], 0, vcd.end_time)]
    diffs = [b - a for a, b in zip(posedges, posedges[1:]) if b - a > 0]
    period = min(diffs)  # ps

    # Frame start: rising edge where start is sampled high and busy rises 0 -> 1.
    t_start = None
    for t in posedges:
        if (
            s["start"].bits_at(t - 1) == "1"
            and s["busy"].bits_at(t - 1) == "0"
            and s["busy"].bits_at(t) == "1"
        ):
            t_start = t
            break
    if t_start is None:
        raise RuntimeError("No start-accepted rising edge found in VCD")

    # Frame end: rising edge where busy falls 1 -> 0 and done rises 0 -> 1.
    t_end = None
    for t in posedges:
        if t <= t_start:
            continue
        if (
            s["busy"].bits_at(t - 1) == "1"
            and s["busy"].bits_at(t) == "0"
            and s["done"].bits_at(t - 1) == "0"
            and s["done"].bits_at(t) == "1"
        ):
            t_end = t
            break
    if t_end is None:
        raise RuntimeError("No frame-end (busy fall / done rise) edge found in VCD")

    frame_cycles = round((t_end - t_start) / period)

    # Per-cycle classification at each rising edge of frame 1.
    stall_cycles: list[int] = []
    handshake_cycles: list[int] = []
    for k in range(1, frame_cycles + 1):
        t_edge = t_start + k * period
        ov = s["out_valid"].bits_at(t_edge - 1)
        orr = s["out_ready"].bits_at(t_edge - 1)
        if ov == "1" and orr == "0":
            stall_cycles.append(k)
        elif ov == "1" and orr == "1":
            handshake_cycles.append(k)

    # Group consecutive stall cycles into runs.
    stall_groups: list[list[int]] = []
    for k in stall_cycles:
        if stall_groups and k == stall_groups[-1][-1] + 1:
            stall_groups[-1].append(k)
        else:
            stall_groups.append([k])

    return {
        "sig": s,
        "period": period,
        "t_start": t_start,
        "t_end": t_end,
        "frame_cycles": frame_cycles,
        "stall_groups": stall_groups,
        "handshake_cycles": handshake_cycles,
    }


# --------------------------------------------------------------------------
# Waveform drawing helpers
# --------------------------------------------------------------------------
def to_segments(sig: Signal, x0: float, x1: float, t_start: int, period: int):
    """Return [(xa, xb, bits)] covering [x0, x1] in cycle units (step values)."""
    t0 = t_start + x0 * period
    t1 = t_start + x1 * period
    pts = [t0]
    for t, _v in sig.changes:
        if t <= t0:
            continue
        if t > t1:
            break
        pts.append(t)
    pts.append(t1)
    segs: list[tuple[float, float, str]] = []
    for a, b in zip(pts, pts[1:]):
        if b <= a:
            continue
        va = sig.bits_at(a)
        if va is None:
            continue
        xa = (a - t_start) / period
        xb = (b - t_start) / period
        if segs and segs[-1][2] == va and abs(segs[-1][1] - xa) < 1e-9:
            segs[-1] = (segs[-1][0], xb, va)
        else:
            segs.append((xa, xb, va))
    return segs


def bit_level(v: str, ylo: float, yhi: float) -> float:
    if v == "1":
        return yhi
    if v == "0":
        return ylo
    return 0.5 * (ylo + yhi)


def draw_bit_row(ax, segs, y0: float, line_color: str, fill_color: str, height: float = 0.68):
    ylo = y0 + (1.0 - height) / 2.0
    yhi = ylo + height
    for xa, xb, v in segs:
        if v == "1":
            ax.add_patch(
                Rectangle((xa, ylo), xb - xa, yhi - ylo, facecolor=fill_color, edgecolor="none", alpha=0.55, zorder=1)
            )
    xs: list[float] = []
    ys: list[float] = []
    for i, (xa, xb, v) in enumerate(segs):
        y = bit_level(v, ylo, yhi)
        if i == 0:
            xs += [xa, xb]
            ys += [y, y]
        else:
            pv = segs[i - 1][2]
            if pv == v:
                xs[-1] = xb
            else:
                xs += [xa, xa, xb]
                ys += [bit_level(pv, ylo, yhi), y, y]
    ax.plot(xs, ys, color=line_color, lw=1.8, zorder=3, solid_joinstyle="miter", solid_capstyle="butt")


def draw_bus_row(ax, segs, y0: float, edge_color: str, fill_color: str, label_fn, height: float = 0.66):
    ylo = y0 + (1.0 - height) / 2.0
    yhi = ylo + height
    ymid = 0.5 * (ylo + yhi)
    base_slant = 0.14  # cycles
    for i, (xa, xb, v) in enumerate(segs):
        width = xb - xa
        if width <= 1e-9:
            continue
        left_slant = i > 0 and segs[i - 1][2] != v
        right_slant = i < len(segs) - 1 and segs[i + 1][2] != v
        slant = min(base_slant, width / 3.0)
        pts: list[tuple[float, float]] = []
        if left_slant:
            pts.append((xa, ymid))
            pts.append((xa + slant, yhi))
        else:
            pts.append((xa, yhi))
        if right_slant:
            pts.append((xb - slant, yhi))
            pts.append((xb, ymid))
            pts.append((xb - slant, ylo))
        else:
            pts.append((xb, yhi))
            pts.append((xb, ylo))
        if left_slant:
            pts.append((xa + slant, ylo))
        else:
            pts.append((xa, ylo))
        ax.add_patch(
            Polygon(pts, closed=True, facecolor=fill_color, edgecolor=edge_color, lw=1.6, zorder=2, joinstyle="miter")
        )
        label = label_fn(v, width, xa, xb)
        if label is not None:
            text, fontsize = label
            ax.text(
                0.5 * (xa + xb),
                ymid,
                text,
                ha="center",
                va="center",
                fontsize=fontsize,
                color="#111827",
                zorder=4,
                clip_on=True,
            )


def signed32(value: int) -> int:
    return value - (1 << 32) if value >= (1 << 31) else value


def fmt_hex_dec(bits: str) -> str:
    value = int(bits, 2)
    return f"0x{value:08X} ({signed32(value)})"


# --------------------------------------------------------------------------
# Main render routine
# --------------------------------------------------------------------------
def render(vcd_path: Path, out_path: Path, pre: int = 29, post: int = 31, dpi: int = 150) -> None:
    vcd = parse_vcd(vcd_path)
    case_scope = "conv_accel_tb.c03"
    if case_scope + ".busy" not in vcd.vars:
        # Fallback: pick the scope that declares busy/done/out_valid/out_data.
        candidates = sorted({name.rsplit(".", 1)[0] for name in vcd.vars if name.endswith(".out_data")})
        for cand in candidates:
            if all(f"{cand}.{n}" in vcd.vars for n in ("busy", "done", "out_valid", "out_ready")):
                case_scope = cand
                break
        else:
            raise RuntimeError(f"Could not locate conv_accel testbench scope in {vcd_path}")

    info = analyse(vcd, case_scope)
    sig = info["sig"]
    period = info["period"]
    t_start = info["t_start"]
    t_end = info["t_end"]
    frame_cycles = info["frame_cycles"]
    stall_groups = info["stall_groups"]
    handshake_cycles = info["handshake_cycles"]

    if not handshake_cycles or handshake_cycles[-1] != frame_cycles:
        raise RuntimeError("Final frame cycle is not an output handshake")
    final_hs_cycle = handshake_cycles[-1]

    # Window in cycle units: [x0, x1] with x1 - x0 = pre + post cycles.
    x0 = float(final_hs_cycle - pre)
    x1 = float(final_hs_cycle + post)
    t_win0 = int(round(t_start + x0 * period))
    t_win1 = int(round(t_start + x1 * period))

    # Stall spans (exact, in cycle units) and stall groups inside the window.
    stall_spans_ps = condition_spans(
        sig["out_valid"], sig["out_ready"], t_win0, t_win1, lambda ov, rd: ov == "1" and rd == "0"
    )
    stall_spans = [((a - t_start) / period, (b - t_start) / period) for a, b in stall_spans_ps]
    hs_spans_ps = condition_spans(
        sig["out_valid"], sig["out_ready"], t_win0, t_win1, lambda ov, rd: ov == "1" and rd == "1"
    )
    hs_spans = [((a - t_start) / period, (b - t_start) / period) for a, b in hs_spans_ps]
    win_stall_groups = [g for g in stall_groups if x0 <= g[0] and g[-1] <= x1]

    # ------------------------------------------------------------------
    # Figure layout
    # ------------------------------------------------------------------
    rows = [
        ("clk", "bit"),
        ("rst_n", "bit"),
        ("start", "bit"),
        ("busy", "bit"),
        ("out_valid", "bit"),
        ("out_ready", "bit"),
        ("done", "bit"),
        ("state", "bus"),
        ("out_data", "bus"),
    ]
    n_rows = len(rows)
    bit_style = {
        # name: (line color, fill color)
        "clk": ("#374151", "#cbd5e1"),
        "rst_n": ("#0f766e", "#5eead4"),
        "start": ("#9a3412", "#fdba74"),
        "busy": ("#c2410c", "#fdba74"),
        "out_valid": ("#1d4ed8", "#93c5fd"),
        "out_ready": ("#15803d", "#86efac"),
        "done": ("#b91c1c", "#fca5a5"),
    }

    meas = _Measurer()
    fig_w = FIG_W
    text_max_in = fig_w - 2 * TEXT_MARGIN_IN

    left_in = max(len(name) for name, _ in rows) * 0.602 * FS_YTICK / 72.0 + 0.28
    right_in = 0.16
    ax_w_in = fig_w - left_in - right_in
    unit_in = ax_w_in / float(x1 - x0)

    row_y = {name: float(n_rows - 1 - i) for i, (name, _kind) in enumerate(rows)}
    top_of_rows = row_y["clk"] + 0.86
    ylim_bottom = -0.42
    ylim_top = top_of_rows + ANN_UNITS  # room for callouts above the clk row
    ax_h_in = (ylim_top - ylim_bottom) * ROW_UNIT_IN

    title_text = (
        "Lab 2.2 conv_accel (P_OC = 1) — Synopsys VCS VCD waveform, case C03 (padding_and_backpressure), frame 1"
    )
    subtitle_text = (
        f"Window: frame cycles {int(x0) + 1}\u2013{int(x1)} ({int(x1 - x0)} cycles) ending shortly after the final "
        f"output beat; frame 1 transfers 90 outputs in {frame_cycles} cycles (matches the Xcelium reference); "
        f"start accepted at t = {t_start / 1000:.0f} ns; scope {case_scope}"
    )
    title_lines = _wrap_balanced(title_text, FS_TITLE, text_max_in, meas, weight="bold", cont_indent=None)
    subtitle_lines = _wrap_pipes(subtitle_text, FS_SUBTITLE, text_max_in, meas)
    title_h = len(title_lines) * FS_TITLE * 1.12 / 72.0
    sub_h = len(subtitle_lines) * FS_SUBTITLE * 1.18 / 72.0
    top_in = 0.12 + title_h + 0.06 + sub_h + 0.13

    bits_hs = sig["out_data"].bits_at(t_end - 1)
    hs_val = fmt_hex_dec(bits_hs) if bits_hs and all(c in "01" for c in bits_hs) else str(bits_hs)

    # Caption / reading notes (built first: they determine the bottom margin).
    lines = [
        "Cycle convention: frame cycle k is the k-th clock period after `start` acceptance; its ending rising edge is at r_x = k "
        "(C03 frame 1 spans k = 1..%d). rst_n stays 1 and start stays 0 throughout this window." % frame_cycles,
    ]
    for idx, group in enumerate(win_stall_groups, start=1):
        k0, k1 = group[0], group[-1]
        bits = sig["out_data"].bits_at(t_start + k1 * period - 1)
        val_txt = fmt_hex_dec(bits) if bits and all(c in "01" for c in bits) else str(bits)
        accepted = next((h for h in handshake_cycles if h > k1), None)
        if accepted is not None and accepted == final_hs_cycle:
            lines.append(
                f"STALL {idx} = final output beat, cycles {k0}\u2013{k1}: out_valid=1 with out_ready=0, so out_data holds "
                f"{val_txt}; accepted at rising edge k = {accepted}, which also ends the frame."
            )
        elif accepted is not None:
            lines.append(
                f"STALL {idx}, cycles {k0}\u2013{k1}: out_valid=1 with out_ready=0, so out_data holds {val_txt}; "
                f"the beat is accepted at rising edge k = {accepted} (out_valid=1 & out_ready=1)."
            )
        else:
            lines.append(
                f"STALL {idx}, cycles {k0}\u2013{k1}: out_valid=1 with out_ready=0, out_data holds {val_txt}."
            )
    lines.append(
        f"Final handshake (rising edge k = {final_hs_cycle}): the last output {hs_val} is accepted; busy falls 1->0, "
        f"done rises 0->1 for exactly one cycle (high during cycle {final_hs_cycle + 1}), out_valid falls and state returns to IDLE."
    )
    lines.append(
        "During CALC (state=01) out_data follows the accumulator acc[0] and updates every clock, so only output-beat and idle "
        "values carry labels; state encoding 00=IDLE, 01=CALC, 10=EMIT."
    )
    note_lines: list[str] = []
    for ln in lines:
        note_lines.extend(_wrap_balanced(ln, FS_NOTES, text_max_in, meas, cont_indent=None))
    notes_h = len(note_lines) * FS_NOTES * 1.42 / 72.0

    tick_region_in = (8.0 + FS_XTICK * 1.08 + 6.0) / 72.0 + FS_XLABEL * 1.15 / 72.0
    legend_gap_above_in = 0.12
    legend_gap_below_in = 0.10
    bottom_in = (tick_region_in + legend_gap_above_in + LEGEND_BOX_IN
                 + legend_gap_below_in + notes_h + 0.10)
    fig_h = top_in + ax_h_in + bottom_in

    fig = plt.figure(figsize=(fig_w, fig_h), dpi=dpi)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([left_in / fig_w, bottom_in / fig_h,
                       ax_w_in / fig_w, ax_h_in / fig_h])

    # Stall shading behind all rows.
    for xa, xb in stall_spans:
        ax.axvspan(xa, xb, color="#f97316", alpha=0.13, lw=0, zorder=0)

    # Largest fontsize <= target for which every labelled cell still fits.
    def fit_row_fs(segs, min_width, target_fs, kind):
        best = target_fs
        for xa, xb, v in segs:
            width = xb - xa
            if kind == "state":
                if width < min_width:
                    continue
                txt = STATE_NAMES.get(v, v)
            else:
                if width < min_width or len(v) != 32 or any(c not in "01" for c in v):
                    continue
                txt = fmt_hex_dec(v)
            avail = width * unit_in - 0.05
            w_t = meas.width_in(txt, target_fs)
            if avail > 0 and w_t > 0:
                best = min(best, target_fs * avail / w_t * 0.99)
        return best

    state_fs = fit_row_fs(to_segments(sig["state"], x0, x1, t_start, period), 1.4, FS_STATE, "state")
    data_fs = fit_row_fs(to_segments(sig["out_data"], x0, x1, t_start, period), 4.0, FS_DATA, "data")

    # Row separators / baselines.
    for name, kind in rows:
        y0 = row_y[name]
        ax.axhline(y0 + 0.02, color="#e5e7eb", lw=0.8, zorder=0)
        segs = to_segments(sig[name], x0, x1, t_start, period)
        if kind == "bit":
            lc, fc = bit_style[name]
            draw_bit_row(ax, segs, y0, lc, fc)
        elif name == "state":
            def state_label(v, width, xa, xb, _fs=state_fs):
                text = STATE_NAMES.get(v, v)
                return (text, _fs) if width >= 1.4 else None

            draw_bus_row(ax, segs, y0, edge_color="#6d28d9", fill_color="#ede9fe", label_fn=state_label)
        else:  # out_data
            def data_label(v, width, xa, xb, _fs=data_fs):
                if width >= 4.0 and len(v) == 32 and all(c in "01" for c in v):
                    return (fmt_hex_dec(v), _fs)
                return None

            draw_bus_row(ax, segs, y0, edge_color="#334155", fill_color="#f8fafc", label_fn=data_label)

    # Final handshake edge line (at x = final_hs_cycle).
    ax.axvline(final_hs_cycle, color="#15803d", lw=2.8, ls="--", zorder=5)

    # Annotations in the top margin.
    ann_color = "#9a3412"
    for idx, group in enumerate(win_stall_groups, start=1):
        k0, k1 = group[0], group[-1]
        span = next(((a, b) for a, b in stall_spans if a <= k0 and b >= k0), None)
        span_lo, span_hi = span if span is not None else (k0 - 0.5, k1 + 0.5)
        center = 0.5 * (span_lo + span_hi)
        bits = sig["out_data"].bits_at(t_start + k1 * period - 1)
        val_txt = fmt_hex_dec(bits) if bits and all(c in "01" for c in bits) else str(bits)
        is_final = k1 == final_hs_cycle - 1 and idx == len(win_stall_groups)
        tag = f"STALL {idx} (final beat)" if is_final else f"STALL {idx}"
        text = f"{tag}: cycles {k0}\u2013{k1}\nout_valid=1, out_ready=0\nout_data={val_txt} held"
        ax.annotate(
            text,
            xy=(center, top_of_rows + 0.08),
            xytext=(center if not is_final else center - 6.0,
                    top_of_rows + (1.35 if not is_final else 2.05)),
            ha="center",
            va="center",
            fontsize=FS_ANN,
            color=ann_color,
            linespacing=1.26,
            arrowprops=dict(arrowstyle="->", color=ann_color, lw=1.6, shrinkA=0, shrinkB=0),
            zorder=6,
        )

    hs_text = (
        f"FINAL HANDSHAKE at rising edge k = {final_hs_cycle}\n"
        f"out_valid=1 & out_ready=1 accepted ({hs_val}):\n"
        f"busy 1->0, done 0->1, state -> IDLE\n"
        f"done is high for one cycle (cycle {final_hs_cycle + 1})"
    )
    ax.annotate(
        hs_text,
        xy=(final_hs_cycle + 0.05, top_of_rows + 0.08),
        xytext=(final_hs_cycle + 4.4, top_of_rows + 1.15),
        ha="left",
        va="center",
        fontsize=FS_ANN,
        color="#166534",
        linespacing=1.26,
        arrowprops=dict(arrowstyle="->", color="#166534", lw=1.6, shrinkA=0, shrinkB=0),
        zorder=6,
    )

    # Axes cosmetics.
    ax.set_xlim(x0, x1)
    ax.set_ylim(ylim_bottom, ylim_top)
    tick_step = 5
    first_tick = int(x0) + 1  # first integer boundary inside window
    first_tick += (-first_tick) % tick_step
    ticks = list(range(first_tick, int(x1) + 1, tick_step))
    ax.set_xticks(ticks)
    ax.set_xticklabels([str(t) for t in ticks], fontsize=FS_XTICK)
    minor = [t for t in range(int(x0) + 1, int(x1) + 1) if t not in ticks]
    ax.set_xticks(minor, minor=True)
    ax.grid(axis="x", which="major", color="#9ca3af", lw=0.9, alpha=0.55, zorder=0)
    ax.grid(axis="x", which="minor", color="#d1d5db", lw=0.55, alpha=0.6, zorder=0)
    ax.tick_params(axis="x", which="both", length=3.5, pad=4)

    ax.set_yticks([row_y[name] + 0.5 for name, _ in rows])
    ax.set_yticklabels([name for name, _ in rows], fontsize=FS_YTICK, family="monospace")
    ax.tick_params(axis="y", length=0, pad=6)
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#6b7280")
    ax.spines["bottom"].set_linewidth(1.0)

    ax.set_xlabel(
        "Frame cycle k  (k-th rising clock edge after `start` is accepted; 1 cycle = 10 ns / 10,000 ps; "
        "final frame-1 edge at k = " + str(frame_cycles) + ")",
        fontsize=FS_XLABEL,
        labelpad=6,
    )

    # Title / subtitle.
    fig.text(
        0.5,
        1.0 - 0.12 / fig_h,
        "\n".join(title_lines),
        ha="center",
        va="top",
        fontsize=FS_TITLE,
        fontweight="bold",
        linespacing=1.12,
    )
    fig.text(
        0.5,
        1.0 - (0.12 + title_h + 0.06) / fig_h,
        "\n".join(subtitle_lines),
        ha="center",
        va="top",
        fontsize=FS_SUBTITLE,
        color="#374151",
        linespacing=1.18,
    )

    # Legend below the axes.
    legend_handles = [
        Patch(facecolor="#f97316", alpha=0.25, edgecolor="#c2410c", label="Backpressure stall (out_valid=1 & out_ready=0, out_data held)"),
        Line2D([0], [0], color="#15803d", lw=2.8, ls="--", label="Final handshake rising edge (busy 1->0, done 0->1)"),
        Patch(facecolor="#f8fafc", edgecolor="#334155", label="out_data bus (hex + signed decimal labels on beats)"),
        Patch(facecolor="#ede9fe", edgecolor="#6d28d9", label="state bus (00 IDLE / 01 CALC / 10 EMIT)"),
    ]
    legend_anchor_y = -(tick_region_in + legend_gap_above_in) / ax_h_in
    leg = ax.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, legend_anchor_y),
        ncol=2,
        fontsize=FS_LEGEND,
        frameon=True,
        framealpha=0.95,
        edgecolor="#d1d5db",
        handlelength=1.8,
        columnspacing=1.6,
    )

    # Caption / reading notes at the bottom of the figure.
    fig.text(
        TEXT_MARGIN_IN / fig_w,
        0.10 / fig_h,
        "\n".join(note_lines),
        ha="left",
        va="bottom",
        fontsize=FS_NOTES,
        color="#1f2937",
        linespacing=1.42,
    )

    fig.canvas.draw()
    leg_bb = leg.get_window_extent(fig.canvas.get_renderer())
    print(
        f"Layout           : fig {fig_w:.2f} x {fig_h:.2f} in, left {left_in:.2f} in, "
        f"ax {ax_w_in:.2f} x {ax_h_in:.2f} in, legend h {leg_bb.height / dpi:.2f} in, "
        f"title {len(title_lines)} sub {len(subtitle_lines)} notes {len(note_lines)} lines"
    )
    print(f"In-bus label fs  : state {state_fs:.1f} pt, out_data {data_fs:.1f} pt")
    meas.close()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=dpi, facecolor="white")
    plt.close(fig)

    # Console summary (useful as run evidence).
    print(f"VCD              : {vcd_path}")
    print(f"Scope            : {case_scope}")
    print(f"Timescale        : {vcd.timescale_ps:g} ps; clock period {period} ps ({period / 1000:g} ns)")
    print(f"Frame 1 start    : t = {t_start} ps (start accepted, busy rises)")
    print(f"Frame 1 end      : t = {t_end} ps (busy falls, done rises), {frame_cycles} cycles")
    print(f"Window           : cycles {int(x0) + 1}..{int(x1)} (x in [{x0:g}, {x1:g}])")
    print(f"Stall groups     : {win_stall_groups}")
    print(f"Stall spans (x)  : {[(round(a, 2), round(b, 2)) for a, b in stall_spans]}")
    print(f"Handshake spans  : {[(round(a, 2), round(b, 2)) for a, b in hs_spans]}")
    print(f"Final handshake  : cycle {final_hs_cycle}, out_data {hs_val}, done high during cycle {final_hs_cycle + 1}")
    print(f"Wrote            : {out_path} ({out_path.stat().st_size} bytes)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vcd", type=Path, default=DEFAULT_VCD, help="input VCD (default: %(default)s)")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output PNG (default: %(default)s)")
    parser.add_argument("--pre", type=int, default=29, help="cycles before final handshake edge (default: 29)")
    parser.add_argument("--post", type=int, default=31, help="cycles after final handshake edge (default: 31)")
    parser.add_argument("--dpi", type=int, default=150, help="PNG DPI (default: 150)")
    args = parser.parse_args(argv)
    if not args.vcd.is_file():
        parser.error(f"VCD not found: {args.vcd}")
    render(args.vcd, args.out, pre=args.pre, post=args.post, dpi=args.dpi)
    return 0


if __name__ == "__main__":
    sys.exit(main())
