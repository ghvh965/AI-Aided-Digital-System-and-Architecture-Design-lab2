#!/usr/bin/env python3
"""Golden model + log checker for the hidden/exotic conv_accel verification.

Data formula (identical to tb_hidden.sv gen_val):
    val(idx, seed) = ((idx*37 + seed*11) % 251) - 125
X[i] = val(i, SEED_X), W[i] = val(i, SEED_W).

Golden convolution (README exact signed cross-correlation):
    OUT_H = (IN_H + 2*PAD - K_H)//STRIDE + 1
    OUT_W = (IN_W + 2*PAD - K_W)//STRIDE + 1
    Y[oy][ox][oc] = sum_{ky,kx,ic} X[oy*S+ky-PAD][ox*S+kx-PAD][ic] * W[oc][ky][kx][ic]
with out-of-range X indices treated as 0. Output order [oy][ox][oc], oc fastest.

Usage:
    python golden.py expected <case>
    python golden.py check <case> <logfile>
    python golden.py all <logdir>          # checks <case>.log for every case
"""
import os
import re
import sys

# case -> (IN_H, IN_W, IN_C, OUT_C, K_H, K_W, STRIDE, PAD), seeds, bp
CASES = {
    "a_1x1x1":        dict(params=(1, 1, 1, 1, 1, 1, 1, 0), seed_x=3, seed_w=7, bp=False,
                           desc="degenerate 1x1x1"),
    "b_1d_row":       dict(params=(1, 4, 1, 1, 1, 3, 1, 0), seed_x=3, seed_w=7, bp=False,
                           desc="single-row image, 1D kernel"),
    "c_stride3":      dict(params=(3, 3, 1, 1, 2, 2, 3, 0), seed_x=3, seed_w=7, bp=False,
                           desc="stride 3 > kernel size 2"),
    "d_pad2_outc2":   dict(params=(2, 2, 1, 2, 1, 1, 1, 2), seed_x=3, seed_w=7, bp=False,
                           desc="PAD=2 >= input dims, OUT_C=2"),
    "e_moderate":     dict(params=(4, 4, 2, 2, 3, 3, 1, 1), seed_x=3, seed_w=7, bp=False,
                           desc="moderate PAD=1 stride=1"),
    "f_tall_kernel":  dict(params=(3, 2, 4, 1, 3, 1, 2, 1), seed_x=3, seed_w=7, bp=False,
                           desc="K_H=3 > K_W=1, IN_C=4, non-square, stride 2"),
    "g_outc3":        dict(params=(2, 3, 1, 3, 2, 2, 1, 0), seed_x=3, seed_w=7, bp=False,
                           desc="OUT_C=3 with IN_C=1"),
    "e_moderate_bp":  dict(params=(4, 4, 2, 2, 3, 3, 1, 1), seed_x=3, seed_w=7, bp=True,
                           desc="same as e_moderate with out_ready backpressure (2/5 stall)"),
}

PARAM_NAMES = ("IN_H", "IN_W", "IN_C", "OUT_C", "K_H", "K_W", "STRIDE", "PAD")


def gen_val(idx, seed):
    return ((idx * 37 + seed * 11) % 251) - 125


def out_dims(p):
    inh, inw, inc, outc, kh, kw, stride, pad = p
    out_h = (inh + 2 * pad - kh) // stride + 1
    out_w = (inw + 2 * pad - kw) // stride + 1
    assert inh + 2 * pad >= kh and inw + 2 * pad >= kw, "padded dims smaller than kernel"
    return out_h, out_w


def golden_outputs(p, seed_x, seed_w):
    inh, inw, inc, outc, kh, kw, stride, pad = p
    out_h, out_w = out_dims(p)
    num_x = inh * inw * inc
    num_w = outc * kh * kw * inc
    x = [gen_val(i, seed_x) for i in range(num_x)]
    w = [gen_val(i, seed_w) for i in range(num_w)]
    outs = []
    for oy in range(out_h):
        for ox in range(out_w):
            for oc in range(outc):
                acc = 0
                for ky in range(kh):
                    iy = oy * stride + ky - pad
                    for kx in range(kw):
                        ix = ox * stride + kx - pad
                        if 0 <= iy < inh and 0 <= ix < inw:
                            for ic in range(inc):
                                xv = x[(iy * inw + ix) * inc + ic]
                                wv = w[((oc * kh + ky) * kw + kx) * inc + ic]
                                acc += xv * wv
                outs.append(acc)
    return outs


BEAT_RE = re.compile(r"\[BEAT\]\s+idx=(\d+)\s+val=(-?\d+)\s+hex=([0-9a-fA-F]+)")
CASE_RE = re.compile(
    r"\[CASE\]\s+IN_H=(\d+)\s+IN_W=(\d+)\s+IN_C=(\d+)\s+OUT_C=(\d+)\s+K_H=(\d+)\s+K_W=(\d+)"
    r"\s+STRIDE=(\d+)\s+PAD=(\d+)\s+P_OC=(\d+)\s+OUT_H=(\d+)\s+OUT_W=(\d+)\s+NUM_X=(\d+)"
    r"\s+NUM_W=(\d+)\s+NUM_OUT=(\d+)\s+SEED_X=(\d+)\s+SEED_W=(\d+)\s+BP=(\d+)")
SUMMARY_RE = re.compile(r"\[SUMMARY\].*")
RESULT_RE = re.compile(r"\[RESULT\]\s+(PASS|FAIL)")


