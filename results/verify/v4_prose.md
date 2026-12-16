# wave-4 终稿中文文字审读（v4_prose）— `report/lab2_report.html` / `report/Lab2_Report_team12.pdf`

- 审读对象（哈希与任务给定一致）：
  - `report/lab2_report.html`：SHA-256 `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587`，41,473 B，mtime 2026-12-16 22:00:27。
  - `report/Lab2_Report_team12.pdf`：SHA-256 `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d`，1,985,546 B，12 页，mtime 22:00:29；与 `submission/Lab2_Report_team12.zip` 内 PDF 同哈希（22:00:46）。PDF 元数据 title=`Lab 2 实验报告（第 12 组）`。
- 方法：只读。PyMuPDF 1.27.2.3 抽取 PDF 全文与 span 几何；HTML 去标签/解实体后与 PDF 归一化比对（188 个 ≥12 字片段 187 个逐字命中，唯一未命中为跨页表格单元格折行，非内容差异；HTML 15,730 字 vs PDF 去页脚 15,771 字，差 41 字为第 5 页重复表头）；结构化扫描括号/引号配对、HTML 实体、模板残留、双标点、重复字/重复片段、中英间距、AI 味词表；对可疑事实回查 `results/`、`submission/Lab2_Report_team12/`（解包目录与 zip）、`report/notes/`、`lab2/lab2_1/`、`configs/lab2_1/`、`configs/lab2_2/`。未运行 git，未修改任何其它文件，只写出本文件。
- **版本状态提醒（重要）**：`report/build_report.py` 的 mtime 为 **22:09:56**，晚于当前 HTML/PDF（22:00）。抽查发现脚本已有两处文字改动但尚未重建进 HTML/PDF：①§2.4 的“分析摘要见 EVIDENCE_OPTIONAL/lab2_1/”在脚本里已改为“审计摘要见 EVIDENCE_OPTIONAL/lab2_1/audit_report.md”；②图 3-3 图注已扩写为“……cycle 51 BUS_LOAD 0x1008（mem_stall_w=1 等待 tag 2）；cycle 52 …，cycles 51–55 mem_stall_w=1（请求拍 51 + 等待拍 52–55）冻结 IF/ID/EX，其中 cycles 52–55 给 MEM/WB 插气泡……”。本报告以任务给定哈希的 HTML/PDF 为准；已核对脚本里的新图注与 `results/verify/v3_wavecheck.md` §5 逐拍表不矛盾（`mem_stall_w=1` 采样于 50–55、前端冻结 51–55、MEM/WB 气泡 52–55），若用当前脚本重建请再目检一次。下文所有待改文字（除 B9 旧句外）在 `build_report.py` 中均逐字存在，修复时应改脚本后重建 HTML→PDF→zip。

## 严重度约定

| 级别 | 含义 |
|---|---|
| BLOCKER | 事实错误或文字损坏，提交前必须改 |
| MAJOR | 表述有误、自相矛盾或有歧义，需要改写 |
| MINOR | 用词、标点、体例、可读性问题，建议改 |
| NOTE | 可选润色或风格提示 |

## 结论摘要

- **Overall verdict：PASS WITH FIXES**（BLOCKER 0 / MAJOR 3 / MINOR 19 / NOTE 7）。无事实错误、无文字损坏、无断裂括号/引号/实体/模板残留；3 项 MAJOR 都是局部改写（§4.2 两条“其它配置”注释、§3.5“默认配置下”公式段），其余为新改句子的歧义/语病、两处半角括号混排、一处 PDF 拉伸排版和少量体例不统一。
- **是否像人写的学生报告：像。** 第一人称实践叙述（“我们”“我们又补了几轮交叉验证”）、失败与排查细节（39 过 17 挂、四个根因表、汇编器逐条试编码）、口语化取舍判断（“挑点就行”“余下那一组只有 1 个通道在干活”“顶到 10 ns 的边”），落点全是具体配置/用例数字；没有“首先/其次/综上所述/值得注意的是/不是…而是/而非/——”，没有空洞形容词（显著/全面/赋能/助力 等均为 0）。扣分不在文风，而在下列几处新改句子的歧义、语病与一处排版瑕疵。**修完 A1–A3 及 B 组即可直接提交。**

## 硬指标核对（任务要求逐项）

