# lab2_1 DSE 结果与 Pareto 分析：CPU 面积 vs 平均 CPI

> 数据快照：2026-12-16 21:12（CST，UTC+8）。只读分析本地 `results/lab2_1/` 与 `configs/lab2_1/`；未运行 git、未修改任何 lab/result 文件。已合成且通过准入的配置 8 个；其余 5 个配置的 DSE 结果待补（见 §2.2）。唯一写入的文件为本 note。

## 1. 方法

### 1.1 固定综合条件

- 工具/库：Cadence Genus 19.17-s144_1，GPDK045 工艺（Genus 报告中的库名为 `aiarch_lab2_1`，typical corner，1.2 V，25 °C）。
- 顶层与边界：`core_area`（映射后 `mapped_top = core_area`）；面积口径为 CPU 硬件，包含实际用到的寄存器堆与 cache 逻辑，不含外部存储模型与阶段调试引脚。
- 约束：30 ns 理想时钟，输入/输出延迟各 1 ns，输入 transition 0.1 ns，输出负载 0.01 pF；综合 effort = medium，max_cpus = 2，不进行功耗分析；面积单位 µm²。
- 数据一致性：所有 DSE 配置的 `run_manifest.json` 共享同一组 `constraint_sha256`、`wrapper_sha256`、`synthesis_script_sha256`、`library_sha256` 与 `comparison_fingerprint`，各配置在同一综合口径下比较。

### 1.2 准入规则与统计口径

- 准入条件：`status == "ok"`、`functional_test == "passed_56_of_56"`（56/56 全部通过）、`timing_met == true`、`eligible == true` 且 `eligibility_reasons` 为空。
- `mean_cpi` 优先取 `dse_<cfg>/summary.json` 的 `mean_cpi`；若缺失才回退到 `sim_<cfg>/summary.json`。本快照 8 个已合成配置均直接带有 `mean_cpi`。
- `mean_cpi` 是 56 个用例 CPI 的等权算术平均，而非总周期/总指令数：基线 `pipe-fwd` 的 56 例逐例 CPI 均值 = 3.160133088（与 `summary.json` 一致），而 `sum(cycles)/sum(instructions) = 509943/169659 = 3.005694`。后文同时给出总周期变化，避免混淆两种口径。
- 全部 13 个配置的 `sim_<cfg>/summary.json` 均为 `test_count = 56`、`all_passed = true`、`eligible_for_comparison = true`；`sim_pipe-fwd_vcs` 是基线的 VCS 交叉复核（mean CPI 同为 3.160133088），不重复计为独立配置。

### 1.3 Pareto 前沿与膝点定义

- 双目标最小化：面积 \(A\)（µm²）与平均 CPI \(C\)（均越小越好）；仅使用已合成且 eligible 的配置。
- 支配关系：若配置 \(y\) 满足 \(A_y \le A_x\)、\(C_y \le C_x\)，且至少一个不等式严格成立，则称 \(y\) 支配 \(x\)。不被任何其他 eligible 配置支配的点构成 Pareto 前沿。
- 膝点（knee）：对前沿点的面积、CPI 分别做 min-max 归一化到 [0,1]，计算其到理想点（最小面积，最小 CPI）的欧氏距离及归一化折线的转角；距离最小或转角最大的前沿点定义为几何膝点。另给出“相对基线等权百分比收益”的工程加权口径作为对照。

## 2. 已合成配置总表与待补清单

### 2.1 已合成并通过准入的配置（8 个）

按面积升序；面积相对基线与 CPI 相对基线均由 JSON 原始值重算（百分比保留 2 位小数）。

