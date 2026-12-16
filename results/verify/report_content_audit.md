# Lab 2 报告内容审计（HTML + PDF）

- 审计时刻：2026-12-16（本地工作区 `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`）
- 审计对象：
  - `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab\report\lab2_report.html`（34,663 B，生成器 `report/build_report.py`）
  - `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab\report\Lab2_Report_team12.pdf`（1,559,561 B = 1.49 MiB，12 页）
  - `C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab\report\assets\*.png`（6 张图，全部被引用且实际用于 PDF）
  - 对照：`submission\Lab2_Report_team12.zip`、`results\lab2_1\*`、`results\lab2_2\*`、`report\notes\*.md`、原始需求 `C:\Users\DELL\Downloads\lab2\lab2\{README.md, lab2_1\README.md, lab2_1\DSE_AREA.md, lab2_2\README.md, lab2_2\DSE_AREA.md}`
- 方法（只读；未运行 git；未修改任何输入文件；仅写出本文件）：
  - `python -m pip install pypdf --quiet` 成功（pypdf 7.4.0），逐页抽取 PDF 文本、统计每页图像数、检查字体嵌入；
  - Python 解析 HTML 表格/图/占位符；重算 `results\lab2_1\{dse,sim}_*\summary.json`、`results\lab2_2\dse_*\summary.json`、`results\lab2_2\sim_*\sim.log` 的 `[FRAME]` 行、`frame_cycles.txt` 与报告中每个数值；
  - 逐张查看 6 张 PNG 核对图注；解包读取 zip 的 `MANIFEST.txt` / `manifest.json` 核对 §4.1 描述。

## 结论（Verdict）

**PASS WITH FIXES（有条件通过）：0 BLOCKER / 1 MAJOR / 8 MINOR / 7 NOTE。**

