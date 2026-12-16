# Wave-4 HTML/PDF 终稿审计（lab2_report.html ↔ Lab2_Report_team12.pdf）

- 审计日期：2026-12-16（wave-4，终稿）
- 审计范围：仅 `report/lab2_report.html` 与 `report/Lab2_Report_team12.pdf`（外加只读查看 `report/assets/*`、`report/build_report.py` 以核对页脚/资源来源）
- 工具：Python 3.14.4（stdlib `html.parser` / `difflib` / `collections.Counter`）、PyMuPDF 1.27.2.3（`fitz`）
- 写入范围：仅本文件 `results/verify/v4_htmlpdf.md`；未修改任何其他文件，未执行 git

## 0. 目标文件完整性

| 文件 | 大小 (B) | SHA-256 | 与任务给定值 |
|---|---|---|---|
| `report/lab2_report.html` | 41,473 | `78ab15e565f484dfa1e5c0653b5aa5fe62ad99333828bab9e47048c8d768f587` | 一致 |
| `report/Lab2_Report_team12.pdf` | 1,985,546 | `7a8b05ff5bac3ceacabcff544ebfdade970074d2e485d8ec70c85b115bfdd31d` | 一致 |

PDF：12 页，A4（594.96 × 841.92 pt），无加密，元数据 title = `Lab 2 实验报告（第 12 组）`（与 HTML `<title>` 一致）、author = `第 12 组 (Team 12)`、creator = `report/build_report.py`。

## 1. 结论（Verdict）

**PASS** —— 6 项检查全部通过；无 BLOCKER，无 MAJOR。

- HTML 结构合法、标签完全平衡；3 张表列/行数全部符合要求；6 张图与 6 条图注一一对应且编号连续唯一；无模板残留/占位符。
- HTML↔PDF 文本奇偶校验（parity）为**严格子序列包含**：HTML 可见正文（去空白后 15,730 字符）**0 字符缺失**；PDF 仅多出 ①每页 12 条页脚 `第 N 页 / 共 12 页`（由 `build_report.py::stamp_pdf()` 盖印，HTML 中本就不存在）与 ②第 5 页表格续页重复的 `<thead>` 表头 41 字符（`thead{display:table-header-group}` 的预期行为）。字符级 SequenceMatcher 相似度 **0.998698**，Token 级相似度 **0.998311**，唯一的非 equal opcode 就是这次 41 字符表头重复插入。
- CSS 规则（`table.dse` fixed 布局、`td.cfg` nowrap、`th` 8pt、`thead` 分组重复、`tr` 不跨页）均生效；表头 `<br/>` 均按真实换行渲染且无裁剪/重叠。
- §4.2 `<pre>` 全部 15 行命令/注释在 PDF 文本中逐行原样存在，实体正确解码为 `<cfg>`、`<sim>/<run>/`、`$RUN`，无 `&lt;`/`&gt;` 残留，无断角括号。
- 陈旧字符串扫描在两个文件中均为 0 命中（`PENDING` 1 处为正文有意措辞，`1.68` 仅出现在 `71.68%` 内）。
- 内部交叉引用仅 1 处 `§2.2`，对应标题存在。

**问题按严重度**：BLOCKER 0 / MAJOR 0 / LOW 2（均为排版/可读性层面，不影响内容与数据）/ INFO 6。

## 2. 问题清单（按严重度）

### BLOCKER
- 无。

### MAJOR
- 无。

### LOW

**L-1（版面·排版）PDF 第 3 页出现一行被过度拉伸的 CJK 两端对齐行**
- 位置：PDF p3，y≈62.4–76.3 pt，内容 `memory.out、终止状态和指令数全部一致，0 失配（见`（紧接其后的下一行是 `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md）。`）。
- 证据：该行 24 个字形的基线同为 y=73.5，x 从 39.75 铺到 555.73（满行宽），字距 24 pt / 字宽 10.5 pt，字间空隙约 13.5 pt（≈1.3 倍字宽）；共 18 个 >4 pt 的字间空隙，最大 13.5 pt。原因：下一词 `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md` 是 55 字符不可断长 token，被迫提前换行，上一行经 `p{text-align:justify}` 的 CJK 字符间拉伸被撑满整行。
- 同类次强：PDF p3 y≈208 行 `逐例看 CPI 的构成（逐例数据见 lab2_1/configs/pipe-fwd/sim_cases.csv ，分析摘要见` 有 15 个 5.1 pt 字距（较明显但尚可接受）。其余页面正文行无 >4 pt 异常字距。
- 影响：纯视觉观感（字被拉得很开），文字顺序、内容、可提取性完全正常；不影响 parity，不影响数据。若后续再出终稿，可对长路径加 `word-break:break-all`/零宽断点，或对 `p` 改用 `text-align:left`/`inter-character` 以外策略消除该行。

