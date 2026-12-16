# v3 跨制品一致性扫描 — Lab 2 / Team 12

- 扫描时间：2026-12-16 21:46–21:50（CST，UTC+8）。工作区：`C:\Users\DELL\Documents\Qoder\2026-12-16\347c81ab`
- 范围：四层对照 —— (A) 最终报告 `report/Lab2_Report_team12.pdf` / `report/lab2_report.html`（21:40 渲染版）；(B) `submission/Lab2_Report_team12.zip` 及其解包目录 `submission/Lab2_Report_team12/`（21:40:34 生成，394 条目）；(C) 工作区 `lab2/`、`configs/`、`results/`；(D) 工作区 `report/notes/*.md`（git 已跟踪）。
- 方法：只读脚本 + 只读 git 命令（`git remote -v`、`git log`、`git status`、`git show HEAD:<path>`、`git branch -vv`）；未运行任何 git 写命令；未修改除本文件外的任何文件。PDF 文本用 PyMuPDF 提取，与 HTML 按去空白后比对。
- 重要并发说明：扫描期间 `report/build_report.py`（mtime 21:48:52）与 `report/notes/*.md`（21:44–21:48）正被其他 agent 修改。**交付物（HTML/PDF/zip，21:40）尚未重建**；下文所有"交付物现状"均指 21:40 版本，并对源码里已在途的修复单独标注。

---

## 0. 总结论

**一致性主结论：交付物（21:40 的 PDF/HTML + zip）与工作区结果/配置在全部硬指标上一致；未发现数值伪造、计数不符、哈希不符或日期错误。** 共发现 3 项 MEDIUM、7 项 LOW 级措辞/状态问题，其中 3 项属于"仓库/GitHub 状态落后于交付物"，1 项属于 §1 洁净室"面积"过度声明，1 项属于 §2.5 迭代乘法器拍数描述与 RTL/notes 矛盾。

| 编号 | 严重度 | 层 | 一句话问题 |
|---|---|---|---|
| F1 | **MEDIUM** | A+zip PDF | §1 称洁净室复现"测试结果、周期数、**面积**都与提交一致"；洁净室只重跑了 Xcelium 仿真，未重跑综合 |
| F2 | **MEDIUM** | A+zip PDF | §2.5 表格/正文把 iter-mul* 的 "MULQ 64/MUL_BITS 拍" 写成 MULQ 实际占拍数，比 RTL/审计/notes 少 2 拍（额外停顿少 1 拍） |
| F3 | **MEDIUM** | D+git | 交付的最终 PDF/zip、刷新后的 notes、difftest2 证据均未提交/未推送；GitHub 上 HEAD(64e7afc) 是 21:30 旧 PDF/389 条目 zip 与过期 notes，而 §1 声称"同步推送到 GitHub" |
| F4 | LOW | A+zip PDF | "逐拍差分"措辞不实：difftest 比对的是 writeback.out/memory.out 文本与终止状态/指令数，周期数允许不同 |
| F5 | LOW | A+zip PDF | "22 个给定文件"是 417 个给定文件中的一个窄子集，且工作区没有 golden_result；表述易被误读 |
| F6 | LOW | A+zip PDF | §2.5 "（另有仿真完成但尚未综合的配置：无）"是模板残留式负向断言，生硬；§3.5 无此括号 |
| F7 | LOW | A+zip+results | 第二轮差分（30 程序 × 9 变体 = 270 组，0 失配）未写入 21:40 报告、未进 zip、未进 git；"20 程序 × 3 变体"本身与 zip 证据一致（60 组，非虚假陈述） |
| F8 | LOW | zip 内证据 | zip 内 `EVIDENCE_OPTIONAL/lab2_2/audit_report.md` 正文（163/164/175/191 行）说报告未写、TK 变体无综合，靠文末 Post-audit addendum 覆盖 |
| F9 | LOW | C(工作区) | 2 个 `configs/lab2_1/*/design_note.md` 仍写 "synthesis not run"；`audit_variants.md`/`lint_report.md` 也含过期"未综合"语句（均不在 zip） |
| F10 | LOW | A/证据位置 | "6 PASS-with-tests + 3 PASS-with-notes" 与 `results/lab2_2/audit_variants.md` 完全一致，但该证据文件不在 zip；lab2_1 的变体审计（2+10，12 个变体）未在报告提及且缺 pipe-combo |

无高/致命级矛盾：14 + 9 配置计数、面积/单元数/slack/CPI/周期、面积 Δ、CPI/周期 Δ、Pareto 星标、PENDING=0、PDF 哈希、manifest 392 个哈希、团队名、仓库名、日期全部核对通过。

---

## 1. 分层快照（核对基线）

| 制品 | 值 |
|---|---|
| `report/Lab2_Report_team12.pdf` | 1,569,913 B，sha256 `4dd36978524f26ba8bbef1515966bd8eb968b1f9b5c30a902f1233b13d46df97`，12 页，PDF CreationDate `D:20261216134006+00'00'`（=21:40:06 CST） |
| `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` | 同 sha256（逐字节相同） |
| zip 内 `Lab2_Report_team12/Lab2_Report_team12.pdf` | 同 sha256（1,569,913 B） |
| `manifest.json` `files[84]`（path=Lab2_Report_team12.pdf） | size 1,569,913，sha256 `4dd36978…6df97` ✓ |
| `MANIFEST.txt` 第 231 行 | `1569913  4dd36978…  Lab2_Report_team12.pdf  <- report/Lab2_Report_team12.pdf` ✓ |
| zip | 3,197,746 B，sha256 `00081f144a9fca176435ae0a69d8564355d987275e29b95c5c1fa2ed49002255`，394 条目 = 392 文件 + MANIFEST.txt + manifest.json；与解包目录逐文件 sha256 0 差异 |
| `manifest.json` | team=`team12`，generated_utc=`2026-12-16T13:40:34Z`，pending=`[]`，notes 1 条（pipe-nofwd rtl/ 8 个文件由基线补齐），totals payload_files=392 / pending_items=0；`files` 392/392 哈希与大小对 zip 实际文件全部一致；`optional_evidence` 84/84 均 `included` 且都在 zip 内 |
| 配置 | manifest `lab2_1.configs_discovered` 14 个、`lab2_2.configs_discovered` 9 个；与 zip 目录、报告表格集合完全相同 |
| git | `origin` fetch/push = `git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`；`main` = `64e7afc`（2026-12-16 21:31:33 +0800），跟踪 `origin/main`，`git status -sb` 无 ahead/behind 标记 |
| git 工作区 | 21 个 M（含 `report/Lab2_Report_team12.pdf`、`report/lab2_report.html`、`report/build_report.py`、`submission/Lab2_Report_team12.zip`、manifest/MANIFEST、5 个 notes、2 个 audit_report、pipe-combo design_note 等）+ 大量未跟踪（`configs/lab2_1/pipe-fwd/`、`submission/.../EVIDENCE_OPTIONAL/lab2_1/cleanroom_repro/`、`EVIDENCE_OPTIONAL/lab2_2/cleanroom_repro/`、`results/verify/difftest2_summary.*`、`github` 未含的 notes 等） |

**HEAD（已推送）与交付物不一致（F3 证据）**：

