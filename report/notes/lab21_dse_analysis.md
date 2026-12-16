# lab2_1 DSE 结果与 Pareto 分析：CPU 面积 vs 平均 CPI

> 数据快照：初版 2026-12-16 21:12（CST，UTC+8）；**终态更新：2026-12-16 21:45**，基于最终 **14 个**已合成配置重算（原 8 配置快照的数值与结论已被本版取代）。只读分析本地 `results/lab2_1/` 与 `configs/lab2_1/`；未运行 git、未修改任何 lab/result 文件。14 个配置的 DSE 结果均已齐全并通过准入，无待补项。

## 1. 方法

### 1.1 固定综合条件

- 工具/库：Cadence Genus 19.17-s144_1，GPDK045 工艺（Genus 报告中的库名为 `aiarch_lab2_1`，typical corner，1.2 V，25 °C）。
- 顶层与边界：`core_area`（映射后 `mapped_top = core_area`）；面积口径为 CPU 硬件，包含实际用到的寄存器堆与 cache 逻辑，不含外部存储模型与阶段调试引脚。
- 约束：30 ns 理想时钟，输入/输出延迟各 1 ns，输入 transition 0.1 ns，输出负载 0.01 pF；综合 effort = medium，max_cpus = 2，不进行功耗分析；面积单位 µm²。
- 数据一致性：所有 DSE 配置的 `run_manifest.json` 共享同一组 `constraint_sha256`、`wrapper_sha256`、`synthesis_script_sha256`、`library_sha256` 与 `comparison_fingerprint`，各配置在同一综合口径下比较。

### 1.2 准入规则与统计口径

- 准入条件：`status == "ok"`、`functional_test == "passed_56_of_56"`（56/56 全部通过）、`timing_met == true`、`eligible == true` 且 `eligibility_reasons` 为空。
- `mean_cpi` 优先取 `dse_<cfg>/summary.json` 的 `mean_cpi`；若缺失才回退到 `sim_<cfg>/summary.json`。最终 14 个已合成配置均直接带有 `mean_cpi`。
- `mean_cpi` 是 56 个用例 CPI 的等权算术平均，而非总周期/总指令数：基线 `pipe-fwd` 的 56 例逐例 CPI 均值 = 3.160133088（与 `summary.json` 一致），而 `sum(cycles)/sum(instructions) = 509943/169659 = 3.005694`。后文同时给出总周期变化，避免混淆两种口径。
- 全部 14 个配置的 `sim_<cfg>/summary.json` 均为 `test_count = 56`、`all_passed = true`、`eligible_for_comparison = true`；`sim_pipe-fwd_vcs` 是基线的 VCS 交叉复核（mean CPI 同为 3.160133088），不重复计为独立配置。

### 1.3 Pareto 前沿与膝点定义

- 双目标最小化：面积 \(A\)（µm²）与平均 CPI \(C\)（均越小越好）；仅使用已合成且 eligible 的配置。
- 支配关系：若配置 \(y\) 满足 \(A_y \le A_x\)、\(C_y \le C_x\)，且至少一个不等式严格成立，则称 \(y\) 支配 \(x\)。不被任何其他 eligible 配置支配的点构成 Pareto 前沿。
- 膝点（knee）：对前沿点的面积、CPI 分别做 min-max 归一化到 [0,1]，计算其到理想点（最小面积，最小 CPI）的欧氏距离及归一化折线的转角；距离最小或转角最大的前沿点定义为几何膝点。另给出“相对基线等权百分比收益”的工程加权口径作为对照。

## 2. 已合成配置总表

### 2.1 已合成并通过准入的配置（14 个）

按面积升序；面积相对基线与 CPI 相对基线均由 JSON 原始值重算（百分比保留 2 位小数）。

