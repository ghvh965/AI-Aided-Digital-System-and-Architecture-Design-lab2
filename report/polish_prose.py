#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply a hand-written prose polish pass to report/build_report.py (de-AI-tone rewrite)."""
from pathlib import Path

p = Path(__file__).resolve().parent / "build_report.py"
s = p.read_text(encoding="utf-8")

pairs = []

# 1) 概述 para1
pairs.append((
"<p>本实验完成 Lab 2 的两部分内容：<b>lab2_1</b>：用 AI 实现 Alpha 教学指令子集的 5 级流水 CPU（if/id/ex/mem/wb/pipeline 六个模块，56 个公开测试程序全量通过）；<b>lab2_2</b>：参数化二维卷积加速核（输出驻留寄存器缓冲 + 参数化并行 MAC 阵列，10 个公开测试用例全量通过）。在功能实现之外，两部分均按统一约束（lab2_1: 30 ns 理想时钟；lab2_2: 10 ns 理想时钟；GPDK045 typical 1.2 V 25°C，Genus medium effort）完成设计空间探索（DSE），给出面积-性能帕累托前沿及取舍分析。</p>",
"<p>Lab 2 分两部分：一个是 lab2_1，要实现 Alpha 教学指令子集上的 5 级流水 CPU（if/id/ex/mem/wb/pipeline 六个模块）；另一个是 lab2_2，写一个参数化的二维卷积加速核。两部分都用公开测试做了全量验证：CPU 56 个程序全过，卷积核 10 个用例全过。功能之外，我们还按统一约束（lab2_1 用 30 ns 理想时钟，lab2_2 用 10 ns 理想时钟；GPDK045 典型角 1.2 V、25°C；Genus medium effort）做了设计空间探索，测出面积和性能，并整理了帕累托前沿与取舍分析。</p>"
))

# 2) 概述 para2
pairs.append((
"<p><b>AI 工作流</b>：本机 Qoder Agent 编写/审查 RTL 与脚本 → scp 同步至 XLAB 节点 → Cadence Xcelium（主仿真器）逐例运行并对照 golden 提交记录/内存/终止状态 → 失败时解析 commit.diff、pipeline.out 与内存总线监视定位根因并迭代修复 → Synopsys VCS 交叉验证与洁净室复现 → Cadence Genus 综合测量面积/时序 → 多子 agent 并行探索微架构与参数变体（流水线转发/停顿、分支解析阶段、提前访存、迭代乘法器位宽扫描、ALU 资源共享；卷积核输出通道并行度 P_OC × 核抽头并行度 P_K × 双缓冲重叠）。全程使用 git 管理（本地仓库 + GitHub 远端，LF 规范），关键里程碑提交。</p>",
"<p>整个实现过程基本由本机上的 Qoder Agent 完成：写 RTL 和脚本，用 scp 同步到 XLAB 节点，跑 Cadence Xcelium 对照 golden 的提交记录、内存和终止状态；哪里报错就去翻 commit.diff、pipeline.out，必要时给 testbench 插桩盯内存总线，找到根因再改，改完重测。跑通之后又做了几件事：用 Synopsys VCS 独立复测，用原始包做洁净室复现，用 Cadence Genus 综合量面积和时序；同时并行派了一批子 agent 去做微架构变体和卷积核参数扫描（流水线转发与停顿、分支解析阶段、提前访存、迭代乘法器位宽、ALU 资源共享，以及卷积核的 P_OC×P_K 并行与双缓冲重叠）。代码全程用 git 管理，本地仓库同步推送到 GitHub，关键节点都有提交记录。</p>"
))

# 3) 概述 para3
pairs.append((
"<p><b>合规性</b>：未修改任何给定支持模块（regfile.v / icache.v / cachemem.v）、sys_defs.vh、testbench、mem.v、run/dse 脚本或 golden_result；节点与工作区 22 个给定文件的 SHA-256 与原始包逐一比对一致；lab2_1/lab2_2 均通过洁净室复现（仅覆盖提交模块到原始包，结果与提交一致）。</p>",
"<p>给定文件一个都没改：regfile.v、icache.v、cachemem.v、sys_defs.vh、testbench、mem.v、run/dse 脚本和 golden_result 全部保持原样，节点与工作区里的给定文件逐个做了 SHA-256 比对；两个实验都通过洁净室复现确认过：把提交的模块覆盖回原始包，测试结果、周期数、面积都与提交一致。</p>"
))

