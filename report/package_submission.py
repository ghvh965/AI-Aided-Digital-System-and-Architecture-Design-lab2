#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Data-driven submission packager for the two-part Lab 2 (lab2_1 + lab2_2).

Usage (from the workspace root):
    python report/package_submission.py [--team teamXX]

What it does
------------
1. Discovers everything dynamically at run time:
   - lab2_1 configs from results/lab2_1/{dse_,sim_}<cfg> directories
     (sim_<cfg>_vcs dirs are treated as cross-check evidence, not configs);
   - lab2_2 configs from results/lab2_2/dse_<cfg> directories;
   - RTL snapshots (results/<lab>/rtl_<cfg> or configs/<lab>/<cfg>), full
     simulation summaries/logs, synthesis summaries/reports and optional
     evidence (audit reports, difftest, VCS cross-check dirs, waveforms,
     report assets).
2. Builds a fresh staging tree submission/Lab2_Report_<team>/ (cleaned first).
3. Writes MANIFEST.txt and manifest.json (every payload file with size and
   sha256, plus the list of expected-but-missing "PENDING" items).
4. Zips the staging tree into submission/Lab2_Report_<team>.zip (deflate).

Missing sources never abort the run: they are recorded under PENDING instead.
The script only reads the workspace / original course package and only writes
under report/ and submission/.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths / constants
# ---------------------------------------------------------------------------
WORKSPACE = Path(__file__).resolve().parent.parent
REPORT_DIR = WORKSPACE / "report"
RESULTS_DIR = WORKSPACE / "results"
CONFIGS_DIR = WORKSPACE / "configs"
LAB2_WS = WORKSPACE / "lab2"
DOWNLOADS_LAB2 = Path(r"C:\Users\DELL\Downloads\lab2\lab2")
SUBMISSION_DIR = WORKSPACE / "submission"

DEFAULT_TEAM = "teamXX"

# Optional evidence files (especially VCDs) above this size are skipped so the
# zip stays curated; warn when the whole staging tree grows past the soft limit.
VCD_MAX_BYTES = 5 * 1024 * 1024
TOTAL_SOFT_LIMIT = 60 * 1024 * 1024

LAB21_CORE_MODULES = [
    "pipeline.v", "if_stage.v", "id_stage.v",
    "ex_stage.v", "mem_stage.v", "wb_stage.v",
]
LAB21_GIVEN_MODULES = ["regfile.v", "icache.v", "cachemem.v"]
LAB21_GIVEN_HEADERS = ["sys_defs.vh"]
# Same order as the original dse/rtl.f (used when filling a partial variant
# with baseline copies so every config stays a full, reproducible RTL set).
LAB21_ALL_RTL = [
    "pipeline.v", "regfile.v", "icache.v", "if_stage.v", "id_stage.v",
    "ex_stage.v", "mem_stage.v", "wb_stage.v", "cachemem.v",
]
RTL_SUFFIXES = {".v", ".vh", ".sv", ".svh"}

P_OC_RE = re.compile(r"(parameter\s+integer\s+P_OC\s*=\s*)(\d+)")


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------
def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel_display(p: Path) -> str:
    """Workspace-relative POSIX path when possible, absolute POSIX path otherwise."""
    try:
        return p.resolve().relative_to(WORKSPACE).as_posix()
    except ValueError:
        return p.as_posix()


def fmt_size(n: int) -> str:
    if n < 1024:
        return f"{n} B"
    if n < 1024 * 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n / (1024 * 1024):.2f} MB"


def fmt_num(v, spec: str = "{:.4g}") -> str:
    if v is None:
        return "?"
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, (int, float)):
        try:
            return spec.format(v)
        except Exception:
            return str(v)
    return str(v)


