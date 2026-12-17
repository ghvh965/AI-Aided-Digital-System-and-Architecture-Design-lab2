#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wait for the last two synthesis runs, then collect DSE data, rebuild the report PDF and submission zip."""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SSH = ["ssh", "-p", os.environ.get("XLAB_PORT", "11136"), "-o", "BatchMode=yes", os.environ.get("XLAB_TARGET", "xlab-user@xlab-host")]
BAD = (b"post-quantum", b"vulnerable", b"upgraded")


def ssh_out(cmd, timeout=60):
    try:
        return subprocess.run(SSH + [cmd], capture_output=True, timeout=timeout).stdout
    except Exception:
        return b""


def clean(b):
    return b"\n".join(l for l in b.splitlines() if not any(k in l for k in BAD))


def exists(pattern):
    return bool(clean(ssh_out(f"ls -d {pattern} 2>/dev/null | head -1")).decode(errors="replace").strip())


def wait_for(patterns, max_wait=1500):
    t0 = time.time()
    while time.time() - t0 < max_wait:
        all_ok = True
        for pats in patterns:
            ok = any(exists(p) for p in pats)
            if not ok:
                all_ok = False
                break
        if all_ok:
            return True
        time.sleep(15)
    return False


def main():
    ok = wait_for([
        ["~/var_combo/build/dse/runs/pipe-combo_*/summary.json"],
        ["~/var_mulsw2/build/dse/runs/iter-mul2_*/summary.json",
         "~/var_mul2b/build/dse/runs/iter-mul2_*/summary.json"],
    ])
    print("wait done, all_ok =", ok, flush=True)

    print("== collect DSE ==", flush=True)
    subprocess.run([sys.executable, str(ROOT / "report" / "collect_dse.py")])

    # fetch area/timing reports for baseline configs from node main lab tree if missing
    extra = {
        "pipe-fwd": "~/ai-design-2026/lab2/lab2_1/build/dse/runs/pipe-fwd_20261216T122627Z_baf9afdb",
        "pipe-nofwd": "~/ai-design-2026/lab2/lab2_1/build/dse/runs/pipe-nofwd_20261216T124409Z_c8f21f61",
    }
    for cfg, d in extra.items():
        tgt = ROOT / "results" / "lab2_1" / f"dse_{cfg}"
        tgt.mkdir(parents=True, exist_ok=True)
        for f in ("area.rpt", "timing.rpt", "gates.rpt"):
            p = tgt / f
            if p.exists() and p.stat().st_size > 100:
                continue
            b = clean(ssh_out(f"cat {d}/{f} 2>/dev/null", timeout=60))
            if b.strip():
                p.write_bytes(b)
                print("fetched", cfg, f, len(b), flush=True)

    # remove stale teamXX artifacts
    for p in [ROOT / "report" / "Lab2_Report_teamXX.pdf"]:
        if p.exists():
            p.unlink()
            print("removed stale", p.name, flush=True)
    old_sub = ROOT / "submission" / "Lab2_Report_teamXX"
    old_zip = ROOT / "submission" / "Lab2_Report_teamXX.zip"
    if old_sub.is_dir():
        import shutil
        shutil.rmtree(old_sub)
        print("removed stale submission dir", flush=True)
    if old_zip.exists():
        old_zip.unlink()
        print("removed stale zip", flush=True)

    print("== rebuild report ==", flush=True)
    subprocess.run([sys.executable, str(ROOT / "report" / "build_report.py")])

    print("== repackage submission (team12) ==", flush=True)
    subprocess.run([sys.executable, str(ROOT / "report" / "package_submission.py"), "--team", "team12"])

    print("== finalize done ==", flush=True)
    for p in [ROOT / "report" / "Lab2_Report_team12.pdf", ROOT / "submission" / "Lab2_Report_team12.zip"]:
        print(p, p.exists(), p.stat().st_size if p.exists() else 0, flush=True)


if __name__ == "__main__":
    main()