| 配置 | 面积 (µm²) | cells | worst slack (ns) | timing_met | eligible | mean CPI | 面积 vs 基线 | CPI vs 基线 |
|---|---:|---:|---:|:---:|:---:|---:|---:|---:|
| iter-mul1 | 141910.848 | 31388 | 19.352 | true | true | 7.817824854 | -5.70% | +147.39% |
| iter-mul2 | 142421.001 | 31479 | 19.336 | true | true | 5.425226501 | -5.36% | +71.68% |
| iter-mul4 | 143467.196 | 31775 | 19.356 | true | true | 4.228927324 | -4.67% | +33.82% |
| iter-mul8 | 144848.474 | 32208 | 19.354 | true | true | 3.630777736 | -3.75% | +14.89% |
| serial | 145943.806 | 32544 | 17.571 | true | true | 4.996969954 | -3.02% | +58.13% |
| iter-mul16 | 146476.044 | 32663 | 19.361 | true | true | 3.347305581 | -2.67% | +5.92% |
| pipe-alusub | 147743.906 | 32774 | 19.194 | true | true | 3.160133088 | -1.83% | 0.00% |
| pipe-combo | 148249.758 | 32996 | 12.356 | true | true | 2.824731775 | -1.49% | -10.61% |
| pipe-nofwd | 148890.615 | 33604 | 19.931 | true | true | 3.545850784 | -1.06% | +12.21% |
| iter-mul32 | 149609.926 | 33493 | 19.331 | true | true | 3.254401350 | -0.59% | +2.98% |
| pipe-bid | 150440.969 | 34239 | 11.773 | true | true | 3.056454164 | -0.03% | -3.28% |
| pipe-nohaz | 150444.150 | 34254 | 18.916 | true | true | 3.097329666 | -0.03% | -1.99% |
| pipe-fwd（基线） | 150491.320 | 34294 | 18.944 | true | true | 3.160133088 | 0.00% | 0.00% |
| pipe-earlyld | 150775.779 | 34406 | 18.039 | true | true | 2.966699148 | +0.19% | -6.12% |

- 14 个配置均满足 `functional_test = passed_56_of_56`、`timing_met = true`、`eligible = true`、`eligibility_reasons = []`。
- 最差 slack 为 19.931 ns（pipe-nofwd），最小裕量出现在 pipe-bid 的 11.773 ns、pipe-combo 的 12.356 ns；所有配置在 30 ns 时钟下均 MET。
- 与基线几乎相同的面积差（pipe-bid −50.351 µm²、−0.03%；pipe-nohaz −47.170 µm²、−0.03%）数值很小，解读时应考虑综合运行的少量波动；但 pipe-bid 的 CPI 降幅（−3.28%）明显，不仅是数值噪声。

### 2.2 原 21:12 快照的待补配置（已全部补齐）

原快照中待补的 5 个配置（iter-mul2、iter-mul4、iter-mul16、iter-mul32、pipe-earlyld，其中后两者当时仅有 `run_manifest.json`）均已完成综合并并入 §2.1：`dse_iter-mul2` 142421.001 µm² / 31479 cells / 19.336 ns / CPI 5.425227；`dse_iter-mul4` 143467.196 / 31775 / 19.356 / 4.228927；`dse_iter-mul16` 146476.044 / 32663 / 19.361 / 3.347306；`dse_iter-mul32` 149609.926 / 33493 / 19.331 / 3.254401；`dse_pipe-earlyld` 150775.779 / 34406 / 18.039 / 2.966699。全部 56/56 通过、eligible、MET；当前无待补配置。

## 3. Pareto 前沿与支配关系

### 3.1 前沿成员（按面积升序）

| 前沿点 | 面积 (µm²) | mean CPI | 面积 vs 基线 | CPI vs 基线 |
|---|---:|---:|---:|---:|
| iter-mul1 | 141910.848 | 7.817824854 | -5.70% | +147.39% |
| iter-mul2 | 142421.001 | 5.425226501 | -5.36% | +71.68% |
| iter-mul4 | 143467.196 | 4.228927324 | -4.67% | +33.82% |
| iter-mul8 | 144848.474 | 3.630777736 | -3.75% | +14.89% |
| iter-mul16 | 146476.044 | 3.347305581 | -2.67% | +5.92% |
| pipe-alusub | 147743.906 | 3.160133088 | -1.83% | 0.00% |
| pipe-combo | 148249.758 | 2.824731775 | -1.49% | -10.61% |

Pareto 前沿共 7 个成员：**iter-mul1、iter-mul2、iter-mul4、iter-mul8、iter-mul16、pipe-alusub、pipe-combo**。

### 3.2 相邻前沿点的边际权衡

Δ 均为“后一点相对前一点”；面积% 与 CPI% 以前一点为分母；边际斜率 = |ΔCPI|/Δ面积。

