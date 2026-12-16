# Lab 2（lab2_1 CPU / lab2_2 卷积加速核）助教复现指南

> 用途：报告附录 / 助教验收复现手册。所有命令均在 XLab 课程节点上执行，本地不跑 git、不修改 lab/result 文件。
> 数据快照时间：**初版 2026-12-16 20:55（UTC+8）；终态更新 2026-12-16 21:45（UTC+8）**，取自本地 `results/` 下的 `summary.json` / `sim.log` / `frame_cycles.txt`。终态：lab2_1 14 个配置、lab2_2 9 个配置全部综合完成并通过准入，无“待补”项；下表已用最终结果填齐。

## 0. 环境约定

| 项目 | 值 |
| --- | --- |
| XLab 节点 | `ssh -p 11136 s2400012891@10.129.70.17` |
| 节点上原始实验树 | `~/ai-design-2026/lab2/`（含 `lab2_1/`、`lab2_2/`） |
| 环境初始化（**必须最先执行**） | `source /etc/profile.d/eda.sh`（提供 `xrun`、带有效 license 的 VCS、Genus、`python3`） |
| 主仿真器 | Cadence Xcelium `xrun(64) 21.09-s013` |
| 交叉验证仿真器 | Synopsys VCS `Q-2020.03-SP2-7_Full64` |
| 综合 | Cadence Genus，generic/map/opt = medium，最多 2 CPU，GPDK045 typical 1.2 V 25°C |
| 统一约束 | lab2_1：30 ns 理想时钟；lab2_2：10 ns 理想时钟；功能参数固定 `IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1` |
| 耗时/资源 | 单次综合约 5–10 分钟；节点内存 8 GB，不要并发太多综合；不要把 `build/` 打进提交包 |

## 1. 提交包结构说明（与 README 条目一一对应）

压缩包 `Lab2_Report_team12.zip` 内目录 `Lab2_Report_team12/`，与 README 要求对应如下：

### 1.1 lab2_1（六模块 CPU）

| README 要求条目 | 包内路径 | 当前状态（终态） |
| --- | --- | --- |
| 六个学生模块 | `lab2_1/rtl/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v` | 已有（= `pipe-fwd` 基线，`pipeline.v` sha256 `03b0386f…`） |
| 更新后的 `dse/rtl.f` | `lab2_1/rtl/dse_rtl.f`（原样，9 个规定 RTL、不含 testbench） | 已有 |
| 给定支持模块未改动说明 | `lab2_1/rtl/GIVEN_SUPPORT_NOTES.txt` | 已有 |
| 各配置源码或可复现参数 | `lab2_1/configs/<cfg>/rtl/`（9 个 `.v`：6 学生模块 + `regfile.v/icache.v/cachemem.v`） | 已有全部 14 组（iter-mul1/2/4/8/16/32、pipe-alusub/bid/combo/earlyld/fwd/nofwd/nohaz、serial） |
| 全量仿真 `summary.json` / `cases.csv` | `lab2_1/configs/<cfg>/sim_summary.json`、`sim_cases.csv` | 全部 14/14 齐全（56/56 PASS） |
| 综合 `summary.json` / `summary.csv` | `lab2_1/configs/<cfg>/dse_summary.json`、`dse_summary.csv` | 全部 14/14 齐全 |
| `run_manifest.json` | `lab2_1/configs/<cfg>/run_manifest.json` | 全部 14/14 齐全 |
| `area.rpt` / `timing.rpt` | `lab2_1/configs/<cfg>/area.rpt`、`timing.rpt` | 全部 14/14 齐全（`dse_pipe-fwd/` 亦已有） |
| 报告 PDF | 包根 `Lab2_Report_team12.pdf` | 已有（终版，1,952,756 B） |

### 1.2 lab2_2（参数化卷积加速核）