| 项目 | 结果 |
|---|---|
| 括号/引号配对（PDF 文本） | 全角 `（`/`）` **176/176**；半角 `(`/`)` **26/26**；`“`/`”` **2/2**；`[`/`]` 19/19；`{`/`}` 1/1；`⌈`/`⌉` 4/4。全部配对，无孤立。 |
| 括号/引号配对（HTML） | 渲染正文 `（`/`）` 176/176、`(`/`)` 26/26、`“`/`”` 2/2（与 PDF 完全一致）；源文件整档 177/177、27/27（多出的是 `<title>` 里的“（第 12 组）”与 CSS `:nth-child(even)`）。无嵌套全角括号（`（…（…）…）` 正则 0 命中）。 |
| HTML 实体 | 源中 `&lt;` 8、`&gt;` 6 全部正确解码（`<cfg>`×4、`<sim>`、`<run>`、`<<2`）；**PDF 文本中 `&lt;`/`&gt;`/`&amp;`/`&quot;`/`&#` 均 0 次**。 |
| 模板/空值残留 | PDF 与渲染正文中 `None` 0、`nan`/`NaN` 0、`TODO`/`TBD` 0、`{{`/`}}` 0；`{`/`}` 仅 1 对，是有意的 shell 花括号展开 `{pipeline,…,wb_stage}.v`；`PENDING` 1 处是语句“内置缺失项（PENDING）清单，本次为 0 项”，与 `manifest.json` 的 `pending=[]` 一致。 |
| 双标点 | `，。`、`。。`、`，，`、`、、`、`；；`、`：：`、`。，` 等均 0 次。 |
| 空格 | 代码块外“数字/拉丁紧贴汉字”扫描 0 处（`[0-9]汉`、`汉[0-9]`、`[A-Za-z0-9_]汉`、`汉[A-Za-z0-9_]` 全 0）；无全角标点前空格；无连续双空格。 |
| 重复字/重复片段 | 无“的的/了了/是是/在在…”；8-gram 重复仅出现在配置名、章节标题、表格等应重复处，无整句重复（表中“访存访存”只是主标题“EX 级提前发起访存”+小字“访存请求提前 1 拍…”分两行）。 |
| AI 味 | 首先/其次/综上所述/值得注意的是/不是…而是/而非/`——` 全 0；`—` 0 处（`–` 8 处均为数值/名称区间：C01–C10、1945–2004、21–60、47–56、P_OC 1–4、面积–平均）；空洞形容词 0。“最后”5 处除 B5 的“最后…此后又”冲突外均为时间/流程义（最后确认根因、最后一拍、最后一个输出握手沿、最后在 P_OC=3…）。 |
| 分节过渡 | §1→§2→§4 与 §2.3→2.4→2.5、§3.4→3.5 自然；§3.4 已用“下面两张是 lab2_1 的波形回放……”解释了图 3-2/3-3，过渡成立。唯一顺序问题是 §2.3“最后…此后又…”（B5）。 |
| PDF 版式 | 12 页；页脚“第 N 页 / 共 12 页”1–12 齐全；第 4→5 页表 2.5 续页重复表头；无标题孤行；唯一排版问题是第 3 页两行被两端对齐拉伸（B7，与 `v4_htmlpdf.md` L-1、`v4_pdf.md` NOTE-3 同一处）。 |

## A. MAJOR（需改写）

### A1 [MAJOR] §4.2 命令块 · lab2_1“其它配置”一行 — “再重复上面两步”指代不清，照字面执行会出错

- 原文（`<pre>` 内）：
  > `# 其它配置：把提交包 lab2_1/configs/<cfg>/rtl/ 下的整套 9 个 .v 备份后覆盖 verilog/，再重复上面两步`
- 问题：上面实际有 **3** 条命令（`make xrun`、`RUN=$(ls -t build/sim/xrun | head -1)`、`make dse … DSE_ARGS='--name pipe-fwd'`），没有“两步”。按“紧邻两步”读（`RUN=…` + `make dse`）会漏掉重新 `make xrun`；按“两条 make 命令”读，`RUN` 仍是上一配置的目录，新 RTL 与旧 `summary.json` 的 `rtl_fingerprint` 对不上，`make dse` 的 `--sim-summary` 校验会拒绝（`repro_guide.md` §4 第 2 条明确“不要复用旧 summary”）。另外 `DSE_ARGS='--name pipe-fwd'` 对其它配置须改为 `--name <cfg>`；“把…整套 9 个 .v 备份后覆盖 verilog/”的“备份”对象也有歧义（应备份现有 `verilog/`，不是备份待覆盖的 9 个文件）。已核对 `lab2/lab2_1/Makefile` 的 `xrun`/`dse` 目标、`run_tests.py` 输出目录 `build/sim/xrun/<name>_<stamp>_<hex>/summary.json` 与 `~/ai-design-2026/lab2/lab2_1` 路径均正确。
- 建议替换（事实/数字不变）：
  > `# 其它配置：先备份现有 verilog/，再用提交包 lab2_1/configs/<cfg>/rtl/ 下的整套 9 个 .v 覆盖 verilog/；然后依次重新执行 make xrun、RUN=$(ls -t build/sim/xrun | head -1) 和 make dse 三步，并把 --name 后的配置名改为 <cfg>`

### A2 [MAJOR] §4.2 命令块 · lab2_2“其它配置”一行 — 同样“重复上面两步”会沿用 `--name P_OC1`