| 前沿区间 | Δ面积 (µm²) | Δ面积% | ΔCPI | ΔCPI% | \|ΔCPI\|/Δ面积 (10⁻³ CPI/µm²) | 每降 0.01 CPI 需增面积 (µm²) |
|---|---:|---:|---:|---:|---:|---:|
| iter-mul1 → iter-mul2 | +510.153 | +0.36% | -2.392598353 | -30.60% | 4.6900 | 2.13 |
| iter-mul2 → iter-mul4 | +1046.195 | +0.73% | -1.196299176 | -22.05% | 1.1435 | 8.75 |
| iter-mul4 → iter-mul8 | +1381.278 | +0.96% | -0.598149588 | -14.14% | 0.4330 | 23.09 |
| iter-mul8 → iter-mul16 | +1627.570 | +1.12% | -0.283472155 | -7.81% | 0.1742 | 57.42 |
| iter-mul16 → pipe-alusub | +1267.862 | +0.87% | -0.187172493 | -5.59% | 0.1476 | 67.74 |
| pipe-alusub → pipe-combo | +505.852 | +0.34% | -0.335401313 | -10.61% | 0.6630 | 15.08 |

- 从最小面积点 iter-mul1 出发，仅增加 0.36% 面积到 iter-mul2，就把 mean CPI 从 7.8178 降到 5.4252（−30.60%），是整条前沿上 CPI 改善/面积代价最高的一段。
- 沿 iter-mul2→iter-mul16 方向，每降 0.01 CPI 所需面积从 8.75 µm² 逐步升至 57.42、67.74 µm²，边际收益递减明显；而 `pipe-alusub → pipe-combo` 仅增加 0.34% 面积（+505.852 µm²）即再降 10.61% CPI（每 0.01 CPI 需 15.08 µm²），是尾部最高性价比的一步。

### 3.3 被支配配置及支配关系

| 被支配配置 | 支配它的配置 | 面积差（支配者 − 被支配者，µm²） | CPI 差（支配者 − 被支配者） |
|---|---|---:|---:|
| pipe-fwd（基线） | pipe-alusub | -2747.414 | 0.000000000（CPI 相同） |
| pipe-fwd（基线） | pipe-nohaz | -47.170 | -0.062803422 |
| pipe-fwd（基线） | pipe-bid | -50.351 | -0.103678924 |
| pipe-fwd（基线） | pipe-combo | -2241.562 | -0.335401313 |
| pipe-nofwd | iter-mul16 | -2414.571 | -0.198545203 |
| pipe-nofwd | pipe-alusub | -1146.709 | -0.385717696 |
| pipe-nofwd | pipe-combo | -640.857 | -0.721119009 |
| pipe-nohaz | pipe-bid | -3.181 | -0.040875502 |
| pipe-nohaz | pipe-combo | -2194.392 | -0.272597891 |
| pipe-bid | pipe-combo | -2191.211 | -0.231722389 |
| pipe-earlyld | pipe-combo | -2526.021 | -0.141967373 |
| iter-mul32 | pipe-alusub | -1866.020 | -0.094268262 |
| iter-mul32 | pipe-combo | -1360.168 | -0.429669575 |
| serial | iter-mul4 | -2476.610 | -0.768042630 |
| serial | iter-mul8 | -1095.332 | -1.366192218 |

- 基线 `pipe-fwd` 不在前沿：`pipe-alusub` 在 CPI 完全不变时面积少 2747.414 µm²；`pipe-combo` 更是在面积少 2241.562 µm² 的同时把 CPI 降低 0.335401。
- `pipe-nofwd` 被 `iter-mul16`、`pipe-alusub`、`pipe-combo` 严格支配；`pipe-nohaz` 被 `pipe-bid` 与 `pipe-combo` 支配；`pipe-earlyld`（CPI 2.966699）也被 `pipe-combo`（面积少 2526.021 µm²、CPI 低 0.141967）支配。
- `iter-mul32` 被 `pipe-alusub` 与 `pipe-combo` 支配（面积更大且 CPI 更高）。
- `serial` 被 `iter-mul4` 与 `iter-mul8` 支配，即非流水线方案在本面积口径下既不是最小面积，也不是最低 CPI。

### 3.4 Pareto 膝点

对 7 个前沿点做 min-max 归一化（面积极差 6338.910 µm²，CPI 极差 4.993093）：

| 前沿点 | 归一化面积 x | 归一化 CPI y | 到理想点 (0,0) 距离 | 到弦 x+y=1 的垂直距离 | 折线转角 |
|---|---:|---:|---:|---:|---:|
| iter-mul1 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | — |
| iter-mul2 | 0.0805 | 0.5208 | 0.5270 | 0.2819 | 25.03° |
| iter-mul4 | 0.2455 | 0.2812 | 0.3733 | 0.3346 | 26.64° |
| iter-mul8 | 0.4634 | 0.1614 | 0.4907 | 0.2653 | 16.33° |
| iter-mul16 | 0.7202 | 0.1047 | 0.7278 | 0.1239 | 1.85° |
| pipe-alusub | 0.9202 | 0.0672 | 0.9226 | 0.0089 | 29.47° |
| pipe-combo | 1.0000 | 0.0000 | 1.0000 | 0.0000 | — |