| 项 | HEAD 64e7afc（GitHub 可见） | 工作区/交付物（21:40） |
|---|---|---|
| `report/Lab2_Report_team12.pdf` | 1,559,561 B，sha `773bab714895d408…`，CreationDate `D:20261216133039+00'00'`（21:30:39） | 1,569,913 B，sha `4dd36978524f26ba…`（21:40:06） |
| `submission/Lab2_Report_team12.zip` | 3,159,799 B，sha `8e5bd14e…`，**389 条目**；真实 PDF 同为 21:30 版 | 3,197,746 B，sha `00081f14…`，**394 条目** |
| zip 内 lab2_1 cleanroom_repro | **不存在** | 存在（3 文件） |
| HEAD PDF 文本 | §1 仍是"合规性…结果与提交一致"（未提"面积"）；无 difftest2；`MULQ 2 拍` | §1 改为"…面积都与提交一致"；仍无 difftest2；仍 `MULQ 2 拍` |
| `report/notes/*.md` | 21:30 及更早的旧快照版（见 §2.3） | 21:44–21:48 刷新后的终态版（未提交） |

---

## 2. 逐项核对结果（对应任务检查 1–8）

### 2.1 检查 1：报告 §4.1/§4.3 声明 vs 实际 zip/二进制状态

| 声明 | 核对结果 | 证据 |
|---|---|---|
| 14 个 lab2_1 配置综合（§2.5）、9 个 lab2_2 配置（§3.5）；§4.1 按 `<cfg>` 泛述未重复计数 | **一致** | manifest `configs_discovered`；zip `lab2_1/configs/` 14 个、`lab2_2/configs/` 9 个；报告表 1 共 14 行、表 2 共 9 行，配置集合与 manifest 完全相等 |
| 团队名 Team 12 / team12 | **一致** | 报告标题"第 12 组（Team 12）"；manifest `team=team12`；文件名 `Lab2_Report_team12.*` |
| 日期 2026-12-16 | **一致** | HTML 仅出现 2026-12-16；PDF CreationDate 2026-12-16；manifest/MANIFEST/`GIVEN_SUPPORT_NOTES.txt` 均 `2026-12-16T13:40:3xZ`（详见 §2.5） |
| "内置缺失项（PENDING）清单，本次为 0 项" | **一致**（有 1 行模板措辞小杂音，见下） | manifest `pending=[]`、`totals.pending_items=0`；MANIFEST.txt 第 49 行 `PENDING - expected items not yet present (0)`；无 PENDING.txt。注：MANIFEST.txt 第 10 行 Layout 说明仍写着"report PDF (PENDING.txt placeholder if not yet produced)"（纯模板说明，易让读者误以为存在占位机制） |
| "22 个给定文件…在工作区与节点均与原始包 SHA-256 一致；golden_result 文件数 280、test_progs 112 个文件未变" | **数值成立但表述易误读**（F5） | `results/verify/given_files_integrity.md`：lab2_1 给定文件共 **417** 个（25 个 other given + 112 test_progs + 280 golden_result）；22 = 25 other given 去掉 README.md/DSE_AREA.md/.gitignore（含 6 个 tools、Makefile、run_tests.sh、3 个支持 .v、2 testbench、2 run、6 dse）；工作区 137/137 给定文件一致；golden_result **不在工作区**（约定不复制），280/280 只在节点核对；**注意报告 §1 与旧 polish 文案称"节点与工作区…逐个比对"，并未说明工作区缺 golden_result** |
| §4.1 文件/文件名：`lab2_1/rtl/` 六个学生模块 + `dse_rtl.f`（与原始一致）；支持模块未修改（哈希记录于 `GIVEN_SUPPORT_NOTES.txt`） | **一致** | zip `lab2_1/rtl/dse_rtl.f` sha `2342b07e…` == `lab2/lab2_1/dse/rtl.f`；六个模块 == `results/lab2_1/rtl_pipe-fwd/*.v`；`GIVEN_SUPPORT_NOTES.txt` 存在且给出 regfile/icache/cachemem/sys_defs.vh/dse_rtl.f 的 sha256（与 integrity 报告一致）；该目录另有 `GIVEN_SUPPORT_NOTES.txt`（报告未点名但通过"记录于 GIVEN_SUPPORT_NOTES.txt"间接提到） |
| `lab2_1/configs/<cfg>/` 每组"rtl/ 下完整 9 个 .v 文件" + sim/dse 记录 | **一致（含 1 个来源说明）** | zip 14 个配置各 9 个 .v；manifest note：`pipe-nofwd` 的 rtl/ 只来自 `configs/lab2_1/pipe-nofwd/pipeline.v`，其余 8 个由打包器从基线 `rtl_pipe-fwd` 补齐（MANIFEST 标注 `rtl=configs_variant(9)+baseline_fill(8)`；workspace `configs/lab2_1/pipe-nofwd/` 实际只有 `pipeline.v`）——与报告"完整 9 个 .v"不矛盾，但复现者需知道 8 个是补齐而非变体目录自带（notes `repro_guide.md:131` 已说明） |
| `lab2_2/rtl/`：conv_accel.v（P_OC=1）+ run_conv.f、dse_rtl.f（与原始一致） | **一致** | zip 两个 .f 与 `lab2/lab2_2/{run/conv.f,dse/rtl.f}` sha 相同；conv_accel.v == `configs/lab2_2/P_OC1/conv_accel.v`（sha `760e008e…`） |
| `EVIDENCE_OPTIONAL/`：审计报告、VCS 日志、差分摘要、VCD/波形图、洁净室记录（lab2_1 与 lab2_2 各一套） | **一致** | zip 内含 `lab2_1/{audit_report.md,cleanroom_repro/3 文件,sim_pipe-fwd_vcs/3 文件,difftest/ 60 文件}`、`lab2_2/{audit_report.md,cleanroom_repro/2 文件,vcs_check/3 文件}`、6 个 PNG、4 个 VCD + README；**但 HEAD 旧 zip 缺 lab2_1 cleanroom_repro（F3）** |
| "6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT"（§2.4 的 lab2_2 句） | **一致** | `results/lab2_2/audit_variants.md:17-28`：9/9 审查；PASS-with-tests 6 = P_OC1、P_OC2、P_OC3、P_OC3_TK2、P_OC3_TK3、P_OC3_TK5；PASS-with-notes 3 = P_OC3_TK9、P_OC2_TK2、P_OC3_TK2_OVL；SUSPECT 0。该文件不在 zip（F10） |
| "20 个随机程序"与差分证据 | **与 zip 证据一致（非虚假），但不完整** | zip `difftest_summary.json/.txt`：programs=20，variants=[base,nofwd,mul8,mul1]，compared=3；每变体 20 matched / 0 mismatched → 共 60 组对比；progs/ 为 g01…g20（20 个）；rtl_snap 4 套。第二轮 `results/verify/difftest2_summary.{md,json,txt}`：30 程序 × 9 个较新变体（earlyld,bid,nohaz,alusub,combo,mul16,mul32,mul4,mul2）= **270 组变体-基线对比，全部 30/30 matched，0 mismatched**，created_utc 20261216T133039Z（21:30 CST）；9 个变体里包含 pipe-combo。**21:40 版报告/notes 均未提及这 270 组**（`build_report.py` 21:48:52 源码已补写入，尚未重建；见 F7） |
| §4.3 "lab2_1：…随机程序差分测试（仅 20 程序）0 失配" | 与 21:40 版 zip 证据一致；不是对 30 程序结果的误述 | 同上 |

### 2.2 检查 2：§2.5 "（另有仿真完成但尚未综合的配置：无）"

- 交付 HTML（`report/lab2_report.html`，行 101–102 文本节点）与 PDF 提取文本完全一致，渲染为：
  `共完成 14 个配置的综合（另有仿真完成但尚未综合的配置：无）。`
