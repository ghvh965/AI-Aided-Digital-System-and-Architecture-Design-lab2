#!/usr/bin/env python3
"""Verified cycle-count model for lab2_2 conv_accel DSE configurations.

Reads nothing destructive; parses results/lab2_2/sim_<cfg>/sim.log and
compares closed-form + cycle-accurate predictions against every [FRAME] line.
Usage: python cycle_model.py [workspace_root]
"""
import math
import os
import re
import sys

# ---------------------------------------------------------------- testbench
# Parameter table copied from lab2/lab2_2/src/conv_accel_tb.sv
CASES = {
    "C01": dict(IN_H=2, IN_W=3, IN_C=1, OUT_C=1, K_H=1, K_W=2, STRIDE=1, PAD=0,
                frames=[(0, 0, 0)]),
    "C02": dict(IN_H=2, IN_W=2, IN_C=8, OUT_C=2, K_H=2, K_W=2, STRIDE=1, PAD=0,
                frames=[(0, 0, 0)]),
    "C03": dict(IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1,
                frames=[(1, 0, 0), (1, 0, 0)]),
    "C04": dict(IN_H=4, IN_W=6, IN_C=3, OUT_C=2, K_H=2, K_W=3, STRIDE=2, PAD=1,
                frames=[(0, 1, 0), (0, 0, 0)]),
    "C05": dict(IN_H=3, IN_W=4, IN_C=2, OUT_C=2, K_H=2, K_W=2, STRIDE=1, PAD=0,
                frames=[(1, 0, 1), (0, 0, 0)]),
    "C06": dict(IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1,
                frames=[(1, 0, 0), (1, 0, 0)]),
    "C07": dict(IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1,
                frames=[(1, 0, 0), (0, 0, 0)]),
    "C08": dict(IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1,
                frames=[(0, 0, 0)]),
    "C09": dict(IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1,
                frames=[(0, 0, 0)]),
    "C10": dict(IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1,
                frames=[(0, 0, 0), (0, 0, 0)]),
}

CONFIGS = {
    "P_OC1":          dict(P_OC=1, P_K=1, OVL=False),
    "P_OC2":          dict(P_OC=2, P_K=1, OVL=False),
    "P_OC3":          dict(P_OC=3, P_K=1, OVL=False),
    "P_OC3_TK2":      dict(P_OC=3, P_K=2, OVL=False),
    "P_OC3_TK3":      dict(P_OC=3, P_K=3, OVL=False),
    "P_OC3_TK5":      dict(P_OC=3, P_K=5, OVL=False),
    "P_OC3_TK9":      dict(P_OC=3, P_K=9, OVL=False),
    "P_OC2_TK2":      dict(P_OC=2, P_K=2, OVL=False),
    "P_OC3_TK2_OVL":  dict(P_OC=3, P_K=2, OVL=True),
}


def dims(p):
    oh = (p["IN_H"] + 2 * p["PAD"] - p["K_H"]) // p["STRIDE"] + 1
    ow = (p["IN_W"] + 2 * p["PAD"] - p["K_W"]) // p["STRIDE"] + 1
    return oh, ow


def formula_cycles(p, cfg, bp=False):
    """Closed-form ideal (out_ready=1) cycle count from RTL FSM semantics."""
    oh, ow = dims(p)
    S = oh * ow
    G = math.ceil(p["OUT_C"] / cfg["P_OC"])
    calc_per_group = p["IN_C"] * math.ceil(p["K_H"] * p["K_W"] / cfg["P_K"])
    if not cfg["OVL"]:
        # One group per (oy,ox,oc_base); CALC then EMIT, no bubble cycles.
        return S * (G * calc_per_group + p["OUT_C"])
    # Double-buffered overlap variant: CALC engine runs continuously while
    # EMIT drains the other bank.  With out_ready=1 and Eg <= Cg:
    ngroups = S * G
    # Only the last group in a spatial position can have fewer active channels;
    # EMIT cost of the final group is active channels of the last oc group.
    last_active = p["OUT_C"] - (G - 1) * cfg["P_OC"]
    if G == 1:
        eg_max = p["OUT_C"]
    else:
        eg_max = cfg["P_OC"]
    cg = calc_per_group
    if cg > eg_max:
        # pipeline fully overlapped: T = NGROUPS * Cg + emit time of last group
        return ngroups * cg + last_active
    # Cg == Eg (C01-like, P_OC >= OUT_C): shortcut misses every other bank;
    # each group costs Cg + Eg cycles (verified by cycle-accurate sim).
    return ngroups * (cg + p["OUT_C"])