- **按归一化几何定义**：到理想点最近且离弦最远的是 `iter-mul4`（距离 0.3733、弦距 0.3346）；折线转角最大的是 `pipe-alusub`（29.47°，`iter-mul4` 次之 26.64°）。
- 若改用“相对基线的等权百分比收益”（面积节省% + CPI 降低%）作为工程加权口径：pipe-combo 为 +12.10、pipe-alusub 为 +1.83、iter-mul16 为 −3.25、iter-mul8 为 −11.14、iter-mul4 为 −29.15、iter-mul2 为 −66.31、iter-mul1 为 −141.69；按该口径，`pipe-combo` 是综合首选（详见 §4.6）。

## 4. 分析与讨论

### 4.1 面积结构：cache/寄存器堆主导，差异集中在 EX 与流水线胶合逻辑

- 在 `iter-mul1/2/4/8/16/32` 与 `pipe-alusub` 的 `area.rpt` 中，`cachemem_0` 均为 101642.494 µm²，`id_stage_0`（内含 regfile 21475.163 µm²）均为 21652.499 µm²，两者合计 **123294.993 µm²，占基线总面积的 81.93%**；这部分在所有流水线配置中基本相同，是总面积的固定大头。
- 基线 `dse_pipe-fwd/area.rpt` 已归档：`cachemem_0` 102071.713、`id_stage_0` 21652.499、`wb_stage_0` 6.524 µm²，其余（pipeline 内 EX/MEM/IF/前递等，无单独 `ex_stage_0` 行）26760.584 µm²。各配置 `cachemem_0` 在 101642.494–102072.756 µm² 之间波动（约 ±430 µm²，属综合/映射运行差异），因此层级面积对比存在约 0.4k µm² 的运行噪声，不能用单一 cache 假定做精确反推。各配置单独报告的 `ex_stage_0` 面积如下：

| 配置 | EX 级面积 (µm²) | 相对 pipe-alusub EX 差 | 备注 |
|---|---:|---:|---|
| pipe-alusub | 14863.859 | 0 | ex_stage 单独成组，报告值 |
| pipe-combo | 14201.559 | -662.300 | ex_stage 共享 ALU 实现 |
| iter-mul32 | 16725.125 | +1861.266 | ex_stage_MUL_BITS32 |
| iter-mul16 | 13591.242 | -1272.617 | ex_stage_MUL_BITS16 |
| iter-mul8 | 11963.673 | -2900.186 | ex_stage_MUL_BITS8 |
| iter-mul4 | 10582.395 | -4281.464 | ex_stage_MUL_BITS4 |
| iter-mul2 | 9536.200 | -5327.659 | ex_stage_MUL_BITS2 |
| iter-mul1 | 9026.047 | -5837.812 | ex_stage_MUL_BITS1 |

- 基线 `pipe-fwd` 的 `area.rpt` 未单列 `ex_stage_0`（pipeline 扁平综合），因此不能从归档报告直接拆出基线 EX 面积；`pipe-alusub` 与基线仅 EX 不同，二者总面积差 −2747.414 µm² 可作为 EX 差异的实测值。
- `serial` 自带 `area.rpt`：cache 101643.537 + id_stage 21646.907 = 123290.444 µm²，占其总面积的 **84.48%**；其余全部逻辑（EX、流水/状态寄存器、MEM、控制）约 22653.362 µm²，比基线同口径约 26760.584 µm² 少约 4107 µm²（总面积少 4547.514 µm²，其余差额来自 cache/id 运行波动）。

### 4.2 迭代乘法器（iter-mul*）：面积随 MUL_BITS 分段线性增长，CPI 代价由动态 MULQ 数决定

- 结构变更：`ex_stage` 参数化 `MUL_BITS`，令 `MUL_CYCLES = 64 / MUL_BITS`；每拍计算 `mul_a * mul_b[MUL_BITS-1:0]` 的部分积并移位累加，同时从 ALU 中移除组合 64×64 乘法器（`ALU_MULQ` 在普通 ALU 结果中置 0）。`ex_stall_out` 在 MULQ 尚未完成时拉高：`front_stall` 冻结 IF/ID 与 ID/EX，EX/MEM 插入气泡，ID/EX 保持当前 MULQ；完成后 `mul_acc` 作为结果写入 EX/MEM。每条 MULQ 在 EX 中额外占用 **1 + 64/MUL_BITS 拍**（B=1 为 65 拍，B=8 为 9 拍，B=16 为 5 拍，B=32 为 3 拍）。
- 全部 6 个点均已实测（B=1,2,4,8,16,32）：