- 原文（`<pre>` 内）：
  > `# 其它配置：把提交包 lab2_2/configs/<cfg>/conv_accel.v 覆盖 src/conv_accel.v 后重复上面两步`
- 问题：lab2_2 上面的两步是 `make xrun` 与 `make dse DSE_ARGS='--name P_OC1'`，照字面重复会把每个配置都记成 `P_OC1`；`make xrun` 会覆盖 `build/xrun/sim.log`（下方注意框也写“切换配置前先保存全量日志”）；“覆盖 src/conv_accel.v”缺“到”，读着别扭。
- 建议替换：
  > `# 其它配置：先保存 build/xrun/sim.log，再把提交包 lab2_2/configs/<cfg>/conv_accel.v 覆盖到 src/conv_accel.v；然后重复 make xrun 和 make dse，并把 --name 后的配置名改为 <cfg>`

### A3 [MAJOR] §3.5“周期模型验证”段 — “默认配置下：”后面却是 9 个配置（8 个非默认）；配置名后接“=”像赋值

- 原文：
  > `默认配置下：P_OC1 = 30×3×(18+1)=1710；P_OC2 = 30×(18+2)+30×(18+1)=1170；P_OC3 = 30×(18+3)=630；P_OC3_TK2=30×(10+3)=390；P_OC3_TK3=30×(6+3)=270；P_OC3_TK5=30×(4+3)=210；P_OC3_TK9=30×(2+3)=150；P_OC2_TK2=30×(10+2+10+1)=690；P_OC3_TK2_OVL=30×10+3=303。`
- 问题：
  1. “默认配置”在 §3.2 数据流条目里刚用来指 P_OC=1 的默认架构（“默认配置下 CALC 与 EMIT 串行进行”），此处却接 9 个配置（其中 8 个非默认），自相矛盾/至少歧义；本意是“按默认 benchmark 尺寸且 out_ready=1”。
  2. 换成全名后 `P_OC3_TK2=30×(10+3)=390` 形如“P_OC3_TK2 等于 390”；配置名后应改用全角冒号。
  3. `P_OC3_TK2_OVL=30×10+3=303` 与前句通式不同（EMIT 与下一组 CALC 重叠），本段未点明。
  4. 前三个 `=` 带空格、其余不带，也不统一。
- 建议替换（数字全部保留）：
  > `按默认 benchmark 尺寸（out_ready=1）计算：P_OC1：30×3×(18+1)=1710；P_OC2：30×(18+2)+30×(18+1)=1170；P_OC3：30×(18+3)=630；P_OC3_TK2：30×(10+3)=390；P_OC3_TK3：30×(6+3)=270；P_OC3_TK5：30×(4+3)=210；P_OC3_TK9：30×(2+3)=150；P_OC2_TK2：30×(10+2+10+1)=690；P_OC3_TK2_OVL：30×10+3=303（EMIT 与下一组 CALC 重叠，故只多出尾组 3 拍）。`
  （9 式算术与表 3.5 的 1710/1170/630/390/270/210/150/690/303 已复算一致；也见 B18。）

## B. MINOR（新改句子的歧义/语病、标点、可读性）

### B1 [MINOR] §1 第 3 段（洁净室）— “做了 SHA-256 比对”没说跟谁比
- 原文：`给定文件一个都没改：…全部保持原样，节点与工作区里的给定文件逐个做了 SHA-256 比对。`
- 问题：是节点与工作区互比，还是都与原始包比？§4.3 的准确说法是“在工作区与节点均与原始包 SHA-256 一致”。
- 建议：`…全部保持原样，节点与工作区里的给定文件逐个与原始包做了 SHA-256 比对，全部一致。`

### B2 [MINOR] §1 第 3 段 — “覆盖回原始包”搭配别扭
- 原文：`两个实验都做了洁净室复现：只把提交的模块覆盖回原始包，其余保持原样`
- 问题：“覆盖回”不是常见说法（“回”方向相反，易读成把原始包覆盖回去）。
- 建议：`两个实验都做了洁净室复现：只把提交的模块覆盖进原始包，其余保持原样`

### B3 [MINOR] §1 第 3 段 — “三帧 1710 周期一致”可被读成“三帧合计 1710 周期”
- 原文：`（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧 1710 周期一致）`
- 问题：§3.4 明确三帧是 C09 帧 1 / C10 帧 1 / C10 帧 2 **各** 1710 拍（合计 5130）；压缩成“三帧 1710 周期一致”有歧义。
- 建议：`（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧均为 1710 周期、与提交一致）`

### B4 [MINOR] §1 第 3 段末句 — 中途易辙、主语跳换
- 原文：`面积没有在洁净室里重新综合，来自同一份 RTL 快照（rtl_fingerprint 校验一致）的提交综合结果。`
- 问题：前一分句主语是“面积”、谓语“没有…重新综合”，后一分句“来自…的提交综合结果”主语不明；“提交综合结果”是生造压缩（应为“提交时的综合结果”）。事实本身（洁净室只跑仿真，面积取自提交综合，rtl_fingerprint 一致）已核对无误。
- 建议：`面积未在洁净室重新综合，数值取自提交时的综合结果；综合与洁净室复现用的是同一份 RTL 快照（rtl_fingerprint 校验一致）。`

