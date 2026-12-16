# 附录 A  lab2_1（Alpha 教学子集 CPU）指令集参考表

> 适用范围：`lab2/lab2_1` 固定测试集（56 个程序）与基线实现 `results/lab2_1/rtl_pipe-fwd`。
>
> 依据：编码取自 `sys_defs.vh` 与 `test_progs/*.mem`（gas-alpha 产物）；语义取自 `id_stage.v`、`ex_stage.v`、`if_stage.v`、`mem_stage.v`、`wb_stage.v`、`pipeline.v`；提交行为由 `golden_result/*_writeback.out` 佐证。
>
> 标记约定：**实测** = 该机器码在 56 个 `.mem` 镜像中直接出现，且与对应 `.s` 源行及 PC 一一对应；**推导** = 按本文公式推出、测试集未使用该指令（或该操作数形态），仅供参考。

## 1. 指令格式总览

### 1.1 通用位域

```text
 31    26 25   21 20   16 15  13 12  11    5 4    0
+--------+-------+-------+------+--+--------+------+
| opcode |  Ra   |  Rb   | sbz  | L|   fn   |  Rc  |
+--------+-------+-------+------+--+--------+------+
   6 bit    5 bit   5 bit  3 bit  1   7 bit   5 bit
```

`opcode=IR[31:26]`；`Ra=IR[25:21]`；`Rb=IR[20:16]`；`sbz=IR[15:13]`；`L=IR[12]`；`fn=IR[11:5]`；`Rc=IR[4:0]`。同一组位在不同指令类中复用如下（RTL 按 opcode 分支各取所需，未用的位不检查）：

| 指令类 | opcode | 有效字段 | 取数规则 |
|---|---|---|---|
| 整数 ALU | 0x10 INTA / 0x11 INTL / 0x12 INTS / 0x13 INTM | Ra, Rb/[15:13], L, fn, Rc | L=0：opB = R[Rb]；L=1：opB = zext8(IR[20:13])（8 位字面量跨 Rb 与 [15:13]，bit13 为最低位）；fn 始终取 IR[11:5]；结果写 Rc |
| LDA / LDQ / STQ | 0x08 / 0x29 / 0x2D | Ra, Rb, disp16=IR[15:0] | IR[15:0] 整体是 16 位位移（无 L/fn）；Ra = 目的寄存器（STQ 为写数据），Rb = 基址 |
| 条件分支 | 0x38..0x3F | Ra, disp21=IR[20:0] | Ra 为被测寄存器；Rb 字段属于位移的一部分，分支不读 Rb |
| BR / BSR | 0x30 / 0x34 | Ra, disp21=IR[20:0] | Ra 为链接寄存器（Ra=31 不写）；位移编码与条件分支相同 |
| JMP / JSR / RET | 0x1A（JSR 组） | Ra, Rb | 目标地址 = R[Rb]；Ra≠31 时写 R[Ra]=PC+4；IR[15:0] 不参与行为判定 |
| CALL_PAL | 0x00 | PAL code = IR[25:0] | 26 位整体比较：仅 0x555 合法（HALT），其余非法 |

### 1.2 立即数 / 位移扩展（`ex_stage.v`）

- ALU 字面量：`zext8 = {56'b0, IR[20:13]}`，范围 0..255（无符号）。
- 访存位移：`sext16 = {{48{IR[15]}}, IR[15:0]}`，范围 -32768..32767。
- 分支位移：`brdisp = {{41{IR[20]}}, IR[20:0], 2'b00}`，即 `sext21(IR[20:0]) << 2`（按字节、4 字节对齐）；`target = PC + 4 + brdisp`（`ex_stage` 用 `id_ex_NPC`（=该指令 PC+4）加 `brdisp`）。
- 例（推导，位移公式校验）：`bgt $r1, foo`（位于 PC=0x34，目标 0x08）→ disp = -12 条 → 0xfc3ffff4；`blbc $r2, bar`（disp = -11 条 = -44 B）→ 0xe05ffff5；`bsr $r26, foo`（disp = -3 条 = -12 B）→ 0xd35ffffd；`br bar`（紧邻跳转，disp = +1 条）→ 0xc3e00001。

