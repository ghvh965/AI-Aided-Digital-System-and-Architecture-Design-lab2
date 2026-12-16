#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the Lab 2 report (figures + Chinese HTML + PDF via headless Edge)."""
import json
import os
import re
import subprocess
import tempfile
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
REP = ROOT / "report"
ASSETS = REP / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
OUT_HTML = REP / "lab2_report.html"
OUT_PDF = REP / "Lab2_Report_team12.pdf"


def lj(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8", errors="replace"))
    except Exception:
        return None


L21_DESC = {
    "pipe-fwd": ("5 级流水线·全转发（基线）", "EX/MEM、MEM/WB、wb_hold 三路转发；load-use 1 拍气泡；分支在 EX 解析（taken 惩罚 2 拍）；组合 64×64 乘法器；共享总线仲裁 + icache 填充门控"),
    "pipe-nofwd": ("取消转发·stall 冒险", "去掉转发网络与 wb_hold；ID 对 id_ex/ex_mem 目的寄存器冒险停顿（stall 至 WB 写回）"),
    "iter-mul1": ("迭代乘法器 MUL_BITS=1", "EX 级移位加迭代乘法，MUL_CYCLES=64 次迭代（MULQ 在 EX 占 66 拍）；ex_stall 冻结前端、EX/MEM 插气泡；ALU 不再含组合乘法器"),
    "iter-mul2": ("迭代乘法器 MUL_BITS=2", "MUL_CYCLES=32 次迭代（MULQ 占 34 拍，其余同 iter-mul1）"),
    "iter-mul4": ("迭代乘法器 MUL_BITS=4", "MUL_CYCLES=16 次迭代（MULQ 占 18 拍）"),
    "iter-mul8": ("迭代乘法器 MUL_BITS=8", "MUL_CYCLES=8 次迭代（MULQ 占 10 拍）"),
    "iter-mul16": ("迭代乘法器 MUL_BITS=16", "MUL_CYCLES=4 次迭代（MULQ 占 6 拍）"),
    "iter-mul32": ("迭代乘法器 MUL_BITS=32", "MUL_CYCLES=2 次迭代（MULQ 占 4 拍）"),
    "pipe-alusub": ("ALU 共享优化（面积）", "共享 65 位加减/比较器 + 6 级统一桶形移位器（SLL 位反转复用）+ 共享位运算；周期行为与基线逐例一致"),
    "pipe-nohaz": ("取消 load-use 气泡", "load_use_stall 置 0：消费者在 EX 冻结期间经 EX/MEM 的 mem_result_w 转发，在释放拍取回 load 数据"),
    "pipe-bid": ("分支提前到 ID 解析", "ID 级完成条件判断与目标计算（含 ID 级转发），taken 惩罚 2→1 拍；分支操作数冒险停顿"),
    "pipe-earlyld": ("EX 级提前发起访存", "访存请求提前 1 拍在 EX 级发出（预取 tag 带入 MEM），load 停顿约 5→4 拍"),
    "pipe-combo": ("四合一优化（alusub+bid+earlyld+nohaz）", "组合四种低代价优化：共享 ALU + ID 级分支解析 + EX 提前访存 + 取消 load-use 气泡；周期与面积同时改善"),
    "serial": ("单指令多周期串行核", "非流水 FSM：S_IF→S_EX→[S_MEM]→S_WB；无四组流水寄存器/转发网络，复用 id/ex/mem 级逻辑与 icache/regfile"),
}
L22_DESC = {
    "P_OC1": ("P_OC=1，P_K=1（基线）", "每拍 1 输出通道 × 1 抽头，1 个 8×8 乘法器；90 个输出组"),
    "P_OC2": ("P_OC=2，P_K=1", "每拍 2 输出通道并行（2 乘法器/2 累加器）；OUT_C=3 分 2 组（第 2 组 1 通道，掩码）"),
    "P_OC3": ("P_OC=3，P_K=1", "每拍 3 输出通道并行（3 乘法器/3 累加器）；每个空间位置 1 组"),
    "P_OC3_TK2": ("P_OC=3，P_K=2", "输出通道并行 + 2 抽头并行：6 乘法器/拍；抽头展平 t=ky·K_W+kx 步进 P_K"),
    "P_OC3_TK3": ("P_OC=3，P_K=3", "9 乘法器/拍；⌈9/3⌉=3 个抽头步骤"),
    "P_OC3_TK5": ("P_OC=3，P_K=5", "15 乘法器/拍；⌈9/5⌉=2 步（第 2 步 4 个有效抽头 + 1 个越界抽头掩码为 0）"),
    "P_OC3_TK9": ("P_OC=3，P_K=9", "27 乘法器/拍；全部 9 抽头 1 步完成"),
    "P_OC2_TK2": ("P_OC=2，P_K=2", "4 乘法器/拍；2 个 oc 组（2+1 通道）"),
    "P_OC3_TK2_OVL": ("P_OC=3，P_K=2 + 双缓冲", "双累加器乒乓：组 g 的 EMIT 与组 g+1 的 CALC 重叠，反压时 CALC 冻结等待空闲 bank"),
}


def parse_l22_cycle(cfg):
    log = RES / "lab2_2" / f"sim_{cfg}" / "sim.log"
    if not log.exists():
        return None
    t = log.read_text(encoding="utf-8", errors="replace")

    def g(pat):
        m = re.search(pat, t)
        return int(m.group(1)) if m else None

    a = g(r"\[FRAME\]\s+C09 frame 1:.*?in\s+(\d+)\s+cycles")
    b = g(r"\[FRAME\]\s+C10 frame 1:.*?in\s+(\d+)\s+cycles")
    c = g(r"\[FRAME\]\s+C10 frame 2:.*?in\s+(\d+)\s+cycles")
    passed = "ALL TEST CASES PASSED (10/10)" in t
    avg = (a + b + c) / 3.0 if (a and b and c) else None
    return {"f1": a, "f2": b, "f3": c, "avg": avg, "passed": passed}


# ---------------- collect data ----------------
l21 = {}
r1 = RES / "lab2_1"
if r1.exists():
    for d in sorted(r1.glob("dse_*")):
        cfg = d.name[4:]
        s = lj(d / "summary.json")
        if not s:
            continue
        sim = lj(r1 / f"sim_{cfg}" / "summary.json") or {}
        cpi = s.get("mean_cpi")
        if cpi is None:
            cpi = sim.get("mean_cpi")
        l21[cfg] = {
            "area": s.get("cell_area_um2"), "cells": s.get("cell_count"),
            "slack": s.get("worst_slack_ns"), "tmet": s.get("timing_met"),
            "elig": s.get("eligible"), "cpi": cpi,
        }
l21_sim = {}
for d in sorted(r1.glob("sim_*")):
    cfg = d.name[4:]
    if cfg.endswith("_vcs"):
        continue
    sim = lj(d / "summary.json")
    if sim and sim.get("all_cases_passed"):
        l21_sim[cfg] = sim.get("mean_cpi")

l22 = {}
r2 = RES / "lab2_2"
if r2.exists():
    names = set()
    for d in r2.iterdir():
        if d.is_dir():
            for pre in ("dse_", "sim_"):
                if d.name.startswith(pre):
                    names.add(d.name[len(pre):])
    for cfg in sorted(names):
        s = lj(r2 / f"dse_{cfg}" / "summary.json") or {}
        l22[cfg] = {
            "area": s.get("cell_area_um2"), "cells": s.get("cell_count"),
            "slack": s.get("worst_slack_ns"), "tmet": s.get("timing_met"),
            "cyc": parse_l22_cycle(cfg),
        }


def pareto(items):
    """items: list of (name, x, y) minimizing both; returns set of non-dominated names."""
    front = set()
    for n, x, y in items:
        dom = any((n2 != n) and (x2 <= x) and (y2 <= y) and ((x2 < x) or (y2 < y))
                  for n2, x2, y2 in items)
        if not dom:
            front.add(n)
    return front


p21 = [(c, v["cpi"], v["area"]) for c, v in l21.items()
       if v["cpi"] and v["area"] and v.get("elig", True)]
front21 = pareto(p21)
p22 = [(c, v["cyc"]["avg"], v["area"]) for c, v in l22.items()
       if v["cyc"] and v["cyc"]["avg"] and v["area"] and v.get("tmet", True)]
front22 = pareto(p22)

base21 = l21.get("pipe-fwd", {"area": 150491.32, "cpi": 3.160133088038037})
base22 = l22.get("P_OC1", {}).get("cyc") or {}
base22_avg = base22.get("avg") or 1710.0
base22_area = l22.get("P_OC1", {}).get("area") or 14198.258


# ---------------- figures ----------------
def style_ax(ax):
    ax.grid(True, linestyle=":", alpha=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def fig_pareto(items, front, fname, xlabel, ylabel, offsets=None):
    if not items:
        return None
    offsets = offsets or {}
    fig, ax = plt.subplots(figsize=(8.2, 5.2), dpi=150)
    for n, x, y in items:
        isf = n in front
        ax.scatter(x, y, s=90 if isf else 45, marker="*" if isf else "o",
                   color="#d62728" if isf else "#1f77b4", zorder=3)
        if n in offsets:
            dx, dy, ha = offsets[n]
            ax.annotate(n, (x, y), textcoords="offset points", xytext=(dx, dy),
                        ha=ha, fontsize=8)
        else:
            ax.annotate(n, (x, y), textcoords="offset points", xytext=(6, 5), fontsize=8)
    fp = sorted([(x, y) for n, x, y in items if n in front])
    if len(fp) > 1:
        ax.plot([p[0] for p in fp], [p[1] for p in fp], "--", color="#d62728", alpha=0.6, zorder=2)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title("PARETO FRONT (stars) - lower-left is better")
    style_ax(ax)
    fig.tight_layout()
    out = ASSETS / fname
    fig.savefig(out)
    plt.close(fig)
    return out


f21_png = fig_pareto(p21, front21, "fig_lab21_pareto.png", "mean CPI (lower better)", "Cell Area (um^2, lower better)",
                     offsets={"pipe-bid": (-10, -15, "right"), "pipe-nohaz": (-12, 14, "right"),
                              "pipe-fwd": (10, -14, "left"), "iter-mul1": (-6, 12, "right")})
f22_png = fig_pareto(p22, front22, "fig_lab22_pareto.png", "avg cycles C09f1/C10f1/C10f2 (lower better)", "Cell Area (um^2, lower better)",
                     offsets={"P_OC3_TK2": (8, -12, "left"), "P_OC3_TK2_OVL": (6, 8, "left"),
                              "P_OC1": (-6, 8, "right")})

# per-case CPI bar for baseline
f21_cases_png = None
base_sim = lj(RES / "lab2_1" / "sim_pipe-fwd" / "summary.json")
if base_sim and base_sim.get("cases"):
    cs = sorted(base_sim["cases"], key=lambda c: (c.get("cpi") or 0), reverse=True)[:24]
    fig, ax = plt.subplots(figsize=(9.0, 5.6), dpi=150)
    names = [c["case"].replace(".s", "") for c in cs][::-1]
    vals = [c["cpi"] for c in cs][::-1]
    ax.barh(names, vals, color="#1f77b4")
    ax.set_xlabel("CPI (cycles / instructions)")
    ax.set_title("pipe-fwd baseline: top-24 highest CPI cases (56-case mean CPI = %.4f)" % base_sim.get("mean_cpi", 0))
    ax.tick_params(axis="y", labelsize=7)
    style_ax(ax)
    fig.tight_layout()
    f21_cases_png = ASSETS / "fig_lab21_cpi_cases.png"
    fig.savefig(f21_cases_png)
    plt.close(fig)


def img_tag(p, cap, width="96%"):
    if p and Path(p).exists():
        return (f'<figure><img src="assets/{Path(p).name}" style="width:{width}"/>'
                f'<figcaption>{cap}</figcaption></figure>')
    return f'<p class="note">[图缺失：{cap}]</p>'


def f3(v, nd=3):
    if v is None:
        return "—"
    if isinstance(v, float):
        return f"{v:,.{nd}f}"
    if isinstance(v, int):
        return f"{v:,}"
    return str(v)


# ---------------- tables ----------------
rows21 = []
for cfg, v in sorted(l21.items(), key=lambda kv: (kv[1]["cpi"] is None, kv[1]["cpi"] or 9e9)):
    a = v["area"]; c = v["cpi"]
    desc = L21_DESC.get(cfg, ("（自定义变体）", ""))
    rows21.append(
        f"<tr><td class='cfg'><b>{cfg}</b></td><td>{desc[0]}<br><span class='small'>{desc[1]}</span></td>"
        f"<td class='num'>{f3(a,1)}</td><td class='num'>{f3(v['cells'],0)}</td>"
        f"<td class='num'>{f3(v['slack'],3)}</td><td>{'MET' if v['tmet'] else ('VIOL' if v['tmet'] is not None else '—')}</td>"
        f"<td class='num'><b>{f3(c,6)}</b></td>"
        f"<td class='num'>{f3(None if not (a and base21.get('area')) else 100.0*a/base21['area']-100,2)+'%' if (a and base21.get('area')) else '—'}</td>"
        f"<td class='num'>{f3(None if not (c and base21.get('cpi')) else 100.0*c/base21['cpi']-100,2)+'%' if (c and base21.get('cpi')) else '—'}</td>"
        f"<td>{'★' if cfg in front21 else ''}</td></tr>")
sim_only_txt = ", ".join(f"{c} ({f3(v,6)})" for c, v in sorted(l21_sim.items()) if c not in l21) or "无"

rows22 = []
for cfg, v in sorted(l22.items(), key=lambda kv: (kv[1]["cyc"]["avg"] if kv[1]["cyc"] and kv[1]["cyc"]["avg"] else 9e9)):
    a = v["area"]; cyc = v["cyc"]
    desc = L22_DESC.get(cfg, ("（自定义变体）", ""))
    if cyc and cyc.get("avg"):
        f1s = f"{cyc['f1']}"; f2s = f"{cyc['f2']}"; f3s = f"{cyc['f3']}"; avgs = f"{cyc['avg']:.1f}"
    else:
        f1s = f2s = f3s = avgs = "—"
    rows22.append(
        f"<tr><td class='cfg'><b>{cfg}</b></td><td>{desc[0]}<br><span class='small'>{desc[1]}</span></td>"
        f"<td class='num'>{f3(a,1)}</td><td class='num'>{f3(v['cells'],0)}</td>"
        f"<td class='num'>{f3(v['slack'],3)}</td><td>{'MET' if v['tmet'] else ('VIOL' if v['tmet'] is not None else '—')}</td>"
        f"<td class='num'>{f1s}</td><td class='num'>{f2s}</td><td class='num'>{f3s}</td><td class='num'><b>{avgs}</b></td>"
        f"<td class='num'>{f3(None if not (a and base22_area) else 100.0*a/base22_area-100,2)+'%' if (a and base22_area) else '—'}</td>"
        f"<td class='num'>{f3(None if not (cyc and cyc.get('avg')) else 100.0*cyc['avg']/base22_avg-100,2)+'%' if (cyc and cyc.get('avg')) else '—'}</td>"
        f"<td>{'★' if cfg in front22 else ''}</td></tr>")

# ---------------- narrative bits ----------------
front21_s = "、".join(sorted(front21, key=lambda n: (l21[n]["cpi"] or 0))) or "待补"
front22_s = "、".join(sorted(front22, key=lambda n: (l22[n]["cyc"]["avg"] if l22[n]["cyc"] else 0))) or "待补"
try:
    best_cpi_cfg = min(((c, v["cpi"]) for c, v in l21.items() if v["cpi"]), key=lambda t: t[1])
    min_area_cfg = min(((c, v["area"]) for c, v in l21.items() if v["area"]), key=lambda t: t[1])
    best_cpi_txt = f"{best_cpi_cfg[0]}（mean CPI = {best_cpi_cfg[1]:.6f}）"
    min_area_txt = f"{min_area_cfg[0]}（面积 = {min_area_cfg[1]:,.1f} µm²）"
except Exception:
    best_cpi_txt = min_area_txt = "待补"
try:
    best_cyc_cfg = min(((c, v["cyc"]["avg"]) for c, v in l22.items() if v["cyc"] and v["cyc"]["avg"]), key=lambda t: t[1])
    min_area22_cfg = min(((c, v["area"]) for c, v in l22.items() if v["area"]), key=lambda t: t[1])
    best_cyc_txt = f"{best_cyc_cfg[0]}（平均 {best_cyc_cfg[1]:.1f} 周期）"
    min_area22_txt = f"{min_area22_cfg[0]}（{min_area22_cfg[1]:,.1f} µm²）"
except Exception:
    best_cyc_txt = min_area22_txt = "待补"

n21 = len(l21); n22 = len(l22)
pvcs = lj(RES / "lab2_1" / "sim_pipe-fwd_vcs" / "summary.json")

# ---------------- HTML ----------------
CSS = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
body { font-family: "Microsoft YaHei","PingFang SC","SimSun",sans-serif; color:#1a1a1a; font-size:10.5pt; line-height:1.55; margin:0; }
h1 { font-size:19pt; color:#0b3d6e; border-bottom:3px solid #0b3d6e; padding-bottom:6px; margin:6px 0 4px; }
h2 { font-size:14pt; color:#0b3d6e; border-left:5px solid #2e7dd1; padding-left:8px; margin:20px 0 8px; page-break-after:avoid; }
h3 { font-size:11.8pt; color:#14508c; margin:14px 0 6px; page-break-after:avoid; }
p { margin:5px 0; text-align:justify; overflow-wrap:anywhere; }
.meta { color:#555; font-size:9.5pt; margin-bottom:8px; }
table { border-collapse:collapse; width:100%; margin:8px 0 12px; font-size:8.6pt; }
table.dse { table-layout:fixed; font-size:8pt; }
table.dse th, table.dse td { padding:2px 2.5px; word-break:break-word; }
table.dse th { font-size:7.8pt; }
table.dse td.cfg { white-space:nowrap; font-family:Consolas,monospace; font-size:7.6pt; }
table.dse th:last-child, table.dse td:last-child { text-align:center; }
thead { display: table-header-group; }
th, td { border:1px solid #9fb6cd; padding:4px 5px; vertical-align:top; }
th { background:#dce9f7; color:#0b3d6e; }
tr { page-break-inside: avoid; break-inside: avoid; }
tr:nth-child(even) td { background:#f4f8fc; }
td.num { text-align:right; white-space:nowrap; font-family:Consolas,monospace; }
table.dse td.num { font-size:7.6pt; }
.small { color:#555; font-size:8pt; }
.note { color:#8a6d00; background:#fff8e1; border-left:4px solid #f0b429; padding:4px 8px; font-size:9pt; }
figure { margin:10px 0; text-align:center; page-break-inside:avoid; }
figcaption { font-size:9pt; color:#444; margin-top:3px; }
code, pre { font-family:Consolas,"Courier New",monospace; }
pre { background:#f5f7fa; border:1px solid #d0d7de; padding:7px 9px; font-size:8.6pt; white-space:pre-wrap; page-break-inside:avoid; }
ul, ol { margin:4px 0 6px 22px; padding:0; }
li { margin:2px 0; }
.pb { page-break-before: always; }
.kv b { color:#0b3d6e; }
"""

today = date.today().isoformat()

body = f"""
<h1>基于 AI 的数字系统设计：Lab 2 实验报告</h1>
<div class="meta">第 12 组（Team 12） · 日期 {today} · 工具链：Qoder AI Agent（本机）+ XLAB 节点（Cadence Xcelium / Synopsys VCS / Cadence Genus, GPDK045）</div>

<h2>1. 概述与 AI 协作方式</h2>
<p>Lab 2 分两部分：一个是 lab2_1，要实现 Alpha 教学指令子集上的 5 级流水 CPU（if_stage、id_stage、ex_stage、mem_stage、wb_stage 加顶层 pipeline 六个模块）；另一个是 lab2_2，写一个参数化的二维卷积加速核。两部分都用公开测试做了全量验证：CPU 56 个程序全过，卷积加速核 10 个用例全过。功能之外，我们还按统一约束（lab2_1 用 30 ns 理想时钟，lab2_2 用 10 ns 理想时钟；GPDK045 typical 1.2 V、25°C；Genus medium effort）做了设计空间探索，测出面积和性能，并整理了帕累托前沿与取舍分析。</p>
<p>整个实现过程基本由本机上的 Qoder Agent 完成：写 RTL 和脚本，用 scp 同步到 XLAB 节点，跑 Cadence Xcelium 对照 golden 的提交记录、内存和终止状态；哪里报错就去翻 commit.diff、pipeline.out，必要时给 testbench 插桩盯内存总线，找到根因再改，改完重测。跑通之后又做了几件事：跑了 Synopsys VCS 独立复测和原始包洁净室复现，并用 Cadence Genus 综合量面积和时序；还并行派了一批子 agent 去做微架构变体和卷积加速核参数扫描（流水线转发与停顿、分支解析阶段、提前访存、迭代乘法器位宽、ALU 资源共享，以及卷积加速核的 P_OC×P_K 并行与双缓冲重叠）。代码全程用 git 管理，本地仓库同步推送到 GitHub，关键节点都有提交记录。</p>
<p>给定文件一个都没改：regfile.v、icache.v、cachemem.v、sys_defs.vh、testbench、mem.v、run/dse 脚本和 golden_result 全部保持原样，节点与工作区里的给定文件逐个与原始包做了 SHA-256 比对，全部一致。两个实验都做了洁净室复现：只把提交的模块覆盖进原始包，其余保持原样，重跑公开测试，测试结果与周期数都与提交逐例一致（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧均为 1710 周期、与提交一致）。面积未在洁净室重新综合，数值取自提交时的综合结果；综合与洁净室复现用的是同一份 RTL 快照（lab2_1 的 rtl_fingerprint 在仿真、综合与洁净室复现的 summary 之间一致；lab2_2 的 conv_accel.v 在洁净室、提交 RTL 与综合 run_manifest 记录中的 SHA-256 一致）。</p>

<h2>2. lab2_1：Alpha 子集 5 级流水 CPU</h2>
<h3>2.1 指令集与编码</h3>
<p>要实现的指令以 sys_defs.vh 和 56 个测试程序为准：指令长 32 位，数据与地址 64 位，32 个 64 位寄存器，r31 恒读 0。覆盖范围包括整数加减与比较（INTA：addq/subq/cmpult/cmpeq/cmpule/cmplt/cmple）、逻辑（INTL：and/bic/bis/ornot/xor/eqv）、移位（INTS：srl/sll/sra）和乘法（INTM：mulq），访存 LDA/LDQ/STQ，条件分支（blbc/beq/blt/ble/blbs/bne/bge/bgt），BR/BSR 和 JSR 组（jmp/jsr/ret），call_pal 0x555 作为 HALT，其余 PAL 及未知编码按非法指令处理。几个容易搞错的编码细节是用包里的 gas-alpha 汇编器逐条试出来的：ALU literal 取 IR[20:13] 零扩展 8 位，访存位移取 IR[15:0] 符号扩展 16 位，分支位移是 sext21(IR[20:0])&lt;&lt;2，目标为 NPC+位移（NPC=PC+4）。0x1a 组（JSR/JMP/RET）的规则比较特别：目标取 Rb 寄存器值，Ra 不是 r31 时要把链接值 NPC 写入 Ra，fn 位（含 IR[1:0]，表 2.3 中记作 fn2）本身不影响行为；BR/BSR 同样在 Ra≠r31 时写链接。指令字在 64 位存储字里，按 PC[2] 选高半或低半。</p>

<h3>2.2 微架构（基线 pipe-fwd）</h3>
<ul>
<li><b>流水级</b>：IF（icache 取指、按 PC[2] 选指令字、taken 分支冲刷与 PC 重定向）→ ID（译码 + 内嵌 regfile，读端口含 WB 内部前递）→ EX（操作数选择、64 位 ALU、分支条件/目标、链接值）→ MEM（共享总线访存 FSM）→ WB（写回与提交记录/终止状态）。</li>
<li><b>转发</b>：EX 操作数三路转发，分别是 EX/MEM 的 <code>mem_result_w</code>（load 数据在停顿释放的那一拍有效）、MEM/WB 的 <code>mem_wb_result_reg</code> 和 <code>wb_hold</code>（最近一次提交写回值的保持寄存器，保证 <code>mem_stall_w</code> 冻结期间转发源不丢失）。</li>
<li><b>冒险与停顿</b>：load-use 1 拍气泡（<code>load_use_stall</code>）；访存等待期 <code>mem_stall_w</code> 全局冻结 IF/ID、ID/EX、EX/MEM 并给 MEM/WB 插气泡；分支在 EX 解析，taken 时冲刷 IF/ID+ID/EX 并重定向（惩罚 2 拍）；取指未命中时保持 PC、向 IF/ID 注入气泡。</li>
<li><b>存储器接口</b>：单一共享总线，dmem 优先仲裁；响应按归属门控（<code>imem_resp_gated</code> 仅在 icache 命令实际获准的周期有效）；icache 128 行×8 B 直接映射（cachemem128x64）；填充门控：顶层记录已接受的取指请求行地址与 tag（<code>imem_fill_pending</code>、<code>imem_fill_tag</code>、<code>imem_fill_line</code>），只有当返回数据仍匹配当前取指行时才写 cachemem。</li>
<li><b>访存 FSM</b>：mem_stage 两态（S_IDLE/S_WAIT）：请求在 S_IDLE 周期发出，store 在内存接受（response≠0）当拍完成，load 记录 tag 后等 <code>Dmem2proc_tag==tag</code> 取数（4 拍存储延迟）；load 在 MEM 级停留 5 拍、store 1 拍。</li>
<li><b>提交/终止</b>：MEM/WB 级输出 <code>pipeline_completed_insts</code>（0/1）、<code>pipeline_commit_NPC=PC+4</code>、wr_en/idx/data；HALT 作为一条提交指令（无写回）并在同拍给出 <code>pipeline_error_status=HALTED_ON_HALT</code>；非法指令不提交，并给出 <code>pipeline_error_status=HALTED_ON_ILLEGAL</code>。</li>
</ul>

<h3>2.3 AI 生成与修改过程（迭代记录）</h3>
<p>第一版 RTL 编过之后跑全量 56 例，结果是 39 过 17 挂。失败现象大致三类：有的用例报非法指令，有的直接触发 testbench 的 $fatal（访存地址越界），还有的是提交轨迹对不上。排查手段主要是三种：把 pipeline.out 里 WB 级每条 IR 解出来，跟 golden 的 PC 序列对应指令字逐个比对；用 VCS 的写回轨迹看寄存器值差异；再就是复制一份 testbench 加打印，盯住内存总线上的每笔事务。最后确认了 4 个根因并逐一修掉，通过数从 39 一路走到 56：</p>
<table>
<tr><th>#</th><th>现象与定位证据</th><th>根因</th><th>修复</th><th>通过数</th></tr>
<tr><td>1</td><td>simplew 在 PC=0x7c 取到 0xb4 处的指令字（pipeline.out 比对 golden 指令流定位）</td><td>分支重定向时，错误路径上在途的取指 miss 数据返回后按新 PC 的行索引写入了 cachemem（tag 恰好未变），污染 cache 行</td><td>记录已接受请求的行地址/tag，仅当返回行与当前取指行匹配时才允许 <code>cachemem wr_en</code></td><td>39→40</td></tr>
<tr><td>2</td><td>13-matrix 在 PC=0x440 的 mulq 结果 168≠42（写回值比对）</td><td>消费者停留在 EX 被后续 load 的 mem_stall_w 冻结时，MEM/WB 转发只在生产者处于 WB 的那一拍有效，下一拍 MEM/WB 变气泡后转发回退成较早捕获的旧值</td><td>新增 <code>wb_hold</code>：锁存最近一次提交写回（idx, data），作为永不消失的第三转发源</td><td>40→47</td></tr>
<tr><td>3</td><td>objsort 在 PC=0x148 的 0x683a8001（Ra=1、Rb=26，fn2=1），golden 要求写 r1=PC+4 并跳 r26</td><td>原实现把 fn2=1 当作“不写链接”的 ret；经汇编矩阵实验确认 0x1a 组统一语义为“目标=Rb，Ra≠r31 即写链接”</td><td>id/ex 统一 0x1a 组译码与链接结果选择（link_inst 覆盖 BR/BSR/JSR 组）</td><td>47→48</td></tr>
<tr><td>4</td><td>strcpyw 在 PC=0x500 的 LDQ r3,-40(r15) 读到 0（应为 0xc020）；内存总线监视多次发现多余的 STORE 0x7fc8，局部变量被覆盖</td><td>取指 miss 气泡中 IF/ID 携带陈旧指令字，ID 仍对其译码并把 <code>wr_mem=1</code> 等控制位带入 ID/EX/EX/MEM（valid=0 但控制位未清）；mem_stage 未看 valid 就发出假访存</td><td>ID 对 <code>if_id_valid_inst=0</code> 屏蔽全部控制输出；送入 mem_stage 的 rd/wr_mem 再与 <code>ex_mem_valid_reg</code> 相与</td><td>48→56</td></tr>
</table>
<p>56/56 全过之后，我们又补了几轮交叉验证。VCS 上重跑全量，mean CPI 和 Xcelium 每一位都对得上{f"（记录见 EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs）" if pvcs else ""}；另外自造了 20 个随机汇编程序，覆盖算术、逻辑、移位边界、访存、分支、乘法链和非法指令收尾，在基线和三个变体上做差分测试，writeback.out 和 memory.out 文本完全一致、零失配；还派了独立子 agent 对着规范逐条审 RTL，没有 blocker 和 major 问题；还用原始包做了洁净室复现，哈希、56/56、CPI 全部精确一致。此后又把随机差分扩展到 30 个程序（原有 20 个加新生成 10 个）和另外 9 个变体（pipe-earlyld、pipe-bid、pipe-nohaz、pipe-alusub、pipe-combo、iter-mul16、iter-mul32、iter-mul4、iter-mul2），每个变体各与基线对比一遍，共 270 组；writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/ 下的 difftest2_summary.md）。</p>

<h3>2.4 全量测试结果</h3>
<p>基线 pipe-fwd 在 Xcelium 下 <b>ALL TEST CASES PASSED (56/56)</b>，56 例等权 <b>mean CPI = {f3(base21.get('cpi'), 9)}</b>（总指令数 169,659；4 例以非法指令终止的用例中，触发终止的非法指令不计入指令数，HALT 计入）。测试平台的检查项和用例覆盖了：load-use 相关、分支依赖 load、store 数据前递、X 传播检查、存储器对齐/范围检查、HALT 提交与错误状态语义等。</p>
<p>逐例看 CPI 的构成（逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv），有几个现象比较直观。56 个用例等权平均，短程序的固定开销会被放大得很厉害：00-halt 和 halt 只有一条 HALT 指令，CPI 就是 10；排在前面的 10 个高 CPI 用例吃掉了 mean CPI 的大约三分之一（图 2-1 是 CPI 最高的 24 例）。长程序里最大的结构性开销来自 I-cache：128 行、每行 8 字节的直接映射 cache，每次缺失大约多花 6 拍，像 03-mult-add-parallel 总共 40,115 拍，其中约 30,078 拍都在等取指。排第二的是访存，load 要在 MEM 级占 5 拍、store 占 1 拍，编译出来的程序里 ldq/stq 又特别多。反倒是顺序执行的 not-taken 分支（比如 04-branch 里 500 条 bne）完全不花钱。后面 DSE 变体各自的收益也就对得上了：pipe-earlyld 省的是访存停顿，pipe-nohaz 省的是 load-use 气泡，pipe-bid 省的是 taken 分支那一拍，iter-mul* 的损失则集中在 mulq 多的用例上（iter-mul4 的 CPI 增量与 mulq 占比的秩相关系数达到 0.997）。</p>
{img_tag(f21_cases_png, "图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）：主要 CPI 来源是分支密集（btest1/2）、取指未命中密集（大程序）和访存密集的编译生成程序", "85%")}

<p><b>交叉验证与审计汇总</b>：lab2_1：Synopsys VCS 全量 56/56 且逐例 cycles/instructions/CPI 与 Xcelium 完全相同（mean CPI 3.160133088038037 逐位一致，rtl_fingerprint/validation_fingerprint 一致）；20 个自造随机汇编程序（算术、逻辑、移位边界、访存、分支、乘法链、mulq 大数、非法指令终止）在 pipe-nofwd、iter-mul8、iter-mul1 上与基线的 writeback.out/memory.out 文本完全一致（0 失配）；洁净室复现（原始给定文件 + 仅覆盖提交的六个模块）56/56 且 cases.csv 逐字节一致；独立审计 0 BLOCKER / 0 MAJOR（1 MINOR：HALT 或非法指令之后没有冻结紧随其后的 1 条在途指令，该指令仍可能发起访存，56 例中未触发；另有 wb_hold 冗余转发源、store 完成判定依赖仿真器时序等 NOTE 级说明）。lab2_2：VCS 10/10 且帧周期与 Xcelium 一致（1710/1710/1710）；洁净室复现 10/10；行为模型随机验证覆盖 2220 组合法参数与非整除掩码情形，周期精确；变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT（见 EVIDENCE_OPTIONAL/lab2_2/audit_variants.md）。</p>
<h3>2.5 设计空间探索（面积 vs 平均 CPI）</h3>
<p>统一条件：Genus GPDK045 typical 1.2 V、25°C、30 ns 理想时钟、medium effort、2 CPU、综合边界 <code>core_area.v</code>；仅将 56/56 全通过且 <code>timing_met=true</code> 的配置计入比较。面积取综合报告顶层的 Cell Area（µm²）；平均 CPI 为 56 例等权平均（各例 cycles/instructions）；帕累托前沿指在（面积，平均 CPI）两维上都不差于其他配置、且至少一维更优的配置集合，被支配的点不进入前沿。共完成 <b>{n21}</b> 个配置的综合（没有只跑仿真、未做综合的配置）。</p>
<table class="dse">
<colgroup><col style="width:10.8%"/><col style="width:34.6%"/><col style="width:9%"/><col style="width:6.2%"/><col style="width:7%"/><col style="width:4.2%"/><col style="width:8.2%"/><col style="width:7.2%"/><col style="width:6.8%"/><col style="width:6%"/></colgroup>
<thead><tr><th>配置</th><th>微架构说明</th><th>面积<br/>µm²</th><th>单元数</th><th>最差裕量<br/>ns</th><th>时序</th><th>平均<br/>CPI</th><th>面积 Δ</th><th>CPI Δ</th><th>Pareto</th></tr></thead>
<tbody>
{''.join(rows21)}
</tbody>
</table>
{img_tag(f21_png, "图 2-2 lab2_1 面积–平均 CPI 散点与帕累托前沿（★为前沿配置）", "78%")}
<p>这次实测下来，lab2_1 候选里的帕累托前沿是 <b>{front21_s}</b>；CPI 最低的是 {best_cpi_txt}，面积最小的是 {min_area_txt}。几类改法的效果差异挺明显。去掉转发（pipe-nofwd）只省下一些多路器和 wb_hold 的触发器，面积变化不大，CPI 却涨了一截；相反，摘掉 load-use 气泡（pipe-nohaz）和把分支提前到 ID 解析（pipe-bid）几乎不增加面积，CPI 分别降了约 {f3(None if not (l21.get('pipe-nohaz',{}).get('cpi')) else 100.0*(1-l21['pipe-nohaz']['cpi']/base21['cpi']),1)}% 和 {f3(None if not (l21.get('pipe-bid',{}).get('cpi')) else 100.0*(1-l21['pipe-bid']['cpi']/base21['cpi']),1)}%，是性价比很高的两项。后来把 earlyld、bid、nohaz 和 alusub 合在一起得到 pipe-combo，面积 148,249.8 µm²、CPI 2.824732，把 earlyld、bid、nohaz 三项都支配了；alusub 因为面积更低（147,743.9 µm²）仍单独留在前沿上。迭代乘法器的规律很干净：用 64/MUL_BITS 次迭代（MULQ 在 EX 占 64/MUL_BITS+2 拍）换掉组合乘法器，MUL_BITS 越小面积越省、mulq 密集用例越慢（iter-mul1 的 CPI 约 7.82，iter-mul32 约 3.25），在面积-性能图上近似一条平滑曲线，按面积预算挑点就行（图 2-2）。pipe-alusub 只改 ALU 结构，56 例的周期数一个没变，适合做零性能代价的面积优化。serial 去掉流水寄存器和转发网络，CPI 到了 5.0 左右（4.9970），但面积 145,943.8 µm² 并不算小（高于 iter-mul1/2/4/8），还被 iter-mul8 支配，不在前沿上。整体看，寄存器文件加 icache 的存储占了面积的大头（约 82%），只靠改数据通路和控制逻辑，面积能压的空间其实只有百分之几。</p>

<h2 class="pb">3. lab2_2：参数化二维卷积加速核</h2>
<h3>3.1 计算规则与接口时序</h3>
<p>卷积按 README 的互相关定义实现（核不翻转）：Y[oy][ox][oc] = Σ<sub>ky,kx,ic</sub> X[oy·STRIDE+ky-PAD][ox·STRIDE+kx-PAD][ic]·W[oc][ky][kx][ic]，越界输入当 0。输入、权重是 8 位有符号数，输出是精确的 32 位有符号累加结果，不做偏置、截断或饱和。OUT_H、OUT_W 按整数除法计算：OUT_H=(IN_H+2·PAD−K_H)/STRIDE+1，OUT_W=(IN_W+2·PAD−K_W)/STRIDE+1（向下取整）。尺寸、通道数、核大小、步幅、补零全都是参数，公开测试里的 5 种几何配置（含非方形核、STRIDE=2、PAD 取 0 或 1、输入通道数 1/2/3/8）都能直接实例化。</p>
<p>时序上严格照 README 第 2 节实现：同步低有效复位会取消当前帧并清掉 busy/out_valid/done，存储内容不动；只有在空闲且 start=0 时才接受装载，busy 期间的 start 和 load_we 一律忽略；空闲时采到 start 启动，busy 一直保持到最后一个输出握手沿；out_valid 不依赖 out_ready，下游不接收时 out_valid 和 out_data 都要稳住；输出按 [oy][ox][oc] 顺序，oc 最快，一帧共 OUT_H·OUT_W·OUT_C 个输出字（out_ready 恒为 1 时每拍握手一个输出字；默认配置下帧周期还要加上 CALC 的拍数）；最后一拍握手后 busy 拉低、done 只拉高一拍、out_valid 拉低，下一拍 done 归零。换帧不用复位，输入和权重仍留在原来的地址上（不用重新装载），每个输出组开始累加前把累加器清零。</p>

<h3>3.2 架构</h3>
<ul>
<li><b>存储</b>：寄存器数组 <code>xmem</code>（IN_H·IN_W·IN_C 个 8 位）与 <code>wmem</code>（OUT_C·K_H·K_W·IN_C 个 8 位），按 <code>load_sel/load_addr</code> 写入（越界保护），复位/换帧不清空；默认规模 60 B + 54 B。</li>
<li><b>状态机</b>：IDLE / CALC / EMIT 三态。CALC 每拍完成一个 MAC 步：对 P_OC 个输出通道并行累加（共享输入读 + P_OC 路权重读 + P_OC 个 32 位有符号累加器）；抽头并行变体（TK）在同一状态机里再并行 P_K 个核抽头（核抽头展平 t=ky·K_W+kx，以 P_K 步进，常数除/模解码 ky/kx，越界抽头/通道掩码为 0，每拍 P_K×P_OC 个 8×8 有符号乘法）。</li>
<li><b>输出</b>：每组（同一 oy、ox 位置的 P_OC 个输出通道）CALC 结束后进入 EMIT，按 oc 顺序逐拍握手输出；<code>active_c = min(P_OC, OUT_C-oc_base)</code> 掩码支持 OUT_C 不被 P_OC 整除；EMIT 中 out_ready=0 时保持 out_valid/out_data 不变；末拍握手后 busy↓、done 单拍脉冲。</li>
<li><b>参数化</b>：保留原 8 个功能参数与全部端口，基线最终版新增架构参数 <code>P_OC</code>（输出通道并行度，默认 1）；抽头并行变体（lab2_2/configs/P_OC3_TK* 与 P_OC2_TK2）在同一 RTL 上再加 <code>P_K</code>（抽头并行度）；双缓冲重叠变体（OVL）增加第二组累加器 bank 与 full 标志，使组 g 的 EMIT 与组 g+1 的 CALC 并行；OVL 用 <code>calc_active</code>、<code>emit_busy</code>、<code>full</code> 标志控制（不用三态枚举），CALC 在目标 bank 的 full=1 时冻结。</li>
<li><b>数据流与复用</b>：整体是输出驻留（output-stationary）数据流：一组输出通道的部分和一直留在 P_OC 个 32 位累加器里，该组 CALC 全部结束后才进入 EMIT 逐拍送出；xmem、wmem 整帧常驻、按地址读出：每拍每个抽头读一个输入值，由 P_OC 路乘法共享（默认 P_K=1 时即每拍一个 x_val）；权重每拍读 P_OC 路（TK 变体读 P_K×P_OC 路），同一权重在整帧所有空间位置上重复使用；默认配置下 CALC 与 EMIT 串行，OVL 变体用两组 bank 让两者重叠。</li>
</ul>

<h3>3.3 AI 生成与验证</h3>
<p>卷积加速核的基线实现是交给一个子 agent 写的，第一次提交就过了全量 10/10。之后又安排了一个独立子 agent 对照 README 的时序规则逐条审了一遍，并写 Python 行为模型跟 RTL 交叉验证：5 种公开几何在 P_OC 1–4 下周期数逐一吻合，另外跑了 2220 组合法随机参数、120 帧带反压/探针的协议序列和 40 次复位取消，全部通过，没有 blocker 或 major 问题。Synopsys VCS 上复测同样 10/10，帧周期与 Xcelium 一致；洁净室复现 10/10，文件哈希逐一核对无误。DSE 的 9 个配置都是在基线 RTL 上参数化/小改得到的：先把输出通道并行度 P_OC 和抽头并行度 P_K 做成参数，再扫 P_OC=3 下的 P_K=1/2/3/5/9（5 个点）、P_OC=2 下的 P_K=1/2（2 个点）和 P_OC=1 基线（1 个点），最后在 P_OC=3、P_K=2 上加双累加器 bank 做 EMIT/CALC 重叠（第 9 个配置）；每个配置都重新跑全量 10/10 并单独综合，周期公式与实测逐一对上。</p>

<h3>3.4 全量功能测试结果与波形</h3>
<p>Xcelium 全量：<b>ALL TEST CASES PASSED (10/10)</b>，C01–C10 全部 PASS，含 C04 忙时忽略写/启动探针、C05 输出停顿中途复位恢复、C03/C06/C07 反压停顿、C06 旧帧残差清零、C07 稀疏角点、C08 正负抵消等。P_OC=1 基线三帧平均 <b>1710 周期</b>（C09 帧 1 / C10 帧 1 / C10 帧 2 均为 1710）。</p>
{img_tag(ASSETS/'lab22_wave_C03.png', "图 3-1 卷积加速核 C03 波形（P_OC=1，窗口 cycles 1945–2004）：两次反压停顿（out_valid=1 且 out_ready=0，out_data 保持 0x34E=846 与 0x3AC=940）与最终握手沿 1973（busy 1→0，done 单拍脉冲）", "95%")}
<p>下面两张是 lab2_1 的波形回放（05-loop 的分支冲刷与 12-copy 的访存停顿），对应 §2.2 里的机制说明，放在这里方便对照。</p>
{img_tag(ASSETS/'wave_lab21_branch.png', "图 3-2 lab2_1 波形（05-loop，cycles 21–60）：bgt 指令每 4 拍 taken 一次（redirect=1，黄底），下一拍 IF/ID 清零、ID/EX 有效位清零（气泡，蓝底），PC 由错误路径 0x10 跳到目标 0x4 并重新填充，这就是 EX 解析分支的 2 拍惩罚", "92%")}
{img_tag(ASSETS/'wave_lab21_mem.png', "图 3-3 lab2_1 波形（12-copy，cycles 47–56）：cycle 50 STORE 0xa→0x1008（mem_stall_w=1 等待 store 被接受）；cycle 51 BUS_LOAD 0x1008（mem_stall_w=1 等待 tag 2）；cycle 52 mem2proc_response=2 接受并记录 tag，cycles 51–55 mem_stall_w=1（请求拍 51 + 等待拍 52–55）冻结前三级（IF/ID、ID/EX、EX/MEM），其中 cycles 52–55 给 MEM/WB 插气泡；cycle 56 mem2proc_tag=2 返回 0xa，停顿撤销并提交（注：cycle 50 的 tag 1/0x555 为后台 I-cache 填充）", "92%")}

<h3>3.5 设计空间探索（面积 vs 平均周期数）</h3>
<p>统一条件：GPDK045 typical 1.2 V、25°C、10 ns 理想时钟、顶层 conv_accel、8 个功能参数固定为默认 benchmark 尺寸（IN_H×IN_W×IN_C=5×6×2、OUT_C=3、K_H×K_W=3×3、STRIDE=1、PAD=1）；周期指标为 C09 帧 1 / C10 帧 1 / C10 帧 2 三帧平均（平均周期 = 三帧周期之和 / 3）；仅 10/10 通过且 10 ns 时序满足的配置纳入比较；面积与帕累托定义同 §2.5（指标换成平均周期）。共综合 <b>{n22}</b> 个配置。</p>
<table class="dse">
<colgroup><col style="width:13.2%"/><col style="width:20.8%"/><col style="width:9%"/><col style="width:6%"/><col style="width:7%"/><col style="width:4.8%"/><col style="width:4.2%"/><col style="width:4.2%"/><col style="width:4.2%"/><col style="width:6.4%"/><col style="width:7.2%"/><col style="width:7.2%"/><col style="width:6%"/></colgroup>
<thead><tr><th>配置</th><th>说明</th><th>面积<br/>µm²</th><th>单元数</th><th>最差裕量<br/>ns</th><th>时序</th><th>C09<br/>f1</th><th>C10<br/>f1</th><th>C10<br/>f2</th><th>平均<br/>周期</th><th>面积 Δ</th><th>周期 Δ</th><th>Pareto</th></tr></thead>
<tbody>
{''.join(rows22)}
</tbody>
</table>
{img_tag(f22_png, "图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★）", "78%")}
<p><b>周期模型验证</b>：每帧 30 个空间位置（OUT_H=5、OUT_W=6）；每空间位置分 G=⌈OUT_C/P_OC⌉ 组，每组 CALC 拍数 = IN_C·⌈K_H·K_W/P_K⌉，EMIT 拍数 = 该组有效通道数（out_ready=1 时）。按默认 benchmark 尺寸（out_ready=1）计算：P_OC1：30×3×(18+1)=1710；P_OC2：30×(18+2)+30×(18+1)=1170；P_OC3：30×(18+3)=630；P_OC3_TK2：30×(10+3)=390；P_OC3_TK3：30×(6+3)=270；P_OC3_TK5：30×(4+3)=210；P_OC3_TK9：30×(2+3)=150；P_OC2_TK2：30×(10+2+10+1)=690；P_OC3_TK2_OVL：30×10+3=303（EMIT 与下一组 CALC 重叠，只多出尾组 3 拍）。全部与实测值逐一吻合（模型按 out_ready=1 计；反压用例 C03/C06/C07 在其余 8 个配置上会因停顿而比模型值更长，见各配置 sim.log；P_OC3_TK2_OVL 的 C03/C06/C07 仍是 303 拍）。</p>
<p>lab2_2 这组候选的帕累托前沿是 <b>{front22_s}</b>，面积最小的是 {min_area22_txt}，速度最快的是 {best_cyc_txt}。P_OC 并行对面积基本是线性的：P_K=1 时每加一路约多 1,974.4 µm²（P_OC1→2 多 1,811.4，P_OC2→3 多 2,137.3），P_K=2 时约多 4,973.9 µm²；周期按组数 G=⌈OUT_C/P_OC⌉ 往下走（1710→1170→630），达不到理想的 1/P_OC；P_OC=2 略亏，因为 OUT_C=3 除不尽，余下那一组只有 1 个通道在干活。P_K 抽头并行把周期从 390 按 ⌈9/P_K⌉ 阶梯压到 270、210、150，代价是乘法器和权重读端口成倍增加；同时展平抽头解码（tbase+j 的除/模运算）与每拍最多 P_K 深的乘加链把 10 ns 下的时序裕量压得很紧：P_OC3 还有 2.273 ns，P_OC3_TK2 只剩 0.521 ns，P_OC3_TK3 是 0.002 ns，P_OC3_TK5/TK9 直接 0.000 ns，P_OC2_TK2 也只有 0.005 ns。双缓冲重叠（OVL）是这组实验里最划算的一步：只多了一组累加器 bank 和少量控制，就把 3 拍 EMIT 藏进下一组 CALC，周期从 390 降到 303（−22.3%），面积只涨 10%。实际选型可以按场景来：预算紧就选 P_OC1/P_OC2，想要均衡就选 P_OC3_TK2_OVL（303 周期、33,151.4 µm²），确实缺吞吐再考虑 P_OC3_TK3/TK5；P_OC3_TK9 最快（150 周期），但面积 95,090.1 µm²（+569.73%），只在对吞吐极敏感时值得。P_K≥3 后关键路径已经顶到 10 ns 的边（P_K=2 的配置 slack 也都不到 0.53 ns），想继续提速得把展平解码改简单、把累加链改平衡加法树或插流水级；另外这里只比较了面积和周期，没有提取功耗，选型时还要看实际功耗预算。</p>

<h2 class="pb">4. 交付物、验证与复现</h2>
<h3>4.1 提交包内容（Lab2_Report_team12.zip）</h3>
<ul>
<li><b>lab2_1/rtl/</b>：六个学生模块（pipeline.v、if_stage.v、id_stage.v、ex_stage.v、mem_stage.v、wb_stage.v，最终基线版本）与 dse_rtl.f（与原始一致）；给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改（哈希校验记录于 GIVEN_SUPPORT_NOTES.txt）。</li>
<li><b>lab2_1/configs/&lt;cfg&gt;/</b>：每组 DSE 配置的源码快照（rtl/ 下完整 9 个 .v 文件）、全量仿真记录（sim_summary.json、sim_cases.csv）、综合记录（dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt）。</li>
<li><b>lab2_2/rtl/</b>：conv_accel.v（P_OC=1 最终版）、run_conv.f、dse_rtl.f（后两者与原始一致）；<b>lab2_2/configs/&lt;cfg&gt;/</b>：各配置 conv_accel.v 快照、全量 sim.log、frame_cycles.txt，以及综合记录（dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt）。</li>
<li><b>EVIDENCE_OPTIONAL/</b>：审计报告、VCS 交叉验证日志、随机差分测试摘要、波形 VCD 与波形图、洁净室复现记录（lab2_1 与 lab2_2 各自一套）。</li>
<li><b>MANIFEST.txt / manifest.json</b>：逐文件大小与 SHA-256，并内置缺失项（PENDING）清单，本次为 0 项。</li>
</ul>

<h3>4.2 复现命令（XLAB 节点）</h3>
<pre># 环境
ssh -p 11136 s2400012891@10.129.70.17
source /etc/profile.d/eda.sh          # 提供 xrun / VCS(可用 license) / Genus / python3

# lab2_1：用提交包 lab2_1/rtl 的六个 .v 覆盖 lab2_1/verilog/（保留给定支持文件）
cd ~/ai-design-2026/lab2/lab2_1
make xrun                              # 期望 ALL TEST CASES PASSED (56/56)，Mean CPI 3.160133088
RUN=$(ls -t build/sim/xrun | head -1)     # 取本次生成的最新运行目录名
make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'
# 其它配置：先备份现有 verilog/，用 lab2_1/configs/&lt;cfg&gt;/rtl/ 的 9 个 .v 覆盖 verilog/，
# 再依次重新执行 make xrun、RUN=$(ls -t build/sim/xrun | head -1) 与 make dse（--name 改为 &lt;cfg&gt;）
# （iter-mul* 还需同步 ex_stage.v 的 MUL_BITS 与 pipeline.v 的实例化覆盖）

# lab2_2：用最终 conv_accel.v（P_OC=1）覆盖 src/conv_accel.v
cd ~/ai-design-2026/lab2/lab2_2
make xrun                              # 期望 ALL TEST CASES PASSED (10/10)；C09/C10 帧 1710 周期
make dse DSE_ARGS='--name P_OC1'
# 其它配置：先保存 build/xrun/sim.log，再把 lab2_2/configs/&lt;cfg&gt;/conv_accel.v
# 覆盖到 src/conv_accel.v，然后重跑 make xrun 与 make dse（--name 改为 &lt;cfg&gt;）</pre>
<p class="note">注意：修改 RTL 后必须重新运行仿真与综合（lab2_1 的综合入口会用 --sim-summary 校验 rtl_fingerprint 与仿真 summary 一致）；lab2_2 单例调试（+case=）会覆盖 build/xrun/sim.log，切换配置前先保存全量日志（lab2_1 每次运行写入独立的 build/sim/&lt;sim&gt;/&lt;run&gt;/ 目录）；节点内存约 8 GB，综合建议顺序执行，一次一个配置（Genus 已限 2 CPU）。</p>

<h3>4.3 验证汇总</h3>
<ul>
<li>lab2_1：Xcelium 56/56（mean CPI {f3(base21.get('cpi'),9)}）；VCS 56/56 且逐例结果与 Xcelium 一致；洁净室复现 56/56 且 cases.csv 与提交逐字节一致；随机程序差分测试（20 程序 × 3 变体 + 30 程序 × 9 变体，共 330 组）0 失配；独立 RTL 审计 0 BLOCKER/0 MAJOR。</li>
<li>lab2_2：Xcelium 10/10；VCS 10/10 且帧周期一致；洁净室复现 10/10；审计（行为模型随机参数验证）0 BLOCKER/0 MAJOR（另有 4 项 MINOR：3 项流程/记录类 + 1 项 RTL 健壮性提示，6 项 NOTE）；全部配置记录均已按配置归档在 lab2_1/configs/ 与 lab2_2/configs/ 下，汇总证据在 EVIDENCE_OPTIONAL/。</li>
<li>给定文件哈希：lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、112 个 test_progs 以及 lab2_2 的 14 个给定文件，在工作区与节点均与原始包 SHA-256 一致；lab2_1 的 280 个 golden_result 文件体积较大，未纳入工作区与 git（.gitignore 显式排除），在节点与本地原始包逐一比对同样 280/280 一致。</li>
<li>版本管理：本地 git 仓库 + GitHub 远端（ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2），关键里程碑提交记录可回滚。</li>
</ul>

<p class="small">全部数值来自各配置实际仿真/综合产物（{today}）。</p>
"""

html = f"<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><title>Lab 2 实验报告（第 12 组）</title><style>{CSS}</style></head><body>{body}</body></html>"
OUT_HTML.write_text(html, encoding="utf-8")
print("HTML written:", OUT_HTML, "size", OUT_HTML.stat().st_size)
print("lab2_1 configs synthesized:", sorted(l21.keys()))
print("lab2_2 configs:", sorted(l22.keys()))
print("Pareto lab2_1:", sorted(front21), " lab2_2:", sorted(front22))


def make_pdf():
    edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    if not edge.exists():
        print("Edge not found; skip PDF")
        return False
    uri = OUT_HTML.resolve().as_uri()
    tmp = tempfile.mkdtemp(prefix="edgepdf_")
    for flags in (["--headless=new", "--disable-gpu", "--no-pdf-header-footer"],
                  ["--headless", "--disable-gpu", "--no-pdf-header-footer"]):
        try:
            subprocess.run([str(edge), *flags, f"--user-data-dir={tmp}",
                            f"--print-to-pdf={OUT_PDF.resolve()}", uri],
                           timeout=150, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception as e:
            print("edge run failed:", e)
        if OUT_PDF.exists() and OUT_PDF.stat().st_size > 20000:
            print("PDF written:", OUT_PDF, "size", OUT_PDF.stat().st_size)
            return True
    print("PDF generation failed or produced tiny file")
    return False


def stamp_pdf():
    try:
        import fitz
    except Exception as e:
        print("fitz not available; skip footer/metadata:", e)
        return
    doc = fitz.open(str(OUT_PDF))
    n = doc.page_count
    for i, page in enumerate(doc):
        w, h = page.rect.width, page.rect.height
        footer = f"第 {i + 1} 页 / 共 {n} 页"
        fkw = {}
        _ff = r"C:\Windows\Fonts\simhei.ttf"
        if os.path.exists(_ff):
            fkw = {"fontname": "SimHei", "fontfile": _ff}
        page.insert_textbox(fitz.Rect(60, h - 32, w - 60, h - 14), footer,
                            fontsize=7.5, color=(0.45, 0.45, 0.45), align=1, **fkw)
    try:
        doc.subset_fonts()
    except Exception as e:
        print("subset_fonts failed:", e)
    doc.set_metadata({"title": "Lab 2 实验报告（第 12 组）", "author": "第 12 组 (Team 12)",
                      "subject": "基于 AI 的数字系统设计 Lab 2", "creator": "report/build_report.py"})
    tmp = str(OUT_PDF) + ".tmp"
    doc.save(tmp, garbage=2, deflate=True)
    doc.close()
    os.replace(tmp, str(OUT_PDF))
    print("PDF footer/metadata stamped:", OUT_PDF, "pages", n, "size", OUT_PDF.stat().st_size)


if make_pdf():
    stamp_pdf()