# ------------------------------------------------- cycle-accurate simulators
def sim_non_ovl(p, cfg, bp):
    """Exact FSM of configs P_OC* / P_OC*_TK* (IDLE/CALC/EMIT) + TB driver."""
    oh, ow = dims(p)
    P_OC, P_K = cfg["P_OC"], cfg["P_K"]
    ntaps = p["K_H"] * p["K_W"]
    calc_steps = p["IN_C"] * math.ceil(ntaps / P_K)
    groups_per_xy = math.ceil(p["OUT_C"] / P_OC)
    total_groups = oh * ow * groups_per_xy
    # DUT state after start edge (edge 0): CALC, counters 0/group 0
    state = "CALC"
    grp = 0            # group index
    step = 0           # CALC step within group
    emit_p = 0
    # active channels of current group (all groups except maybe last per xy)
    def active(g):
        return min(P_OC, p["OUT_C"] - (g % groups_per_xy) * P_OC)

    cycle = 0          # TB loop index; posedge at end of iteration = edge cycle+1
    received = 0
    first_stall = 3 if bp else 0
    while True:
        # --- TB negedge: drive out_ready according to TB expression
        out_ready = (received < 0) or (
            (first_stall == 0) and ((not bp) or (cycle % 11 >= 3)))
        out_valid = (state == "EMIT")
        # --- TB check at negedge+4
        last_beat = False
        if out_valid and out_ready:
            received += 1
            if received == oh * ow * p["OUT_C"]:
                last_beat = True
        elif out_valid and not out_ready:
            if first_stall > 0:
                first_stall -= 1
        # --- posedge (edge cycle+1): DUT transition
        if last_beat:
            return cycle + 1, received
        if state == "CALC":
            step += 1
            if step == calc_steps:
                step = 0
                state = "EMIT"
                emit_p = 0
        elif state == "EMIT":
            if out_ready:
                if emit_p == active(grp) - 1:
                    emit_p = 0
                    grp += 1
                    if grp == total_groups:
                        return cycle + 1, received
                    state = "CALC"
                else:
                    emit_p += 1
        cycle += 1
        if cycle > 200000:
            raise RuntimeError("timeout")


