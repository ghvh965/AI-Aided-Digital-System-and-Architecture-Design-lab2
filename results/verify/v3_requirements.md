# Lab 2 最终交付物 — 原始作业要求逐条核对（v3_requirements）

- 核对日期：2026-12-16（本地工作区 `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`）
- 核对对象（终态）：
  - `submission/Lab2_Report_team12.zip`（3,197,746 B，SHA-256 `00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255`，394 个条目，`zipfile.testzip()` = None，无损坏）
  - `report/Lab2_Report_team12.pdf`（1,569,913 B，SHA-256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97`；PDF 1.4，12 页，标题元数据 `Lab 2 实验报告（第 12 组）`；与 zip 内 `Lab2_Report_team12/Lab2_Report_team12.pdf` 同哈希）
  - `submission/Lab2_Report_team12/`（已展开目录，394 个文件，与 zip 逐文件哈希 0 差异）
  - `lab2/lab2_1/verilog/`（最终基线 9 个 .v）、`lab2/lab2_2/src/conv_accel.v`（最终基线）、`configs/`、`results/`
- 原始课程包（只读）：`C:\Users\DELL\Downloads\lab2\lab2`（`README.md`、`lab2_1/README.md`、`lab2_1/DSE_AREA.md`、`lab2_2/README.md`、`lab2_2/DSE_AREA.md`，共 5 个 md；包内无其它 REPORT/评分细则/模板文件）
- 方法：Python `zipfile` 逐条列包 + SHA-256；PyMuPDF 1.27.2.3 提取 PDF 全文/元数据；对给定文件做全树与抽样 SHA-256 比对；对每个配置用 `lab2_1/run/common.py` 的 `load_design()` 算法**重算** `rtl_fingerprint` 并与包内 `sim_summary.json` / `dse_summary.json` 对比；重算 Pareto 前沿；逐项读 `summary.json` / `sim.log` / `frame_cycles.txt` / `run_manifest.json`。
- 本文件是本次核对唯一写入的文件；未修改任何其它文件，未执行 git。

---

## 1. 从课程包提取的显式要求

### 1.1 通用（`README.md`）

| ID | 要求（原文，来源行） |
|---|---|
| G-01 | 「由各组组长将 PDF 报告和源码、结果文件压缩包上传至教学网。」(`README.md:3`) |
| G-02 | 「CPU 应全量通过 56/56，卷积核应全量通过 10/10。」(`README.md:31`) |
| G-03 | 「不要修改给定支持模块、公开测试、Golden Model 或验收条件来获得通过。」(`README.md:33`) |
| G-04 | 「CPU 比较标准单元面积与 56 例等权平均 CPI；卷积核比较标准单元面积与指定三帧的平均周期数。每部分内部保持相同的功能规模、库和综合约束。」(`README.md:37`) |
| G-05 | 「**不要求穷举所有设计方向或参数组合。CPU 和卷积核各自挑选几个感兴趣的方案或配置进行比较即可。** 重点是观察面积与性能变化，并分析原因和取舍。Pareto 前沿只针对实际探索的有效候选即可。」(`README.md:39`) |
| G-06 | 「报告说明两部分的设计思路、AI 生成与修改过程、接口及时序、全量测试结果、必要波形和设计探索结论。保留每组配置的源码或可复现参数、全量日志及综合汇总，使助教可以将提交的源码放回原始文件包复现。」(`README.md:43`) |
| G-07 | 「报告命名为 `Lab2_Report_teamxx.pdf`，压缩包命名为 `Lab2_Report_teamxx.zip`，`teamxx` 替换为本组编号。具体源码和文件清单要求见各子目录 README。只提交需要的日志和结果文件，不要打包整个 `build/`、PDK、仿真器编译目录或其他临时文件。」(`README.md:45`) |
| G-08 | 运行方式：`make test`（CPU，默认 VCS，亦可 `make xrun`）；`make vcs`（亦可 `make xrun`，卷积核）(`README.md:13-30`) |
| G-09 | 报告格式/页数：5 个 md 中**没有任何**报告模板、章节模板或页数上限规定；`lab2_2/README.md:122` 仅称「一份简短实验报告」。 |

### 1.2 lab2_1（`lab2_1/README.md`、`lab2_1/DSE_AREA.md`）

| ID | 要求（原文，来源行） |
|---|---|
| C-01 | 「用 AI 实现 `verilog/` 中以下六个模块 … `if_stage.v id_stage.v ex_stage.v mem_stage.v wb_stage.v pipeline.v`」「模板只保留 IO，内部硬件由你设计」(README:3-8) |
| C-02 | 「保留顶层模块 `pipeline` 的端口及其含义；内部阶段可以增加控制端口和辅助模块，新增 RTL 文件须加入 `dse/rtl.f`，仿真和综合均读取该清单。」(README:10) |
| C-03 | 「保留并使用给定的 `regfile.v`、`icache.v`、`cachemem.v`；不要修改支持模块、指令定义、存储器模型、公开测试或 `golden_result`。外部存储器固定为 64 KiB、原模型 4 周期延迟。复位后从 PC=0 执行。`pipeline_commit_NPC` 报告提交指令的 PC+4，`pipeline_completed_insts` 为 0 或 1；… HALT 应作为一条提交指令报告，再停止；非法指令不提交，用 `pipeline_error_status` 报告。」(README:16) |
| C-04 | 「通过全部测试时输出 `ALL TEST CASES PASSED (56/56)`」「初始空模板不能通过测试」(README:29) |
| C-05 | 「比较指标为 56 个程序各自 CPI 的算术平均 … `mean_CPI = (CPI_1 + … + CPI_56) / 56`」「每个程序等权 … 只有全部 56 个程序通过才产生可用于比较的 `mean_cpi`」(README:53-59) |
| C-06 | 「统一综合约束为 30 ns 理想时钟；只比较功能全部通过且满足该时序目标的配置。面积为完整 CPU 核的标准单元面积，包含给定寄存器文件和指令缓存，不包含外部存储器模型。面积和平均 CPI 均越小越好；没有其他有效配置同时不大于两项且至少一项更小时，该配置属于本次候选中的 Pareto 前沿。」(README:63) |
| C-07 | 「提交实现的六个模块、所需辅助 RTL/头文件和更新后的 `dse/rtl.f`，以及对应全量测试和面积/CPI 汇总结果。每组配置保留对应源码或可复现参数、完整仿真 `summary.json`、综合 `summary.json`/`summary.csv` 和 `run_manifest.json`。」(README:65) |
| C-08 | 「设计空间探索不要求穷举所有微架构或参数组合，也不要求把上述方向全部实现。挑选几个自己感兴趣的方案或配置比较…」(README:61) |
| C-09 | DSE 入口/条件：「先让当前实现通过全部 **56 个测试**，再取得同一实现的综合面积」「新增硬件源文件时，将相对 `lab2_1` 的路径加入 `dse/rtl.f`…配置名称只用于标记结果，不改变电路」；工具 Genus medium / 2 CPU；GPDK045 typical 1.2 V 25 °C；30 ns 理想时钟；IO 延迟各 1 ns、输入 transition 0.1 ns、输出负载 0.01 pF；面积 = CPU 核标准单元 `Cell Area`（µm²）(DSE_AREA:3,30,35-40) |
| C-10 | 「比较各配置的 **面积、平均 CPI**，两项越小越好。另一个配置两项都不大于当前配置、且至少一项更小时，当前配置被支配；未被支配的配置组成采样范围内的 Pareto 前沿。」「仅将 `eligible=true` 的结果纳入比较，即相同实现通过全部 56 例且 `timing_met=true`…不同配置的 `comparison_fingerprint` 和 `validation_fingerprint` 应分别一致」(DSE_AREA:61-65) |
| C-11 | 综合产物：`summary.json`/`summary.csv`、`area.rpt`/`timing.rpt`、`genus.log`、`mapped.v`/`mapped.sdc`、`run_manifest.json`、源文件快照及 `simulation_summary.json`（DSE_AREA:46-53，描述运行目录内容） |

### 1.3 lab2_2（`lab2_2/README.md`、`lab2_2/DSE_AREA.md`）

| ID | 要求（原文，来源行） |
|---|---|
| K-01 | 「在 `src/conv_accel.v` 中编写可综合的 Verilog RTL，实现一个参数化的二维卷积加速核。」(README:3) |
| K-02 | 「参数 … 以上参数在实例化时确定，不能写死为默认值。」(README:13-21) |
| K-03 | 「保留顶层模块名 `conv_accel`、参数名及全部端口。可以添加内部模块；如新增源文件，请同时将文件路径加入仿真清单 `run/conv.f` 和综合清单 `dse/rtl.f`，后者不要加入 testbench。」(README:38) |
| K-04 | 接口与时序规则 1–5（复位/装载/启动/输出/结束与复用）(README:55-65)；数值规则：互相关、signed 8×8 → 精确 signed 32 累加、无偏置/截断/饱和 (README:11-34) |
| K-05 | 「全部通过时会看到十条 `[PASS]` 和汇总 `ALL TEST CASES PASSED (10/10)`」「单例出现 `TEST CASE C03 PASSED` 只表示这一例通过 … 提交全量通过的日志」「每组配置全量通过后，请先将日志、源码及参数记录保存到独立目录」(README:101-103,117) |
| K-06 | §4 提交内容：「`src/conv_accel.v` 和你编写的辅助 RTL/头文件，以及更新后的 `run/conv.f`、`dse/rtl.f`，**保留相对目录结构**。」(README:121) |
| K-07 | 「一份简短实验报告：说明采用的数据流、输入与权重如何缓存或复用、AI 生成与修改过程，以及设计探索中的取舍。」(README:122) |
| K-08 | 「每组配置的全量功能测试 `sim.log`、综合 `summary.json`/`summary.csv` 和 `run_manifest.json`，以及对应源码或可复现参数。在报告中列出 C09 第 1 帧、C10 第 1/2 帧的周期数、平均值、面积和时序结果。功能测试和综合必须对应同一配置，确保助教能复现。」(README:123) |
| K-09 | 「设计空间探索不要求穷举所有数据流、优化方向或参数组合。挑选几个自己感兴趣的方案或配置，记录面积和指定 benchmark 的平均周期数，并分析取舍即可；不要求把所有数据流都实现一遍。」(README:7) |
| K-10 | 「只有功能全部通过且满足统一 10 ns 时序目标的配置，才纳入周期数与面积的帕累托比较。该入口不会自动执行功能测试。」(DSE_AREA:3) |
| K-11 | 固定条件：综合顶层 `conv_accel`；`IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1`；GPDK045 typical 1.2 V 25 °C；**10 ns** 理想时钟；输入/输出延迟 1 ns、输入 transition 0.1 ns、输出负载 0.01 pF；面积 = 顶层标准单元 `Cell Area`（µm²）(DSE_AREA:68-84) |
| K-12 | 「统一 benchmark 为 **C09 第 1 帧、C10 第 1 帧和第 2 帧** … 平均周期数 = (C09 第1帧周期数 + C10 第1帧周期数 + C10 第2帧周期数) / 3」「面积取该配置一次综合所得的 `cell_area_um2`」「如果另一个配置两项都不大于当前配置且至少一项更小，当前配置就被支配；未被其他有效配置支配的点组成帕累托前沿。」「注意保存每组配置对应的全量日志」(DSE_AREA:108-118) |
| K-13 | 探索方式：`--param 参数名=整数` 覆盖本次综合参数；或「先将 RTL 中的架构参数默认值改为待测值，跑通功能测试，再运行综合」；`architecture_params` 未定义的参数不能作为有效探索变量 (DSE_AREA:44-65) |

---

## 2. 独立复核结果（重算/比对）

### 2.1 给定文件未被修改（SHA-256）

- 全树比对 `lab2/`（159 文件） vs 原始包（439 文件）：**仅 7 个学生文件不同**（`lab2_1/verilog/{if_stage,id_stage,ex_stage,mem_stage,wb_stage,pipeline}.v`、`lab2_2/src/conv_accel.v`），其余全部逐字节相同。
- 原始包独有 = 280 个 `lab2_1/golden_result/*`（工作区副本未复制该目录；见 G-4 缺口）。`test_progs` 112/112 文件两边一致。
- 抽样哈希（附录 B）：regfile.v、icache.v、cachemem.v、sys_defs.vh、testbench.sv、mem.v、run/common.py、run/run_tests.py、dse/{dse.py,dse_lib.py,core_area.v,ideal_clock.sdc,synth_area.tcl,rtl.f}、Makefile、run_tests.sh、tools/*、conv_accel_tb.sv、run/conv.f、dse/rtl.f（lab2_2）、conv.f 等 32 个抽样文件全部 `OK`（工作区 == 原始包）。
- `GIVEN_SUPPORT_NOTES.txt`（zip 内 `lab2_1/rtl/`）记录的 5 个 SHA-256 与我从原始包算得的值一致。

### 2.2 模块名 / 参数 / 端口 vs 模板

| 对象 | 结论 |
|---|---|
| `lab2_1/verilog/pipeline.v`（最终基线 + 14 个配置快照） | 模块名 `pipeline`、参数表（空）、端口表与模板**逐项相同**（14/14） |
| `lab2_1/verilog/if_stage.v` | 模块名相同；新增 `input wire front_stall`（内部阶段端口） |
| `lab2_1/verilog/id_stage.v` | 模块名相同；新增 5 个输出：`id_dest_we_out, id_rs1_idx_out, id_rs2_idx_out, id_uses_rs1_out, id_uses_rs2_out` |
| `lab2_1/verilog/ex_stage.v` | 模块名相同；新增 `output wire [63:0] ex_branch_target_out` |
| `lab2_1/verilog/mem_stage.v` | 模块名/端口表与模板**完全相同** |
| `lab2_1/verilog/wb_stage.v` | 模块名相同；新增 `input wire mem_wb_reg_write, input wire mem_wb_illegal` |
| `lab2_2/src/conv_accel.v`（最终基线） | 模块名 `conv_accel`、端口表与模板**逐项相同**；参数 = 原 8 个（`IN_H=5, IN_W=6, IN_C=2, OUT_C=3, K_H=3, K_W=3, STRIDE=1, PAD=1`）+ **仅新增 `P_OC = 1`**；**不存在 `P_K`** |
| `lab2_2` 9 个配置快照 | 模块名/端口表均与模板相同；原 8 参数前缀/默认值保持（9/9）；`P_OC1/P_OC2/P_OC3` 为 8+`P_OC`；6 个 TK 变体（`P_OC2_TK2, P_OC3_TK2, P_OC3_TK2_OVL, P_OC3_TK3, P_OC3_TK5, P_OC3_TK9`）为 8+`P_OC`+`P_K`（默认值分别与报告表中 P_OC/P_K 一致） |
| 内部阶段加端口是否合规 | 合规。`lab2_1/README.md:10` 明确「内部阶段可以增加控制端口和辅助模块」，仅顶层 `pipeline` 端口须保持；`dse/rtl.f` 无需新增条目（无新 RTL 文件） |

### 2.3 指纹/产物一致性（可复现性的硬证据）

- **lab2_1：14/14 配置** 用包内 `configs/<cfg>/rtl/*.v`（9 个）+ 原始 `dse/rtl.f` + 原始 `sys_defs.vh` 按 `common.py:load_design()` 重算 `rtl_fingerprint`，结果与包内 `sim_summary.json` 的 `rtl_fingerprint` **及** `dse_summary.json` 的 `rtl_fingerprint` 全部一致（14/14）。`dse_summary.json` 的 `simulation_summary_sha256` 与包内 `sim_summary.json` 哈希 14/14 一致（`sim_summary.json` 内容与 `results/lab2_1/sim_<cfg>/summary.json` 逐字节相同）。
- **lab2_1 最终基线** `lab2_1/rtl/` 六个模块 + 原始给定支持文件重算得 `06bee11447dc…7bb0d`，等于 `configs/pipe-fwd` 的 sim/dse 指纹 → 提交的六个模块正是 56/56、mean CPI 3.160133088 与面积 150,491.32 µm² 对应的 RTL。
- 全部 14 配置：`eligible=true`、`timing_met=true`、`functional_test="passed_56_of_56"`；`validation_fingerprint` 全为 `bedbd8b4…5267`、`comparison_fingerprint` 全为 `93bc6179…5b085`（一致）。
- **lab2_2：9/9 配置**，包内 `configs/<cfg>/conv_accel.v` 的 SHA-256 == 同目录 `run_manifest.json` 的 `input_files.src/conv_accel.v.sha256`；`P_OC1` 的该哈希 `760e008e…337f4` == 工作区最终 `lab2/lab2_2/src/conv_accel.v`。包内 `sim.log` 9/9 含 10 条 `[PASS]`、0 条 `[FAIL]`、`ALL TEST CASES PASSED (10/10)`；`frame_cycles.txt` 与 `sim.log` 三条 `[FRAME] C09/C10` 数值、与报告表 9/9 一致；`dse_summary.json` 9/9 `timing_met=true`、`status="ok"`、8 个功能参数与统一 benchmark 一致、`clock_period_ns=10.0`。
- 包内 `lab2_2/configs/<cfg>/` 72 个文件与 `results/lab2_2/{dse_,sim_}*` 对应文件逐字节相同；`lab2_1/configs/<cfg>/` 98 个文件与 `results/lab2_1/` 逐字节相同。

### 2.4 报告 ↔ 数据

- **Pareto 重算**：lab2_1 前沿（最小化面积、mean CPI）= `pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1`（7 个，`serial` 被 `iter-mul8` 支配；`pipe-fwd/bid/nohaz/earlyld/nofwd/iter-mul32` 被 `pipe-combo` 支配）——与报告表 ★（7 处）及正文列表**完全一致**。lab2_2 前沿 = 除 `P_OC2_TK2`（被 `P_OC3` 支配）之外的全部 8 个——与报告 ★（8 处）及正文列表**完全一致**。
- **表内数值**：lab2_1 14 行（面积、单元数、worst slack、mean CPI、面积 Δ、CPI Δ）与 `results/lab2_1/dse_*/summary.json` 逐项吻合（附录 A）；lab2_2 9 行（面积、单元数、slack、C09 f1 / C10 f1 / C10 f2、平均周期、Δ）与 `results/lab2_2/dse_*/summary.json` + `frame_cycles.txt` 逐项吻合（附录 A）。
- **正文可核数字**：总指令数 169,659（= cases 求和）✓；4 个非法指令终止用例（badnewarr/badsub/bubble/char_at_test，`terminal_status=3`）✓；`00-halt`/`halt` CPI=10 ✓；CPI 最高 10 例占 56×mean 的 34.3%（「大约三分之一」）✓；`03-mult-add-parallel` 40,115 拍 ✓；「寄存器文件 + icache 占面积约 82%」（`area.rpt`：102,071.713 + 21,475.163 = 123,546.876 / 150,491.320 = 82.1%）✓。
- **证据互证**：`EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs/summary.json` = VCS 56/56、mean CPI 逐位相同、同 `rtl_fingerprint`；`cleanroom_repro/summary.json` = xrun 56/56、同指纹；`lab2_2/cleanroom_repro/sim.log` 与 `lab2_2/vcs_check/sim.log` 均 10/10 且三帧 1710；`difftest_summary.txt` 20 程序 × 3 变体 0 失配；`lab2_2/audit_report.md` 记有「2220 组合法随机参数」。
- **包内报告 = 最终 PDF**（哈希相同，12 页，6 张插图：图 2-1、2-2、3-1、3-2、3-3、3-4）。

### 2.5 zip / manifest

- zip：394 个条目全部为文件（无目录条目）= `manifest.json` 列出的 392 个 payload + `MANIFEST.txt` + `manifest.json`；解压后 9,074,329 B；无 `build/`、`__pycache__/`、`.git/`、`xcelium.d/`、`csrc/`、PDK 等路径；扩展名分布 v 178 / json 64 / rpt 46 / csv 39 / s 20 / txt 17 / log 12 / png 6 / vcd 4 / f 3 / md 2 / py 2 / pdf 1。
- `manifest.json`：`team="team12"`、`package="Lab2_Report_team12"`、`pending=[]`、`totals={"payload_files":392,"payload_bytes":8855490,"pending_items":0}`；392/392 条 `sha256` 与 `size` 与 zip 内容**全部一致**；唯一未被 manifest 记录的文件是 `MANIFEST.txt` 自身（自引用，正常）。`MANIFEST.txt` 中「PENDING - expected items not yet present (0)」。
- 团队标识扫描：zip 全部文本文件只出现 `team12`（9 处），无其它组号；文件名只含 `team12`；`manifest.json` 与 `MANIFEST.txt` 均为 team12；无 `team1/team2/team01` 等误写。

---

## 3. 逐条合规矩阵

状态：MET = 满足；PARTIAL = 部分满足/措辞与实物有出入；MISSING = 缺失；N/A = 不适用。

### 3.1 通用（root README）

| 要求 | 满足位置 | 状态 | 证据 |
|---|---|---|---|
| G-01 上传 PDF 报告 + 源码/结果压缩包 | `report/Lab2_Report_team12.pdf`；`submission/Lab2_Report_team12.zip` | MET | 两者存在；zip 内含同名 PDF（同哈希） |
| G-02 CPU 56/56、卷积核 10/10 | `configs/lab2_1/pipe-fwd/sim_summary.json`（56/56）、`lab2_2/configs/P_OC1/sim.log`（10/10） | MET | 56 个 case 全 `PASS`，`all_cases_passed=true`；10 `[PASS]` + `ALL TEST CASES PASSED (10/10)`；另 VCS 与洁净室复现各一套 |
| G-03 不修改给定支持模块/公开测试/golden/验收条件 | `lab2/lab2_1/…`、`lab2/lab2_2/…` | MET | 全树 + 32 文件抽样 SHA-256 一致（§2.1）；`dse/rtl.f`、`run/conv.f` 与原始一致；`golden_result` 未在工作区（未改，见 G-4） |
| G-04 同一测试集/库/约束，面积 vs 56 例等权 CPI / 三帧平均周期 | 报告 §2.5、§3.5 | MET | 30 ns vs 10 ns；GPDK045；56 个 case 等权；三帧平均；全部配置同 `validation/comparison_fingerprint`（lab2_1） |
| G-05 不要求穷举；各挑几个方案；Pareto 只针对实际有效候选 | 报告 §2.5（14 配置）/§3.5（9 配置） | MET | lab2_1 14 个、lab2_2 9 个配置，均为实测；Pareto 已在实测集上重算一致 |
| G-06 报告内容 + 每组源码/参数、全量日志、综合汇总可复现 | 报告 §1–§4；`lab2_1/configs/*`、`lab2_2/configs/*` | MET | 六模块/参数/配置文件、sim 记录、dse 汇总、manifest 齐全；`rtl_fingerprint` 可重算（14/14）；目录层级映射见 G-2 |
| G-07 命名 `Lab2_Report_teamxx.pdf/.zip`；只打包需要的文件 | 文件名、manifest、报告标题、PDF 元数据 | MET | 全部为 `team12`（§2.5）；无 build/PDK/编译目录/临时文件 |
| G-08 运行方式 | 报告 §4.2 | MET | 与 `lab2_1/Makefile`（`test/vcs/xrun/dse/dse-lib`、`SIM_SUMMARY`、`DSE_ARGS`）、`lab2_2/Makefile`（`vcs/xrun/dse/dse-lib`、`DSE_ARGS`）逐条对得上 |
| G-09 报告格式/页数限制 | — | N/A | 原始 5 个 md 未规定模板或页数；PDF 12 页，lab2_2 部分约 4 页，符合「简短实验报告」的定性要求 |

### 3.2 lab2_1（README / DSE_AREA）

| 要求 | 满足位置 | 状态 | 证据 |
|---|---|---|---|
| C-01 六个模块实现于 `verilog/` | `lab2/lab2_1/verilog/{if_stage,id_stage,ex_stage,mem_stage,wb_stage,pipeline}.v`；zip `lab2_1/rtl/*.v` | MET | 模块名/端口见 §2.2；字节与 zip 一致 |
| C-02 顶层 `pipeline` 端口/含义不变；内部可加控制端口；新文件入 `dse/rtl.f` | `pipeline.v`；`dse/rtl.f` | MET | 顶层端口表 14/14 与模板相同；内部 4 个阶段加控制端口（允许）；无新增文件，`dse/rtl.f` = 原始 |
| C-03 使用并不改给定 `regfile/icache/cachemem`；提交/终止/错误状态语义 | `dse_rtl.f` 仍列 `verilog/regfile.v, icache.v, cachemem.v`；`GIVEN_SUPPORT_NOTES.txt` | MET | 3 个支持模块 + `sys_defs.vh` 哈希一致；行为由 56/56 + 审计 F-01（MINOR，未触发）与报告 §2.2 覆盖 |
| C-04 全量测试通过 `(56/56)` | `lab2_1/configs/pipe-fwd/sim_summary.json` | MET | `test_count=56, full_suite=true, all_passed=true`；VCS/洁净室复现同结果 |
| C-05 56 例等权算术平均 CPI | 报告 §2.4；`sim_summary.json` | MET | `mean_cpi=3.160133088038037`（由 56 个 case cpi 重算 = 3.160133088038037） |
| C-06 30 ns；面积含 regfile+icache、不含外部存储器；Pareto 定义 | `results/lab2_1/dse_*/summary.json`；报告 §2.5 | MET | `clock_period_ns=30.0`、`mapped_top="core_area"`；`area.rpt` 内 `cachemem_0`、`regfile_0` 计入；Pareto 重算一致（定义措辞见 G-5） |
| C-07 提交六模块 + 辅助 RTL/头文件 + 更新后 `dse/rtl.f` + 全量测试与面积/CPI 汇总 | zip `lab2_1/rtl/`（6 模块、`dse_rtl.f`、`GIVEN_SUPPORT_NOTES.txt`） | MET | 无辅助 RTL/头文件需求（`sys_defs.vh` 为给定）；`dse_rtl.f` 与原始一致；报告 §4.1 与实际一致（§4） |
| C-08 每组配置：源码/可复现参数、仿真 `summary.json`、综合 `summary.json`/`summary.csv`、`run_manifest.json` | zip `lab2_1/configs/<cfg>/`（14 组） | MET | 每组 7 个记录文件 + `rtl/` 9 个 .v 齐全、无缺项；与 `results/lab2_1/` 逐字节一致 |
| C-09 DSE 入口条件与统一约束 | `dse_summary.json`、`run_manifest.json`（`conditions`） | MET | 14/14：Genus medium/2 CPU/30 ns/IO 1 ns/0.01 pF/`core_area`；`area` 单位 µm²；`library_sha256` 同库 |
| C-10 仅 `eligible=true`（56/56 且 `timing_met=true`）参与比较；指纹一致 | 14 个 `dse_summary.json` | MET | 14/14 `eligible=true`、`timing_met=true`、`passed_56_of_56`；`comparison/validation_fingerprint` 各自 14/14 一致 |
| C-11 综合运行目录内容 | zip 每组：`dse_summary.json/csv`（= `summary.*`）、`run_manifest.json`、`area.rpt`、`timing.rpt` | PARTIAL | `gates.rpt`、`mapped.v`、`mapped.sdc`、`genus.log` 未打包（DSE_AREA:46-53 描述为运行目录内容；README:65 的提交清单未点名要求；报告 §4.1 也未声称包含）→ 见 G-6/NOTE |
| C-12 不要求穷举 | 报告 §2.5 | MET | 5 级流水基线 + 8 类变体方向（迭代乘法器 6 档、ALU 共享、ID 分支、提前访存、去气泡、去前向、串行、四合一） |

### 3.3 lab2_2（README / DSE_AREA）

| 要求 | 满足位置 | 状态 | 证据 |
|---|---|---|---|
| K-01 可综合参数化 `src/conv_accel.v` | `lab2/lab2_2/src/conv_accel.v`；zip `lab2_2/rtl/conv_accel.v` | MET | 与包内 `P_OC1` 快照同哈希 `760e008e…`；9 个配置均综合成功（非 `empty_design`） |
| K-02 参数不可写死 | RTL `localparam OUT_H/OUT_W/NUM_X/NUM_W` 由参数推导 | MET | 9 个配置中 P_OC 1/2/3、P_K 1/2/3/5/9 均可综合并 10/10；公开 5 种几何（含非方形核、stride=2、PAD 0/1、通道 1/2/3/8）在 10/10 用例中通过 |
| K-03 保留 `conv_accel`、参数名、全部端口；新文件需入 `run/conv.f` 与 `dse/rtl.f` | RTL 头；`run_conv.f`、`dse_rtl.f` | MET | 名称/端口 9/9 与模板一致；原 8 参数默认值 9/9 保持；无新增源文件，两清单与原始一致 |
| K-03b 新增架构参数 P_OC/P_K（任务验收口径：二者默认 1/1 均在最终 RTL） | 最终 `conv_accel.v` | PARTIAL | 最终基线只有 `P_OC=1`，**无 `P_K`**；`P_K` 仅存在于 6 个 TK 变体快照（附录 A.2）；报告 §3.2/§3.3 把它写成基线的参数 → G-1 |
| K-04 互相关数值规则 + 时序规则 1–5 | RTL + 10 个用例 | MET | C01–C10 全 PASS（含 C04 忙时忽略写/启动、C05 复位取消、C03/C06/C07 反压、C06 旧帧残差、C07 稀疏、C08 抵消）；Xcelium 与 VCS 帧周期一致 |
| K-05 全量 10/10 日志、按配置独立保存 | zip `lab2_2/configs/<cfg>/sim.log` × 9 | MET | 9/9 含 `ALL TEST CASES PASSED (10/10)`；`EVIDENCE_OPTIONAL/lab2_2/vcs_check/sim.log`、`cleanroom_repro/sim.log` 各一套 |
| K-06 提交 `src/conv_accel.v` + 辅助 RTL/头文件 + `run/conv.f` + `dse/rtl.f`，**保留相对目录结构** | zip `lab2_2/rtl/{conv_accel.v, run_conv.f, dse_rtl.f}` | PARTIAL | 内容逐字节正确（`run_conv.f`=`run/conv.f`、`dse_rtl.f`=`dse/rtl.f`），但路径被压平并改名，未保持 `src/`、`run/`、`dse/` 相对结构；映射记录在报告 §4.2 与 `GIVEN_SUPPORT_NOTES.txt` → G-2 |
| K-07 简短报告：数据流、输入/权重缓存或复用、AI 生成与修改、DSE 取舍 | 报告 §3.2、§3.3、§3.5 | MET | §3.2 给出 output-stationary + IDLE/CALC/EMIT、`xmem`/`wmem` 寄存器数组、共享输入读 + `P_OC` 路权重读、抽头展平、`acc` bank；§3.3 说明子 agent 首版 10/10、独立审计 + 行为模型、9 个配置的由来；§3.5 取舍分析（措辞偏简，见 NOTE） |
| K-08 每组配置 `sim.log` + 综合 `summary.json/csv` + `run_manifest.json` + 源码；报告列 C09 f1、C10 f1/f2、平均、面积、时序 | zip `lab2_2/configs/<cfg>/`（9 组）；报告 p8–p9 表 | MET | 每组 8 个文件齐全（`dse_summary.json/csv` 与 `results/.../summary.json/csv` 逐字节一致）；报告表 9 行含 C09 f1/C10 f1/C10 f2/平均/面积/单元/裕量/时序/Δ/★；`P_OC1`：1710/1710/1710，平均 1710.0，面积 14,198.3 µm²，裕量 2.467 ns MET |
| K-08b 功能测试与综合对应同一配置 | `run_manifest.json` `input_files` vs 快照 | MET | 9/9 `src/conv_accel.v` sha256 与包内快照一致；9/9 有 10/10 日志；每配置仿真/综合一一对应（文件名前缀一致） |
| K-09 不要求穷举所有数据流/优化方向/参数组合 | 报告 §3.5 | MET | 9 个配置：P_OC∈{1,2,3} × P_K∈{1,2,3,5,9} 扫描 + `P_OC3_TK2_OVL` 双累加器重叠；均为 output-stationary 派生（README:7 明示「挑选几个自己感兴趣的方案或配置」即可，未实现 IS/WS 不构成缺项） |
| K-10 仅 10/10 通过且 10 ns 满足的配置纳入比较 | 报告 §3.5 首段；9 个 `dse_summary.json` | MET | `timing_met=true` 9/9；`sim.log` 10/10 9/9；DSE 入口本身不跑功能测试（`functional_test="not_run_by_dse"`），由包内各配置 `sim.log` 补齐（注意 TK5/TK9 裕量 0 ps，见 G-8） |
| K-11 统一条件：顶层 `conv_accel`、8 功能参数固定、GPDK045、10 ns、IO 条件、`Cell Area` | `dse_summary.json` + `run_manifest.json` `conditions` | MET | 9/9 `functional_params` = 5/6/2/3/3/3/1/1，`clock_period_ns=10.0`，`mapped_top="conv_accel_IN_H5_…_PAD1"`，`conditions` 含 1 ns/0.1 ns/0.01 pF/medium/2 CPU/um^2 |
| K-12 三帧平均公式、`cell_area_um2`、Pareto 定义、保存全量日志 | 报告 §3.5 + 周期模型段；`frame_cycles.txt` × 9；`sim.log` × 9 | PARTIAL | 数值/口径正确（9/9 平均 = (C09f1+C10f1+C10f2)/3；面积取 `cell_area_um2`；前沿重算一致；全量日志齐），但报告正文未点名 `cell_area_um2`/`Cell Area` 来源，也未写出 Pareto 支配的完整定义（仅用「支配」一词）→ G-5 |
| K-13 参数探索方式（`--param` 或改 RTL 默认值） | 9 个 `conv_accel.v` 快照默认值；`dse_summary.architecture_params={}` | MET | DSE_AREA:65 明示「先将 RTL 中的架构参数默认值改为待测值」合法；每个配置默认值与报告表一致（P_OC/ P_K 逐项核对）；因未用 `--param`，参数值只记在快照里（NOTE，见 G-11） |

### 3.4 报告专项检查（任务 a–f）

| 检查 | 结论 | 状态 | 证据 |
|---|---|---|---|
| (a1) lab2_1 架构/设计 | §2.1 指令集与编码、§2.2 微架构（5 级、转发、冒险/停顿、存储接口、icache 填充门控、mem FSM、提交/终止） | MET | p1–p2 |
| (a2) 修改/AI 过程 | §2.3 迭代记录（39→56；4 个根因表：分支重定向污染 cachemem、wb_hold、0x1a 组语义、取指气泡陈旧控制位）；§1 工具链与流程 | MET | p1–p2；与 `EVIDENCE_OPTIONAL/lab2_1/audit_report.md`、`difftest`、VCS/洁净室记录一致 |
| (a3) 全量测试结果 | §2.4：`ALL TEST CASES PASSED (56/56)`、mean CPI 3.160133088、总指令 169,659；图 2-1（最高 24 例 CPI）；逐例数据在包内 `sim_cases.csv` | MET | p3；数值已重算 |
| (a4) DSE 变体含经典 5 级 + 至少一个优化方向 | 基线 `pipe-fwd`（5 级流水全转发）+ `serial`、`iter-mul{1,2,4,8,16,32}`、`pipe-{alusub,bid,earlyld,nohaz,nofwd,combo}` | MET | §2.5 表 14 行；p4–p5 |
| (a5) 面积 vs 平均 CPI 的 Pareto 分析 | §2.5 表（面积/单元/slack/时序/CPI/Δ/★）+ 图 2-2 + 取舍分析（含「serial 被 iter-mul8 支配」「pipe-combo 支配 others」） | MET | 前沿重算一致（§2.4） |
| (b1) lab2_2 数据流 | §3.2：output-stationary、IDLE/CALC/EMIT、每组（同 (oy,ox) 的 P_OC 通道）CALC→EMIT、`active_c=min(P_OC, OUT_C-oc_base)` 掩码、抽头展平 `t=ky·K_W+kx`、OVL 双 bank | MET | p6 |
| (b2) 缓冲/复用策略 | §3.2：`xmem`/`wmem` 寄存器数组（默认 60 B + 54 B）、越界保护、复位/换帧不清空、上一帧输入权重保留；「共享输入读 + P_OC 路权重读」；OVL 第二组累加器 bank + full 标志隐藏 EMIT | MET | p6；措辞偏紧凑（「复用」仅一句带过，未展开跨 (oy,ox) 的权重重复读取与累加器清零时机）→ 建议见 G-12(NOTE) |
| (b3) AI 生成与修改过程 | §3.3：子 agent 首版即 10/10；独立子 agent 对照 README 逐条审；Python 行为模型交叉验证（5 几何 × P_OC 1–4、2220 组随机参数、120 帧反压、40 次复位取消）；9 个配置由基线参数化/小改而来 | MET | p6；2220 与 `audit_report.md` 一致；`6 PASS-with-tests + 3 PASS-with-notes` 的来源 `audit_variants.md` 未打包（G-6） |
| (b4) 全量测试结果含 C09/C10 帧周期与平均 | §3.4（10/10、P_OC=1 三帧均 1710、平均 1710）+ §3.5 表（每配置 C09 f1 / C10 f1 / C10 f2 / 平均） | MET | p6、p8–p9；与 `frame_cycles.txt`、`sim.log` 9/9 一致 |
| (b5) DSE 面积 vs 平均周期 Pareto | §3.5 表（9 行）+ 图 3-4 + 周期模型验证段 + 取舍分析（P_OC 线性、P_OC=2 除不尽、P_K 阶梯、OVL 最划算、P_K≥3 时序贴边） | MET | 前沿重算一致；周期模型公式与实测逐项吻合 |
| (c) 压缩包目录结构符合 README | 见 K-06 / C-07 | PARTIAL | 内容齐全且字节正确，但目录/文件名相对课程包被重组（G-2） |
| (d) 报告「提交包内容」vs 实际 | 报告 §4.1 六条 | MET | 逐条核对：`lab2_1/rtl/`（6 模块 + `dse_rtl.f` + `GIVEN_SUPPORT_NOTES.txt`，后者被同段引用）；`lab2_1/configs/<cfg>/`（rtl/ 9 个 .v + sim_summary + sim_cases + dse_summary.json/csv + run_manifest + area.rpt + timing.rpt）14/14；`lab2_2/rtl/`（conv_accel.v + run_conv.f + dse_rtl.f）；`lab2_2/configs/<cfg>/`（conv_accel.v + sim.log + frame_cycles.txt + 5 个综合记录）9/9；`EVIDENCE_OPTIONAL/` 84 文件；`MANIFEST.txt`/`manifest.json` 含 PENDING=0。详见 §4 |
| (e) 文件命名 `Lab2_Report_team12.pdf/.zip` | 报告文件名、zip 文件名、zip 内 PDF、zip 内顶层目录、PDF `<title>`/元数据、manifest `team`/`package`、全部文本文件 | MET | §2.5；无其它组号 |
| (f) 缺失/矛盾项 | 见 §5 | — | G-1（MEDIUM）、G-2/G-3/G-4/G-5/G-6/G-7（LOW）、G-8…G-12（NOTE） |

### 3.5 DSE_AREA.md 要点逐条

| 要点（原文） | lab2_1 | lab2_2 |
|---|---|---|
| 「只有功能全部通过且满足统一（10 ns）时序目标的配置，才纳入…比较」 | MET：14/14 `eligible=true`（`passed_56_of_56` 且 `timing_met=true`），报告 §2.5 明写该规则 | MET：报告 §3.5 明写「仅 10/10 通过且 10 ns 时序满足的配置纳入比较」；9/9 `timing_met=true` 且 9/9 各有 10/10 `sim.log`（DSE 入口自身不跑测试，已由日志补齐） |
| 周期/CPI 口径 | MET：56 例 CPI 算术平均（每例等权），报告 §2.4/§2.5 与 `summary.json` 一致 | MET：`(C09 f1 + C10 f1 + C10 f2)/3`，报告 §3.5 明写；9/9 数值与 `sim.log`/`frame_cycles.txt` 一致 |
| 面积口径 | MET（数值）：取综合顶层 `Cell Area`，`area.rpt` 为 `core_area`（含 `cachemem_0` 102,071.713 + `regfile_0` 21,475.163）；报告写「面积 µm²」并注明「综合边界 core_area.v」 | MET（数值）= `cell_area_um2`；报告仅写「面积 µm²」→ 未点名 `cell_area_um2`（G-5） |
| Pareto 定义（两项都不大于且至少一项更小即被支配） | PARTIAL：报告用了「支配」（serial 被 iter-mul8 支配）并列出前沿，未写出一般定义（G-5） | PARTIAL：同上（列出前沿，未写定义） |
| 「不要求穷举所有数据流/优化方向/参数组合」 | MET：14 个配置、多方向 | MET：9 个配置（P_OC×P_K + OVL），并非穷举，符合「挑选几个…比较即可」 |
| 「每组配置对应的全量日志」保存 | MET（按 lab2_1 README 的 `summary.json` 口径：`sim_summary.json` + `sim_cases.csv`，56 例逐例 PASS/cycles/instructions/CPI）；无原始逐例文本日志（NOTE，G-10） | MET：`sim.log` × 9（全量 `ALL TEST CASES PASSED (10/10)`） |
| 「功能测试和综合必须对应同一配置」 | MET：指纹重算 14/14（§2.3） | MET：`run_manifest.input_files` sha = 快照 sha，9/9（§2.3） |

---

## 4. 报告「4.1 提交包内容」逐句对照实际 zip

| 报告声明（PDF p11） | 实际 zip | 结论 |
|---|---|---|
| `lab2_1/rtl/`：六个学生模块（pipeline.v、if_stage.v、id_stage.v、ex_stage.v、mem_stage.v、wb_stage.v，最终基线版本）与 `dse_rtl.f`（与原始一致） | 6 个 .v + `dse_rtl.f`（内容 = 原始 `dse/rtl.f`）+ `GIVEN_SUPPORT_NOTES.txt` | 一致（多出的 notes 文件被同段「哈希校验记录于 GIVEN_SUPPORT_NOTES.txt」引用） |
| 给定支持模块（regfile.v/icache.v/cachemem.v/sys_defs.vh）未修改（哈希记录于 GIVEN_SUPPORT_NOTES.txt） | notes 内 5 条 SHA-256 与我算得的原始包哈希逐条相同 | 一致 |
| `lab2_1/configs/<cfg>/`：源码快照（rtl/ 完整 9 个 .v）、全量仿真记录（sim_summary.json、sim_cases.csv）、综合记录（dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt） | 14 目录 × (9 .v + 7 文件) = 224 文件，全套存在、无缺、无多余顶层文件；内容与 `results/lab2_1` 逐字节一致 | 一致 |
| `lab2_2/rtl/`：conv_accel.v（P_OC=1 最终版）、run_conv.f、dse_rtl.f（后两者与原始一致） | 3 文件；`conv_accel.v` 哈希 = 工作区最终 RTL；两清单与原始逐字节相同 | 一致 |
| `lab2_2/configs/<cfg>/`：conv_accel.v 快照、全量 sim.log、frame_cycles.txt、综合记录（dse_summary.json、dse_summary.csv、run_manifest.json、area.rpt、timing.rpt） | 9 目录 × 8 文件 = 72，无缺无余；与 `results/lab2_2` 逐字节一致 | 一致 |
| `EVIDENCE_OPTIONAL/`：审计报告、VCS 交叉验证日志、随机差分摘要、波形 VCD 与波形图、洁净室复现记录（两套） | 84 文件：`lab2_1/{audit_report.md, sim_pipe-fwd_vcs/, difftest/, cleanroom_repro/, rtl_snap/}`、`lab2_2/{audit_report.md, cleanroom_repro/, vcs_check/}`、`report_assets/`（6 png）、`waveforms/`（4 vcd + README） | 基本一致；lab2_1 的 VCS/洁净室证据是 `summary.json`+`cases.csv`+`README.txt`（无原始仿真文本日志），lab2_2 才有原始 `sim.log`（NOTE，G-6） |
| MANIFEST.txt / manifest.json：逐文件大小与 SHA-256，内置 PENDING 清单，本次 0 项 | 392 payload 全部有 size+sha256 且校验通过；`pending=[]`；`PENDING - expected items not yet present (0)` | 一致 |

未被报告 4.1 提及但存在于 zip 的：仅 `GIVEN_SUPPORT_NOTES.txt`（已引用）与 `MANIFEST.txt` 自身。存在于工作区 `configs/lab2_1/` 但未入包：6 个 `design_note.md`（`pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-nohaz, serial`）→ G-3。

---

## 5. 缺口清单（严重级别 + 建议修复）

> 级别：**HIGH** = 提交前必须修；**MEDIUM** = 报告/实物明显出入，应修；**LOW** = 轻微文档/打包问题；**NOTE** = 仅供知悉/可选。本次核对**无 HIGH 级缺口**（对课程 README 的硬性提交清单无缺失）。

### G-1 · MEDIUM · 最终 `conv_accel.v` 只有 `P_OC`，没有 `P_K`；报告 §3.2/§3.3 的表述与 RTL 不符
- 事实：`lab2/lab2_2/src/conv_accel.v`（= zip `lab2_2/rtl/conv_accel.v` = `configs/lab2_2/P_OC1/conv_accel.v`，sha `760e008e…337f4`）参数表 = 原 8 个 + `P_OC = 1`，全文 0 次出现 `P_K`。`P_K` 只出现在 6 个变体快照（`P_OC2_TK2` 8587 B、`P_OC3_TK2` 8587 B、`P_OC3_TK2_OVL` 11835 B、`P_OC3_TK3` 8587 B、`P_OC3_TK5` 8588 B、`P_OC3_TK9` 8587 B），这些是另一份更长的 RTL（抽头并行重构）。`P_OC2`/`P_OC3` 同样没有 `P_K`。
- 报告原文（p6 §3.2）：「参数化：保留原 8 个功能参数与全部端口，新增架构参数 P_OC（输出通道并行度）与 P_K（抽头并行度）」；（p6 §3.3）「先把输出通道并行度 P_OC 和抽头并行度 P_K 做成参数」。
- 反证：包内 `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` 的 F4 自己写明「Extra `P_K` variant configs/results … they are different RTL (extra `parameter integer P_K`) not covered by this audit」，与报告 §3.2 的「新增 P_OC 与 P_K」直接矛盾。另：任务验收口径要求「P_OC=1, P_K=1 默认值」——`P_K` 缺失使该项为 PARTIAL。
- 影响：助教按报告去 `conv_accel.v` 找 `P_K` 找不到；不影响 10/10、面积、周期等任何实测结论（P_OC1 基线哈希、指纹、日志均自洽）。
- 建议（二选一，成本从低到高）：
  1. **只改报告（推荐）**：把 §3.2 改为「基线族（`P_OC1/2/3`）在保留原 8 个参数与全部端口的基础上新增 `P_OC`（默认 1）；抽头并行族（`P_OC*_TK*`）在其上再增加 `P_K`（默认 2/3/5/9）」；§3.3 改为「先把 `P_OC` 做成参数（P_OC∈1,2,3），再在抽头并行变体中增加 `P_K`（1,2,3,5,9）」，并在 §3.5 表头注明「P_OC1/2/3 快照无 P_K，等价于 P_K=1」。随后 `python report/build_report.py` 重新生成 PDF，并重跑 `report/package_submission.py` 重建 zip + manifest（PDF 相关哈希会变）。
  2. **改 RTL**：在最终 `conv_accel.v` 头部加 `parameter integer P_K = 1`（不参与逻辑，硬件不变，默认 1 满足验收口径）。**代价**：`conv_accel.v` SHA-256 从 `760e008e…` 改变 → `dse_P_OC1/run_manifest.json`、`sim`/`dse` 指纹校验全部失效，必须在节点重跑 P_OC1 的 `make xrun` 与 `make dse` 并重建 `configs/lab2_2/P_OC1`、`rtl/`、manifest、报告 §4.1/§4.2 中的哈希与说明；除非评分明确要求 `P_K` 出现在基线，否则不划算。

### G-2 · LOW · 压缩包未保持课程相对目录结构（lab2_2 README 明确要求「保留相对目录结构」）
- 实际：lab2_1 六模块在 `lab2_1/rtl/`（课程包位置是 `lab2_1/verilog/`）；lab2_2 为 `lab2_2/rtl/conv_accel.v`、`run_conv.f`、`dse_rtl.f`（课程包位置 `src/conv_accel.v`、`run/conv.f`、`dse/rtl.f`）。文件内容逐字节正确，映射见报告 §4.2 与 `GIVEN_SUPPORT_NOTES.txt`。
- 影响：助教「放回原始文件包」需人工改名/移动；属于 README 字面要求的偏离，但不会导致错误结果或无法复现。
- 建议：重建 zip 时改为 `lab2_1/verilog/*.v`、`lab2_2/src/conv_accel.v`、`lab2_2/run/conv.f`、`lab2_2/dse/rtl.f`（每配置快照可保持 `configs/<cfg>/rtl/` 或同步改成 `configs/<cfg>/verilog/`，并在 §4.1 同步更新路径）；或在包根加 `README_PATHS.txt` 给出「包内路径 → 目标路径」映射表。仅为路径变更，文件内容哈希不变，需重写 manifest 与 §4.1 的描述。

### G-3 · LOW · 6 个配置的 `design_note.md` 未打包
- 工作区 `configs/lab2_1/{pipe-alusub,pipe-bid,pipe-combo,pipe-earlyld,pipe-nohaz,serial}/design_note.md` 各 2.1–7.9 KB（2,123–7,867 B），含每个变体的特性清单、冒险处理、复现命令、节点运行目录；zip 只收 9 个 .v。报告 §4.1 未声称包含它们（所以「声明 vs 实际」一致），但 README:43「保留每组配置的…可复现参数」的说明性信息因此只留在工作区。
- 建议：把这 6 个 notes 放到 `lab2_1/configs/<cfg>/design_note.md`（或汇总为 `lab2_1/DSE_NOTES.md`）并纳入 manifest；如不打算打包，可在 §4.1 注明「设计说明见报告 §2.5 表与 notes（未随包）」。纯新增文件，不影响任何既有哈希（除 manifest/zip 自身）。

### G-4 · LOW · 报告对「给定文件哈希」的表述过窄/不够准确
- 报告 p12：「给定文件哈希：22 个给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）在工作区与节点均与原始包 SHA-256 一致；golden_result 文件数 280、test_progs 112 个文件未变。」p1：「节点与工作区里的给定文件逐个做了 SHA-256 比对」。
- 事实：工作区 `lab2/` 共 159 文件 = 根 `README.md` 1 + `lab2_1/` 143（137 个给定文件，含 `test_progs` 112 + 6 个学生模块）+ `lab2_2/` 15（14 个给定文件 + 学生 `conv_accel.v`）。「22」只是 lab2_1 非文档给定文件的子集（已核实的给定文件集合是 lab2_1 137、lab2_2 14、节点 417）。工作区 `lab2/lab2_1/golden_result/` **不存在**（280 个文件仅在原始包与节点上）；包内 `EVIDENCE_OPTIONAL/lab2_1/audit_report.md` 的「注意」段也如实记了「工作区 `lab2/lab2_1/` 还缺少 `golden_result/`（仅存在于 Downloads 原包）」。因此「golden_result 在工作区与原始包一致」字面上不成立（是「未复制」而非「已比对一致」）。
- 影响：仅文字严谨性；不影响提交物（提交包本身不含也不声称含 golden_result；判定以原始包为准）。
- 建议：改为「工作区 137 个 lab2_1 给定文件与 14 个 lab2_2 给定文件（其中 22 个为核心非文档文件）SHA-256 与原始包一致；`golden_result/`（280 文件）未复制到工作区副本，节点上 280/280 一致；`test_progs` 112/112 一致」。

### G-5 · LOW · DSE 指标定义与 Pareto 定义在报告中未写全
- 现状：报告写了资格条件（「仅将 56/56 全通过且 `timing_met=true` 的配置计入比较」「仅 10/10 通过且 10 ns 时序满足的配置纳入比较」）、三帧平均口径（「周期指标为 C09 帧 1 / C10 帧 1 / C10 帧 2 三帧平均」）、「56 例等权 mean CPI」；但全文 0 次出现 `cell_area_um2` / `Cell Area`，未写「平均 CPI = (CPI_1+…+CPI_56)/56」公式，也未写出 Pareto 支配的一般定义（仅 p5 用了一次「被 iter-mul8 支配」）。
- 建议：在 §2.5 与 §3.5 各加 2–3 句「指标定义」：面积 = 综合摘要 `cell_area_um2`（顶层标准单元 `Cell Area`，µm²；lab2_1 为 `core_area` 边界、含给定 regfile+icache、不含外部存储器）；平均 CPI 为 56 例 CPI 的算术平均；面积极小/周期极小越好；若存在另一有效配置两项都不大于它且至少一项更小则被支配，未被支配者为本次采样范围的 Pareto 前沿。属纯文字补充。

### G-6 · LOW · `EVIDENCE_OPTIONAL` 中的审计文档是「时点快照」，含已被终态取代的结论；部分被报告引用的证据未打包
- `EVIDENCE_OPTIONAL/lab2_2/audit_report.md`（结论 0 BLOCKER / 0 MAJOR / 4 MINOR / 6 NOTE）中：F3「归档 DSE 目录缺 `mapped.v`/`mapped.sdc`/`genus.log`」、F4(a)「实验报告尚未撰写（`report/` 只有脚本）」、F4(b)「TK2/TK3/TK5 有 10/10 与帧周期但无综合 summary/manifest」。终态：报告已出（12 页）；9 个配置全部有综合记录。文档未标注「截至 X 时点」。
- `EVIDENCE_OPTIONAL/lab2_1/audit_report.md`：「注意（非 RTL 缺陷）」段与 F-07 称「当前工作区 `lab2/lab2_1/verilog/pipeline.v`（sha `7755ae25…`）是无前递停顿变体」；终态工作区该文件是基线 `03b0386f…`（= `rtl_pipe-fwd`，我已核对）。`7755ae25…` 现在是 `configs/lab2_1/pipe-nofwd/pipeline.v` 与 `difftest/rtl_snap/nofwd/` 的哈希。F-07 的「与工作区不一致」结论已失效。
- 报告 p3 的「变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT」来自 `results/lab2_2/audit_variants.md`（9/9 reviewed，SUSPECT 0，PASS-with-tests 6 + PASS-with-notes 3，我已核对），但该文件（及 `results/lab2_1/audit_variants.md`、两份 `lint_report.md`）**未打包**。
- 影响：助教若直接读 EVIDENCE 里的审计报告，会看到与终态矛盾的文字（「报告未写」「尚未综合」「工作区 pipeline.v 是无前递变体」）。
- 建议：(i) 在 `EVIDENCE_OPTIONAL/` 加一份 `README.txt` 说明各证据的生成时点与已失效条目（3 行即可）；(ii) 把 `audit_variants.md`（两套，33–50 KB）加入 EVIDENCE，或把 p3 的该句改为「见 results 工作区审计（未随包）」；(iii) 可选：在 `lab2_1/audit_report.md` 顶部加一行「F-07 中工作区状态为 20:5x 时点；终态工作区 pipeline.v = 03b0386f…（基线），见 GIVEN_SUPPORT_NOTES.txt」。改动仅涉及 EVIDENCE 文本与 manifest/zip。

### G-7 · LOW · 报告引用了包外的工作区路径/口径不严的措辞
- p3：「详细数据在 `report/notes/lab21_case_cpi_analysis.md`」——该文件不在 zip（`report/notes/` 整套未打包）；p12：「报告由 `report/build_report.py` 依据 `results/` 下实测数据自动生成」；p11 使用 `configs/lab2_1/`、`configs/lab2_2/`（包内为 `lab2_1/configs/`、`lab2_2/configs/`）；p2 引用 `results/lab2_1/sim_pipe-fwd_vcs`（包内对应 `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs`，存在）。
- p3：「错误注入与测试覆盖了：加载-使用相关、分支依赖 load、存储数据前递、X 传播检查、存储器对齐/范围检查、HALT 提交与错误状态语义等。」——包内没有「主动错误注入实验」的记录；能印证的是**给定 testbench 自带**这些检查（`testbench.sv:137,156-178,186`：X/Z 检查、对齐/范围 fatal、error_status），在 56 例全量运行中通过。措辞容易被理解为「我们做了故障注入实验」。
- 建议：把 p3 改为「测试平台自带的检查（加载-使用相关、分支依赖 load、存储数据前递、X 传播、存储器对齐/范围、HALT 提交与错误状态）在 56 例全量运行中均通过」；把 `report/notes/lab21_case_cpi_analysis.md` 改为包内路径或随包附带该笔记；把 `results/…` 路径统一写成包内路径。

### G-8 · NOTE · lab2_2 最优两个配置时序裕量恰为 0 ps
- `P_OC3_TK5`、`P_OC3_TK9`：`worst_slack_ns = 0.0`，`timing.rpt` 为 `Path 1: MET (0 ps) Setup Check … acc_reg[1][31]/CK->D`；`P_OC3_TK3` 为 2 ps、`P_OC2_TK2` 5 ps、`P_OC3_TK2_OVL` 23 ps。按工具输出确实 `timing_met=true`，报告表也如实写了 0.000/MET 并在 p10 说明「P_K≥3 后串行累加链已经顶到 10 ns 的边」，无隐瞒。
- 建议（可选）：在 §3.5 明写「TK5/TK9 裕量为 0 ps（恰好 MET，无余量）」，避免助教误以为是四舍五入的负裕量；无需改 RTL/结果。

### G-9 · NOTE · 报告/证据包含个人节点账号与内部地址（可选脱敏）
- p11 复现命令含 `ssh -p 11136 s2400012891@10.129.70.17`；p12 提到 GitHub 仓库 `ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2`；`EVIDENCE_OPTIONAL/lab2_*/**/README.txt` 含节点账号、绝对路径、本地工作区路径。不是作业要求问题，仅是隐私/信息暴露面。
- 建议（可选）：交作业前把账号/主机/端口替换为 `sXXXXXXXX@xlab-node -p PORT`，或保留但确认课程允许；内部路径泄漏无功能影响。

### G-10 · NOTE · lab2_1 每配置未附原始逐例仿真文本日志
- 现状：`lab2_1/configs/<cfg>/` 提供 `sim_summary.json`（56 例逐例 `status/passed/cycles/instructions/cpi/terminal_status/expected_terminal_status`、`rtl_fingerprint`、`input_files`、`validation_inputs`）与 `sim_cases.csv`，没有 `build/sim/.../cases/*/pipeline.out` 等原始日志；`lab2_2` 则每配置有完整 `sim.log`。
- 判定：符合 `lab2_1/README.md:65` 点名的「完整仿真 `summary.json`」，也足够复算 CPI；但根 README:43 的「全量日志」若按字面理解会认为缺原始日志。zip 已 3.2 MB，原始日志会显著增大。
- 建议（可选）：无需改动；或在 §4.1 加一句「lab2_1 的全量仿真记录为 `sim_summary.json`+`sim_cases.csv`（56 例逐例结果与指纹），不含逐例文本日志」。

### G-11 · NOTE · lab2_2 各配置参数值仅通过「RTL 默认值」体现，`architecture_params` 为空
- 9 个 `dse_summary.json` 的 `architecture_params` 均为 `{}`（未用 `--param`，按 DSE_AREA:65 允许的「改 RTL 默认值」方式）；参数值记录在快照文件头（我已 9/9 核对默认值与报告表一致）与报告表。包内 `audit_report.md` F1 也已提示。可复现性不受影响（manifest 记了 `src/conv_accel.v` 的 SHA-256）。
- 建议（可选）：在 `lab2_2/configs/README.txt`（或报告 §3.5 表下）列出「配置名 ↔ `conv_accel.v` SHA-256 ↔ P_OC/P_K 默认值 ↔ 帧周期 ↔ 面积」对照；或今后重跑时加 `--param P_OC=N --param P_K=N`。纯可选。

### G-12 · NOTE · lab2_2 报告「缓冲/复用」与「AI 过程」描述偏简
- §3.2 用约 2 句说明缓存（`xmem`/`wmem` 数组）与复用（共享输入读 + `P_OC` 路权重读、抽头展平、`active_c` 掩码、OVL 双 bank）；README:122 的三要素都在，但未展开「同一输入元素被 `P_OC` 个输出通道复用、同一权重被 `OUT_H×OUT_W` 个空间位置重复读取、每组 EMIT 后累加器清零、OVL 用第二 bank 与 `full` 标志让 EMIT 与下一组 CALC 重叠且反压时冻结 CALC」这些已在 RTL 实现的细节。§3.3 的「AI 生成与修改过程」偏「结果描述」（首版即 10/10，缺少修改轮次/失败定位的迭代叙事；与 lab2_1 §2.3 的详细根因表相比显得单薄）。
- 判定：要求本身只写「说明…AI 生成与修改过程」，现有内容可算满足（MET），但从评分角度可更充实。
- 建议（可选）：在 §3.2 增加一个 4–6 行的小段或小表（「缓冲/复用小结」）；在 §3.3 补 3–5 句过程（首版如何写、评审发现的 F1/F2 NOTE、DSE 变体的引入顺序与各自验证方式）。

---

## 6. 未能/未做独立复算的声明（供参考）

| 报告声明 | 出处 | 处理 |
|---|---|---|
| 「03-mult-add-parallel 总共 40115 拍，其中约 30078 拍都在等取指」 | p3 | 总拍数已核对（40,115）；「约 30,078 拍等取指」为取指停顿分解，未从 `summary.json` 复算（需逐拍波形/探针统计） |
| 「iter-mul4 的 CPI 增量与 mulq 占比的秩相关系数达到 0.997」 | p3 | 未复算（需逐例 mulq 动态计数） |
| 「20 个自造随机汇编程序 … 逐拍 `writeback.out`/`memory.out` 文本完全一致」 | p3 | 已核对 `difftest_summary.txt`：20 程序 × nofwd/mul8/mul1 全部 MATCH、0 失配、`base_errors=0`（摘要文件级核对，未重跑仿真） |
| 「行为模型随机验证覆盖 2220 组合法参数与非整除掩码情形」 | p6 | 与包内 `lab2_2/audit_report.md` 记载一致（文件级核对，未重跑行为模型） |
| 审计「0 BLOCKER / 0 MAJOR」 | p3 | 包内 `lab2_1/audit_report.md`（BLOCKER 0、MAJOR 0、MINOR 1 F-01、NOTE 7）与 `lab2_2/audit_report.md`（BLOCKER 0、MAJOR 0、MINOR 4、NOTE 6）一致（文件级核对） |
| 报告 §2.1 关于 0x1a 组 `fn` 位、链接值等 ISA 细节 | p1 | 未逐条对照 `sys_defs.vh` 重审（另见 `results/verify/rtl_review_final_lab21.md`）；56/56 通过且说明书注明以测试程序为准 |
| 未在 XLAB 节点重跑 `make xrun` / `make dse` | — | 本核对在 Windows 工作区离线进行；一致性通过指纹重算 + 包内 `results/` 产物互证 |

---

## 附录 A — 数值交叉核对

### A.1 lab2_1（基线 = `pipe-fwd`：150,491.32 µm²，mean CPI 3.160133088；全部 `eligible=true`、`timing_met=true`、`passed_56_of_56`）

| 配置 | area µm² (`cell_area_um2`) | cells | slack ns | mean CPI | Δarea | ΔCPI | 重算 Pareto | 报告一致 |
|---|---:|---:|---:|---:|---:|---:|:--:|:--:|
| pipe-combo | 148249.758 | 32996 | 12.356 | 2.824731775 | -1.49% | -10.61% | ★ | ✓ |
| pipe-earlyld | 150775.779 | 34406 | 18.039 | 2.966699148 | +0.19% | -6.12% | — | ✓ |
| pipe-bid | 150440.969 | 34239 | 11.773 | 3.056454164 | -0.03% | -3.28% | — | ✓ |
| pipe-nohaz | 150444.150 | 34254 | 18.916 | 3.097329666 | -0.03% | -1.99% | — | ✓ |
| pipe-alusub | 147743.906 | 32774 | 19.194 | 3.160133088 | -1.83% | 0.00% | ★ | ✓ |
| pipe-fwd（基线） | 150491.320 | 34294 | 18.944 | 3.160133088 | 0.00% | 0.00% | — | ✓ |
| iter-mul32 | 149609.926 | 33493 | 19.331 | 3.254401350 | -0.59% | +2.98% | — | ✓ |
| iter-mul16 | 146476.044 | 32663 | 19.361 | 3.347305581 | -2.67% | +5.92% | ★ | ✓ |
| pipe-nofwd | 148890.615 | 33604 | 19.931 | 3.545850784 | -1.06% | +12.21% | — | ✓ |
| iter-mul8 | 144848.474 | 32208 | 19.354 | 3.630777736 | -3.75% | +14.89% | ★ | ✓ |
| iter-mul4 | 143467.196 | 31775 | 19.356 | 4.228927324 | -4.67% | +33.82% | ★ | ✓ |
| serial | 145943.806 | 32544 | 17.571 | 4.996969954 | -3.02% | +58.13% | — | ✓ |
| iter-mul2 | 142421.001 | 31479 | 19.336 | 5.425226501 | -5.36% | +71.68% | ★ | ✓ |
| iter-mul1 | 141910.848 | 31388 | 19.352 | 7.817824854 | -5.70% | +147.39% | ★ | ✓ |

报告表 14 行逐项吻合（面积 1 位小数、CPI 6 位小数、Δ 2 位小数）。基线 `pipe-fwd` 的 `sim_summary.json`：`test_count=56, all_passed=true, mean_cpi=3.160133088038037`，总指令 169,659、总周期 509,943。

### A.2 lab2_2（基线 = `P_OC1`：14,198.26 µm²，平均周期 1710.0；全部 `timing_met=true`、`status="ok"`、10/10 `sim.log`）

| 配置 | 参数默认值（快照） | area µm² | cells | slack ns | C09 f1 | C10 f1 | C10 f2 | 平均周期 | Δarea | Δ周期 | 重算 Pareto | 报告一致 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|:--:|
| P_OC3_TK9 | P_OC=3, P_K=9 | 95090.133 | 37150 | 0.000 (0 ps) | 150 | 150 | 150 | 150.0 | +569.73% | -91.23% | ★ | ✓ |
| P_OC3_TK5 | P_OC=3, P_K=5 | 58228.074 | 21674 | 0.000 (0 ps) | 210 | 210 | 210 | 210.0 | +310.11% | -87.72% | ★ | ✓ |
| P_OC3_TK3 | P_OC=3, P_K=3 | 39591.946 | 13788 | 0.002 | 270 | 270 | 270 | 270.0 | +178.85% | -84.21% | ★ | ✓ |
| P_OC3_TK2_OVL | P_OC=3, P_K=2 + 双 bank | 33151.360 | 11000 | 0.023 | 303 | 303 | 303 | 303.0 | +133.49% | -82.28% | ★ | ✓ |
| P_OC3_TK2 | P_OC=3, P_K=2 | 30123.360 | 9827 | 0.521 | 390 | 390 | 390 | 390.0 | +112.16% | -77.19% | ★ | ✓ |
| P_OC3 | P_OC=3, 无 P_K | 18146.982 | 5488 | 2.273 | 630 | 630 | 630 | 630.0 | +27.81% | -63.16% | ★ | ✓ |
| P_OC2_TK2 | P_OC=2, P_K=2 | 25149.483 | 7995 | 0.005 | 690 | 690 | 690 | 690.0 | +77.13% | -59.65% | — (被 P_OC3 支配) | ✓ |
| P_OC2 | P_OC=2, 无 P_K | 16009.644 | 4610 | 2.441 | 1170 | 1170 | 1170 | 1170.0 | +12.76% | -31.58% | ★ | ✓ |
| P_OC1（基线） | P_OC=1, 无 P_K | 14198.258 | 3896 | 2.467 | 1710 | 1710 | 1710 | 1710.0 | 0.00% | 0.00% | ★ | ✓ |

报告表 9 行逐项吻合；周期与 `sim.log` 的三条 `[FRAME] C09/C10` 及 `frame_cycles.txt` 平均值 9/9 一致。

---

## 附录 B — 给定文件抽样 SHA-256（工作区 `lab2/…` == 原始包 `C:\Users\DELL\Downloads\lab2\lab2\…`，全部一致）

| 文件 | SHA-256（前 16 位） |
|---|---|
| lab2_1/verilog/regfile.v | `1b83b2e12e73110b` |
| lab2_1/verilog/icache.v | `c2b46862dbfeb647` |
| lab2_1/verilog/cachemem.v | `36ee837a06e0dab8` |
| lab2_1/sys_defs.vh | `4a241796b13fb1bb` |
| lab2_1/testbench/testbench.sv | `5976c20d8ac5ba5e` |
| lab2_1/testbench/mem.v | `6eca0b10dd1bfe7f` |
| lab2_1/run/common.py | `d635f927f40d33a3` |
| lab2_1/run/run_tests.py | `846c2bd210edc1e1` |
| lab2_1/dse/dse.py | `0bcf27db48373121` |
| lab2_1/dse/dse_lib.py | `f9a86cc950a756be` |
| lab2_1/dse/core_area.v | `b1e23271183a8a33` |
| lab2_1/dse/ideal_clock.sdc | `4c330f073429f2e7` |
| lab2_1/dse/synth_area.tcl | `3cb4a2f138777221` |
| lab2_1/dse/rtl.f | `2342b07efe742242`（= zip `lab2_1/rtl/dse_rtl.f`） |
| lab2_1/Makefile | `fc2ca28729731222` |
| lab2_1/run_tests.sh | `39c7f4b91b27ecd7` |
| lab2_1/tools/{assemble.py, original_test_hashes.json, program_images.json} | `298d2829fc807ad7` / `6e07b963ab20e05e` / `d18acba1012b234c` |
| lab2_2/src/conv_accel_tb.sv | `1d3a1c727dbca0bf` |
| lab2_2/run/conv.f | `85bc6f878fa57607`（= zip `lab2_2/rtl/run_conv.f`） |
| lab2_2/dse/rtl.f | `a9f2486047505aa6`（= zip `lab2_2/rtl/dse_rtl.f`） |
| lab2_2/dse/{dse.py, dse_lib.py, ideal_clock.sdc, synth_area.tcl} | `5ae1c0a04b9c7225` / `e1a315626f15d9aa` / `00912f347cc01867` / `cb6a159718be06ce` |
| lab2_2/Makefile | `11a14b2dd4305155` |
| README.md / lab2_1/README.md / lab2_1/DSE_AREA.md / lab2_2/README.md / lab2_2/DSE_AREA.md | `67b8eb71fe8e50d9` / `ade31bfdcee4cea5` / `18a1b594b1bef572` / `eaa4ba155cb78514` / `5bdc5dbc3f9c26a1` |
| test_progs | 112/112 逐个一致 |
| golden_result | 工作区无此目录；原始包 280 个文件（未改） |

（被修改的 7 个文件为学生实现，符合要求：`lab2_1/verilog/{if_stage,id_stage,ex_stage,mem_stage,wb_stage,pipeline}.v` 与 `lab2_2/src/conv_accel.v`；其中前六个在 zip `lab2_1/rtl/` 与工作区一致，最后一个在 zip `lab2_2/rtl/conv_accel.v` 与工作区一致。）