### B5 [MINOR] §2.3 第 2 段 — “最后……此后又……”顺序自相矛盾
- 原文：`还派了独立子 agent 对着规范逐条审 RTL，没有 blocker 和 major 问题；最后用原始包做洁净室复现，哈希、56/56、CPI 全部精确一致。此后又把随机差分扩展到 30 个程序…`
- 问题：前句刚用“最后”，下句又“此后又”，二者冲突（difftest2 实际约 21:30 CST 完成，并不晚于洁净室复现）。
- 建议：`还派了独立子 agent 对着规范逐条审 RTL，没有 blocker 和 major 问题；还用原始包做了洁净室复现，哈希、56/56、CPI 全部精确一致。此后又把随机差分扩展到 30 个程序…`（或保留“最后”，把“此后又”改为“另外，我们”）

### B6 [MINOR] §2.3 第 2 段（difftest2 句）— “9 个较新变体”“原 20 个加 10 个新生成的”“共 270 组对比”含糊
- 原文：`此后又把随机差分扩展到 30 个程序（原 20 个加 10 个新生成的）与 9 个较新变体（含 pipe-combo），共 270 组对比，writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。`
- 问题：①“较新变体”没有参照（首批 3 个变体是 pipe-nofwd、iter-mul8、iter-mul1，这 9 个与它们互不包含，也并非都“更新”）；②“原 20 个加 10 个新生成的”口语省略；③“270 组”需读者自己算 30×9，未说明是“变体对基线”的对比（实际仿真 30×(1+9)=300 次，对比 270 组）。
- 事实核对：`results/verify/difftest2_summary.md` 为 9 个变体（pipe-earlyld、pipe-bid、pipe-nohaz、pipe-alusub、pipe-combo、iter-mul16、iter-mul32、iter-mul4、iter-mul2）× 30 程序 = 270 组变体-基线对比，writeback.out、memory.out、terminal_status、instructions 全一致、0 失配；与 §4.3“20 程序 × 3 变体 + 30 程序 × 9 变体，共 330 组”吻合（60+270）。
- 建议替换：
  > `此后又把随机差分扩展到 30 个程序（原有 20 个加新生成 10 个）和另外 9 个变体（pipe-earlyld、pipe-bid、pipe-nohaz、pipe-alusub、pipe-combo、iter-mul16、iter-mul32、iter-mul4、iter-mul2），每个变体各与基线对比一遍，共 270 组；writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。`

### B7 [MINOR] PDF 第 3 页排版 — §2.3 末句与 §2.4 第 2 段首行被两端对齐拉成“大字距”
- 位置/原文：
  - §2.3 末句（p.3 顶部一行）：“…writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。”——其中“memory.out、终止状态和指令数全部一致，0 失配（见”一行被拉开到约 2 倍字距、逐字铺满整行（PyMuPDF 把每个字识别成单独一行）；是全 12 页唯一一处严重拉伸。
  - §2.4 第 2 段首行：“逐例看 CPI 的构成（逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv，分析摘要见”也有明显拉宽（“，分析摘要见”5 字占 88 pt）。
- 原因：`p { text-align: justify; }` + 不可断行的长路径 token（`EVIDENCE_OPTIONAL/…/difftest2_summary.md`、`…/sim_cases.csv`）。可读性尚可但扎眼。与 `results/verify/v4_htmlpdf.md` L-1、`v4_pdf.md` NOTE-3 为同一处。
- 建议：样式侧给 `p` 加 `overflow-wrap: anywhere;`（或对长路径用 `<wbr>`/`word-break: break-word`），或对这两段改 `text-align: left`；若只改文字，可把路径拆成可断行片段，如“（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/ 下的 difftest2_summary.md）”，§2.4 首句改为“逐例看 CPI 的构成，逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv（分析摘要见 EVIDENCE_OPTIONAL/lab2_1/）。”后重建 PDF 目检第 3 页。

### B8 [MINOR] §2.4 第 1 段 — “4 例以非法指令终止的用例不计非法指令，HALT 计入”易被误读为“这 4 例不计入统计”
- 原文：`（总指令数 169,659；4 例以非法指令终止的用例不计非法指令，HALT 计入）`
- 问题：主语是“4 例…用例”，连读像“不计这 4 例”；本意是这 4 例中触发终止的那条非法指令不计入指令数，4 例本身仍计入 mean CPI（56 例等权）。
- 建议：`（总指令数 169,659；4 例以非法指令终止的用例中，触发终止的非法指令不计入指令数，HALT 计入）`