| 配置 | MUL_BITS | 面积 (µm²) | EX 面积 (µm²) | cells | mean CPI | 总周期（56 例合计） | 变慢用例数 |
|---|---:|---:|---:|---:|---:|---:|---:|
| iter-mul1 | 1 | 141910.848 | 9026.047 | 31388 | 7.817824854 | 1054983（+545040，+106.88%） | 19/56 |
| iter-mul2 | 2 | 142421.001 | 9536.200 | 31479 | 5.425226501 | 773735（+263792，+51.73%） | 19/56 |
| iter-mul4 | 4 | 143467.196 | 10582.395 | 31775 | 4.228927324 | 633111（+123168，+24.15%） | 19/56 |
| iter-mul8 | 8 | 144848.474 | 11963.673 | 32208 | 3.630777736 | 562799（+52856，+10.37%） | 19/56 |
| iter-mul16 | 16 | 146476.044 | 13591.242 | 32663 | 3.347305581 | 530230（+20287，+3.98%） | 15/56 |
| iter-mul32 | 32 | 149609.926 | 16725.125 | 33493 | 3.254401350 | 521403（+11460，+2.25%） | 15/56 |

- 面积：B=1→8 总面积增加 2937.626 µm²（约 +419.66 µm²/bit）；B=8→16 增加 1627.570（约 +203.45 µm²/bit）；B=16→32 增加 3133.883（约 +195.87 µm²/bit）。即 **B≥8 后近似 ~200 µm²/bit 的线性增长**，B=1→8 的均值更高（含较多固定/边界逻辑）。反映到整机面积，B=1 与 B=8 仅节省 5.70% 与 3.75%，因为固定 cache/regfile 占比超过 80%。
- CPI：MULQ 导致的停顿只影响含 MULQ 的 19/56（B≤8）或 15/56（B≥16）个用例，其余用例周期不变。典型乘加密集型用例（基线 → iter-mul1 / iter-mul8）：`13-matrix.s` 15654 → 213260 / 41228 拍；`03-mult-add-parallel.s` 40115 → 336081 / 61681 拍；`mult.s` 447 → 4587 / 1003 拍。总周期增量与动态 MULQ 数量及单条 MULQ 的 `1 + 64/B` 停顿拍数正相关。
- 综合 CPI 随 B 单调下降：B=1: 7.817825；B=2: 5.425227；B=4: 4.228927；B=8: 3.630778；B=16: 3.347306；B=32: 3.254401。逐次翻倍带来的 CPI 降幅依次约为 −2.393、−1.196、−0.598、−0.283、−0.093，绝对收益随 B 增大而递减；B=8 以后 CPI 已接近 3.0–3.6 的流水线区间，而 B=16→32 的 CPI 改善已不足 0.1（<3%）。因此对迭代乘法器家族，**B=8 已捕获大部分性能收益**；B=16 以 146476.044 µm² 留在前沿（面积低于 pipe-alusub 但 CPI 高 5.92%），B=32 则被 pipe-alusub 与 pipe-combo 支配。所有 iter-mul* 的 CPI 仍高于基线（最小 +2.98%）。
- 权衡解读：若程序以乘加为主，CPI 代价（B=32 时 +2.98%；B=16 时 +5.92%；B=8 时 +14.89%；B=1 时 +147.39%）大于整机面积节省（0.59%–5.70%）；若负载几乎不用 MULQ，则 CPI 不变而白得面积收益。这是典型的工作负载相关优化。

### 4.3 移除前递（pipe-nofwd）：省下的面积很小，停顿代价明显