- 事实层面**为真**：14 个 `results/lab2_1/dse_*/summary.json` 全部存在且 `status=ok`、`timing_met=true`、`eligible=true`（无 sim-only 配置）。
- 评价：**语义可接受但生硬**（F6）。它来自 `build_report.py:351` 的模板 `{sim_only_txt}`（`sim_only_txt = … or "无"`，见 `build_report.py:237`），是"没有未综合项"的负向断言，且同节 §3.5 只写"共综合 9 个配置。"没有对应括号；合规清单 `notes/compliance_checklist.md:13` 也专门强调"无'尚未综合'项"，说明这是为消除旧版"尚未综合列表"而补的补丁句。
- 建议改写（二选一）：
  - "共完成 14 个配置的综合，14 个配置全部 56/56 通过且 `timing_met=true`。"
  - 或与 §3.5 对齐："共综合 9 个配置（全部 10/10 通过且 10 ns 时序满足）。"
  - 若保留模板，至少改成"（无仅完成仿真、未完成综合的配置）"并加粗/去掉"无"的悬空感；最干净是当 `sim_only_txt=="无"` 时整段括号不渲染。

### 2.3 检查 3：`report/notes/*.md`（git 已跟踪）与最终报告的矛盾

**关键区分**：notes 同时存在两个版本 —— 工作区（已是 21:44–21:48 刷新后的终态）与 git HEAD（已推送到 GitHub，仍是旧快照）。

**(a) 当前工作区 notes（截至 21:44–21:48 mtime）**：主要旧矛盾已被并发编辑修掉。

| 文件（mtime） | 当前状态 |
|---|---|
| `lab21_dse_analysis.md`（21:47:07） | 已改为终态 14 配置、7 点前沿；旧 8 配置快照移至 §2.2 并显式标"已被本版取代"；残余旧秒数仅作历史说明 |
| `lab22_dse_analysis.md`（21:47:14） | 已改为 9/9 综合、无"待补"；旧 21:17 快照仅在 §195 作历史说明 |
| `repro_guide.md`（21:47:07） | 头部改为"终态更新 21:45 … 14 + 9 全部综合完成"；§6 清单已填终态、无待补；`repro_guide.md:52` 仅列 `difftest（20 程序）`，未提 difftest2（见 F7） |
| `compliance_checklist.md`（21:44:59） | 已改为终态：R04/R06/Z01/Z02 指向 14+9 配置、3,197,746 B、394 条目、`pending=[]` |
| `lab21_case_cpi_analysis.md`（21:46:31） | 已补 pipe-combo 段（现值 14 配置），`00-mult-add_short` 拼写已修，第 253 行"缺失配置：无"与内容一致 |
| `git_inventory.md`（21:46:37） | 头部写明"主体为 20:58 历史快照，未更新计数"；旧 teamXX 条目已加**历史**标注；**仍有残余旧句**：第 31 行"`M configs/lab2_1/pipe-earlyld/pipeline.v` … validate or revert before commit"、第 67 行 checklist 3"validate/synthesize `configs/lab2_1/pipe-earlyld/pipeline.v` (+3/-3 wire move) … other agents are still adding DSE files"（pipe-earlyld 早已综合并入包）；第 38/82/84 行未更新计数（14 untracked 等，实际远超） |
| `lab22_cycle_model.md`（20:57）、`isa_table.md`（21:03） | 未发现与最终报告矛盾的陈述（`Pending: none` 属实） |
| `paper_scout_arch.md`（21:42，未跟踪）、`paper_scout_circuit.md`（21:48，未跟踪） | 文献调研，未涉及配置数/待补项结论 |

**(b) git HEAD（= origin/main，GitHub 可读）中的 notes 仍是旧版，与最终报告直接矛盾（F3 的核心风险）**：

| 文件:行（HEAD 版本） | 旧陈述 | 与最终报告/交付物冲突 |
|---|---|---|
| `report/notes/compliance_checklist.md:13` | "报告写'共完成 10 个配置的综合'，并把 iter-mul32 列为'尚未综合'" ⚠️ | 最终报告为 14 个配置、无"尚未综合" |
| `report/notes/compliance_checklist.md:15-18` | "实际 `submission/` 只有旧 `Lab2_Report_teamXX`（无 PDF、`PENDING.txt` 占位、仅 5+4 个配置）"、Z03"旧 zip 无 PDF" | 最终提交为 `Lab2_Report_team12.zip`（内含 PDF） |
| `report/notes/lab21_dse_analysis.md:3,48-58,73` | "已合成…8 个；其余 5 个配置的 DSE 结果待补"；§2.2 五行"待补"；前沿 4 个成员 | 最终 14 个全部综合，前沿 7 个（含 pipe-combo） |
| `report/notes/lab22_dse_analysis.md:4,41-42,63-64,123,168-169` | "已综合 7/9…`P_OC3_TK9`、`P_OC2_TK2`…待补"（10+ 个"待补"单元） | 最终 9/9 全部综合（95,090.133 / 25,149.483 µm²） |
| `report/notes/repro_guide.md:4,21,35,45,47,119-121,214-217` | "包 `Lab2_Report_teamXX.zip`…PENDING.txt 占位"、"仅 P_OC1/2/3；其余综合待补"、多行"待补" | 最终 `Lab2_Report_team12.zip`、14 + 9 全部综合 |
| `report/notes/git_inventory.md:36-37,58-59,67` | "stale `submission/Lab2_Report_teamXX`…`PENDING.txt`（20 项）"、"`Lab2_Report_teamXX.pdf`…final deliverable" | 旧文件已删除，最终为 team12 |
| `report/notes/lab21_case_cpi_analysis.md:253` | 无 pipe-combo 行 | 最终 14 配置含 pipe-combo（最低 CPI 2.824732） |

结论：**若助教/评审直接看 GitHub 仓库（而非交付 zip），会看到"10 个配置/待补 5+2 个/teamXX/PENDING.txt/6+3 之外还有 8+5"等大量与最终报告矛盾的过期文字**。要么在截止前提交并推送终态（含重建后的 PDF/zip、刷新后的 notes、difftest2 证据、pipe-fwd config、cleanroom_repro），要么在报告里不要声称"本地仓库同步推送到 GitHub"已涵盖终态。

### 2.4 检查 4：工作区 `configs/` vs zip；`design_note.md`

- **配置 RTL 逐字节一致**：zip `lab2_1/configs/*/rtl/*.v`（126 个）+ `lab2_2/configs/*/conv_accel.v`（9 个）共 135 个中，工作区存在 127 个（缺的 8 个是 `configs/lab2_1/pipe-nofwd/` 仅存 `pipeline.v` 所致），**127/127 sha256 与 zip 完全相同**。
- **zip 配置内非 RTL 文件与结果源一致**：zip `lab2_1/configs/<cfg>/{area.rpt,timing.rpt,dse_summary.json,dse_summary.csv,run_manifest.json,sim_summary.json,sim_cases.csv}` 逐一与 `results/lab2_1/{dse,sim}_<cfg>/` 对照，0 失配 0 缺失；`lab2_2` 的 `{area.rpt,timing.rpt,dse_summary.*,run_manifest.json,sim.log,frame_cycles.txt}` 与 `results/lab2_2/` 对照同样 0 失配。即 zip 的 configs/ 是 `results/` + `configs/` RTL 的忠实子集。
- `configs/lab2_1/pipe-fwd/` 在工作区存在（9 个 .v，与 `results/lab2_1/rtl_pipe-fwd/` 及 zip 的 `pipe-fwd/rtl/` 一致），但 **git 未跟踪**（manifest 记 `rtl_mode=results_rtl_snapshot`）。
- **`design_note.md` 是否在 zip**：**否**（zip 394 条目中 `design_note` 0 命中）。工作区共有 6 个：`configs/lab2_1/{pipe-alusub,pipe-bid,pipe-combo,pipe-earlyld,pipe-nohaz,serial}/design_note.md`；lab2_2 无。
- **design_note 过期声明（F9）**：

