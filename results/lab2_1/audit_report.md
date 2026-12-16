# Lab 2-1 只读审计报告 — `rtl_pipe-fwd`

- 审计对象：`results/lab2_1/rtl_pipe-fwd/`（pipeline.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v 学生实现；regfile.v, icache.v, cachemem.v 给定模块）
- 对照规范：`lab2/lab2_1/README.md`, `DSE_AREA.md`, `sys_defs.vh`, `testbench/testbench.sv`, `testbench/mem.v`, `run/run_tests.py`, `run/common.py`, `dse/core_area.v`, `dse/rtl.f`
- 原始模板/原版对照：`C:/Users/DELL/Downloads/lab2/lab2/lab2_1/`
- 已确认被审快照与验证记录一致：`sim_pipe-fwd/summary.json` 56/56 PASS，`all_passed=true`，`eligible_for_comparison=true`，`mean_cpi=3.160133088038037`，`rtl_fingerprint=06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d`，`validation_fingerprint=bedbd8b4b8569f295087aafaed367ce0ee30e0c5a8d8eb9b51d6b24cbe152b67`；其 `input_files` 中 9 个 RTL 文件 sha256 与 `results/lab2_1/rtl_pipe-fwd/` 逐字节一致。`dse_pipe-fwd/summary.json` 使用同一 `rtl_fingerprint`：`cell_area_um2=150491.32`，`cell_count=34294`，`worst_slack_ns=18.944`，`timing_met=true`，`eligible=true`。

被审快照 sha256：

| 文件 | sha256 |
|---|---|
| pipeline.v | `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c` |
| if_stage.v | `f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0` |
| id_stage.v | `5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa` |
| ex_stage.v | `15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe` |
| mem_stage.v | `a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559` |
| wb_stage.v | `bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4` |
| regfile.v | `1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa` |
| icache.v | `c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1` |
| cachemem.v | `36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508` |

---

## 1. 顶层 `pipeline` 端口与提交接口

**端口/位宽**：`pipeline.v:4-34` 与模板 `Downloads/.../verilog/pipeline.v:5-35` 逐项一致（clock/reset、mem2proc_*、proc2mem_*、pipeline_completed_insts[3:0]、pipeline_error_status[3:0]、pipeline_commit_wr_data[63:0]、pipeline_commit_wr_idx[4:0]、pipeline_commit_wr_en、pipeline_commit_NPC[63:0] 及全部 15 个调试输出）。`testbench.sv:47-81` 的命名端口连接全部对应，无缺连/错宽。子阶段在模板端口之外新增的内部端口（if_stage 的 `front_stall`、id_stage 的 `id_dest_we_out/id_rs*_idx_out/id_uses_rs*_out`、ex_stage 的 `ex_branch_target_out`、wb_stage 的 `mem_wb_reg_write/mem_wb_illegal`）属于 README 允许的“内部阶段可增加控制端口”。

**提交语义**：
- `pipeline_completed_insts`：`pipeline.v:360`，`(mem_wb_valid_reg && !mem_wb_illegal_reg) ? 4'd1 : 4'd0`，恒为 0/1。
- `pipeline_error_status`：`pipeline.v:361-363`，`mem_wb_valid && illegal ? HALTED_ON_ILLEGAL(3) : mem_wb_valid && halt ? HALTED_ON_HALT(2) : NO_ERROR`。HALT 与提交记录同拍（同一 `mem_wb` 寄存器组），`completed_insts=1`；非法指令 `completed_insts=0`、不产生提交记录、同拍报错 3。与 `testbench.sv:173-198` 的记录/结束顺序一致。
- `pipeline_commit_NPC`：`pipeline.v:367` 直接取 `mem_wb_NPC_reg`；该值沿 `if_stage.v:20,32`（`npc = pc+4`）→ `pipeline.v:388 → 424 → 460 → 492` 逐级传递，对分支/跳转也始终是“该指令 PC+4”，符合规范。
- `pipeline_commit_wr_*`：`wb_stage.v:19-22`，`reg_wr_en_out = valid && mem_wb_reg_write && (dest != ZERO_REG) && !illegal`。r31 写使能被两处抑制（id_stage 对 BR/BSR/JSR 的 `dest_we=(ra != 31)`，wb_stage 统一再判一次）；r31 读由给定 regfile 返回 0；前递条件也排除 r31（`pipeline.v:269-272`）。
- 复位值：`pipeline.v:374-502` 对全部流水寄存器、`if_stage.v:22-24`（pc）、`mem_stage.v:41-43`（state/tag）、`pipeline.v:202-206`（imem_fill_*）、`pipeline.v:277-281`（wb_hold_*）均有复位。id_stage 的 always @* 有完整默认值并用 `if_id_valid_inst` 门控，缓存未命中期间 `if_id_IR=X` 时所有控制输出仍为确定的 0（`id_stage.v:78-93, 205-226`）；`cachemem.v:28` 的 `rd1_valid` 因 valids 复位为 0，`0 && X = 0`，`Imem_valid` 启动时为确定 0。TB 检查的 `completed/status/proc2mem_command/addr/data(store)/commit_NPC/wr_en/wr_idx/wr_data` 无 X 泄漏路径（load 的 `proc2mem_data` 可能为寄存器旧值，仅 STORE 被 TB 检查，`testbench.sv:166-167`）。