| 配置 | 面积 (µm²) | cells | worst slack (ns) | timing_met | eligible | mean CPI | 面积 vs 基线 | CPI vs 基线 |
|---|---:|---:|---:|:---:|:---:|---:|---:|---:|
| iter-mul1 | 141910.848 | 31388 | 19.352 | true | true | 7.817824854 | -5.70% | +147.39% |
| iter-mul8 | 144848.474 | 32208 | 19.354 | true | true | 3.630777736 | -3.75% | +14.89% |
| serial | 145943.806 | 32544 | 17.571 | true | true | 4.996969954 | -3.02% | +58.13% |
| pipe-alusub | 147743.906 | 32774 | 19.194 | true | true | 3.160133088 | -1.83% | 0.00% |
| pipe-nofwd | 148890.615 | 33604 | 19.931 | true | true | 3.545850784 | -1.06% | +12.21% |
| pipe-bid | 150440.969 | 34239 | 11.773 | true | true | 3.056454164 | -0.03% | -3.28% |
| pipe-nohaz | 150444.150 | 34254 | 18.916 | true | true | 3.097329666 | -0.03% | -1.99% |
| pipe-fwd（基线） | 150491.320 | 34294 | 18.944 | true | true | 3.160133088 | 0.00% | 0.00% |

- 8 个配置均满足 `functional_test = passed_56_of_56`、`timing_met = true`、`eligible = true`、`eligibility_reasons = []`。
- 最差 slack 为 19.931 ns（pipe-nofwd），最小裕量出现在 pipe-bid 的 11.773 ns；所有配置在 30 ns 时钟下均 MET。
- 与基线几乎相同的面积差（pipe-bid −50.351 µm²、−0.03%；pipe-nohaz −47.170 µm²、−0.03%）数值很小，解读时应考虑综合运行的少量波动；但 pipe-bid 的 CPI 降幅（−3.28%）明显，不仅是数值噪声。

### 2.2 仍待补的配置（5 个，均标记“待补”）

以下配置的**仿真**汇总已存在且 56/56 通过，但本地尚无完整 DSE `summary.json`（iter-mul16、pipe-earlyld 仅有 `run_manifest.json`，其余尚无 `dse_*` 目录），因此不进入总表与 Pareto 计算。

| 配置 | DSE 合成状态 | 本地 DSE 痕迹 | 已知仿真 mean CPI（56/56） | 仿真 CPI vs 基线 |
|---|---|---|---:|---:|
| iter-mul2 | 待补 | 尚无 dse 目录 | 5.425226501 | +71.68% |
| iter-mul4 | 待补 | 尚无 dse 目录 | 4.228927324 | +33.82% |
| iter-mul16 | 待补 | 仅 `run_manifest.json`（created_utc 20261216T130718Z） | 3.347305581 | +5.92% |
| iter-mul32 | 待补 | 尚无 dse 目录 | 3.254401350 | +2.98% |
| pipe-earlyld | 待补 | 仅 `run_manifest.json`（created_utc 20261216T130955Z） | 2.966699148 | -6.12% |

> 待补配置的仿真 CPI 仅用于 §4 的趋势讨论，不作为已合成 DSE 数据点，也不参与 Pareto 支配判断；待其综合完成后应重新计算前沿。

## 3. Pareto 前沿与支配关系

### 3.1 前沿成员（按面积升序）

| 前沿点 | 面积 (µm²) | mean CPI | 面积 vs 基线 | CPI vs 基线 |
|---|---:|---:|---:|---:|
| iter-mul1 | 141910.848 | 7.817824854 | -5.70% | +147.39% |
| iter-mul8 | 144848.474 | 3.630777736 | -3.75% | +14.89% |
| pipe-alusub | 147743.906 | 3.160133088 | -1.83% | 0.00% |
| pipe-bid | 150440.969 | 3.056454164 | -0.03% | -3.28% |

Pareto 前沿共 4 个成员：**iter-mul1、iter-mul8、pipe-alusub、pipe-bid**。

### 3.2 相邻前沿点的边际权衡

Δ 均为“后一点相对前一点”；面积% 与 CPI% 以前一点为分母；边际斜率 = |ΔCPI|/Δ面积。

| 前沿区间 | Δ面积 (µm²) | Δ面积% | ΔCPI | ΔCPI% | \|ΔCPI\|/Δ面积 (10⁻³ CPI/µm²) | 每降 0.01 CPI 需增面积 (µm²) |
|---|---:|---:|---:|---:|---:|---:|
| iter-mul1 → iter-mul8 | +2937.626 | +2.07% | -4.187047117 | -53.56% | 1.4253 | 7.02 |
| iter-mul8 → pipe-alusub | +2895.432 | +2.00% | -0.470644648 | -12.96% | 0.1625 | 61.52 |
| pipe-alusub → pipe-bid | +2697.063 | +1.83% | -0.103678924 | -3.28% | 0.0384 | 260.14 |