### 1.3 取指与 64 位字打包

- 外部存储器与 I-cache 以 8 字节（64 bit）为一行。`if_stage`：`if_IR = pc[2] ? line[63:32] : line[31:0]`，即 PC%8==0 取 64 位字的低 32 位，PC%8==4 取高 32 位；顺序执行 NPC=PC+4，故 4 条指令跨两行。
- `.mem` 每行 16 个十六进制字符 = 一个 64 位存储字：右 8 位（bits[31:0]）是较低地址（PC%8==0）的指令，左 8 位（bits[63:32]）是 PC+4 的指令（`vs-asm` 对 objdump 字节序做了重排）。例：`05-loop.mem` 首行 `40003520201f00ff` → PC=0x00：`0x201f00ff`（`lda $r0,0xff`），PC=0x04：`0x40003520`（`subq $r0,1,$r0`）。

### 1.4 寄存器与数据

- 32 个 64 位寄存器 R[0..31]；`regfile.v` 对 `$r31` 读恒为 0、写被丢弃（`wb_stage` 同时屏蔽写入 `$r31` 的写使能）。PC、运算与地址均为 64 位。
- 运算结果 64 位回绕；比较结果为 64 位 0/1；MULQ 只保留乘积低 64 位。
- 外部存储器 64 KiB（`MEM_SIZE_IN_BYTES`），仅按 8 字节对齐访问；`mem_stage` 将地址低 3 位清零（`{alu_result[63:3], 3'b000}`）；读延迟 4 周期（`MEM_LATENCY_IN_CYCLES`），发请求到数据返回期间流水停顿。

## 2. 已实现指令表（34 条原生助记符 + 伪指令）

约定：`R[x]` 为寄存器；`opB = L ? zext8(IR[20:13]) : R[Rb]`；`M64[a]` 为对齐双字存储；`sext16/sext21/zext8` 见 §1.2；`PC` 为该指令地址，顺序下一 PC 为 `PC+4`；"出处"列格式为 `程序@PC`（均为 `.mem` 中直接解码并与 `.s` 对应的实测值）。

### 2.1 访存（3 条）

| 助记符 | opcode / fn | 语义（伪代码） | 汇编示例 | 机器码 | 出处 |
|---|---|---|---|---|---|
| LDA | 0x08 / — | `R[Ra] ← R[Rb] + sext16(disp16)`（不访存） | `lda $r15, 1024` | 0x21ff0400 | objsort@0x38 |
| LDQ | 0x29 / — | `ea ← (R[Rb]+sext16(disp16)) & ~7; R[Ra] ← M64[ea]` | `ldq $r1, -24($r15)` | 0xa42fffe8 | all_JL@0xbc |
| STQ | 0x2D / — | `ea ← (R[Rb]+sext16(disp16)) & ~7; M64[ea] ← R[Ra]` | `stq $r3, -24($r15)` | 0xb46fffe8 | all_JL@0xb8 |

- 负位移示例同时验证 disp16 符号扩展；正位移示例：`stq $r2, 8($r0)` = 0xb4400008（objsort@0x0c）。
- 任务给定示例 `lda $r1, 0x10` = 0x203f0010（推导：`0x08<<26 + 1<<21 + 31<<16 + 0x10`），56 个 `.mem` 中未出现该具体编码。

### 2.2 整数 ALU（17 条；每条均支持 L=0 寄存器形式与 L=1 字面量形式）