**结论**：第 1 项符合规范；未发现 BLOCKER/MAJOR。

## 2. 指令译码与执行

- 译码字段：`id_stage.v:42-49`，opcode=[31:26]，Ra=[25:21]，Rb=[20:16]，Rc=[4:0]，fn=[11:5]，literal bit=IR[12]，pal_fn=[25:0]。literal 位位置与 8 位 literal 位域正确（`ex_stage.v:26` 取 IR[20:13] 零扩展 8 位）。
- 访存：`id_stage.v:101-125`，LDA(0x08)：dest=Ra，opA=Rb，opB=sext16，ADDQ，不访存、`uses_rs2=1`；LDQ(0x29)：同上且 `rd_mem=1`；STQ(0x2d)：`wr_mem=1`，`uses_rs1=1`(Ra 为数据)、`uses_rs2=1`(Rb 为基址)。`ex_stage.v:24,27,35`：opA 选 Rb（`OPA_RB=1` → `op_a = id_ex_regb`），disp16 = `{{48{IR[15]}}, IR[15:0]}`（正确 64 位符号扩展）。`pipeline.v:464` 将 `ex_ra_fwd`（Ra 前递值）作为 store data；`mem_stage.v:31` 地址按 8 字节对齐 `{alu_result[63:3],3'b000}`。
- ALU：`id_stage.v:126-183` 支持 README 要求的全部函数：INTA = ADDQ(0x20)/SUBQ(0x29)/CMPULT(0x1d)/CMPEQ(0x2d)/CMPULE(0x3d)/CMPLT(0x4d)/CMPLE(0x6d)；INTL = AND(0x00)/BIC(0x08)/BIS(0x20)/ORNOT(0x28)/XOR(0x40)/EQV(0x48)；INTS = SRL(0x34)/SLL(0x39)/SRA(0x3c)；INTM = MULQ(0x20)；其余 fn 置 illegal 并清 `dest_we`。literal 选择 `opb_sel = lit ? OPB_LIT : OPB_RB`（`id_stage.v:130`），`uses_rs2 = !lit`（`:132`）。`ex_stage.v:40` 移位量 `shamt = op_b[5:0]`（低 6 位，寄存器/literal 均正确）。`ex_stage.v:47-63`：`op_a >> shamt`（无符号逻辑右移），`$signed(op_a) >>> shamt`（算术右移）；CMPLT/CMPLE 用 `$signed` 64 位有符号比较，CMPULT/CMPULE 用无符号比较；CMPEQ 相等；MULQ `op_a * op_b` 赋值给 64 位目标，取低 64 位（64 位回绕）。
- 控制流：`id_stage.v:184-195`，BR(0x30)/BSR(0x34)：`uncond_branch=1`，`dest_we=(ra != 31)`，`opb_sel=OPB_BRDISP`；条件分支 BLBC/BEQ/BLT/BLE/BLBS/BNE/BGE/BGT 均 `cond_branch=1, uses_rs1=1`（Ra 为被测试寄存器）。`ex_stage.v:68-81` 条件全部基于 `id_ex_rega`（已前递的 Ra），有符号比较用 `$signed(...)` 与 0 比较，语义正确。`ex_stage.v:28` 分支位移 `{{41{IR[20]}}, IR[20:0], 2'b00}`（21 位符号扩展后左移 2，位宽 64 正确），`ex_stage.v:86` 目标 = `id_ex_NPC + brdisp`（相对 PC+4）。`ex_stage.v:83-89` JSR 组(0x1a)：目标 = `id_ex_regb`（Rb 前递值），link = `id_ex_NPC`（PC+4），`id_stage.v:196-201` `dest_we=(ra != 31)`，故 RET(Ra=31) 只跳转不写；JMP/JSR/RET/JSR_CO 统一按“目标=Rb，链接=Ra(非31)”处理，语义自洽。`id_stage.v:95-100`：PAL 中仅 `PAL_HALT(0x555)` 为 halt，其余 PAL 非法。
- 前递覆盖了分支条件（Ra）、JSR 目标（Rb）、STQ 数据（Ra）与基址（Rb）：`pipeline.v:266-267` 以 `id_ex_IR_reg[25:21]/[20:16]` 作为源索引，`pipeline.v:289-297` 给出 `ex_ra_fwd/ex_rb_fwd`；`id_stage` 的 `uses_rs1/uses_rs2`（`:67-68, 91-92, 107, 116, 123-124, 131-132, 187, 193, 200`）与各指令真实读寄存器集合一致，load-use 冒险检测不漏（含 literal 指令不依赖 Rb）。