**L-2（可读性·复制粘贴）§4.2 `<pre>` 中长注释行被 `pre-wrap` 折行，续行不以 `#` 开头**
- 位置：PDF p11 `<pre>` 框内（框体 y=386.2–651.0，未跨页）。
- 证据（PyMuPDF 行坐标）：`# lab2_1：…{…wb_stage}.v`（x 到 546.5）软折到下一行 `（给定支持模块与测试不变）`（x=47.2 起）；`make xrun … # 期望 ALL TEST CASES PASSED (56/56)，随后一行 Mean CPI (56 equally`（x 到 546.9）软折到 `weighted cases): 3.160133088`（x=47.2 起）。两条原始 HTML 均各为**单行**，折行由 `white-space:pre-wrap` 触发。
- 影响：所有**命令本身**（`ssh`、`source`、`cd`、`make xrun`、`RUN=$(…)`、`make dse …`）都完整落在各自单行内未被拆断；仅注释尾部折行。若有人从 PDF 直接复制这两条带注释的整行，续行会变成非注释文本（如 `weighted` 会被 shell 当命令）。可接受，建议知悉；不影响正确执行命令本体。

### INFO

**I-1（表 3 colgroup 宽度和）** lab2_2 DSE 表 `<colgroup>` 的 13 个 `<col>` 宽度百分比之和为 **100.5%**（13.5+23.5+8.5+4.6+6.2+5+4.2+4.2+4.2+6.2+6.7+6.7+7），非 100.0%。实测 PDF p9 列边界 x=39.8/108.7/229.5/273.0/296.2/328.5/354.0/375.7/396.7/418.5/450.7/484.5/519.0/555.0，折算占比 13.37/23.45/8.44/4.50/6.27/4.95/4.21/4.08/4.23/6.25/6.56/6.70/6.99 = 100.0%，即浏览器按比例归一化到 100%，右边界 555.0 对齐内容区右缘（555.3），无溢出、无破版。lab2_1 DSE 表（表 2）10 列之和恰为 100.0%。

**I-2（表 2 cfg 列余量偏紧）** `td.cfg{white-space:nowrap}` 生效后，PDF p4 第 1 列（右边界 x=93.7）内最长的 `pipe-earlyld`（Consolas-Bold 7.6pt）右缘 x=92.88，距列线仅 **0.8 pt**；全部 cfg 单元格均未越线（表 3 最长的 `P_OC3_TK2_OVL` 右缘 97.05 < 列线 108.7，余量 11.6 pt）。当前渲染正常，仅提示换字体/渲染器时余量极小。

**I-3（页脚字体未嵌入）** 页脚由 `build_report.py::stamp_pdf()` 在 Chrome 无头打印（`--no-pdf-header-footer`）之后用 PyMuPDF `insert_textbox(fontsize=7.5, fontname="china-s", color=(0.45,0.45,0.45), align=1)` 盖印：字体为内置标准 CJK 字体 `Heiti`（`china-s`，未嵌入），7.5 pt，#737373，水平居中于 x=297.5（页面宽中点），y=810.2–819.2（位于 16 mm 下边距带内，属有意设计；正文 16 mm 内容框下界为 796.6）。MuPDF 下渲染与文本提取均正常。正文字体（MicrosoftYaHei / -Bold、Consolas / -Bold、CambriaMath、NSimSun）均为嵌入子集。极少数无 Adobe-GB1 资源的 PDF 阅读器上未嵌入 CJK 页脚字体可能有替换风险，仅提示。