| README 要求条目 | 包内路径 | 当前状态（终态） |
| --- | --- | --- |
| `src/conv_accel.v` | `lab2_2/rtl/conv_accel.v`（规范版 `P_OC=1`，sha256 `760e008e…`） | 已有 |
| 更新后的 `run/conv.f`、`dse/rtl.f` | `lab2_2/rtl/run_conv.f`、`lab2_2/rtl/dse_rtl.f`（原样，单文件 `src/conv_accel.v`，无新增辅助 RTL） | 已有 |
| 各配置源码或可复现参数 | `lab2_2/configs/<cfg>/conv_accel.v` | 已有全部 9 组（P_OC1/2/3、P_OC2_TK2、P_OC3_TK2/TK2_OVL/TK3/TK5/TK9） |
| 全量功能测试 `sim.log` | `lab2_2/configs/<cfg>/sim.log`（须含 `ALL TEST CASES PASSED (10/10)`） | 已有（全部 9 组 10/10 通过） |
| 综合 `summary.json` / `summary.csv`、`run_manifest.json`、`area.rpt`、`timing.rpt` | `lab2_2/configs/<cfg>/dse_summary.json`、`dse_summary.csv`、`run_manifest.json`、`area.rpt`、`timing.rpt` | 全部 9/9 齐全（`gates.rpt` 仅 P_OC1/2/3 有，非提交硬要求） |
| 三帧周期 `frame_cycles.txt` | `lab2_2/configs/<cfg>/frame_cycles.txt`（C09 第 1 帧、C10 第 1/2 帧与平均值） | 已有（全部 9 组） |
| 报告 PDF | 包根 `Lab2_Report_team12.pdf` | 已有（终版，1,952,756 B） |

### 1.3 可选证据（`EVIDENCE_OPTIONAL/`，非 README 强制）

- `results/lab2_1/audit_report.md`：pipe-fwd 只读审计报告（接口、译码、冒险/前递、DSE 边界、未修改声明；结论 PASS with notes，0 BLOCKER / 0 MAJOR / 1 MINOR / 7 NOTE）。
- `results/lab2_1/difftest/`：随机/定向差分测试脚本 `difftest.py`、`gen_progs.py`，`progs/`（20 个程序）、`rtl_snap/{base,mul1,mul8,nofwd}/`、`difftest_summary.{json,txt}`。
- `results/lab2_1/sim_pipe-fwd_vcs/`：VCS 对 `pipe-fwd` 的 56/56 交叉验证（`README.txt`、`summary.json`、`cases.csv`），mean CPI 与 xrun 一致到全部数字。
- `results/lab2_2/vcs_check/`：VCS 对 `P_OC1` 的 10/10 交叉验证（`README.txt`、`sim.log`、`sim_C03_waves.log`）。
- `results/lab2_1/cleanroom_repro/`、`results/lab2_2/cleanroom_repro/`：节点隔离临时目录 `~/var_clean21`、`~/var_clean22` 的洁净室复现结果（不改动主实验目录；lab2_1 56/56 + CPI 3.160133088，lab2_2 10/10 + 1710 周期）。
- `results/vcd/`：`lab21_04-branch.vcd`、`lab21_05-loop.vcd`、`lab21_12-copy.vcd`、`lab22_C03.vcd`（包内按 5 MB 上限筛选入 `EVIDENCE_OPTIONAL/waveforms/`）；`report/assets/lab22_wave_C03.png` 为 C03 波形图。

## 2. 在 XLAB 节点复现标准基线的完整命令序列

### 2.1 准备：登录、上传/解压原始 lab2 包

```sh
ssh -p 11136 s2400012891@10.129.70.17
source /etc/profile.d/eda.sh            # 必须；否则 VCS license / xrun / genus 不可用
command -v make xrun vcs genus python3  # 自检
ls ~/ai-design-2026/lab2/               # 应含 lab2_1/ lab2_2/ README.md
# 若从压缩包重新开始：将原始 lab2 包上传/解压到 ~/ai-design-2026/，保持 lab2/lab2_1、lab2/lab2_2 相对结构
```

注意：不要覆盖给定的 `regfile.v`、`icache.v`、`cachemem.v`、`sys_defs.vh`、`testbench/`、`test_progs/`、`golden_result/`、`run/`、`dse/`、`Makefile`、`tools/`。

### 2.2 lab2_1：覆盖六模块 → 全量仿真 → 综合