| 助记符 | opcode / fn | 语义（伪代码，结果写 R[Rc]） | 汇编示例 | 机器码 | 出处 |
|---|---|---|---|---|---|
| ADDQ | 0x10 / 0x20 | `R[Ra] + opB` | `addq $r0, 1, $r1` | 0x40003401 | 02-add@0x04 |
| SUBQ | 0x10 / 0x29 | `R[Ra] - opB` | `subq $r0, 1, $r0` | 0x40003520 | 05-loop@0x04 |
| CMPULT | 0x10 / 0x1D | `(R[Ra] <u opB) ? 1 : 0` | `cmpult $r27, $r28, $r3` | 0x437c03a3 | all_JL@0x1048 |
| CMPEQ | 0x10 / 0x2D | `(R[Ra] == opB) ? 1 : 0` | `cmpeq $r16, 1, $r1` | 0x420035a1 | fib_rec@0x1c |
| CMPULE | 0x10 / 0x3D | `(R[Ra] <=u opB) ? 1 : 0` | `cmpule $r1, $r2, $r3` | 0x402207a3 | bubble_test@0x160 |
| CMPLT | 0x10 / 0x4D | `($signed(R[Ra]) < $signed(opB)) ? 1 : 0` | `cmplt $r1, $r2, $r3` | 0x402209a3 | all_JL@0x9ac |
| CMPLE | 0x10 / 0x6D | `($signed(R[Ra]) <= $signed(opB)) ? 1 : 0` | `cmple $r2, 15, $r1` | 0x4041fda1 | 11-evens@0x18 |
| AND | 0x11 / 0x00 | `R[Ra] & opB` | `and $r1, $r2, $r3` | 0x44220003 | merge_sort@0x684 |
| BIC | 0x11 / 0x08 | `R[Ra] & ~opB` | `bic $r1, 7, $r1` | 0x4420f101 | char_at_test@0x240 |
| BIS | 0x11 / 0x20 | `R[Ra] OR opB` | `or $r20, $r29, $r29`（伪指令展开为 bis） | 0x469d041d | 07-btest1@0x10 |
| ORNOT | 0x11 / 0x28 | `R[Ra] OR ~opB` | `not $r2, $r3`（= `ornot $r31,$r2,$r3`） | 0x47e20503 | strlenw@0x74 |
| XOR | 0x11 / 0x40 | `R[Ra] ^ opB` | `xor $r22, $r21, $r21` | 0x46d50815 | parsort@0x838 |
| EQV | 0x11 / 0x48 | `~(R[Ra] ^ opB)` | `eqv $r1, $r2, $r3` | 0x44220903 | power_JL@0xc0 |
| SRL | 0x12 / 0x34 | `R[Ra] >> opB[5:0]`（逻辑右移） | `srl $r10, 32, $r10` | 0x4944168a | 06-mult-lda@0x80 |
| SLL | 0x12 / 0x39 | `R[Ra] << opB[5:0]` | `sll $r2, 16, $r2` | 0x48421722 | 06-mult-lda@0x08 |
| SRA | 0x12 / 0x3C | `$signed(R[Ra]) >>> opB[5:0]`（算术右移） | `sra $r4, 63, $r4` | 0x4887f784 | parsort@0x34 |
| MULQ | 0x13 / 0x20 | `(R[Ra] * opB)[63:0]`（低 64 位，单周期组合乘） | `mulq $r0, 2, $r1` | 0x4c005401 | 00-mult-add_short@0x0c |

- 寄存器形式对照：`addq $r0,$r1,$r2` = 0x40010402（03-mult-add-parallel@0xf8）；`subq $r1,$r2,$r3` = 0x40220523（all_JL@0xb30）；`mulq $r0,$r1,$r2` = 0x4c010402（03-mult-add-parallel@0x120）；`srl $r3,$r2,$r3` = 0x48620683（char_at_test@0x24c）；`sll $r4,$r1,$r4` = 0x48810724（all_JL@0x108c）。
- 移位位数：寄存器形式取 `R[Rb][5:0]`，字面量形式取 `IR[20:13][5:0]`（实测 `sra $r4,63,$r4` 字面量为 63，等效算术右移 63 位）。
- L=1 时 Rb 字段被字面量占用，`id_stage` 不再声明 `uses_rs2`，因此不会对 Rb 产生虚假的 load-use 相关。
- 字面量上限 255（无符号）；需要负常量或大常量时，测试程序改用 `subq`、`lda`+`sll` 或访存位移（如 all_JL 用 `lda $r28,0x1800; sll $r28,3,$r28` 代替 LDAH）。

### 2.3 分支 / 跳转（13 条）