- 从最小面积点 iter-mul1 出发，仅增加 2.07% 面积到 iter-mul8，就把 mean CPI 从 7.8178 降到 3.6308（−53.56%），是整条前沿上 CPI 改善/面积代价最高的一段。
- 继续向右，单位面积换取的 CPI 降幅迅速衰减：每降 0.01 CPI 所需面积从 7.02 µm² 升至 61.52 µm²，再到 260.14 µm²，边际收益递减明显。

### 3.3 被支配配置及支配关系

| 被支配配置 | 支配它的配置 | 面积差（支配者 − 被支配者，µm²） | CPI 差（支配者 − 被支配者） |
|---|---|---:|---:|
| pipe-fwd（基线） | pipe-alusub | -2747.414 | 0.000000000（CPI 相同） |
| pipe-fwd（基线） | pipe-nohaz | -47.170 | -0.062803422 |
| pipe-fwd（基线） | pipe-bid | -50.351 | -0.103678924 |
| pipe-nofwd | pipe-alusub | -1146.709 | -0.385717696 |
| pipe-nohaz | pipe-bid | -3.181 | -0.040875502 |
| serial | iter-mul8 | -1095.332 | -1.366192218 |

- 基线 `pipe-fwd` 不在前沿：`pipe-alusub` 在 CPI 完全不变时面积少 2747.414 µm²；`pipe-nohaz`、`pipe-bid` 更是在面积略小的情况下同时降低了 CPI。
- `pipe-nofwd` 被 `pipe-alusub` 严格支配（面积 147743.906 < 148890.615，CPI 3.160133 < 3.545851）；`pipe-nohaz` 被 `pipe-bid` 支配（面积少 3.181 µm²、CPI 低 0.040876），3.181 µm² 仅相当于总面积的 0.002%，可视为面积持平，但 pipe-bid 的 CPI 显著更优。
- `serial` 被 `iter-mul8` 支配（面积少 1095.332 µm²，CPI 低 1.366192），即非流水线方案在本面积口径下既不是最小面积，也不是最低 CPI。

### 3.4 Pareto 膝点

对 4 个前沿点做 min-max 归一化（面积极差 8530.121 µm²，CPI 极差 4.761371）：

| 前沿点 | 归一化面积 x | 归一化 CPI y | 到理想点 (0,0) 距离 | 到弦 x+y=1 的垂直距离 | 折线转角 |
|---|---:|---:|---:|---:|---:|
| iter-mul1 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | — |
| iter-mul8 | 0.3444 | 0.1206 | 0.3649 | 0.3783 | 52.38° |
| pipe-alusub | 0.6838 | 0.0218 | 0.6842 | 0.2082 | 12.30° |
| pipe-bid | 1.0000 | 0.0000 | 1.0000 | 0.0000 | — |

- **按归一化几何定义，Pareto 膝点是 `iter-mul8`**：它到理想点最近（0.3649），远离两端点连线最多（0.3783），且折线转角最大（52.38°）。
- 若改用“相对基线的等权百分比收益”（面积节省% + CPI 降低%）作为工程加权口径：pipe-bid 为 +3.31、pipe-alusub 为 +1.83、iter-mul8 为 −11.14、iter-mul1 为 −141.69；按该口径，`pipe-bid` 是综合首选（详见 §4.6）。

## 4. 分析与讨论

### 4.1 面积结构：cache/寄存器堆主导，差异集中在 EX 与流水线胶合逻辑