| 文件:行 | mtime | 过期陈述 | 事实（最终 results） | 建议改写 |
|---|---|---|---|---|
| `configs/lab2_1/pipe-alusub/design_note.md:56`（及 57–61 行的 "Expected…" 预测段） | 20:54:44 | `## Expected area impact (synthesis not run here)` / "Expected net reduction is dominated by…" | 已综合：`results/lab2_1/dse_pipe-alusub/summary.json` area 147,743.906 µm²、32,774 cells、slack 19.194 ns、MET、eligible、CPI 3.160133088（−1.83% vs 基线） | 标题改 `## Synthesis result (Genus, 30 ns, GPDK045)`；正文改为实测：面积 147,743.906 µm²（较基线 150,491.320 低 2,747.4 µm²，−1.83%），32,774 cells，最差裕量 +19.194 ns（MET），CPI 与基线逐例相同 |
| `configs/lab2_1/pipe-earlyld/design_note.md:130` | 21:02:34 | "…and golden traces (writeback and final memory match). **No synthesis was run.**" | 已综合：`dse_pipe-earlyld` 150,775.779 µm² / 34,406 cells / 18.039 ns / MET / eligible / CPI 2.966699148（−6.12%），面积 +0.19% | 改为："Synthesis (Genus, 30 ns, GPDK045): 150,775.779 µm²（较基线 +0.19%）、34,406 cells、worst slack +18.039 ns（MET）、eligible=true。" |
| `configs/lab2_1/pipe-combo/design_note.md` | 21:41:08（并发更新，git 未提交） | 已是最新（含综合 148,249.758 µm² / 32,996 cells / +12.356 ns / MET），无矛盾 | — | 无需改（但需 commit，否则 GitHub 上旧版本缺失综合段） |
| `pipe-bid` / `pipe-nohaz` / `serial` 的 design_note | 20:51–20:55 | 未提及综合（非矛盾，仅缺信息） | 三者均已综合（150,440.969 / 150,444.150 / 145,943.806 µm²，均 MET） | 可选：各补一行综合结果，避免读者误以为未综合 |

- 其他工作区文档（不在 zip、不在 `report/notes`，属 C 层）同样过期（F9 附）：`results/lab2_1/audit_variants.md`（21:04:38）:42 "no synthesis run yet"、:391 "synthesis/DSE was not run for variants"、:564 N-08 "no synthesis/DSE run yet…"、:566 N-10 "Only `dse_pipe-fwd/` has a synthesis summary; there are no `dse_<cfg>` area/timing results yet"、:574 "All 12 variant sims"（未覆盖 pipe-combo，现为 14 配置/13 变体）；`results/lab2_2/audit_variants.md`（20:58:11）:20/21/23/24 "synthesis not yet run"、:143 "only `P_OC1/2/3` have synthesis results…TK variants have only `frame_cycles.txt`"、:225 V4 "Only `frame_cycles.txt` present…only P_OC1/2/3 are fully synthesized"、:233 "pending synthesis artifacts/timing for the six TK/OVL variants"；`results/lab2_1/lint_report.md`:46/149/151/230/276/298/305/307 与 `results/lab2_2/lint_report.md`:24–29/389–411/450–453（后两者已自带 "at report/review time" 限定，风险较低）。

### 2.5 检查 5：日期一致性

- 报告 HTML 中出现的日期只有 `2026-12-16`（年份 token 仅 2004/2026；2004 为 ISA 注释，非日期）；页眉"第 12 组（Team 12）· 日期 2026-12-16"；§4.3 "报告由 report/build_report.py…（2026-12-16）"。
- PDF 元数据 CreationDate/ModDate = `D:20261216134006+00'00'`（2026-12-16 13:40:06 UTC = 21:40:06 CST），Title = `Lab 2 实验报告（第 12 组）`。
- zip 内所有文本类文件（.md/.txt/.json/.csv/.v/.log/.rpt/.f）扫描 `20\d\d[-/]\d\d[-/]\d\d`：仅 16 处，全部 `2026-12`，无其他月份/年份。
- manifest `generated_utc=2026-12-16T13:40:34Z`；MANIFEST.txt `2026-12-16T13:40:34Z`；`GIVEN_SUPPORT_NOTES.txt` `2026-12-16T13:40:33Z`；zip 条目时间 21:40 CST。
- 结果内时间戳：difftest `20261216T125248Z–125339Z`；difftest2 `20261216T133039Z–133338Z`；VCS `20261216T124742Z`；cleanroom21 `20261216T125414Z`、cleanroom22 `Dec 16, 2026 … 12:54:22 UTC`；全部 2026-12-16。
- git 提交时间：`64e7afc` 2026-12-16 21:31:33 +0800、`332d447` 20:57:34、`520a059` 20:25:52、`dbbe69f`/`351dc15` 更早；无未来日期。
- notes：`repro_guide.md:4` 写"终态更新 21:45"、扫描时刻 21:49，已过去；无 2027/2025 日期。
- 唯一类似"未来"的数字是 difftest2 新程序生成器的 seed base `20261217`（`difftest2_summary.md`，随机种子，非日期；未进入报告/zip/notes 正文）。**结论：日期层无不一致。**

### 2.6 检查 6：GitHub 远端与仓库名

- `git remote -v`：`origin  git@github.com:ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2.git`（fetch/push 相同）。
- 报告 §4.3：`ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2` —— **逐字符一致**（大小写、连字符、数字 2）。
- 但"已推送到 GitHub"只覆盖到 `64e7afc`（21:31），不覆盖 21:40 交付物与 21:44–21:48 的 notes 更新（见 F3）。

### 2.7 检查 7：§1 / §3.3 / §4.3 措辞过度声明

