# wave-6 FINAL 文字终校 + 严格评审（v6_prose）— `report/lab2_report.html` / `report/Lab2_Report_team12.pdf` / `submission/Lab2_Report_team12.zip`

- **对象（哈希已校验，与任务一致）**：
  - `report/lab2_report.html`：SHA-256 `a4e04f6ba1d52c72ed09f44aefe2375c52940f547f9a16e9b287829a337ff816`，43,023 B，mtime 22:29:26。
  - `report/Lab2_Report_team12.pdf`：SHA-256 `0ccd5c85d861b2e6cb539e2e415be418313d5071a7d731bfb5e6a0411d99795e`，1,952,756 B，mtime 22:29:28，12 页；zip 内 PDF 同哈希。
  - `submission/Lab2_Report_team12.zip`：SHA-256 `6ef02669ab69693fbb2cdfa542071e32dce38a451ddd39159b369db632fd5f0e`，4,132,673 B，399 文件，与 `submission/Lab2_Report_team12/` 逐文件哈希一致（0 缺失 / 0 多余）。
- **模式**：只读；只写本文件；未运行 git；未改动任何其它工作区文件。
- **对照基线**：与 `results/verify/v5_repro_zip/extracted/Lab2_Report_team12/Lab2_Report_team12.pdf`（`777d9b17…`，即 v5 审读的 22:15 版）逐页文本 diff：全部差异只有预期的 5 处（§2.1 fn 句、根因表第 3 行两处 fn2→低位功能码、§2.3 路径改写 + §2.4 pipe-nohaz 短语、§3.5 第二段与反压句、p11 删 iter-mul* 注释行；另全文由两端对齐改为左对齐，旧版抽取文本中全角标点前被拉开的空格全部消失），**无其它未预期增删**。`build_report.py`（22:27）已含全部最终措辞，与 HTML 一致。

## 1. 结论摘要

- **Overall verdict：PASS — 0 BLOCKER / 0 MAJOR / 0 MINOR。**
- v5_prose 的 3 项 MINOR（M1/M2/M3）与 v5_claims 的 1 项 MINOR（F1）在最终 HTML/PDF 逐项复验均已修好；无新增问题。
- 全文无错字/病句/重复/实体泄漏/双标点/AI 味标记/陈旧串；HTML↔PDF 逐字一致（差 41 字 = p.4→5 表 2.5 续页重复表头）；两张 DSE 表数值与 Pareto ★ 由 submission 原始 JSON/txt 重算全部吻合。

## 2. v5 遗留项逐项复验（M1/M2/M3 + F1）

| 项 | 状态 | 复验证据（最终版） |
|---|---|---|
| **M1**（v5 B7）p.3 拉伸行 | ✅ 已修 | HTML 第 7 行 `p { margin:5px 0; text-align:left; overflow-wrap:anywhere; }`。PDF p.3 §2.3 末句：`writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见`（x0=39.8→**x1=378.0**，未铺满 555.5），下一行 `EVIDENCE_OPTIONAL/lab2_1/difftest2/ 下的 difftest2_summary.md）。`（x1=396.8）。全 12 页字形坐标扫描：正文汉字步进 >1.45× 字号的行 **0**（唯一命中为 p.9 表 3.5 表头"单元数最差裕量"跨列排布，非正文）；CJK 行内相邻字形间隙 >2.2× 字号 **0** 处（连 v5 N2 的 p.10 冒号拉伸也一并消失）。p.3 渲染图目检：左对齐、行尾自然、无拉宽。 |
| **M2** 冗余 iter-mul* 注释行 | ✅ 已修 | §4.2 `<pre>` 现为 16 非空行（原 17 行），`# （iter-mul* 还需同步 ex_stage.v 的 MUL_BITS 与 pipeline.v 的实例化覆盖）` 整行已删；HTML/PDF 中 `iter-mul* 还需`、`还需同步` 均 0 次。删行后上下文自洽：lab2_1 段以"先备份…覆盖…再依次重新执行 make xrun、RUN=… 与 make dse（--name 改为 <cfg>）"收束，无悬空指代。p.11 单块渲染 16 行 1:1 不折行（最长行 x1=503.1 < 内容右边界 555.5）。 |
| **M3**（v5 B10）§2.1/根因表措辞 | ✅ 已修 | §2.1：`…目标取 Rb 寄存器值，Ra 不是 r31 时要把链接值 NPC 写入 Ra，fn 位本身不影响行为；BR/BSR 同样在 Ra≠r31 时写链接。`（与 RTL 一致：`id_stage.v` 的 `BR_INST, BSR_INST` 与 `JSR_GRP` 均 `dest_we=(ra != ZERO_REG)`；`ex_stage.v` `link_inst = BSR \|\| BR \|\| is_jsr_grp`）。根因表第 3 行两处均用"低位功能码=1"：`…0x683a8001（Ra=1、Rb=26，低位功能码=1）…`、`原实现把低位功能码=1 当作“不写链接”的 ret…`（与 `sys_defs.vh` `JSR_INST=2'h1`、`id_stage.v` `jsr_fn=if_id_IR[1:0]` 吻合）。HTML/PDF 中 `表 2.3`/`表2.3`/`fn2`/`含 IR[1:0]` 均 **0**；全文无任何"表 x.y"悬空引用。 |
| **F1**（v5_claims）§3.5 反压句 | ✅ 已修 | 现文：`全部与实测值逐一吻合（模型按 out_ready=1 计；反压用例 C03/C06/C07 在其余 8 个配置上的多数帧会因停顿而比模型值更长，C07 帧 2 无停顿、等于模型值，见各配置 sim.log；P_OC3_TK2_OVL 的 C03/C06/C07 仍是 303 拍）。` 复核：8 个非 OVL 配置 C03 f1/f2、C06 f1/f2、C07 f1 均长于模型值（5/6 帧="多数帧"），C07 帧 2 全部等于模型值（抽检 P_OC1 `sim.log`：`C07 frame 1: 1973 cycles`、`C07 frame 2: 1710 cycles` = 模型 1710；C03/C06 两帧均 1973）；OVL 的 C03/C06/C07 为 303/303/303（`frame_cycles.txt`）。 |