**结论**：第 2 项与 README/sys_defs 编码一致，未发现功能性译码/执行错误。

## 3. 微架构正确性推理（5 级 IF/ID/EX/MEM/WB）

**冒险/停顿/前递（pipeline.v）**
- 前递优先级 `ex_mem > mem_wb > wb_hold > id_ex_rega_reg`（`:289-297`），按程序序由新到旧，正确；来源有效性均要求 `valid && dest_we && dest != 31`（`:269-272`）。
- load-use 停顿（`:337-340`）：`id_ex_valid && id_ex_rd_mem && dest!=31 && if_id_valid && (uses_rs1/2 命中)`。停顿拍：if_id 保持、pc 保持（`front_stall=mem_stall||load_use_stall`，`:342`）、id_ex 插入气泡并清 `valid/rd_mem/wr_mem/dest_we/cond/uncond/halt/illegal`（`:414-422`）；被等待的 load 正常进入 ex_mem。MEM 等待期间 `mem_stall_w` 冻结全部流水寄存器（`:379,412,457,486`），且 mem_wb 在停顿拍被清 valid（`:486-490`），避免重复提交。load 完成拍 load 进入 mem_wb、依赖者进入 EX，经 `mem_wb` 前递取得 load 数据；依赖链/背靠背 load 分析无遗漏。
- 气泡惰性：重定向/load-use 插入的气泡保留了旧的 IR/NPC/操作数字段但 `valid=0` 且控制位清零，`ex_stage` 的 `ex_take_branch=uncond|(cond&cond_true)` 在控制位为 0 时为 0，`redirect = id_ex_valid && ...` 也为 0，`mem_stage` 的 `is_mem` 由 `ex_mem_valid_reg` 门控（`:322-323`），故气泡不产生分支/访存/写回副作用。
- 重定向（`:335`）：`redirect = id_ex_valid && ex_take_branch_w && !mem_stall_w`；分支在 EX 判定，同拍 ex_mem 捕获分支、if_id 与 id_ex 清为气泡、`if_stage` pc 取目标（`if_stage.v:25-26`）。`mem_stall_w` 时重定向被抑制并保持，停顿解除后重新判定。分支惩罚 2 拍，顺序 fetch 每拍推进。

**总线仲裁与响应门控**
- `pipeline.v:223-225`：`proc2mem_command/addr/data` 以 `dmem_command != BUS_NONE` 为优先选择 dmem，否则 imem；`proc2mem_data` 无 dmem 时驱动 `64'd0`（无 X）。dmem 的 `mem_stage.v:28-30` 在 `S_WAIT` 时 `req=0` 即释放总线，因此 load 等待期间 icache 仍可独占总线，二者不会死锁；icache 未命中请求每次只在 `miss_outstanding && !changed_addr` 时发出，响应非零后即撤销（`icache.v:67-75, 82-84, 86-103`，给定模块）。
- `imem_resp_gated = (imem_command!=NONE && dmem_command==NONE) ? mem2proc_response : 0`，`dmem_resp_gated = (dmem_command!=NONE) ? mem2proc_response : 0`（`:227,231`）。若 imem 请求在某一 negedge 被存储器接受、但下一 posedge 前 dmem 抢占总线，则 icache 该拍看到响应 0，`unanswered_miss` 保持 1 并在 dmem 释放后自动重发；旧事务数据稍后返回因 tag/行不匹配被丢弃，属于自恢复的低效而非错误。
- 填充门控（`:194-220`）：`cachemem_wr_en = data_write_enable && imem_fill_pending && (mem2proc_tag==imem_fill_tag) && fill_line_match`。`data_write_enable`（icache）要求其 `current_mem_tag == mem2proc_tag != 0`；`fill_line_match` 用 `if_stage_pc[31:3] == imem_fill_line` 防止重定向把旧行数据写入新行索引/标签；mem 的 tag 在数据返回前不会被复用（`mem.v:63-99`），因此 dmem 返回 tag 不会误触发 imem 填充，单一 `imem_fill_*` 槽在重定向/写错路径时被新接受覆盖并靠 tag 比较丢弃旧响应，无标签混用。