# 4) 2.1 paragraph
pairs.append((
"<p>实现指令以 sys_defs.vh 与测试程序为准（32 位指令、64 位数据、32×64 位寄存器，r31 恒读 0）：整数加减/逻辑/移位/乘法/比较（INTA: addq/subq/cmpult/cmpeq/cmpule/cmplt/cmple；INTL: and/bic/bis/ornot/xor/eqv；INTS: srl/sll/sra；INTM: mulq），访存 LDA/LDQ/STQ，条件分支（blbc/beq/blt/ble/blbs/bne/bge/bgt），BR/BSR 与 JSR 组（jmp/jsr/ret），call_pal 0x555 = HALT、其余 PAL/未知编码 = 非法指令。关键编码细节（用随包 gas-alpha 汇编矩阵实验逐条确认）：ALU literal = IR[20:13] 零扩展 8 位；访存位移 = IR[15:0] 符号扩展 16 位；分支位移 = sext21(IR[20:0])&lt;&lt;2，目标 = NPC + 位移（NPC=PC+4）；<b>0x1a 组（JSR/JMP/RET）统一语义</b>：目标 = Rb 寄存器值，当 Ra≠r31 时把链接值 NPC 写入 Ra（fn 位不改变行为）；BR/BSR 同样在 Ra≠r31 时写链接。指令字在 64 位存储字中按 PC[2] 选取高/低 32 位。</p>",
"<p>要实现的指令以 sys_defs.vh 和 56 个测试程序为准：指令长 32 位，数据与地址 64 位，32 个 64 位寄存器，r31 恒读 0。覆盖范围包括整数加减、逻辑、移位、乘法、比较（INTA: addq/subq/cmpult/cmpeq/cmpule/cmplt/cmple；INTL: and/bic/bis/ornot/xor/eqv；INTS: srl/sll/sra；INTM: mulq），访存 LDA/LDQ/STQ，条件分支（blbc/beq/blt/ble/blbs/bne/bge/bgt），BR/BSR 和 JSR 组（jmp/jsr/ret），call_pal 0x555 作为 HALT，其余 PAL 及未知编码按非法指令处理。几个容易搞错的编码细节是用包里的 gas-alpha 汇编器逐条试出来的：ALU literal 取 IR[20:13] 零扩展 8 位，访存位移取 IR[15:0] 符号扩展 16 位，分支位移是 sext21(IR[20:0])&lt;&lt;2、目标为 NPC+位移（NPC=PC+4）。0x1a 组（JSR/JMP/RET）的规则比较特别：目标取 Rb 寄存器值，Ra 不是 r31 时要把链接值 NPC 写入 Ra，fn 位本身不影响行为；BR/BSR 同样在 Ra≠r31 时写链接。指令字在 64 位存储字里，按 PC[2] 选高半或低半。</p>"
))

# 5) 2.3 intro
pairs.append((
"<p>首版 RTL 直接编译运行全量 56 例，<b>39 例通过、17 例失败</b>（现象分三类：非法指令误报、仿真 $fatal 地址越界、提交轨迹不一致）。通过对照 golden 指令流解码（把 pipeline.out 的 WB 级 IR 序列与 golden PC 序列对应指令字逐条比对）、VCS 写回轨迹值比对、以及临时插桩 testbench 监视内存总线事务，定位并修复了 4 个根因：</p>",
"<p>第一版 RTL 编过之后跑全量 56 例，结果是 39 过 17 挂。失败现象大致三类：有的用例报非法指令，有的直接触发 testbench 的 $fatal（访存地址越界），还有的是提交轨迹对不上。排查手段主要是三种：把 pipeline.out 里 WB 级每条 IR 解出来，跟 golden 的 PC 序列对应指令字逐个比对；用 VCS 的写回轨迹看寄存器值差异；再就是复制一份 testbench 加打印，盯住内存总线上的每笔事务。最后确认了 4 个根因并逐一修掉，通过数从 39 一路走到 56：</p>"
))

# 6) 2.3 closing
pairs.append((
"<p>达到 56/56 后另行完成：Synopsys VCS 全量复测（mean CPI 与 Xcelium 每一位一致{f\"，见 results/lab2_1/sim_pipe-fwd_vcs\" if pvcs else \"\"}）；20 个随机汇编程序（算术/逻辑/移位/访存/分支/乘法链/非法指令边界）在基线与 3 个变体上逐拍差分（writeback.out / memory.out 文本完全一致，0 失配）；独立子 agent 逐条对照规范的 RTL 审计（0 BLOCKER / 0 MAJOR）；洁净室复现（52+ 文件哈希校验、56/56、CPI 精确一致）。</p>",
"<p>56/56 全过之后，我们又补了几轮交叉验证。VCS 上重跑全量，mean CPI 和 Xcelium 每一位都对得上{f\"（记录在 results/lab2_1/sim_pipe-fwd_vcs）\" if pvcs else \"\"}；另外自造了 20 个随机汇编程序（算术、逻辑、移位边界、访存、分支、乘法链、非法指令收尾都覆盖），在基线和三个变体上做逐拍差分，writeback.out 和 memory.out 文本完全一致、零失配；还派了独立子 agent 对着规范逐条审 RTL，没有 blocker 和 major 问题；最后用原始包做洁净室复现，哈希、56/56、CPI 全部精确一致。</p>"
))

