# Lab 2 提交合规检查清单（team12）

> 扫描时刻：2026-12-16 21:22–21:25（本地工作区 `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`）；**终态更新：2026-12-16 21:45**（14 个 lab2_1 + 9 个 lab2_2 配置全部综合完成；`submission/Lab2_Report_team12.zip` 已于 终版 重建，报告 PDF 同步更新）。队号 12，报告/压缩包应为 `Lab2_Report_team12.pdf` / `.zip`。
> 状态：✅ 已满足；⏳ 未完成/阻塞；⚠️ 有瑕疵或需同步（不阻塞但建议处理）。

## 1. 检查表

| ID | 要求（来源） | 状态 | 实际路径 / 备注 |
|---|---|---|---|
| R01 | 报告命名 `Lab2_Report_team12.pdf`（总 README 报告与提交） | ✅ | `report/Lab2_Report_team12.pdf`（1,952,756 B，终版，与 `lab2_report.html` 同刻生成；覆盖 14 个 lab2_1 + 9 个 lab2_2 配置，与 zip 内副本 sha256 一致） |
| R02 | 旧队名文件不得混入提交（总 README） | ✅ | `report/Lab2_Report_teamXX.pdf`、`submission/Lab2_Report_teamXX*` 均已不存在 |
| R03 | 报告含两部分设计思路、AI 生成/修改过程、接口时序、全量测试结果、波形、DSE 结论（总 README） | ✅ | `report/lab2_report.html` 4 章齐全：第 2 章 lab2_1、第 3 章 lab2_2、4.1 提交包说明、4.2 复现命令；`report/assets/` 6 图（2 张 Pareto + 1 张 CPI + 3 张波形） |
| R04 | 报告 lab2_1 DSE 数据与当前结果一致（lab2_1 README 面积与 CPI） | ✅ | 报告为最终 14 个配置（含 iter-mul2/4/16/32、pipe-combo、pipe-earlyld；无“尚未综合”项），与 `results/lab2_1/dse_*/summary.json` 一致 |
| R05 | 报告列出 lab2_2 各配置 C09 f1、C10 f1/f2、平均周期、面积、时序（lab2_2 README §4） | ✅ | 9/9 配置齐全（如 P_OC1: 1710/1710/1710、14,198.3 µm²、2.467 ns MET；P_OC2_TK2: 690/690/690、均值 690.0、25,149.5 µm²、7995 单元、0.005 ns MET；P_OC3_TK9: 150、95,090.1 µm²、0.000 MET） |
| R06 | 报告 4.1 描述的提交包与实际交付一致（总 README） | ✅ | `submission/Lab2_Report_team12.zip`（4,132,673 B，终版，399 条目）与解包目录含 PDF、lab2_1 14 个配置、lab2_2 9 个配置、`MANIFEST.txt`、`manifest.json`（`pending=[]`），无 `PENDING.txt`，与报告 4.1/4.2 一致 |
| Z01 | 压缩包命名 `Lab2_Report_team12.zip`（总 README） | ✅ | `submission/Lab2_Report_team12.zip`（4,132,673 B，终版）；旧 teamXX 压缩包已移除 |
| Z02 | 只提交需要的日志/结果，不打包 build/、PDK、编译目录、临时文件（总 README） | ✅ | 最终 zip 无 build/PDK/编译目录/临时文件，无 `PENDING.txt`；`EVIDENCE_OPTIONAL/` 保留（difftest rtl_snap、4 个 VCD、cleanroom_repro、vcs_check、report_assets） |
| Z03 | zip 内含 PDF 报告（总 README“PDF 报告和源码、结果文件压缩包”） | ✅ | zip 顶层含 `Lab2_Report_team12/Lab2_Report_team12.pdf`（1,952,756 B，与 `report/` 同名 PDF sha256 一致） |
| A01 | lab2_1 提交六个模块 `if/id/ex/mem/wb_stage.v`+`pipeline.v`（lab2_1 README 提交段） | ✅ | `lab2/lab2_1/verilog/` 9 文件与 `results/lab2_1/rtl_pipe-fwd/` 逐文件 MD5 一致（6 个学生模块 + 3 个给定支持模块） |
| A02 | `lab2_1/dse/rtl.f` 更新且不含 testbench（lab2_1 README / DSE_AREA §1） | ✅ | 列 9 个 `verilog/*.v`（pipeline/regfile/icache/if/id/ex/mem/wb/cachemem），无 testbench；无额外辅助 RTL |
| A03 | 每组配置源码或可复现参数（lab2_1 README 提交段） | ⚠️ | `configs/lab2_1/` 共 14 组（含 `pipe-fwd` 基线，以及 iter-mul1/2/4/8/16/32、pipe-alusub/bid/combo/earlyld/nofwd/nohaz、serial）；`configs/lab2_1/pipe-fwd` 已存在；iter-mul*、pipe-nofwd、pipe-fwd 无 `design_note.md`（其余 6 组有）；pipe-nofwd 仅含改动的 `pipeline.v`（依赖基线补齐） |
| A04 | 每组配置保留完整仿真 `summary.json`（lab2_1 README 提交段） | ✅ | `results/lab2_1/sim_*/summary.json` 全部 `full_suite=True`、`test_count=56`、`all_passed=True`、`eligible_for_comparison=True`（15 个 sim_*，含 `sim_pipe-fwd_vcs` 交叉验证与 `README.txt`）；仅存 summary.json+cases.csv，无原始逐例日志（lab2_1 要求为 summary.json，总 README 提“全量日志”，可选补） |
| A05 | 每组配置保留综合 `summary.json`/`summary.csv` 和 `run_manifest.json`（lab2_1 README 提交段） | ✅ | 14/14 完整（全部 `dse_*` 含 summary.json/csv、run_manifest.json、area.rpt、timing.rpt）：iter-mul1/2/4/8/16/32、pipe-alusub/bid/combo/earlyld/fwd/nofwd/nohaz、serial |
| A06 | 综合运行目录含 `area.rpt`/`timing.rpt`（DSE_AREA §3） | ✅ | 全部 14 个 `results/lab2_1/dse_*/` 均含 `area.rpt` 与 `timing.rpt`（`dse_pipe-fwd/` 亦已归档 area/timing/gates） |
| A07 | eligible/时序/指纹一致性（DSE_AREA §2–§3） | ✅ | 14 个有效 summary 均 `status=ok`、`eligible=true`、`timing_met=true`、`functional_test=passed_56_of_56`；`comparison_fingerprint=93bc617972ec…`、`validation_fingerprint=bedbd8b4b856…` 全部一致 |
| B01 | `src/conv_accel.v` 提交件（lab2_2 README §4；P_OC=1） | ✅ | `lab2/lab2_2/src/conv_accel.v`（7841 B，MD5 与 `configs/lab2_2/P_OC1/conv_accel.v` 相同）；8 个功能参数默认 5/6/2/3/3/3/1/1，另有 `P_OC=1`、`P_K` |
| B02 | `run/conv.f` 与 `dse/rtl.f` 更新（lab2_2 README §2/§4） | ✅ | `run/conv.f`: `src/conv_accel.v` + `src/conv_accel_tb.sv`；`dse/rtl.f`: 仅 `src/conv_accel.v`（无 testbench）；单文件实现，无辅助 RTL |
| B03 | 9 组配置源码/可复现参数（lab2_2 README §4） | ✅ | `configs/lab2_2/<cfg>/conv_accel.v`：P_OC1、P_OC2、P_OC2_TK2(2,2)、P_OC3、P_OC3_TK2(3,2)、P_OC3_TK2_OVL(3,2+双缓冲)、P_OC3_TK3(3,3)、P_OC3_TK5(3,5)、P_OC3_TK9(3,9)，参数以 RTL 默认值固化 |
| B04 | 每组配置全量 `sim.log` 10/10（lab2_2 README §4） | ✅ | `results/lab2_2/sim_*/sim.log` 9/9 均 `ALL TEST CASES PASSED (10/10)`、`[PASS]=10`、`[FAIL]=0`；另有 `vcs_check/sim.log` 10/10 |
| B05 | 每组配置综合 summary.json/csv、run_manifest.json、frame_cycles（lab2_2 README §4 / DSE_AREA §4–§5） | ✅ | 9/9 `dse_P_*/` 含 summary.json/csv、run_manifest.json、area.rpt、timing.rpt、frame_cycles.txt；`status=ok`、`timing_met=true`、10 ns；frame_cycles 与 sim.log `[FRAME]` 三帧一致（1710/1170/690/630/390/303/270/210/150），平均值按 3 帧算术平均计算无误 |
| B06 | 10 ns 时序目标稳健性（DSE_AREA §3） | ⚠️ | 全部 MET 但多组贴边：P_OC3_TK5 与 P_OC3_TK9 裕量 0.000 ns、P_OC3_TK3 0.002、P_OC2_TK2 0.005、P_OC3_TK2_OVL 0.023（跨工具/版本复现可能翻转为 VIOLATED） |
| B07 | DSE 运行目录辅助文件（DSE_AREA §4） | ⚠️ | `gates.rpt` 仅 P_OC1/P_OC2/P_OC3 有，其余 6 组缺；9 组均缺 `genus.log`/`mapped.v`/`mapped.sdc`（均非提交硬要求） |
| G01 | 未修改给定支持模块、公开测试、golden、DSE 脚本（总 README / lab2_1 README） | ✅ | 与 `Downloads/lab2/lab2` 原包逐文件 MD5 比对：本地 `lab2/` 仅 7 个学生文件不同（6 个 verilog + `conv_accel.v`），无新增文件；本地未拷入 `lab2_1/golden_result/`（280 文件，仅 XLab 节点，报告称节点哈希一致） |
| G02 | 功能测试与综合对应同一配置（lab2 README / 两部分 README） | ✅ | 14 个 lab2_1 有效 dse summary 的 `mean_cpi` 与对应 `sim_*` 逐位相等；lab2_2 各 dse/frame_cycles 与同配置 sim.log 帧周期逐一吻合 |