| 助记符 | opcode / fn | 语义（伪代码） | 汇编示例 | 机器码 | 出处 |
|---|---|---|---|---|---|
| BLBC | 0x38 | `if (R[Ra][0]==0) PC ← PC+4+sext21(IR[20:0])<<2` | `blbc $r1, __L0` | 0xe0200002 | all_JL@0xcc→0xd8 |
| BEQ | 0x39 | `if (R[Ra] == 0) 跳转` | `beq $r0, stop` | 0xe4000007 | objsort@0xc0→0xe0 |
| BLT | 0x3A | `if ($signed(R[Ra]) < 0) 跳转` | `blt $r2, print` | 0xe840001a | objsort@0x40→0xac |
| BLE | 0x3B | `if ($signed(R[Ra]) <= 0) 跳转` | `ble $r1, foo`（PC=0x10→0x08） | 0xec3ffffd | 推导（测试集未用） |
| BLBS | 0x3C | `if (R[Ra][0]==1) 跳转` | `blbs $r2, loop2` | 0xf0400002 | 11-evens@0x08→0x14 |
| BNE | 0x3D | `if (R[Ra] != 0) 跳转` | `bne $r1, loop1` | 0xf43ffffa | 11-evens@0x1c→0x08 |
| BGE | 0x3E | `if ($signed(R[Ra]) >= 0) 跳转` | `bge $r2, oloop` | 0xf85ffff6 | objsort@0x68→0x44 |
| BGT | 0x3F | `if ($signed(R[Ra]) > 0) 跳转` | `bgt $r0, loop` | 0xfc1ffffe | 05-loop@0x08→0x04 |
| BR | 0x30 | `t ← PC+4+sext21(IR[20:0])<<2; if (Ra≠31) R[Ra] ← PC+4; PC ← t` | `br $r2, nexti` | 0xc0400005 | objsort@0x118→0x130 |
| BSR | 0x34 | 同 BR（Ra 为链接寄存器） | `bsr $r26, itab` | 0xd340005c | objsort@0x00→0x174 |
| JMP | 0x1A | `t ← R[Rb]; if (Ra≠31) R[Ra] ← PC+4; PC ← t` | `jmp ($r5)` | 0x6be50000 | 推导（Ra=31，测试集未用） |
| JSR | 0x1A | 同 JMP | `jsr $r26, ($r5)` | 0x6b454000 | objsort@0x54 |
| RET | 0x1A | 同 JMP（Ra=31、Rb=26，不写链接） | `ret` | 0x6bfa8001 | objsort@0x114（56 个程序共 86 处该码） |

- 条件分支只测试 `R[Ra]`（`uses_rs1=1`），恒不写寄存器；目标仅由 disp21 决定。
- 0x1A 组统一译码：`id_stage` 对 `JSR_GRP` 不区分 `fn`，`ex_stage` 对所有 0x1A 统一 `target = R[Rb]`、链接值 = PC+4，故 `jmp`/`jsr`/`ret`/`ret $rX` 行为只由 Ra、Rb 决定（fn2 位不改变行为）。
- BR/BSR 在本实现中同样在 Ra≠31 时写链接：`br $r2, nexti`（objsort@0x118）写 r2=0x11c（PC+4），golden 记录 `PC=0000000000000118, REG[ 2]=000000000000011c`；`br $r0, igth`（objsort@0x15c）写 r0=0x160（golden：`PC=000000000000015c, REG[ 0]=0000000000000160`）；`bsr $r26, main`（all_JL@0x94，目标 0x9c）= 0xd3400001。`ret` 系列的 golden 记录：`PC=0x10c, REG[1]=0x110`（`ret $r1`）、`PC=0x148, REG[1]=0x14c`（`ret $r1`）。
- `br bar`（Ra=31，不写链接）= 0xc3e00001、`bgt $r1, foo` = 0xfc3ffff4、`blbc $r2, bar` = 0xe05ffff5、`bsr $r26, foo` = 0xd35ffffd 均由 §1.2 公式推导，`.mem` 中无同值指令。
- 0x1A 组的 gas 输出低位非零：`jsr $r26,($r5)` 的 `IR[15:0]=0x4000`（bit14=1，fn2=0），`ret`（Ra=31）与 `ret $r1`（Ra=1）的 `IR[15:0]=0x8001`（bit15=1 且 fn2=IR[1:0]=1）；`jmp ($r5)` 的低 16 位为 0x0000。RTL 对 0x1A 组忽略这些位。

