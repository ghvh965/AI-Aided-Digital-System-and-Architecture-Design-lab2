# v3 内部笔记 / 辅助脚本一致性修复报告

工作区：`C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
时间：2026-12-16 21:45–21:50（CST）
范围：仅检查并修改 `report/notes/`（不改其他目录，不运行 git）。唯一新建文件为本报告 `results/verify/v3_notes_fix.md`。
基准：`results/lab2_1/dse_*/summary.json`（14 个配置）、`results/lab2_2/dse_*/summary.json` + `frame_cycles.txt`（9 个配置）、`results/lab2_1/dse_*/area.rpt`、`submission/Lab2_Report_team12.zip`（3,197,746 B，21:40:34，394 条目）、`report/Lab2_Report_team12.pdf`（1,569,913 B，21:40）。先读了 `results/verify/notes_consistency_audit.md`。

## 1. 已做修改（file: old → new 摘要）

### `report/notes/compliance_checklist.md`
- 头部：仅“扫描时刻 21:22–21:25” → 增加“终态更新 21:45（14+9 配置全部完成，team12 zip 21:40 重建，PDF 同步）”。
- R01：`report/Lab2_Report_team12.pdf` 1.54 MB/21:19 → 1,569,913 B/21:40（14+9 配置，sha256 与 zip 内 PDF 一致）。
- R02：`⚠️ teamXX.pdf 仍在` → `✅ teamXX.pdf / submission teamXX* 均已不存在`。
- R04：`⚠️ 报告写 10 个配置 / iter-mul32 尚未综合` → `✅ 最终 14 个配置，无尚未综合项`。
- R05：`⚠️ 8/9，P_OC2_TK2 行为“—”` → `✅ 9/9，P_OC2_TK2 690/690/690、690.0、25,149.5 µm²、7995 cells、0.005 ns MET`。
- R06：`⏳ 只有旧 teamXX 5+4 占位包` → `✅ team12 zip 含 PDF + 14 + 9 配置 + MANIFEST/manifest.json，pending=[]，无 PENDING.txt`。
- Z01：`⏳ 无 team12 压缩包` → `✅ submission/Lab2_Report_team12.zip`（3,197,746 B，394 条目）。
- Z02：`⚠️ 旧 zip 含 PENDING.txt` → `✅ 最终 zip 无 PENDING.txt/build 等`。
- Z03：`⏳ 旧 zip 无 PDF` → `✅ zip 顶层含 1,569,913 B PDF`。
- A03：`13 组，缺 configs/lab2_1/pipe-fwd，iter-mul*/nofwd 无 design_note` → `14 组（含 pipe-fwd）；design_note 已有 6 组（alusub/bid/combo/earlyld/nohaz/serial），iter-mul*/nofwd/fwd 仍无`。
- A05：`⚠️ 11/13，缺 iter-mul2/mul4/pipe-combo` → `✅ 14/14 完整`。
- A06：`⚠️ dse_pipe-fwd 缺 area/timing` → `✅ 14/14 均有 area.rpt/timing.rpt`。
- A07/G02：`11 个 summary` → `14 个 summary`。
- 统计：`✅15/⏳3/⚠️9（共27）` → `✅22/⏳0/⚠️3（共25；剩余 ⚠️ 为 A03 design_note、B06 贴边 slack、B07 辅助文件，均非硬要求）`（同时修正原行数与合计不符）。
- P0/P1/P2 与第 3 节勾选清单：13 组/10 配置/待补/旧包描述 → 终态完成描述（14 组、14/14 补齐、PDF/zip 21:40、全部 `[x]`、配置数 14+9）。

### `report/notes/repro_guide.md`
- 头部快照 20:55 → 初版 20:55 + 终态更新 21:45（14+9 完成，无待补）。
- §1 包名 `Lab2_Report_teamXX` → `Lab2_Report_team12`；1.1/1.2 状态列“部分/待补/仅 P_OC1/2/3/PENDING 占位” → 终态：lab2_1 14/14、lab2_2 9/9 各文件齐全，PDF 已有（`gates.rpt` 仅 P_OC1/2/3）。
- §3.1 11 个“待补”单元格填入最终面积/slack/MET：pipe-nohaz 150444.150/18.916；pipe-bid 150440.969/11.773；pipe-alusub 147743.906/19.194；serial 145943.806/17.571；iter-mul1/2/4/8/16/32 = 141910.848/19.352、142421.001/19.336、143467.196/19.356、144848.474/19.354、146476.044/19.361、149609.926/19.331。
- §3.1：新增 `pipe-combo` 行（2.824732；148249.758 / 12.356 ns / MET）。
- §3.2 6 个“待补”单元格填入：P_OC2_TK2 25149.483/0.005（7995）；P_OC3_TK2 30123.360/0.521（9827）；OVL 33151.360/0.023（11000）；TK3 39591.946/0.002（13788）；TK5 58228.074/0.000（21674）；TK9 95090.133/0.000（37150）。
- §4 第 8 条：“工作副本 pipeline.v 是 pipe-nofwd 变体 `7755ae25…`” → “已是基线 `03b0386f…`（与 results/提交包一致）”；保留 `golden_result/` 缺失与 `conv_accel.v 760e008e…`。
- §5 示例路径 `Lab2_Report_teamXX` → `Lab2_Report_team12`；变体哈希行加注“均为变体文件哈希，基线 pipe-fwd 为 `03b0386f…`”（`7755ae25` 确为 pipe-nofwd 变体哈希，实测确认）。
- §6 交付物清点：旧 teamXX zip/PENDING/缺 PDF/待补 dse → 终态 14 个 sim+dse、9 个 sim+dse、21:40 PDF/zips（无待补，列头改“待补/备注”）。

### `report/notes/lab21_dse_analysis.md`
- 头部 21:12/8 配置/5 待补 → 初版 21:12 + 终态 21:45（14 个配置，无待补）。
- §1.2：`本快照 8 个` → `最终 14 个`；`全部 13 个配置 sim` → `14 个`。
- §2.1：8 行表 → 最终 14 行总表（新增 iter-mul2/mul4/mul16/pipe-combo/iter-mul32/pipe-earlyld），全部数值取自终态 JSON；§2.2 待补清单 → “原待补 5 个均已补齐并并入 §2.1”。
- §3.1：4 点前沿（iter-mul1/mul8/pipe-alusub/pipe-bid）→ 7 点前沿（iter-mul1/mul2/mul4/mul8/mul16/pipe-alusub/pipe-combo）。
- §3.2：3 行边际表 → 6 行（重算 Δ面积/ΔCPI/斜率/每 0.01 CPI 面积）。
- §3.3：支配表补齐全部 15 对支配关系（新增 pipe-combo 支配 baseline/nohaz/bid/earlyld/iter-mul32/nofwd；iter-mul4 支配 serial；iter-mul16 支配 nofwd）。
- §3.4：4 点膝点表（极差 8530.121/4.761371，iter-mul8）→ 7 点膝点表（极差 6338.910/4.993093；最近理想点/离弦最远为 iter-mul4，最大转角 pipe-alusub；等权得分 pipe-combo +12.10 最高）。
- §4.1：删除“pipe-fwd 无 area.rpt / 推导基线 EX 17611.273 / 胶合 9585.054”及旧表 → 归档 `dse_pipe-fwd/area.rpt` 实际值（cache 102071.713、id 21652.499、wb 6.524，余 26760.584），说明 cache run-to-run 波动 101642.494–102072.756，并列出 8 个配置实测 `ex_stage_0` 面积表；serial 段保留 123290.444（84.48%）并修正基线对比为 22653.362 vs 26760.584。
- §4.2：标题“面积近似线性” → “分段线性”；2 行表 → 6 行（iter-mul1/2/4/8/16/32 面积、EX、cells、CPI、总周期、变慢用例数）；删除“待补仿真 CPI 待验证”表述，写入 B=1→8 ~419.66、B=8→16 ~203.45、B=16→32 ~195.87 µm²/bit 与 B=16 留前沿/B=32 被支配的结论。
- §4.3：pipe-nofwd 余项 25595.622/27196.327 → 25165.360（基于真实 cache 102072.756 + id 21652.499）。
- §4.4：pipe-bid 的“最低 CPI”描述改为被 pipe-combo 支配；pipe-earlyld 从“待补仅仿真”改为实测（150775.779 µm²/+0.19%、18.039 ns、CPI 2.966699、被 pipe-combo 支配）；新增 pipe-combo 条目；三变体对照表补 pipe-combo 行并将 earlyld 改为实测/被支配。
- §4.5：serial 被 iter-mul8 支配 → 同时被 iter-mul4 与 iter-mul8 支配（补面积/CPI 差）。
- §4.6：推荐表与结论整体重算（最低 CPI = pipe-combo 148249.758/2.824732/-10.61%；几何膝点 iter-mul4，最大转角 pipe-alusub；删除“待补结果可能改变前沿”）。
- §5.1–5.3：数据源 8 个 → 14 个并移除“无 area.rpt/待补状态”描述；脚本注释说明 PENDING 循环当前无输出；一致性说明改为“最终 14 个全部纳入”。

### `report/notes/lab22_dse_analysis.md`
- 头部：7/9、TK9/P_OC2_TK2 待补 → 9/9 全部完成、无待补（终态更新 21:45）。
- §1.1：`7 份 run_manifest` → `9 份`。
- §2 表：P_OC3_TK9 待补列 → 95090.133 / 37150 / 0.000 / MET / +569.73%；P_OC2_TK2 → 25149.483 / 7995 / 0.005 / MET / +77.13%；注补 TK9 0.000、P_OC2_TK2 0.005。
- §3 模型表：去掉 TK9/P_OC2_TK2 “综合待补”标注。
- §4：输出改为 9 个有效点/8 个前沿点，新增 `FRONT P_OC3_TK9`（150, 95090.133, AT 14.264e6）；前沿列表补 P_OC3_TK9；支配关系写为“P_OC2_TK2 被 P_OC3 支配，其余 8 点在前沿”；删除“待补点影响”段。
- §5(b)：补 TK5→TK9 面积/斜率（+36862.1/+63.3%、slack 0.000、每乘法器约 3072 µm²）。
- §5(d)：边际表新增 TK5→TK9 行（+36862.06/+63.31%/−60 拍/614.37 µm²/拍）；AT 表填 P_OC3_TK9 14.264/0.587/40.0%、P_OC2_TK2 17.353/0.715/58.7%；文字更新 AT 区间与 TK9 代价/风险，“待补的 P_OC3_TK9”改为实测。
- §5(e)：无 gates.rpt 的配置明确为 6 个（含 TK9、P_OC2_TK2）。
- §6：标题“待补项”→“完整性”；综合摘要 7 个 → 9 个列出全部；末尾待补段替换为“已补齐并纳入全部分析”（TK9/P_OC2_TK2 最终数值、预测已验证）。

### `report/notes/lab21_case_cpi_analysis.md`
- §4 对比表：新增 `pipe-combo | 2.824732 | −0.335401 | 四路组合…最终最低 CPI` 首行。
- §4 机制：`pipe-earlyld（−0.193，最优）` → `（−0.193，单点改进最优）`；新增 pipe-combo 条目（47 快/9 平/0 慢，总周期 −113575，最终最低 CPI，链接到 DSE note/报告）。
- §4 末条：“未发现/缺失配置：无（仅提 pipe-earlyld）” → “14 个独立配置全部纳入（另含 vcs 复核行），pipe-combo 21:17 后已纳入，无缺失”。
- §5 第 6 条：`未包含面积数据` → 指向最终 DSE/报告与 7 点前沿；说明 pipe-combo 为组合实测。
- 脚本 `cpi_analysis.py`：本次检查时 `representative_matrices` 已是 `00-mult-add_short.s`（21:40 已修，本次未改），运行不再 KeyError。

### `report/notes/git_inventory.md`
- 头部增加说明：主体为 20:58:55 历史快照，与终态提交包矛盾处已就地标注/更新；git 状态未复核。
- VCD 重复项/`report/Lab2_Report_teamXX.pdf`/旧 `submission/Lab2_Report_teamXX.zip` 条目标注“历史”（旧文件已不存在；最终为 team12 PDF/zip）。
- §4 第 4 条：“旧 submission/Lab2_Report_teamXX/PENDING.txt 仍在，须重新打包” → 终态更新：旧 teamXX 已移除；`submission/Lab2_Report_team12.zip`（3,197,746 B，394 条目）+ `Lab2_Report_team12/` 含 PDF、14+9 配置、`pending=[]`、无 PENDING.txt。

### 未修改的笔记 / 脚本
- `lab22_cycle_model.md`：无待补/过时声明，重跑脚本 `ALL LOGGED FRAMES MATCH MODEL: True`。
- `isa_table.md`：无待补/过时声明；抽查数值与基线 56/56/CPI 3.1601 与最终 summary 一致。
- `cycle_model.py`：未改，运行正常。
- `cpi_analysis.py`：未改（已含 `00-mult-add_short.s` 修正），运行正常。
- `paper_scout_arch.md`：不在任务清单内，只读检查未发现与最终结果矛盾的待补/计数声明，未修改。

## 2. 仍属历史/已知限制（非阻塞）

1. `git_inventory.md` 主体计数（584 tracked、untracked 列表、文件大小、git log/status）仍是 20:58:55 快照；已在头部与相关条目明确标注历史，且本次禁止运行 git，故未更新 git 状态/计数。
2. `compliance_checklist.md` 的 A03（iter-mul*/pipe-nofwd/pipe-fwd 无 `design_note.md`）、B06（TK5/TK9 0 ps 等贴边 slack）、B07（lab2_2 6 组缺 `gates.rpt`，9 组缺 `genus.log`/`mapped.*`）仍是真实存在的可选缺口，保留 ⚠️。
3. `lab22_dse_analysis.md` §5(e) 仍注明 TK/OVL 6 组无 `gates.rpt`，无法拆分触发器/组合面积（事实状态，非过时声明）。
4. `lab21_dse_analysis.md` §4.1：基线 `dse_pipe-fwd/area.rpt` 无单独 `ex_stage_0` 行，无法从归档报告精确拆出基线 EX 面积；已改为如实说明并给出各配置实测 EX 面积。
5. `repro_guide.md` §5 变体哈希行仍含 `7755ae25…`：该值是 `pipe-nofwd` 变体 `pipeline.v` 的真实 sha256（实测 `7755ae2562d0...`），非基线；已加注“变体文件哈希，基线为 03b0386f…”。
6. `repro_guide.md` 的 `/tmp/pkg_sha256.txt` 为 XLab 节点示例命令路径，不是本地错误路径。

## 3. 绝对/临时路径检查

- 工作区路径 `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`（compliance_checklist/git_inventory/lab22_dse_analysis/lab22_cycle_model）：正确。
- `C:\Users\DELL\Downloads\lab2\lab2\lab2_1\test_progs`（lab21_case_cpi_analysis.md、cpi_analysis.py 默认 `--progs`）：实测目录存在，可用；无其他明显错误临时路径。
- 未发现指向不存在临时目录/旧机器路径的误导性绝对路径。

## 4. 验证命令与结果

| 命令（工作区根） | 退出码 | 结果摘要 |
|---|---:|---|
| `python report/notes/cycle_model.py` | 0 | 末尾输出 `ALL LOGGED FRAMES MATCH MODEL: True`（9 配置全部帧匹配） |
| `python report/notes/cpi_analysis.py` | 0 | `cases=56 all_pass=True mean_cpi(json)=3.160133088 recomputed=3.160133088 diff=0.00e+00`；`cpi==cycles/instructions violations: []`；Config overview 含 pipe-combo 2.824732 等 15 行（14 配置 + vcs）；无 KeyError |
| 只读 Python 复算 lab2_1 frontier/派生表 | 0 | 7 点前沿、支配关系、边际表、膝点表与更新后的 `lab21_dse_analysis.md` 一致 |
| 只读 Python 复算 lab2_2 frontier/AT/边际 | 0 | 9/9 有效，8 点前沿，P_OC2_TK2 被 P_OC3 支配；表值与更新后的 `lab22_dse_analysis.md` 一致 |
| `sha256sum lab2/lab2_1/verilog/pipeline.v results/lab2_1/rtl_pipe-fwd/pipeline.v` | 0 | 均为 `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c`；`pipe-nofwd` 变体为 `7755ae2562d0...` |
| zip/PDF/清单核对（Python zipfile/ls） | 0 | `submission/Lab2_Report_team12.zip` 394 条目、无 PENDING、含 PDF；PDF 与 workspace 同名文件 sha256 一致；`manifest.json` `pending=[]`；workspace/submission 旧 `teamXX*` 不存在 |
| 关键词扫描 `report/notes/*.md/*.py` | 0 | “待补/尚未/pending/7755ae25/teamXX/7 个/8/9/13/11”等仅剩终态说明、历史标注、或 RTL/进程语义（如“MULQ 尚未完成”“pending output”）中的合法用词；无遗留过时事实声明 |

结论：`report/notes/` 中 5 个主要快照笔记（compliance_checklist、repro_guide、lab21_dse_analysis、lab22_dse_analysis、lab21_case_cpi_analysis）与 git_inventory 的提交包条目已对齐最终 14+9 配置与 21:40 team12 交付物；两个脚本均可直接运行且通过验证。