**mem_stage FSM（mem_stage.v）**
- `S_IDLE/S_WAIT`（`:21-61`）：store 的 `done = accepted && wr_mem`，load 的 `done = data_ready`（`state==S_WAIT && tag!=0 && Dmem2proc_tag==tag`）；`accepted` 需 `req && response!=0`。`mem_stall_out = is_mem && !done`。load 数据 `mem_result_out = ex_mem_rd_mem ? Dmem2proc_data : ex_mem_alu_result`，在 `data_ready` 拍组合直通并在下一 posedge 写入 `mem_wb_result_reg`，正确；store 在 ex_mem 周期内的 negedge 被 mem 采样写入（`mem.v:54-100`），随后 posedge 流水推进，时序自洽。
- 潜在脆弱点见 F-03：`accepted` 对“陈旧的非零 `mem2proc_response`”没有事务归属区分；在给定 mem.v 的半周期时序（posedge 0、negedge 2.5、响应 3.5ns、下一 posedge 5）下证明无错误：store 仍会在本周期 negedge 被采样；load 的 `tag` 在 posedge 捕获时已是 negedge 后的新 tag（若未被接受则 response=0 不迁移状态）。仅作为非阻塞 NOTE。

**其它检查**
- 组合 always 块均有完整默认/全分支（`id_stage.v:78-93`、`ex_stage.v:31-38,45-66,69-81`），无 latch；无多驱动；所有 reg 先声明后使用；`default_nettype none` 下无隐式网线；学生模块无 `initial`/延时/SystemVerilog-only 语法（仅 `$signed`、`localparam`、`always @*` 等 Verilog-2001）。`mem_stage.v:46-59` 的 1 位 `state` case 覆盖全部取值。

## 4. DSE/面积边界与可综合风格

- `dse/core_area.v:22-39` 只连接公共接口，全部调试输出悬空（`:34-38`）。RTL 内部逻辑不依赖顶层调试输出：调试口只是 `pipeline.v:369-371` 与 `:40-42, 60-62, 76-78, 89-91` 的只读别名，内部消费的是内部 reg/wire（`if_stage_npc/ir`、`if_id_*_reg` 等）。去掉调试口不影响功能。
- 可综合风格：学生 6 个模块无 `initial`、无 `#` 延时、无层次引用/系统任务；`$signed` 比较/移位可综合；无黑盒。与 `dse_pipe-fwd/summary.json`（Genus 成功、`status=ok`、`timing_met=true`、`worst_slack_ns=18.944`、`cell_area_um2=150491.32`）相符。
- `dse/rtl.f`（`lab2/lab2_1/dse/rtl.f:3-11`）恰好列出 9 个文件：pipeline.v, regfile.v, icache.v, if_stage.v, id_stage.v, ex_stage.v, mem_stage.v, wb_stage.v, cachemem.v；无 testbench、无多余文件；其 sha256（`2342b07e...`）与仿真/DSE summary 的 `input_files` 一致。
- **注意（非 RTL 缺陷）**：当前工作区 `lab2/lab2_1/verilog/pipeline.v`（sha `7755ae25...`）是“无前递停顿”变体，匹配 `sim_pipe-nofwd/summary.json`（rtl_fp `bb091cd6...`），并非本次被审的 `rtl_pipe-fwd` 快照（`03b0386f...`）。工作区 `lab2/lab2_1/` 还缺少 `golden_result/`（仅存在于 Downloads 原包）。见 F-07。

## 5. 是否存在“作弊/捷径”