def sim_ovl(p, cfg, bp):
    """Exact cycle-accurate model of P_OC3_TK2_OVL (double-buffered banks)."""
    oh, ow = dims(p)
    P_OC, P_K = cfg["P_OC"], cfg["P_K"]
    ntaps = p["K_H"] * p["K_W"]
    nb_oc = math.ceil(p["OUT_C"] / P_OC)
    ngroups = oh * ow * nb_oc
    calc_steps = p["IN_C"] * math.ceil(ntaps / P_K)

    # state after start edge (edge 0)
    full = [0, 0]
    calc_active = 1
    calc_bank = 0
    calc_left = ngroups
    emit_busy = 0
    emit_bank = 0
    emit_p = 0
    emit_left = ngroups
    bank_last = [0, 0]
    ic, tbase = 0, 0
    oc_base = 0
    ox = oy = 0
    step = 0

    def active_now():
        a = p["OUT_C"] - oc_base
        return min(a, P_OC)

    cycle = 0
    received = 0
    first_stall = 3 if bp else 0
    while True:
        out_ready = (first_stall == 0) and ((not bp) or (cycle % 11 >= 3))
        out_valid = emit_busy
        last_beat = False
        if out_valid and out_ready:
            received += 1
            if emit_p == bank_last[emit_bank] and emit_left == 1:
                last_beat = True
        elif out_valid and not out_ready:
            if first_stall > 0:
                first_stall -= 1
        if last_beat:
            return cycle + 1, received

        # ---- posedge: compute next state (nonblocking semantics)
        old = dict(full=full[:], calc_active=calc_active, calc_bank=calc_bank,
                   calc_left=calc_left, emit_busy=emit_busy, emit_bank=emit_bank,
                   emit_p=emit_p, emit_left=emit_left, bank_last=bank_last[:],
                   ic=ic, tbase=tbase, oc_base=oc_base, ox=ox, oy=oy)
        nf = old["full"][:]
        n_emit_busy, n_emit_bank, n_emit_p, n_emit_left = (
            old["emit_busy"], old["emit_bank"], old["emit_p"], old["emit_left"])
        n_bank_last = old["bank_last"][:]
        n_calc_active, n_calc_bank, n_calc_left = (
            old["calc_active"], old["calc_bank"], old["calc_left"])
        n_ic, n_tbase, n_oc_base, n_ox, n_oy = (
            old["ic"], old["tbase"], old["oc_base"], old["ox"], old["oy"])
        finished = False

        # EMIT engine
        if old["emit_busy"]:
            if out_ready:
                if old["emit_p"] == old["bank_last"][old["emit_bank"]]:
                    nf[old["emit_bank"]] = 0
                    n_emit_busy = 0
                    n_emit_p = 0
                    n_emit_bank = old["emit_bank"] ^ 1
                    n_emit_left = old["emit_left"] - 1
                    if old["emit_left"] == 1:
                        finished = True
                else:
                    n_emit_p = old["emit_p"] + 1
        else:
            if old["full"][old["emit_bank"]]:
                n_emit_busy = 1
                n_emit_p = 0

        # CALC engine
        if old["calc_active"] and not old["full"][old["calc_bank"]]:
            if old["ic"] == p["IN_C"] - 1:
                if old["tbase"] + P_K >= ntaps:
                    n_ic = 0
                    n_tbase = 0
                    nf[old["calc_bank"]] = 1
                    n_bank_last[old["calc_bank"]] = active_now() - 1
                    n_calc_left = old["calc_left"] - 1
                    if old["calc_left"] == 1:
                        n_calc_active = 0
                    # advance [oy][ox][oc_base]
                    if old["oc_base"] + P_OC >= p["OUT_C"]:
                        n_oc_base = 0
                        if old["ox"] == ow - 1:
                            n_ox = 0
                            if old["oy"] < oh - 1:
                                n_oy = old["oy"] + 1
                        else:
                            n_ox = old["ox"] + 1
                    else:
                        n_oc_base = old["oc_base"] + P_OC
                    # shortcut: no-bubble start of EMIT on next cycle
                    if (not old["emit_busy"]) and (old["calc_bank"] == old["emit_bank"]):
                        n_emit_busy = 1
                        n_emit_p = 0
                    n_calc_bank = old["calc_bank"] ^ 1
                else:
                    n_ic = 0
                    n_tbase = old["tbase"] + P_K
            else:
                n_ic = old["ic"] + 1

        if finished:
            return cycle + 1, received

        full = nf
        calc_active, calc_bank, calc_left = n_calc_active, n_calc_bank, n_calc_left
        emit_busy, emit_bank, emit_p, emit_left = (
            n_emit_busy, n_emit_bank, n_emit_p, n_emit_left)
        bank_last = n_bank_last
        ic, tbase, oc_base, ox, oy = n_ic, n_tbase, n_oc_base, n_ox, n_oy
        cycle += 1
        if cycle > 200000:
            raise RuntimeError("timeout")


def sim_frame(p, cfg, bp):
    if cfg["OVL"]:
        return sim_ovl(p, cfg, bp)
    return sim_non_ovl(p, cfg, bp)