| 位置（交付 PDF/HTML） | 现文 | 问题 | 建议改写 |
|---|---|---|---|
| §1 末段（`build_report.py` 21:48 源码已改，交付物仍是旧版） | "两个实验都通过洁净室复现确认过：把提交的模块覆盖回原始包，测试结果、周期数、**面积**都与提交一致。" | **F1（MEDIUM）**：`results/lab2_1/cleanroom_repro/README.txt` 与 `results/lab2_2/cleanroom_repro/README.txt` 只记录 `make xrun` / `run/run_tests.py --simulator xrun` 与 xrun 日志；zip 的 cleanroom 证据（summary.json/cases.csv/sim.log/README）**没有任何 Genus 综合**。面积/时序来自 `dse_*` 综合，不可能在洁净室复现。§2.4/§4.3 的洁净室描述（56/56、cases.csv 逐字节、10/10、哈希）都未提面积，只有 §1 多写了"面积"。 | 改用 21:48 源码版（已写好）："…给定文件逐个做了 SHA-256 比对。两个实验都做了洁净室复现：只把提交的模块覆盖回原始包，其余保持原样，重跑公开测试，测试结果与周期数都与提交逐例一致（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧 1710 周期一致）。面积没有在洁净室里重新综合，来自同一份 RTL 快照（rtl_fingerprint 校验一致）的提交综合结果。" —— 需重新生成 HTML/PDF/zip |
| §2.5 表 1 六行 iter-mul* 的描述列 | `MULQ 2 拍`（B=32）、`MULQ 4 拍`（B=16）、`MULQ 8 拍`（B=8）、`MULQ 16 拍`（B=4）、`MULQ 32 拍`（B=2）、`MULQ 64 拍`（B=1）；正文"用 64/MUL_BITS 拍换掉组合乘法器" | **F2（MEDIUM）**：数值 = 迭代次数 `MUL_CYCLES=64/MUL_BITS`，但标签是"拍"，与 RTL/审计/notes 矛盾。RTL `configs/lab2_1/iter-mul8/ex_stage.v:74,86-113`：`ex_stall_out = is_mulq && (!mul_busy || mul_cnt < MUL_CYCLES)` → 额外停顿拍数 = `1 + 64/MUL_BITS`，EX 总占拍数 = `2 + 64/MUL_BITS`（B=32 → 4 拍 / 额外 3；B=1 → 66 拍 / 额外 65）。`results/lab2_1/audit_variants.md:34-39,44`："MUL latency 66 EX cycles (65 extra)"/"…4 EX cycles (3 extra)"；`notes/lab21_dse_analysis.md:155`："每条 MULQ 在 EX 中额外占用 1 + 64/MUL_BITS 拍（B=1 为 65 拍，B=8 为 9 拍，B=16 为 5 拍，B=32 为 3 拍）"；仿真可验：`iter-mul32` 在 56 例中 `13-matrix.s` Δcycles=9201（奇数，只能是 3/条而非 2/条）、`03-mult-add-parallel` 885、`12-copy` 45 等均为 3 的倍数。21:48:52 的 `build_report.py:34-39,360` 已改为"MULQ 在 EX 占 66/34/18/10/6/4 拍"与"64/MUL_BITS 次迭代（MULQ 在 EX 占 64/MUL_BITS+2 拍）"，但 **21:40 HTML/PDF/zip 仍是旧文案** | 表格：`iter-mul32：2 次迭代（MULQ 额外停顿 3 拍，EX 共占 4 拍）`；`iter-mul16：4 次迭代（额外 5 拍，EX 共 6 拍）`；`iter-mul8：8 次迭代（额外 9 拍，EX 共 10 拍）`；`iter-mul4：16 次迭代（额外 17 拍，EX 共 18 拍）`；`iter-mul2：32 次迭代（额外 33 拍，EX 共 34 拍）`；`iter-mul1：64 次迭代（额外 65 拍，EX 共 66 拍）`。正文："用 64/MUL_BITS 次迭代（MULQ 在 EX 占 64/MUL_BITS+2 拍，其中额外停顿 1+64/MUL_BITS 拍）换掉组合乘法器" |
| §2.3 / §2.4 / §4.3 "逐拍差分…writeback.out 和 memory.out 文本完全一致"（3 处 `逐拍`） | `逐拍` + `逐拍 writeback.out/memory.out 文本完全一致` | **F4（LOW-MED）**：`difftest.py:5-7,162-192` 比对的是 commit 轨迹（writeback.out）逐行文本、最终内存（memory.out）逐行文本、terminal_status 与 instructions；`difftest2_summary.md` 明言 "cycle counts allowed to differ between microarchitectures"。周期数在变体间本就不同，"逐拍"会被理解为逐周期（cycle-by-cycle）对比，属过度措辞 | 将 3 处"逐拍差分"改为"逐条/逐行比对 commit 轨迹与最终内存"；§2.4 改为"…在 pipe-nofwd、iter-mul8、iter-mul1 上与基线逐行比对 writeback.out/memory.out 文本，完全一致、0 失配（终止状态与指令数亦一致；周期数允许不同）" |
| §4.3 末两行 + §1 第 2 段 | "20 个随机程序差分测试 0 失配"；"本地仓库同步推送到 GitHub，关键节点都有提交记录"；"版本管理：本地 git 仓库 + GitHub 远端（ghvh965/…），关键里程碑提交记录可回滚。" | **F3（MEDIUM）**：远端/仓库名正确且 `main==origin/main==64e7afc`，但最终交付物整体未提交（见 §1 表）。另外"关键节点都有提交记录"对提交历史成立 | 若不能保证截止前提交推送，建议改为：§1"代码全程用 git 管理；里程碑已提交并推送到 GitHub 远端（`ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2`，最新提交 `64e7afc`，2026-12-16 21:31）；交付前的最终报告润色、重新打包与复核更新为 21:40–21:48 的工作区版本。"；§4.3"版本管理：本地 git 仓库 + GitHub 远端（…）；`64e7afc` 已推送、可回滚；最终交付的 PDF/zip 与复核记录为工作区更新版本。"。**更推荐直接 commit+push 终态后保留现文（并把提交号写进 §4.3）** |
| §3.3 "Synopsys VCS 上复测同样 10/10" / §4.3 "lab2_2：VCS 10/10" | 未注明只是 P_OC=1 基线 | LOW（措辞精度）：`results/lab2_2/vcs_check/README.txt`、`audit_report.md:160` 显示 VCS 只重测了 canonical `P_OC=1`；9 个配置里其余 8 个只有 Xcelium 日志 | 改为"Synopsys VCS 上复测基线（P_OC=1）同样 10/10，帧周期与 Xcelium 一致（1710/1710/1710）" / "lab2_2：VCS 10/10（P_OC=1 基线）且帧周期一致" |
| §4.3 "独立 RTL 审计 0 BLOCKER/0 MAJOR"（lab2_1）；"审计（行为模型随机参数验证）0 BLOCKER/0 MAJOR"（lab2_2） | 未带 MINOR/NOTE 数 | LOW（选择性省略）：lab2_1 审计实为 BLOCKER 0 / MAJOR 0 / **MINOR 1（F-01）/ NOTE 7**（`results/lab2_1/audit_report.md:96`，§2.4 已写 1 MINOR）；lab2_2 为 BLOCKER 0 / MAJOR 0 / **MINOR 4 / NOTE 6**（`results/lab2_2/audit_report.md:185`）。§4.3 只列 0/0 容易被读成"完全无问题" | §4.3 改："独立 RTL 审计：0 BLOCKER / 0 MAJOR（1 MINOR、7 NOTE，均不阻塞验收）"；"lab2_2 审计：0 BLOCKER / 0 MAJOR（4 MINOR、6 NOTE，均为流程/记录类）"（21:48 build_report.py:428-429 已加 lab2_2 的 4+6，尚未重建） |
| §2.4 "变体审计 6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT" | 数字正确但归属与证据位置不清 | **F10（LOW）**：该句位于"lab2_2："分句内，9 个 = lab2_2 全部变体；但 lab2_1 另有 `results/lab2_1/audit_variants.md` 结论为 PASS-with-tests 2（pipe-alusub、serial）+ PASS-with-notes 10（pipe-nofwd、iter-mul1/2/4/8/16/32、pipe-nohaz、pipe-bid、pipe-earlyld）+ SUSPECT 0，共 12 个变体（不含基线，缺 pipe-combo）；报告完全未提，读者若先去翻 lab2_1 审计会看到另一组数字。且 `results/lab2_2/audit_variants.md` 不在 zip 内，其正文自身仍写"synthesis not yet run"（见 F9） | 明确写为："lab2_2 变体审计（9 个配置）：6 PASS-with-tests + 3 PASS-with-notes、0 SUSPECT（明细见 `results/lab2_2/audit_variants.md`）；lab2_1 变体审计（12 个变体）：2 PASS-with-tests + 10 PASS-with-notes、0 SUSPECT（明细见 `results/lab2_1/audit_variants.md`，综合前完成；pipe-combo 由四路组合并单独验证）"；如时间允许，把两文件刷新后用新 manifest 重打包入 `EVIDENCE_OPTIONAL` |
| §1 末段 / §4.3 "22 个给定文件…在工作区与节点均与原始包一致" | 见 §2.1 | **F5（LOW）** | 见 §2.1 建议改写：点明 417（节点）/137（工作区）/22（非文档给定文件子集）、golden_result 不在工作区 |