### B9 [MINOR] §2.4 第 2 段 — “分析摘要见 EVIDENCE_OPTIONAL/lab2_1/”在提交包（22:00 zip）里没有对应文件
- 原文：`逐例看 CPI 的构成（逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv，分析摘要见 EVIDENCE_OPTIONAL/lab2_1/），有几个现象比较直观。`
- 问题：当前 zip 的 `EVIDENCE_OPTIONAL/lab2_1/` 只有 `audit_report.md`、`audit_variants.md`、`cleanroom_repro/`、`difftest/`、`difftest2/`、`sim_pipe-fwd_vcs/`，没有 CPI 逐例分析摘要（`report/notes/lab21_case_cpi_analysis.md` 未入包）。注：22:09 的 `build_report.py` 已把这半句改为“审计摘要见 EVIDENCE_OPTIONAL/lab2_1/audit_report.md”（文件在包内，可解析），但 `audit_report.md` 是基线 RTL 审计报告，并非 CPI 分析摘要，措辞仍略偏。
- 建议（二选一）：①把 `report/notes/lab21_case_cpi_analysis.md` 收进 zip 的 `EVIDENCE_OPTIONAL/lab2_1/`，正文写“分析摘要见 EVIDENCE_OPTIONAL/lab2_1/lab21_case_cpi_analysis.md”；②不想动包就删去后半句：`逐例看 CPI 的构成（逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv），有几个现象比较直观。`

### B10 [MINOR] §2.1 与表 2.3 第 3 行 — “fn 位”与“fn2=1”不统一，fn2 未定义
- 原文（§2.1）：`Ra 不是 r31 时要把链接值 NPC 写入 Ra，fn 位本身不影响行为`；（表 2.3 第 3 行）：`objsort 在 PC=0x148 的 0x683a8001（Ra=1、Rb=26，fn2=1），golden 要求写 r1=PC+4 并跳 r26`；同表“根因”栏又写“原实现把 fn2=1 当作……”。
- 问题：正文只说“fn 位”，表里突然用未定义的“fn2”（据 `report/notes/isa_table.md`，fn2=IR[1:0]）。
- 建议：§2.1 改为 `…Ra 不是 r31 时要把链接值 NPC 写入 Ra，fn 位（IR[1:0]，表 2.3 中记作 fn2）本身不影响行为；`（表内 fn2 保留即可）。

### B11 [MINOR] 表 2.3 第 4 行 — 状语位置不当
- 原文：`内存总线监视发现多余 STORE 0x7fc8 多次，局部变量被覆盖`
- 问题：“发现多余 STORE 0x7fc8 多次”语序别扭（“多余”修饰 STORE，“多次”修饰发现）。
- 建议：`内存总线监视多次发现多余的 STORE 0x7fc8，局部变量被覆盖`

### B12 [MINOR] 表 2.3 第 2 行 — 中文句中夹用半角括号与半角逗号
- 原文：`新增 wb_hold：锁存最近一次提交写回 (idx,data)，作为永不消失的第三转发源`
- 建议：`新增 wb_hold：锁存最近一次提交写回（idx, data），作为永不消失的第三转发源`

### B13 [MINOR] 表 2.5 `pipe-nohaz` 行 — 半角括号紧贴“EX/MEM”
- 原文：`load_use_stall 置 0：消费者在 EX 冻结期间经 EX/MEM(mem_result_w) 转发在释放拍取回 load 数据`
- 问题：中文句里 `EX/MEM(mem_result_w)` 半角括号无空格，且与 §2.2“经 EX/MEM 的 mem_result_w”写法不一致。
- 建议：`load_use_stall 置 0：消费者在 EX 冻结期间经 EX/MEM 的 mem_result_w 转发，在释放拍取回 load 数据`

### B14 [MINOR] §2.5 第 1 段 — “一点多路器”搭配不当
- 原文：`去掉转发（pipe-nofwd）只省下一点多路器和 wb_hold 的触发器，面积变化不大，CPI 却涨了一截`
- 建议：`去掉转发（pipe-nofwd）只省下一些多路器和 wb_hold 的触发器，面积变化不大，CPI 却涨了一截`

### B15 [MINOR] §3.1 第 2 段 — “帧周期还要加上 CALC 等拍数”有歧义
- 原文：`一帧共 OUT_H·OUT_W·OUT_C 个输出字（out_ready 恒为 1 时每拍握手一个输出字；帧周期还要加上 CALC 等拍数）`
- 问题：“CALC 等拍数”可读成“CALC 等待拍数”或“CALC 等等的拍数”；本意是默认配置下帧周期 = EMIT 握手拍数 + CALC 拍数（1710 = 90 + 1620）。
- 建议：`（out_ready 恒为 1 时每拍握手一个输出字；默认配置下帧周期还要加上 CALC 的拍数）`

### B16 [MINOR] §3.2“输出”条目 — 全角括号里套半角括号
- 原文：`每组（同一 (oy,ox) 的 P_OC 个通道）CALC 结束后进入 EMIT，按 oc 顺序逐拍握手输出；`
- 建议：`每组（同一 oy、ox 位置的 P_OC 个输出通道）CALC 结束后进入 EMIT，按 oc 顺序逐拍握手输出；`