**统计（终态）：✅ 22 项，⏳ 0 项，⚠️ 3 项（共 25 项；剩余 ⚠️ 为 A03 的 design_note 缺失、B06 贴边 slack、B07 辅助文件缺失，均非提交硬要求）。**

## 2. 待办 / 缺口（按优先级）

**P0 — 阻塞提交，必须完成（终版 终态核对：均已解决）**
1. **重新打包 team12 压缩包**：已完成。`submission/Lab2_Report_team12.zip`（4,132,673 B，终版，399 条目）含 `Lab2_Report_team12.pdf`、lab2_1 全部 14 组配置（含 pipe-fwd 基线）、lab2_2 全部 9 组配置；无 `PENDING.txt`；旧 `submission/Lab2_Report_teamXX*` 已移除。
2. **处理 3 组未完成的 lab2_1 综合**：已解决。`dse_iter-mul2`、`dse_iter-mul4`、`dse_pipe-combo` 均已生成完整 `summary.json`/`summary.csv`/`run_manifest.json`/`area.rpt`/`timing.rpt`（14/14）。
3. **重生成报告吸收新数据**：已完成。报告 PDF（终版，1,952,756 B）含最终 14 个 lab2_1 配置与 9 个 lab2_2 配置；P_OC2_TK2 行已补全（25,149.5 µm²、7995 单元、0.005 ns、MET）。最终 Pareto：lab2_1 7 点前沿含 pipe-combo（最低 CPI 2.824732）；lab2_2 8 点前沿含 P_OC3_TK9，P_OC2_TK2 被 P_OC3 支配。