- 在提供 `area.rpt` 的 `iter-mul1`、`iter-mul8`、`pipe-alusub` 中，`cachemem_0` 均为 101642.494 µm²，`id_stage_0`（内含 regfile 21475.163 µm²）均为 21652.499 µm²，两者合计 **123294.993 µm²，占基线总面积的 81.93%**；这部分在所有流水线配置中基本相同，是总面积的固定大头。
- 基线 `dse_pipe-fwd/` 无 `area.rpt`。由于 `pipe-alusub` 与基线仅 EX 级不同，可用面积差反推基线 EX 面积：150491.320 − 147743.906 + 14863.859 = **17611.273 µm²**；其余流水线/MEM/IF/WB 胶合逻辑约 9585.054 µm²。

| 配置 | EX 级面积 (µm²) | 相对基线推导 EX 的节省 | 占推导基线 EX 的比例 | 备注 |
|---|---:|---:|---:|---|
| pipe-fwd（基线） | 17611.273（推导） | 0 | 0% | 无 area.rpt；按同源 cache/id 与不变胶合逻辑反推 |
| pipe-alusub | 14863.859 | -2747.414 | -15.60% | ex_stage 单独成组，报告值 |
| iter-mul8 | 11963.673 | -5647.600 | -32.07% | ex_stage_MUL_BITS8，报告值 |
| iter-mul1 | 9026.047 | -8585.226 | -48.75% | ex_stage_MUL_BITS1，报告值 |

- `serial` 自带 `area.rpt`：cache 101643.537 + id_stage 21646.907 = 123290.444 µm²，占其总面积的 **84.48%**；其余全部逻辑（EX、流水/状态寄存器、MEM、控制）约 22653.362 µm²，比基线同口径 27196.327 µm² 仅少约 4543 µm²（总面积少 4547.514 µm²）。

### 4.2 迭代乘法器（iter-mul*）：面积近似随 MUL_BITS 线性增长，CPI 代价由动态 MULQ 数决定

- 结构变更：`ex_stage` 参数化 `MUL_BITS`，令 `MUL_CYCLES = 64 / MUL_BITS`；每拍计算 `mul_a * mul_b[MUL_BITS-1:0]` 的部分积并移位累加，同时从 ALU 中移除组合 64×64 乘法器（`ALU_MULQ` 在普通 ALU 结果中置 0）。`ex_stall_out` 在 MULQ 尚未完成时拉高：`front_stall` 冻结 IF/ID 与 ID/EX，EX/MEM 插入气泡，ID/EX 保持当前 MULQ；完成后 `mul_acc` 作为结果写入 EX/MEM。每条 MULQ 在 EX 中额外占用 **1 + 64/MUL_BITS 拍**（B=1 为 65 拍，B=8 为 9 拍，B=16 为 5 拍，B=32 为 3 拍）。
- 已合成两点实测（B=1 与 B=8）：

| 配置 | MUL_BITS | 面积 (µm²) | EX 面积 (µm²) | cells | mean CPI | 总周期（56 例合计） | 变慢用例数 |
|---|---:|---:|---:|---:|---:|---:|---:|
| iter-mul1 | 1 | 141910.848 | 9026.047 | 31388 | 7.817824854 | 1054983（+545040，+106.88%） | 19/56 |
| iter-mul8 | 8 | 144848.474 | 11963.673 | 32208 | 3.630777736 | 562799（+52856，+10.37%） | 19/56 |