- 结构变更：删除 EX/MEM、MEM/WB、`wb_hold` 三级前递选择 mux 及 `wb_hold` 寄存器，`ex_ra_fwd/ex_rb_fwd` 直接取 ID/EX 寄存器输出；ID 级冒险检测改为对 ID/EX 与 EX/MEM 中的写寄存器（`haz_ex`、`haz_mem`）停顿。
- 实测：面积 148890.615 µm²（−1600.705 µm²，−1.06%，cells −690），最差 slack 升至 19.931 ns；但 mean CPI 3.545850784（+12.21%），总周期 602670（+92727，+18.18%），33/56 个用例变慢、无一变快；`13-matrix.s` +9851 拍、`merge_sort.s` +22265 拍、`bubble_test.s` +12568 拍。
- 面积来源：`dse_pipe-nofwd/area.rpt` 显示 `cachemem_0` 102072.756 + `id_stage_0` 21652.499 = 123725.255 µm²（cache 比基线 102071.713 高 1.043 µm²，属运行波动），其余逻辑 = 148890.615 − 123725.255 = **25165.360 µm²**；节省 1600.705 µm² 全部来自前递 mux / `wb_hold` 等胶合逻辑，EX 面积没有变化。
- 由于 `pipe-alusub` 以更小的面积（少 1146.709 µm²）和更低的 CPI（低 0.385718）同时优于它，`pipe-combo` 又以更小面积（−640.857 µm²）和更低 CPI（−0.721119）优于它，`pipe-nofwd` 不在前沿。前递网络的面积开销不大，去掉它得不偿失；ALU 共享是更划算的面积优化方向。

### 4.4 分支提前到 ID、去 load-use 气泡、EX 提前发访存

- **pipe-nohaz**（`assign load_use_stall = 1'b0`，完全依赖 `mem_stall_w` 冻结 EX 与 EX/MEM 的 `mem_result_w` 前递）：面积 150444.150 µm²（−47.170 µm²，−0.03%），slack 18.916 ns，mean CPI 3.097329666（−1.99%），总周期 −31338（−6.15%），19 个用例变快、37 个不变、0 个变慢。面积基本不变而 CPI 改善，可视为“近乎免费”的收益；但被 `pipe-bid` 与 `pipe-combo` 在面积与 CPI 上同时超过（见 §3.3）。
- **pipe-bid**（分支/跳转在 ID 级组合判定；ID 级操作数前递 `id_ex > ex_mem > regfile`，load 在 EX 时对分支做 load-use 停顿；taken 分支从 ID 重定向，惩罚从 2 拍降到 1 拍；分支本身继续经 EX/MEM/WB 完成 link 写回）：面积 150440.969 µm²（−50.351 µm²，−0.03%，cells −55），几乎与基线持平；mean CPI 3.056454164（−3.28%），总周期 489607（−20336，−3.99%），46/56 个用例变快、0 个变慢、10 个不变；收益最大的用例为 `objsort.s` −7978 拍、`merge_sort.s` −3600 拍、`fib_rec.s` −3048 拍、`bubble_test.s` −804 拍。代价是最差 slack 从 18.944 ns 降至 11.773 ns（−7.171 ns），报告中的关键路径为 `ex_mem_valid_reg_reg → ID 分支重定向逻辑 → if_stage_0_pc_reg[63]`，仍满足 30 ns 时钟（MET）。这是“用较多时序裕量换 3.28% CPI”的方案，面积几乎不变；最终被 `pipe-combo` 在面积与 CPI 上同时支配。
- **pipe-earlyld**（实测；LDQ/STQ 在 EX 周期即通过总线发出访存请求，EX/MEM 传递 `pre_issued/pre_tag`，MEM 状态机对预发射请求跳过 `S_IDLE` 发射拍，load 在 MEM 停留从 5 拍降为 4 拍；同时增加 HALT/illegal 边界抑制、冻结 EX 不重发、总线仲裁与响应门控）：面积 150775.779 µm²（+284.459 µm²，+0.19%），slack 18.039 ns（MET），mean CPI 2.966699148（−6.12%），总周期 432280（−77663，−15.23%），30 个用例变快、9 个仅慢 1 拍、17 个不变，最大节省包括 `bubble_test.s` −15058、`merge_sort.s` −13259、`all_JL.s` −12972 拍。虽然 CPI 低于基线与 pipe-bid，但被 `pipe-combo` 严格支配（面积少 2526.021 µm²、CPI 低 0.141967），未进入前沿。
- **pipe-combo**（四路组合：pipe-alusub 的共享 EX + pipe-bid 的 ID 分支解析 + pipe-earlyld 的 EX 预发射/预取 + pipe-nohaz 的去掉非分支 load-use 互锁，见 `configs/lab2_1/pipe-combo/design_note.md`）：面积 148249.758 µm²（−2241.562 µm²，−1.49%，cells −1298），slack 12.356 ns（MET），mean CPI 2.824731775（−10.61%），总周期 396368（−113575，−22.27%），47/56 个用例变快、9 个不变、0 个变慢。它是最终 14 个配置中 **CPI 最低** 且仍在前沿上的配置（支配 baseline/pipe-nohaz/pipe-bid/pipe-earlyld/iter-mul32/pipe-nofwd）。
- 三个低 CPI 变体对照（面积/CPI 均为 DSE 实测）：

