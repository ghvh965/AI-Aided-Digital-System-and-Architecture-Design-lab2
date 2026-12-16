# Lab 2 提交合规检查清单（team12）

> 扫描时刻：2026-12-16 21:22–21:25（本地工作区 `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`）。队号 12，报告/压缩包应为 `Lab2_Report_team12.pdf` / `.zip`。
> 状态：✅ 已满足；⏳ 未完成/阻塞；⚠️ 有瑕疵或需同步（不阻塞但建议处理）。

## 1. 检查表

| ID | 要求（来源） | 状态 | 实际路径 / 备注 |
|---|---|---|---|
| R01 | 报告命名 `Lab2_Report_team12.pdf`（总 README 报告与提交） | ✅ | `report/Lab2_Report_team12.pdf`（1.54 MB，21:19，与 `lab2_report.html` 同刻生成） |
| R02 | 旧队名文件不得混入提交（总 README） | ⚠️ | `report/Lab2_Report_teamXX.pdf`（21:05，旧版）仍在；打包前删除或移出 `report/` |
| R03 | 报告含两部分设计思路、AI 生成/修改过程、接口时序、全量测试结果、波形、DSE 结论（总 README） | ✅ | `report/lab2_report.html` 4 章齐全：第 2 章 lab2_1、第 3 章 lab2_2、4.1 提交包说明、4.2 复现命令；`report/assets/` 6 图（2 张 Pareto + 1 张 CPI + 3 张波形） |
| R04 | 报告 lab2_1 DSE 数据与当前结果一致（lab2_1 README 面积与 CPI） | ⚠️ | 报告写“共完成 10 个配置的综合”，并把 iter-mul32(3.254401) 列为“尚未综合”；但 `results/lab2_1/dse_iter-mul32/summary.json` 已完整（eligible，149609.926 µm²，19.331 ns，MET，21:21 生成）→ 需重生成报告 |
| R05 | 报告列出 lab2_2 各配置 C09 f1、C10 f1/f2、平均周期、面积、时序（lab2_2 README §4） | ⚠️ | 8/9 配置齐全（如 P_OC1: 1710/1710/1710、14,198.3 µm²、2.467 ns MET；P_OC3_TK9: 150、95,090.1 µm²、0.000 MET）；**P_OC2_TK2 行面积/单元/裕量/时序仍为“—”**，而 `results/lab2_2/dse_P_OC2_TK2/summary.json` 已有（25149.483 µm²，7995 单元，0.005 ns，MET）。周期 690/690/690、均值 690.0 已列 |
| R06 | 报告 4.1 描述的提交包与实际交付一致（总 README） | ⏳ | 报告称包为 `Lab2_Report_team12.zip`；实际 `submission/` 只有旧 `Lab2_Report_teamXX`（无 PDF、`PENDING.txt` 占位、仅 5+4 个配置）→ 打包后需与 4.1/4.2 描述对齐 |
| Z01 | 压缩包命名 `Lab2_Report_team12.zip`（总 README） | ⏳ | `submission/Lab2_Report_teamXX.zip`（432 KB，20:50，旧）；无 team12 压缩包 |
| Z02 | 只提交需要的日志/结果，不打包 build/、PDK、编译目录、临时文件（总 README） | ⚠️ | 旧 zip 无 build/PDK，但含 `PENDING.txt` 占位与 `EVIDENCE_OPTIONAL/`（difftest rtl_snap、3 个 VCD）；重建时去掉 PENDING 占位，EVIDENCE_OPTIONAL 可保留但需在报告中说明 |
| Z03 | zip 内含 PDF 报告（总 README“PDF 报告和源码、结果文件压缩包”） | ⏳ | 旧 zip 无 PDF，仅 `PENDING.txt`（写“report PDF not found”） |
| A01 | lab2_1 提交六个模块 `if/id/ex/mem/wb_stage.v`+`pipeline.v`（lab2_1 README 提交段） | ✅ | `lab2/lab2_1/verilog/` 9 文件与 `results/lab2_1/rtl_pipe-fwd/` 逐文件 MD5 一致（6 个学生模块 + 3 个给定支持模块） |
| A02 | `lab2_1/dse/rtl.f` 更新且不含 testbench（lab2_1 README / DSE_AREA §1） | ✅ | 列 9 个 `verilog/*.v`（pipeline/regfile/icache/if/id/ex/mem/wb/cachemem），无 testbench；无额外辅助 RTL |
| A03 | 每组配置源码或可复现参数（lab2_1 README 提交段） | ⚠️ | `configs/lab2_1/` 共 13 组（iter-mul1/2/4/8/16/32、pipe-alusub/bid/combo/earlyld/nofwd/nohaz、serial）；缺 `configs/lab2_1/pipe-fwd`（基线源码在 `lab2/lab2_1/verilog` 与 `results/lab2_1/rtl_pipe-fwd`，可用）；iter-mul* 与 pipe-nofwd 无 `design_note.md`；pipe-nofwd 仅含改动的 `pipeline.v`（依赖基线补齐） |
| A04 | 每组配置保留完整仿真 `summary.json`（lab2_1 README 提交段） | ✅ | `results/lab2_1/sim_*/summary.json` 全部 `full_suite=True`、`test_count=56`、`all_passed=True`、`eligible_for_comparison=True`（15 个 sim_*，含 `sim_pipe-fwd_vcs` 交叉验证与 `README.txt`）；仅存 summary.json+cases.csv，无原始逐例日志（lab2_1 要求为 summary.json，总 README 提“全量日志”，可选补） |
| A05 | 每组配置保留综合 `summary.json`/`summary.csv` 和 `run_manifest.json`（lab2_1 README 提交段） | ⚠️ | 11/13 完整：iter-mul1/8/16/32、pipe-alusub/bid/earlyld/fwd/nofwd/nohaz、serial。缺：`dse_iter-mul2` 目录不存在（仅 `sim_iter-mul2`，mean CPI 5.425227）；`dse_iter-mul4` 仅 `run_manifest.json`（无 summary，sim 4.228927）；`dse_pipe-combo` 仅 `run_manifest.json`（无 summary，sim 2.824732） |
| A06 | 综合运行目录含 `area.rpt`/`timing.rpt`（DSE_AREA §3） | ⚠️ | `results/lab2_1/dse_pipe-fwd/` 仅有 summary.json/csv + run_manifest，缺 `area.rpt`/`timing.rpt`（非提交硬要求，属次要） |
| A07 | eligible/时序/指纹一致性（DSE_AREA §2–§3） | ✅ | 11 个有效 summary 均 `status=ok`、`eligible=true`、`timing_met=true`、`functional_test=passed_56_of_56`；`comparison_fingerprint=93bc617972ec…`、`validation_fingerprint=bedbd8b4b856…` 全部一致 |
| B01 | `src/conv_accel.v` 提交件（lab2_2 README §4；P_OC=1） | ✅ | `lab2/lab2_2/src/conv_accel.v`（7841 B，MD5 与 `configs/lab2_2/P_OC1/conv_accel.v` 相同）；8 个功能参数默认 5/6/2/3/3/3/1/1，另有 `P_OC=1`、`P_K` |
| B02 | `run/conv.f` 与 `dse/rtl.f` 更新（lab2_2 README §2/§4） | ✅ | `run/conv.f`: `src/conv_accel.v` + `src/conv_accel_tb.sv`；`dse/rtl.f`: 仅 `src/conv_accel.v`（无 testbench）；单文件实现，无辅助 RTL |
| B03 | 9 组配置源码/可复现参数（lab2_2 README §4） | ✅ | `configs/lab2_2/<cfg>/conv_accel.v`：P_OC1、P_OC2、P_OC2_TK2(2,2)、P_OC3、P_OC3_TK2(3,2)、P_OC3_TK2_OVL(3,2+双缓冲)、P_OC3_TK3(3,3)、P_OC3_TK5(3,5)、P_OC3_TK9(3,9)，参数以 RTL 默认值固化 |
| B04 | 每组配置全量 `sim.log` 10/10（lab2_2 README §4） | ✅ | `results/lab2_2/sim_*/sim.log` 9/9 均 `ALL TEST CASES PASSED (10/10)`、`[PASS]=10`、`[FAIL]=0`；另有 `vcs_check/sim.log` 10/10 |
| B05 | 每组配置综合 summary.json/csv、run_manifest.json、frame_cycles（lab2_2 README §4 / DSE_AREA §4–§5） | ✅ | 9/9 `dse_P_*/` 含 summary.json/csv、run_manifest.json、area.rpt、timing.rpt、frame_cycles.txt；`status=ok`、`timing_met=true`、10 ns；frame_cycles 与 sim.log `[FRAME]` 三帧一致（1710/1170/690/630/390/303/270/210/150），平均值按 3 帧算术平均计算无误 |
| B06 | 10 ns 时序目标稳健性（DSE_AREA §3） | ⚠️ | 全部 MET 但多组贴边：P_OC3_TK5 与 P_OC3_TK9 裕量 0.000 ns、P_OC3_TK3 0.002、P_OC2_TK2 0.005、P_OC3_TK2_OVL 0.023（跨工具/版本复现可能翻转为 VIOLATED） |
| B07 | DSE 运行目录辅助文件（DSE_AREA §4） | ⚠️ | `gates.rpt` 仅 P_OC1/P_OC2/P_OC3 有，其余 6 组缺；9 组均缺 `genus.log`/`mapped.v`/`mapped.sdc`（均非提交硬要求） |
| G01 | 未修改给定支持模块、公开测试、golden、DSE 脚本（总 README / lab2_1 README） | ✅ | 与 `Downloads/lab2/lab2` 原包逐文件 MD5 比对：本地 `lab2/` 仅 7 个学生文件不同（6 个 verilog + `conv_accel.v`），无新增文件；本地未拷入 `lab2_1/golden_result/`（280 文件，仅 XLab 节点，报告称节点哈希一致） |
| G02 | 功能测试与综合对应同一配置（lab2 README / 两部分 README） | ✅ | 11 个 lab2_1 有效 dse summary 的 `mean_cpi` 与对应 `sim_*` 逐位相等；lab2_2 各 dse/frame_cycles 与同配置 sim.log 帧周期逐一吻合 |