## 3. 全文硬指标（最终版 HTML + PDF）

| 项目 | 结果 |
|---|---|
| 括号/引号配对 | HTML 可见文本与 PDF 完全一致：`（`/`）` **190/190**、`(`/`)` **21/21**、`“`/`”` **2/2**、`[`/`]` **19/19**、`{`/`}` **0/0**、`⌈`/`⌉` **6/6**、`‘’`/`《》` 0。全部配对（`[` 较 v5 少 1 对 = 删去的 IR[1:0]）。代码块占 `（`4/4、`(`5/5；纯正文 `（`186/186、`(`16/16。 |
| HTML 实体 | 源中 `&lt;`×10、`&gt;`×8 均正确解码为 `<cfg>`/`<sim>`/`<run>` 等；可见文本与 PDF 中 `&lt;`/`&gt;`/`&amp;`/`&quot;`/`&#`/`&nbsp;`/`{{`/`}}` 均 0。 |
| 模板/空值残留 | 可见文本与 PDF：`None`/`nan`/`NaN`/`TODO`/`TBD`/`%s`/`%d`/`{`/`}` 0；`PENDING` ×1（"并内置缺失项（PENDING）清单，本次为 0 项"，与 `manifest.json` `pending=[]` 一致）。 |
| 陈旧串（任务点名） | `teamXX` 0、`待补` 0、`1.68` 仅 1 处且在 `71.68%` 内、`results/verify` 0、`report/notes` 0、`fn2` 0、`表 2.3` 0、`iter-mul* 还需` 0（HTML 源与 PDF 文本双查）。 |
| 双标点/重复 | `，。`/`。。`/`，，`/`；；`/`：：`/`（，`/`，）` 等 16 种组合均 0；无"的的/了了/是是/在在"等；无重复句（仅应重复处：表头行、"洁净室复现 10/10"跨节平行汇总）；无连续双空格（仅表格空单元格）；无"的，…，的，"式叠用。 |
| 中英间距/标点 | 正文无"汉字紧贴拉丁/数字"（0 处）；无半角 `,` `;` `:` 紧邻汉字（0 处）；无全角括号嵌套。 |
| AI 味/破折号 | 首先/其次/综上/综上所述/值得注意/而是/而非/`——`/`—`(em dash) 均 **0**；`最后` ×4 全为流程/时间义（最后确认了 4 个根因、最后一个输出握手沿、最后一拍握手后、最后在 P_OC=3…）；`不是` ×1（"Ra 不是 r31"）；`–`(en dash) ×10 全为区间/名称（1945–2004、21–60、47–56、1–4、C01–C10、51–55、52–55、面积–平均 CPI ×2、面积–平均周期）。 |
| HTML↔PDF 一致性 | 12 页；页脚"第 N 页 / 共 12 页"1–12 齐全；去页脚去空白 PDF 16,462 字 vs HTML 16,421 字，差 **41** = p.4→5 表 2.5 续页重复表头（"配置微架构说明面积µm²单元数最差裕量ns时序平均CPI面积ΔCPIΔPareto"）；30 字滑窗双向比对只此一处差异。 |
| PDF 版式 | 6 图齐全且顺序正确：p.3 图 2-1、p.5 图 2-2、p.7 图 3-1、p.8 图 3-2/3-3、p.10 图 3-4（PDF 内嵌图 6 张，`report/assets/` 6 个 PNG 于 22:29 重建）；代码块 p.11 单块不折行；p.9 表 3.5 单页完整、p.4→5 表 2.5 续页带表头；无孤行/裁切。 |
| 数值复核（严格评审） | 表 2.5（14 行）与表 3.5（9 行）的面积/单元数/最差裕量/时序/CPI/三帧周期/平均周期逐格与 `submission/…/configs/<cfg>/dse_summary.json`、`frame_cycles.txt` 比对**全一致**；两表 Pareto ★（7 个 / 8 个）由原始值重算**完全一致**；正文派生数值复算一致：1,811.4（1,811.386）、2,137.3（2,137.338）、1,974.4（均值 1,974.362）、4,973.9（4,973.877）、−22.3%（−22.31%）、+10%（+10.05%）、+569.73%、P_K=2 配置 slack 0.521/0.023/0.005 均 <0.53 ns。 |
| 打包自洽 | zip 399 文件 = 397 payload + `MANIFEST.txt` + `manifest.json`，与 `submission/Lab2_Report_team12/` 逐文件哈希一致；zip 内 PDF 与 `report/` 下 PDF 同哈希；`build_report.py` 与 HTML 在全部改动句上一致（`fn 位本身不影响行为`、`低位功能码=1`×2、`多数帧会因停顿`、`text-align:left`，`iter-mul* 还需`/`表 2.3` 均 0）。 |