# 7) 2.4 CPI structure analysis
pairs.append((
"<p><b>CPI 结构分析</b>（详见 results 下笔记 lab21_case_cpi_analysis）：等权平均下短程序的固定流水开销权重很大（如 00-halt/halt 单条 HALT 指令 CPI=10，前 10 个高 CPI 用例贡献 mean CPI 的约 34%）；长程序中 <b>I-cache 行缺失是最大结构性开销</b>（128 行×8 B 直接映射，每次缺失约 6 拍；例如 03-mult-add-parallel 的 40115 周期中约 30078 拍为取指缺失）；<b>访存密集的编译型程序是第二大类</b>（load 占 MEM 5 拍、store 1 拍）；取指流中的 not-taken 分支（如 04-branch 500 条 bne）零代价。这解释了各 DSE 变体的收益来源：earlyld/nohaz 针对访存停顿，bid 针对 taken 分支 2→1 拍，iter-mul* 的代价集中在 mulq 密集用例（iter-mul4 与该例 mulq 占比秩相关 ρ=+0.997）。</p>",
"<p>逐例看 CPI 的构成（详细数据在 report/notes/lab21_case_cpi_analysis.md），有几个现象比较直观。56 个用例等权平均，短程序的固定开销会被放大得很厉害：00-halt 和 halt 只有一条 HALT 指令，CPI 就是 10；排在前面的 10 个高 CPI 用例吃掉了 mean CPI 的大约三分之一。长程序里最大的结构性开销来自 I-cache：128 行、每行 8 字节的直接映射 cache，每次缺失大约多花 6 拍，像 03-mult-add-parallel 总共 40115 拍，其中约 30078 拍都在等取指。排第二的是访存，load 要在 MEM 级占 5 拍、store 占 1 拍，编译出来的程序里 ldq/stq 又特别多。反倒是顺序执行的 not-taken 分支（比如 04-branch 里 500 条 bne）完全不花钱。后面 DSE 变体各自的收益也就对得上了：earlyld 和 nohaz 省的是访存停顿，bid 省的是 taken 分支那一拍，iter-mul* 的损失则集中在 mulq 多的用例上（iter-mul4 的 CPI 增量与 mulq 占比的秩相关系数达到 0.997）。</p>"
))

# 8) 2.5 conclusion
pairs.append((
"<p><b>结论与取舍</b>：本次候选的帕累托前沿为 <b>{front21_s}</b>。最低 CPI 配置：{best_cpi_txt}；最小面积配置：{min_area_txt}。\n普遍规律：(1) <b>转发/冒险</b>：取消转发（pipe-nofwd）仅省去少量多路器与 wb_hold 触发器，面积降幅很小而 CPI 明显上升；取消 load-use 气泡（pipe-nohaz）与分支提前到 ID（pipe-bid）以极小面积代价明显降低 CPI（CPI 分别下降约 {f3(None if not (l21.get('pipe-nohaz',{}).get('cpi')) else 100.0*(1-l21['pipe-nohaz']['cpi']/base21['cpi']),1)}% / {f3(None if not (l21.get('pipe-bid',{}).get('cpi')) else 100.0*(1-l21['pipe-bid']['cpi']/base21['cpi']),1)}%），是最“划算”的性能改进方向；(2) <b>乘法器结构</b>：迭代移位加乘法器用 64/MUL_BITS 拍换取大幅组合乘法器面积节省，MUL_BITS 越小面积越低、乘密集用例 CPI 上升越多（iter-mul1 CPI≈7.82 → iter-mul32≈3.25），呈平滑的帕累托曲线，可按面积预算选点；(3) <b>ALU 资源共享</b>（pipe-alusub）保持 CPI 逐例不变，用于检验组合逻辑复用的面积收益；(4) <b>串行多周期核</b>（serial）省去四组流水寄存器与转发网络，是“最小面积”极端点，CPI≈5.0。</p>",
"<p>这次实测下来，lab2_1 候选里的帕累托前沿是 <b>{front21_s}</b>；CPI 最低的是 {best_cpi_txt}，面积最小的是 {min_area_txt}。几类改法的效果差异挺明显。去掉转发（pipe-nofwd）只省下一点多路器和 wb_hold 的触发器，面积变化不大，CPI 却涨了一截；相反，摘掉 load-use 气泡（pipe-nohaz）和把分支提前到 ID 解析（pipe-bid）几乎不增加面积，CPI 分别降了约 {f3(None if not (l21.get('pipe-nohaz',{}).get('cpi')) else 100.0*(1-l21['pipe-nohaz']['cpi']/base21['cpi']),1)}% 和 {f3(None if not (l21.get('pipe-bid',{}).get('cpi')) else 100.0*(1-l21['pipe-bid']['cpi']/base21['cpi']),1)}%，性价比最高。迭代乘法器的规律很干净：用 64/MUL_BITS 拍换掉组合乘法器，MUL_BITS 越小面积越省、mulq 密集用例越慢（iter-mul1 的 CPI 约 7.82，iter-mul32 约 3.25），在面积-性能图上近似一条平滑曲线，按面积预算挑点就行。pipe-alusub 只改 ALU 结构，56 例的周期数一个没变，适合做零性能代价的面积优化。serial 去掉流水寄存器和转发网络，是面积最小的一端，不过 CPI 到了 5.0 左右。整体看，寄存器文件加 icache 的存储占了面积的大头（约 82%），只靠改数据通路和控制逻辑，面积能压的空间其实只有百分之几。</p>"
))