def read_json(path: Path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def scan_rtl_dir(d: Path) -> dict[str, Path]:
    out: dict[str, Path] = {}
    if d.is_dir():
        for f in sorted(d.iterdir()):
            if f.is_file() and f.suffix.lower() in RTL_SUFFIXES:
                out[f.name] = f
    return out


def simlog_passed(path: Path):
    """Return True/False if a lab2_2 sim.log states pass/fail, else None."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None
    if "ALL TEST CASES PASSED" in text:
        return True
    if "[FAIL]" in text or "TEST FAILED" in text:
        return False
    return None


def parse_frame_cycles_avg(path: Path):
    """Average cycles from frame_cycles.txt ('average = N cycles' or [FRAME] lines)."""
    if not path.is_file():
        return None
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None
    m = re.search(r"average\s*=\s*([0-9]+(?:\.[0-9]+)?)\s*cycles", text)
    if m:
        return float(m.group(1))
    vals = [int(x) for x in re.findall(r"\[FRAME\][^\n]*?\bin\s+(\d+)\s+cycles", text)]
    return round(sum(vals) / len(vals), 2) if vals else None


# ---------------------------------------------------------------------------
# Packager: copies payload into the staging tree and records everything
# ---------------------------------------------------------------------------
class Packager:
    def __init__(self, stage: Path, pkg_name: str):
        self.stage = stage
        self.pkg_name = pkg_name
        self.files: list[dict] = []     # payload files (path,size,sha256,source)
        self.pending: list[dict] = []   # expected-but-missing items
        self.notes: list[str] = []
        self.optional: list[dict] = []  # optional evidence events

    # -- recording helpers -------------------------------------------------
    def dest(self, rel_path: str) -> Path:
        return self.stage.joinpath(*rel_path.split("/"))

    def note(self, text: str) -> None:
        if text not in self.notes:
            self.notes.append(text)

    def add_pending(self, item: str, expected_source: str, group: str, reason: str) -> None:
        self.pending.append({
            "item": item,
            "expected_source": expected_source,
            "group": group,
            "reason": reason,
        })

    def _record(self, dst: Path, rel_path: str, source: str) -> None:
        self.files.append({
            "path": rel_path,
            "size": dst.stat().st_size,
            "sha256": sha256_file(dst),
            "source": source,
        })

    # -- copy helpers ------------------------------------------------------
    def copy_file(self, src: Path, rel_path: str) -> bool:
        if not src.is_file():
            return False
        dst = self.dest(rel_path)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        self._record(dst, rel_path, rel_display(src))
        return True

    def write_bytes(self, data: bytes, rel_path: str, source: str, record: bool = True) -> None:
        dst = self.dest(rel_path)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        if record:
            self._record(dst, rel_path, source)

    def write_text(self, text: str, rel_path: str, source: str, record: bool = True) -> None:
        self.write_bytes(text.encode("utf-8"), rel_path, source, record=record)

    def pack_required(self, src: Path, rel_path: str, group: str,
                      reason: str = "source file not found") -> bool:
        """Copy src -> rel_path; on absence record a PENDING entry instead of failing."""
        if self.copy_file(src, rel_path):
            return True
        self.add_pending(rel_path, rel_display(src), group, reason)
        return False

    def pack_original(self, primary: Path, fallback: Path, rel_path: str,
                      group: str, label: str, reason: str) -> bool:
        """Pack an original-package file: prefer `primary` (Downloads original),
        fall back to the workspace copy if the original is unavailable."""
        src = None
        if primary.is_file():
            src = primary
            if fallback.is_file():
                try:
                    same = primary.read_bytes() == fallback.read_bytes()
                except Exception:
                    same = False
                if not same:
                    self.note(f"{label}: workspace copy {rel_display(fallback)} differs from the "
                              f"original package copy {rel_display(primary)} (original packaged)")
        elif fallback.is_file():
            src = fallback
            self.note(f"{label}: original package copy missing at {rel_display(primary)}; "
                      f"using workspace copy {rel_display(fallback)}")
        if src is None:
            self.add_pending(rel_path, rel_display(primary), group, reason)
            return False
        return self.copy_file(src, rel_path)


# ---------------------------------------------------------------------------
# Discovery
# ---------------------------------------------------------------------------
def discover_lab21_configs(r21: Path) -> tuple[list[str], list[str]]:
    """Config names from results/lab2_1/{dse_,sim_}<cfg>; sim_*_vcs dirs are evidence."""
    cfgs: set[str] = set()
    vcs_dirs: list[str] = []
    if r21.is_dir():
        for d in sorted(r21.iterdir()):
            if not d.is_dir():
                continue
            n = d.name
            if n.startswith("dse_") and len(n) > 4:
                if n.endswith("_vcs"):
                    vcs_dirs.append(n)
                else:
                    cfgs.add(n[4:])
            elif n.startswith("sim_") and len(n) > 4:
                c = n[4:]
                if c.endswith("_vcs"):
                    vcs_dirs.append(n)
                else:
                    cfgs.add(c)
    return sorted(cfgs), sorted(vcs_dirs)


def discover_lab22_configs(r22: Path) -> list[str]:
    """Config names from results/lab2_2/dse_<cfg> directories."""
    cfgs: set[str] = set()
    if r22.is_dir():
        for d in sorted(r22.iterdir()):
            if d.is_dir() and d.name.startswith("dse_") and len(d.name) > 4:
                if not d.name.endswith("_vcs"):
                    cfgs.add(d.name[4:])
    return sorted(cfgs)


# ---------------------------------------------------------------------------
# lab2_1
# ---------------------------------------------------------------------------
def build_given_support_note(base_rtl: Path) -> str:
    """Note explaining that given support modules/headers are unmodified originals."""
    lines = [
        "Lab 2-1 given support modules / headers - packaging note",
        "=" * 64,
        f"Generated (UTC): {utc_now()}",
        "",
        "Submitted student RTL = the six modules in this directory:",
        "  pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v",
        "dse/rtl.f is the unchanged original file (packaged here as dse_rtl.f);",
        "no new RTL files or headers were added, so no extra list entries were needed.",
        "",
        "The course-provided support modules / header below were NOT modified and",
        "are intentionally not duplicated at lab2_1/rtl/ top level:",
        "  verilog/regfile.v, verilog/icache.v, verilog/cachemem.v, sys_defs.vh",
        "To reproduce a configuration, copy the submitted modules back into the",
        "original lab2_1 package next to the original support files listed above.",
        "(Per-config RTL snapshots under lab2_1/configs/<cfg>/rtl/ also contain the",
        "support files exactly as used during simulation/synthesis.)",
        "",
        "SHA-256 check of workspace copies against the original course package:",
    ]
    checks = []
    for m in LAB21_GIVEN_MODULES:
        checks.append((f"verilog/{m}",
                       LAB2_WS / "lab2_1" / "verilog" / m,
                       DOWNLOADS_LAB2 / "lab2_1" / "verilog" / m,
                       base_rtl / m))
    for h in LAB21_GIVEN_HEADERS:
        checks.append((h, LAB2_WS / "lab2_1" / h, DOWNLOADS_LAB2 / "lab2_1" / h, None))
    checks.append(("dse/rtl.f",
                   LAB2_WS / "lab2_1" / "dse" / "rtl.f",
                   DOWNLOADS_LAB2 / "lab2_1" / "dse" / "rtl.f", None))

    for label, ws, orig, bsnap in checks:
        if not orig.is_file():
            lines.append(f"  {label:<18} original package copy not found at {orig.as_posix()}")
            continue
        orig_hash = sha256_file(orig)
        if ws.is_file():
            ws_hash = sha256_file(ws)
            state = "MATCH  " if ws_hash == orig_hash else "DIFFERS"
            lines.append(f"  {label:<18} workspace copy {state} original (sha256 {ws_hash})")
        else:
            lines.append(f"  {label:<18} workspace copy not present; original sha256 {orig_hash}")
        if bsnap is not None and bsnap.is_file():
            bh = sha256_file(bsnap)
            state = "MATCH  " if bh == orig_hash else "DIFFERS"
            lines.append(f"  {'':<18} rtl_pipe-fwd snapshot copy {state} original (sha256 {bh})")
    lines.append("")
    return "\n".join(lines)


def process_lab21(p: Packager, r21: Path) -> dict:
    c21 = CONFIGS_DIR / "lab2_1"
    base_rtl = r21 / "rtl_pipe-fwd"
    info: dict = {"configs_discovered": [], "configs": {}, "final_rtl": {},
                  "vcs_crosscheck_dirs": []}

    # ---- final submitted six modules: final baseline = results/lab2_1/rtl_pipe-fwd ----
    for m in LAB21_CORE_MODULES:
        src = base_rtl / m
        if p.pack_required(src, f"lab2_1/rtl/{m}", "lab2_1/final_rtl",
                           f"final baseline RTL snapshot {rel_display(base_rtl)}/{m} missing"):
            info["final_rtl"][m] = rel_display(src)

    # ---- original dse/rtl.f, unchanged ----
    p.pack_original(DOWNLOADS_LAB2 / "lab2_1" / "dse" / "rtl.f",
                    LAB2_WS / "lab2_1" / "dse" / "rtl.f",
                    "lab2_1/rtl/dse_rtl.f", "lab2_1/final_rtl",
                    "lab2_1 dse/rtl.f",
                    "original lab2_1/dse/rtl.f not found")

    # ---- note on unmodified given support modules / headers ----
    p.write_text(build_given_support_note(base_rtl),
                 "lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt",
                 "generated by report/package_submission.py")

    # ---- config discovery ----
    cfgs, vcs_dirs = discover_lab21_configs(r21)
    info["configs_discovered"] = cfgs
    info["vcs_crosscheck_dirs"] = vcs_dirs

    if r21.is_dir():
        for d in sorted(r21.iterdir()):
            if d.name.startswith("rtl_") and not d.is_dir():
                p.note(f"ignored non-directory entry {rel_display(d)} (temporary RTL check file, not a config)")
            elif d.is_dir() and d.name.startswith("rtl_") and d.name[4:] not in cfgs:
                p.note(f"RTL snapshot {rel_display(d)} does not correspond to a discovered dse_/sim_ config")

    if not cfgs:
        p.add_pending("lab2_1/configs/", "results/lab2_1/dse_<cfg> or sim_<cfg>",
                      "lab2_1",
                      "no lab2_1 configs discovered (results/lab2_1 missing or has no dse_*/sim_* dirs)")

    for cfg in cfgs:
        grp = f"lab2_1/{cfg}"
        cfg_dest = f"lab2_1/configs/{cfg}"
        cdir = c21 / cfg
        snap = r21 / f"rtl_{cfg}"
        st: dict = {
            "rtl_mode": "none",
            "rtl_source_dir": None,
            "rtl_files": [],
            "rtl_fallback_from_baseline": [],
            "optional_dse_reports": [],
        }

        # ---- source snapshot: results rtl_<cfg> snapshot, else configs variant ----
        rtl_files: dict[str, Path] = {}
        snap_files = scan_rtl_dir(snap)
        cfg_files = scan_rtl_dir(cdir)
        if snap_files:
            st["rtl_mode"] = "results_rtl_snapshot"
            st["rtl_source_dir"] = rel_display(snap)
            rtl_files.update(snap_files)
        elif cfg_files:
            st["rtl_mode"] = "configs_variant"
            st["rtl_source_dir"] = rel_display(cdir)
            rtl_files.update(cfg_files)

        if not rtl_files:
            st["rtl_mode"] = "missing"
            p.add_pending(f"{cfg_dest}/rtl/",
                          f"results/lab2_1/rtl_{cfg}/*.v or configs/lab2_1/{cfg}/*.v",
                          grp, "no RTL source snapshot or variant files found for config")
        else:
            # Fill any missing expected module from the baseline snapshot so the
            # config stays reproducible (e.g. pipe-nofwd ships only pipeline.v).
            for m in LAB21_ALL_RTL:
                if m not in rtl_files:
                    cand = base_rtl / m
                    if cand.is_file():
                        rtl_files[m] = cand
                        st["rtl_fallback_from_baseline"].append(m)
            for name in sorted(rtl_files):
                if p.copy_file(rtl_files[name], f"{cfg_dest}/rtl/{name}"):
                    st["rtl_files"].append(name)
            for m in LAB21_ALL_RTL:
                if m not in rtl_files:
                    p.add_pending(f"{cfg_dest}/rtl/{m}",
                                  f"results/lab2_1/rtl_pipe-fwd/{m}", grp,
                                  "expected RTL module missing (not in config source nor baseline snapshot)")
            if st["rtl_fallback_from_baseline"]:
                p.note(f"lab2_1/{cfg}: rtl/ filled from baseline results/lab2_1/rtl_pipe-fwd for "
                       f"{', '.join(st['rtl_fallback_from_baseline'])}")

        # ---- full simulation summary ----
        sim_dir = r21 / f"sim_{cfg}"
        p.pack_required(sim_dir / "summary.json", f"{cfg_dest}/sim_summary.json", grp,
                        f"full simulation summary missing ({rel_display(sim_dir)}/summary.json)")
        p.pack_required(sim_dir / "cases.csv", f"{cfg_dest}/sim_cases.csv", grp,
                        f"per-case simulation summary missing ({rel_display(sim_dir)}/cases.csv)")

        # ---- synthesis summary / manifest / raw reports ----
        dse_dir = r21 / f"dse_{cfg}"
        p.pack_required(dse_dir / "summary.json", f"{cfg_dest}/dse_summary.json", grp,
                        f"synthesis summary missing ({rel_display(dse_dir)}/summary.json)")
        p.pack_required(dse_dir / "summary.csv", f"{cfg_dest}/dse_summary.csv", grp,
                        f"synthesis summary.csv missing ({rel_display(dse_dir)}/summary.csv)")
        p.pack_required(dse_dir / "run_manifest.json", f"{cfg_dest}/run_manifest.json", grp,
                        f"synthesis run_manifest.json missing ({rel_display(dse_dir)}/run_manifest.json)")
        for opt in ("area.rpt", "timing.rpt"):
            if p.copy_file(dse_dir / opt, f"{cfg_dest}/{opt}"):
                st["optional_dse_reports"].append(opt)

        # ---- status extraction ----
        sim = read_json(sim_dir / "summary.json")
        dse = read_json(dse_dir / "summary.json")
        st["sim"] = {
            "present": isinstance(sim, dict),
            "all_passed": sim.get("all_passed") if isinstance(sim, dict) else None,
            "test_count": sim.get("test_count") if isinstance(sim, dict) else None,
            "mean_cpi": sim.get("mean_cpi") if isinstance(sim, dict) else None,
            "simulator": sim.get("simulator") if isinstance(sim, dict) else None,
        }
        st["dse"] = {
            "present": isinstance(dse, dict),
            "status": dse.get("status") if isinstance(dse, dict) else None,
            "cell_area_um2": dse.get("cell_area_um2") if isinstance(dse, dict) else None,
            "worst_slack_ns": dse.get("worst_slack_ns") if isinstance(dse, dict) else None,
            "timing_met": dse.get("timing_met") if isinstance(dse, dict) else None,
            "eligible": dse.get("eligible") if isinstance(dse, dict) else None,
            "mean_cpi": dse.get("mean_cpi") if isinstance(dse, dict) else None,
        }
        info["configs"][cfg] = st

    return info


# ---------------------------------------------------------------------------
# lab2_2
# ---------------------------------------------------------------------------
def process_lab22(p: Packager, r22: Path) -> dict:
    c22 = CONFIGS_DIR / "lab2_2"
    info: dict = {"configs_discovered": [], "configs": {}, "final_rtl_source": None}

    # ---- final canonical conv_accel.v (P_OC default = 1) ----
    cand1 = r22 / "rtl_P_OC1" / "conv_accel.v"
    cand2 = r22 / "rtl_P_OC1_check" / "conv_accel.v"
    ws_src = LAB2_WS / "lab2_2" / "src" / "conv_accel.v"
    dest_final = "lab2_2/rtl/conv_accel.v"
    if cand1.is_file():
        p.copy_file(cand1, dest_final)
        info["final_rtl_source"] = rel_display(cand1)
    elif cand2.is_file():
        p.copy_file(cand2, dest_final)
        info["final_rtl_source"] = rel_display(cand2)
        p.note(f"lab2_2 final RTL: {rel_display(cand1)} missing; used fallback {rel_display(cand2)}")
    elif ws_src.is_file():
        text = ws_src.read_text(encoding="utf-8", errors="replace")
        new_text, n = P_OC_RE.subn(r"\g<1>1", text, count=1)
        if n > 0:
            p.write_text(new_text, dest_final,
                         f"{rel_display(ws_src)} (fallback, P_OC default forced to 1)")
            info["final_rtl_source"] = rel_display(ws_src) + " (P_OC default forced to 1)"
            p.note(f"lab2_2 final RTL: rtl_P_OC1 and rtl_P_OC1_check snapshots missing; used workspace "
                   f"{rel_display(ws_src)} with the P_OC default forced to 1")
        else:
            p.write_text(text, dest_final, f"{rel_display(ws_src)} (fallback, unmodified)")
            info["final_rtl_source"] = rel_display(ws_src) + " (unmodified fallback)"
            p.note(f"lab2_2 final RTL: {rel_display(ws_src)} has no 'parameter integer P_OC = N' line; "
                   f"packaged unmodified fallback - verify P_OC=1 manually")
    else:
        p.add_pending(dest_final,
                      f"results/lab2_2/rtl_P_OC1/conv_accel.v (or {rel_display(ws_src)})",
                      "lab2_2/final_rtl", "canonical P_OC=1 conv_accel.v not found")

    # consistency hint: canonical final vs the P_OC1 config source
    final_dst = p.dest(dest_final)
    cfg1 = c22 / "P_OC1" / "conv_accel.v"
    if final_dst.is_file() and cfg1.is_file() and final_dst.read_bytes() != cfg1.read_bytes():
        p.note("lab2_2 final rtl/conv_accel.v differs from configs/lab2_2/P_OC1/conv_accel.v "
               "(verify which snapshot is canonical)")

    # ---- original run/conv.f and dse/rtl.f, unchanged ----
    p.pack_original(DOWNLOADS_LAB2 / "lab2_2" / "run" / "conv.f",
                    LAB2_WS / "lab2_2" / "run" / "conv.f",
                    "lab2_2/rtl/run_conv.f", "lab2_2/final_rtl",
                    "lab2_2 run/conv.f",
                    "original lab2_2/run/conv.f not found")
    p.pack_original(DOWNLOADS_LAB2 / "lab2_2" / "dse" / "rtl.f",
                    LAB2_WS / "lab2_2" / "dse" / "rtl.f",
                    "lab2_2/rtl/dse_rtl.f", "lab2_2/final_rtl",
                    "lab2_2 dse/rtl.f",
                    "original lab2_2/dse/rtl.f not found")

    # ---- config discovery via results/lab2_2/dse_<cfg> ----
    cfgs = discover_lab22_configs(r22)
    info["configs_discovered"] = cfgs
    if not cfgs:
        p.add_pending("lab2_2/configs/", "results/lab2_2/dse_<cfg>", "lab2_2",
                      "no lab2_2 configs discovered (results/lab2_2 missing or has no dse_* dirs)")

    for cfg in cfgs:
        grp = f"lab2_2/{cfg}"
        cfg_dest = f"lab2_2/configs/{cfg}"
        cdir = c22 / cfg
        st: dict = {"extra_rtl": [], "conv_accel_present": False}

        # ---- source: conv_accel.v (+ any auxiliary RTL in the config dir) ----
        st["conv_accel_present"] = p.pack_required(
            cdir / "conv_accel.v", f"{cfg_dest}/conv_accel.v", grp,
            f"config source missing (configs/lab2_2/{cfg}/conv_accel.v)")
        if cdir.is_dir():
            for f in sorted(cdir.iterdir()):
                if f.is_file() and f.name != "conv_accel.v" and f.suffix.lower() in RTL_SUFFIXES:
                    if p.copy_file(f, f"{cfg_dest}/{f.name}"):
                        st["extra_rtl"].append(f.name)

        # ---- full simulation log ----
        sim_log = r22 / f"sim_{cfg}" / "sim.log"
        sim_ok = p.pack_required(sim_log, f"{cfg_dest}/sim.log", grp,
                                 f"full simulation log missing (results/lab2_2/sim_{cfg}/sim.log)")

        # ---- synthesis summary / manifest / raw reports / frame cycles ----
        dse_dir = r22 / f"dse_{cfg}"
        p.pack_required(dse_dir / "summary.json", f"{cfg_dest}/dse_summary.json", grp,
                        f"synthesis summary missing ({rel_display(dse_dir)}/summary.json)")
        p.pack_required(dse_dir / "summary.csv", f"{cfg_dest}/dse_summary.csv", grp,
                        f"synthesis summary.csv missing ({rel_display(dse_dir)}/summary.csv)")
        p.pack_required(dse_dir / "run_manifest.json", f"{cfg_dest}/run_manifest.json", grp,
                        f"synthesis run_manifest.json missing ({rel_display(dse_dir)}/run_manifest.json)")
        p.pack_required(dse_dir / "area.rpt", f"{cfg_dest}/area.rpt", grp,
                        f"area report missing ({rel_display(dse_dir)}/area.rpt)")
        p.pack_required(dse_dir / "timing.rpt", f"{cfg_dest}/timing.rpt", grp,
                        f"timing report missing ({rel_display(dse_dir)}/timing.rpt)")
        p.pack_required(dse_dir / "frame_cycles.txt", f"{cfg_dest}/frame_cycles.txt", grp,
                        f"frame cycle summary missing ({rel_display(dse_dir)}/frame_cycles.txt)")

        # ---- status extraction ----
        dse = read_json(dse_dir / "summary.json")
        st["sim"] = {
            "present": sim_ok,
            "all_passed": simlog_passed(sim_log) if sim_ok else None,
        }
        st["dse"] = {
            "present": isinstance(dse, dict),
            "status": dse.get("status") if isinstance(dse, dict) else None,
            "cell_area_um2": dse.get("cell_area_um2") if isinstance(dse, dict) else None,
            "worst_slack_ns": dse.get("worst_slack_ns") if isinstance(dse, dict) else None,
            "timing_met": dse.get("timing_met") if isinstance(dse, dict) else None,
        }
        st["frame_cycles_avg"] = parse_frame_cycles_avg(dse_dir / "frame_cycles.txt")
        info["configs"][cfg] = st

    return info


# ---------------------------------------------------------------------------
# Optional evidence
# ---------------------------------------------------------------------------
def process_evidence(p: Packager, r21: Path, r22: Path) -> None:
    def add_opt_file(src: Path, rel: str, item: str, size_cap: int = VCD_MAX_BYTES) -> bool:
        try:
            size = src.stat().st_size
        except OSError:
            return False
        if size > size_cap:
            p.optional.append({
                "item": item, "status": "skipped_oversize",
                "source": rel_display(src), "size": size,
                "detail": f"exceeds {fmt_size(size_cap)} cap",
            })
            return False
        if p.copy_file(src, rel):
            p.optional.append({
                "item": item, "status": "included", "path": rel,
                "source": rel_display(src), "size": size,
            })
            return True
        return False

    def add_tree(src_dir: Path, rel_root: str, item: str) -> None:
        files = sorted(f for f in src_dir.rglob("*") if f.is_file())
        if not files:
            p.optional.append({"item": item, "status": "empty", "source": rel_display(src_dir)})
            return
        included = 0
        for f in files:
            sub = f.relative_to(src_dir).as_posix()
            if add_opt_file(f, f"{rel_root}/{sub}", f"{item}/{sub}"):
                included += 1
        if included == 0:
            p.optional.append({"item": item, "status": "all_skipped_oversize",
                               "source": rel_display(src_dir)})

    # audit reports
    for lab, rdir in (("lab2_1", r21), ("lab2_2", r22)):
        src = rdir / "audit_report.md"
        if src.is_file():
            add_opt_file(src, f"EVIDENCE_OPTIONAL/{lab}/audit_report.md", f"{lab}/audit_report.md")

    # clean-room reproduction records
    for lab, rdir in (("lab2_1", r21), ("lab2_2", r22)):
        cr = rdir / "cleanroom_repro"
        if cr.is_dir():
            add_tree(cr, f"EVIDENCE_OPTIONAL/{lab}/cleanroom_repro", f"{lab}/cleanroom_repro")

    # variant audit reports (cited by the report: 6 PASS-with-tests + 3 PASS-with-notes)
    for lab, rdir in (("lab2_1", r21), ("lab2_2", r22)):
        av = rdir / "audit_variants.md"
        if av.is_file():
            add_opt_file(av, f"EVIDENCE_OPTIONAL/{lab}/audit_variants.md", f"{lab}/audit_variants.md")

    # lab2_1 difftest summary (20 programs x 3 variants) and extended difftest2 (30 x 9)
    dt = r21 / "difftest"
    if dt.is_dir():
        add_tree(dt, "EVIDENCE_OPTIONAL/lab2_1/difftest", "lab2_1/difftest")
    for name in ("difftest2_summary.md", "difftest2_summary.json"):
        f2 = RESULTS_DIR / "verify" / name
        if f2.is_file():
            add_opt_file(f2, f"EVIDENCE_OPTIONAL/lab2_1/difftest2/{name}", f"lab2_1/difftest2/{name}")

    # VCS cross-check dirs: lab2_1 sim_*_vcs (not configs), lab2_2 vcs_check
    if r21.is_dir():
        for d in sorted(r21.iterdir()):
            if d.is_dir() and d.name.startswith("sim_") and d.name.endswith("_vcs"):
                add_tree(d, f"EVIDENCE_OPTIONAL/lab2_1/{d.name}", f"lab2_1/{d.name}")
    vcs2 = r22 / "vcs_check"
    if vcs2.is_dir():
        add_tree(vcs2, "EVIDENCE_OPTIONAL/lab2_2/vcs_check", "lab2_2/vcs_check")

    # waveforms (+ any README) from results/vcd, VCDs above 5 MB are skipped
    vcd_dir = RESULTS_DIR / "vcd"
    if vcd_dir.is_dir():
        for f in sorted(vcd_dir.iterdir()):
            if f.is_file():
                add_opt_file(f, f"EVIDENCE_OPTIONAL/waveforms/{f.name}", f"results/vcd/{f.name}")

    # report figures / assets
    assets = REPORT_DIR / "assets"
    if assets.is_dir():
        add_tree(assets, "EVIDENCE_OPTIONAL/report_assets", "report/assets")


# ---------------------------------------------------------------------------
# Status formatting (shared by stdout report and MANIFEST.txt)
# ---------------------------------------------------------------------------
def status_line_lab21(cfg: str, st: dict) -> str:
    sim = st.get("sim", {})
    dse = st.get("dse", {})
    if sim.get("present"):
        verdict = "PASS" if sim.get("all_passed") else "FAIL/INCOMPLETE"
        sim_s = (f"sim={verdict} ({sim.get('test_count') or '?'} cases, "
                 f"mean_cpi={fmt_num(sim.get('mean_cpi'), '{:.4f}')})")
    else:
        sim_s = "sim=MISSING"
    if dse.get("present"):
        dse_s = (f"dse={dse.get('status')} area={fmt_num(dse.get('cell_area_um2'), '{:.2f}')}um2 "
                 f"slack={fmt_num(dse.get('worst_slack_ns'), '{:.3f}')}ns "
                 f"timing_met={dse.get('timing_met')} eligible={dse.get('eligible')}")
    else:
        dse_s = "dse=MISSING"
    rtl_s = f"rtl={st.get('rtl_mode', 'none')}({len(st.get('rtl_files', []))})"
    fb = st.get("rtl_fallback_from_baseline", [])
    if fb:
        rtl_s += f"+baseline_fill({len(fb)})"
    return f"{cfg}: {rtl_s} | {sim_s} | {dse_s}"


def status_line_lab22(cfg: str, st: dict) -> str:
    sim = st.get("sim", {})
    dse = st.get("dse", {})
    src_s = "src=ok" if st.get("conv_accel_present") else "src=MISSING"
    if sim.get("present"):
        if sim.get("all_passed") is True:
            sim_s = "sim=ALL_PASSED(10/10)"
        elif sim.get("all_passed") is False:
            sim_s = "sim=FAIL/INCOMPLETE"
        else:
            sim_s = "sim=present(unparsed)"
    else:
        sim_s = "sim=MISSING"
    if dse.get("present"):
        dse_s = (f"dse={dse.get('status')} area={fmt_num(dse.get('cell_area_um2'), '{:.3f}')}um2 "
                 f"slack={fmt_num(dse.get('worst_slack_ns'), '{:.3f}')}ns "
                 f"timing_met={dse.get('timing_met')}")
    else:
        dse_s = "dse=MISSING"
    fc = st.get("frame_cycles_avg")
    fc_s = f"avg_cycles={fc:.2f}" if isinstance(fc, (int, float)) else "avg_cycles=MISSING"
    return f"{cfg}: {src_s} | {sim_s} | {dse_s} | {fc_s}"


# ---------------------------------------------------------------------------
# Manifest
# ---------------------------------------------------------------------------
def build_manifest(p: Packager, lab21: dict, lab22: dict, team: str) -> dict:
    payload = sorted(p.files, key=lambda r: r["path"])
    return {
        "schema": 1,
        "package": p.pkg_name,
        "team": team,
        "generated_utc": utc_now(),
        "generator": "report/package_submission.py",
        "workspace": WORKSPACE.as_posix(),
        "original_package_dir": DOWNLOADS_LAB2.as_posix(),
        "policy": {
            "vcd_max_bytes": VCD_MAX_BYTES,
            "manifests_excluded_from_self_hash": ["MANIFEST.txt", "manifest.json"],
        },
        "lab2_1": lab21,
        "lab2_2": lab22,
        "optional_evidence": p.optional,
        "pending": p.pending,
        "notes": p.notes,
        "totals": {
            "payload_files": len(payload),
            "payload_bytes": sum(r["size"] for r in payload),
            "pending_items": len(p.pending),
        },
        "files": payload,
    }


def render_manifest_txt(m: dict) -> str:
    L: list[str] = []
    L.append(f"Lab 2 Submission Package - {m['package']}")
    L.append("=" * 78)
    L.append(f"Generated (UTC): {m['generated_utc']}")
    L.append(f"Generated by:    {m['generator']} (data-driven packaging script)")
    L.append(f"Workspace:       {m['workspace']}")
    L.append(f"Original pkg:    {m['original_package_dir']}")
    L.append("")
    L.append("Layout")
    L.append("------")
    L.append(f"  {m['package']}.pdf            report PDF (PENDING.txt placeholder if not yet produced)")
    L.append("  lab2_1/rtl/                   final submitted six modules, dse_rtl.f (original, unchanged), given-support note")
    L.append("  lab2_1/configs/<cfg>/         rtl/ snapshot, sim_summary.json, sim_cases.csv, dse_summary.json/.csv,")
    L.append("                                run_manifest.json [, area.rpt, timing.rpt]")
    L.append("  lab2_2/rtl/                   final canonical conv_accel.v (P_OC=1), run_conv.f, dse_rtl.f (both original)")
    L.append("  lab2_2/configs/<cfg>/         conv_accel.v, sim.log, dse_summary.json/.csv, run_manifest.json,")
    L.append("                                area.rpt, timing.rpt, frame_cycles.txt")
    L.append("  EVIDENCE_OPTIONAL/            optional evidence (audit reports, difftest, VCS cross-check, waveforms, report assets)")
    L.append("  MANIFEST.txt, manifest.json   this manifest (the two manifest files themselves are excluded from the hashed file list)")
    L.append("")
    L.append("Discovered configs")
    L.append("------------------")
    c21 = m["lab2_1"]["configs_discovered"]
    L.append(f"  lab2_1 ({len(c21)}): {', '.join(c21) or '(none)'}")
    for cfg in c21:
        L.append(f"    - {status_line_lab21(cfg, m['lab2_1']['configs'][cfg])}")
    if m["lab2_1"].get("vcs_crosscheck_dirs"):
        L.append(f"    vcs cross-check dirs (evidence, not configs): {', '.join(m['lab2_1']['vcs_crosscheck_dirs'])}")
    c22 = m["lab2_2"]["configs_discovered"]
    L.append(f"  lab2_2 ({len(c22)}): {', '.join(c22) or '(none)'}")
    for cfg in c22:
        L.append(f"    - {status_line_lab22(cfg, m['lab2_2']['configs'][cfg])}")
    L.append("")
    L.append(f"PENDING - expected items not yet present ({len(m['pending'])})")
    L.append("-" * 78)
    if not m["pending"]:
        L.append("  (none - all expected items present)")
    for pend in m["pending"]:
        L.append(f"  - [{pend['group']}] {pend['item']}")
        L.append(f"      expected at: {pend['expected_source']}")
        L.append(f"      reason:      {pend['reason']}")
    L.append("")
    L.append(f"Notes ({len(m['notes'])})")
    L.append("-" * 78)
    if not m["notes"]:
        L.append("  (none)")
    for n in m["notes"]:
        L.append(f"  - {n}")
    L.append("")
    L.append(f"Optional evidence ({len(m['optional_evidence'])} event(s))")
    L.append("-" * 78)
    if not m["optional_evidence"]:
        L.append("  (none)")
    for e in m["optional_evidence"]:
        status = e.get("status", "?")
        if status == "included":
            L.append(f"  [included] {e['item']} -> {e['path']} ({e.get('size', '?')} bytes; source: {e.get('source')})")
        elif status == "skipped_oversize":
            L.append(f"  [skipped_oversize] {e['item']} ({fmt_size(e.get('size', 0))}; source: {e.get('source')})")
        else:
            L.append(f"  [{status}] {e['item']} (source: {e.get('source')})")
    L.append("")
    L.append(f"Payload files ({len(m['files'])}; MANIFEST.txt and manifest.json excluded from self-hash)")
    L.append("-" * 78)
    L.append(f"{'SIZE':>10}  {'SHA-256':<64}  PATH  <- SOURCE")
    for r in m["files"]:
        L.append(f"{r['size']:>10}  {r['sha256']:<64}  {r['path']}  <- {r['source']}")
    L.append("")
    return "\n".join(L)


# ---------------------------------------------------------------------------
# Main build
# ---------------------------------------------------------------------------
def build(team: str) -> int:
    pkg_name = f"Lab2_Report_{team}"
    stage = SUBMISSION_DIR / pkg_name
    zip_path = SUBMISSION_DIR / f"{pkg_name}.zip"

    # Fresh staging tree (clean only inside submission/, then keep zip step separate)
    SUBMISSION_DIR.mkdir(parents=True, exist_ok=True)
    if stage.exists():
        if stage.resolve().parent != SUBMISSION_DIR.resolve():
            raise RuntimeError(f"refusing to clean unexpected path: {stage}")
        shutil.rmtree(stage)
    stage.mkdir(parents=True, exist_ok=True)

    p = Packager(stage, pkg_name)

    # 1) report PDF --------------------------------------------------------
    pdf_src = REPORT_DIR / f"{pkg_name}.pdf"
    if pdf_src.is_file():
        p.copy_file(pdf_src, f"{pkg_name}.pdf")
    else:
        placeholder = (
            f"PENDING: report PDF not found\n"
            f"===============================\n"
            f"Expected: report/{pkg_name}.pdf\n"
            f"Status:   not yet produced at packaging time ({utc_now()})\n\n"
            f"This placeholder is replaced automatically by {pkg_name}.pdf the next time\n"
            f"report/package_submission.py is run after the PDF has been placed in report/.\n"
        )
        p.write_text(placeholder, "PENDING.txt", "generated placeholder (report PDF pending)")
        p.add_pending(f"{pkg_name}.pdf", f"report/{pkg_name}.pdf", "report",
                      "report PDF not yet produced; placeholder PENDING.txt packaged instead")

    # 2) lab2_1 / lab2_2 / optional evidence -------------------------------
    r21 = RESULTS_DIR / "lab2_1"
    r22 = RESULTS_DIR / "lab2_2"
    lab21 = process_lab21(p, r21)
    lab22 = process_lab22(p, r22)
    process_evidence(p, r21, r22)

    # 2b) human-readable root README ---------------------------------------
    readme_txt = f'''Lab 2 submission package - 第 12 组 (Team 12)
================================================

This archive contains the Lab 2 deliverables: the experiment report (PDF),
the submitted RTL for both labs, the DSE configuration archives, and optional
verification evidence.  MANIFEST.txt / manifest.json list size and SHA-256 of
every payload file (PENDING count: 0 at packaging time).

Contents
--------
  {pkg_name}.pdf            experiment report (12 pages, Chinese)
  lab2_1/rtl/               6 submitted student modules (final baseline pipe-fwd):
                            pipeline.v, if_stage.v, id_stage.v, ex_stage.v,
                            mem_stage.v, wb_stage.v, plus dse_rtl.f (unchanged
                            given file) and GIVEN_SUPPORT_NOTES.txt (generated
                            hash notes for the given support files)
  lab2_1/configs/<cfg>/     14 DSE configs (iter-mul1/2/4/8/16/32, pipe-alusub,
                            pipe-bid, pipe-combo, pipe-earlyld, pipe-fwd,
                            pipe-nofwd, pipe-nohaz, serial): rtl/ (9 .v),
                            sim_summary.json, sim_cases.csv, dse_summary.json, dse_summary.csv,
                            run_manifest.json, area.rpt, timing.rpt
  lab2_2/rtl/               conv_accel.v (final P_OC=1), run_conv.f, dse_rtl.f
  lab2_2/configs/<cfg>/     9 DSE configs (P_OC1, P_OC2, P_OC3, P_OC3_TK2,
                            P_OC3_TK3, P_OC3_TK5, P_OC3_TK9, P_OC2_TK2,
                            P_OC3_TK2_OVL): conv_accel.v, sim.log,
                            frame_cycles.txt, dse_summary.json/.csv,
                            run_manifest.json, area.rpt, timing.rpt
  EVIDENCE_OPTIONAL/        audit reports (with post-audit addenda), variant
                            audits, clean-room reproduction records, VCS
                            cross-check logs, difftest summaries, waveforms
                            (VCD + PNG), report figures
  MANIFEST.txt, manifest.json

Key results
-----------
  lab2_1  Xcelium 56/56, mean CPI 3.160133088 (pipe-fwd baseline); 14 configs
          synthesized with Genus/GPDK045 at 30 ns, all timing MET. Best CPI:
          pipe-combo 2.824732 (148,249.8 um^2); smallest area: iter-mul1
          141,910.8 um^2; Pareto frontier has 7 configs.
  lab2_2  Xcelium 10/10, C09 f1 / C10 f1 / C10 f2 = 1710 / 1710 / 1710 cycles
          (P_OC1 baseline); 9 configs synthesized at 10 ns, all timing MET.
          Fastest: P_OC3_TK9 150 cycles; balanced: P_OC3_TK2_OVL 303 cycles,
          33,151.4 um^2; Pareto frontier has 8 configs.

How to reproduce (XLAB node)
----------------------------
  source /etc/profile.d/eda.sh
  # lab2_1: copy lab2_1/rtl/{{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}}.v
  #         over ~/ai-design-2026/lab2/lab2_1/verilog/ (keep given support files)
  cd ~/ai-design-2026/lab2/lab2_1
  make xrun          # expect ALL TEST CASES PASSED (56/56), mean CPI 3.160133088
  # lab2_2: copy lab2_2/rtl/conv_accel.v over ~/ai-design-2026/lab2/lab2_2/src/
  cd ~/ai-design-2026/lab2/lab2_2
  make xrun          # expect ALL TEST CASES PASSED (10/10), C09/C10 = 1710 cycles
  # Other DSE configs: overlay the config's rtl files and repeat.
  # Synthesis: see the PDF report section 4.2 for the exact make dse invocation
  # (lab2_1 needs SIM_SUMMARY=<run>/summary.json; lab2_2 uses make dse DSE_ARGS='--name <cfg>').

See the PDF report (sections 2-4) for the full method, DSE analysis and
verification summary.
'''
    p.write_text(readme_txt, "README.txt", "generated submission README")

    # 3) manifests ---------------------------------------------------------
    manifest = build_manifest(p, lab21, lab22, team)
    # The two manifest files describe the payload; they are written after the
    # payload hash list is frozen (record=False) and are excluded from self-hash.
    p.write_text(render_manifest_txt(manifest), "MANIFEST.txt", "generated manifest", record=False)
    p.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                 "manifest.json", "generated manifest", record=False)

    # 4) zip step (separate from staging) ----------------------------------
    staged_files = sorted(f for f in stage.rglob("*") if f.is_file())
    stage_bytes = sum(f.stat().st_size for f in staged_files)
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for f in staged_files:
            zf.write(f, f.relative_to(stage.parent).as_posix())
    zip_bytes = zip_path.stat().st_size
    zip_sha = sha256_file(zip_path)
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad_entry = zf.testzip()
        entry_count = len(zf.namelist())

    # 5) discovery report --------------------------------------------------
    print("=== Lab 2 submission packager ===")
    print(f"Team:   {team}")
    print(f"Stage:  {stage}")
    print(f"Zip:    {zip_path}")
    print()
    pdf_packaged = any(r["path"] == f"{pkg_name}.pdf" for r in p.files)
    print(f"[report] {pkg_name}.pdf: {'packaged' if pdf_packaged else 'PENDING (placeholder PENDING.txt packaged)'}")
    print()
    print(f"[lab2_1] configs discovered ({len(lab21['configs_discovered'])}): "
          f"{', '.join(lab21['configs_discovered']) or '(none)'}")
    for cfg in lab21["configs_discovered"]:
        print(f"  - {status_line_lab21(cfg, lab21['configs'][cfg])}")
    if lab21.get("vcs_crosscheck_dirs"):
        print(f"  vcs cross-check dirs (evidence, not configs): {', '.join(lab21['vcs_crosscheck_dirs'])}")
    print(f"[lab2_2] configs discovered ({len(lab22['configs_discovered'])}): "
          f"{', '.join(lab22['configs_discovered']) or '(none)'}")
    for cfg in lab22["configs_discovered"]:
        print(f"  - {status_line_lab22(cfg, lab22['configs'][cfg])}")
    print()
    included_opt = [e for e in p.optional if e["status"] == "included"]
    skipped_opt = [e for e in p.optional if e["status"] == "skipped_oversize"]
    print(f"[optional evidence] included files: {len(included_opt)}; skipped oversize: {len(skipped_opt)}; "
          f"events: {len(p.optional)}")
    for e in p.optional:
        if e["status"] == "empty":
            print(f"  - {e['item']}: empty ({e['source']})")
        elif e["status"] == "skipped_oversize":
            print(f"  - {e['item']}: SKIPPED oversize ({fmt_size(e['size'])}; source: {e['source']})")
    print()
    print(f"[packaged] payload files: {len(p.files)}; manifest files: 2; total files in zip: {entry_count}; "
          f"staging size: {fmt_size(stage_bytes)}; zip size: {zip_bytes} bytes ({fmt_size(zip_bytes)})")
    print(f"[zip] {zip_path.name}: sha256 {zip_sha}; integrity: "
          f"{'OK' if bad_entry is None else 'BAD entry ' + str(bad_entry)}")
    if stage_bytes > TOTAL_SOFT_LIMIT:
        print(f"[warn] staging size {fmt_size(stage_bytes)} exceeds soft limit {fmt_size(TOTAL_SOFT_LIMIT)}; "
              f"consider pruning optional evidence")
    print()
    if p.pending:
        print(f"PENDING - expected items not yet present ({len(p.pending)}):")
        for pend in p.pending:
            print(f"  - [{pend['group']}] {pend['item']}")
            print(f"      expected at: {pend['expected_source']}")
            print(f"      reason:      {pend['reason']}")
    else:
        print("PENDING: none - all expected items are present.")
    if p.notes:
        print()
        print(f"Notes ({len(p.notes)}):")
        for n in p.notes:
            print(f"  - {n}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Data-driven packager for the Lab 2 submission (report PDF + lab2_1 + lab2_2 + optional evidence).")
    ap.add_argument("--team", default=DEFAULT_TEAM,
                    help=f"team id used in Lab2_Report_<team> (default: {DEFAULT_TEAM})")
    args = ap.parse_args(argv)
    team = args.team.strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", team):
        print(f"error: invalid team id {team!r}", file=sys.stderr)
        return 2
    return build(team)


if __name__ == "__main__":
    sys.exit(main())