### 2.8 检查 8：zip 内 PDF 与报告 PDF、manifest 哈希

| 对比 | 结果 |
|---|---|
| `report/Lab2_Report_team12.pdf` vs `submission/Lab2_Report_team12/Lab2_Report_team12.pdf` | 同 sha256 `4dd36978…6df97`，同大小 1,569,913 B ✓ |
| 报告 PDF vs zip 内 `Lab2_Report_team12/Lab2_Report_team12.pdf`（未解包直接读 zip） | 同 sha256 ✓ |
| `manifest.json` `files[84]`（Lab2_Report_team12.pdf） | `size=1569913`、`sha256=4dd36978…6df97` ✓；`source=report/Lab2_Report_team12.pdf` |
| `MANIFEST.txt` 第 231 行 | 1,569,913 / `4dd36978…6df97` / `Lab2_Report_team12.pdf` ✓ |
| manifest 全部 392 条 vs zip 实际文件 | 0 缺失、0 大小/哈希失配 ✓ |
| 解包目录 vs zip | 0 差异（大小与 sha256 全部一致） ✓ |
| **注意** | 以上仅对 21:40 工作区交付物成立；git HEAD 的旧 PDF/zip（`773bab71…` / `8e5bd14e…`，389 条目）彼此一致但**不是**交付物（F3） |

---

## 3. 报告内部一致性（§1/§2/§3/§4 数字 vs 表格 vs 原始结果）

直接把 HTML 三张表逐格与 `results/lab2_1/dse_<cfg>/summary.json`、`results/lab2_2/dse_<cfg>/summary.json`、manifest 对比：

| 项 | 结果 |
|---|---|
| 表 1（lab2_1）行数/配置集合 | 14 行，集合 == manifest `lab2_1.configs` == zip 配置目录 ✓ |
| 表 1 各格：面积 µm²（保留 1 位）、cells、slack ns（3 位）、MET、平均 CPI（6 位） | 14/14 与 `dse_<cfg>/summary.json`（`cell_area_um2`/`cell_count`/`worst_slack_ns`/`timing_met`/`mean_cpi`）**逐项一致**（容差分别为 0.051 / 精确整数 / 0.0006 / 布尔 / 5e-7）；与 `sim_<cfg>/summary.json` 的 mean_cpi 也一致 ✓ |
| 表 1 面积 Δ / CPI Δ 列 | 14/14 与相对基线 `pipe-fwd`（150,491.32 / 3.160133…）重算一致（最大偏差 <0.006 个百分点） ✓ |
| 表 1 Pareto ★ | 7 个 ★ = {pipe-combo, pipe-alusub, iter-mul16, iter-mul8, iter-mul4, iter-mul2, iter-mul1} == 用 JSON 原始面积/CPI 重算的 Pareto 前沿（7 点） ✓；正文 §2.5 前沿列表与"CPI 最低 pipe-combo 2.824732 / 面积最小 iter-mul1 141,910.8"一致 ✓；表中 `pipe-combo` 面积 Δ −1.49%、CPI Δ −10.61%，`serial` 不在前沿被 `iter-mul8` 支配，均属实 ✓ |
| 表 2（lab2_2）行数/集合 | 9 行 == manifest == zip 配置 ✓ |
| 表 2 各格：面积、cells、slack、MET、C09 f1/C10 f1/C10 f2、平均周期 | 9/9 与 `dse_<cfg>/summary.json`（面积/cells/slack/timing_met）及 manifest `frame_cycles_avg`（1710/1170/690/630/390/303/270/210/150）一致 ✓；与 `sim_<cfg>/sim.log` 的 `[FRAME]` 值一致（audit_variants 已逐配置核对） ✓ |
| 表 2 面积 Δ / 周期 Δ | 9/9 与相对 P_OC1（14,198.258 / 1710）重算一致 ✓ |
| 表 2 Pareto ★ | 8 个 ★ = 全部除 `P_OC2_TK2`；与原始数据重算一致 ✓；§3.5 正文前沿列表一致；周期模型公式（1710/1170/630/390/270/210/150/690/303）与表中实测逐一相等 ✓；"P_OC3 2.273 / TK2 0.521 / TK3 0.002 / TK5、TK9 0.000 ns"与表一致 ✓ |
| §2.4 基线：`56/56`、mean CPI `3.160133088`、总指令数 169,659 | `results/lab2_1/sim_pipe-fwd/summary.json`：56 cases 全 PASS、mean_cpi 3.160133088038037、Σinstructions=169,659、Σcycles=509,943；terminal_status 3（非法）= 4 例、2（HALT）= 52 例 → "4 例以非法指令终止" ✓；`00-halt.s`、`halt.s` CPI 均为 10.0 → "CPI 就是 10" ✓ |
| §2.3 迭代表：39→40→47→48→56 | 终值 56/56 与基线 summary 一致；中间通过数为迭代记录（无独立机器证据，合理） |
| §2.4 审计摘要：0 BLOCKER/0 MAJOR（1 MINOR…） | `results/lab2_1/audit_report.md:96`：BLOCKER 0 / MAJOR 0 / MINOR 1（F-01）/ NOTE 7 ✓（§4.3 省略了 MINOR/NOTE 数，见检查 7） |
| §3.3：2220 组随机参数、120 帧协议、40 次复位取消、5 种公开几何 × P_OC 1–4 | `results/lab2_2/audit_report.md:106-107` 逐项一致 ✓（5×4=20 帧×6 case? 原文"5 public geometries × P_OC 1–4 = 120 frames + 40 aborts"，即每种几何×P_OC 多帧；数值一致） |
| §3.3 "每个配置都重新跑全量 10/10 并单独综合" | manifest 9 个配置 `sim.all_passed=true`、`dse.status=ok`、`timing_met=true` ✓ |
| §4.2 复现命令 | `lab2/lab2_1/Makefile` 有 `xrun`/`dse` 目标且 `dse` 接受 `SIM_SUMMARY`（`--sim-summary`）与 `DSE_ARGS`；`lab2/lab2_2/Makefile` 有 `xrun`/`dse` 且接受 `DSE_ARGS` ✓；`make xrun` 期望输出与 `sim_pipe-fwd/summary.json`、sim_P_OC1 日志一致 |
| **例外（已在 F2 列出）** | 表 1 描述列的 "MULQ N 拍" 与 RTL/audit_variants/notes 的 `1+64/MUL_BITS` 额外停顿（EX 共 `2+64/MUL_BITS`）差 1 拍额外停顿（表内数字指标本身不受影响） |

---

## 4. 问题清单与建议改写（汇总）

> 以下改写文本可直接用于 `report/build_report.py`（注意：21:48:52 的源码版本已自行修复 F1 的 §1 句、F2 的表格/正文拍数、F7 的 difftest2 句子与 §4.3 的 330 组、§4.3 的 lab2_2 MINOR/NOTE 计数、F5 的"非文档"限定；**但 21:40 的 HTML/PDF/zip 仍全部是旧文案**，必须重新 `build_report.py` + 重新打包，并同步更新 manifest/MANIFEST/zip hash）。