### B17 [MINOR] §3.2“数据流与复用”条目 — 输入读端口描述漏了 TK 变体；两处说法含糊；与其它条目重复
- 原文：`数据流与复用：整体是输出驻留（output-stationary）数据流，一组输出通道的部分和一直留在 P_OC 个 32 位累加器里，CALC 全部结束后才在 EMIT 逐拍送出；输入缓存 xmem（IN_H·IN_W·IN_C 个 8 位，默认 60 B）和权重缓存 wmem（OUT_C·K_H·K_W·IN_C 个 8 位，默认 54 B）是片上寄存器阵列，整帧常驻、按地址读出：每拍共享读一个输入值 x_val 供 P_OC 路乘法复用，权重每拍读 P_OC 路（TK 变体为 P_K×P_OC 路），同一权重在相邻空间位置间重复使用；默认配置下 CALC 与 EMIT 串行进行，OVL 变体用两组 bank 让它们重叠。`
- 问题：
  1. **事实不准（TK）**：`configs/lab2_2/P_OC3_TK2/conv_accel.v` 中 `x_val[0:P_K-1]` 每拍按抽头读 **P_K 个**输入（每个由 P_OC 路乘法共享），原文只注明“权重…（TK 变体为 P_K×P_OC 路）”；照字面读会以为 TK 每拍仍只读 1 个输入。
  2. **含糊**：`CALC 全部结束后` 未说明是该组还是全帧（应为“该组 CALC 结束后”）；`同一权重在相邻空间位置间重复使用` 说小了——权重与 (oy,ox) 无关，整帧 30 个空间位置都在复用同一权重（应写“所有空间位置”）。
  3. **重复**：xmem/wmem 的“个数+默认 60 B/54 B”与上一条“存储”完全重复；末尾 OVL 重叠与“参数化”条目（“使组 g 的 EMIT 与组 g+1 的 CALC 并行”）重复。
- 建议替换：
  > `数据流与复用：整体是输出驻留（output-stationary）数据流：一组输出通道的部分和一直留在 P_OC 个 32 位累加器里，该组 CALC 全部结束后才进入 EMIT 逐拍送出；xmem、wmem 整帧常驻、按地址读出：每拍每个抽头读一个输入值，由 P_OC 路乘法共享（默认 P_K=1 时即每拍一个 x_val）；权重每拍读 P_OC 路（TK 变体读 P_K×P_OC 路），同一权重在整帧所有空间位置上重复使用；默认配置下 CALC 与 EMIT 串行，OVL 变体用两组 bank 让两者重叠。`
  （事实不变；60 B/54 B 已在“存储”条目给出，不再重复。）

### B18 [MINOR] §3.5 第 1 段（周期模型）末句 — “在多数配置下停顿更多、周期更长”含糊
- 原文：`全部与实测值逐一吻合（反压用例 C03/C06/C07 在多数配置下停顿更多、周期更长，见各配置 sim.log；OVL 配置的 C03/C06/C07 仍是 303 拍）。`
- 问题：“多数配置”是几个、“比什么更长”都没说清；已核 `results/lab2_2/sim_*/sim.log`：除 OVL 外的 **8 个配置** C03/C06/C07 均大于模型值（如 P_OC1 1973 vs 1710、P_OC3_TK9 171 vs 150），OVL 为 303=303；另“全部与实测值逐一吻合”与括号里的“周期更长”并置，最好点明模型假设 out_ready=1。
- 建议：`全部与实测值逐一吻合（模型按 out_ready=1 计；反压用例 C03/C06/C07 在其余 8 个配置上会因停顿而比模型值更长，见各配置 sim.log；P_OC3_TK2_OVL 的 C03/C06/C07 仍是 303 拍）。`

### B19 [MINOR] 图 2-1 图注 — “装载/存储密集的编译型程序为主要 CPI 来源”术语与正文不一致、名词堆叠
- 原文：`图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）：分支密集（btest1/2）、取指未命中密集（大程序）、装载/存储密集的编译型程序为主要 CPI 来源`
- 问题：正文一律用“访存”“load/store”“编译出来的程序”，“装载/存储”“编译型程序”是孤例；整句无谓语，三项并列直接接“为主要 CPI 来源”。（btest1/2 确在 56 例中，`cases.csv` 有 `btest1.s`/`btest2.s` 及 `07-btest1/2`；归因与 `lab21_case_cpi_analysis.md` 一致。）
- 建议：`图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）：主要 CPI 来源是分支密集（btest1/2）、取指未命中密集（大程序）和访存密集的编译生成程序`

## C. NOTE（可选润色）