```sh
source /etc/profile.d/eda.sh
cd ~/ai-design-2026/lab2/lab2_1
# 用提交包 lab2_1/rtl/ 的六模块覆盖模板（给定 3 个支持模块保持原样）：
cp <提交包>/lab2_1/rtl/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v verilog/
make xrun                                # 全量 56 例；默认 NAME=baseline
# 控制台应出现：
#   ALL TEST CASES PASSED (56/56)
#   Mean CPI (56 equally weighted cases): 3.160133088
#   Summary: build/sim/xrun/baseline_<时间戳>_<hex>/summary.json
make dse SIM_SUMMARY=build/sim/xrun/baseline_<时间戳>_<hex>/summary.json DSE_ARGS='--name pipe-fwd'
# 结果目录：build/dse/runs/pipe-fwd_<时间戳>_<hex>/
# 期望：status=ok, cell_count=34294, cell_area_um2=150491.32, worst_slack_ns=18.944,
#       timing_met=true, eligible=true, mean_cpi=3.160133088038037
```

单例调试（可选，会覆盖 `build/` 下同名工具目录日志，仅调试用）：`make xrun CASE=00-halt`；`make xrun CASE=04-branch WAVES=1` 生成 VCD。VCS 交叉验证：`make test`（默认 `SIM=vcs`）。

### 2.3 lab2_2：覆盖 conv_accel.v → 全量仿真 → 综合

```sh
source /etc/profile.d/eda.sh
cd ~/ai-design-2026/lab2/lab2_2
cp <提交包>/lab2_2/rtl/conv_accel.v src/conv_accel.v     # 规范版 P_OC=1
make xrun
# 控制台/日志应出现十条 [PASS] 与：ALL TEST CASES PASSED (10/10)
# 日志：build/xrun/sim.log；其中 [FRAME] C09 frame 1 / C10 frame 1 / C10 frame 2 均为
#   "90 outputs in 1710 cycles"，平均 1710.00 周期
make dse DSE_ARGS='--name P_OC1'
# 结果目录：build/dse/runs/P_OC1_<时间戳>_<hex>/
# 期望：status=ok, cell_count=3896, cell_area_um2=14198.258, worst_slack_ns=2.467, timing_met=true
```

可选：`make xrun CASE=C03 WAVES=1`（生成 `build/xrun/conv_accel.vcd`）；VCS 交叉验证 `make vcs`（同样读 `run/conv.f`，日志 `build/vcs/sim.log`）。lab2_2 的 `make dse` **不运行功能测试**，必须先 `make xrun` 确认 10/10 并另存 `sim.log`。

## 3. 每组 DSE 配置的复现说明表

通用流程（每个配置）：在 `~/ai-design-2026/lab2/lab2_1` 或 `lab2_2` 中把对应源码放入规定位置 → `make xrun` 全量 → 立即把 `build/xrun/sim.log`（lab2_2）或 `summary.json`+`cases.csv`（lab2_1）备份到独立目录 → `make dse` → 保存新 `build/dse/runs/<name>_<stamp>_<hex>/` 下的 `summary.json/.csv`、`run_manifest.json`、`area.rpt`、`timing.rpt`（lab2_2 另含 `gates.rpt`）。切换配置前先备份，避免覆盖日志。

### 3.1 lab2_1 各变体（功能规模/测试/约束相同；均为 Xcelium 全量 56/56 通过，除特别注明）