- 面积：MUL_BITS 从 1 增到 8，总面积与 EX 面积均增加 2937.626 µm²（cells +820），即 **约 +419.66 µm² / bit**，在 B=1→8 区间内近似线性。EX 面积从 9026 增至 11964，但仍分别比基线推导 EX 面积（17611.273 µm²）低 48.75% 与 32.07%；反映到整机面积仅节省 5.70% 与 3.75%，因为固定 cache/regfile 占比超过 80%。
- CPI：MULQ 导致的停顿只影响含 MULQ 的 19/56 个用例，其余 37 个用例周期不变。典型乘加密集型用例（基线 → iter-mul1 / iter-mul8）：`13-matrix.s` 15654 → 213260 / 41228 拍；`03-mult-add-parallel.s` 40115 → 336081 / 61681 拍；`mult.s` 447 → 4587 / 1003 拍。总周期增量与动态 MULQ 数量及单条 MULQ 的 `1 + 64/B` 停顿拍数正相关。
- 待补配置的**仿真 CPI**（不是 DSE 实测）显示清晰的递减趋势：B=1: 7.817825；B=2: 5.425227；B=4: 4.228927；B=8: 3.630778；B=16: 3.347306；B=32: 3.254401。逐次翻倍带来的 CPI 增量依次约为 −2.393、−1.196、−0.598、−0.283、−0.093，绝对收益随 B 增大而递减；B=8 以后仿真 CPI 已接近 3.0–3.6 的流水线区间，而 B=16→32 的 CPI 改善已不足 0.1（<3%）。因此对迭代乘法器家族，**B=8 已捕获大部分性能收益**；面积在 B=1→8 的线性规律是否能外推到 B=16/32，以及较高 B 是否仍优于基线，需等待待补合成结果。
- 权衡解读：若程序以乘加为主，CPI 代价（B=8 时 +14.89%；B=1 时 +147.39%）远大于 3.75%–5.70% 的整机面积节省；若负载几乎不用 MULQ，则 CPI 不变而白得面积收益。这是典型的工作负载相关优化。

### 4.3 移除前递（pipe-nofwd）：省下的面积很小，停顿代价明显

- 结构变更：删除 EX/MEM、MEM/WB、`wb_hold` 三级前递选择 mux 及 `wb_hold` 寄存器，`ex_ra_fwd/ex_rb_fwd` 直接取 ID/EX 寄存器输出；ID 级冒险检测改为对 ID/EX 与 EX/MEM 中的写寄存器（`haz_ex`、`haz_mem`）停顿。
- 实测：面积 148890.615 µm²（−1600.705 µm²，−1.06%，cells −690），最差 slack 升至 19.931 ns；但 mean CPI 3.545850784（+12.21%），总周期 602670（+92727，+18.18%），33/56 个用例变慢、无一变快；`13-matrix.s` +9851 拍、`merge_sort.s` +22265 拍、`bubble_test.s` +12568 拍。
- 面积来源：在 EX 组合乘法器与 cache/id 不变的前提下，扣除固定 cache+id 后的其余逻辑从 27196.327 降至 25595.622 µm²，减少 1600.705 µm²，与总面积降幅一致；即节省全部来自前递 mux / `wb_hold` 等胶合逻辑，EX 面积没有变化。
- 由于 `pipe-alusub` 以更小的面积（少 1146.709 µm²）和更低的 CPI（低 0.385718）同时优于它，`pipe-nofwd` 不在前沿。前递网络的面积开销不大，去掉它得不偿失；ALU 共享是更划算的面积优化方向。

### 4.4 分支提前到 ID、去 load-use 气泡、EX 提前发访存

- **pipe-nohaz**（`assign load_use_stall = 1'b0`，完全依赖 `mem_stall_w` 冻结 EX 与 EX/MEM 的 `mem_result_w` 前递）：面积 150444.150 µm²（−47.170 µm²，−0.03%），slack 18.916 ns，mean CPI 3.097329666（−1.99%），总周期 −31338（−6.15%），19 个用例变快、37 个不变、0 个变慢。面积基本不变而 CPI 改善，可视为“近乎免费”的收益；但被 `pipe-bid` 在面积与 CPI 上同时超过（见 §3.3）。
- **pipe-bid**（分支/跳转在 ID 级组合判定；ID 级操作数前递 `id_ex > ex_mem > regfile`，load 在 EX 时对分支做 load-use 停顿；taken 分支从 ID 重定向，惩罚从 2 拍降到 1 拍；分支本身继续经 EX/MEM/WB 完成 link 写回）：面积 150440.969 µm²（−50.351 µm²，−0.03%，cells −55），几乎与基线持平；mean CPI 3.056454164（−3.28%），总周期 489607（−20336，−3.99%），46/56 个用例变快、0 个变慢、10 个不变；收益最大的用例为 `objsort.s` −7978 拍、`merge_sort.s` −3600 拍、`fib_rec.s` −3048 拍、`bubble_test.s` −804 拍。代价是最差 slack 从 18.944 ns 降至 11.773 ns（−7.171 ns），报告中的关键路径为 `ex_mem_valid_reg_reg → ID 分支重定向逻辑 → if_stage_0_pc_reg[63]`，仍满足 30 ns 时钟（MET）。这是“用较多时序裕量换 3.28% CPI”的方案，面积几乎不变，在已合成配置中 CPI 最低。
- **pipe-earlyld**（待补，仅有仿真；LDQ/STQ 在 EX 周期即通过总线发出访存请求，EX/MEM 传递 `pre_issued/pre_tag`，MEM 状态机对预发射请求跳过 `S_IDLE` 发射拍，load 在 MEM 停留从 5 拍降为 4 拍；同时增加 HALT/illegal 边界抑制、冻结 EX 不重发、总线仲裁与响应门控）：仿真 mean CPI 2.966699148（−6.12%），总周期 432280（−77663，−15.23%），39 个用例周期变化（30 个变快、9 个仅慢 1 拍），最大节省包括 `bubble_test.s` −15058、`merge_sort.s` −13259、`all_JL.s` −12972 拍。若合成面积不显著增加（少量总线 mux、tag/控制寄存器），它可能以更低 CPI 进入前沿甚至成为新的最低 CPI 点；在 DSE 汇总到达前不能判断。
- 三个低 CPI 变体对照（面积以 DSE 为准，earlyld 仅仿真）：