**P1 — 提交前清理与同步（均已完成）**
4. 旧文件已删除/移出：`report/Lab2_Report_teamXX.pdf`、`submission/Lab2_Report_teamXX/` 与旧 `Lab2_Report_teamXX.zip` 均已不存在。
5. 报告已重生成并导出 PDF（终版，1,952,756 B），`report/Lab2_Report_team12.pdf` 与 zip 内 PDF sha256 一致；报告 4.1 包描述（14 + 9 配置、无 PENDING）已同步。
6. zip 抽查通过：无 build/、dse_lib、genus 中间产物、`.git` 等临时目录；`manifest.json` 中 `pending=[]`，条目数与 `MANIFEST.txt` 一致。

**P2 — 可选完善**
7. `results/lab2_1/dse_pipe-fwd/area.rpt`、`timing.rpt` 已补齐；剩余可选：lab2_2 其余 6 组 `gates.rpt`（及必要的 `genus.log`/`mapped.*`），便于助教复核；若助教要求 lab2_1 “全量日志”，补 `sim_*` 的原始仿真日志。
8. `design_note.md` 已有 6 组（pipe-alusub/bid/combo/earlyld/nohaz/serial）；iter-mul*、pipe-nofwd、pipe-fwd 仍无 `design_note.md`（参数已固化在 RTL 默认值，可复现）。

## 3. 最终打包勾选清单（终版 终态：全部完成）

- [x] 报告 PDF 为最新版且命名 `report/Lab2_Report_team12.pdf`（包含全部 14 个 lab2_1 与 9 个 lab2_2 配置的完整面积/时序）
- [x] `report/Lab2_Report_teamXX.pdf` 已移除
- [x] 生成 `submission/Lab2_Report_team12.zip`（旧 teamXX zip 与 staging 已清理）
- [x] zip 顶层含 `Lab2_Report_team12.pdf`，无 `PENDING.txt` 占位
- [x] zip 内 `lab2_1/rtl/` 六个模块与 `dse_rtl.f` 同 `lab2/lab2_1/verilog`+`dse/rtl.f`
- [x] zip 内 `lab2_1/configs/` 覆盖全部 14 组（含 pipe-fwd 基线 9 文件），每组含 rtl + sim summary + 综合 summary.json/csv + run_manifest + area.rpt/timing.rpt
- [x] 未完成综合的配置已全部补齐（14/14 完整，无半成品目录）
- [x] zip 内 `lab2_2/rtl/conv_accel.v` 与 `lab2/lab2_2/src/conv_accel.v`（P_OC=1）一致，含 `run/conv.f`、`dse/rtl.f`
- [x] zip 内 `lab2_2/configs/` 覆盖全部 9 组，每组含 conv_accel.v、sim.log（10/10）、summary.json/csv、run_manifest.json、frame_cycles.txt
- [x] zip 内无 build/、PDK、仿真器编译目录、.git、临时文件；`EVIDENCE_OPTIONAL` 已确认取舍
- [x] `MANIFEST.txt`/`manifest.json` 哈希与 zip 实际文件一致，无 PENDING 条目
- [x] 报告 4.1/4.2 中的包结构与复现命令与实际提交包一致
- [x] 最终 zip 解压到临时目录做一次冒烟核对（文件清单、PDF 可打开、配置数 14 + 9）后上传教学网