### C1 [NOTE] “GPDK045 typical 1.2 V、25°C”（§1）与“GPDK045 typical 1.2 V 25°C”（§2.5、§3.5）顿号不统一
- 建议：统一为 `GPDK045 typical 1.2 V、25°C`。

### C2 [NOTE] 帕累托图注星号说明不统一
- 原文：图 2-2 `…（★为前沿配置）`；图 3-4 `…（★）`
- 建议：图 3-4 改为 `…（★为前沿配置）`（或两处都简写为“（★）”）。

### C3 [NOTE] “面积-性能图”（§2.5，ASCII 连字符）与图注“面积–平均 CPI/周期”（en dash）不统一
- 原文：`在面积-性能图上近似一条平滑曲线`
- 建议：统一为 `面积–性能图`（或都改“面积与性能图”）。

### C4 [NOTE] §2.4“交叉验证与审计汇总”仍是约 600 字单段，“完全相同”与“逐位一致”同句重复
- 原文：`…逐例 cycles/instructions/CPI 与 Xcelium 完全相同（mean CPI 3.160133088038037 逐位一致，rtl_fingerprint/validation_fingerprint 一致）…`
- 建议（可选）：删“完全相同”或“逐位一致”之一（如“与 Xcelium 一致（mean CPI 3.160133088038037 逐位相同，…）”），或拆成 lab2_1 / lab2_2 两条。事实无误，不改亦可。

### C5 [NOTE] 图 3-3 图注“冻结 IF/ID/EX”缩写易读成 IF、ID、EX 三级
- 原文：`cycles 52–55 mem_stall_w=1 冻结 IF/ID/EX 并给 MEM/WB 插气泡`（22:09 的 `build_report.py` 新图注仍是“冻结 IF/ID/EX”）
- 说明：§2.2 的完整说法是冻结 IF/ID、ID/EX、EX/MEM 三个流水寄存器；图内注是“freezes the front-end (IF/ID and ID/EX)”。图注数字与波形核对无误（cycle 50 STORE 0xa→0x1008、51 LOAD、52 response=2、52–55 停顿/气泡、56 tag=2 返回 0xa 并提交；tag 1/0x555 为 I-cache 填充）。
- 建议（可选）：`冻结 IF/ID、ID/EX 两级流水寄存器并给 MEM/WB 插气泡`。

### C6 [NOTE] §3.5 末段“每拍 P_K 深的串行累加链”略拗口
- 原文：`而且每拍 P_K 深的串行累加链让时序裕量迅速变薄`
- 建议（可选）：`而且每拍内 P_K 级串行累加链让时序裕量迅速变薄`（事实与表 3.5 的 TK3 0.002 ns / TK5、TK9 0.000 ns 一致）。

### C7 [NOTE] §4.2 上一行注释“C09/C10 帧 1710 周期”偏压缩
- 原文：`make xrun                              # 期望 ALL TEST CASES PASSED (10/10)；C09/C10 帧 1710 周期`
- 建议（可选）：`…；C09/C10 帧均为 1710 周期`。

## D. 已核对、无问题（勿重复排查）