**I-4（表格结构小差异）** §2.3 迭代表（表 1）为 5 列 × 5 行（1 行 `<th>` 表头 + 4 行 `<td>`，每行 5 格），未使用 `<thead>`/`<tbody>`/`<colgroup>`（隐式 tbody），不加 `class="dse"`；渲染正常（占满 PDF p2 中部，整表未跨页）。需求只对两张 DSE 表要求 `thead`/`colgroup`，故不构成缺陷；仅记录与另两表写法不一致。

**I-5（img 缺 alt）** 6 个 `<img>` 均只有 `src` 与 `style="width:…%"`，无 `alt`。按任务说明 alt 为可选（optional），不计缺陷；如需无障碍可补。

**I-6（PDF 图片嵌入方式）** 6 张图均以原始像素尺寸、FlateDecode 无损嵌入（1350×840、1230×780、2550×1729、2400×1187、2400×1812、1230×780，与 `report/assets/*.png` 逐张一致），抽样各有 72–178 种颜色，非空白图；PDF 体积 1.99 MB 主要来自 4 张波形/散点 PNG 的无损嵌入。

---

## 3. 逐项检查证据

### 检查 1：HTML 结构合法性 — PASS

- 文件以 `<!DOCTYPE html>` 开头，`<html lang='zh-CN'>`，`<meta charset='utf-8'>`，无 `<script>`/`<link>`/`<iframe>`/`http(s)://`/`url(`/内联事件，无 HTML 注释。
- 标签平衡：`html.parser` 全量喂入，结束标签错配列表 `[]`，EOF 时未闭合栈 `[]`（0 错误）。
- 表格（共 3 张，均无 `colspan`/`rowspan`）：

| 表 | 位置 | 列数（colgroup） | 表头行 | 数据行 | 总行数 | 每行 td 数 | 判定 |
|---|---|---|---|---|---|---|---|
| 表 1 | §2.3 迭代记录 | 5（无 colgroup） | 1 行 × 5 `<th>` | 4 | 5 | 5 | 5×5 ✓ |
| 表 2 | §2.5 lab2_1 DSE `class="dse"` | 10（colgroup 10 个 `<col>`，和 100.0%） | 1 行 × 10 `<th>` | 14 | 15（含 thead） | 10 | 10×15 ✓ |
| 表 3 | §3.5 lab2_2 DSE `class="dse"` | 13（colgroup 13 个 `<col>`，和 100.5%，见 I-1） | 1 行 × 13 `<th>` | 9 | 10（含 thead） | 13 | 13×10 ✓ |

  - 表 2 行名（14）：pipe-combo、pipe-earlyld、pipe-bid、pipe-nohaz、pipe-alusub、pipe-fwd、iter-mul32、iter-mul16、pipe-nofwd、iter-mul8、iter-mul4、serial、iter-mul2、iter-mul1。
  - 表 3 行名（9）：P_OC3_TK9、P_OC3_TK5、P_OC3_TK3、P_OC3_TK2_OVL、P_OC3_TK2、P_OC3、P_OC2_TK2、P_OC2、P_OC1。
- 图片与图注（`<figure>` 6 个，每个恰含 1 个 `<img>` + 1 个 `<figcaption>`）：

| # | img src | 磁盘存在/大小 | style width | PDF 页/渲染宽度占比 | 图注 |
|---|---|---|---|---|---|
| 1 | `assets/fig_lab21_cpi_cases.png` | 存在 76,108 B | width:85% | p3 / 84.9% | 图 2-1 基线 pipe-fwd 每例 CPI（最高的 24 例）… |
| 2 | `assets/fig_lab21_pareto.png` | 存在 79,521 B | width:78% | p5 / 77.9% | 图 2-2 lab2_1 面积–平均 CPI 散点与帕累托前沿… |
| 3 | `assets/lab22_wave_C03.png` | 存在 478,083 B | width:95% | p7 / 95.1% | 图 3-1 卷积加速核 C03 波形… |
| 4 | `assets/wave_lab21_branch.png` | 存在 288,173 B | width:92% | p8（上） / 91.9% | 图 3-2 lab2_1 波形（05-loop…） |
| 5 | `assets/wave_lab21_mem.png` | 存在 498,417 B | width:92% | p8（下） / 91.9% | 图 3-3 lab2_1 波形（12-copy…） |
| 6 | `assets/fig_lab22_pareto.png` | 存在 84,984 B | width:78% | p10 / 77.9% | 图 3-4 lab2_2 面积–平均周期散点与帕累托前沿（★） |

  - 6 个 src 全部存在且非空；6 个均带 `style="width:NN%"`；均无 `alt`（可选，见 I-5）；`report/assets/` 内恰为这 6 个文件，无未引用资源。
  - 图注编号 2-1、2-2、3-1、3-2、3-3、3-4 唯一、连续、无重复；每张图与其图注在 PDF 同页相邻（图 bbox 下缘 → 图注上缘间距 7–9 pt），无图注跨页/图文分离。
