#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Collect finished DSE synthesis artifacts from the XLAB node scratch dirs into local results/."""
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SSH = ["ssh", "-p", os.environ.get("XLAB_PORT", "11136"), "-o", "BatchMode=yes", os.environ.get("XLAB_TARGET", "xlab-user@xlab-host")]
BAD = (b"post-quantum", b"vulnerable", b"upgraded")

MAP = [
    ("lab2_1", "iter-mul8", "~/var_mul8/build/dse/runs/iter-mul8_*"),
    ("lab2_1", "iter-mul1", "~/var_mul8/build/dse/runs/iter-mul1_*"),
    ("lab2_1", "serial", "~/var_serial/build/dse/runs/serial_*"),
    ("lab2_1", "pipe-nohaz", "~/var_nohaz/build/dse/runs/pipe-nohaz_*"),
    ("lab2_1", "pipe-alusub", "~/var_alusub/build/dse/runs/pipe-alusub_*"),
    ("lab2_1", "iter-mul16", "~/var_mulmid/build/dse/runs/iter-mul16_*"),
    ("lab2_1", "iter-mul32", "~/var_mulmid/build/dse/runs/iter-mul32_*"),
    ("lab2_1", "pipe-bid", "~/var_bid/build/dse/runs/pipe-bid_*"),
    ("lab2_1", "pipe-earlyld", "~/var_earlyld/build/dse/runs/pipe-earlyld_*"),
    ("lab2_1", "pipe-combo", "~/var_combo/build/dse/runs/pipe-combo_*"),
    ("lab2_1", "iter-mul4", "~/var_mulsw2/build/dse/runs/iter-mul4_*"),
    ("lab2_1", "iter-mul2", "~/var_mulsw2/build/dse/runs/iter-mul2_* ~/var_mul2b/build/dse/runs/iter-mul2_*"),
    ("lab2_2", "P_OC3_TK2", "~/var_tap22/build/dse/runs/P_OC3_TK2_*"),
    ("lab2_2", "P_OC3_TK5", "~/var_tap35/build/dse/runs/P_OC3_TK5_*"),
    ("lab2_2", "P_OC3_TK3", "~/var_tap35/build/dse/runs/P_OC3_TK3_*"),
    ("lab2_2", "P_OC3_TK2_OVL", "~/var_ovl22/build/dse/runs/P_OC3_TK2_OVL_*"),
    ("lab2_2", "P_OC3_TK9", "~/var_tapx/build/dse/runs/P_OC3_TK9_*"),
    ("lab2_2", "P_OC2_TK2", "~/var_tapx/build/dse/runs/P_OC2_TK2_*"),
]
FILES = ["summary.json", "summary.csv", "run_manifest.json", "area.rpt", "timing.rpt"]


def ssh_out(cmd, timeout=90):
    try:
        r = subprocess.run(SSH + [cmd], capture_output=True, timeout=timeout)
        return r.stdout
    except Exception:
        return b""


def clean(b):
    return b"\n".join(l for l in b.splitlines() if not any(k in l for k in BAD))


def main():
    for lab, cfg, pat in MAP:
        out = clean(ssh_out(f"ls -td {pat} 2>/dev/null | head -1")).decode(errors="replace").strip()
        if not out:
            print(f"{cfg}: no run dir yet")
            continue
        d = out
        script = "; ".join([f'echo "@@F:{f}@@" ; cat {d}/{f} 2>/dev/null' for f in FILES])
        blob = clean(ssh_out(script, timeout=120)).decode(errors="replace")
        parts = {}
        cur = None
        for line in blob.splitlines():
            if line.startswith("@@F:") and line.endswith("@@") and len(line) < 40:
                cur = line[4:-2]
                parts[cur] = []
            elif cur is not None:
                parts[cur].append(line)
        tgt = ROOT / "results" / lab / f"dse_{cfg}"
        tgt.mkdir(parents=True, exist_ok=True)
        got = []
        for f in FILES:
            txt = "\n".join(parts.get(f, [])).strip("\n")
            if txt.strip():
                (tgt / f).write_text(txt + "\n", encoding="utf-8")
                got.append(f)
        if "summary.json" in got:
            try:
                s = json.loads((tgt / "summary.json").read_text(encoding="utf-8"))
                print(f"{cfg}: OK area={s.get('cell_area_um2')} slack={s.get('worst_slack_ns')} "
                      f"tmet={s.get('timing_met')} cpi={s.get('mean_cpi')} ({d.split('/')[-1]})")
            except Exception as e:
                print(f"{cfg}: summary parse error {e}")
        else:
            print(f"{cfg}: run dir exists but no summary yet ({d.split('/')[-1]})")


if __name__ == "__main__":
    main()