| 变体 | 面积 Δ vs 基线 | CPI Δ vs 基线 | 总周期 Δ vs 基线 | 状态 |
|---|---:|---:|---:|---|
| pipe-nohaz | -47.170 µm²（-0.03%） | -0.062803（-1.99%） | -31338（-6.15%） | 已合成；被 pipe-bid 支配 |
| pipe-bid | -50.351 µm²（-0.03%） | -0.103679（-3.28%） | -20336（-3.99%） | 已合成；前沿，最低 CPI |
| pipe-earlyld | 待补 | -0.193434（-6.12%，仅仿真） | -77663（-15.23%，仅仿真） | DSE 待补，未纳入前沿 |

### 4.5 非流水线 serial：面积极端点的收益有限

- 结构变更：将 `pipeline.v` 改写为单指令多周期 FSM（`S_IF → S_EX → [S_MEM] → S_WB → S_IF`，以及 `S_HALT/S_ILL`），移除四级流水寄存器与前递/选择 mux，仅保留一份指令状态寄存器（PC、IR、NPC、结果、访存地址/数据等）；复用原有 `id_stage`（含 regfile）、`ex_stage`、`mem_stage`、`icache/cachemem`。
- 实测：面积 145943.806 µm²（−4547.514 µm²，−3.02%，cells −1750），最差 slack 17.571 ns（MET）；mean CPI 4.996969954（+58.13%），总周期 863214（+353271，+69.28%）。56 个用例中 54 个变慢，仅两个 HALT 用例快 2 拍；大型用例 `merge_sort.s` 95492 → 167701 拍、`bubble_test.s` 60042 → 100706 拍。
- 为什么面积只降 3.02%：serial 的 cache + id_stage 仍占 84.48%（123290.444 µm²），可优化的控制/数据通路基数本来只占约 15%。去掉流水线寄存器与前递网络只节省 ~4.54k µm²；却让每条指令至少经历 IF/EX/WB 三个状态并完全暴露 I-cache 缺失与访存延迟，CPI 增加 1.84。
- 该点被 `iter-mul8` 支配（面积再少 1095.332 µm²、CPI 低 1.366192），说明在包含 cache/regfile 的整机面积口径下，“取消流水线”不是有效的面积优化；它更多是展示极端微架构取舍的参考点。

### 4.6 推荐配置与 Pareto 膝点小结