| 配置 | 复现方法（相对 `pipe-fwd` 基线） | 全量仿真 mean CPI | 综合面积 (µm²) / slack / timing |
| --- | --- | --- | --- |
| `pipe-fwd`（基线） | 提交六模块原样（5 级流水 + EX/MEM/WB 前递 + load-use 停顿） | 3.160133088（VCS 交叉验证同值） | 150491.32 / 18.944 ns / MET（eligible） |
| `pipe-nofwd` | **仅替换 `verilog/pipeline.v`** 为 `configs/lab2_1/pipe-nofwd/pipeline.v`（去掉前递 mux 与 `wb_hold`，用 EX/MEM 互锁停顿解决冒险） | 3.545851 | 148890.615 / 19.931 ns / MET（eligible） |
| `pipe-nohaz` | 整套 9 文件替换为 `configs/lab2_1/pipe-nohaz/`（仅 `pipeline.v` 不同：`load_use_stall=1'b0`，依赖编译器/测试程序宽容，见 `design_note.md`） | 3.097330 | 150444.150 / 18.916 ns / MET（eligible） |
| `pipe-bid` | 整套 9 文件替换为 `configs/lab2_1/pipe-bid/`（`if_stage.v`+`pipeline.v` 不同，双向总线仲裁/取指行为变体） | 3.056454 | 150440.969 / 11.773 ns / MET（eligible） |
| `pipe-alusub` | 整套 9 文件替换为 `configs/lab2_1/pipe-alusub/`（仅 `ex_stage.v` 不同，ALU 减法/共享结构变体） | 3.160133 | 147743.906 / 19.194 ns / MET（eligible） |
| `pipe-combo` | 整套 9 文件替换为 `configs/lab2_1/pipe-combo/`（四路组合：alusub + bid + earlyld + nohaz，见 `design_note.md`） | 2.824732 | 148249.758 / 12.356 ns / MET（eligible） |
| `serial` | 整套 9 文件替换为 `configs/lab2_1/serial/`（`pipeline.v` 为单指令多周期 FSM：S_IF→S_EX→[S_MEM]→S_WB） | 4.996970 | 145943.806 / 17.571 ns / MET（eligible） |
| `iter-mul1` | 整套 9 文件替换为 `configs/lab2_1/iter-mul1/`；等价手工改法：`ex_stage.v` 中 `parameter integer MUL_BITS = 1` 且 `pipeline.v` 中 `ex_stage #(.MUL_BITS(1))` 两处同步 | 7.817825 | 141910.848 / 19.352 ns / MET（eligible） |
| `iter-mul2` | 同法，`MUL_BITS=2`（`configs/lab2_1/iter-mul2/`） | 5.425227 | 142421.001 / 19.336 ns / MET（eligible） |
| `iter-mul4` | 同法，`MUL_BITS=4`（`configs/lab2_1/iter-mul4/`） | 4.228927 | 143467.196 / 19.356 ns / MET（eligible） |
| `iter-mul8` | 同法，`MUL_BITS=8`（`configs/lab2_1/iter-mul8/`） | 3.630778 | 144848.474 / 19.354 ns / MET（eligible） |
| `iter-mul16` | 同法，`MUL_BITS=16`（`configs/lab2_1/iter-mul16/`） | 3.347306 | 146476.044 / 19.361 ns / MET（eligible） |
| `iter-mul32` | 同法，`MUL_BITS=32`（`configs/lab2_1/iter-mul32/`） | 3.254401 | 149609.926 / 19.331 ns / MET（eligible） |

说明：`iter-mul*` 为迭代乘法器（`MUL_CYCLES = 64 / MUL_BITS`，每拍处理 `MUL_BITS` 位部分积）；`MUL_BITS` 默认值与 `pipeline.v` 实例化覆盖必须一致，否则综合/仿真不一致。`pipe-nofwd` 在 `configs/lab2_1/pipe-nofwd/` 只保存了差异文件 `pipeline.v`，其余 8 个文件取 `pipe-fwd` 基线；其余配置目录均保存整套 9 文件。复现命令示例（以 `iter-mul1` 为例）：

```sh
cd ~/ai-design-2026/lab2/lab2_1 && source /etc/profile.d/eda.sh
cp <提交包>/lab2_1/configs/iter-mul1/rtl/*.v verilog/
make xrun NAME=iter-mul1      # 得到 build/sim/xrun/iter-mul1_<stamp>_<hex>/summary.json
make dse SIM_SUMMARY=build/sim/xrun/iter-mul1_<stamp>_<hex>/summary.json DSE_ARGS='--name iter-mul1'
```

### 3.2 lab2_2 各变体（均 Xcelium 全量 10/10 通过；周期为 C09 第 1 帧 / C10 第 1 帧 / C10 第 2 帧，三者相同）

