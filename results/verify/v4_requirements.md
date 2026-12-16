# Lab 2 最终交付物 — 原始作业要求逐条核对（v4_requirements，Wave-4 复核）

- 核对日期：2026-12-16（工作区 `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`）
- 核对对象（FINAL）：
  - `submission/Lab2_Report_team12.zip` — 4,150,124 B，SHA-256 `09157351001315a5ecc9b9e421e474877dd9d5126eccae66931afe908e1404c5`，399 个条目（全部为文件，无目录条目），`zipfile.testzip()` = None
  - `report/Lab2_Report_team12.pdf` — 1,985,546 B，SHA-256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d`，PDF 1.4，12 页，6 张插图，标题元数据「Lab 2 实验报告（第 12 组）」，与 zip 内 `Lab2_Report_team12/Lab2_Report_team12.pdf` **哈希相同**
  - `submission/Lab2_Report_team12/`（已展开目录，399 文件，与 zip 逐文件哈希 0 差异）
  - 工作区最终 RTL：`lab2/lab2_1/verilog/`（9 个 .v，与 zip `lab2_1/configs/pipe-fwd/rtl/` 逐字节相同）、`lab2/lab2_2/src/conv_accel.v`（== zip `lab2_2/rtl/conv_accel.v` == `configs/P_OC1/conv_accel.v`，sha `760e008e…337f4`）
- 原始课程包（只读）：`C:\Users\DELL\Downloads\lab2\lab2` — 5 个说明 md：`README.md`、`lab2_1/README.md`、`lab2_1/DSE_AREA.md`、`lab2_2/README.md`、`lab2_2/DSE_AREA.md`（439 个文件，含 `lab2_1/golden_result` 280 个）
- 方法：Python `zipfile` + SHA-256 全量校验 zip/manifest/展开目录；PyMuPDF 读取 PDF 全文/元数据；对 `lab2/` 与原始包做全树哈希比对；对 14 个 lab2_1 配置用 `run/common.py:load_design()` 同一算法从 zip 内快照**重算** `rtl_fingerprint` 与 `validation_fingerprint`；逐项读 `sim_summary.json`/`sim.log`/`frame_cycles.txt`/`dse_summary.json`/`run_manifest.json`；重算两套 Pareto 前沿；解析报告 HTML 表格与 PDF 正文逐项比对 zip 数据；扫描全部 zip 文本文件中的组号与路径引用。
- 本文件是本次核对唯一写入的文件；未修改任何其它文件，未执行 git。

---

## 1. 与上一轮（v3_requirements）缺口对照

| v3 ID | v3 级别 | 终态（v4 核对结果） | 结论 |
|---|---|---|---|
| G-1 `conv_accel.v` 无 `P_K`，报告 §3.2/§3.3 写成基线参数 | MEDIUM | 报告 §3.2 已改为：「保留原 8 个功能参数与全部端口，**基线最终版新增架构参数 P_OC（默认 1）**；抽头并行变体（`configs/lab2_2/P_OC3_TK*` 与 `P_OC2_TK2`）再增加 `P_K`；OVL 变体增加第二组累加器 bank 与 `full` 标志」。与实物一致：最终 `conv_accel.v` 仅 8 原参数 + `P_OC=1`（无 `P_K`）；`P_OC1/2/3` 快照 7,841 B 无 `P_K`；6 个 TK 快照 8,587–11,835 B 含 `P_K`（默认 2/3/5/9 与报告表逐项一致）；§3.5 表把 `P_OC1/2/3` 标为 `P_K=1` 等价。 | **已修复（MET）**；仅剩措辞 NOTE（R-6） |
| G-2 zip 压平/改名（`lab2_1/rtl`、`lab2_2/rtl`） | LOW | 布局未变，但新增包根 `README.txt`（3,307 B，已入 manifest）：列出全部目录内容、说明「把 `lab2_1/rtl/*.v` 覆盖回 `.../lab2_1/verilog/`、`lab2_2/rtl/conv_accel.v` 覆盖回 `.../lab2_2/src/`」的复现步骤；`GIVEN_SUPPORT_NOTES.txt`、`MANIFEST.txt`、报告 §4.1/§4.2 均给出一致映射；文件内容 100% 逐字节正确。 | **部分满足（PARTIAL，LOW）**：内容无损、可复现路径明确，不构成交付阻断；字面仍偏离 `lab2_2/README.md:121`「保留相对目录结构」（见 R-3） |
| G-3 6 个 `design_note.md` 未打包 | LOW（可选） | zip 仍无 `design_note.md`；6 个变体的源码快照与参数默认值齐全，报告 §2.5 表逐配置给出微架构说明。 | **未变，可选（NOTE，R-5）**，非课程包硬性要求 |
| G-4 「22 个给定文件」表述 | LOW | 报告 p12 已改为「lab2_1 的 **22 个非文档给定文件**（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、**112 个 test_progs** 和 **280 个 golden_result** 文件，以及 lab2_2 的 **14 个给定文件**，在工作区与节点均与原始包 SHA-256 一致」。计数已核对正确（lab2_1 给定 25 文件 = 22 非文档 + README/DSE_AREA/.gitignore；test_progs 112；golden_result 280；lab2_2 给定 14）。**但**工作区 `lab2/lab2_1/golden_result` 目录不存在（仅原始包与节点有 280 个；包内 audit addendum 也写「intentionally absent from the local mirror」），故「在工作区…均一致」对 golden_result 字面不成立。 | **部分修复（PARTIAL，LOW）**：计数已准确，工作区/golden_result 措辞仍不实（R-2） |
| G-5 缺 `cell_area_um2` / 平均 CPI 公式 / Pareto 定义 | LOW | PDF 全文仍 **0 次**出现 `cell_area_um2`、`Cell Area`；无「平均 CPI = (CPI_1+…+CPI_56)/56」显式公式（仅「56 例等权 mean CPI」）；三帧平均只写「周期指标为 C09 帧 1 / C10 帧 1 / C10 帧 2 三帧平均」而无 `(a+b+c)/3` 公式（§3.5 给了各配置闭式周期公式）；Pareto 仅列前沿并两次用「支配」，未写「两项都不大于且至少一项更小即被支配」的一般定义。数值/口径/资格规则本身全部正确。 | **未修复（PARTIAL，LOW，R-1）** |
| G-6 包内审计报告为陈旧快照；`audit_variants.md` 等未打包 | LOW | 两份 `audit_report.md` 末尾均追加 `Post-audit addendum (2026-12-16)`：lab2_1 说明 F-07 已解决（工作区 `pipeline.v` 恢复为 `03b0386f…` 基线，与 sim/dse 指纹一致）并说明 `golden_result` 本地镜像缺失；lab2_2 说明报告已写、9 个配置 DSE 全部完成且 timing-MET、F2 已由隐藏用例验证、F4 的「pending」声明被取代。`EVIDENCE_OPTIONAL/lab2_1/audit_variants.md`（50,020 B）与 `lab2_2/audit_variants.md`（32,939 B）已打包（与 `results/` 工作区同哈希；后者含 9/9 变体，「No SUSPECT variants」）；`difftest2/` 摘要已打包。 | **已修复（MET）**；残留：lab2_2 F3（`mapped.v/mapped.sdc/genus.log` 未归档）与 F4 正文旧措辞（由 addendum 明示取代）→ NOTE（R-7） |
| G-7 悬空/包外引用 | LOW | `report/notes/lab21_case_cpi_analysis.md` 引用已删除；`results/lab2_1/sim_pipe-fwd_vcs` 改为包内 `EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs` ✓；`difftest2_summary.md` ✓；`audit_variants.md` ✓；p12 `build_report.py`/`results/` 引用已删除；`configs/` 正文路径与 zip 结构一致。**残留**：§2.4「分析摘要见 `EVIDENCE_OPTIONAL/lab2_1/`」为目录级指针，该目录内无对应 CPI 分解分析文件（「约 30,078 拍等取指」「秩相关系数 0.997」仅存于工作区 `report/notes/lab21_case_cpi_analysis.md`，未打包）；§3.2 写 `configs/lab2_2/P_OC3_TK*`（工作区式前缀，zip 内为 `lab2_2/configs/P_OC3_TK*`）。 | **大部分修复（PARTIAL，LOW，R-4）** |
| G-8 TK5/TK9 裕量 0 ps | NOTE | 报告已明写「P_OC3_TK5/TK9 直接 0.000 ns」「P_K≥3 后串行累加链已经顶到 10 ns 的边」。 | 已处理 |
| G-9 账号/主机/GitHub | NOTE | 报告 §4.2 仍含 `ssh -p 11136 s2400012891@10.129.70.17`，§4.3 含 GitHub 仓库名。 | 未变（NOTE，R-8） |
| G-10 lab2_1 无逐例原始文本日志 | NOTE | 仍为 `sim_summary.json` + `sim_cases.csv`（56 例逐例 status/cycles/instructions/cpi + 指纹），符合 `lab2_1/README.md:65` 点名的「完整仿真 `summary.json`」。 | 未变（NOTE，R-10） |
| G-11 lab2_2 `architecture_params={}` | NOTE | 9/9 仍为 `{}`；参数由快照默认值体现（已核对 9/9 与报告表一致；`run_manifest.input_files` 的 `src/conv_accel.v` sha == 快照 sha 9/9）。 | 未变（NOTE，R-9） |
| G-12 lab2_2 缓冲/复用与 AI 过程偏简 | NOTE | §3.2 新增「数据流与复用」整段（output-stationary、部分和驻留累加器、`xmem`/`wmem` 整帧常驻寄存器阵列 60 B+54 B、每拍共享 1 个输入读供 `P_OC` 路乘法复用、权重 `P_OC` 路读（TK 为 `P_K×P_OC`）、同权重在相邻空间位置重复使用、默认 CALC/EMIT 串行、OVL 双 bank 重叠）；§3.3 扩写 AI 过程（子 agent 首版 10/10、独立子 agent 逐条审 + Python 行为模型 5 几何×P_OC 1–4、2220 组随机参数、120 帧反压、40 次复位取消、VCS/洁净室、9 配置由来）。 | 已改进（满足） |

---

## 2. 逐条合规矩阵

状态：MET = 满足；PARTIAL = 部分满足（已注明影响）；MISSING = 缺失；N/A = 不适用。

### 2.1 通用（`README.md`）

| 要求 | 终态证据 | 状态 |
|---|---|---|
| G-01 上传 PDF 报告 + 源码/结果压缩包 | `report/Lab2_Report_team12.pdf` 与 `submission/Lab2_Report_team12.zip` 均存在；zip 内含同名同哈希 PDF | MET |
| G-02 CPU 56/56、卷积核 10/10 | lab2_1：`configs/*/sim_summary.json` 14/14 `test_count=56, full_suite=true, all_passed=true`（基线 `pipe-fwd` mean CPI 3.160133088038037，总指令 169,659）；lab2_2：`configs/*/sim.log` 9/9 含 10 条 `[PASS]`、0 `[FAIL]`、`ALL TEST CASES PASSED (10/10)`；另 VCS 与洁净室复现各一套 | MET |
| G-03 不修改给定支持模块/公开测试/golden/验收条件 | 全树比对：工作区 `lab2/` 159 文件中 152 个与原始包逐字节相同，仅 7 个学生文件不同（6 模块 + `conv_accel.v`）；原始包独有 = `lab2_1/golden_result/` 280 个（未复制即未改）；zip 内 `dse_rtl.f`（lab2_1）=`dse/rtl.f` ✓、`run_conv.f`=`run/conv.f` ✓、`dse_rtl.f`（lab2_2）=`dse/rtl.f` ✓；14 个配置快照的 `regfile.v/icache.v/cachemem.v` 与原始同哈希；`GIVEN_SUPPORT_NOTES.txt` 的 5 个 SHA-256 与原始包一致 | MET |
| G-04 同一测试集/库/约束；CPU 面积 vs 56 例等权 CPI，卷积核面积 vs 三帧平均周期 | 14 个 lab2_1 `run_manifest`/`dse_summary`：30.0 ns、GPDK045、Genus medium、2 CPU、IO 1 ns/0.1 ns/0.01 pF、`core_area`；`comparison_fingerprint` 14/14 同 `93bc6179…`、`validation_fingerprint` 14/14 同 `bedbd8b4…`（且由原始包重算 = `bedbd8b4b8569f295087…`）；9 个 lab2_2：`functional_params` 9/9 = 5/6/2/3/3/3/1/1、`clock_period_ns=10.0`、同库同约束 | MET |
| G-05 不要求穷举；各挑几个方案；Pareto 只针对实际探索的有效候选 | lab2_1 14 个、lab2_2 9 个实测配置；全部 `eligible=true`/`timing_met=true`；两套 Pareto 由包内数据独立重算与报告 ★ 完全一致（§3.1） | MET |
| G-06 报告内容 + 每组源码/参数、全量日志、综合汇总，可放回原包复现 | 报告 §1–§4 覆盖；每组配置源码快照、仿真记录、综合 `dse_summary.json/csv`、`run_manifest.json`、`area.rpt`、`timing.rpt` 齐全；lab2_1 指纹 14/14 重算一致；目录映射见 R-3 | MET（措辞缺口见 R-1/R-3） |
| G-07 命名 `Lab2_Report_teamxx.pdf/.zip`；只打包需要的文件 | 文件名、zip 顶层目录、zip 内 PDF、PDF `<title>`/author、`manifest.json`（`team="team12"`, `package="Lab2_Report_team12"`）、`README.txt`、`MANIFEST.txt` 均为 team12；全部 zip 文本文件扫描组号仅命中 `12`（12 处），无其它组号；无 `build/`、`__pycache__/`、`.git/`、`xcelium.d/`、`csrc/`、PDK、临时文件；扩展名分布 v178/json65/rpt46/csv39/s20/txt18/md5/png6/log12/vcd4/f3/py2/pdf1 | MET |
| G-08 运行方式（`make test`/`make xrun`；`make vcs`/`make xrun`；`make dse`） | 报告 §4.2 与两个 `Makefile` 逐条对上：`make xrun` 打印 `Mean CPI (56 equally weighted cases): 3.160133088`（`run_tests.py:291`）；仿真目录 `build/sim/xrun/<name>_<stamp>_<uuid>/summary.json`（`run_tests.py:247`）；`make dse SIM_SUMMARY=… DSE_ARGS='--name …'`；`make dse DSE_ARGS='--name P_OC1'`；lab2_2 `+case=` 会覆盖 `build/xrun/sim.log` | MET |
| G-09 报告模板/页数 | 原始 5 个 md 无报告模板或页数规定；PDF 12 页，lab2_2 部分约 4.7 页（§3），符合「简短实验报告」定性要求 | N/A |

### 2.2 lab2_1（`lab2_1/README.md`、`lab2_1/DSE_AREA.md`）

| 要求 | 终态证据 | 状态 |
|---|---|---|
| C-01 `verilog/` 六个模块实现（模板仅 IO） | zip `lab2_1/rtl/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v`，与工作区 `lab2/lab2_1/verilog/`、`configs/pipe-fwd/rtl/` 逐字节一致；sha：pipeline `03b0386f…`、if `f09f6072…`、id `5e413519…`、ex `15e55cf0…`、mem `a56914a1…`、wb `bf6e0a08…` | MET |
| C-02 保留顶层 `pipeline` 端口及含义；内部阶段可加控制端口；新增 RTL 入 `dse/rtl.f` | 模板 vs 提交：`pipeline.v` 29 个端口**逐项相同**；基线 + 14 个配置快照 15/15 端口表 == 模板；内部阶段新增端口（`if_stage`: `front_stall`；`id_stage`: 5 个输出；`ex_stage`: `ex_branch_target_out`；`wb_stage`: `mem_wb_reg_write/mem_wb_illegal`）属 README:10 明示允许；无新增 RTL 文件，`dse_rtl.f` 与原始 `dse/rtl.f` 逐字节相同（`2342b07e…`） | MET |
| C-03 使用并不改 `regfile.v/icache.v/cachemem.v`；提交/HALT/非法/错误状态语义 | 三个支持模块哈希与原始一致（`1b83b2e1…`/`c2b46862…`/`36ee837a…`）；`sys_defs.vh` `4a241796…`；56/56 通过（含 4 个非法终止用例 `badnewarr/badsub/bubble/char_at_test`，`terminal_status=3` 符合预期；`00-halt.s`/`halt.s` 1 条指令 CPI=10）；审计 F-01 MINOR 未在 56 例触发并已在报告 §2.4 如实披露 | MET |
| C-04 全量 56/56 与 `ALL TEST CASES PASSED (56/56)` | 14/14 `sim_summary.json` 56 例 `passed=true`；`cleanroom_repro/summary.json` 与 `sim_pipe-fwd_vcs/summary.json` 亦 56/56 同指纹 | MET |
| C-05 56 例等权算术平均 CPI | 由 `pipe-fwd/sim_summary.json` 56 个 case 的 `cpi` 重算均值 = 3.160133088038037 == `mean_cpi`；`cpi_metric="arithmetic mean of the 56 individual case CPIs"`；`instruction_count_rule`（HALT 计入、非法指令不计）与 `cycle_count_rule` 与 README:51 一致 | MET |
| C-06 30 ns 理想时钟；面积含 regfile+icache、不含外部存储器；面积/CPI 越小越好，Pareto 定义 | 14/14 `clock_period_ns=30.0`、`mapped_top=core_area`；`pipe-fwd/area.rpt`：`core_area 150491.320`，含 `cachemem_0 102071.713` + `regfile_0 21475.163`（占 82.1%，与报告「约 82%」一致）；Pareto 前沿重算 = `pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1`（7 个）与报告一致。**报告未写出 Pareto 一般定义** → G-5 | MET（约束/数值）；定义缺口见 R-1 |
| C-07 提交六模块 + 辅助 RTL/头文件 + 更新后 `dse/rtl.f` + 全量测试与面积/CPI 汇总 | zip `lab2_1/rtl/`：6 模块 + `dse_rtl.f` + `GIVEN_SUPPORT_NOTES.txt`；无辅助 RTL/头文件需求（`sys_defs.vh` 为给定）；`lab2_1/configs/<cfg>/` 每组 7 个记录文件 + 9 个 .v = 224 文件 | MET |
| C-08 每组配置：源码/可复现参数、仿真 `summary.json`、综合 `summary.json`/`summary.csv`、`run_manifest.json` | 14/14 齐全；用包内快照按 `common.py:load_design()` 重算 `rtl_fingerprint` **14/14 == `sim_summary` 且 == `dse_summary`**；`dse_summary.simulation_summary_sha256` 14/14 == 包内 `sim_summary.json` 哈希；`pipe-nofwd` 快照中 8 个文件由脚本从基线补齐（manifest `notes` 记录），因重算指纹与记录一致，补片内容即实际被测 RTL | MET |
| C-09 DSE 入口条件与统一约束 | 14/14 `run_manifest.conditions`：Genus medium、2 CPU、30 ns ideal、IO 1 ns/0.1 ns/0.01 pF、`um^2`、`area_boundary` 含所用 regfile/icache、不含外部存储；`library_sha256` 一致 | MET |
| C-10 仅 `eligible=true`（56/56 且 `timing_met=true`）参与比较；指纹一致 | 14/14 `eligible=true`、`timing_met=true`、`functional_test="passed_56_of_56"`、`eligibility_reasons=[]`；worst slack 11.773–19.931 ns（全 MET）；`comparison_fingerprint`/`validation_fingerprint` 各 14/14 相同 | MET |
| C-11 综合运行目录内容（`gates.rpt`/`mapped.v`/`mapped.sdc`/`genus.log`） | DSE_AREA:46-53 描述为运行目录内容；README:65 的提交清单只点名 `summary.json/summary.csv`、`run_manifest.json` 等，未点名这些文件；zip 每组含 `area.rpt`/`timing.rpt`，无 `gates.rpt/mapped.v/mapped.sdc/genus.log` | PARTIAL（不影响提交清单；NOTE R-7） |
| C-12 不要求穷举 | 14 个配置：5 级流水基线 + 串行核 + 迭代乘法器 6 档 + ALU 共享/ID 分支/提前访存/去气泡/去前向/四合一 | MET |

### 2.3 lab2_2（`lab2_2/README.md`、`lab2_2/DSE_AREA.md`）

| 要求 | 终态证据 | 状态 |
|---|---|---|
| K-01 可综合参数化 `src/conv_accel.v` | zip `lab2_2/rtl/conv_accel.v`（7,841 B，sha `760e008e…337f4`）== `configs/P_OC1/conv_accel.v` == 工作区 `lab2/lab2_2/src/conv_accel.v`；9/9 配置 `status="ok"` 非 `empty_design` | MET |
| K-02 参数实例化确定、不写死 | RTL `localparam OUT_H/OUT_W/NUM_X/NUM_W` 由参数推导；10 个公开用例覆盖 5 种几何（非方形核、STRIDE=2、PAD 0/1、通道 1/2/3/8），9 个配置覆盖 `P_OC∈{1,2,3}`、`P_K∈{2,3,5,9}` 全部 10/10 且综合成功 | MET |
| K-03 保留顶层 `conv_accel`、参数名、全部端口；新文件入 `run/conv.f` 与 `dse/rtl.f`（后者不含 TB） | 9/9 快照：模块名 `conv_accel`、12 个端口逐项与模板相同；原 8 参数名/顺序/默认值 5,6,2,3,3,3,1,1 全部保持；`P_OC` 仅追加在 `PAD` 之后；无新增源文件；`run_conv.f` == 原始 `run/conv.f`（`85bc6f87…`）、`dse_rtl.f` == 原始 `dse/rtl.f`（`a9f24860…`），均不含 testbench | MET |
| K-03b（v3 报告 vs 实物口径）`P_OC/P_K` 表述（非课程包明文，属验收口径） | 报告 §3.2 已准确区分：基线最终版仅 `P_OC=1`；TK 变体（`P_OC3_TK*`、`P_OC2_TK2`）含 `P_K`；OVL 含双 bank/`full`（RTL 快照 `calc_active`/`emit_busy`/`full` 存在，基线为 `S_IDLE/S_CALC/S_EMIT` 三态）。§3.5 表以 `P_K=1` 标注 `P_OC1/2/3`。残留措辞见 R-6 | MET（措辞 NOTE） |
| K-04 互相关数值规则 + 时序规则 1–5 | 9/9 `sim.log` 10/10 PASS（含 C04 忙时忽略写/启动、C05 中途复位、C03/C06/C07 反压、C06 旧帧残差、C07 稀疏、C08 抵消、C09/C10 稠密）；VCS 与 Xcelium 帧周期一致（1710/1710/1710） | MET |
| K-05 全量 10/10 日志、按配置独立保存 | 9/9 `configs/<cfg>/sim.log` 含 `ALL TEST CASES PASSED (10/10)`；另有 `EVIDENCE_OPTIONAL/lab2_2/{cleanroom_repro,vcs_check}/sim.log` 各一套 10/10 | MET |
| K-06 提交 `src/conv_accel.v` + 辅助 RTL/头文件 + `run/conv.f` + `dse/rtl.f`，**保留相对目录结构** | 内容逐字节正确；但 zip 为 `lab2_2/rtl/{conv_accel.v, run_conv.f, dse_rtl.f}`，未保持 `src/`、`run/`、`dse/` 相对路径；映射记录于包根 `README.txt`、`MANIFEST.txt`、报告 §4.1/§4.2 | PARTIAL（LOW，R-3） |
| K-07 简短报告：数据流、输入/权重缓存或复用、AI 生成与修改过程、DSE 取舍 | §3.2 数据流（output-stationary、IDLE/CALC/EMIT、每组 CALC→EMIT、`active_c` 掩码、TK 抽头展平/掩码、OVL 双 bank 控制）+「数据流与复用」段（`xmem` 60 B/`wmem` 54 B 常驻、共享输入读、权重复用、跨位置复用）；§3.3 AI 生成与验证过程（首版 10/10、独立审计 + 行为模型 2220 组随机参数/120 帧反压/40 次复位、VCS/洁净室、9 配置由来）；§3.5 取舍分析 | MET |
| K-08 每组配置 `sim.log` + 综合 `summary.json/csv` + `run_manifest.json` + 源码；报告列 C09 f1、C10 f1/f2、平均、面积、时序 | 9 组 × 8 文件（`conv_accel.v`, `sim.log`, `frame_cycles.txt`, `dse_summary.json/.csv`, `run_manifest.json`, `area.rpt`, `timing.rpt`）；报告表 9 行与 zip 数据逐项吻合（面积/单元/裕量/时序/三帧/平均/Δ/★ 全部 ok=True，见 §3.1） | MET |
| K-08b 功能测试与综合对应同一配置 | 9/9 `run_manifest.input_files` 中 `src/conv_accel.v` sha == 同目录快照 sha；9/9 有 10/10 `sim.log`；每配置仿真/综合一一对应 | MET |
| K-09 不要求穷举所有数据流/优化方向/参数组合 | 9 个配置均为 output-stationary 派生（`P_OC`×`P_K` 扫描 + OVL 双缓冲），README:7 明示「挑选几个…即可」，未做 IS/WS 不构成缺项 | MET |
| K-10 仅 10/10 通过且 10 ns 时序满足的配置纳入比较 | 报告 §3.5 明写该规则；9/9 `timing_met=true`、`status="ok"`；9/9 各有 10/10 日志 | MET |
| K-11 统一条件：顶层 `conv_accel`、8 功能参数固定、GPDK045、10 ns、IO 条件、`Cell Area` | 9/9 `functional_params` 一致、`clock_period_ns=10.0`、`mapped_top="conv_accel_IN_H5_IN_W6_IN_C2_OUT_C3_K_H3_K_W3_STRIDE1_PAD1"`；`run_manifest.conditions` 含 1 ns/0.1 ns/0.01 pF/medium/2 CPU/`um^2` | MET |
| K-12 三帧平均公式、`cell_area_um2`、Pareto 定义、保存全量日志 | 数值/口径正确：9/9 平均 = (C09f1+C10f1+C10f2)/3 = `frame_cycles.txt` 的 `average` = `sim.log` 三帧值；面积取 `dse_summary.cell_area_um2`；Pareto 重算 = 除 `P_OC2_TK2`（被 `P_OC3` 支配）外 8 个，与报告 ★ 一致；全量日志齐。**报告未点名 `cell_area_um2`/`Cell Area`，未写 Pareto 支配定义和平均周期公式** | PARTIAL（数值 MET；定义缺口 R-1，LOW） |
| K-13 参数探索方式（`--param` 或改 RTL 默认值） | 9 个快照默认值与报告表一致（`P_OC1/2/3`：1/2/3；`P_OC2_TK2`：2/2；`P_OC3_TK2`：3/2；`P_OC3_TK3`：3/3；`P_OC3_TK5`：3/5；`P_OC3_TK9`：3/9；`P_OC3_TK2_OVL`：3/2+双 bank）；DSE_AREA:65 明示改 RTL 默认值合法；`architecture_params={}` 见 R-9 | MET（NOTE） |

### 2.4 报告必需讨论点（任务口径 a–f）

| 检查 | 终态结论 | 状态 |
|---|---|---|
| lab2_1 设计思路/接口与时序/微架构 | §2.1 指令集与编码细节（literal 零扩展 8 位、位移符号扩展 16 位、分支 sext21<<2、0x1a 组规则、指令字按 PC[2] 选半）；§2.2 IF/ID/EX/MEM/WB、三路转发（`mem_result_w`/`mem_wb_result_reg`/`wb_hold`）、load-use 气泡、分支 EX 解析 2 拍惩罚、共享总线仲裁与 icache 填充门控、mem FSM 两态、提交/终止语义 | MET |
| lab2_1 AI 生成与修改过程 | §2.3 迭代记录（39→56；4 个根因表：分支重定向污染 cachemem、`wb_hold`、0x1a 组语义、取指气泡陈旧控制位；VCS 复测、20 程序×3 变体 + 30 程序×9 变体共 330 组差分 0 失配、独立审计、洁净室） | MET |
| lab2_1 全量测试结果 | §2.4 56/56、mean CPI 3.160133088、总指令 169,659、4 个非法终止用例、`00-halt/halt` CPI=10、前 10 高 CPI 占 34.27%（报告「大约三分之一」）、`03-mult-add-parallel` 40,115 拍、regfile+icache 82.1%、测试平台检查项表述已改为「测试平台的检查项和用例覆盖了…」（不再暗示主动错误注入） | MET |
| lab2_1 DSE 与 Pareto 分析 | §2.5 表 14 行 + 图 2-2 + 曲线/取舍分析（前沿 7 个；`serial` 被 `iter-mul8` 支配；`pipe-combo` 支配 earlyld/bid/nohaz；`pipe-alusub` 零 CPI 代价降面积；迭代乘法器 64/MUL_BITS+2 拍规律） | MET |
| lab2_1 必要波形 | 图 3-2（05-loop 分支冲刷/2 拍惩罚）、图 3-3（12-copy 访存停顿）在报告中（置于 §3.4 并注明为 lab2_1 波形回放），对应 VCD 在 `EVIDENCE_OPTIONAL/waveforms/` | MET |
| lab2_2 计算规则/接口与时序 | §3.1 互相关、有符号 8 位→精确 32 位、无偏置/截断/饱和、OUT_H/OUT_W 整数除法、5 种几何；时序 5 条规则逐条对应（复位取消、装载门控、start/busy、out_valid 保持、done 单拍、换帧保留且清零累加器） | MET |
| lab2_2 数据流、缓存与复用 | §3.2 存储（`xmem`/`wmem`、越界保护、不清空）、状态机、输出掩码、参数化、数据流与复用整段（见 G-12） | MET |
| lab2_2 AI 生成与修改过程 | §3.3 首版 10/10、独立子 agent 逐条审、Python 行为模型交叉验证（5 几何×P_OC 1–4、2220 组随机参数、120 帧反压、40 次复位取消）、VCS/洁净室、9 配置的引入顺序与逐一验证 | MET |
| lab2_2 全量测试结果与波形 | §3.4 10/10、C09/C10 三帧 1710；图 3-1（C03 反压波形，`out_data` 0x34E/0x3AC 保持、末握手沿 1973、done 单拍） | MET |
| lab2_2 DSE 与 Pareto 分析 | §3.5 统一条件、表 9 行、图 3-4、周期模型验证（P_OC1 1710 / P_OC2 1170 / P_OC3 630 / TK2 390 / TK3 270 / TK5 210 / TK9 150 / P_OC2_TK2 690 / OVL 303，全部与实测一致）、取舍（面积线性、P_OC=2 除不尽、⌈9/P_K⌉ 阶梯、时序裕量变薄、OVL 最划算、选型建议）；明确写出「P_OC3_TK5/TK9 直接 0.000 ns」 | MET（缺显式定义 R-1） |

---

## 3. 独立复核证据（本次重算）

### 3.1 数值与 Pareto 重算

| 对象 | 重算结果 | 与报告一致 |
|---|---|---|
| lab2_1 14 配置 | 面积 141,910.848–150,775.779 µm²、cells 31,388–34,406、slack 11.773–19.931 ns（全 MET）、mean CPI 2.824732–7.817825；Δ 面积/Δ CPI 逐行重算 | 14/14 行全部 ok（面积 ±0.06、CPI ±5e-7、slack ±0.0006、Δ ±0.006%） |
| lab2_1 Pareto | 重算前沿 = `iter-mul1, iter-mul2, iter-mul4, iter-mul8, iter-mul16, pipe-alusub, pipe-combo`（7） | ★ 7 处一致；`serial` 被 `iter-mul8` 支配，`pipe-fwd/bid/nohaz/earlyld/nofwd/iter-mul32` 被 `pipe-combo` 支配 |
| lab2_2 9 配置 | 面积 14,198.258–95,090.133 µm²、cells 3,896–37,150、slack 0.000–2.467 ns（全 MET）；三帧 = `frame_cycles.txt` = `sim.log` = 报告表（1710/1170/630/390/270/210/150/690/303，三帧均相同）；平均 = 三帧均值 | 9/9 行全部 ok |
| lab2_2 Pareto | 重算前沿 = 除 `P_OC2_TK2`（25,149.483 µm²/690 cyc，被 `P_OC3` 18,146.982/630 支配）外 8 个 | ★ 8 处一致 |
| 派生数字 | OVL：33151.360/30123.360 = +10.05%、303/390−1 = −22.3%；P_OC1→2 +1,811.3、P_OC2→3 +2,137.4、平均每路 +1,974.4、P_K=2 增量 +4,973.9；报告均一致 | ✓ |

### 3.2 指纹/可复现性重算

- **lab2_1**：用 zip `configs/<cfg>/rtl/*.v`（9 个）+ 原始 `dse/rtl.f`（== zip `dse_rtl.f`）+ 原始 `sys_defs.vh` 按 `load_design()` 规则（11 条记录、排序、紧凑 JSON）重算 `rtl_fingerprint`：**14/14 == `sim_summary.rtl_fingerprint` == `dse_summary.rtl_fingerprint`**（`pipe-fwd` = `06bee11447dc…`）。
- **validation_fingerprint**：由原始包 `testbench/{testbench.sv,mem.v}`、`run/{run_tests.py,common.py}`、56×(`.s`,`.mem`,3×`golden_result/*.out`) 共 280+112+... 条记录重算 = `bedbd8b4b8569f295087…`，== 14/14 `sim_summary.validation_fingerprint`。
- **lab2_2**：9/9 `run_manifest.input_files[src/conv_accel.v].sha256` == 同目录快照 sha；`P_OC1` = `760e008e…337f4` == zip `lab2_2/rtl/conv_accel.v` == 工作区 `lab2/lab2_2/src/conv_accel.v`。
- 最终 RTL 与记录一致：`pipe-fwd` 快照 9 个 .v == 工作区 `lab2/lab2_1/verilog/`（含 3 个给定支持模块）。

### 3.3 zip / manifest / 命名

- 399 条目 = 397 payload（`manifest.json.files` 逐条 `size`+`sha256` 与 zip 内容比对：0 缺失、0 不符；`totals={payload_files:397, payload_bytes:9976984, pending_items:0}`、`pending=[]`）+ `MANIFEST.txt` + `manifest.json`（两者按 `policy` 不自哈希）。
- `manifest.json`：`team="team12"`、`package="Lab2_Report_team12"`、`notes` 记录 `pipe-nofwd` 快照补片来源。
- `MANIFEST.txt`：`PENDING - expected items not yet present (0)`；`Payload files (397; MANIFEST.txt and manifest.json excluded from self-hash)`。
- 组号扫描：全部 zip 文本文件（.v/.json/.csv/.txt/.md/.log/.py/.s/.f/.rpt）中 `team NN`/`第 NN 组` 命中仅 `12`（12 处），无其它编号。
- 展开目录 `submission/Lab2_Report_team12/` 与 zip 399/399 同哈希；无目录条目、无 `build/__pycache__/.git/xcelium.d/csrc/PDK` 等。

### 3.4 报告内部数字核对（PDF 正文）

- 总指令 169,659（56 例求和）✓；总周期 509,943 ✓；4 个非法终止用例（`badnewarr/badsub/bubble/char_at_test`，`terminal_status=3`，指令数 50/554/3462/962）✓；`00-halt.s`/`halt.s` = 1 条指令 10 拍 ✓；前 10 高 CPI 占 56×mean CPI 的 34.27% ✓；`03-mult-add-parallel.s` 40,115 拍 ✓；`cachemem_0 + regfile_0 = 123,546.876 / 150,491.320 = 82.1%` ✓。
- 图：PDF 6 张图（p3/p5/p7/p8×2/p10）对应 图 2-1、2-2、3-1、3-2、3-3、3-4；`EVIDENCE_OPTIONAL/report_assets/` 6 个 PNG 齐全；VCD 4 个 + README。
- 报告 §4.1 六条与 zip 实际逐条一致（lab2_1/rtl 8 文件、lab2_1/configs 224、lab2_2/rtl 3、lab2_2/configs 72、EVIDENCE 84+ 文件、manifests PENDING=0）；未被 §4.1 逐名点到的包内条目仅 `README.txt`（根）与两份 `audit_variants.md`（可归入「审计报告」）。
- 报告引用路径解析：`EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md` ✓、`EVIDENCE_OPTIONAL/lab2_1/sim_pipe-fwd_vcs` ✓、`EVIDENCE_OPTIONAL/lab2_2/audit_variants.md` ✓、`lab2_1/configs/pipe-fwd/sim_cases.csv` ✓、`lab2_2/configs/<cfg>/conv_accel.v` ✓；`difftest_summary.txt` 20 程序×3 变体（base/nofwd/mul8/mul1）与 `difftest2_summary.md` 9 变体×30 程序 = 270 组，合计 330 组，与 §4.3 一致。

---

## 4. 残留缺口清单（严重级别 + 修复建议）

> 本次核对**无 HIGH / MEDIUM 级缺口**；以下均为 LOW 或 NOTE。

### R-1 · LOW（承接 G-5，未修）· 报告未写出指标定义：`cell_area_um2`/`Cell Area`、平均 CPI 公式、三帧平均公式、Pareto 支配定义
- 现状：PDF 全文 0 次 `cell_area_um2`/`Cell Area`；只写「56 例等权 mean CPI」「周期指标为 C09 帧 1 / C10 帧 1 / C10 帧 2 三帧平均」「仅将 56/56 全通过且 `timing_met=true` 的配置计入比较」「仅 10/10 通过且 10 ns 时序满足的配置纳入比较」；Pareto 仅列前沿并用两次「支配」，未给定义。
- 影响：数值与判定全部正确且可重算（§3.1），仅缺少与 `DSE_AREA.md` 原文对应的显式定义，属于评分完整性而非正确性。
- 建议（若还允许重建）：在 §2.5 与 §3.5 各加 2–3 句——「面积取综合摘要 `cell_area_um2`（顶层标准单元 `Cell Area`，µm²；lab2_1 边界 `core_area` 含给定 regfile+icache、不含外部存储）；平均 CPI = (CPI_1+…+CPI_56)/56（每例等权）；lab2_2 平均周期 = (C09 帧1 + C10 帧1 + C10 帧2)/3；两项均越小越好，若另一有效配置两项都不大于它且至少一项更小则它被支配，未被支配者为本次采样范围的 Pareto 前沿」。随后 `python report/build_report.py` 重建 PDF 并重跑 `package_submission.py`（PDF 哈希会变）。

### R-2 · LOW（承接 G-4，部分修复）· p12/§1 对工作区与 `golden_result` 的表述不实
- 现状：p12「…112 个 test_progs 和 280 个 golden_result 文件…在工作区与节点均与原始包 SHA-256 一致」；实际工作区 `lab2/lab2_1/golden_result/` 不存在（仅原始包与节点有 280 个；包内 `audit_report.md` addendum 自己写「intentionally absent from the local mirror」）。
- 影响：仅文字严谨性；提交包不含也不声称含 golden_result。
- 建议：改为「…112 个 test_progs 与 lab2_2 的 14 个给定文件在工作区与节点均与原始包 SHA-256 一致；280 个 golden_result 文件在节点与原始包一致（本地镜像以链接方式引用、未复制副本，未修改）」。

### R-3 · LOW（承接 G-2，已加 README.txt 缓解）· 压缩包未按课程相对目录结构组织
- 现状：`lab2_1/verilog/*.v` → `lab2_1/rtl/*.v`；`lab2_2/src/conv_accel.v` → `lab2_2/rtl/conv_accel.v`；`lab2_2/run/conv.f` → `lab2_2/rtl/run_conv.f`；`lab2_2/dse/rtl.f` → `lab2_2/rtl/dse_rtl.f`。内容逐字节正确；`README.txt`（根）+ `GIVEN_SUPPORT_NOTES.txt` + `MANIFEST.txt` + 报告 §4.1/§4.2 均说明映射与覆盖回原包的步骤。
- 判定：不损害可复现性（助教按 `README.txt` 两步覆盖即可），也不影响任何实测结论；仅字面偏离 `lab2_2/README.md:121`「保留相对目录结构」。属于「有意整理、已在根 README.txt 说明」的受控偏差。
- 建议（可选）：若重建 zip，改用原相对路径 `lab2_1/verilog/`、`lab2_2/src/conv_accel.v`、`lab2_2/run/conv.f`、`lab2_2/dse/rtl.f`（内容哈希不变，仅路径与 manifest 变化），并在 §4.1 同步；如不重建，保留现有 README.txt 即可。

### R-4 · LOW（承接 G-7，大部分修复）· 两处引用不精确
- 现状：(a) §2.4「逐例数据见 `lab2_1/configs/pipe-fwd/sim_cases.csv`，分析摘要见 `EVIDENCE_OPTIONAL/lab2_1/`」——包内该目录下并无 CPI 构成分析文件；同段「约 30,078 拍都在等取指」「秩相关系数 0.997」仅能在未打包的 `report/notes/lab21_case_cpi_analysis.md` 找到（逐例 40,115 拍本身可在 `sim_cases.csv`/`summary.json` 核对）。(b) §3.2 写 `configs/lab2_2/P_OC3_TK*`（工作区前缀），zip 内为 `lab2_2/configs/P_OC3_TK*`。
- 建议：把 `report/notes/lab21_case_cpi_analysis.md` 收入 `EVIDENCE_OPTIONAL/lab2_1/` 并把指针改成该文件名（或删去两个未随包的数字/改为指向 `sim_cases.csv`）；把 `configs/lab2_2/…` 改为 `lab2_2/configs/…`。

### R-5 · NOTE（承接 G-3，可选）· 6 个 `design_note.md` 未打包
- 工作区 `configs/lab2_1/{pipe-alusub,pipe-bid,pipe-combo,pipe-earlyld,pipe-nohaz,serial}/design_note.md` 未进 zip；每配置的源码快照 + 默认参数 + 报告 §2.5 微架构说明已足以复现。可选：将其收入 `lab2_1/configs/<cfg>/design_note.md` 或忽略。

### R-6 · NOTE（承接 G-1，措辞）·「在同一 RTL 上再加 P_K」/「在基线 RTL 上参数化/小改」与事实/审计正文略有出入
- 报告 §3.2 写 TK 变体「在同一 RTL 上再加 P_K」，§3.3 写「9 个配置都是在基线 RTL 上参数化/小改得到的：先把 P_OC 和 P_K 做成参数」；实际 TK 快照相对 `P_OC3` 基线是 217→234 行、约 83 行改动的抽头并行扩展（8,587 B vs 7,841 B），包内 lab2_2 `audit_report.md` F4 正文称其为「different RTL (extra `parameter integer P_K`) not covered by this audit」，其 addendum 又称「separate parameterizations of the same RTL」。实质问题（v3 G-1：把 `P_K` 写成基线参数）已消除，仅术语不统一。可选：改为「抽头并行变体在基线基础上重构为抽头并行数据通路并增加 `P_K`」。

### R-7 · NOTE（承接 C-11 / lab2_2 F3，可选）· 未归档 `gates.rpt`、`mapped.v`、`mapped.sdc`、`genus.log`
- `DSE_AREA.md` §3/§4 把这些描述为运行目录内容；两处 README 的提交清单只点名 `summary.json/summary.csv`、`run_manifest.json`、`area.rpt/timing.rpt` 等；报告 §4.1 也未声称包含。不影响复现与判定，可按需补充或忽略。

### R-8 · NOTE（承接 G-9，隐私）· 报告与证据含个人节点账号/主机/GitHub 仓库
- 报告 §4.2 含 `ssh -p 11136 s2400012891@10.129.70.17`，§4.3 含 GitHub 仓库名；`EVIDENCE_OPTIONAL/lab2_*/**/README.txt` 含节点路径。可选脱敏。

### R-9 · NOTE（承接 G-11）· lab2_2 `architecture_params` 均为 `{}`
- 参数以 RTL 快照默认值记录（9/9 与报告表核对一致，`run_manifest.input_files` 记 sha）；可复现性不受影响。可选：在 `lab2_2/configs/README.txt` 列「配置名 ↔ sha256 ↔ P_OC/P_K ↔ 三帧平均 ↔ 面积」。

### R-10 · NOTE（承接 G-10）· lab2_1 每配置无逐例原始文本日志
- 提供 `sim_summary.json`（56 例逐例 status/cycles/instructions/cpi/terminal_status + `rtl_fingerprint` + `input_files` + `validation_inputs`）+ `sim_cases.csv`；与 `lab2_1/README.md:65`「完整仿真 `summary.json`」一致。无需改动。

### R-11 · NOTE（已处理，仅记录）· `P_OC3_TK5`/`P_OC3_TK9` 最差裕量恰为 0.000 ns（MET，无余量）；报告 §3.5 已明写。`MANIFEST.txt` 布局段保留模板句「report PDF (PENDING.txt placeholder if not yet produced)」，同文件 `PENDING - expected items not yet present (0)` 已明确为 0，属无害样板文字。

---

## 5. 未独立复算的声明（与前轮相同的限制）

| 报告声明 | 处理 |
|---|---|
| 「约 30,078 拍都在等取指」「iter-mul4 CPI 增量与 mulq 占比秩相关 0.997」 | 总拍数 40,115 已核；分解值仅存在于工作区 `report/notes/lab21_case_cpi_analysis.md`，未重算（R-4） |
| 「行为模型 2220 组合法参数、120 帧反压、40 次复位取消」「5 几何×P_OC 1–4」 | 与包内 `lab2_2/audit_report.md`、`audit_variants.md` 记载一致（文件级核对，未重跑 Python 模型） |
| 「20 程序×3 变体 0 失配」「30 程序×9 变体 270 组 0 失配」 | 已核 `difftest_summary.txt`、`difftest2_summary.md`（9 变体×30 程序，0 失配）文件级一致，未重跑仿真 |
| 独立审计 0 BLOCKER/0 MAJOR（lab2_1：1 MINOR + 7 NOTE；lab2_2：4 MINOR + 6 NOTE） | 与包内两份 `audit_report.md` 及其 addendum 一致 |
| 洁净室/VCS 复现 | 已核包内摘要文件（56/56 同指纹；10/10、三帧 1710），未在 XLAB 节点重跑 |
| 「本地 git 仓库推送到 GitHub」 | 工作区存在 `.git`；未执行 git（按任务约束），未核远端 |

---

## 6. 结论

- FINAL 交付物（zip `09157351…`、PDF `7a8b05ff…`，两者内嵌一致）**满足课程包的全部硬性交付要求**：CPU 56/56、卷积核 10/10；14+9 个配置全部通过全量测试且时序 MET（`eligible=true`）；仅有效配置参与比较；两套 Pareto 前沿与报告表数值经独立重算全部一致；给定文件未修改；模块/端口/参数保持；team12 命名贯穿 zip/PDF/manifest/README；zip 卫生、manifest 397/397 校验通过；报告覆盖两部分要求的设计思路、AI 过程、接口与时序、全量结果、波形与 DSE 结论。
- 相对 v3：G-1、G-6 已实质修复；G-4、G-7 部分修复；G-8、G-12 已处理；G-2 增加了包根 `README.txt` 说明布局（仍为受控偏差）；G-5 未修（仅缺显式定义）。
- 剩余缺口：**无 HIGH / MEDIUM**；4 项 LOW（R-1 指标/Pareto 定义、R-2 golden_result 工作区措辞、R-3 目录结构字面偏差、R-4 两处引用不精确）+ 若干 NOTE（R-5…R-11）。若时间允许，R-1/R-2/R-4 可只改报告文字后一次性重建 PDF+zip；R-3 需重排 zip 路径；不修也不影响验收与复现。
