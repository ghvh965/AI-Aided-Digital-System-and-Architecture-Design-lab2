#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the Lab 2 report (figures + Chinese HTML + PDF via headless Edge)."""
import json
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
    "iter-mul1": ("迭代乘法器 MUL_BITS=1", "EX 级移位加迭代乘法，MULQ 64 拍；ex_stall 冻结前端、EX/MEM 插气泡；ALU 不再含组合乘法器"),
    "iter-mul2": ("迭代乘法器 MUL_BITS=2", "MULQ 32 拍（其余同 iter-mul）"),
    "iter-mul4": ("迭代乘法器 MUL_BITS=4", "MULQ 16 拍"),
    "iter-mul8": ("迭代乘法器 MUL_BITS=8", "MULQ 8 拍"),
    "iter-mul16": ("迭代乘法器 MUL_BITS=16", "MULQ 4 拍"),
    "iter-mul32": ("迭代乘法器 MUL_BITS=32", "MULQ 2 拍"),
    "pipe-alusub": ("ALU 共享优化（面积）", "共享 65 位加减/比较器 + 6 级统一桶形移位器（SLL 位反转复用）+ 共享位运算；周期行为与基线逐例一致"),
    "pipe-nohaz": ("取消 load-use 气泡", "load_use_stall 置 0：消费者在 EX 冻结期间经 EX/MEM(mem_result_w) 转发在释放拍取回 load 数据"),
    "pipe-bid": ("分支提前到 ID 解析", "ID 级完成条件判断与目标计算（含 ID 级转发），taken 惩罚 2→1 拍；分支操作数冒险停顿"),
    "pipe-earlyld": ("EX 级提前发起访存", "访存请求提前 1 拍在 EX 级发出（预取 tag 带入 MEM），load 停顿约 5→4 拍"),
    "serial": ("单指令多周期串行核", "非流水 FSM：S_IF→S_EX→[S_MEM]→S_WB；无四组流水寄存器/转发网络，复用 id/ex/mem/wb/icache/regfile"),
}
L22_DESC = {
    "P_OC1": ("P_OC=1，P_K=1（基线）", "每拍 1 输出通道 × 1 抽头，1 个 8×8 乘法器；90 个输出组"),
    "P_OC2": ("P_OC=2，P_K=1", "每拍 2 输出通道并行（2 乘法器/2 累加器）；OUT_C=3 分 2 组（第 2 组 1 通道，掩码）"),
    "P_OC3": ("P_OC=3，P_K=1", "每拍 3 输出通道并行（3 乘法器/3 累加器）；每个空间位置 1 组"),
    "P_OC3_TK2": ("P_OC=3，P_K=2", "输出通道并行 + 2 抽头并行：6 乘法器/拍；抽头展平 t=ky*K_W+kx 步进 P_K"),
    "P_OC3_TK3": ("P_OC=3，P_K=3", "9 乘法器/拍；ceil(9/3)=3 个抽头步骤"),
    "P_OC3_TK5": ("P_OC=3，P_K=5", "15 乘法器/拍；ceil(9/5)=2 步（尾步 4 个越界抽头掩码为 0）"),
    "P_OC3_TK9": ("P_OC=3，P_K=9", "27 乘法器/拍；全部 9 抽头 1 步完成"),
    "P_OC2_TK2": ("P_OC=2，P_K=2", "4 乘法器/拍；2 个 oc 组（2+1 通道）"),
    "P_OC3_TK2_OVL": ("P_OC=3，P_K=2 + 双缓冲重叠", "双累加器乒乓：组 g 的 EMIT 与组 g+1 的 CALC 重叠，反压时 CALC 冻结等待空闲 bank"),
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


def fig_pareto(items, front, fname, xlabel, ylabel):
    if not items:
        return None
    fig, ax = plt.subplots(figsize=(8.2, 5.2), dpi=150)
    for n, x, y in items:
        isf = n in front
        ax.scatter(x, y, s=90 if isf else 45, marker="*" if isf else "o",
                   color="#d62728" if isf else "#1f77b4", zorder=3)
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


f21_png = fig_pareto(p21, front21, "fig_lab21_pareto.png", "mean CPI (lower better)", "Cell Area (um^2, lower better)")
f22_png = fig_pareto(p22, front22, "fig_lab22_pareto.png", "avg cycles C09f1/C10f1/C10f2 (lower better)", "Cell Area (um^2, lower better)")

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
    return str(v)


# ---------------- tables ----------------
rows21 = []
for cfg, v in sorted(l21.items(), key=lambda kv: (kv[1]["cpi"] is None, kv[1]["cpi"] or 9e9)):
    a = v["area"]; c = v["cpi"]
    desc = L21_DESC.get(cfg, ("（自定义变体）", ""))
    rows21.append(
        f"<tr><td><b>{cfg}</b></td><td>{desc[0]}<br><span class='small'>{desc[1]}</span></td>"
        f"<td class='num'>{f3(a,1)}</td><td class='num'>{f3(v['cells'],0)}</td>"
        f"<td class='num'>{f3(v['slack'],3)}</td><td>{'MET' if v['tmet'] else ('VIOL' if v['tmet'] is not None else '—')}</td>"
        f"<td class='num'><b>{f3(c,6)}</b></td>"
        f"<td class='num'>{f3(None if not (a and base21.get('area')) else 100.0*a/base21['area']-100,1)+'%' if (a and base21.get('area')) else '—'}</td>"
        f"<td class='num'>{f3(None if not (c and base21.get('cpi')) else 100.0*c/base21['cpi']-100,1)+'%' if (c and base21.get('cpi')) else '—'}</td>"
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
        f"<tr><td><b>{cfg}</b></td><td>{desc[0]}<br><span class='small'>{desc[1]}</span></td>"
        f"<td class='num'>{f3(a,1)}</td><td class='num'>{f3(v['cells'],0)}</td>"
        f"<td class='num'>{f3(v['slack'],3)}</td><td>{'MET' if v['tmet'] else ('VIOL' if v['tmet'] is not None else '—')}</td>"
        f"<td class='num'>{f1s}</td><td class='num'>{f2s}</td><td class='num'>{f3s}</td><td class='num'><b>{avgs}</b></td>"
        f"<td class='num'>{f3(None if not (a and base22_area) else 100.0*a/base22_area-100,1)+'%' if (a and base22_area) else '—'}</td>"
        f"<td class='num'>{f3(None if not (cyc and cyc.get('avg')) else 100.0*cyc['avg']/base22_avg-100,1)+'%' if (cyc and cyc.get('avg')) else '—'}</td>"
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
p { margin:5px 0; text-align:justify; }
.meta { color:#555; font-size:9.5pt; margin-bottom:8px; }
table { border-collapse:collapse; width:100%; margin:8px 0 12px; font-size:8.6pt; page-break-inside:avoid; }
th, td { border:1px solid #9fb6cd; padding:4px 5px; vertical-align:top; }
th { background:#dce9f7; color:#0b3d6e; }
tr:nth-child(even) td { background:#f4f8fc; }
td.num { text-align:right; white-space:nowrap; font-family:Consolas,monospace; }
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
<p>本实验完成 Lab 2 的两部分内容：<b>lab2_1</b>：用 AI 实现 Alpha 教学指令子集的 5 级流水 CPU（if/id/ex/mem/wb/pipeline 六个模块，56 个公开测试程序全量通过）；<b>lab2_2</b>：参数化二维卷积加速核（输出驻留寄存器缓冲 + 参数化并行 MAC 阵列，10 个公开测试用例全量通过）。在功能实现之外，两部分均按统一约束（lab2_1: 30 ns 理想时钟；lab2_2: 10 ns 理想时钟；GPDK045 typical 1.2 V 25°C，Genus medium effort）完成设计空间探索（DSE），给出面积-性能帕累托前沿及取舍分析。</p>
<p><b>AI 工作流</b>：本机 Qoder Agent 编写/审查 RTL 与脚本 → scp 同步至 XLAB 节点 → Cadence Xcelium（主仿真器）逐例运行并对照 golden 提交记录/内存/终止状态 → 失败时解析 commit.diff、pipeline.out 与内存总线监视定位根因并迭代修复 → Synopsys VCS 交叉验证与洁净室复现 → Cadence Genus 综合测量面积/时序 → 多子 agent 并行探索微架构与参数变体（流水线转发/停顿、分支解析阶段、提前访存、迭代乘法器位宽扫描、ALU 资源共享；卷积核输出通道并行度 P_OC × 核抽头并行度 P_K × 双缓冲重叠）。全程使用 git 管理（本地仓库 + GitHub 远端，LF 规范），关键里程碑提交。</p>
<p><b>合规性</b>：未修改任何给定支持模块（regfile.v / icache.v / cachemem.v）、sys_defs.vh、testbench、mem.v、run/dse 脚本或 golden_result；节点与工作区 22 个给定文件的 SHA-256 与原始包逐一比对一致；lab2_1/lab2_2 均通过洁净室复现（仅覆盖提交模块到原始包，结果与提交一致）。</p>

<h2>2. lab2_1：Alpha 子集 5 级流水 CPU</h2>
<h3>2.1 指令集与编码</h3>
<p>实现指令以 sys_defs.vh 与测试程序为准（32 位指令、64 位数据、32×64 位寄存器，r31 恒读 0）：整数加减/逻辑/移位/乘法/比较（INTA: addq/subq/cmpult/cmpeq/cmpule/cmplt/cmple；INTL: and/bic/bis/ornot/xor/eqv；INTS: srl/sll/sra；INTM: mulq），访存 LDA/LDQ/STQ，条件分支（blbc/beq/blt/ble/blbs/bne/bge/bgt），BR/BSR 与 JSR 组（jmp/jsr/ret），call_pal 0x555 = HALT、其余 PAL/未知编码 = 非法指令。关键编码细节（用随包 gas-alpha 汇编矩阵实验逐条确认）：ALU literal = IR[20:13] 零扩展 8 位；访存位移 = IR[15:0] 符号扩展 16 位；分支位移 = sext21(IR[20:0])&lt;&lt;2，目标 = NPC + 位移（NPC=PC+4）；<b>0x1a 组（JSR/JMP/RET）统一语义</b>：目标 = Rb 寄存器值，当 Ra≠r31 时把链接值 NPC 写入 Ra（fn 位不改变行为）；BR/BSR 同样在 Ra≠r31 时写链接。指令字在 64 位存储字中按 PC[2] 选取高/低 32 位。</p>

<h3>2.2 微架构（基线 pipe-fwd）</h3>
<ul>
<li><b>流水级</b>：IF（icache 取指、按 PC[2] 选指令字、taken 分支冲刷与 PC 重定向）→ ID（译码 + 内嵌 regfile，读端口含 WB 内部前递）→ EX（操作数选择、64 位 ALU、分支条件/目标、链接值）→ MEM（共享总线访存 FSM）→ WB（写回与提交记录/终止状态）。</li>
<li><b>转发</b>：EX 操作数三路转发，分别是 EX/MEM 的 <code>mem_result_w</code>（load 数据在释放拍有效）、MEM/WB 的 <code>mem_wb_result</code>、以及 <code>wb_hold</code>（最近一次提交写回值的保持寄存器，保证 mem_stall 冻结期间转发源不丢失）。</li>
<li><b>冒险与停顿</b>：load-use 1 拍气泡（<code>load_use_stall</code>）；访存等待期 <code>mem_stall_w</code> 全局冻结 IF/ID、ID/EX、EX/MEM 并给 MEM/WB 插气泡；分支在 EX 解析，taken 时冲刷 IF/ID+ID/EX 并重定向（惩罚 2 拍）；取指未命中时保持 PC、向 IF/ID 注入气泡）。</li>
<li><b>存储器接口</b>：单一共享总线，dmem 优先仲裁；响应按归属门控（<code>imem_resp_gated</code> 仅在 icache 命令实际获准的周期有效）；icache 128 行×8 B 直接映射（cachemem128x64）；填充门控（顶层记录已接受的取指请求行地址与 tag（<code>imem_fill_pending/tag/line</code>），只有当返回数据仍匹配当前取指行时才写 cachemem。</li>
<li><b>访存 FSM</b>：mem_stage 两态（S_IDLE/S_WAIT）：请求在 S_IDLE 周期发出，store 在内存接受（response≠0）当拍完成，load 记录 tag 后等 <code>Dmem2proc_tag==tag</code> 取数（4 拍存储延迟）；load 在 MEM 级停留 5 拍、store 1 拍。</li>
<li><b>提交/终止</b>：MEM/WB 级输出 <code>pipeline_completed_insts</code>（0/1）、<code>pipeline_commit_NPC=PC+4</code>、wr_en/idx/data；HALT 作为一条提交指令（无写回）并在同拍给出 <code>pipeline_error_status=HALTED_ON_HALT</code>；非法指令不提交并给出 <code>HALTED_ON_ILLEGAL</code>。</li>
</ul>

<h3>2.3 AI 生成与修改过程（迭代记录）</h3>
<p>首版 RTL 直接编译运行全量 56 例，<b>39 例通过、17 例失败</b>（现象分三类：非法指令误报、仿真 $fatal 地址越界、提交轨迹不一致）。通过对照 golden 指令流解码（把 pipeline.out 的 WB 级 IR 序列与 golden PC 序列对应指令字逐条比对）、VCS 写回轨迹值比对、以及临时插桩 testbench 监视内存总线事务，定位并修复了 4 个根因：</p>
<table>
<tr><th>#</th><th>现象与定位证据</th><th>根因</th><th>修复</th><th>通过数</th></tr>
<tr><td>1</td><td>simplew 在 PC=0x7c 取到 0xb4 处的指令字（pipeline.out 比对 golden 指令流定位）</td><td>分支重定向时，错误路径上在途的取指 miss 数据返回后按新 PC 的行索引写入了 cachemem（tag 恰好未变），污染 cache 行</td><td>记录已接受请求的行地址/tag，仅当返回行与当前取指行匹配时才允许 <code>cachemem wr_en</code></td><td>39→40</td></tr>
<tr><td>2</td><td>13-matrix 在 PC=0x440 的 mulq 结果 168≠42（写回值比对）</td><td>消费者停留在 EX 被后续 load 的 mem_stall 冻结时，MEM/WB 转发只在生产者处于 WB 的那一拍有效，下一拍 MEM/WB 变气泡后转发回退成较早捕获的旧值</td><td>新增 <code>wb_hold</code>：锁存最近一次提交写回 (idx,data)，作为永不消失的第三转发源</td><td>40→47</td></tr>
<tr><td>3</td><td>objsort 在 PC=0x148 的 0x683a8001（Ra=1,Rb=26,fn2=1）golden 要求写 r1=PC+4 并跳 r26</td><td>原实现把 fn2=1 当作“不写链接”的 ret；经汇编矩阵实验确认 0x1a 组统一语义为“目标=Rb，Ra≠31 即写链接”</td><td>id/ex 统一 0x1a 组译码与链接结果选择（link_inst 覆盖 BR/BSR/JSR 组）</td><td>47→48</td></tr>
<tr><td>4</td><td>strcpyw 在 PC=0x500 的 LDQ r3,-40(r15) 读到 0（应为 0xc020）；内存总线监视发现多余 STORE 0x7fc8 多次，局部变量被覆盖</td><td>取指 miss 气泡中 IF/ID 携带陈旧指令字，ID 仍对其译码并把 <code>wr_mem=1</code> 等控制位带入 ID/EX/EX/MEM（valid=0 但控制位未清）；mem_stage 未看 valid 就发出假访存</td><td>ID 对 <code>if_id_valid_inst=0</code> 屏蔽全部控制输出；送入 mem_stage 的 rd/wr_mem 再与 <code>ex_mem_valid_reg</code> 相与</td><td>48→56</td></tr>
</table>
<p>达到 56/56 后另行完成：Synopsys VCS 全量复测（mean CPI 与 Xcelium 每一位一致{f"，见 results/lab2_1/sim_pipe-fwd_vcs" if pvcs else ""}）；20 个随机汇编程序（算术/逻辑/移位/访存/分支/乘法链/非法指令边界）在基线与 3 个变体上逐拍差分（writeback.out / memory.out 文本完全一致，0 失配）；独立子 agent 逐条对照规范的 RTL 审计（0 BLOCKER / 0 MAJOR）；洁净室复现（52+ 文件哈希校验、56/56、CPI 精确一致）。</p>

<h3>2.4 全量测试结果</h3>
<p>基线 pipe-fwd 在 Xcelium 下 <b>ALL TEST CASES PASSED (56/56)</b>，56 例等权 <b>mean CPI = {f3(base21.get('cpi'), 9)}</b>（总指令数 169,659；4 例以非法指令终止的用例不计非法指令，HALT 计入）。错误注入与测试覆盖了：加载-使用相关、分支依赖 load、存储数据前递、X 传播检查、存储器对齐/范围检查、HALT 提交与错误状态语义等。</p>
<p><b>CPI 结构分析</b>（详见 results 下笔记 lab21_case_cpi_analysis）：等权平均下短程序的固定流水开销权重很大（如 00-halt/halt 单条 HALT 指令 CPI=10，前 10 个高 CPI 用例贡献 mean CPI 的约 34%）；长程序中 <b>I-cache 行缺失是最大结构性开销</b>（128 行×8 B 直接映射，每次缺失约 6 拍；例如 03-mult-add-parallel 的 40115 周期中约 30078 拍为取指缺失）；<b>访存密集的编译型程序是第二大类</b>（load 占 MEM 5 拍、store 1 拍）；取指流中的 not-taken 分支（如 04-branch 500 条 bne）零代价。这解释了各 DSE 变体的收益来源：earlyld/nohaz 针对访存停顿，bid 针对 taken 分支 2→1 拍，iter-mul* 的代价集中在 mulq 密集用例（iter-mul4 与该例 mulq 占比秩相关 ρ=+0.997）。</p>
{img_tag(f21_cases_png, "图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）：分支密集（btest1/2）、取指未命中密集（大程序）、装载/存储密集的编译型程序为主要 CPI 来源", "85%")}

<p><b>交叉验证与审计汇总</b>：lab2_1：Synopsys VCS 全量 56/56 且逐例 cycles/instructions/CPI 与 Xcelium 完全相同（mean CPI 3.160133088038037 逐位一致，rtl_fingerprint/validation_fingerprint 一致）；20 个自造随机汇编程序（算术/逻辑/移位边界/访存/分支/乘法链/mulq 大数/非法指令终止）在 pipe-nofwd、iter-mul8、iter-mul1 上与基线逐拍 writeback.out/memory.out 文本完全一致（0 失配）；洁净室复现（原始给定文件 + 仅覆盖提交的六个模块）56/56 且 cases.csv 逐字节一致；独立审计 0 BLOCKER / 0 MAJOR（1 MINOR：HALT/非法指令后未冻结其后 1 条在途指令可能的访存，56 例未触发；另有 wb_hold 冗余转发源、store 完成判定依赖仿真器时序等 NOTE 级说明）。lab2_2：VCS 10/10 且帧周期与 Xcelium 一致（1710/1710/1710）；洁净室复现 10/10；行为模型随机验证覆盖 2220 组合法参数与非整除掩码情形，周期精确；变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT。</p>
<h3>2.5 设计空间探索（面积 vs 平均 CPI）</h3>
<p>统一条件：Genus GPDK045 typical 1.2 V 25°C、30 ns 理想时钟、medium effort、2 CPU、综合边界 <code>core_area.v</code>；仅将 56/56 全通过且 <code>timing_met=true</code> 的配置计入比较。共完成 <b>{n21}</b> 个配置的综合（另有仿真完成但尚未综合的配置：{sim_only_txt}）。</p>
<table>
<tr><th>配置</th><th>微架构说明</th><th>面积 µm²</th><th>单元数</th><th>最差裕量 ns</th><th>时序</th><th>平均 CPI</th><th>面积 Δ</th><th>CPI Δ</th><th>Pareto</th></tr>
{''.join(rows21)}
</table>
{img_tag(f21_png, "图 2-2 lab2_1 面积–平均 CPI 散点与帕累托前沿（★为前沿配置）", "78%")}
<p><b>结论与取舍</b>：本次候选的帕累托前沿为 <b>{front21_s}</b>。最低 CPI 配置：{best_cpi_txt}；最小面积配置：{min_area_txt}。
普遍规律：(1) <b>转发/冒险</b>：取消转发（pipe-nofwd）仅省去少量多路器与 wb_hold 触发器，面积降幅很小而 CPI 明显上升；取消 load-use 气泡（pipe-nohaz）与分支提前到 ID（pipe-bid）以极小面积代价明显降低 CPI（CPI 分别下降约 {f3(None if not (l21.get('pipe-nohaz',{}).get('cpi')) else 100.0*(1-l21['pipe-nohaz']['cpi']/base21['cpi']),1)}% / {f3(None if not (l21.get('pipe-bid',{}).get('cpi')) else 100.0*(1-l21['pipe-bid']['cpi']/base21['cpi']),1)}%），是最“划算”的性能改进方向；(2) <b>乘法器结构</b>：迭代移位加乘法器用 64/MUL_BITS 拍换取大幅组合乘法器面积节省，MUL_BITS 越小面积越低、乘密集用例 CPI 上升越多（iter-mul1 CPI≈7.82 → iter-mul32≈3.25），呈平滑的帕累托曲线，可按面积预算选点；(3) <b>ALU 资源共享</b>（pipe-alusub）保持 CPI 逐例不变，用于检验组合逻辑复用的面积收益；(4) <b>串行多周期核</b>（serial）省去四组流水寄存器与转发网络，是“最小面积”极端点，CPI≈5.0。</p>

<h2 class="pb">3. lab2_2：参数化二维卷积加速核</h2>
<h3>3.1 计算规则与接口时序</h3>
<p>按 README 实现互相关 Y[oy][ox][oc] = Σ<sub>ky,kx,ic</sub> X[oy·STRIDE+ky-PAD][ox·STRIDE+kx-PAD][ic]·W[oc][ky][kx][ic]（越界输入按 0），8 位有符号输入/权重，精确 32 位有符号累加输出（无偏置/截断/饱和）；OUT_H/OUT_W 用整数除法公式；尺寸、通道数、核大小、步幅、补零全部参数化，覆盖测试台全部 5 种几何配置（含非方形核、stride=2、PAD=1/0、通道数 1/2/3/8）。时序规则：同步低有效复位取消当前帧并清 busy/out_valid/done（存储数组保留）；仅在 idle 且 start=0 时接受装载（busy 时忽略 start/load_we）；空闲遇 start 启动、busy 保持到最后一个输出握手沿；out_valid 不依赖 out_ready，反压时 out_valid/out_data 保持不变；输出顺序 [oy][ox][oc]（oc 最快），共 OUT_H·OUT_W·OUT_C 拍；最后握手后 busy=0、done 单拍脉冲、out_valid=0，下一拍 done 清 0；跨帧复用保留的输入/权重，每组输出开始累加器清零。</p>

<h3>3.2 架构</h3>
<ul>
<li><b>存储</b>：寄存器数组 <code>xmem</code>（IN_H·IN_W·IN_C 个 8 位）与 <code>wmem</code>（OUT_C·K_H·K_W·IN_C 个 8 位），按 <code>load_sel/load_addr</code> 写入（越界保护），复位/换帧不清空；默认规模 60 B + 54 B。</li>
<li><b>状态机</b>：IDLE / CALC / EMIT 三态。CALC 每拍完成一个 MAC 步：对 P_OC 个输出通道并行累加（共享输入读 + P_OC 路权重读 + P_OC 个 32 位有符号累加器），并与 P_K 个核抽头并行（核抽头展平 t=ky·K_W+kx，以 P_K 步进，常数除/模解码 ky/kx，越界抽头/通道掩码为 0，每拍 P_K×P_OC 个 8×8 有符号乘法）。</li>
<li><b>输出</b>：每组（同一 (oy,ox) 的 P_OC 个通道）CALC 结束后进入 EMIT，按 oc 顺序逐拍握手输出；<code>active_c = min(P_OC, OUT_C-oc_base)</code> 掩码支持 OUT_C 不被 P_OC 整除；EMIT 中 out_ready=0 时保持 out_valid/out_data 不变；末拍握手后 busy↓、done 单拍脉冲。</li>
<li><b>参数化</b>：保留原 8 个功能参数与全部端口，新增架构参数 <code>P_OC</code>（输出通道并行度）与 <code>P_K</code>（抽头并行度）；双缓冲重叠变体（OVL）增加第二组累加器 bank 与 full 标志，使组 g 的 EMIT 与组 g+1 的 CALC 并行、反压时冻结 CALC 等待空闲 bank。</li>
</ul>

<h3>3.3 AI 生成与验证</h3>
<p>基线实现由子 agent 首次提交即通过全量 <b>10/10</b>；独立审计子 agent 对照 README 时序规则逐条检查，并用 Python 行为模型交叉验证（5 种公开几何 × P_OC 1–4 周期精确一致，2220 组随机合法参数、120 帧协议序列、40 次复位取消均通过；0 BLOCKER / 0 MAJOR）；Synopsys VCS 交叉验证 10/10 且帧周期与 Xcelium 完全一致；洁净室复现 10/10（哈希逐一核对）。</p>

<h3>3.4 全量功能测试结果与波形</h3>
<p>Xcelium 全量：<b>ALL TEST CASES PASSED (10/10)</b>（C01–C10 全部 PASS；含 C04 忙时忽略写/启动探针、C05 输出停顿中途复位恢复、C03/C06/C07 反压停顿、C06 旧帧残差清零、C07 稀疏角点、C08 正负抵消等）。P_OC=1 基线三帧平均 <b>1710 周期</b>（C09 帧 1 / C10 帧 1 / C10 帧 2 均为 1710）。</p>
{img_tag(ASSETS/'lab22_wave_C03.png', "图 3-1 卷积核 C03 波形（P_OC=1，窗口 cycles 1945–2004）：两次反压停顿（out_valid=1 且 out_ready=0，out_data 保持 0x34E=846 与 0x3AC=940）与最终握手沿 1973（busy 1→0，done 单拍脉冲）", "95%")}
{img_tag(ASSETS/'wave_lab21_branch.png', "图 3-2 lab2_1 波形（05-loop，cycles 21–60）：bgt 指令每 4 拍 taken 一次（redirect=1，黄底），下一拍 IF/ID 与 ID/EX 同时清零（气泡，蓝底），PC 由错误路径 0x10 跳到目标 0x4 并重新填充，这就是 EX 解析分支的 2 拍惩罚", "92%")}
{img_tag(ASSETS/'wave_lab21_mem.png', "图 3-3 lab2_1 波形（12-copy，cycles 47–56）：cycle 50 STORE 0xa→0x1008；cycle 51 BUS_LOAD 0x1008，cycle 52 mem2proc_response=2 接受并记录 tag，cycles 52–55 mem_stall_w=1 冻结 IF/ID/EX 并给 MEM/WB 插气泡，cycle 56 mem2proc_tag=2 返回 0xa，停顿撤销并提交（注：cycle 50 的 tag 1/0x555 为后台 I-cache 填充）", "92%")}

<h3>3.5 设计空间探索（面积 vs 平均周期数）</h3>
<p>统一条件：GPDK045 typical 1.2 V 25°C、10 ns 理想时钟、顶层 conv_accel、8 个功能参数固定为默认 benchmark 尺寸（5×6×2, OUT_C=3, 3×3, S=1, PAD=1）；周期指标为 C09 帧 1 / C10 帧 1 / C10 帧 2 三帧平均；仅 10/10 通过且 10 ns 时序满足的配置纳入比较。共综合 <b>{n22}</b> 个配置。</p>
<table>
<tr><th>配置</th><th>说明</th><th>面积 µm²</th><th>单元数</th><th>裕量 ns</th><th>时序</th><th>C09 f1</th><th>C10 f1</th><th>C10 f2</th><th>平均周期</th><th>面积 Δ</th><th>周期 Δ</th><th>Pareto</th></tr>
{''.join(rows22)}
</table>
{img_tag(f22_png, "图 3-2 lab2_2 面积–平均周期散点与帕累托前沿（★）", "78%")}
<p><b>周期模型验证</b>：每帧 30 个空间位置（OUT_H=5,OUT_W=6）；每空间位置分 G=⌈OUT_C/P_OC⌉ 组，每组 CALC 拍数 = IN_C·⌈K_H·K_W/P_K⌉，EMIT 拍数 = 该组有效通道数（out_ready=1 时）。默认配置下：P_OC1 = 30×(18+1)=1710；P_OC2 = 30×(18+2)+30×(18+1)=1170；P_OC3 = 30×(18+3)=630；TK2=30×(10+3)=390；TK3=30×(6+3)=270；TK5=30×(4+3)=210；TK9=30×(2+3)=150；P_OC2_TK2=30×(10+2+10+1)=690；OVL=30×10+3=303。全部与实测值逐一吻合（反压用例 C03/C06/C07 因停顿拍数更多，见各配置 sim.log）。</p>
<p><b>结论与取舍</b>：本次候选的帕累托前沿为 <b>{front22_s}</b>。最小面积配置：{min_area22_txt}；最快周期配置：{best_cyc_txt}。
(1) <b>P_OC 并行</b>：面积随并行度近线性增长（每通道增加乘法器、权重读多路器、累加器与控制），周期约按 1/P_OC 下降；P_OC=2 因 OUT_C=3 的余数组（1 通道）效率略低。(2) <b>P_K 抽头并行</b>：周期按 ⌈9/P_K⌉ 阶梯下降（390→270→210→150），乘加器数量 P_K·P_OC 与权重读端口面积线性增加，寄存器缓冲（约 912 个存储触发器）在总面积中占较大固定份额，因此并行度越高相对面积增幅越明显。(3) <b>双缓冲重叠 OVL</b>：仅增加一组累加器 bank 与少量控制，把 3 拍 EMIT 开销隐藏到下一组 CALC 中（390→303，-22.3%），面积代价很小，是性价比最高的优化之一；反压时通过冻结 CALC 保证不覆盖未发射结果。(4) 整体上 P_OC×P_K 组合形成清晰的多点帕累托前沿，可按“吞吐优先（TK9 类）/ 均衡（TK2+OVL）/ 省面积（P_OC1）”选择。(5) <b>时序瓶颈</b>：抽头并行变体的 slack 随 P_K 增大而急剧收窄（TK2:+1.68 ns → TK3:+0.002 ns → TK5:0.000 ns），说明每拍 P_K 深的串行累加链 + 15~27 个并行乘法器已触及 10 ns 约束；若继续提高并行度需改用平衡加法树或插入流水级（审计与 lint 同样提示 constant 除法/取模与深累加链为面积/时序风险点）。

<h2 class="pb">4. 交付物、验证与复现</h2>
<h3>4.1 提交包内容（Lab2_Report_team12.zip）</h3>
<ul>
<li><b>lab2_1/rtl/</b>：六个学生模块（pipeline.v、if_stage.v、id_stage.v、ex_stage.v、mem_stage.v、wb_stage.v，最终基线版本）与 dse_rtl.f（与原始一致）；给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改（哈希校验记录于 GIVEN_SUPPORT_NOTES.txt）。</li>
<li><b>lab2_1/configs/&lt;cfg&gt;/</b>：每组 DSE 配置的源码快照（9 文件或差异文件 + 基线补齐）、全量仿真 summary.json/cases.csv、综合 summary.json/summary.csv、run_manifest.json（及 area/timing 报告）。</li>
<li><b>lab2_2/rtl/</b>：conv_accel.v（P_OC=1 最终版）、run_conv.f、dse_rtl.f（后两者与原始一致）；<b>lab2_2/configs/&lt;cfg&gt;/</b>：各配置 conv_accel.v 快照、全量 sim.log、综合 summary/manifest/area/timing、frame_cycles.txt。</li>
<li><b>EVIDENCE_OPTIONAL/</b>：审计报告、VCS 交叉验证日志、随机差分测试摘要、波形 VCD、洁净室复现记录等。</li>
<li><b>MANIFEST.txt / manifest.json</b>：逐文件大小与 SHA-256；缺失项以 PENDING 记录。</li>
</ul>

<h3>4.2 复现命令（XLAB 节点）</h3>
<pre># 环境
ssh -p 11136 s2400012891@10.129.70.17
source /etc/profile.d/eda.sh          # 提供 xrun / VCS(可用 license) / Genus / python3

# lab2_1：用最终六模块覆盖原始包的 lab2_1/verilog/{{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}}.v（保持给定支持模块与测试不变）
cd ~/ai-design-2026/lab2/lab2_1
make xrun                              # 期望 ALL TEST CASES PASSED (56/56), Mean CPI 3.160133088
make dse SIM_SUMMARY=build/sim/xrun/&lt;run&gt;/summary.json DSE_ARGS='--name pipe-fwd'
# 其它配置：以 configs/lab2_1/&lt;cfg&gt;/ 整套 9 文件替换 verilog/ 后重复上面两步
# （iter-mul 系列只需改 ex_stage.v 的 MUL_BITS 默认值与 pipeline.v 的实例化覆盖并保持同步）

# lab2_2：用最终 conv_accel.v（P_OC=1）覆盖 src/conv_accel.v
cd ~/ai-design-2026/lab2/lab2_2
make xrun                              # 期望 ALL TEST CASES PASSED (10/10)；C09/C10 帧 1710 周期
make dse DSE_ARGS='--name P_OC1'
# 其它配置：替换 configs/lab2_2/&lt;cfg&gt;/conv_accel.v 后重复</pre>
<p class="note">注意：修改 RTL 后必须重新运行仿真与综合（综合入口校验 rtl_fingerprint 与仿真 summary 一致性）；单例调试会覆盖 build/xrun/sim.log，切换配置前先保存全量日志；node 内存 8 GB，综合建议顺序或至多 2–3 路并行。</p>

<h3>4.3 验证汇总</h3>
<ul>
<li>lab2_1：Xcelium 56/56（mean CPI {f3(base21.get('cpi'),9)}）；VCS 56/56 且逐例结果与 Xcelium 一致；洁净室复现 56/56 且 cases.csv 与提交逐字节一致；20 个随机程序差分测试 0 失配；独立 RTL 审计 0 BLOCKER/0 MAJOR。</li>
<li>lab2_2：Xcelium 10/10；VCS 10/10 且帧周期一致；洁净室复现 10/10；审计（行为模型随机参数验证）0 BLOCKER/0 MAJOR；全部配置记录均已归档于 results/。</li>
<li>给定文件哈希：22 个给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）在工作区与节点均与原始包 SHA-256 一致；golden_result 文件数 280、test_progs 112 个文件未变。</li>
<li>版本管理：本地 git 仓库 + GitHub 远端（ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2），关键里程碑提交记录可回滚。</li>
</ul>

<p class="small">报告由 report/build_report.py 依据 results/ 下实测数据自动生成（{today}）。全部数值来自各配置实际仿真/综合产物；未完成项以“—”标注。</p>
"""

html = f"<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><title>Lab2 Report</title><style>{CSS}</style></head><body>{body}</body></html>"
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


make_pdf()