| 优化目标 | 推荐配置 | 关键数据 | 说明 |
|---|---|---|---|
| 最低 CPI（已合成） | **pipe-bid** | 面积 150440.969 µm²（-0.03%），mean CPI 3.056454（-3.28%），slack 11.773 ns MET | 同时支配基线与 pipe-nohaz；面积几乎不增，代价是最差时序裕量降到 11.773 ns |
| 最小面积（已合成） | **iter-mul1** | 面积 141910.848 µm²（-5.70%），mean CPI 7.817825（+147.39%） | 仅适合硬面积上限或几乎无 MULQ 的负载；19/56 用例变慢 |
| 零 CPI 代价的面积优化 | **pipe-alusub** | 面积 147743.906 µm²（-1.83%），mean CPI 3.160133（0.00%），slack 19.194 ns MET | 仅改 EX 的 ALU 共享；支配基线与 pipe-nofwd，稳健性最好 |
| 面积-性能几何膝点 | **iter-mul8** | 面积 144848.474 µm²（-3.75%），mean CPI 3.630778（+14.89%） | 归一化前沿上距理想点最近（0.3649）、转角最大（52.38°）；从最小面积点出发每增 1 µm² 换来的 CPI 降幅最高（1.425×10⁻³ CPI/µm²） |

- **Pareto 膝点（归一化几何口径）：iter-mul8。** 如果只能取一个“面积-性能均衡”的配置，按前沿几何拐点应选它：面积从 141.9k 提到 144.8k（+2.07%），mean CPI 从 7.82 降到 3.63（−53.56%）；此后的前沿段每降 0.01 CPI 所需面积从 7.02 µm² 涨到 61.52、再到 260.14 µm²。
- **综合实用首选：pipe-bid。** 它相对基线同时实现面积 −0.03% 与 CPI −3.28%，在相对百分比等权口径下得分 +3.31（pipe-alusub +1.83、iter-mul8 −11.14），且是当前 4 个前沿点中唯一在基线上实现“双降”的配置；代价是时序裕量降至 11.773 ns。若系统对时序余量更敏感，`pipe-alusub` 是更稳妥的零 CPI 损失选择。
- **不推荐**：`pipe-nofwd`（被 pipe-alusub 支配）、`serial`（被 iter-mul8 支配）、基线 `pipe-fwd`（被 pipe-alusub、pipe-bid、pipe-nohaz 支配）。
- **待补结果可能改变前沿**：`iter-mul16`/`iter-mul32`（若合成面积落在 iter-mul8 与 pipe-alusub 之间，可能在两者之间插入新的前沿点；若落到 pipe-alusub 右侧且 CPI 更高，则会被其支配）、`iter-mul2`/`iter-mul4`（补充最小面积端曲线）、`pipe-earlyld`（仿真 CPI 2.9667 为所有配置最低，若面积不显著高于 pipe-bid，可能成为新的最低 CPI 前沿点）。本 note 结论仅对当前 8 个已合成配置成立。

## 5. 附：数据溯源与复算

### 5.1 读取的文件与时间戳

- **DSE 汇总（8 个，写入前重读于 2026-12-16 21:11:54 CST）**：`results/lab2_1/dse_<cfg>/summary.json`，`<cfg> ∈ {iter-mul1, iter-mul8, serial, pipe-alusub, pipe-nofwd, pipe-bid, pipe-nohaz, pipe-fwd}`；JSON mtime 为 2026-12-16 20:35:16 至 21:10:25（CST）：`pipe-fwd` 为 20:35:16，`pipe-nofwd` 为 20:53:43，`iter-mul1`、`iter-mul8`、`serial`、`pipe-alusub`、`pipe-bid`、`pipe-nohaz` 均在 21:10:21–21:10:25 同步更新。
- **DSE 辅助文件**：`dse_<cfg>/run_manifest.json`（综合条件、指纹）、`area.rpt`、`timing.rpt`、`summary.csv`。用于层级面积/关键路径的 `area.rpt` 对应 `pipe-alusub`、`iter-mul1`、`iter-mul8`、`serial`、`pipe-nofwd`、`pipe-nohaz`、`pipe-bid`；`pipe-fwd` 无 `area.rpt`，其 EX 面积按 `pipe-alusub` 同源模块差值推导（见 §4.1）。
- **仿真汇总（13 个配置 + 1 个 VCS 复核）**：`results/lab2_1/sim_<cfg>/summary.json`（`sim_pipe-fwd_vcs` 仅作基线交叉复核，不重复计数）；全部 `test_count = 56`、`all_passed = true`、`eligible_for_comparison = true`。文件 mtime 介于 20:25:52（sim_pipe-fwd）与 21:01:25（sim_pipe-earlyld）。
- **待补配置的 DSE 状态**：`results/lab2_1/dse_iter-mul16/run_manifest.json`（created_utc 20261216T130718Z）、`results/lab2_1/dse_pipe-earlyld/run_manifest.json`（created_utc 20261216T130955Z）；`iter-mul2/4/32` 尚无 `dse_*` 目录。上述 5 个配置的仿真汇总均存在且 56/56 通过，但合成面积/时序/slack 均标为“待补”。
- **设计差异来源**：以 `results/lab2_1/rtl_pipe-fwd/` 为基线，与 `configs/lab2_1/<cfg>/` 各 Verilog 文件做逐字节/规范化 diff；并阅读 `configs/lab2_1/pipe-nohaz/design_note.md`、`configs/lab2_1/serial/design_note.md`、`configs/lab2_1/pipe-earlyld/design_note.md`。注：本地 `configs/lab2_1/pipe-nofwd/` 仅保存 `pipeline.v`，其余 8 个设计文件未复制到该目录；DSE 汇总/manifest 完整，结论不受影响，复现时需从基线补齐同源文件。`configs/lab2_1/pipe-earlyld/` 为 21:02 左右新增的待补设计。