### 2.4 系统（1 条）

| 助记符 | opcode / pal | 语义（伪代码） | 汇编示例 | 机器码 | 出处 |
|---|---|---|---|---|---|
| CALL_PAL 0x555 | 0x00 / IR[25:0]=0x555 | HALT：提交本条（completed=1、commit_NPC=PC+4、wr_en=0），同周期 `pipeline_error_status=4'h2`，测试结束 | `call_pal 0x555` | 0x00000555 | 00-halt@0x00 |

- PAL code 为 26 位整体比较：`0x00000555` 为 HALT；`0x00000000`、`0x000DECAF` 等任意其它值均非法（§3）。

### 2.5 伪指令 / 别名展开

| 伪指令 | 展开为 | 汇编示例 | 机器码 | 出处 |
|---|---|---|---|---|
| `mov $rX, $rY` | `bis $r31, $rX, $rY` | `mov $r0, $r20` | 0x47e00414 | objsort@0x04 |
| `clr $rX` | `bis $r31, $r31, $rX` | `clr $r5` | 0x47ff0405 | sort@0x8c |
| `nop` | `bis $r31, $r31, $r31` | `nop` | 0x47ff041f | 01-noop@0x00 |
| `not $rX, $rY` | `ornot $r31, $rX, $rY` | `not $r2, $r3` | 0x47e20503 | strlenw@0x74 |
| `negq $rX, $rY` | `subq $r31, $rX, $rY` | `negq $r5, $r7` | 0x43e50527 | sort@0x94 |
| `or $rA, $rB, $rC` | `bis $rA, $rB, $rC` | `or $r20, $r29, $r29` | 0x469d041d | 07-btest1@0x10 |
| `ret` / `ret $rX` | `jsr $r31, ($r26)` / `jsr $rX, ($r26)`（低位 0x8001） | `ret` / `ret $r1` | 0x6bfa8001 / 0x683a8001 | objsort@0x114 / objsort@0x148 |

## 3. 未实现 / 保留编码（本实验一律按 illegal 处理）

`id_stage` 的 `case(opcode)` 只列出 §2 的 opcode；其余 opcode 走 `default: illegal=1`。INTA/INTL/INTS/INTM 仅接受白名单 fn；PAL 仅 `pal_fn==26'h555` 为 HALT。`illegal` 生效时会清掉 `dest_we/rd_mem/wr_mem/cond_branch/uncond_branch/halt/cpuid`，因此非法指令无任何架构副作用。`sys_defs.vh` 中列出但被当作 illegal 的编码如下：