# ---------------------------------------------------------------- log parser
def parse_log(path):
    """Return {(case, frame): cycles or None} plus raw lines."""
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8", errors="replace"):
        m = re.match(r"\[FRAME\] (C\d+) frame (\d+): (\d+) outputs in (\d+) cycles", line)
        if m:
            out[(m.group(1), int(m.group(2)))] = int(m.group(4))
        m = re.match(r"\[FRAME\] (C\d+) frame (\d+): reset during a stall after (\d+)/(\d+) outputs", line)
        if m:
            out[(m.group(1), int(m.group(2)))] = "ABORT(%s/%s)" % (m.group(3), m.group(4))
    return out


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    simdir = os.path.join(root, "results", "lab2_2")
    logs = {}
    for cfg in CONFIGS:
        logs[cfg] = parse_log(os.path.join(simdir, "sim_" + cfg, "sim.log"))

    print("=" * 96)
    print("1) Closed-form predictions vs measured (all cases, all available configs)")
    print("   T_ideal = OUT_H*OUT_W * (ceil(OUT_C/P_OC) * IN_C * ceil(K_H*K_W/P_K) + OUT_C)")
    print("=" * 96)
    all_ok = True
    appendix = {}
    for cfg, cc in CONFIGS.items():
        log = logs[cfg]
        if not log:
            print("\n[%s] no sim.log available yet" % cfg)
            continue
        print("\n[%s] P_OC=%d P_K=%d OVL=%s" % (cfg, cc["P_OC"], cc["P_K"], cc["OVL"]))
        print("  case frame  bp   predicted  simulated  measured  delta")
        for cid, cp in CASES.items():
            for fi, (bp, probe, abort) in enumerate(cp["frames"], start=1):
                if abort:
                    pred = "ABORT"
                    sim = "ABORT"
                    meas = log.get((cid, fi), None)
                    ok = isinstance(meas, str) and meas.startswith("ABORT")
                    all_ok &= ok
                    print("  %-4s %2d    %d    %8s  %9s  %8s  %s" % (
                        cid, fi, bp, pred, sim, meas, "OK" if ok else "MISMATCH"))
                    appendix[(cfg, cid, fi)] = meas
                    continue
                pred = formula_cycles(cp, cc, bp=bool(bp))
                sim, nout = sim_frame(cp, cc, bool(bp))
                meas = log.get((cid, fi), None)
                # The cycle-accurate model (with TB out_ready driver) must equal
                # every measured frame.  The closed-form ideal formula must equal
                # measured for every non-backpressured frame, and also for OVL
                # (whose double buffering absorbs all EMIT stalls).
                ok = (sim == meas)
                if bp == 0 or cc["OVL"]:
                    ok = ok and (pred == meas)
                all_ok &= ok
                tag = "OK" if ok else "MISMATCH"
                if bp and not cc["OVL"]:
                    tag += " (bp: ideal=%d, stalls=%d)" % (pred, sim - pred)
                print("  %-4s %2d    %d    %8d  %9d  %8s  %+d %s" % (
                    cid, fi, bp, pred, sim,
                    str(meas) if meas is not None else "MISSING",
                    (meas - pred) if isinstance(meas, int) else 0, tag))
                appendix[(cfg, cid, fi)] = meas

    print("\n" + "=" * 96)
    print("2) DSE frame table: C09 f1 / C10 f1 / C10 f2 and average")
    print("=" * 96)
    print("  config           C09f1  C10f1  C10f2  avg    pred   delta")
    for cfg, cc in CONFIGS.items():
        log = logs[cfg]
        vals = [log.get(("C09", 1)), log.get(("C10", 1)), log.get(("C10", 2))]
        if not all(isinstance(v, int) for v in vals):
            print("  %-16s pending" % cfg)
            continue
        avg = sum(vals) / 3.0
        pred = formula_cycles(CASES["C09"], cc)
        print("  %-16s %5d  %5d  %5d  %6.1f %5d  %+d" % (
            cfg, vals[0], vals[1], vals[2], avg, pred, avg - pred))

    print("\n" + "=" * 96)
    print("3) Appendix: all logged frame cycles per config")
    print("=" * 96)
    avail = [c for c in CONFIGS if logs[c]]
    hdr = "  case f  " + "".join("%16s" % c for c in avail)
    print(hdr)
    for cid, cp in CASES.items():
        for fi in range(1, len(cp["frames"]) + 1):
            row = "  %-4s %d  " % (cid, fi)
            for cfg in avail:
                v = logs[cfg].get((cid, fi))
                row += "%16s" % (v if v is not None else "-")
            print(row)

    print("\nALL LOGGED FRAMES MATCH MODEL:" , all_ok)


if __name__ == "__main__":
    main()