### 5.2 复算代码片段

> 遵循“只写本 md”的约束，未另写 `.py` 文件；计算逻辑内联于下（Python 3，在仓库根目录运行），等价于本 note 中生成表格与 Pareto 结果的脚本。

```python
import glob, json, os
root = "results/lab2_1"
base = json.load(open(f"{root}/dse_pipe-fwd/summary.json", encoding="utf-8"))
def ok(d):
    return (d.get("status") == "ok" and d.get("timing_met") is True
            and d.get("functional_test") == "passed_56_of_56"
            and d.get("eligible") is True and not d.get("eligibility_reasons"))
D = {}
for f in sorted(glob.glob(f"{root}/dse_*/summary.json")):
    d = json.load(open(f, encoding="utf-8"))
    if ok(d): D[d["name"]] = d
for n, d in sorted(D.items(), key=lambda kv: kv[1]["cell_area_um2"]):
    print(n, d["cell_area_um2"], d["cell_count"], d["worst_slack_ns"], d["mean_cpi"])
def dom(y, x):
    return (y["cell_area_um2"] <= x["cell_area_um2"] and y["mean_cpi"] <= x["mean_cpi"]
            and (y["cell_area_um2"] < x["cell_area_um2"] or y["mean_cpi"] < x["mean_cpi"]))
front = sorted([x for x in D.values() if not any(dom(y, x) for y in D.values() if y is not x)],
               key=lambda x: x["cell_area_um2"])
print("frontier:", [(x["name"], x["cell_area_um2"], x["mean_cpi"]) for x in front])
for x in D.values():
    if x not in front:
        print("dominated:", x["name"], [y["name"] for y in D.values() if y is not x and dom(y, x)])
# 待补配置仅取仿真 CPI，不参与前沿
for cfg in ["iter-mul2", "iter-mul4", "iter-mul16", "iter-mul32", "pipe-earlyld"]:
    if not os.path.exists(f"{root}/dse_{cfg}/summary.json"):
        s = json.load(open(f"{root}/sim_{cfg}/summary.json", encoding="utf-8"))
        print("PENDING", cfg, s["mean_cpi"])
```

### 5.3 只读与一致性说明

- 本 note 仅写入 `report/notes/lab21_dse_analysis.md`；未执行 git，未改动 `results/`、`configs/`、`lab2/` 或任何 summary/CSV/RTL 文件。
- 所有表格数值均由写入前最后一次读取的 `dse_*/summary.json` 与 `sim_*/summary.json` 直接计算；待补配置不参与总表与支配关系。`report/notes/` 目录下其他文件（如 cpi_analysis.py、lab21_case_cpi_analysis.md 等）为既有文件，非本 note 生成。