| 变体 | 面积 Δ vs 基线 | CPI Δ vs 基线 | 总周期 Δ vs 基线 | 状态 |
|---|---:|---:|---:|---|
| pipe-nohaz | -47.170 µm²（-0.03%） | -0.062803（-1.99%） | -31338（-6.15%） | 已合成；被 pipe-bid、pipe-combo 支配 |
| pipe-bid | -50.351 µm²（-0.03%） | -0.103679（-3.28%） | -20336（-3.99%） | 已合成；被 pipe-combo 支配 |
| pipe-earlyld | +284.459 µm²（+0.19%） | -0.193434（-6.12%） | -77663（-15.23%） | 已合成；被 pipe-combo 支配 |
| pipe-combo | -2241.562 µm²（-1.49%） | -0.335401（-10.61%） | -113575（-22.27%） | 已合成；前沿，最终最低 CPI |

### 4.5 非流水线 serial：面积极端点的收益有限

- 结构变更：将 `pipeline.v` 改写为单指令多周期 FSM（`S_IF → S_EX → [S_MEM] → S_WB → S_IF`，以及 `S_HALT/S_ILL`），移除四级流水寄存器与前递/选择 mux，仅保留一份指令状态寄存器（PC、IR、NPC、结果、访存地址/数据等）；复用原有 `id_stage`（含 regfile）、`ex_stage`、`mem_stage`、`icache/cachemem`。
- 实测：面积 145943.806 µm²（−4547.514 µm²，−3.02%，cells −1750），最差 slack 17.571 ns（MET）；mean CPI 4.996969954（+58.13%），总周期 863214（+353271，+69.28%）。56 个用例中 54 个变慢，仅两个 HALT 用例快 2 拍；大型用例 `merge_sort.s` 95492 → 167701 拍、`bubble_test.s` 60042 → 100706 拍。
- 为什么面积只降 3.02%：serial 的 cache + id_stage 仍占 84.48%（123290.444 µm²），可优化的控制/数据通路基数本来只占约 15%。去掉流水线寄存器与前递网络只节省 ~4.54k µm²；却让每条指令至少经历 IF/EX/WB 三个状态并完全暴露 I-cache 缺失与访存延迟，CPI 增加 1.84。
- 该点被 `iter-mul4`（面积再少 2476.610 µm²、CPI 低 0.768043）与 `iter-mul8`（面积再少 1095.332 µm²、CPI 低 1.366192）支配，说明在包含 cache/regfile 的整机面积口径下，“取消流水线”不是有效的面积优化；它更多是展示极端微架构取舍的参考点。

### 4.6 推荐配置与 Pareto 膝点小结

| 优化目标 | 推荐配置 | 关键数据 | 说明 |
|---|---|---|---|
| 最低 CPI（全部 14 个配置） | **pipe-combo** | 面积 148249.758 µm²（-1.49%），mean CPI 2.824732（-10.61%），slack 12.356 ns MET | 四路组合（alusub+bid+earlyld+nohaz）；面积同时低于基线，支配 baseline/pipe-nohaz/pipe-bid/pipe-earlyld/iter-mul32/pipe-nofwd；47/56 用例更快、0 更慢 |
| 最小面积（全部配置） | **iter-mul1** | 面积 141910.848 µm²（-5.70%），mean CPI 7.817825（+147.39%） | 仅适合硬面积上限或几乎无 MULQ 的负载；19/56 用例变慢 |
| 零 CPI 代价的面积优化 | **pipe-alusub** | 面积 147743.906 µm²（-1.83%），mean CPI 3.160133（0.00%），slack 19.194 ns MET | 仅改 EX 的 ALU 共享；支配基线与 pipe-nofwd，稳健性最好 |
| 面积-性能几何膝点 | **iter-mul4** | 面积 143467.196 µm²（-4.67%），mean CPI 4.228927（+33.82%），slack 19.356 ns MET | 归一化前沿上距理想点最近（0.3733）、离弦最远（0.3346）；折线转角最大为 pipe-alusub（29.47°） |