| 组 | opcode | 头文件列出但未实现的指令（fn 为十六进制） |
|---|---|---|
| PAL | 0x00 | 除 0x555 外的所有 PAL code，含 `PAL_WHAMI` 0x3c、`0xDECAF`、`0x000` |
| 访存/杂项 | 0x09–0x0F | LDAH 0x09、LDBU 0x0A、LDQ_U 0x0B、LDWU 0x0C、STW 0x0D、STB 0x0E、STQ_U 0x0F |
| INTA | 0x10 | ADDL 00、S4ADDL 02、SUBL 09、S4SUBL 0B、CMPBGE 0F、S8ADDL 12、S8SUBL 1B、S4ADDQ 22、S4SUBQ 2B、S8ADDQ 32、S8SUBQ 3B、ADDLV 40、SUBLV 49、ADDQV 60、SUBQV 69 |
| INTL | 0x11 | CMOVLBS 14、CMOVLBC 16、CMOVEQ 24、CMOVNE 26、CMOVLT 44、CMOVGE 46、CMOVLE 64、CMOVGT 66、AMASK 61、IMPLVER 6C |
| INTS | 0x12 | MSKBL 02、EXTBL 06、INSBL 0B、MSKWL 12、EXTWL 16、INSWL 1B、MSKLL 22、EXTLL 26、INSLL 2B、ZAP 30、ZAPNOT 31、MSKQL 32、EXTQL 36、INSQL 3B、MSKWH 52、INSWH 57、EXTWH 5A、MSKLH 62、INSLH 67、EXTLH 6A、MSKQH 72、INSQH 77、EXTQH 7A |
| INTM | 0x13 | MULL 00、UMULH 30、MULLV 40、MULQV 60（仅 MULQ 20 合法） |
| 浮点/组指令 | 0x14–0x17、0x1C | ITFP、FLTV、FLTI、FLTL（均为未实现浮点组）、FTPI |
| MISC | 0x18 | 整组非法：TRAPB 0000、EXCB 0400、MB 4000、WMB 4400、FETCH 8000、FETCH_M A000、RPCC C000、RC E000、ECB E800、RS F000、WH64 F800 |
| 浮点访存 | 0x20–0x27 | LDF/LDG/LDS/LDT 20–23、STF/STG/STS/STT 24–27 |
| 其它访存 | 0x28、0x2B、0x2C、0x2E、0x2F | LDL 28、LDQ_L 2B、STL 2C、STL_C 2E、STQ_C 2F |
| 浮点分支 | 0x31–0x33、0x35–0x37 | FBEQ 31、FBLT 32、FBLE 33、FBNE 35、FBGE 36、FBGT 37 |
| 未定义 opcode | 其余 | 如 0x01–0x07、0x19、0x1B、0x1D–0x1F 等，走 default 分支，同为 illegal |

- 测试集里出现的非合法指令只有 `call_pal 0xDECAF`（all_JL/badnewarr/badsub/bubble/char_at_test 等）与 `call_pal 0x000`（07-btest1 的 `bad:` 路径）。07-btest1 的 0x000 位于 `br bad` 之后不被执行，程序以 `end: call_pal 0x555` 正常 HALT；badnewarr、badsub、bubble、char_at_test 则按 golden 预期执行到 `call_pal 0xDECAF` 后以 illegal 结束（§4）。
- 所有浮点、字节/字访存、长字、锁定访存、CMOV、字节抽取/插入（EXT/INS/MSK/ZAP）、LDAH、MISC、UMULH/MULL 等在本实验的 56 个程序中均不被使用（测试程序改用等效序列，如 all_JL 以 `lda $r28,0x1800; sll $r28,3,$r28` 合成超出 15 位字面量范围的堆地址 0xC000，从而回避 LDAH）。

## 4. golden 语义要点（提交接口、HALT、非法、分支）

1. **提交与写回**：`pipeline_completed_insts` 每个时钟为 0 或 1，凡进入 WB 且 valid 且非 illegal 的指令提交一条。`pipeline_commit_NPC` 等于该指令取指时的 NPC，即恒为 **PC+4**（与是否跳转、分支目标无关；testbench 打印 `PC = commit_NPC - 4`）。`pipeline_commit_wr_en = valid & reg_write & dest≠31 & !illegal`，`wr_idx/wr_data` 为对应目的寄存器与写回值（LDQ 写回的是读回数据，LDA/ALU/链接写回的是 EX 结果）。
2. **分支提交不写回（除 link）**：条件分支 `dest_we=0`，提交记录恒为无写回；BR/BSR/0x1A 组仅在 `Ra≠31` 时把链接值 PC+4 写入 R[Ra]，此时提交记录带写回（golden objsort：`PC=0x118, REG[2]=0x11c` 对应 `br $r2,nexti`；`PC=0x174, REG[0]=0x178`；`PC=0x148, REG[1]=0x14c` 对应 `ret $r1`）。`Ra=31` 的 `br`/`ret`/`jmp`/`jsr $r31,…` 不产生写回。
3. **HALT**：`call_pal 0x555` 作为一条提交指令上报（completed_insts=1、commit_NPC=PC+4、wr_en=0、无寄存器变化），同周期 `pipeline_error_status=4'h2 (HALTED_ON_HALT)`，测试在该周期结束。golden 00-halt 的写回记录只有一条：`PC=0000000000000000, ---`（PC=0 的 call_pal，commit_NPC=4）。
4. **非法指令**：不提交（completed_insts=0），不写寄存器、不访存、不跳转、不产生 HALT，`pipeline_error_status=4'h3 (HALTED_ON_ILLEGAL)`。golden 以非法结束的 4 个程序及其非法指令地址：badnewarr@0xcc、badsub@0x18c、bubble@0xa58、char_at_test@0x2e0，指令均为 `call_pal 0xDECAF`（0x000decaf），地址等于最后一条已提交记录的 PC+4；按 README 规则，该指令不计入 instructions（HALT 计入）。
5. **状态优先级与保留码**：`error_status` 判定顺序为 `illegal > halt`；`4'h1 (HALTED_ON_MEMORY_ERROR)` 在 `sys_defs.vh` 中定义但本 RTL 从不产生（`mem_stage` 把地址低 3 位清零，越界/未对齐地址由 testbench 的 `$fatal` 拦截）。
6. **计数与 CPI**：每条非非法提交（含 HALT、store、branch）使 `completed_insts` 加 1；基线 `rtl_pipe-fwd` 在 56/56 全量通过（`results/lab2_1/sim_pipe-fwd/summary.json`：`all_passed=true`，`mean_cpi≈3.1601`）。