- 未解析模板/异常值：`{{`、`}}`、`{name}`、`${…}`、`%(…)s`、`[图缺失]`、`None`、`nan`、`NaN`、`undefined` 均 0 命中（详见检查 4）。

### 检查 2：HTML ↔ PDF 文本奇偶校验 — PASS（完全一致 + 预期增量）

方法：`html.parser` 取 `<head>/<style>/<title>/<script>` 之外的可见文本（块级元素与 `<br/>` 视作分隔、实体解码）→ 去全部空白得 H（15,730 字符 / 9,460 token）；PyMuPDF `page.get_text()` 合并 12 页，先用正则剥离 `第\s*\d+\s*页\s*/\s*共\s*12\s*页` 页脚 → 去空白得 P（15,771 字符 / 9,490 token）。

- **字符多重集**：`Counter(H) - Counter(P)` = **空（0 字符缺失）**；`Counter(P) - Counter(H)` = 41 字符：`配置微架构说明面积µm²单元数最差裕量ns时序平均CPI面积ΔCPIΔPareto`。
- **序列比对**（`difflib.SequenceMatcher(autojunk=False)`）：字符级 ratio = **0.998698**，非 equal opcode 仅 1 个：
  - `insert`：P[6998:7039] 插入上述 41 字符，位置在表 2 第 4 页末行 `…58.13%`（serial）之后、`iter-mul2` 之前；该 41 字符与表 2 `<thead>` 去标签文本**逐字符相等** → 即第 5 页续页重复表头（`thead{display:table-header-group}`）。
- **Token 比对**（`[A-Za-z0-9_]+ | 单个 CJK 字 | 其它非空白字符`）：ratio = **0.998311**，非 equal opcode 仅 1 个 `replace`：H 端 `'iter'` 1 token ↔ P 端 31 token（上述 41 字符表头 + PyMuPDF 将相邻文本段 `Pareto` 与 `iter-mul2` 行首 `iter` 合并提取为 `Paretoiter`，属提取器 token 边界合并，非内容缺失/多余）。
- **双向缺失结论**：HTML→PDF 无任何缺失（标题、元信息行、全部段落、列表项、3 张表全部单元格、6 条图注、`<pre>` 与 note 全部字符均在）；PDF→HTML 仅多出：① 12 条页码页脚（HTML 无页脚标记与 CSS，见检查 3）；② 1 次表格续页表头重复（HTML 内容在 PDF 中的预期重放）。**除此之外无任何 PDF-only 文本**。
- 其他：PDF 文本中无 `&lt;`/`&gt;`/`&amp;`/`&#…;` 实体残留；无 U+FFFD/□ 替换符；无被截断的省略号块；逐页文本量 p1–p12 = 2156/2247/1669/1941/1289/2183/700/459/1455/1343/2226/491 字符。p3 上单字成行的“竖排观感”只是两端对齐拉伸行在 PyMuPDF 按行分组时的表现（各字基线同为 y=73.5），不是竖排错版（详见 L-1）。

### 检查 3：CSS 规则与页眉/页脚 — PASS