| 配置 | 参数（`conv_accel.v` 默认值） | 复现方法 | 三帧各周期 / 平均 | 综合面积 (µm²) / slack / timing |
| --- | --- | --- | --- | --- |
| `P_OC1`（规范/基线） | `P_OC=1`（无 `P_K`） | 提交版 `conv_accel.v`，或 `configs/lab2_2/P_OC1/conv_accel.v` | 1710 / 1710.00 | 14198.258 / 2.467 ns / MET（3896 cells） |
| `P_OC2` | `P_OC=2` | 改 `parameter integer P_OC = 2` 或用 `configs/lab2_2/P_OC2/conv_accel.v` | 1170 / 1170.00 | 16009.644 / 2.441 ns / MET（4610 cells） |
| `P_OC3` | `P_OC=3` | `configs/lab2_2/P_OC3/conv_accel.v` | 630 / 630.00 | 18146.982 / 2.273 ns / MET（5488 cells） |
| `P_OC2_TK2` | `P_OC=2, P_K=2` | `configs/lab2_2/P_OC2_TK2/conv_accel.v` | 690 / 690.00 | 25149.483 / 0.005 ns / MET（7995 cells） |
| `P_OC3_TK2` | `P_OC=3, P_K=2` | `configs/lab2_2/P_OC3_TK2/conv_accel.v`（双参数版本，每拍 `P_OC*P_K=6` 乘加） | 390 / 390.00 | 30123.360 / 0.521 ns / MET（9827 cells） |
| `P_OC3_TK2_OVL` | `P_OC=3, P_K=2` + 乒乓累加 bank | `configs/lab2_2/P_OC3_TK2_OVL/conv_accel.v`（EMIT 与下一组 CALC 重叠） | 303 / 303.00 | 33151.360 / 0.023 ns / MET（11000 cells） |
| `P_OC3_TK3` | `P_OC=3, P_K=3` | `configs/lab2_2/P_OC3_TK3/conv_accel.v` | 270 / 270.00 | 39591.946 / 0.002 ns / MET（13788 cells） |
| `P_OC3_TK5` | `P_OC=3, P_K=5` | `configs/lab2_2/P_OC3_TK5/conv_accel.v` | 210 / 210.00 | 58228.074 / 0.000 ns / MET（21674 cells） |
| `P_OC3_TK9` | `P_OC=3, P_K=9` | `configs/lab2_2/P_OC3_TK9/conv_accel.v` | 150 / 150.00 | 95090.133 / 0.000 ns / MET（37150 cells） |

说明：`P_OC` 为输出通道并行度，`P_K` 为卷积核抽头（tap）并行度；`P_OC1/2/3` 三份源码不含 `P_K`（纯输出通道并行）；`P_K` 只在 `P_OC2_TK2`、`P_OC3_TK2/TK3/TK5/TK9` 及 `OVL` 变体中出现。直接改默认值的做法（DSE_AREA 推荐）：

```sh
cd ~/ai-design-2026/lab2/lab2_2 && source /etc/profile.d/eda.sh
cp <提交包>/lab2_2/configs/P_OC3_TK5/conv_accel.v src/conv_accel.v   # 或手工改 P_OC / P_K 默认值
make xrun && cp build/xrun/sim.log <备份目录>/sim_P_OC3_TK5.log
python3 dse/dse.py run --name P_OC3_TK5        # 等价于 make dse DSE_ARGS='--name P_OC3_TK5'
```

注意：`--param 参数名=整数` 只影响该次综合、不传给 `make xrun`，因此每配置须先改默认值并跑通 10/10，再综合；综合后的快照/参数记录在 `run_manifest.json`。平均周期数 `frame_cycles.txt` 由 `sim.log` 中三条 `[FRAME]` 行计算（`(C09f1 + C10f1 + C10f2)/3`）。

## 4. 常见问题与注意事项