覆盖矩阵要求的全部必需要素在 HTML 与 PDF 中均存在且可抽取；全部可核对的数字（14+9 个 DSE 配置、56/56 与 10/10、mean CPI、三帧周期、Pareto 前沿、周期模型、审计/差分测试结论）与本地 `results\` 产物一致，**唯一例外是 §3.5 结论段中的 `TK2:+1.68 ns`（应为 `+0.521 ns`，MAJOR，F-01）**。其余为图号重复/图位置、单元格缺描述、标点、PDF 表格跨页断行、§4.1 与提交包文件名不符等 MINOR，以及若干 NOTE。

---

## 1. 覆盖矩阵（必需要素 → 报告位置 → 是否存在）

| # | 必需要素（来源） | 报告位置（HTML 行号 / PDF 页） | 存在？ | 核对说明 |
|---|---|---|---|---|
| 1 | 设计思路 — lab2_1（总 README「报告与提交」） | §2.1 指令集与编码（L34–35 / p.1）；§2.2 微架构（基线 pipe-fwd）6 条要点（L37–45 / p.1–2） | 是 | 流水级、三路转发（含 wb_hold）、冒险停顿、icache/总线仲裁、mem FSM、提交/终止语义齐全 |
| 2 | 设计思路 — lab2_2（总 README；lab2_2 README §4「数据流、缓存/复用」） | §3.1 计算规则与接口时序（L76 / p.6）；§3.2 架构：存储/状态机/输出/参数化（L79–84 / p.6） | 是 | 说明输出驻留组、xmem/wmem（60 B + 54 B）、P_OC/P_K/OVL 双缓冲；与 RTL 注释、audit 报告一致 |
| 3 | AI 生成与修改过程（含 4 个 bug 迭代表 + 子 agent 工作流） | §1 AI 工作流（L30 / p.1）；§2.3 AI 生成与修改过程（迭代记录）表 4 行「# / 现象与定位证据 / 根因 / 修复 / 通过数」（L49–55 / p.2）；§3.3 AI 生成与验证（L87 / p.6） | 是 | 4-bug 表完整，通过数 39→40→47→48→56 自洽；子 agent 工作流见 §1、§2.3 尾段、§3.3。lab2_2 侧「修改过程」偏薄 → F-10（NOTE） |
| 4 | 接口及时序 — lab2_1（lab2_1 README） | §2.1 编码/链接语义（L35）；§2.2「存储器接口」「访存 FSM」「提交/终止」要点（L42–44）；§2.4 波形（图 3-2/3-3） | 是 | `pipeline_commit_NPC`、`completed_insts`、wr_en/idx/data、`error_status`、mem2proc 握手均有说明。无独立端口表（可接受）。波形被放在 §3.4 → F-03 |
| 5 | 接口及时序 — lab2_2（lab2_2 README §2） | §3.1（L76 / p.6）：复位/装载/启动/输出/结束与复用 5 条规则；§3.2 状态机与输出掩码（L81–83） | 是 | 覆盖 busy 时忽略 start/load_we、out_valid 不依赖 out_ready、反压保持、done 单拍、跨帧保留 |
| 6 | 全量测试结果 lab2_1：56/56（lab2_1 README 要求 `ALL TEST CASES PASSED (56/56)`） | §2.4（L59 / p.2–3）：`ALL TEST CASES PASSED (56/56)`、mean CPI = 3.160133088、总指令 169,659、4 例非法指令终止；§4.3（L137） | 是 | 与 `results\lab2_1\sim_pipe-fwd\summary.json` 逐项一致（见 §3 表） |
| 7 | 全量测试结果 lab2_2：10/10（lab2_2 README §3） | §3.4（L90 / p.6）：`ALL TEST CASES PASSED (10/10)`、P_OC=1 三帧 1710/1710/1710；§4.3（L138） | 是 | 与 `results\lab2_2\sim_P_OC1\sim.log` 一致 |
| 8 | lab2_2 每配置列出 C09 帧1、C10 帧1/2 周期、平均、面积、时序（lab2_2 README §4） | §3.5 表（L97–100 / p.9–10），列：配置 / 说明 / 面积 µm² / 单元数 / 裕量 ns / 时序 / C09 f1 / C10 f1 / C10 f2 / 平均周期 / 面积 Δ / 周期 Δ / Pareto | 是（9/9 配置） | 9 个配置三帧周期、平均值、面积、单元数、裕量、MET 全部与 `dse_P_*/summary.json` 和 `sim_*/sim.log` 一致（见 §3 表） |
| 9 | 必要波形（3 张波形图 + 图注） | 图 3-1 `lab22_wave_C03.png`（L91 / p.7）；图 3-2 `wave_lab21_branch.png`（L92 / p.7）；图 3-3 `wave_lab21_mem.png`（L93 / p.8） | 是 | 3 张图均嵌入 PDF（每页 images 1/2/1）；图注与图内文字逐条吻合（反压窗口 1945–2004、0x34E=846/0x3AC=940、握手沿 1973；redirect 每 4 拍、0x10→0x4；STORE/BUS_LOAD 0x1008、tag=2、cycle 56 返回 0xa）。图号重复/归属位置 → F-02、F-03 |
| 10 | 设计探索结论 lab2_1（面积 vs 平均 CPI） | §2.5：统一条件与 14 配置表（L65–69 / p.3–4）、Pareto 图 2-2（L70 / p.5）、结论与取舍（L71–72 / p.5） | 是 | 14/14 数值核对通过；★ 7 个 = 结论列表 = 图 2-2；另有图 2-1 每例 CPI（L61 / p.3）支撑 §2.4 CPI 分析 |
| 11 | 设计探索结论 lab2_2（面积 vs 平均周期） | §3.5：统一条件与 9 配置表（L96–100 / p.8–10）、Pareto 图（L101 / p.10）、周期模型验证（L102 / p.10）、结论与取舍 5 点（L103–104 / p.10） | 是（含 1 处数字错误） | 9/9 数值核对通过；★ 8 个 = 结论列表 = 图；周期模型 9 条算式全部重算吻合；**结论第 (5) 点 `TK2:+1.68 ns` 与表/产物矛盾 → F-01（MAJOR）** |
| 12 | 报告命名 `Lab2_Report_team12.pdf` / 压缩包 `Lab2_Report_team12.zip` | `report\Lab2_Report_team12.pdf`；`submission\Lab2_Report_team12.zip`（内含 `Lab2_Report_team12/Lab2_Report_team12.pdf`） | 是 | zip 内 PDF 与 `report\Lab2_Report_team12.pdf` 字节数一致（1,559,561） |
| 13 | 组号标识 第 12 组（Team 12） | HTML L26 `<div class="meta">第 12 组（Team 12） · 日期 …`；PDF p.1 首行可抽取为「第 12 组（Team 12）」 | 是 | 全文无 teamXX / Team XX 残留 |
| 14 | 加分项（非必需但已写）：提交包内容 / 复现命令 / 验证汇总 | §4.1（L107–114 / p.11）、§4.2（L116–133 / p.11）、§4.3（L135–141 / p.11–12） | 是 | 与 zip 实际内容有 3 处措辞/文件名偏差 → F-07、F-08、F-09 |

---

## 2. 命名 / 格式 / PDF 检查

| 项 | 结果 | 证据 |
|---|---|---|
| 文件名 | 通过 | `Lab2_Report_team12.pdf`（report\ 与 zip 内一致）；`Lab2_Report_team12.zip`（submission\） |
| 组号元信息 | 通过 | HTML L26；PDF p.1 文本「第 12 组（Team 12） · 日期 2026-12-16 · 工具链：…」；PDF `/Title` = `Lab2 Report`（见 NOTE F-17） |
| 占位符/残留扫描 | 通过（1 处措辞问题） | `teamXX`/`Team XX`/`待补`/`TODO`/`TBD`/`**`/`lorem`/`XXX` = 0；`PENDING` 仅 1 次（L113，F-09）；`build_report.py` 中的 `"待补"` 回退串未被触发；HTML 中 `{`/`}` 仅出现在 `<style>` CSS，正文无裸花括号/裸 Markdown |
| PDF 页数 | 通过 | 12 页（≥ 8） |
| PDF 图像嵌入 | 通过 | pypdf `page.images`：p.3=1（图 2-1）、p.5=1（图 2-2）、p.7=2（图 3-1、图 3-2 lab2_1）、p.8=1（图 3-3）、p.10=1（lab2_2 Pareto）；合计 6 = assets 中 6 张 PNG；每张图下紧跟 `<figcaption>` |
| PDF 体积 | 通过 | 1,559,561 B（1.49 MiB > 1 MB） |
| PDF 字体 | 通过 | 6 个子集字体（MicrosoftYaHei / MicrosoftYaHei-Bold / Consolas / Consolas-Bold / CambriaMath / NSimSun）全部嵌入（FontFile/FontFile2 存在），中文可正常抽取 |
| PDF 可搜索性 | 通过 | 关键串计数：`56/56`×10、`10/10`×11、`ALL TEST CASES PASSED (56/56)`×2、`ALL TEST CASES PASSED (10/10)`×2、`3.160133088`×4、`★`×17（表内 15 + 图注 2）、`µm²`×4、`Δ`×4 |
| 乱码/重复句 | 通过 | 无 mojibake 标记（Ã/â€/\ufffd/ï¿½）；正文无重复长句（重复行 0）；无连续双标点；仅 §2.2 两条要点括号不配对（F-05） |
| 表格结构 | 通过 | 3 张表：bug 表 4 行×5 列；lab2_1 DSE 表 14 行×10 列；lab2_2 DSE 表 9 行×13 列；各行单元格数与表头一致；DSE 表按 CPI / 周期升序；★ 行 = 7 / 8 个 |
| 图注与图片对应 | 通过（1 处重号） | 6/6 图注与图内文字一致；图 2-1 标题「top-24 highest CPI cases (56-case mean CPI = 3.1601)」与图注一致；重号 `图 3-2` → F-02 |
| PDF 表格分页 | 缺陷（排版） | lab2_2 DSE 表 p.9→p.10 在 P_OC2 行中间断开且 p.10 无表头 → F-06 |

---

## 3. 一致性核对（报告数字 ↔ 本地实测产物）

### 3.1 lab2_1 DSE 表（§2.5，14 个配置）

来源：`results\lab2_1\dse_<cfg>\summary.json`（area/cells/slack/timing_met）+ `results\lab2_1\sim_<cfg>\summary.json`（mean_cpi）。基准 `pipe-fwd`：150,491.32 µm²，CPI 3.160133088。

| 配置 | 表内 面积 / 单元 / 裕量 / CPI | 产物值 | Δ面积 / ΔCPI 重算 | ★ 与支配关系 |
|---|---|---|---|---|
| pipe-combo | 148,249.8 / 32996 / 12.356 / 2.824732 | 148249.758 / 32996 / 12.356 / 2.824731775 | −1.49%→−1.5% ✓ / −10.61%→−10.6% ✓ | ★（最低 CPI）✓ |
| pipe-earlyld | 150,775.8 / 34406 / 18.039 / 2.966699 | 150775.779 / 34406 / 18.039 / 2.966699148 | +0.19%→0.2% ✓ / −6.12%→−6.1% ✓ | 被 pipe-combo 支配 ✓ |
| pipe-bid | 150,441.0 / 34239 / 11.773 / 3.056454 | 150440.969 / 34239 / 11.773 / 3.056454164 | −0.03%→−0.0% ✓ / −3.28%→−3.3% ✓ | 被 pipe-combo 支配 ✓ |
| pipe-nohaz | 150,444.1 / 34254 / 18.916 / 3.097330 | 150444.15 / 34254 / 18.916 / 3.097329666 | −0.03%→−0.0% ✓ / −1.99%→−2.0% ✓ | 被 pipe-combo 支配 ✓ |
| pipe-alusub | 147,743.9 / 32774 / 19.194 / 3.160133 | 147743.906 / 32774 / 19.194 / 3.160133088 | −1.83%→−1.8% ✓ / 0.0% ✓ | ★ ✓ |
| pipe-fwd | 150,491.3 / 34294 / 18.944 / 3.160133 | 150491.32 / 34294 / 18.944 / 3.160133088 | 0 / 0 ✓ | 被 pipe-alusub 支配 ✓ |
| iter-mul32 | 149,609.9 / 33493 / 19.331 / 3.254401 | 149609.926 / 33493 / 19.331 / 3.254401350 | −0.59%→−0.6% ✓ / +2.98%→3.0% ✓ | 被 pipe-alusub 支配 ✓ |
| iter-mul16 | 146,476.0 / 32663 / 19.361 / 3.347306 | 146476.044 / 32663 / 19.361 / 3.347305581 | −2.67%→−2.7% ✓ / +5.92%→5.9% ✓ | ★ ✓ |
| pipe-nofwd | 148,890.6 / 33604 / 19.931 / 3.545851 | 148890.615 / 33604 / 19.931 / 3.545850784 | −1.06%→−1.1% ✓ / +12.20%→12.2% ✓ | 被 iter-mul16 支配 ✓ |
| iter-mul8 | 144,848.5 / 32208 / 19.354 / 3.630778 | 144848.474 / 32208 / 19.354 / 3.630777736 | −3.75%→−3.7% ✓ / +14.89%→14.9% ✓ | ★ ✓ |
| iter-mul4 | 143,467.2 / 31775 / 19.356 / 4.228927 | 143467.196 / 31775 / 19.356 / 4.228927324 | −4.67%→−4.7% ✓ / +33.82%→33.8% ✓ | ★ ✓ |
| serial | 145,943.8 / 32544 / 17.571 / 4.996970 | 145943.806 / 32544 / 17.571 / 4.996969954 | −3.02%→−3.0% ✓ / +58.13%→58.1% ✓ | 被 iter-mul4 支配 ✓ |
| iter-mul2 | 142,421.0 / 31479 / 19.336 / 5.425227 | 142421.001 / 31479 / 19.336 / 5.425226501 | −5.36%→−5.4% ✓ / +71.68%→71.7% ✓ | ★ ✓ |
| iter-mul1 | 141,910.8 / 31388 / 19.352 / 7.817825 | 141910.848 / 31388 / 19.352 / 7.817824854 | −5.70%→−5.7% ✓ / +147.39%→147.4% ✓ | ★（最小面积）✓ |

- 结论列表「pipe-combo、pipe-alusub、iter-mul16、iter-mul8、iter-mul4、iter-mul2、iter-mul1」= 表内 ★ 7 行 = 图 2-2 红色星标 ✓；最低 CPI = pipe-combo（2.824732）✓；最小面积 = iter-mul1（141,910.8）✓。
- 「共完成 14 个配置的综合（另有仿真完成但尚未综合的配置：无）」：`results\lab2_1` 下恰有 14 个 `dse_*` 与 14 个 `sim_*`（另有 `sim_pipe-fwd_vcs` 交叉验证）✓。

### 3.2 lab2_2 DSE 表（§3.5，9 个配置）

来源：`results\lab2_2\dse_<cfg>\summary.json` + `frame_cycles.txt` + `results\lab2_2\sim_<cfg>\sim.log` 的 `[FRAME] C09/C10` 行。基准 `P_OC1`：14,198.258 µm²，1710 周期。

| 配置 | 表内 面积 / 单元 / 裕量 / 三帧 / 均值 | 产物值 | Δ面积 / Δ周期 重算 | ★ 与支配关系 |
|---|---|---|---|---|
| P_OC3_TK9 | 95,090.1 / 37150 / 0.000 / 150,150,150 / 150.0 | 95090.133 / 37150 / 0.0 / 150,150,150 | +569.73%→569.7% ✓ / −91.23%→−91.2% ✓ | ★（最快）✓ |
| P_OC3_TK5 | 58,228.1 / 21674 / 0.000 / 210×3 / 210.0 | 58228.074 / 21674 / 0.0 / 210×3 | +310.11%→310.1% ✓ / −87.72%→−87.7% ✓ | ★ ✓ |
| P_OC3_TK3 | 39,591.9 / 13788 / 0.002 / 270×3 / 270.0 | 39591.946 / 13788 / 0.002 / 270×3 | +178.85%→178.9% ✓ / −84.21%→−84.2% ✓ | ★ ✓ |
| P_OC3_TK2_OVL | 33,151.4 / 11000 / 0.023 / 303×3 / 303.0 | 33151.36 / 11000 / 0.023 / 303×3 | +133.49%→133.5% ✓ / −82.28%→−82.3% ✓ | ★ ✓ |
| P_OC3_TK2 | 30,123.4 / 9827 / **0.521** / 390×3 / 390.0 | 30123.36 / 9827 / **0.521** / 390×3 | +112.16%→112.2% ✓ / −77.19%→−77.2% ✓ | ★ ✓；**正文写 +1.68 ns → F-01** |
| P_OC3 | 18,147.0 / 5488 / 2.273 / 630×3 / 630.0 | 18146.982 / 5488 / 2.273 / 630×3 | +27.81%→27.8% ✓ / −63.16%→−63.2% ✓ | ★ ✓ |
| P_OC2_TK2 | 25,149.5 / 7995 / 0.005 / 690×3 / 690.0 | 25149.483 / 7995 / 0.005 / 690×3 | +77.13%→77.1% ✓ / −59.65%→−59.6% ✓ | 被 P_OC3 支配（面积/周期均更小）✓ |
| P_OC2 | 16,009.6 / 4610 / 2.441 / 1170×3 / 1170.0 | 16009.644 / 4610 / 2.441 / 1170×3 | +12.76%→12.8% ✓ / −31.58%→−31.6% ✓ | ★ ✓ |
| P_OC1 | 14,198.3 / 3896 / 2.467 / 1710×3 / 1710.0 | 14198.258 / 3896 / 2.467 / 1710×3 | 0 / 0 ✓ | ★（最小面积）✓ |

- 结论列表「P_OC3_TK9、P_OC3_TK5、P_OC3_TK3、P_OC3_TK2_OVL、P_OC3_TK2、P_OC3、P_OC2、P_OC1」= 表内 ★ 8 行 = 图（lab2_2 Pareto）星标 ✓；最小面积 = P_OC1（14,198.3）✓；最快 = P_OC3_TK9（150.0）✓。
- 周期模型（L102）逐条重算：P_OC1 = 30×(18+1)=1710 ✓；P_OC2 = 30×(18+2)+30×(18+1)=1170 ✓；P_OC3 = 30×(18+3)=630 ✓；TK2 = 30×(10+3)=390 ✓；TK3 = 30×(6+3)=270 ✓；TK5 = 30×(4+3)=210 ✓；TK9 = 30×(2+3)=150 ✓；P_OC2_TK2 = 30×(10+2+10+1)=690 ✓；OVL = 30×10+3=303 ✓。「约 912 个存储触发器」= (60+54)×8 = 912 ✓。
- 「反压用例 C03/C06/C07 因停顿拍数更多」：P_OC1 sim.log 中 C03/C06/C07 帧 = 1973 拍（> 1710）✓。
- 结论第 (5) 点「TK2:+1.68 ns」✗ —— 表、`frame_cycles`/`summary.json`、`report\notes\lab22_dse_analysis.md:136`（「0.521（TK2）→ 0.002（TK3）→ 0.000（TK5）」）均为 0.521；全部 `results\` 中检索不到 1.68 的 slack 来源（仅有 notes 中「+71.68%」CPI 增量，与本处无关）。该串为 `build_report.py` L374 硬编码。→ **F-01**。

### 3.3 §2.4 CPI 分析段与 §2.3 / §3.3 / §4.3 验证结论

| 报告表述 | 产物核对 | 结果 |
|---|---|---|
| mean CPI = 3.160133088；总指令数 169,659 | `sim_pipe-fwd/summary.json`：mean_cpi = 3.160133088038037；Σinstructions = 169,659；56 例 | ✓ |
| 4 例以非法指令终止 | terminal_status=3 的 4 例：badnewarr、badsub、bubble、char_at_test（expected 均为 3）；其余 52 例 HALT | ✓ |
| 00-halt/halt 单条 HALT CPI=10 | 00-halt.s：10 cycles / 1 inst；halt.s：10 / 1 → CPI 10.0 | ✓ |
| 前 10 个高 CPI 用例贡献 mean CPI 约 34% | Σtop10 CPI / Σ56 CPI = 34.27% | ✓ |
| 03-mult-add-parallel 40115 周期中约 30078 拍为取指缺失 | summary：40115 拍 / 10028 条；`notes\lab21_case_cpi_analysis.md:158,174`：30078*（5013 次行缺失×6，占 75%） | ✓ |
| 04-branch 500 条 bne | `lab2_1\test_progs\04-branch.s` 含 500 行 bne；summary：2011 拍 / 502 条 | ✓ |
| iter-mul4 与 mulq 占比秩相关 ρ=+0.997 | `notes\lab21_case_cpi_analysis.md:132,247`：+0.997 | ✓ |
| VCS 56/56 且逐例 cycles/instructions/CPI 与 Xcelium 逐位一致（mean CPI 3.160133088038037） | `sim_pipe-fwd_vcs/summary.json`：vcs，all_passed=true，mean_cpi 相同，56 例逐例 (cycles, instructions, cpi) 完全相同，rtl_fingerprint/validation_fingerprint 相同 | ✓ |
| 20 个随机程序在 3 个变体（pipe-nofwd、iter-mul8、iter-mul1）逐拍差分 0 失配 | `difftest_summary.txt/json`：programs=20；variants nofwd/mul8/mul1 各 matched=20 mismatched=0 | ✓ |
| lab2_1 审计 0 BLOCKER / 0 MAJOR（1 MINOR + NOTE） | `results\lab2_1\audit_report.md:96`：BLOCKER 0，MAJOR 0，MINOR 1（F-01），NOTE 7 | ✓ |
| lab2_2 VCS 10/10，帧周期 1710/1710/1710 | `results\lab2_2\vcs_check\sim.log`：ALL TEST CASES PASSED (10/10)，C09 f1=1710、C10 f1=1710、C10 f2=1710 | ✓ |
| lab2_2 审计：5 种公开几何 × P_OC 1–4、2220 组随机参数、120 帧协议序列、40 次复位取消；0 BLOCKER / 0 MAJOR | `results\lab2_2\audit_report.md:106–107,183`：一致（MINOR 4 / NOTE 6） | ✓ |
| 变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT | `results\lab2_2\audit_variants.md:25` | ✓ |
| golden_result 280 个文件、test_progs 112 个文件 | 原始包 `C:\Users\DELL\Downloads\lab2\lab2`：`*golden_result*` 280 个文件，`*test_progs*` 112 个文件 | ✓ |
| 「22 个给定文件 SHA-256 与原始包一致」「未修改支持模块」 | 本次未重算哈希（其他审计文件已覆盖）；报告内部无矛盾 | 未复核（NOTE） |
| 「初始 39 例通过、17 例失败」及 39→40→47→48→56 | `results\` 未存档首版构建日志，无法回溯；4 次修复 +17 自洽 | 未复核（F-11 NOTE） |

---

## 4. 发现表（Findings）

| ID | 严重级别 | 位置 | 问题 | 建议修复 |
|---|---|---|---|---|
| **F-01** | **MAJOR** | §3.5「结论与取舍」(5)：`report\lab2_report.html` L104（PDF p.10）；`report\build_report.py` L374 硬编码 | 正文写「抽头并行变体的 slack 随 P_K 增大而急剧收窄（**TK2:+1.68 ns** → TK3:+0.002 ns → TK5:0.000 ns）」，与紧邻上表 P_OC3_TK2 行「裕量 ns = 0.521」以及 `results\lab2_2\dse_P_OC3_TK2\summary.json`（worst_slack_ns = 0.521）、`notes\lab22_dse_analysis.md:136`（2.273 → 0.521 → 0.002 → 0.000）矛盾。1.68 在全部产物中无来源 | 把 `TK2:+1.68 ns` 改为 `TK2:+0.521 ns`（建议同句补全序列：`TK2:+0.521 ns → TK3:+0.002 ns → TK5:0.000 ns → TK9:0.000 ns`，可加 `；OVL:+0.023 ns、P_OC2_TK2:+0.005 ns`）；同步修改 `build_report.py` L374 并重新生成 HTML 与 PDF |
| **F-02** | MINOR | 图号重复：`lab2_report.html` L92（图 3-2 lab2_1 波形，PDF p.7）与 L101（图 3-2 lab2_2 Pareto，PDF p.10）；`build_report.py` L362 与 L371 | 出现两个「图 3-2」，正文交叉引用会歧义 | 将 lab2_2 Pareto 图改注为「图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★）」（两处文件同步），或按 F-03 移动 lab2_1 波形后整体重排为 图 2-3、图 2-4、图 3-1（C03）、图 3-2（Pareto） |
| **F-03** | MINOR | §3.4「全量功能测试结果与波形」：`lab2_report.html` L92–93（PDF p.7–8） | 两张 lab2_1 波形（05-loop 分支、12-copy 访存）放在 lab2_2 的 §3.4 下并编为「图 3-x」，§2（lab2_1）正文没有任何波形图或指向它们的引用 | 将 L92–93 两个 `<figure>` 移到 §2.2 或 §2.4 末尾（改图号 2-3/2-4），lab2_2 Pareto 图保持「图 3-2」；或在 §2.4 末补一句「lab2_1 波形见图 3-2、图 3-3」并接受现有图号 |
| **F-04** | MINOR | §2.5 lab2_1 表 pipe-combo 行「微架构说明」：`lab2_report.html` L68（PDF p.4）；`build_report.py` | 最低 CPI（2.824732）的配置只写「（自定义变体）」且 `<span class='small'></span>` 为空；其余 13 行都有微架构说明。据 `configs\lab2_1\pipe-combo\design_note.md` 它是 alusub + bid + earlyld + nohaz 四合一 | 改为例如：`四合一组合（alusub + bid + earlyld + nohaz）<br><span class='small'>ALU 资源共享 + 分支前移至 ID 解析（taken 惩罚 1 拍）+ EX 级提前 1 拍发起访存 + 取消 load-use 气泡；较基线 CPI −10.6%、面积 −1.5%</span>` |
| **F-05** | MINOR | §2.2 两条要点：`lab2_report.html` L41、L42（PDF p.1–2） | 标点不配对：①「冒险与停顿」末尾「…向 IF/ID 注入气泡**）**。」多一个右括号；②「存储器接口」中「填充门控（顶层记录已接受的取指请求行地址与 tag（imem_fill_pending/tag/line），只有当返回数据仍匹配当前取指行时才写 cachemem。」外层「（」未闭合（该要点 4 个「（」仅 3 个「）」） | ① 改为「…向 IF/ID 注入气泡。」；② 句末改为「…才写 cachemem）。」 |
| **F-06** | MINOR | lab2_2 DSE 表分页：PDF p.9 → p.10（HTML 样式 `table{page-break-inside:avoid}` L9） | 9 行表被分页切开且断在 P_OC2 行中间：p.9 末「…OUT_C=3 分 2」，p.10 首「组（第 2 组 1 通道，掩码）」，且 p.10 没有重复表头 | `build_report.py` 的 CSS/HTML：表头用 `<thead>` 并加 `thead{display:table-header-group}`、加 `tr{page-break-inside:avoid}`；并让 §3.5 的表整表起新页（如给表加 `page-break-before:always` 或缩小单元格 padding/字号），9 行可容于一页 |
| **F-07** | MINOR | §4.1 第 2 条：`lab2_report.html` L110（PDF p.11） | 报告称 `lab2_1/configs/<cfg>/` 含「全量仿真 summary.json/cases.csv、综合 summary.json/summary.csv」，zip 实际文件名为 `sim_summary.json`、`sim_cases.csv`、`dse_summary.json`、`dse_summary.csv`（另有 `rtl/`、`area.rpt`、`timing.rpt`、`run_manifest.json`） | 改为「全量仿真 sim_summary.json / sim_cases.csv、综合 dse_summary.json / dse_summary.csv、run_manifest.json（及 area.rpt / timing.rpt）」 |
| **F-08** | MINOR | §4.1 第 4 条：`lab2_report.html` L112（PDF p.11） | `EVIDENCE_OPTIONAL/` 被描述为包含「…波形 VCD、洁净室复现记录等」，但 zip 内无任何 cleanroom 条目（实际为 lab2_1/{audit_report.md, difftest, sim_pipe-fwd_vcs}、lab2_2/{audit_report.md, vcs_check}、report_assets、waveforms） | 二选一：把 `results\lab2_1\cleanroom_repro\{README.txt,summary.json,cases.csv}` 与 `results\lab2_2\cleanroom_repro\{README.txt,sim.log}` 补进 `EVIDENCE_OPTIONAL/` 重新打包；或把「洁净室复现记录」从该列举中删除（保留「等」） |
| **F-09** | MINOR | §4.1 第 5 条：`lab2_report.html` L113（PDF p.11） | 「缺失项以 PENDING 记录」易被助教读成存在缺失项；实际 `MANIFEST.txt` 为「PENDING - expected items not yet present (0)」，`manifest.json` 无 PENDING | 改为「逐文件大小与 SHA-256；当前缺失项 0（如有缺失以 PENDING 记录）」 |
| F-10 | NOTE | §3.3「AI 生成与验证」：`lab2_report.html` L87（PDF p.6） | lab2_2 侧只写「基线实现由子 agent 首次提交即通过 10/10」，没有「修改过程」；lab2_2 README §4 明确要求「AI 生成与修改过程」。变体的生成与审查迭代（P_OC/P_K/OVL、9 变体审计的 PASS-with-notes 内容）未在此处叙述 | 补 1–2 句：基线由子 agent 一次通过；随后并行子 agent 生成 9 个 P_OC/P_K/OVL 变体并独立静态审计（6 PASS-with-tests、3 PASS-with-notes：TK9 与 P_OC2_TK2 头部注释过期、OVL 的 CALC 冻结路径未被公开 TB 触发；0 功能缺陷），行为模型交叉验证 2220 参数组 |
| F-11 | NOTE | §2.3：`lab2_report.html` L48、L51–54（PDF p.2） | 「39 例通过、17 例失败」与 39→40→47→48→56 的递进在 `results\` 中无原始日志佐证（首版失败构建未归档），无法回溯核对；数值自洽 | 可选：在 §2.3 注明迭代证据归档位置（git 里程碑 commit 或 notes 文档），或保持现状 |
| F-12 | NOTE | `report\assets\fig_lab21_pareto.png`（图 2-2）；`fig_lab22_pareto.png`（lab2_2 Pareto） | 可读性：lab2_1 Pareto 左上簇 4 个标签「pipe-earlyld / pipe-fwd / pipe-bid / pipe-nohaz」相互叠印，数据点几乎重合；lab2_2 Pareto 中「P_OC3_TK2_OVL」标签与「P_OC3_TK2」标签区略有拥挤 | 可选：对 4 个重叠点做偏移标注或合并注释为「pipe-fwd/bid/nohaz/earlyld（~150.4–150.8k）」；OVL 标签左移 |
| F-13 | NOTE | §3.1：`lab2_report.html` L76（PDF p.6） | 「共 OUT_H·OUT_W·OUT_C 拍」——README 为「一帧恰好传输 OUT_H*OUT_W*OUT_C 个结果」，且「结果之间允许有空拍」，「拍」可能被读成每拍一个结果 | 可选改为「共 OUT_H·OUT_W·OUT_C 个结果（按拍握手，允许空拍）」 |
| F-14 | NOTE | §4.2 复现命令块：`lab2_report.html` L118（PDF p.11） | 含个人节点地址与账号（`ssh -p 11136 s2400012891@10.129.70.17`）。教学网提交物中公开个人账号信息并非必需 | 可选：改为占位 `<user>@<node>:<port>`，或保留以便助教复现 |
| F-15 | NOTE | §2.4「交叉验证与审计汇总」L63 vs §2.3 尾段 L56 vs §4.3 L137–138 | VCS 56/56、20 随机程序、洁净室、审计结论在 §2.3/§2.4/§4.3 重复 2–3 次（数字与措辞一致，无矛盾），略显冗余 | 可选：§2.4 保留详细版，§4.3 仅一句汇总 |
| F-16 | NOTE | §2.5 表头「最差裕量 ns」vs §3.5 表头「裕量 ns」（HTML L67、L98；PDF p.4、p.9） | 两张 DSE 表同一字段表头措辞略不一致（均为 worst_slack_ns） | 可选：统一为「最差裕量 ns」 |
| F-17 | NOTE | HTML `<title>Lab2 Report</title>`（L1）；PDF `/Title = Lab2 Report` | 文档标题为通用串，不含组号/实验名；可见标题 h1 与 meta 正常 | 可选：改为「Lab 2 实验报告 — 第 12 组（Team 12）」 |

---

## 5. 排版 / 可读性标记（非阻塞，仅记录）

- L-1（PDF p.4）：lab2_1 DSE 表 14 行独占整页，列宽较窄导致表头「单元数」「最差裕量 ns」与配置名（如「pipe-\ncombo」「iter-\nmul16」）折行 2–4 行；信息完整可读，密度偏高。
- L-2（PDF p.9→p.10）：lab2_2 DSE 表跨页断行且不重复表头 → 已列 F-06。
- L-3（PDF p.7）：同一页叠放两张整宽波形图 + 长图注（图 3-1、图 3-2），文字区仅 296 字符，版面偏挤；不影响内容。
- L-4（PDF p.12）：末页仅 2 条列表 + 页脚（338 字符），几乎空白，属分页自然结果。
- L-5（图 2-2）：4 个点标签叠印 → 已列 F-12。
- L-6（表格长单元格）：lab2_1 表最长单元格约 114 字符（pipe-fwd 行），lab2_2 表约 76 字符，bug 表约 107 字符，均通过 `<span class='small'>` 次级说明排版，未溢出页面。
- 正面项：两处 `h2 class="pb"` 使 §3、§4 另起新页；`ul/li` 悬挂缩进正常；PDF 文本可复制可搜索；表格斑马纹与星标清晰。

---

## 6. 需修复清单（按优先级）

1. **（MAJOR，必改）F-01** — `report\lab2_report.html` L104 与 `report\build_report.py` L374：
   - 原文：`（TK2:+1.68 ns → TK3:+0.002 ns → TK5:0.000 ns）`
   - 改为：`（TK2:+0.521 ns → TK3:+0.002 ns → TK5:0.000 ns → TK9:0.000 ns）`（至少把 `1.68` 改为 `0.521`），重跑 `build_report.py` 重新生成 HTML 与 `Lab2_Report_team12.pdf`，并核对新 PDF p.10 文本。
2. **（MINOR，建议改）F-02 + F-03** — 图号重复与波形归属：`lab2_report.html` L101（及 `build_report.py` L371）的 `图 3-2 lab2_2 面积–平均周期散点与帕累托前沿（★）` 改为 `图 3-4 …`（最小改动），或把 L92–93 两个 lab2_1 波形 figure 移入 §2 并重排图号。
3. **（MINOR，建议改）F-04** — `lab2_report.html` L68 pipe-combo 行「（自定义变体）」补写为四合一组合说明（见上表建议文本）。
4. **（MINOR，建议改）F-05** — `lab2_report.html` L41 去掉句末多余「）」，L42 句末「才写 cachemem。」改为「才写 cachemem）。」。
5. **（MINOR，建议改）F-06** — CSS/模板加 `tr{page-break-inside:avoid}` + `<thead>` 重复表头，或让 §3.5 表整表起新页，消除 p.9→p.10 断行。
6. **（MINOR，建议改）F-07 / F-08 / F-09** — 修正 §4.1 与 zip 的三处措辞差异（文件名用 `sim_summary.json`/`sim_cases.csv`/`dse_summary.json`/`dse_summary.csv`；`EVIDENCE_OPTIONAL` 补洁净室记录或删该词；「缺失项 0」）。
7. **（NOTE，可选）** F-10 补 lab2_2 修改过程两句；F-11～F-17 视时间取舍。

> 修复后请重新生成 PDF 并复核：12 页左右、≥1 MB、p.10 文本含 `0.521` 而非 `1.68`、图号唯一（2-1、2-2、3-1、3-2、3-3、3-4）、§3.5 表不跨页断行。

---

## 附：本次审计使用的主要核对命令（只读）

- `python -m pip install pypdf --quiet` → pypdf 7.4.0；`pypdf.PdfReader('report/Lab2_Report_team12.pdf')`：pages=12、每页 `page.images` = [0,0,1,0,1,0,2,1,0,1,0,0]（合计 6）、字体 6 个子集全部嵌入、`extract_text()` 逐页文本用于关键词计数与表格检查。
- Python 读取 `results\lab2_1\dse_*\summary.json`（14 个）与 `sim_*\summary.json`（15 个，含 vcs）、`results\lab2_2\dse_*\summary.json`（9 个）、`sim_*\sim.log`（9 个）`[FRAME]` 行、`frame_cycles.txt`，与 HTML 表逐值比对并重算 Δ% 与 Pareto 支配关系。
- `zipfile` 读取 `submission\Lab2_Report_team12.zip`：389 条目；`MANIFEST.txt` PENDING=0；顶层含 `Lab2_Report_team12/Lab2_Report_team12.pdf`（1,559,561 B）。
- 原始包计数：`*golden_result*` 280 个文件、`*test_progs*` 112 个文件（与 §4.3 声明一致）。
- 未执行任何 git 命令；未修改 `lab2/`、`report/`、`results/`、`submission/` 下任何现有文件（仅新增本文件 `results\verify\report_content_audit.md`）。