### F1（MEDIUM，A + zip PDF）§1 洁净室"面积"过度声明
- 证据：PDF 文本（去空白）"…两个实验都通过洁净室复现确认过：把提交的模块覆盖回原始包，测试结果、周期数、面积都与提交一致。"；`results/lab2_1/cleanroom_repro/README.txt`（仅 xrun，证据目录只有 README.txt/cases.csv/summary.json）；`results/lab2_2/cleanroom_repro/README.txt` + `sim.log`（仅 `make xrun`）；zip `EVIDENCE_OPTIONAL/lab2_*/cleanroom_repro/*` 无任何 Genus 产物；§2.4/§4.3 的洁净室句子均不提面积。`build_report.py:317`（21:48）已改为不含面积的版本。
- 建议终稿：**采用 `build_report.py:317` 现有版本**：
  "给定文件一个都没改：…节点与工作区里的给定文件逐个做了 SHA-256 比对。两个实验都做了洁净室复现：只把提交的模块覆盖回原始包，其余保持原样，重跑公开测试，测试结果与周期数都与提交逐例一致（lab2_1 56/56 且 cases.csv 逐字节一致；lab2_2 10/10 且三帧 1710 周期一致）。面积没有在洁净室里重新综合，来自同一份 RTL 快照（rtl_fingerprint 校验一致）的提交综合结果。"
  （并可把"给定文件"计数精确化，见 F5。）

### F2（MEDIUM，A + zip PDF）§2.5 迭代乘法器拍数描述与 RTL/审计/notes 矛盾
- 证据：见 §2.7 表第 2 行（`ex_stage.v:74,86-113`；`audit_variants.md:34-39,44`；`lab21_dse_analysis.md:155`；`13-matrix` Δcycles=9201 等）。
- 建议终稿：**采用 `build_report.py:34-39` 与 `:360` 的 21:48 版本**：
  - 表 1 描述列：
    - `iter-mul32`：`MUL_CYCLES=2 次迭代（MULQ 在 EX 占 4 拍：额外停顿 3 拍）`
    - `iter-mul16`：`MUL_CYCLES=4 次迭代（MULQ 在 EX 占 6 拍：额外停顿 5 拍）`
    - `iter-mul8`：`MUL_CYCLES=8 次迭代（MULQ 在 EX 占 10 拍：额外停顿 9 拍）`
    - `iter-mul4`：`MUL_CYCLES=16 次迭代（MULQ 在 EX 占 18 拍：额外停顿 17 拍）`
    - `iter-mul2`：`MUL_CYCLES=32 次迭代（MULQ 在 EX 占 34 拍：额外停顿 33 拍）`
    - `iter-mul1`：`MUL_CYCLES=64 次迭代（MULQ 在 EX 占 66 拍：额外停顿 65 拍）`
  - §2.5 正文："用 64/MUL_BITS 次迭代（MULQ 在 EX 占 64/MUL_BITS+2 拍，其中额外停顿 1+64/MUL_BITS 拍）换掉组合乘法器…"

### F3（MEDIUM，D + git/GitHub）终态未提交/未推送，仓库读到的 notes/PDF/zip 过期
- 证据：§1 表"HEAD vs 交付物"；`git status --short`（21:49:00）：21 个 M + 大量 `??`；HEAD notes 旧快照条目见 §2.3(b)。
- 建议：**优先做**：在三方核对完成后执行一次提交并推送（`report/` 终稿 PDF/HTML/build_report.py、`submission/Lab2_Report_team12.zip` 与解包目录、`report/notes/*.md` 终态、`results/verify/difftest2_summary.*`、`configs/lab2_1/pipe-fwd/`、`submission/.../cleanroom_repro/`、更新后的 `results/*/audit_variants.md`、`results/*/lint_report.md`、`results/lab2_*_final` 校验文件），并在 §4.3 写明提交号与时间。
- 若截止前无法提交，报告 §1/§4.3 改写：
  - §1："代码全程用 git 管理；里程碑已提交并推送到 GitHub 远端（`ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2`，最新提交 `64e7afc`，2026-12-16 21:31）。交付前的最终润色、重新打包与复核记录为 21:40–21:48 的工作区更新，未包含在该提交中。"
  - §4.3："版本管理：本地 git 仓库 + GitHub 远端（`ghvh965/AI-Aided-Digital-System-and-Architecture-Design-lab2`）；提交 `64e7afc` 已推送、可回滚；最终交付的 PDF/zip 与复核更新为工作区版本（未提交）。"
- 若决定不提交 notes，则至少把 `report/notes/*.md` 从仓库移出或覆盖为终态，否则 GitHub 上"10 个配置/待补/teamXX/PENDING.txt"必定被读到。

### F4（LOW-MED，A + zip PDF）"逐拍"措辞
- 证据：`results/lab2_1/difftest/difftest.py:5-7,162-192`；`results/verify/difftest2_summary.md`（"cycle counts allowed to differ between microarchitectures"）；`difftest_summary.txt` 各变体 cycles 与 base 不同（如 g01-mixed base=689, nofwd=743）却判 MATCH。
- 建议：3 处"逐拍差分"/"逐拍 writeback.out/memory.out"改为"逐行比对 commit 轨迹（writeback.out）与最终内存（memory.out）文本"；并在首次出现处加"（终止状态与指令数一致；周期数允许不同）"。

### F5（LOW，A + zip PDF）"22 个给定文件"
- 证据：`results/verify/given_files_integrity.md`（lab2_1 417 given = 25 other + 112 test_progs + 280 golden_result；workspace 137/137；golden_result 不在 workspace）。
- 建议终稿（§4.3）：
  "给定文件哈希：节点上 417 个给定文件（25 个脚本/支持文件：Makefile、run_tests.sh、sys_defs.vh、testbench 2、run 2、dse 6、tools 6、regfile.v/icache.v/cachemem.v；另有 112 个 test_progs 与 280 个 golden_result）与工作区 137 个给定副本全部与原始包 SHA-256 一致（golden_result 按约定不复制到工作区，仅在节点核对 280/280）。"
  若需保留短句：把"22 个给定文件"改为"22 个给定脚本/支持文件（不含 test_progs 与 golden_result）"。
  §1 同步加一句"（工作区按约定不含 golden_result，golden_result 280 个仅在节点核对）"。

### F6（LOW，A + zip PDF）§2.5 括号句
- 现文（HTML/PDF）：`共完成 14 个配置的综合（另有仿真完成但尚未综合的配置：无）。`
- 建议：删去括号，改为"共完成 14 个配置的综合，14 个配置全部 56/56 通过且 `timing_met=true`。"（或"（无仅仿真未综合的配置）"；并在 `build_report.py:351` 当 `sim_only_txt=="无"` 时不渲染括号。）

### F7（LOW，A + zip + results）第二轮差分（30 程序 × 9 变体 = 270 组）缺失
- 事实：`results/verify/difftest2_summary.{md,json,txt}`：30 程序（原 20 + 新 10：n21–n28-mixed、n29/n30-mul），9 个变体（pipe-earlyld、pipe-bid、pipe-nohaz、pipe-alusub、pipe-combo、iter-mul16、iter-mul32、iter-mul4、iter-mul2），270 组变体-基线对比，全部 MATCH、0 失配；`created_utc=20261216T133039Z`、`finished_utc=20261216T133338Z`。证据为未跟踪文件，不在 zip、不在 git、不在 21:40 报告、不在 notes。
- 与"20 程序 × 3 变体"关系：二者不矛盾；zip 内 `difftest_summary.json` 确为 20 程序 × 3 变体 = 60 组对比。原报告"20 个随机程序…在基线和三个变体上"是对已打包证据的准确描述，不构成误述；但 30 程序/270 组是更强证据（覆盖 pipe-combo 等 9 个变体，即除基线外全部变体中的 9/13），却未利用。
- 建议：采用 `build_report.py:342/428`（21:48）新增句："此后又把随机差分扩展到 30 个程序（原 20 个加 10 个新生成的）与 9 个较新变体（含 pipe-combo），共 270 组对比，writeback.out、memory.out、终止状态和指令数全部一致，0 失配。"；§4.3 写"随机程序差分测试（20 程序 × 3 变体 + 30 程序 × 9 变体，共 330 组）0 失配"。同时把 `difftest2_summary.{md,json,txt}` 放入 `EVIDENCE_OPTIONAL/lab2_1/difftest/`（需重新打包并刷新 manifest/MANIFEST 哈希），或在报告中注明证据位于工作区 `results/verify/`。`notes/repro_guide.md:52` 同步补一句。