**统计：✅ 15 项，⏳ 3 项，⚠️ 9 项（共 27 项）。**

## 2. 待办 / 缺口（按优先级）

**P0 — 阻塞提交，必须完成**
1. **重新打包 team12 压缩包**：以 `Lab2_Report_team12.zip` 重新运行打包脚本（`report/package_submission.py` 或等价流程），包内须含 `Lab2_Report_team12.pdf`、lab2_1 全部 13 组配置（基线 pipe-fwd 取自 `lab2/lab2_1/verilog`/`results/lab2_1/rtl_pipe-fwd`）、lab2_2 全部 9 组配置；**删除 `PENDING.txt` 占位**；确认旧 `submission/Lab2_Report_teamXX(.zip)` 不再作为提交物。
2. **处理 3 组未完成的 lab2_1 综合**：`dse_iter-mul2` 目录缺失；`dse_iter-mul4`、`dse_pipe-combo` 仅有 `run_manifest.json`（扫描时 21:22–21:23 其 manifest 仍在被写，可能后台综合仍在进行，需确认是否已结束）。二选一：补齐 summary.json/csv 后再打包；或明确标注“仅仿真、未综合”且**不要把只有 run_manifest 的半成品目录打进包**。
3. **重生成报告吸收新数据**：lab2_1 表补 iter-mul32 行并修正“共完成 10 个配置/尚未综合列表”；lab2_2 表补 P_OC2_TK2 的面积 25,149.5 µm²、7995 单元、0.005 ns、MET 列（周期 690/690/690 已列）。Pareto 结论不变（iter-mul32 被 pipe-alusub 支配；P_OC2_TK2 被 P_OC3 支配）。