- `table.dse { table-layout:fixed; font-size:8.3pt; }` ✓（固定布局生效：p4/p9 列线等分严格对应 colgroup 百分比）
- `table.dse th, table.dse td { padding:2.5px 3px; word-break:break-word; }` ✓；`table.dse th { font-size:8pt; }` ✓（实测 p4/p9 表头 span 均为 MicrosoftYaHei-Bold 8.0 pt）；全局 `th { background:#dce9f7; color:#0b3d6e; }` ✓
- `table.dse td.cfg { white-space:nowrap; font-family:Consolas,monospace; font-size:7.6pt; }` ✓（p4/p9 首列均为 Consolas-Bold 7.6 pt 单行，未折行、未越列线，见 I-2）
- `table.dse td.num { font-size:8.1pt; }`、`.small`、`.note`、`figure`/`figcaption`（9 pt）、`pre`（Consolas 8.6 pt + `white-space:pre-wrap` + `page-break-inside:avoid`）均按预期渲染（note 黄底 rect y=660–708 + 左侧 4px 橙条；pre 灰底 rect y=386.2–651.0 完整落在 p11 单页）。
- `thead { display:table-header-group; }` ✓：表 2 跨 p4→p5，p5 顶部重放表头（检查 2 的 41 字符插入即此）；`tr { page-break-inside:avoid; }` ✓：无跨页拆行（p4 末行 serial 完整、p5 起 iter-mul2）。表 3 整表在 p9 单页，表 1 整表在 p2 单页。
- **表头 `<br/>` 处理**：表 2 表头 3 处 `<br/>`（`面积<br/>µm²`、`最差裕量<br/>ns`、`平均<br/>CPI`）、表 3 表头 6 处（`面积<br/>µm²`、`最差裕量<br/>ns`、`C09<br/>f1`、`C10<br/>f1`、`C10<br/>f2`、`平均<br/>周期`）。PDF 中均渲染为同格内真实换行：`面积`/`µm²`（y≈169.3/182.0）、`最差裕`/`量`/`ns`（y≈169.3/182.0/194.0，因列出宽度额外软折一行但仍在表头格内）、`C09`/`f1` 等（y≈142.3/154.3）；全部表头文字可提取、无裁剪、无与数据行重叠（全文档 span 两两重叠检测 0 命中）。
- **页脚**：HTML 无页脚元素与页脚 CSS；PDF 页脚为 `build_report.py::stamp_pdf()` 在 Chrome 打印（`--no-pdf-header-footer`，不产生浏览器默认页眉页脚）之后用 PyMuPDF `insert_textbox(fitz.Rect(60, h-32, w-60, h-14), footer, fontsize=7.5, fontname="china-s", color=(0.45,0.45,0.45), align=1)` 盖印。12 页全部为 `第 N 页 / 共 12 页`（N=1..12），Heiti 7.5 pt #737373，居中 x=297.5，y=810.2–819.2。全文档“越出 16mm 内容框”的文本 span 恰为这 12 条页脚（有意置于下边距带），无其他越界文本；正文/表格/图片均未超出内容框（x∈[39.7,555.7]，图纸描边最大 x=555.7）。

### 检查 4：陈旧字符串/占位符扫描 — PASS（0 真命中）

对 HTML 全文与 PDF 全文分别扫描（结果一致）：

| 模式 | HTML | PDF | 说明 |
|---|---|---|---|
| `teamXX` | 0 | 0 | — |
| `待补` | 0 | 0 | — |
| `1.68` | 1 | 1 | 仅出现在 `71.68%`（表 2 iter-mul2 行 CPI Δ 单元格），无独立 `1.68` |
| `自定义变体` | 0 | 0 | — |
| `results/verify` | 0 | 0 | — |
| `report/notes` | 0 | 0 | — |
| `results/lab2` | 0 | 0 | — |
| `None` | 0 | 0 | — |
| `nan` / `NaN` | 0 | 0 | 大小写分别查，均 0 |
| `TODO` | 0 | 0 | — |
| `TBD` | 0 | 0 | — |
| `**` | 0 | 0 | 可见文本无 markdown 残留；反引号 `` ` ``、`##` 亦 0 |
| `[图缺失]` | 0 | 0 | — |
| `undefined` | 0 | 0 | 附加检查 |
| `PENDING` | 1 | 1 | **有意正文**：§4.1 “并内置缺失项（PENDING）清单，本次为 0 项”，非未解析占位符 |

另：可见文本无 `&nbsp;`、`&amp;`、`||`、`~~`、反斜杠转义等残留；`&lt;`/`&gt;` 实体共 8/6 处，全部位于预期位置并在 PDF 中正确解码（见检查 5）。

### 检查 5：§4.2 `<pre>` 块与命令行的 PDF 渲染 — PASS