1. **新改/重点段落逐条核对**（除上文已列问题外，其余均可接受）：
   - §1 洁净室事实链：给定文件未改 + SHA-256；洁净室只覆盖提交模块、只跑公开测试（`results/lab2_*/cleanroom_repro/README.txt`：仅 xrun，无 Genus）；面积/时序未在洁净室重综合，取自提交综合且 rtl_fingerprint 一致——事实无误，仅 B1–B4 的措辞问题。
   - §3.1：卷积/互相关、8 位有符号输入、32 位精确累加、OUT_H/OUT_W 公式（U+2212 减号、向下取整）、5 种几何（STRIDE=2、PAD 0/1、通道 1/2/3/8）与 `report/notes/lab22_dse_analysis.md` 一致；`out_ready 恒为 1 时每拍握手一个输出字` 方向正确（v3 A3 已修），仅 B15 的“CALC 等拍数”。
   - §3.2：xmem 60 B（5·6·2）/wmem 54 B（3·3·3·2）= 表 3.5 的 90 个输出组、30 个空间位置；`active_c = min(P_OC, OUT_C-oc_base)` 与 notes 一致；参数化条目（P_OC 默认 1、TK 加 P_K、OVL 双 bank/`calc_active`/`emit_busy`/`full`）与 RTL/notes 一致；除 B16、B17 外无问题。
   - §3.3：9 个 DSE 配置计数 5+2+1+1=9 与表 3.5 一致；2220 组合法随机参数、120 帧、40 次复位、5 种几何 P_OC 1–4 与 §2.4/审计汇总一致。
   - §3.5 表与结论：前沿 8 项（P_OC2_TK2 未打 ★ 正确）；面积差 1,811.3 / 2,137.4 / 均值 1,974.35 / P_K=2 时 4,973.9；`390→303 = −22.3%`、`30,123.4→33,151.4 = +10.05%`；slack 2.273/0.521/0.002/0.000/0.000 与表一致；“P_K≥3 顶到 10 ns 边”与表一致；选型建议已含 P_OC3_TK9（95,090.1，+569.73%）。
   - §4.1：zip 内 `lab2_1/configs/*/rtl/` 14 组均 9 个 .v（含 pipe-nofwd）、`lab2_2/configs/` 9 组 conv_accel.v；`EVIDENCE_OPTIONAL/lab2_1/{audit_report.md,audit_variants.md,cleanroom_repro,difftest,difftest2,sim_pipe-fwd_vcs}`、`lab2_2/{audit_report.md,audit_variants.md,cleanroom_repro,vcs_check}`、`waveforms/`、`report_assets/` 均在包内；`manifest.json` 的 `pending=[]` 与“本次为 0 项”一致。
   - §4.2 基础命令：`make xrun` 注释与 `run_tests.py:290-291,297` 实际打印顺序一致（`ALL TEST CASES PASSED (56/56)` → `Mean CPI (56 equally weighted cases): 3.160133088`）；`RUN=$(ls -t build/sim/xrun | head -1)` + `$RUN/summary.json` 与 `run_tests.py` 输出目录 `<name>_<stamp>_<hex>/summary.json` 对得上；`make dse SIM_SUMMARY=… DSE_ARGS='--name pipe-fwd'` 与 `dse.py` 参数、repro_guide 一致；`~/ai-design-2026/lab2/lab2_1` 路径正确。仅 A1/A2、C7 需改。
   - 表 2.5 `iter-mul2` 行“其余同 iter-mul1”：diff 实测两配置仅 `MUL_BITS 1→2`（`ex_stage.v` 与 `pipeline.v` 各 1 行）不同，说法正确。
   - 图注 3-1/3-2/3-3：`0x34E=846`、`0x3AC=940`、握手沿 1973、窗口 1945–2004；05-loop 21–60、每 4 拍 taken、0x10→0x4、2 拍惩罚；12-copy 47–56、cycle 50 STORE 0xa→0x1008、51 BUS_LOAD、52 response=2、52–55 冻结/气泡、56 tag=2 返回 0xa、tag 1/0x555 I-cache 填充——与 `results/vcd/README.txt`、`results/lab2_2/vcs_check/README.txt`、`v3_wavecheck.md` 一致；新加的“（mem_stall_w=1 等待 store 被接受）”与 N1 一致。
2. **数字与正文引用**：mean CPI 3.160133088（3.160133088038037）、总指令 169,659、39→40→47→48→56（+17）、`40,115 / 30,078`、`500 条 bne`、ρ=0.997、1,811.3/2,137.4/4,973.9/1974、82%（81.93%）、−22.3%、+10%、270=30×9、330=60+270、150.0/1710/1170/630/690 等全部与 `results/`、`report/notes/` 及既有数值审计一致；表 2.5/3.5 数值沿用既有多轮逐格重算（`report_numbers_audit.md`、`v3_numbers.md`、`v3_crosscheck.md`），本轮抽查 Δ/前沿/★ 与正文一致。
3. **术语统一（v3 遗留已修）**：`卷积核` 0 处（全改 `卷积加速核` 7 处）；`mem_stall_w` 5/5（无 `mem_stall` 裸名）；`Ra≠r31` 2/2；`裕量` 3/3（`余量` 0）；`STRIDE` 6/6（无小写 stride）；`load-use` 6/6；`、以及` 0 处；全角括号嵌套 0 处。
4. **其它**：`iter-mul2` 行 34 拍、`iter-mul1` 66 拍等与 `64/MUL_BITS+2` 规律一致；`serial` 被 `iter-mul8` 支配且面积高于 `iter-mul1/2/4/8` 与表一致；`pipe-combo` 支配 earlyld/bid/nohaz、与 alusub 互不支配（alusub 面积更低）与表 2.5 的 ★/前沿列表一致；`lab2_2` 审计 4 MINOR/6 NOTE 与 `audit_variants.md`（V1–V6 + 继承 NOTE）一致。

## E. 总体评价

**Verdict：PASS WITH FIXES。** 文字本身干净：括号引号全配对（`（176/）176`、`(26/)26`、`“2/”2`、`[19/]19`、`{1/}1`、`⌈4/⌉4`）、无实体泄漏、无模板残留、无双标点、无缺空格、无重复字/整句重复；事实与数字和产物、表格、图注三方一致；口吻与细节明确是学生小组实作报告，不是生成腔。需要处理的是 **3 处 MAJOR 局部改写（A1–A3）** 和 **19 处 MINOR（B1–B19，多为一句替换）**；C 组为可选。修复落点：`report/build_report.py` 中对应字符串（本次 B 组除 B9 旧句外都能逐字搜到）→ 重建 HTML/PDF/zip；重建时注意 `build_report.py` 已有两处未渲染改动（见开头“版本状态提醒”）。修完 A1–A3 与 B 组即可视为 clean pass。
