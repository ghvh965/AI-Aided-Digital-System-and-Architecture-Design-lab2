# Hidden Verification Report — lab2_1 Baseline CPU (`rtl_pipe-fwd`)

**Verdict: PASS** — 9/9 hidden programs match the Python ISA reference model exactly
(commit trace, terminal status, instruction count, final memory). No DUT mismatch found.

## Scope & setup

- DUT: final submitted lab2_1 baseline snapshot `results/lab2_1/rtl_pipe-fwd/` (9 RTL files),
  P_OC n/a. SHA-256 of the 9 files:
  - pipeline.v `03b0386f...5ca9c`, if_stage.v `f09f6072...04b1c0`, id_stage.v `5e413519...59d6aa`,
    ex_stage.v `15e55cf0...317dfe`, mem_stage.v `a56914a1...bd8559`, wb_stage.v `bf6e0a08...7b7e4`,
    regfile.v `1b83b2e1...7d9fa`, icache.v `c2b46862...da8d1`, cachemem.v `36ee837a...cb508`.
- Node: `s2400012891@10.129.70.17:11136`, fresh scratch `~/vfy_hidden21/` (main lab dirs untouched:
  copied `run dse testbench test_progs tools sys_defs.vh Makefile run_tests.sh` + golden symlink,
  scp'd the 9 RTL files into `~/vfy_hidden21/verilog/`; `diff -rq` vs node main lab2_1/verilog = identical).
- Compile once (Xcelium, mirroring `run_tests.py` `compile_unit.sv` flow), snapshot `hid`:
  `xrun -64bit -sv -elaborate -top testbench -snapshot hid -xmlibdirname ~/vfy_hidden21/build_hidden/xcelium.d +incdir+... compile_unit.sv`
  (includes `sys_defs.vh`, 9 RTL files in dse/rtl.f order, `testbench/mem.v`, `testbench/testbench.sv`).
- Assembly: course `tools/assemble.py` (perl + gas-alpha) copied into scratch;
  `python3 tools/assemble.py progs/<name>.s --output .../<name>.mem`.
  `jmp ($r5)` is not accepted by gas-alpha, so it is hand-encoded in `.s` via
  `.long 0x6be50000` (verified in assembled `.mem`: PC 0x18 and 0x90 = `6be50000`).
  All registers read by a program are initialized first (given `regfile.v` has no reset).
- Run each program in `~/vfy_hidden21/runs/<stem>/`:
  `xrun -64bit -R -snapshot hid -xmlibdirname ... +program=program.mem +max_cycles=20000`.
- Reference: `isa_ref.py`, an independent Python ISA model implementing README/sys_defs/isa_table
  semantics (decode fields, literal zext8 `IR[20:13]`, disp16 sign-ext, branch `sext21(IR[20:0])<<2`
  target `PC+4+disp`, unified JSR group target=Rb / link=PC+4 if Ra!=31, r31=zero, HALT commit+status2,
  illegal no-commit+status3, memory 64 KiB 8-byte aligned with EA `& ~7`).
  Comparison (`verify_hidden.py`) checks parsed `writeback.out` records, raw trace text,
  `metrics.json` terminal_status/instructions/cycles, and parsed `memory.out` records.

## Programs & results (9/9 PASS)

| Program | Purpose / key hidden coverage | cycles | insts | status | mem recs | Result |
|---|---|---|---|---|---|---|
| h01-ble.s | BLE (opcode 0x3b) taken on 0, -1, 0x8000...; not taken on 1, 0x7fff..., 2; backward BLE loop exit; load-use into BLE (0 and 5); ALU-forward into BLE; fall-through path | 214 | 51 | 2 | 26 | PASS |
| h02-jmp.s | `jmp ($r5)` hand-encoded 0x6be50000 (Ra=31): target 0x2c/0xa0, no link write (commit `PC=0x18/0x90, ---`); `jsr $r1,($r5)` writes link r1=0x48; unified 0x1a Ra=2,Rb=5 (0x68450000) writes r2=0x64, target 0x70; LDQ->JMP load-use stall/forward; wrong-path suppressed (r7=0x11, r8=0x22, r22=0x33, r23=0x44, r19=0x55) | 150 | 31 | 2 | 23 | PASS |
| h03-shift-edge.s | `sra`(-1,63)=-1, `srl`(-1,63)=1, `sll`(-1,63)=0x8000000000000000; min/max signed shifts; literal shift 127/128 and register 64/65/127/255 use low 6 bits; `sra` negative by reg 63 = -1 | 170 | 41 | 2 | 21 | PASS |
| h04-cmp-edge.s | cmpeq/cmpult/cmpule/cmplt/cmple on 0x8000... vs 0x7fff..., 0, 1, -1, 127/128/255; literal 0x7f/0x80/0xff zero-extended (e.g. cmpeq(128,0x80)=1, cmplt(-1,0x80)=1, cmplt(127,0x80)=1, cmpult(-1,0xff)=0) | 194 | 47 | 2 | 24 | PASS |
| h05-mem-negdisp.s | LDA negative disp (-8, -32768, -1(r31)), +32767; STQ/LDQ negative disp; -4096(0x8000)=0x7000; `ldq -32768(0x8000)` reads mem[0]=0x203f1234229f2000; unaligned EA masking (3->0, 0xb->8); STQ->LDQ->add load-use | 141 | 29 | 2 | 22 | PASS |
| h06-pseudos.s | negq/not/eqv/ornot/mov/clr/or results (e.g. negq 5=-5, not 0xff=~0xff, eqv/ornot literal+reg); writes to r31 discarded (commit ---, r13=0); all 8 conditional branches on r31; beq/bne on -1; br Ra=31 no link vs br/bsr Ra!=31 links (r18=0xd0,r19=0xd8); lda with base+negative disp | 229 | 50 | 2 | 29 | PASS |
| h07-large-branch.s | Large branch displacements: `br` at 0x004 disp +128 instr (0xc3e00080) over 125 nops to 0x208; `beq $r31` at 0x208 disp -129 instr (0xe7ffff7f) back to 0x008; only 6 instructions commit, no nop; final r1=0x11,r2=0x22,r3=0x33 | 37 | 6 | 2 | 66 | PASS |
| h08-illegal-ldah.s | LDAH opcode 0x09 (listed in sys_defs, unimplemented) -> illegal: no commit, status 3, instructions=2, trace stops after 2 ALU commits | 18 | 2 | 3 | 2 | PASS |
| h09-illegal-cmoveq.s | CMOVEQ INTL fn 0x24 (listed, unimplemented) -> illegal: no commit, status 3, instructions=2 | 18 | 2 | 3 | 2 | PASS |

All 9 traces are byte-for-byte equal to `isa_ref.py` rendered trace (16-hex-digit PC/data format),
`metrics.json` terminal_status/instructions match, and all final `memory.out` records match.

## Findings

- **No DUT mismatch found on any hidden program.** BLE, hand-encoded JMP, all listed
  branch/comparison/shift/literal/memory/pseudo/r31/illegal edge cases pass.
- Observation (not a DUT bug): given `regfile.v` has no reset, reading an uninitialized
  register yields X and testbench aborts on X writeback. The first draft of h02 read
  uninitialized registers on skipped/evidence paths and triggered this; after initializing
  all registers read, h02 passed cleanly. Hidden tests should likewise initialize registers.
- No edits were made to the DUT or any main lab directory; only node scratch `~/vfy_hidden21/`
  and local `results/verify/hidden21/` were written.

## Saved artifacts (local `results/verify/hidden21/`)

- `hidden_report.md` (this file), `verify_results.json` (per-program checks/details)
- `isa_ref.py`, `verify_hidden.py`, `run_hidden.py`
- `progs/h01-ble.s` … `progs/h09-illegal-cmoveq.s` (9 sources)
- `mems/h01-ble.mem` … `mems/h09-illegal-cmoveq.mem` (assembled images)
- `logs/<program>/{writeback.out, memory.out, metrics.json, console.log, sim.log}`
- `logs/_build/{compile.log, compile.console.log, summary_node.json, asm_*.log}`