def parse_log(path):
    beats = []
    errors = []
    result = None
    summary = None
    case_hdr = None
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for lineno, line in enumerate(f, 1):
            m = BEAT_RE.search(line)
            if m:
                beats.append((int(m.group(1)), int(m.group(2)), int(m.group(3), 16), lineno))
            if "[ERROR]" in line:
                errors.append((lineno, line.rstrip()))
            mc = CASE_RE.search(line)
            if mc:
                case_hdr = mc
            if SUMMARY_RE.search(line):
                summary = (lineno, line.strip())
            mr = RESULT_RE.search(line)
            if mr:
                result = mr.group(1)
    return dict(beats=beats, errors=errors, result=result, summary=summary, case_hdr=case_hdr)


def check_case(name, logpath, verbose=True):
    """Returns (ok, report_lines)."""
    c = CASES[name]
    p = c["params"]
    inh, inw, inc, outc, kh, kw, stride, pad = p
    out_h, out_w = out_dims(p)
    num_out = out_h * out_w * outc
    expected = golden_outputs(p, c["seed_x"], c["seed_w"])
    lines = []
    ok = True

    def emit(s):
        lines.append(s)
        if verbose:
            print(s)

    emit(f"=== case {name} ({c['desc']}) ===")
    emit("params: " + ", ".join(f"{k}={v}" for k, v in zip(PARAM_NAMES, p))
         + f", P_OC=1, OUT_H={out_h}, OUT_W={out_w}, NUM_OUT={num_out}"
         + f", SEED_X={c['seed_x']}, SEED_W={c['seed_w']}, BP={int(c['bp'])}")
    emit(f"expected: {' '.join(str(v) for v in expected)}")

    if not os.path.isfile(logpath):
        emit(f"[FAIL] log not found: {logpath}")
        return False, lines

    parsed = parse_log(logpath)
    beats = parsed["beats"]
    emit(f"log: {logpath}")
    emit(f"got {len(beats)} beats, {len(parsed['errors'])} [ERROR] lines, "
         f"[RESULT]={parsed['result']}, summary={parsed['summary'][1] if parsed['summary'] else None}")

    # Cross-check DUT-reported header params against the requested case.
    if parsed["case_hdr"]:
        g = [int(parsed["case_hdr"].group(i)) for i in range(1, 18)]
        exp_hdr = [inh, inw, inc, outc, kh, kw, stride, pad, 1,
                   out_h, out_w, inh * inw * inc, outc * kh * kw * inc, num_out,
                   c["seed_x"], c["seed_w"], int(c["bp"])]
        got_hdr = g[:17]
        if got_hdr != exp_hdr:
            ok = False
            emit(f"[FAIL] DUT header mismatch: got {got_hdr} expected {exp_hdr}")
    else:
        emit("[FAIL] no [CASE] header found in log")
        ok = False

    # Check sequential beat indices.
    for i, (idx, val, hexv, lineno) in enumerate(beats):
        if idx != i:
            ok = False
            emit(f"[FAIL] beat index out of order at log line {lineno}: expected idx={i}, got idx={idx}")
            break

    # Compare values; report first mismatch with coordinates and log line.
    n = min(len(beats), num_out)
    first_mismatch = None
    for i in range(n):
        idx, val, hexv, lineno = beats[i]
        if val != expected[i] or hexv != (expected[i] & 0xFFFFFFFF):
            first_mismatch = (i, val, hexv, lineno)
            break

    if first_mismatch is not None:
        i, val, hexv, lineno = first_mismatch
        oy = i // (out_w * outc)
        ox = (i // outc) % out_w
        oc = i % outc
        ok = False
        emit(f"[FAIL] first mismatch at beat {i} [oy={oy}][ox={ox}][oc={oc}] "
             f"(log line {lineno}): expected {expected[i]} (0x{expected[i] & 0xFFFFFFFF:08x}), "
             f"got {val} (0x{hexv:08x})")
    elif len(beats) != num_out:
        ok = False
        first_bad = min(len(beats), num_out)
        emit(f"[FAIL] beat count mismatch: expected {num_out} beats, got {len(beats)} "
             f"(first missing/extra beat index {first_bad})")
    else:
        emit(f"values: all {num_out} beats match golden model exactly")

    if parsed["errors"]:
        ok = False
        for lineno, txt in parsed["errors"][:5]:
            emit(f"[FAIL] DUT/protocol error (log line {lineno}): {txt}")

    if parsed["result"] != "PASS":
        ok = False
        emit(f"[FAIL] testbench result is {parsed['result']} (expected PASS)")

    emit(f"[{'PASS' if ok else 'FAIL'}] {name}")
    return ok, lines


def main():
    args = sys.argv[1:]
    if len(args) >= 1 and args[0] == "expected" and len(args) == 2:
        name = args[1]
        c = CASES[name]
        outs = golden_outputs(c["params"], c["seed_x"], c["seed_w"])
        print(" ".join(str(v) for v in outs))
        return 0
    if len(args) == 3 and args[0] == "check":
        ok, _ = check_case(args[1], args[2], verbose=True)
        return 0 if ok else 1
    if len(args) == 2 and args[0] == "all":
        logdir = args[1]
        all_ok = True
        for name in CASES:
            ok, _ = check_case(name, os.path.join(logdir, name + ".log"), verbose=True)
            all_ok = all_ok and ok
        print("ALL HIDDEN CASES PASSED" if all_ok else "SOME HIDDEN CASES FAILED")
        return 0 if all_ok else 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