1. **必须 `source /etc/profile.d/eda.sh`**：每个新 shell 都要执行；否则 VCS 报 license 失败、`xrun`/`genus`/`python3` 找不到或版本不对。自检 `command -v make xrun vcs genus python3`。
2. **改 RTL 后必须重跑仿真与综合**：lab2_1 的 `make dse` 会校验 `SIM_SUMMARY` 是否 56/56 全通过，且 `rtl_fingerprint`（9 个 RTL 文件）、`validation_fingerprint`（测试环境）须与当前一致，否则拒绝合并 CPI 或标记 `eligible=false`；不要复用旧 summary。lab2_2 的 dse 入口不做功能校验，靠人工保证“仿真日志与综合对应同一份 `conv_accel.v`”。
3. **单例运行会覆盖日志**：lab2_1 单例写到 `build/sim/xrun/<name>_<stamp>_<hex>/`（独立目录）；lab2_2 的 `make xrun CASE=C03 WAVES=1` / `make vcs CASE=...` 会覆盖 `build/xrun/sim.log`（或 `build/vcs/sim.log`）。每组配置全量通过后先复制 `sim.log`/`summary.json`/`cases.csv` 到独立目录再调试；综合入口不会备份日志。`WAVES=1` 才生成 VCD（lab2_1 按用例、lab2_2 为 `conv_accel.vcd`），VCD 体积大，打包前按大小筛选。
4. **节点资源 8 GB**：Genus 已限最多 2 CPU；不要同时开多个 `make dse`（每个占用数 GB），一次只跑一个配置；编译/综合目录 `build/` 不要提交。DSE 库 `build/dse/lib/aiarch_lab2_1.lib`（或 `_lab2_2.lib`）首次自动生成，之后校验复用，可用 `make dse-lib` 预生成。
5. **`make` 目标差异**：lab2_1 默认目标是 `make test`（VCS），`make xrun` 用 Xcelium，两者都支持 `CASE=`/`WAVES=1`；lab2_2 默认 `make vcs`，`make xrun` 用 Xcelium，两者都支持 `CASE=C01..C10`/`WAVES=1`。
6. **期望输出样例**：
   - lab2_1 全量：`ALL TEST CASES PASSED (56/56)`，下一行 `Mean CPI (56 equally weighted cases): 3.160133088`，末行 `Summary: build/sim/xrun/<rundir>/summary.json`；运行目录 `build/sim/xrun/<name>_<UTC时间戳>_<8位hex>/`（默认 `name=baseline`），含 `summary.json`（`all_passed/test_count/full_suite/mean_cpi/rtl_fingerprint/input_files/validation_fingerprint`）与 `cases.csv`（每例 `case,status,cycles,instructions,cpi,terminal_status,...`）。
   - lab2_1 综合目录 `build/dse/runs/<name>_<stamp>_<hex>/`：`summary.json`（`status/cell_count/cell_area_um2/worst_slack_ns/timing_met/mean_cpi/eligible/rtl_fingerprint/comparison_fingerprint/validation_fingerprint`）、`summary.csv`、`area.rpt`、`timing.rpt`、`genus.log`、`mapped.v`、`mapped.sdc`、`run_manifest.json`。
   - lab2_2 全量：十条 `[PASS] Cxx ...`（10 个实例并发，完成顺序不定），汇总 `ALL TEST CASES PASSED (10/10)`；每个用例含 `[FRAME] Cxx frame n: 90 outputs in N cycles`。日志 `build/xrun/sim.log` 或 `build/vcs/sim.log`（VCS 另有 `build/vcs/compile.log`）。
   - lab2_2 综合目录：`summary.json`（`status/architecture_params/functional_params/clock_period_ns/cell_count/cell_area_um2/worst_slack_ns/timing_met/mapped_top`）、`summary.csv`、`area.rpt`、`gates.rpt`、`timing.rpt`、`genus.log`、`mapped.v/.sdc`、`run_manifest.json`；`mapped_top` 形如 `conv_accel_IN_H5_IN_W6_IN_C2_OUT_C3_K_H3_K_W3_STRIDE1_PAD1`。
7. **仅 `eligible=true` 且 `timing_met=true` 的配置可纳入 Pareto 比较**（lab2_1 还需全 56 例通过产生 `mean_cpi`）；不同配置的 `comparison_fingerprint` 应一致，`validation_fingerprint` 应一致。时序违例时入口仍返回成功退出码，需查 `timing_met`。初始空模板综合会被标 `empty_design` 失败。
8. **本工作区工作副本说明**：`lab2/lab2_1/verilog/pipeline.v` 已是基线 `pipe-fwd`（sha256 `03b0386f…`，与 `results/lab2_1/rtl_pipe-fwd/pipeline.v` 及提交包 `lab2_1/rtl/pipeline.v` 一致），可直接用于复现；`lab2/lab2_1` 仍缺 `golden_result/`（仅 XLab 节点/忽略项）。若工作副本被改回变体，须以提交包 `lab2_1/rtl/pipeline.v`（`03b0386f…`）覆盖。`lab2/lab2_2/src/conv_accel.v` 已是规范版 `P_OC=1`（`760e008e…`）。

## 5. 文件指纹与校验方法

`summary.json` 中的 `rtl_fingerprint` 是 9 个 RTL 源文件的组合指纹（lab2_1）/ 综合源清单快照（lab2_2），配合逐文件 sha256 即可核对“提交源码 ↔ 仿真结果 ↔ 综合结果”一致：

