#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only CPI / bottleneck analysis for lab2_1 (Alpha-subset 5-stage CPU).

Reads (never writes):
  results/lab2_1/sim_*/summary.json      simulation summaries
  <test_progs>/*.s                       assembly sources (static instruction mix)

Prints:
  1) full 56-case baseline (pipe-fwd) table with static instruction mix
  2) top/bottom CPI cases, straight-line fetch-model verification
  3) correlations between CPI / variant sensitivity and static program features
  4) cross-config comparison tables

Usage:
  python report/notes/cpi_analysis.py
  python report/notes/cpi_analysis.py --progs "C:/Users/DELL/Downloads/lab2/lab2/lab2_1/test_progs"
"""
import argparse
import glob
import json
import math
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DEFAULT_RESULTS = os.path.join(ROOT, "results", "lab2_1")
DEFAULT_PROGS = r"C:\Users\DELL\Downloads\lab2\lab2\lab2_1\test_progs"

COND_BR = {"beq", "bne", "blt", "ble", "bgt", "bge", "blbc", "blbs"}
UNCOND_BR = {"br", "bsr", "jsr", "ret"}
LOADS = {"ldq", "ldl"}
STORES = {"stq", "stl", "stc"}
MULS = {"mulq"}
CALLS = {"call_pal"}
ALU = {
    "addq", "subq", "and", "bic", "bis", "or", "ornot", "xor", "eqv",
    "srl", "sll", "sra", "cmpult", "cmplt", "cmple", "cmpule", "cmpeq",
    "lda", "mov", "nop", "clr", "not", "negq",
}
LEGAL = COND_BR | UNCOND_BR | LOADS | STORES | MULS | CALLS | ALU

MISS_COST = 6          # cycles per 8-byte (2-instr) I-cache line refill, measured
ICACHE_LINES = 32      # 32 x 8 B = 256 B (icache.v: ICACHE_IDX_BITS=5)
FIXED_OVERHEAD = 9     # 5-stage fill/drain + cold start, measured on 00-halt
HALT_STATUS, ILLEGAL_STATUS = 2, 3


# ----------------------------------------------------------------------------
# assembly parsing
# ----------------------------------------------------------------------------
def strip_comment(line):
    out, inq = [], False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            inq = not inq
        if not inq:
            if ch in "#;":
                break
            if line.startswith("//", i):
                break
        out.append(ch)
        i += 1
    return "".join(out)


def expand_rept(lines):
    """Expand simple .rept N ... .endr blocks (used in strcmpw.s / strlenw.s)."""
    out, i = [], 0
    while i < len(lines):
        m = re.match(r"^\s*\.rept\s+(\d+)", lines[i])
        if m:
            n = int(m.group(1))
            body, j = [], i + 1
            while j < len(lines) and not re.match(r"^\s*\.endr", lines[j]):
                body.append(lines[j])
                j += 1
            for _ in range(n):
                out.extend(body)
            i = j + 1
        else:
            out.append(lines[i])
            i += 1
    return out


def parse_asm(path):
    """Return Counter of static mnemonics from a .s file."""
    src = open(path, errors="ignore").read()
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    lines = [strip_comment(l).strip() for l in src.splitlines()]
    lines = expand_rept(lines)
    cnt = Counter()
    unknown = []
    for line in lines:
        if not line:
            continue
        while True:  # strip any number of leading labels
            m = re.match(r"^([A-Za-z_.$][\w.$]*)\s*:\s*(.*)$", line)
            if m:
                line = m.group(2).strip()
            else:
                break
        if not line:
            continue
        if line.startswith("."):          # .set/.text/.data/.quad/.asciz/.align...
            continue
        if re.match(r"^[A-Za-z_]\w*\s*=", line):  # symbol assignment e.g. data = 0x1000
            continue
        m = re.match(r"^([A-Za-z_][\w.]*)\b", line)
        if not m:
            unknown.append(line[:40])
            continue
        op = m.group(1).lower()
        if op not in LEGAL:
            unknown.append(line[:40])
            continue
        cnt[op] += 1
    if unknown:
        print("  [warn] %s: unrecognized lines %s" % (os.path.basename(path), unknown[:3]),
              file=sys.stderr)
    return cnt


def program_mix(progs_dir):
    mix = {}
    for f in sorted(glob.glob(os.path.join(progs_dir, "*.s"))):
        c = parse_asm(f)
        total = sum(c.values())
        cond = sum(c[k] for k in COND_BR)
        uncond = sum(c[k] for k in UNCOND_BR)
        mix[os.path.basename(f)] = {
            "total": total,
            "ldq": sum(c[k] for k in LOADS),
            "stq": sum(c[k] for k in STORES),
            "mulq": sum(c[k] for k in MULS),
            "cond": cond,
            "uncond": uncond,
            "branch": cond + uncond,
            "call": sum(c[k] for k in CALLS),
            "nop": c.get("nop", 0),
            "ops": c,
        }
    return mix


# ----------------------------------------------------------------------------
# summary loading
# ----------------------------------------------------------------------------
def load_configs(results_dir):
    cfgs = {}
    for f in sorted(glob.glob(os.path.join(results_dir, "sim_*", "summary.json"))):
        name = os.path.basename(os.path.dirname(f))[len("sim_"):]
        d = json.load(open(f))
        cfgs[name] = {
            "path": f,
            "mean_cpi": d.get("mean_cpi"),
            "all_pass": d.get("all_cases_passed"),
            "created": d.get("created_utc"),
            "cases": {c["case"]: c for c in d["cases"]},
            "raw": d,
        }
    return cfgs


def norm_case(x):
    return x if x.endswith(".s") else x + ".s"


def rank(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx > 0 and dy > 0 else float("nan")


def spearman(x, y):
    return pearson(rank(x), rank(y))


# ----------------------------------------------------------------------------
# analysis routines
# ----------------------------------------------------------------------------
def verify(cfgs, mix):
    print("== Verification ==")
    base = cfgs["pipe-fwd"]
    cases = base["cases"]
    mean = sum(c["cpi"] for c in cases.values()) / len(cases)
    print("cases=%d all_pass=%s mean_cpi(json)=%.9f recomputed=%.9f diff=%.2e"
          % (len(cases), base["all_pass"], base["mean_cpi"], mean,
             abs(mean - base["mean_cpi"])))
    bad_cpi = [k for k, c in cases.items()
               if abs(c["cpi"] - c["cycles"] / c["instructions"]) > 1e-9]
    bad_instr = [k for k, c in cases.items()
                 if c["instructions"] != round(c["instructions"])]
    print("cpi==cycles/instructions violations: %s ; non-integer instr: %s"
          % (bad_cpi, bad_instr))
    for name, cfg in sorted(cfgs.items()):
        if set(cfg["cases"]) != set(cases):
            print("  case-set mismatch:", name)
        diffs = [k for k in cases if cfg["cases"][k]["instructions"] != cases[k]["instructions"]]
        if diffs:
            print("  instr-count mismatch vs baseline in %s: %d cases" % (name, len(diffs)))
    ill = sorted(k for k, c in cases.items() if c["terminal_status"] == ILLEGAL_STATUS)
    print("illegal-ending cases (%d): %s" % (len(ill), ", ".join(ill)))
    print("status of other cases all HALT:", all(c["terminal_status"] == HALT_STATUS
          for k, c in cases.items() if k not in ill))
    missing_mix = sorted(set(cases) - set(mix))
    print("cases missing .s source:", missing_mix or "none")
    print()


def baseline_table(base, mix):
    rows = sorted(base["cases"].values(), key=lambda c: (-c["cpi"], c["case"]))
    print("== Baseline (pipe-fwd) 56 cases sorted by CPI desc ==")
    print("| # | case | instr | cycles | CPI | static total | ldq | stq | branch(c+u) | mulq |")
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for i, c in enumerate(rows, 1):
        m = mix.get(c["case"], {})
        print("| %d | %s | %d | %d | %.3f | %d | %d | %d | %d+%d | %d |" % (
            i, c["case"], c["instructions"], c["cycles"], c["cpi"],
            m.get("total", 0), m.get("ldq", 0), m.get("stq", 0),
            m.get("cond", 0), m.get("uncond", 0), m.get("mulq", 0)))
    mean = sum(c["cpi"] for c in rows) / len(rows)
    ti = sum(c["instructions"] for c in rows)
    tc = sum(c["cycles"] for c in rows)
    print("| | **mean / total** | %d | %d | **%.6f** | | | | | |" % (ti, tc, mean))
    print()
    print("Top-10 CPI:")
    for c in rows[:10]:
        print("  %-26s I=%-5d cycles=%-5d CPI=%.3f  terminal=%s" % (
            c["case"], c["instructions"], c["cycles"], c["cpi"], c["terminal_status"]))
    print("Lowest-8 CPI:")
    for c in rows[-8:]:
        print("  %-26s I=%-5d cycles=%-5d CPI=%.3f" % (
            c["case"], c["instructions"], c["cycles"], c["cpi"]))
    print()


def fetch_model(base, mix):
    print("== Straight-line fetch model: cycles ?= I + 6*(ceil(I/2)-1) + 9 ==")
    exact, dev = [], []
    for k, c in base["cases"].items():
        I = c["instructions"]
        pred = I + MISS_COST * (math.ceil(I / 2.0) - 1) + FIXED_OVERHEAD
        if pred == c["cycles"]:
            exact.append(k)
        else:
            dev.append((k, c["cycles"] - pred, c["cpi"]))
    print("exact matches (%d): %s" % (len(exact), ", ".join(sorted(exact))))
    print("non-matching (%d), cycles-pred:" % len(dev))
    for k, d, cpi in sorted(dev, key=lambda x: x[1]):
        print("  %-26s d=%+6d  CPI=%.3f" % (k, d, cpi))
    print()


def correlations(cfgs, mix):
    base = cfgs["pipe-fwd"]
    cases = sorted(base["cases"])
    I = [base["cases"][k]["instructions"] for k in cases]
    cpi = [base["cases"][k]["cpi"] for k in cases]
    overhead = [base["cases"][k]["cycles"] - base["cases"][k]["instructions"] for k in cases]
    feats = {
        "log10(static_total)": [math.log10(max(mix[k]["total"], 1)) for k in cases],
        "static_total": [mix[k]["total"] for k in cases],
        "ldq+stq frac": [(mix[k]["ldq"] + mix[k]["stq"]) / max(mix[k]["total"], 1) for k in cases],
        "ldq frac": [mix[k]["ldq"] / max(mix[k]["total"], 1) for k in cases],
        "branch frac": [mix[k]["branch"] / max(mix[k]["total"], 1) for k in cases],
        "mulq frac": [mix[k]["mulq"] / max(mix[k]["total"], 1) for k in cases],
        "dynamic I": I,
    }
    print("== Correlations (Spearman rho) over 56 cases ==")
    print("| feature | rho vs baseline CPI | rho vs baseline overhead cycles |")
    print("|---|---:|---:|")
    for name, v in feats.items():
        print("| %s | %+.3f | %+.3f |" % (name, spearman(v, cpi), spearman(v, overhead)))
    print()
    # sensitivity correlations for available variants
    print("== Variant sensitivity (delta CPI vs baseline) correlations ==")
    print("| variant | target feature | rho | top-driving cases |")
    print("|---|---|---:|---|")
    checks = [
        ("pipe-bid", "branch frac", lambda k: mix[k]["branch"] / max(mix[k]["total"], 1)),
        ("pipe-nohaz", "ldq frac", lambda k: mix[k]["ldq"] / max(mix[k]["total"], 1)),
        ("pipe-nofwd", "ldq+stq frac", lambda k: (mix[k]["ldq"] + mix[k]["stq"]) / max(mix[k]["total"], 1)),
        ("pipe-earlyld", "ldq+stq frac", lambda k: (mix[k]["ldq"] + mix[k]["stq"]) / max(mix[k]["total"], 1)),
        ("iter-mul16", "mulq frac", lambda k: mix[k]["mulq"] / max(mix[k]["total"], 1)),
        ("iter-mul4", "mulq frac", lambda k: mix[k]["mulq"] / max(mix[k]["total"], 1)),
        ("serial", "static_total", lambda k: mix[k]["total"]),
    ]
    for var, fname, ffn in checks:
        if var not in cfgs:
            continue
        d = [cfgs[var]["cases"][k]["cpi"] - base["cases"][k]["cpi"] for k in cases]
        rho = spearman([ffn(k) for k in cases], d)
        ad = sorted(range(len(cases)), key=lambda i: -abs(d[i]))[:5]
        top = ", ".join("%s(%+.2f)" % (cases[i].replace(".s", ""), d[i]) for i in ad)
        print("| %s | %s | %+.3f | %s |" % (var, fname, rho, top))
    print()


def variant_overview(cfgs):
    base = cfgs["pipe-fwd"]["mean_cpi"]
    print("== Config overview ==")
    print("| config | mean CPI | delta | all_pass | created |")
    print("|---|---:|---:|---|---|")
    for name, cfg in sorted(cfgs.items(), key=lambda kv: kv[1]["mean_cpi"]):
        print("| %s | %.6f | %+.6f | %s | %s |" % (
            name, cfg["mean_cpi"], cfg["mean_cpi"] - base, cfg["all_pass"], cfg["created"]))
    print()


def variant_delta_tables(cfgs, topn=5):
    base = cfgs["pipe-fwd"]
    skip = {"pipe-fwd", "pipe-fwd_vcs"}
    for name in sorted(cfgs):
        if name in skip:
            continue
        cfg = cfgs[name]
        rows = []
        for k, c in base["cases"].items():
            v = cfg["cases"][k]
            dc = v["cycles"] - c["cycles"]
            dphi = v["cpi"] - c["cpi"]
            rel = dphi / c["cpi"]
            rows.append((k, c["instructions"], c["cycles"], v["cycles"], dc, c["cpi"], v["cpi"], dphi, rel))
        print("== %s (mean %.6f, delta %+.6f) ==" % (
            name, cfg["mean_cpi"], cfg["mean_cpi"] - base["mean_cpi"]))
        for title, key in (("largest CPI increase", lambda r: -r[7]), ("largest CPI decrease", lambda r: r[7])):
            sel = [r for r in rows if (r[7] > 0 if title.endswith("increase") else r[7] < 0)]
            sel = sorted(sel, key=key)[:topn]
            if not sel:
                continue
            print(" %s:" % title)
            for r in sel:
                print("  %-26s I=%-6d cyc %6d->%6d (%+7d) CPI %.3f->%.3f (%+.3f)" % (
                    r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7]))
        print()


def representative_matrices(cfgs):
    base = cfgs["pipe-fwd"]
    sel = ["05-loop.s", "07-btest1.s", "12-copy.s", "06-mult-lda.s",
           "10-mult-ldq.s", "13-matrix.s", "objsort.s", "bubble_test.s",
           "all_JL.s", "merge_sort.s", "strcpyw.s", "00-mult-add_short.s",
           "03-mult-add.s", "03-mult-stall.s", "03-mult-add-parallel.s",
           "01-noop.s", "04-branch.s"]
    pv = [v for v in ("pipe-earlyld", "pipe-bid", "pipe-nohaz", "pipe-nofwd", "serial") if v in cfgs]
    mv = sorted([n for n in cfgs if n.startswith("iter-mul")], key=lambda n: -int(n.split("mul")[1]))
    for title, cols in (("Pipeline variants: delta CPI vs baseline", pv),
                        ("Iterative multiplier variants: delta CPI vs baseline", mv)):
        print("==" + title + " ==")
        print("| case | base CPI | " + " | ".join(cols) + " |")
        print("|---|---:|" + "---:|" * len(cols))
        for c in sel:
            print("| %s | %.3f | " % (c, base["cases"][c]["cpi"]) +
                  " | ".join("%+.3f" % (cfgs[v]["cases"][c]["cpi"] - base["cases"][c]["cpi"]) for v in cols) + " |")
        print()


def mulq_stall_analysis(cfgs):
    muls = sorted([n for n in cfgs if n.startswith("iter-mul")],
                  key=lambda n: -int(n.split("mul")[1]))
    if not muls:
        return
    print("== Iterative multiplier: delta cycles on representative mulq cases ==")
    rep = ["00-mult-add_short.s", "03-mult-add.s", "03-mult-add-parallel.s",
           "10-mult-ldq-nobranch.s", "06-mult-lda.s", "10-mult-ldq.s",
           "12-copy.s", "03-mult-stall.s", "13-matrix.s", "saxpy.s", "strcpyw.s"]
    print("| case | base cycles | " + " | ".join(muls) + " |")
    print("|---|---:|" + "---:|" * len(muls))
    for c in rep:
        print("| %s | %d | " % (c, cfgs["pipe-fwd"]["cases"][c]["cycles"]) +
              " | ".join("%+d" % (cfgs[m]["cases"][c]["cycles"] - cfgs["pipe-fwd"]["cases"][c]["cycles"])
                         for m in muls) + " |")
    print()
    # per-mulq slope on clean straight-line cases
    print("== Implied extra cycles per mulq on straight-line mulq cases ==")
    for c, nmul in (("00-mult-add_short.s", 6), ("03-mult-add.s", 132),
                    ("03-mult-add-parallel.s", 4900), ("10-mult-ldq-nobranch.s", 40)):
        vals = []
        for m in muls:
            dc = cfgs[m]["cases"][c]["cycles"] - cfgs["pipe-fwd"]["cases"][c]["cycles"]
            vals.append("%s=%.2f" % (m.replace("iter-", ""), dc / nmul))
        print("  %-26s (n_mulq=%4d): %s" % (c, nmul, ", ".join(vals)))
    print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=DEFAULT_RESULTS)
    ap.add_argument("--progs", default=DEFAULT_PROGS)
    ap.add_argument("--no-tables", action="store_true")
    args = ap.parse_args()

    cfgs = load_configs(args.results)
    if "pipe-fwd" not in cfgs:
        sys.exit("pipe-fwd baseline summary not found under %s" % args.results)
    mix = program_mix(args.progs)

    verify(cfgs, mix)
    if not args.no_tables:
        baseline_table(cfgs["pipe-fwd"], mix)
        fetch_model(cfgs["pipe-fwd"], mix)
    correlations(cfgs, mix)
    variant_overview(cfgs)
    representative_matrices(cfgs)
    variant_delta_tables(cfgs)
    mulq_stall_analysis(cfgs)


if __name__ == "__main__":
    main()