- 版式：`<pre>` 位于 p11，灰底框（fill #f5f7fa，border #d0d7de，x=39.8–555.7，y=386.2–651.0），未跨页；文本行 x∈[47.2, 546.9]，全部在框内；等宽 Consolas 8.6 pt（CJK 字符回退 NSimSun/Consolas 混排，不影响内容）。
- 逐行核对：HTML `<pre>` 15 条非空行在 PDF 去空白文本中**逐行 100% 命中**；整块去空白串在 PDF 文本中为**连续完整子串**（True）。
- 实体/特殊字符渲染（PDF 文本实测，均已正确解码，无 `&lt;`/`&gt;` 残留、无断角括号）：
  - `# 其它配置：把提交包 lab2_1/configs/<cfg>/rtl/ 下的整套 9 个 .v 备份后覆盖 verilog/，再重复上面两步` → `<cfg>` 正常；
  - `# 其它配置：把提交包 lab2_2/configs/<cfg>/conv_accel.v 覆盖 src/conv_accel.v 后重复上面两步` → `<cfg>` 正常；
  - 注意框：`…（lab2_1 每次运行写入独立的 build/sim/<sim>/<run>/ 目录）…` → `<sim>/<run>/` 正常；
  - §2.1 正文与 §4.1 列表：`sext21(IR[20:0])<<2`（`<<` 正常）、`lab2_1/configs/<cfg>/`、`lab2_2/configs/<cfg>/` 正常。
  - 计数（HTML / PDF 完全一致）：`<cfg>` 4/4、`<sim>/<run>/` 1/1、`$RUN` 1/1、`configs/<cfg>/` 4/4、`+case=` 1/1。
- 实际命令行（PDF 文本原样）：

```
ssh -p 11136 s2400012891@10.129.70.17
source /etc/profile.d/eda.sh          # 提供 xrun / VCS(可用 license) / Genus / python3
cd ~/ai-design-2026/lab2/lab2_1
make xrun                              # 期望 ALL TEST CASES PASSED (56/56)，随后一行 Mean CPI (56 equally
weighted cases): 3.160133088
RUN=$(ls -t build/sim/xrun | head -1)     # 取本次生成的最新运行目录名
make dse SIM_SUMMARY=build/sim/xrun/$RUN/summary.json DSE_ARGS='--name pipe-fwd'
cd ~/ai-design-2026/lab2/lab2_2
make xrun                              # 期望 ALL TEST CASES PASSED (10/10)；C09/C10 帧 1710 周期
make dse DSE_ARGS='--name P_OC1'
```

  - 6 条可执行命令（`ssh`、`source`、`cd ×2`、`make xrun ×2`、`RUN=…`、`make dse ×2`）均各占一行、未被折行拆断；`$RUN` 未被 shell/模板替换为其他文本；`DSE_ARGS='--name pipe-fwd'`、`DSE_ARGS='--name P_OC1'` 引号与内容完整；`~/ai-design-2026/...`、`{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v` 完整。
  - 折行仅发生在两条注释行（见 L-2）。

### 检查 6：内部章节引用 — PASS

- HTML 正文中 `§` 引用共 1 处：§3.4 第 2 段 “对应 §2.2 里的机制说明” → 标题 `2.2 微架构（基线 pipe-fwd）` 存在。
- “第 x.y 节”形式引用：0 处；`href=` / `id=` 锚点：0 处（无失效链接）。
- “README 第 2 节”为外部 README 引用，不属内部标题引用。
- 标题序列完整有序：`1` → `2` → `2.1–2.5` → `3` → `3.1–3.5` → `4` → `4.1–4.3`，共 17 个标题（h1×1、h2×4、h3×12），PDF 中逐一存在且无孤行标题（每个 h2/h3 后均有正文；`page-break-after:avoid` 生效：p6 顶部为 `3. lab2_2…` 与 `3.1`，p11 顶部为 `4. 交付物…` + `4.1`，p9 顶部为 `3.5`）。

## 4. 复现方法备注（只读）

- 全部检查均以 stdin 管道内联 Python 完成，未在工作区写入临时脚本/中间文件；未修改 `report/` 下任何文件；未运行 git 命令。
- 文本奇偶校验的归一化仅去除空白符（PDF 侧先剥离页脚行），不做字符替换；双向差集同时用 `Counter`（内容有无）与 `SequenceMatcher`（顺序/位置）验证，两者结论一致。