未发现。证据：
- 学生 6 个文件中无 PC 常量比较、无指令字常量匹配、无测试名/文件名判断、无 `$display/$finish/$readmem/$fopen`、无层次引用、无 `initial`；`pipeline.v` 等也没有 `32'h.../64'h...` 长常量。
- 译码是通用 opcode/function 字段译码（INTA/INTL/INTS/INTM/LDA/LDQ/STQ/BR/BSR/条件分支/JSR 组/PAL），ALU 为通用运算器，访存为通用 FSM，缓存控制为通用 tag/索引比较；未修改任何给定模块、测试平台、存储器模型或 golden。
- `diff -rq` 与 sha256 显示：`regfile.v/icache.v/cachemem.v` 与 Downloads 原版完全一致；`sys_defs.vh`、`testbench/*`、`run/*`、`dse/*`、`test_progs/*`、`Makefile` 与 Downloads 原包完全一致（仅 6 个学生 verilog 文件不同，且只缺少 golden_result 目录）。

---

## 6. 审计发现表

| ID | 严重级别 | 位置 (file:line) | 描述 | 建议修复 |
|---|---|---|---|---|
| F-01 | MINOR | `pipeline.v:360-363`；`mem_stage.v:27-39`；`if_stage.v:22-29` | 设计没有在 HALT/非法指令处停止取指和冲刷更年轻的指令：当 HALT/非法指令到达 WB 的那一拍，紧随其后的指令正处于 MEM，若它是 STQ 会在同一拍 negedge 产生真实的存储器写副作用（TB 在 HALT/非法报错拍 dump 内存）；此外取指会越过 HALT/非法指令继续（理论上在 64 KiB 末尾可能越界触发 TB fatal）。对固定 56 例不触发：已核对 4 个非法结束用例的 0xdecaf 之后均紧跟 0x555(HALT)，52 个 HALT 用例的 HALT 之后均非访存指令；全部通过。 | 在 `mem_wb_halt`/`mem_wb_illegal` 置位时抑制 dmem 请求（或在 HALT/非法进入 MEM/WB 时清空更年轻的 IF/ID/EX/MEM valid 并冻结 pc）。 |
| F-02 | NOTE | `mem_stage.v:31,39`；`pipeline.v:361-363` | 从不产生 `HALTED_ON_MEMORY_ERROR(1)`；地址低 3 位被静默清零对齐，越界/未对齐仅由 testbench fatal 检查。56 例中无期望状态 1 的用例（52 HALT + 4 illegal），不影响验收；如后续扩展需支持访存错误需另行实现。 | 如需该状态：在 MEM 检查 `alu_result[2:0]!=0 || addr >= MEM_SIZE` 并报错。 |
| F-03 | NOTE | `mem_stage.v:34-36`；`pipeline.v:231` | `accept` 判据 `Dmem2proc_response != 0` 未区分事务归属：`dmem_resp_gated` 仅按 `dmem_command != NONE` 选通，因此上一笔 imem/dmem 留下的非零响应会在本周期前半段让 store 的 `done/mem_stall` 提前撤销。依赖给定 `mem.v` 的 negedge 采样与 posedge 间隔（响应在 negedge+1ns 更新，下一 posedge 在 +5ns）才正确；load 的 tag 在 posedge 捕获时已是新响应。属可工作但脆弱、非直观的时序假设。 | 用“请求已在该 ex_mem 周期被接受”的状态位（例如记录已发请求的周期/首次 negedge 后标志）限定 accepted，或用响应 tag 与请求计数匹配。 |
| F-04 | NOTE | `pipeline.v:274-297` | `wb_hold_*` 第三级前递与 `mem_wb` 前递 + 给定 regfile 的 WB→ID 内部前递功能重叠（它与 regfile 由同一 `wb_reg_wr_en` 同时更新，值自洽，无功能错误），只是多出 ~70 个触发器及一个前递 mux 输入，增加面积/功耗。 | 可删除 `wb_hold` 分支，仅保留 `ex_mem`/`mem_wb` 前递（注意回归 56 例验证）。 |
| F-05 | NOTE | `ex_stage.v:22`；`id_stage.v:49`；`if_stage.v:7`；`wb_stage.v:7,9,10`；`pipeline.v:107-108,335` | 若干未使用信号（`jsr_fn`、`mem_wb_valid_inst` 输入、wb_stage 的 clock/reset/NPC/take_branch 输入、`last_index/last_tag`、`ex_mem_take_branch_reg/mem_wb_take_branch_reg`；重定向使用组合 `ex_take_branch_w` 而非寄存的 `ex_mem_take_branch_reg`）。仅 lint/可读性，不影响功能。 | 清理或加注释说明保留端口。 |
| F-06 | NOTE | `id_stage.v:35-40`；`ex_stage.v:24` | 内部 opa/opb 选择编码使用自定义 localparam（`OPA_RA=0, OPA_RB=1; OPB_RB=0, OPB_LIT=1, OPB_DISP16=2, OPB_BRDISP=3`），与 `sys_defs.vh:51-68` 的 `ALU_OPA_IS_* / ALU_OPB_IS_*` 数值不同；`ex_stage.v:24` 只区分 `opa==0` 与其他。模板阶段端口属内部接口，README 允许重定义，故不影响验收；但若复用 `sys_defs` 常量会语义错位。 | 可保留并注明内部编码，或对齐 sys_defs 定义。 |
| F-07 | NOTE | `results/lab2_1/rtl_pipe-fwd/pipeline.v` vs `lab2/lab2_1/verilog/pipeline.v` | 被审快照（sha `03b0386f...`，匹配 `sim_pipe-fwd`/`dse_pipe-fwd` 的 `rtl_fingerprint 06bee11...`）与当前工作区 `lab2/lab2_1/verilog/pipeline.v`（sha `7755ae25...`，无前递变体，匹配 `sim_pipe-nofwd` 的 `rtl_fingerprint bb091cd6...`）不同；其余 5 个学生文件一致。工作区 `lab2/lab2_1` 缺少 `golden_result/`。仅影响溯源/复跑，不影响被审快照结论。 | 确认最终提交/复现时使用哪一份 `pipeline.v`，并保证与 summary 指纹一致。 |
| F-08 | NOTE | 给定 `regfile.v:25-39` | 给定 regfile 无复位，读未写寄存器得到 X；依赖测试程序先写后读（56 例均满足），非学生 RTL 缺陷。 | 无需修改（给定模块禁止修改）。 |