```sh
# 单文件 / 整目录 sha256（Linux 节点与 Git Bash 通用）
sha256sum verilog/*.v src/conv_accel.v
sha256sum /path/to/提交包/lab2_1/rtl/*.v /path/to/提交包/lab2_2/rtl/conv_accel.v
# 整包清单（按相对路径排序输出，便于 diff）
(cd /path/to/Lab2_Report_team12 && find . -type f ! -name MANIFEST.txt ! -name manifest.json -print0 \
  | sort -z | xargs -0 sha256sum > /tmp/pkg_sha256.txt)
# 交叉比对：提交包 rtl 与 results 快照
diff <(cd <包>/lab2_1/rtl && sha256sum *.v | sort) <(cd results/lab2_1/rtl_pipe-fwd && sha256sum *.v | sort)
```

参考指纹（sha256）：

| 文件 | sha256 |
| --- | --- |
| `lab2_1/rtl/pipeline.v`（pipe-fwd） | `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c` |
| `lab2_1/rtl/if_stage.v` / `id_stage.v` | `f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0` / `5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa` |
| `lab2_1/rtl/ex_stage.v` / `mem_stage.v` / `wb_stage.v` | `15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe` / `a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559` / `bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4` |
| 给定 `regfile.v` / `icache.v` / `cachemem.v`（未修改） | `1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa` / `c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1` / `36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508` |
| `lab2_2/rtl/conv_accel.v`（P_OC=1） | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` |
| 变体 `pipeline.v`：pipe-nofwd / pipe-nohaz / pipe-bid / serial | `7755ae25…` / `bf688557…` / `c455061e…` / `b4f55f44…`（均为**变体**文件哈希，基线 `pipe-fwd` 为 `03b0386f…`；全量值见 `results/` 对应 `summary.json` 的 `rtl_fingerprint` 与文件本身） |
| 变体 `ex_stage.v`：iter-mul1 / pipe-alusub | `9fa2af82…` / `b2da9da7…` |

比对要点：`sim_*/summary.json` 与 `dse_*/summary.json` 的 `rtl_fingerprint` 必须一致（如 pipe-fwd 均为 `06bee11447dc…`）；`pipe-fwd` 的 `simulation_summary_sha256`=`22f64f5d…`、`comparison_fingerprint`=`93bc6179…`、`validation_fingerprint`=`bedbd8b4…`，其他配置的 `comparison_fingerprint`/`validation_fingerprint` 应与之相同。

## 6. 交付物清点（终态）

| 类别 | 已存在 | 待补/备注 |
| --- | --- | --- |
| lab2_1 仿真 | `sim_pipe-fwd`、`sim_pipe-fwd_vcs`、`sim_pipe-nofwd`、`sim_pipe-nohaz`、`sim_pipe-bid`、`sim_pipe-alusub`、`sim_pipe-combo`、`sim_pipe-earlyld`、`sim_serial`、`sim_iter-mul1/2/4/8/16/32`（全部 14 个配置 + VCS 复核，均 56/56 PASS）；`cleanroom_repro`；`difftest`（20 程序 + 差分汇总） | 无 |
| lab2_1 综合 | 全部 14 个 `dse_*`（均含 summary.json/csv、run_manifest.json、area.rpt、timing.rpt；`dse_pipe-fwd`/`dse_pipe-nofwd` 另有 `gates.rpt`） | 无（`iter-mul2/4/16/32`、`pipe-combo`、`pipe-earlyld` 均已补齐） |
| lab2_2 仿真 | `sim_P_OC1/2/3`、`sim_P_OC2_TK2`、`sim_P_OC3_TK2/TK2_OVL/TK3/TK5/TK9`（均 10/10 PASS）；`vcs_check`；`cleanroom_repro` | 无 |
| lab2_2 综合 | 全部 9 个 `dse_P_*`（summary/csv/area/timing/manifest/frame_cycles；`gates.rpt` 仅 P_OC1/2/3） | 无（其余 6 组均已完成综合；可选补 `gates.rpt`/`genus.log`/`mapped.*`） |
| 报告/打包 | `report/package_submission.py`、`report/build_report.py`、`report/finalize.py`、`report/vcd_plot_lab21.py`、`report/vcd_plot_lab22.py`、`report/assets/lab22_wave_C03.png`、`report/Lab2_Report_team12.pdf`（1,952,756 B，终版）、`submission/Lab2_Report_team12.zip`（4,132,673 B，终版，399 条目）及解包目录（`MANIFEST.txt`、`manifest.json`、14 + 9 个配置、`EVIDENCE_OPTIONAL/`，无 `PENDING.txt`） | 无（`manifest.json` 中 `pending=[]`） |