- **几何膝点**：按到理想点距离（及离弦距离）为 `iter-mul4`（0.3733 / 0.3346）；按折线转角最大为 `pipe-alusub`（29.47°）。从头到尾前沿每段边际代价起伏，最高一段仍是 iter-mul1→iter-mul2（+0.36% 面积换 −30.60% CPI）。
- **综合实用首选：pipe-combo。** 它相对基线同时实现面积 −1.49% 与 CPI −10.61%，在相对百分比等权口径下得分 +12.10（pipe-alusub +1.83、iter-mul16 −3.25、iter-mul8 −11.14、iter-mul4 −29.15），是全部 14 个配置中唯一在基线上同时实现“双降且降幅均显著”的配置；代价是时序裕量 12.356 ns（仍 MET）。若系统对时序余量更敏感，`pipe-alusub` 是更稳妥的零 CPI 损失选择。
- **不推荐**：`pipe-nofwd`（被 iter-mul16/pipe-alusub/pipe-combo 支配）、`serial`（被 iter-mul4/iter-mul8 支配）、基线 `pipe-fwd`（被 pipe-alusub/pipe-bid/pipe-nohaz/pipe-combo 支配）、`iter-mul32`（被 pipe-alusub/pipe-combo 支配）、`pipe-bid` 与 `pipe-earlyld`（均被 pipe-combo 支配）。
- 本 note 结论基于最终 **14 个已合成配置**（无待补项）；`pipe-combo` 是最终最低 CPI 且位于前沿，取代了 21:12 快照中 pipe-bid 的位置。

## 5. 附：数据溯源与复算

### 5.1 读取的文件与时间戳

- **DSE 汇总（14 个，终态重读于 2026-12-16 21:45 CST）**：`results/lab2_1/dse_<cfg>/summary.json`，`<cfg> ∈ {iter-mul1, iter-mul2, iter-mul4, iter-mul8, iter-mul16, iter-mul32, serial, pipe-alusub, pipe-combo, pipe-nofwd, pipe-bid, pipe-nohaz, pipe-fwd, pipe-earlyld}`；全部 `status=ok`、`eligible=true`、`timing_met=true`。
- **DSE 辅助文件**：`dse_<cfg>/run_manifest.json`（综合条件、指纹）、`area.rpt`、`timing.rpt`、`summary.csv`；全部 14 个 `dse_*` 均含 `area.rpt`/`timing.rpt`（`dse_pipe-fwd`、`dse_pipe-nofwd` 另有 `gates.rpt`）。其中 `iter-mul*` 与 `pipe-alusub`、`pipe-combo` 的 `area.rpt` 单列 `ex_stage_0`；`pipe-fwd` 的 `area.rpt` 已归档但无单独 `ex_stage_0` 行（见 §4.1）。
- **仿真汇总（14 个配置 + 1 个 VCS 复核）**：`results/lab2_1/sim_<cfg>/summary.json`（`sim_pipe-fwd_vcs` 仅作基线交叉复核，不重复计数）；全部 `test_count = 56`、`all_passed = true`、`eligible_for_comparison = true`。文件 mtime 介于 20:25:52（sim_pipe-fwd）与 21:30 前后新增配置之间。
- **设计差异来源**：以 `results/lab2_1/rtl_pipe-fwd/` 为基线，与 `configs/lab2_1/<cfg>/` 各 Verilog 文件做逐字节/规范化 diff；并阅读 `configs/lab2_1/{pipe-alusub,pipe-bid,pipe-combo,pipe-earlyld,pipe-nohaz,serial}/design_note.md`。注：本地 `configs/lab2_1/pipe-nofwd/` 仅保存 `pipeline.v`，其余 8 个设计文件未复制到该目录；DSE 汇总/manifest 完整，结论不受影响，复现时需从基线补齐同源文件。`configs/lab2_1/pipe-fwd/` 已存在（基线 9 文件）。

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
# 终态下 14 个配置均有 summary.json；下方循环仅作防御性检查（当前应无输出）
for cfg in ["iter-mul2", "iter-mul4", "iter-mul16", "iter-mul32", "pipe-earlyld"]:
    if not os.path.exists(f"{root}/dse_{cfg}/summary.json"):
        s = json.load(open(f"{root}/sim_{cfg}/summary.json", encoding="utf-8"))
        print("PENDING", cfg, s["mean_cpi"])
```

### 5.3 只读与一致性说明

- 本 note 仅写入 `report/notes/lab21_dse_analysis.md`；未执行 git，未改动 `results/`、`configs/`、`lab2/` 或任何 summary/CSV/RTL 文件。
- 所有表格数值均由终态读取的 `dse_*/summary.json` 与 `sim_*/summary.json` 直接计算；最终 14 个配置全部纳入总表与支配关系判断。`report/notes/` 目录下其他文件（如 cpi_analysis.py、lab21_case_cpi_analysis.md 等）为既有文件，非本 note 生成。