# 9) 3.1 paragraph -> two paragraphs
pairs.append((
"<p>按 README 实现互相关 Y[oy][ox][oc] = Σ<sub>ky,kx,ic</sub> X[oy·STRIDE+ky-PAD][ox·STRIDE+kx-PAD][ic]·W[oc][ky][kx][ic]（越界输入按 0），8 位有符号输入/权重，精确 32 位有符号累加输出（无偏置/截断/饱和）；OUT_H/OUT_W 用整数除法公式；尺寸、通道数、核大小、步幅、补零全部参数化，覆盖测试台全部 5 种几何配置（含非方形核、stride=2、PAD=1/0、通道数 1/2/3/8）。时序规则：同步低有效复位取消当前帧并清 busy/out_valid/done（存储数组保留）；仅在 idle 且 start=0 时接受装载（busy 时忽略 start/load_we）；空闲遇 start 启动、busy 保持到最后一个输出握手沿；out_valid 不依赖 out_ready，反压时 out_valid/out_data 保持不变；输出顺序 [oy][ox][oc]（oc 最快），共 OUT_H·OUT_W·OUT_C 拍；最后握手后 busy=0、done 单拍脉冲、out_valid=0，下一拍 done 清 0；跨帧复用保留的输入/权重，每组输出开始累加器清零。</p>",
"<p>卷积按 README 的互相关定义实现（核不翻转）：Y[oy][ox][oc] = Σ<sub>ky,kx,ic</sub> X[oy·STRIDE+ky-PAD][ox·STRIDE+kx-PAD][ic]·W[oc][ky][kx][ic]，越界输入当 0。输入、权重是 8 位有符号数，输出是精确的 32 位有符号累加结果，不做偏置、截断或饱和。OUT_H、OUT_W 按整数除法公式计算。尺寸、通道数、核大小、步幅、补零全都是参数，公开测试里的 5 种几何配置（含非方形核、stride=2、PAD 0/1、通道数 1/2/3/8）都能直接实例化。</p>\n<p>时序上严格照 README 第 2 节实现：同步低有效复位会取消当前帧并清掉 busy/out_valid/done，存储内容不动；只有在空闲且 start=0 时才接受装载，busy 期间的 start 和 load_we 一律忽略；空闲时采到 start 启动，busy 一直保持到最后一个输出握手沿；out_valid 不依赖 out_ready，下游不接收时 out_valid 和 out_data 都要稳住；输出按 [oy][ox][oc] 顺序，oc 最快，一帧恰好 OUT_H·OUT_W·OUT_C 拍；最后一拍握手后 busy 拉低、done 只拉高一拍、out_valid 拉低，下一拍 done 归零。换帧不用复位，输入和权重保留在上一次的地址里，每个输出组开始累加前把累加器清零。</p>"
))