**P1 — 提交前清理与同步**
4. 删除/移出旧文件：`report/Lab2_Report_teamXX.pdf`、`submission/Lab2_Report_teamXX/` 与旧 `Lab2_Report_teamXX.zip`。
5. 重生成报告后重新导出 PDF，并核对 `report/Lab2_Report_team12.pdf` 为最新版（当前 PDF 21:19 早于 iter-mul32、P_OC2_TK2 综合完成时刻）；同步核对报告 4.1 对包内容的描述（配置数、PENDING 措辞）。
6. 打包脚本运行后抽查 zip：无 build/、dse_lib、genus 中间产物、`.git` 等临时目录；文件数与 `MANIFEST.txt` 一致。

**P2 — 可选完善**
7. 补 `results/lab2_1/dse_pipe-fwd/area.rpt`、`timing.rpt`，以及 lab2_2 其余 6 组 `gates.rpt`（及必要的 `genus.log`/`mapped.*`），便于助教复核；若助教要求 lab2_1 “全量日志”，补 `sim_*` 的原始仿真日志。
8. 为 iter-mul* 与 pipe-nofwd 补简短 `design_note.md`（或确认参数可仅凭 RTL 默认值复现）；确认 pipe-nofwd 打包时按基线补齐其余 8 个文件。

## 3. 最终打包勾选清单

- [ ] 报告 PDF 为最新版且命名 `report/Lab2_Report_team12.pdf`（包含 iter-mul32、P_OC2_TK2 的完整面积/时序）
- [ ] `report/Lab2_Report_teamXX.pdf` 已移除
- [ ] 生成 `submission/Lab2_Report_team12.zip`（旧 teamXX zip 与 staging 已清理）
- [ ] zip 顶层含 `Lab2_Report_team12.pdf`，无 `PENDING.txt` 占位
- [ ] zip 内 `lab2_1/rtl/` 六个模块与 `dse_rtl.f` 同 `lab2/lab2_1/verilog`+`dse/rtl.f`
- [ ] zip 内 `lab2_1/configs/` 覆盖全部 13 组（含 pipe-fwd 基线 9 文件），每组含 rtl + sim summary + 综合 summary.json/csv + run_manifest
- [ ] 未完成综合的配置要么补齐 summary，要么不打入半成品目录（dse_iter-mul2 / iter-mul4 / pipe-combo 已明确处理）
- [ ] zip 内 `lab2_2/rtl/conv_accel.v` 与 `lab2/lab2_2/src/conv_accel.v`（P_OC=1）一致，含 `run/conv.f`、`dse/rtl.f`
- [ ] zip 内 `lab2_2/configs/` 覆盖全部 9 组，每组含 conv_accel.v、sim.log（10/10）、summary.json/csv、run_manifest.json、frame_cycles.txt
- [ ] zip 内无 build/、PDK、仿真器编译目录、.git、临时文件；`EVIDENCE_OPTIONAL` 已确认取舍
- [ ] `MANIFEST.txt`/`manifest.json` 哈希与 zip 实际文件一致，无 PENDING 条目
- [ ] 报告 4.1/4.2 中的包结构与复现命令与实际提交包一致
- [ ] 最终 zip 解压到临时目录做一次冒烟核对（文件清单、PDF 可打开、配置数 13 + 9）后上传教学网