## 4. 严格评审视角（任务点名 3 处 + 图表）

- **§2.3 difftest2 句**：`…每个变体各与基线对比一遍，共 270 组；writeback.out、memory.out、终止状态和指令数全部一致，0 失配（见 EVIDENCE_OPTIONAL/lab2_1/difftest2/ 下的 difftest2_summary.md）。` 新路径措辞读感干净："difftest2/ 下的 difftest2_summary.md" 指向唯一，中英间距符合全文约定，括号配对；`lab2_1/difftest2/` 在 zip `EVIDENCE_OPTIONAL/lab2_1/difftest2/difftest2_summary.md` 实际存在；270 组、9 变体、30 程序与 v5_claims item 2 结论一致。
- **§3.5 段落（p.10）**：四句顺承（前沿/极值 → P_OC 面积线性与组数收益 → P_K 阶梯与时序代价 → OVL 性价比与场景选型 → 关键路径/功耗边界），无断层、无重复；数字逐一与表 3.5 对齐；"展平抽头解码（tbase+j 的除/模运算）"对应 TK 变体 RTL（`tj = tbase + j; kyj = tj / K_W; kxj = tj % K_W;`）；"只在对吞吐极敏感时值得"为口语省略（"值得"作谓语），非病句；"多数帧…C07 帧 2 无停顿、等于模型值"与实测一致（见 F1）。
- **§4.2 代码块**：16 非空行，结构为 环境 → lab2_1（注释说明覆盖六个 .v → `make xrun` → `RUN=$(ls -t build/sim/xrun | head -1)` → `make dse SIM_SUMMARY=… DSE_ARGS='--name pipe-fwd'` → 其它配置两行注释）→ lab2_2（注释说明覆盖 `conv_accel.v` → `make xrun` → `make dse DSE_ARGS='--name P_OC1'` → 其它配置两行注释）；命令与注释一一对应，删去 iter-mul* 行后逻辑闭环，下方注意框（`--sim-summary` 校验、`+case=` 覆盖 sim.log、`build/sim/<sim>/<run>/`、内存 8 GB、Genus 2 CPU）与之自洽。
- **图注/表文字**：图 2-1/2-2/3-1/3-2/3-3/3-4 六条图注与 §2.2/§3.4 正文和渲染图核对无错字、括号配对、数字一致；表 2.5/3.5 单元格（含 `serial`、`pipe-nohaz`、`P_OC3_TK2_OVL`、`P_OC3_TK5` 等）无错字；全文无表号，属既有风格，无悬空引用。

## 5. 残留可选事项（NOTE，非缺陷；不建议为此重建）

- **R1（计数口径，§4.3）**：原文 `lab2_1 的 22 个非文档给定文件（testbench/mem/run/dse/sys_defs/regfile/icache/cachemem 等）、112 个 test_progs 以及 lab2_2 的 14 个给定文件`。实测 `lab2/lab2_1` 共 25 个非 test_progs/non-golden 给定文件 = 22 + `README.md` + `DSE_AREA.md` + `.gitignore`；v5_claims 按"排除 3 个非功能文件"验证 22 ✓，v4b_cross2 MINOR-1 按"仅排除 .md"得 23。属口径歧义而非事实错误。若将来因其它原因重建，可顺手改为 `22 个非文档给定文件（不含 README.md、DSE_AREA.md、.gitignore）` 或 `23 个非文档给定文件`；单独为此重建不划算。
- **R2（v5 N3 遗留的外观可选项，均未改动、均不影响判读）**：
  - 图 3-4 图注 `（★）` vs 图 2-2 `（★为前沿配置）` → 可统一为 `（★为前沿配置）`；
  - §2.5 `在面积-性能图上`（ASCII 连字符）vs 图注 `面积–平均 CPI`（en dash）→ 可改 `面积–性能图`；
  - §2.4 `与 Xcelium 完全相同（mean CPI 3.160133088038037 逐位一致，…` 同句近义重复 → 可删"逐位一致"或"完全相同"；
  - §4.2 注释 `C09/C10 帧 1710 周期` → 可写 `C09/C10 帧均为 1710 周期`。

以上 4 个 R2 子项与 v5_prose N3 完全相同，不影响 PASS 判定；若执意修改，须同步重建 HTML→PDF→zip 并保持三者同一版本。