### F8（LOW，zip 内证据）`EVIDENCE_OPTIONAL/lab2_2/audit_report.md` 正文过期（文末已声明覆盖）
- 证据：zip 内该文件与工作区同哈希（30,692 B）。:163 "At audit close, TK2/TK3/TK5 had… only frame_cycles.txt… no DSE summary.json/run_manifest.json yet"；:164 "`report/` currently contains only assets…the README §4 experiment report document…is **pending**"；:175 F4 "Experiment report document not yet written…"；:191 "…complete or clearly separate the P_K variant (TK2/TK3/TK5) DSE artifacts"；:160 Pareto 仅 P_OC1/2/3。文末 :194-205 "Post-audit addendum (2026-12-16, appended after DSE sweep completed) … supersede the 'pending / not yet available' notes in F4 and the DSE table." 已声明覆盖，且 zip 内有最终报告 PDF 与 9 个配置的 DSE 记录。
- 建议：若可重新打包，把正文 :163/:164/:175/:191 加"[Superseded by Post-audit addendum §末尾]"前缀或直接改写为"截至 21:45 已全部完成"；若不便改，至少保持 addendum 位置显眼（当前在文件末尾，需滚动 30 KB）。不改也不算虚假陈述（有时间限定 + addendum），故定 LOW。

### F9（LOW，工作区 C 层）`design_note.md` / `audit_variants.md` / `lint_report.md` 过期"未综合"
- 见 §2.4 表；均**不在 zip**。最易被看到的两处：`configs/lab2_1/pipe-alusub/design_note.md:56` 与 `configs/lab2_1/pipe-earlyld/design_note.md:130`。
- 建议：按 §2.4 表替换为最终综合数字；`audit_variants.md`/`lint_report.md` 在文件头加一行"（注：本文件写于综合前；截至 21:30 14 + 9 配置已全部综合，见 results/lab2_*/dse_*/summary.json）"并把 :42/:391/:564/:566/:574（lab2_1）与 :20-24/:143/:225/:233（lab2_2）标注 superseded。若会 commit，务必处理，否则仓库读者会看到"variants 未综合/已审 12 个".

### F10（LOW，A + 证据位置）"6+3"归属与 lab2_1 变体审计缺位
- 证据：`results/lab2_2/audit_variants.md:27`（6 T + 3 N，9 个：T=P_OC1/P_OC2/P_OC3/P_OC3_TK2/P_OC3_TK3/P_OC3_TK5；N=P_OC3_TK9/P_OC2_TK2/P_OC3_TK2_OVL）；`results/lab2_1/audit_variants.md:44-47`（T 2=pipe-alusub/serial；N 10=pipe-nofwd/iter-mul1/2/4/8/16/32/pipe-nohaz/pipe-bid/pipe-earlyld；SUSPECT 0；12 变体，无 pipe-combo）；两文件均不在 zip。
- 建议：按 §2.7 表最后一行改写 §2.4 句；并在 §4.1 的 `EVIDENCE_OPTIONAL/` 描述中补"（变体审计明细见 `results/lab2_{1,2}/audit_variants.md`，属工作区记录）"或刷新后打包。

### 其他观察（不构成矛盾，供参考）
- 历史路径卫生：`MANIFEST.txt` 第 2–3 行与 `manifest.json` 的 `workspace`/`original_package_dir` 以及各 `<- C:/Users/DELL/...` source 列含本机绝对路径（`C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab`、`C:/Users/DELL/Downloads/lab2/lab2`）。不影响哈希与一致性，但提交给助教时属信息暴露；`notes/git_inventory.md` 自己也提到过。
- `MANIFEST.txt:10` 模板行"report PDF (PENDING.txt placeholder if not yet produced)"与实际"无 PENDING.txt、PDF 已内嵌"无关但易混淆，可在下一次打包时删掉。
- `report/notes/paper_scout_*.md` 为未跟踪的文献笔记，与提交内容无冲突。

---

## 5. 建议动作顺序（按投入/收益）

1. **重建并重打包**（消除 F1/F2/F4（若一并改）/F6/F7 正文）：先改 `build_report.py` 的 §2.5 括号句与"逐拍"→"逐行比对"（F6/F4），运行 `build_report.py` 生成 HTML → 导出 PDF；若要把 difftest2 写进报告，同步确认 30 程序 × 9 变体 = 270、合计 330 组，并把 `results/verify/difftest2_summary.{md,json,txt}` 拷入 `submission/Lab2_Report_team12/EVIDENCE_OPTIONAL/lab2_1/difftest/`（或只引用路径）；然后运行 `report/package_submission.py` 重建解包目录与 zip，校验新 PDF 与 zip 内 PDF、manifest/MANIFEST 哈希一致、pending=0。
2. **修 2 个 design_note**（F9，1 分钟）：pipe-alusub:56、pipe-earlyld:130 改为实测综合数字；顺手给 audit_variants/lint_report 加 superseded 头注。
3. **修 notes/仓库状态**（F3）：确保 notes 终态已落盘（工作区 21:44–21:48 版本已是终态，但 HEAD 仍是旧版）；把交付物、notes、difftest2 证据、pipe-fwd config、cleanroom_repro、修改过的 design_note/audit 提交并推送，或按 F3 改写 §1/§4.3 的 git 措辞。
4. **可选**：F8 在 zip 内 lab2_2 audit_report 正文加 superseded 标记（会改变 zip，需要与第 1 步一起做）；F10 明确 6+3 的归属并补 lab2_1 变体审计说明；F5 精确化"22 个给定文件"。

---

## 6. 局限与时间戳备忘

- 未执行任何 git 写操作；`git remote -v/log/status/show/branch` 为只读。`git show HEAD:...` 读取的是本地上游引用与本地 main 一致的 `64e7afc`；未联网验证 GitHub 远端实时头（`git status -sb` 显示 `main...origin/main` 无 ahead/behind，按本地 remote-tracking 判定同步）。
- 并发编辑：`report/build_report.py` 在 21:43→21:48:52 间被改动（已包含 F1/F2/F5/F7 部分修复）；`report/notes/*.md` 在 21:40–21:48 间被刷新（已消除 §2.3(a) 旧矛盾，但未提交）；`configs/lab2_1/pipe-combo/design_note.md` 21:41:08 后未再变。若在本文件写入后（21:50 之后）这些文件或 HTML/PDF/zip 又被重建/提交，请以新哈希重新核对 §1 表与 F3。
- 本轮逐字节验证覆盖：zip 394 条目（与解包目录 0 差异）、manifest 392 条哈希（0 失败）、203 个 zip 配置文件对工作区 configs/results（0 失败）、PDF↔zip PDF↔manifest↔MANIFEST（同哈希）、HTML/PDF 文本关键句（8 处定位）、报告 23 行表格（0 偏差）、Pareto 两处（重算一致）、日期全量扫描（仅 2026-12-16）。