# 10) 3.3 paragraph
pairs.append((
"<p>基线实现由子 agent 首次提交即通过全量 <b>10/10</b>；独立审计子 agent 对照 README 时序规则逐条检查，并用 Python 行为模型交叉验证（5 种公开几何 × P_OC 1–4 周期精确一致，2220 组随机合法参数、120 帧协议序列、40 次复位取消均通过；0 BLOCKER / 0 MAJOR）；Synopsys VCS 交叉验证 10/10 且帧周期与 Xcelium 完全一致；洁净室复现 10/10（哈希逐一核对）。</p>",
"<p>卷积核的基线实现是交给一个子 agent 写的，第一次提交就过了全量 10/10。之后又安排了一个独立子 agent 对照 README 的时序规则逐条审，并写 Python 行为模型跟 RTL 交叉验证：5 种公开几何在 P_OC 1–4 下周期数逐一吻合，另外跑了 2220 组合法随机参数、120 帧带反压/探针的协议序列和 40 次复位取消，全部通过，没有 blocker 或 major 问题。Synopsys VCS 上复测同样 10/10，帧周期与 Xcelium 一致；洁净室复现 10/10，文件哈希逐一核对无误。</p>"
))

# 11) 3.5 conclusion (fixes the TK2 slack number too)
pairs.append((
"<p><b>结论与取舍</b>：本次候选的帕累托前沿为 <b>{front22_s}</b>。最小面积配置：{min_area22_txt}；最快周期配置：{best_cyc_txt}。\n(1) <b>P_OC 并行</b>：面积随并行度近线性增长（每通道增加乘法器、权重读多路器、累加器与控制），周期约按 1/P_OC 下降；P_OC=2 因 OUT_C=3 的余数组（1 通道）效率略低。(2) <b>P_K 抽头并行</b>：周期按 ⌈9/P_K⌉ 阶梯下降（390→270→210→150），乘加器数量 P_K·P_OC 与权重读端口面积线性增加，寄存器缓冲（约 912 个存储触发器）在总面积中占较大固定份额，因此并行度越高相对面积增幅越明显。(3) <b>双缓冲重叠 OVL</b>：仅增加一组累加器 bank 与少量控制，把 3 拍 EMIT 开销隐藏到下一组 CALC 中（390→303，-22.3%），面积代价很小，是性价比最高的优化之一；反压时通过冻结 CALC 保证不覆盖未发射结果。(4) 整体上 P_OC×P_K 组合形成清晰的多点帕累托前沿，可按“吞吐优先（TK9 类）/ 均衡（TK2+OVL）/ 省面积（P_OC1）”选择。(5) <b>时序瓶颈</b>：抽头并行变体的 slack 随 P_K 增大而急剧收窄（TK2:+1.68 ns → TK3:+0.002 ns → TK5:0.000 ns），说明每拍 P_K 深的串行累加链 + 15~27 个并行乘法器已触及 10 ns 约束；若继续提高并行度需改用平衡加法树或插入流水级（审计与 lint 同样提示 constant 除法/取模与深累加链为面积/时序风险点）。</p>",
"<p>lab2_2 这组候选的帕累托前沿是 <b>{front22_s}</b>，面积最小的是 {min_area22_txt}，速度最快的是 {best_cyc_txt}。从数据里能看出几条规律。P_OC 并行基本是线性的：每加一路大约多 1974 µm²，周期大致按 1/P_OC 往下走；P_OC=2 略亏，因为 OUT_C=3 除不尽，余下那一组只有 1 个通道在干活。P_K 抽头并行把周期从 390 按 ⌈9/P_K⌉ 阶梯压到 270、210、150，代价是乘法器和权重读端口成倍增加，而且每拍 P_K 深的串行累加链让时序余量迅速变薄：P_OC3 还有 2.273 ns，TK2 只剩 0.521 ns，TK3 是 0.002 ns，TK5/TK9 直接 0.000 ns。双缓冲重叠（OVL）是这组实验里最划算的一步：只多了一组累加器 bank 和少量控制，就把 3 拍 EMIT 藏进下一组 CALC，周期从 390 降到 303（−22.3%），面积只涨 10%。实际选型可以按场景来：面积紧就选 P_OC1/P_OC2，要均衡选 TK2+OVL，追求吞吐再看 TK3/TK5；P_K≥3 后串行累加链已经顶到 10 ns 的边，想继续提速得把加法树改平衡或插流水级。</p>"
))

n = 0
for old, new in pairs:
    if old in s:
        s = s.replace(old, new)
        n += 1
    else:
        print("MISS:", old[:60].replace("\n", " "))
p.write_text(s, encoding="utf-8")
print(f"applied {n}/{len(pairs)} replacements; bytes={len(s)}")