**按严重级别统计**：BLOCKER 0，MAJOR 0，MINOR 1（F-01），NOTE 7（F-02…F-08）。

## 7. 给定模块未修改声明（含哈希）

以下给定模块与 `C:/Users/DELL/Downloads/lab2/lab2/lab2_1/verilog/` 原版以及工作区 `lab2/lab2_1/verilog/` 副本三方 sha256 完全一致，**未修改**：

- `regfile.v`：`1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa`
- `icache.v`：`c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1`
- `cachemem.v`：`36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508`

支持/验证文件（`sys_defs.vh`、`testbench/testbench.sv`、`testbench/mem.v`、`run/*`、`dse/*`、`test_progs/*`、`Makefile`）与 Downloads 原包逐字节一致；`dse/rtl.f` 仅列 9 个规定 RTL 文件、不含 testbench。学生 6 个模块均不同于原始空模板（符合预期）。

## 8. 总体结论

**PASS with notes（级联通过，附 1 项 MINOR 潜在健壮性问题与 7 项 NOTE）。**

被审 `rtl_pipe-fwd` 快照与规范在顶层接口、提交/错误语义、指令集子集译码执行、5 级流水冒险/前递/停顿/重定向、总线仲裁、icache 填充门控、mem FSM、DSE 边界、可综合风格及验收规则上均一致；已有 56/56 全通过记录（`mean_cpi=3.1601`，面积 `150491.32 µm²`，时序 `MET`，`worst_slack=18.944 ns`），且无作弊迹象、给定模块未修改。唯一 MINOR 项 F-01（HALT/非法后未冻结年轻指令，理论上允许紧随其后的 store 在报错同拍产生内存副作用）未被 56 例触发，不阻塞验收，但建议在后续版本修复以提升体系结构严谨性。

---

## Post-audit addendum (2026-12-16, appended after final packaging)

- The audit-time F-07 observation has been resolved: the workspace `lab2/lab2_1/verilog/pipeline.v` (and the whole 9-file
  `lab2/lab2_1/verilog/` tree) was restored to the audited baseline snapshot `results/lab2_1/rtl_pipe-fwd/`
  (sha256 of pipeline.v `03b0386f...`), matching `sim_pipe-fwd`/`dse_pipe-fwd` (`rtl_fingerprint 06bee11...`).
  The clean-room reproduction and the VCS cross-check both ran on exactly this audited baseline.
- `lab2/lab2_1/golden_result` is intentionally absent from the local mirror (a symlink on the node); the original
  given package remains in `Downloads/lab2/lab2`.
- All findings F-01 (MINOR) and F-02..F-08 (NOTE) remain as recorded; no RTL changes were made after the audit.