## 5. 核对说明与文档/RTL 差异备忘

1. 全部 56 个 `.mem` 已按 §1 规则逐条解码，并与 `.s` 及 `golden_result` 交叉核对；§2 中除 BLE、JMP 外的每条指令都给出了 `.mem` 中实测的机器码。测试集实际使用的助记符为：addq、subq、cmpeq、cmpult、cmpule、cmplt、cmple、and、bic、bis（含 or）、ornot（含 not）、xor、eqv、sll、srl、sra、mulq、lda、ldq、stq、blbc、blbs、beq、bne、blt、bge、bgt、br、bsr、jsr、ret、ret $rX、call_pal。
2. `jsr $r1, ($r26) = 0x683a8001` 在 56 个 `.s` 源中并不直接出现：该码在 `objsort.mem` 的 0x10c、0x148 处对应源码 `ret $r1`（gas 伪指令）；golden 的 `PC=0x148, REG[1]=0x14c` 证实其写链接 r1=PC+4 且跳往 R[26]。阅读文档时应把 `ret $rX` 与 `jsr $rX, ($r26), 1` 视为同一编码。
3. `jmp ($r5) = 0x6be50000` 与 `BLE` 均未在 56 个测试程序中出现，表中标"推导"；其余给出的编码均已实测。`lda $r1,0x10 = 0x203f0010`、`bgt/blbc/bsr/br` 的四个示例编码亦属按公式推导（与实测同类指令逐位规则一致）。
4. `sys_defs.vh` 的 `ALU_*` 宏（如 `ALU_ADDQ=5'h00`）是 EX 级内部 5 位选择码，与指令机器码中的 7 位 fn（如 `ADDQ_INST=7'h20`）不是同一套值，由 `id_stage` 完成映射；撰写报告时不要把 `ALU_*` 当作指令字段。
5. 通用位域图（`sbz/L/fn/Rc`）只对整数 ALU 组逐位成立；访存组、分支组、0x1A 组按 §1.1 的复用表解释，RTL 对 0x1A 组和访存组的 `sbz/L/fn` 位均不检查。
6. `.mem` 镜像尾部含非指令内容：未用空间补 `0x00000000`（若被取指会译码为 PAL 0 → 非法，**不是** nop；本 ISA 的 nop 是 `0x47ff041f`）；objsort、parsort 等含 `.align 10` 的镜像在代码与数据之间填充重复的 `47ff041f 2ffe0000`（分别为 nop 与 `0x2ffe0000`，属于对齐填充区，不被执行）。
7. 本 RTL 没有针对非法指令/HALT 的取指关停逻辑：二者都是到达 WB 时才由 testbench 观察并结束仿真，因此其后的顺序指令可能已进入流水线，但不会在停止前产生任何提交记录。
