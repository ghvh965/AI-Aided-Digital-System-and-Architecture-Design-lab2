#!/usr/bin/env python3
"""Python ISA reference model for the lab2_1 Alpha teaching-subset CPU.

Semantics follow lab2/lab2_1/README.md, sys_defs.vh, report/notes/isa_table.md,
and the baseline RTL decode/execute specification:
  - 32x64-bit registers, r31 reads as zero, writes to r31 discarded
  - 64 KiB external memory, 8-byte aligned words, LDQ/STQ mask EA low 3 bits
  - ALU literal is zero-extended IR[20:13] (0..255)
  - memory displacement is sign-extended 16-bit IR[15:0]
  - branch displacement is sign-extended 21-bit IR[20:0] << 2, target = PC+4+disp
  - BR/BSR and JSR group (opcode 0x1a: JMP/JSR/RET/unified) link = PC+4 if Ra!=31
  - 0x1a group unified: target = R[Rb], ignores fn/IR[15:0]
  - HALT (PAL 0x555) commits with no writeback, terminal status 2
  - illegal instruction does not commit, terminal status 3
  - one commit record per non-illegal instruction: (PC, reg, data) or (PC, None, None)
"""
import json
import re
import sys
from pathlib import Path

MASK = (1 << 64) - 1
MEM_BYTES = 64 * 1024
MEM_LINES = MEM_BYTES // 8
NO_ERROR = 0
HALTED_ON_HALT = 2
HALTED_ON_ILLEGAL = 3

# top-level opcodes
PAL_INST = 0x00
LDA_INST = 0x08
INTA_GRP = 0x10
INTL_GRP = 0x11
INTS_GRP = 0x12
INTM_GRP = 0x13
JSR_GRP = 0x1a
LDQ_INST = 0x29
STQ_INST = 0x2d
BR_INST = 0x30
BSR_INST = 0x34
BLBC_INST = 0x38
BEQ_INST = 0x39
BLT_INST = 0x3a
BLE_INST = 0x3b
BLBS_INST = 0x3c
BNE_INST = 0x3d
BGE_INST = 0x3e
BGT_INST = 0x3f

# INTA fns
ADDQ_FN = 0x20
SUBQ_FN = 0x29
CMPULT_FN = 0x1d
CMPEQ_FN = 0x2d
CMPULE_FN = 0x3d
CMPLT_FN = 0x4d
CMPLE_FN = 0x6d
# INTL fns
AND_FN = 0x00
BIC_FN = 0x08
BIS_FN = 0x20
ORNOT_FN = 0x28
XOR_FN = 0x40
EQV_FN = 0x48
# INTS fns
SRL_FN = 0x34
SLL_FN = 0x39
SRA_FN = 0x3c
# INTM fns
MULQ_FN = 0x20


def s64(v):
    v &= MASK
    return v - (1 << 64) if (v >> 63) else v


def s21(v):
    v &= (1 << 21) - 1
    return v - (1 << 21) if (v >> 20) else v


def sext16(v):
    v &= 0xFFFF
    return v - 0x10000 if (v & 0x8000) else v


class ModelError(RuntimeError):
    pass


class Model:
    def __init__(self, mem_lines):
        self.mem = [0] * MEM_LINES
        for i, line in enumerate(mem_lines[:MEM_LINES]):
            line = line.strip()
            if not line:
                continue
            if not re.fullmatch(r'[0-9a-fA-F]{16}', line):
                raise ModelError('bad .mem line %d: %r' % (i, line))
            self.mem[i] = int(line, 16) & MASK
        self.r = [0] * 32
        self.pc = 0
        self.trace = []       # list of (pc, reg_or_None, data_or_None)
        self.terminal = None  # 2 halt, 3 illegal
        self.cur_pc = 0

    def fetch(self, pc):
        if pc < 0 or pc >= MEM_BYTES:
            raise ModelError('fetch PC out of range: 0x%x' % pc)
        word = self.mem[(pc >> 3) & (MEM_LINES - 1)]
        return ((word >> 32) if (pc & 4) else word) & 0xFFFFFFFF

    def rr(self, idx):
        return 0 if idx == 31 else self.r[idx]

    def commit_write(self, idx, val):
        val &= MASK
        if idx == 31:
            return (self.cur_pc, None, None)
        self.r[idx] = val
        return (self.cur_pc, idx, val)

    def step(self):
        pc = self.pc
        self.cur_pc = pc
        ir = self.fetch(pc)
        opcode = (ir >> 26) & 0x3F
        ra = (ir >> 21) & 0x1F
        rb = (ir >> 16) & 0x1F
        rc = ir & 0x1F
        fn = (ir >> 5) & 0x7F
        lit = (ir >> 12) & 1
        npc = (pc + 4) & MASK
        nextpc = npc
        halt = False
        illegal = False
        commit = None

        if opcode == PAL_INST:
            if (ir & 0x3FFFFFF) == 0x555:
                halt = True
                commit = (pc, None, None)
            else:
                illegal = True
        elif opcode == LDA_INST:
            b = self.rr(rb)
            disp = sext16(ir & 0xFFFF)
            commit = self.commit_write(ra, (b + disp) & MASK)
        elif opcode == LDQ_INST:
            b = self.rr(rb)
            ea = (((b + sext16(ir & 0xFFFF)) & MASK) & ~7) & MASK
            if ea >= MEM_BYTES:
                raise ModelError('LDQ address out of range 0x%x at PC 0x%x' % (ea, pc))
            commit = self.commit_write(ra, self.mem[ea >> 3])
        elif opcode == STQ_INST:
            b = self.rr(rb)
            ea = (((b + sext16(ir & 0xFFFF)) & MASK) & ~7) & MASK
            if ea >= MEM_BYTES:
                raise ModelError('STQ address out of range 0x%x at PC 0x%x' % (ea, pc))
            self.mem[ea >> 3] = self.rr(ra)
            commit = (pc, None, None)
        elif opcode in (BR_INST, BSR_INST):
            disp = s21(ir & 0x1FFFFF) << 2
            nextpc = (npc + disp) & MASK
            commit = self.commit_write(ra, npc) if ra != 31 else (pc, None, None)
        elif opcode in (BLBC_INST, BEQ_INST, BLT_INST, BLE_INST,
                        BLBS_INST, BNE_INST, BGE_INST, BGT_INST):
            a = self.rr(ra)
            sa = s64(a)
            if opcode == BLBC_INST:
                taken = (a & 1) == 0
            elif opcode == BEQ_INST:
                taken = (a == 0)
            elif opcode == BLT_INST:
                taken = sa < 0
            elif opcode == BLE_INST:
                taken = sa <= 0
            elif opcode == BLBS_INST:
                taken = (a & 1) == 1
            elif opcode == BNE_INST:
                taken = (a != 0)
            elif opcode == BGE_INST:
                taken = sa >= 0
            else:  # BGT
                taken = sa > 0
            if taken:
                nextpc = (npc + (s21(ir & 0x1FFFFF) << 2)) & MASK
            commit = (pc, None, None)
        elif opcode == JSR_GRP:
            target = self.rr(rb)
            nextpc = target & MASK
            commit = self.commit_write(ra, npc) if ra != 31 else (pc, None, None)
        elif opcode in (INTA_GRP, INTL_GRP, INTS_GRP, INTM_GRP):
            a = self.rr(ra)
            if lit:
                b = (ir >> 13) & 0xFF
            else:
                b = self.rr(rb)
            res = None
            if opcode == INTA_GRP:
                if fn == ADDQ_FN:
                    res = (a + b) & MASK
                elif fn == SUBQ_FN:
                    res = (a - b) & MASK
                elif fn == CMPULT_FN:
                    res = 1 if a < b else 0
                elif fn == CMPEQ_FN:
                    res = 1 if a == b else 0
                elif fn == CMPULE_FN:
                    res = 1 if a <= b else 0
                elif fn == CMPLT_FN:
                    res = 1 if s64(a) < s64(b) else 0
                elif fn == CMPLE_FN:
                    res = 1 if s64(a) <= s64(b) else 0
            elif opcode == INTL_GRP:
                if fn == AND_FN:
                    res = a & b
                elif fn == BIC_FN:
                    res = a & (~b & MASK)
                elif fn == BIS_FN:
                    res = a | b
                elif fn == ORNOT_FN:
                    res = a | (~b & MASK)
                elif fn == XOR_FN:
                    res = a ^ b
                elif fn == EQV_FN:
                    res = (~(a ^ b)) & MASK
            elif opcode == INTS_GRP:
                sh = b & 63
                if fn == SRL_FN:
                    res = a >> sh
                elif fn == SLL_FN:
                    res = (a << sh) & MASK
                elif fn == SRA_FN:
                    res = (s64(a) >> sh) & MASK
            else:  # INTM
                if fn == MULQ_FN:
                    res = (a * b) & MASK
            if res is None:
                illegal = True
            else:
                commit = self.commit_write(rc, res)
        else:
            illegal = True

        if illegal:
            self.terminal = HALTED_ON_ILLEGAL
            return False
        self.trace.append(commit)
        if halt:
            self.terminal = HALTED_ON_HALT
            return False
        self.pc = nextpc
        return True

    def run(self, limit=200000):
        steps = 0
        while steps < limit:
            steps += 1
            if not self.step():
                return
        raise ModelError('step limit exceeded')

    def memory_records(self):
        return [(i * 8, w) for i, w in enumerate(self.mem) if w != 0]


def load_mem(path):
    return Path(path).read_text(encoding='ascii').splitlines()


def expected_from_mem(mem_path, limit=200000):
    m = Model(load_mem(mem_path))
    m.run(limit)
    return {
        'trace': m.trace,
        'terminal_status': m.terminal,
        'instructions': len(m.trace),
        'memory': m.memory_records(),
        'registers': [0 if i == 31 else m.r[i] for i in range(32)],
    }


def parse_writeback(text):
    recs = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        m = re.fullmatch(r'PC=([0-9a-fA-F]+), (?:---|REG\[\s*(\d+)\]=([0-9a-fA-F]+))', line)
        if not m:
            raise ValueError('malformed writeback line %d: %r' % (lineno, line))
        pc = int(m.group(1), 16)
        idx = None if m.group(2) is None else int(m.group(2))
        data = None if m.group(3) is None else int(m.group(3), 16)
        recs.append((pc, idx, data))
    return recs


def parse_memory(text):
    if not text.startswith('@@@ Unified Memory contents'):
        raise ValueError('missing memory dump header')
    recs = []
    for lineno, line in enumerate(text.splitlines()[1:], 2):
        if not line.strip() or line.strip() == '@@@':
            continue
        m = re.fullmatch(r'@@@ mem\[\s*(\d+)\] = ([0-9a-fA-F]{16}) : (-?\d+)', line)
        if not m:
            raise ValueError('malformed memory line %d: %r' % (lineno, line))
        addr, data, dec = m.groups()
        if int(dec) != int(data, 16):
            raise ValueError('inconsistent memory decimal/hex on line %d' % lineno)
        recs.append((int(addr), int(data, 16)))
    return recs


def render_trace(trace):
    out = []
    for pc, idx, data in trace:
        if idx is None:
            out.append('PC=%016x, ---' % pc)
        else:
            out.append('PC=%016x, REG[%2d]=%016x' % (pc, idx, data))
    return '\n'.join(out) + ('\n' if out else '')


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        exp = expected_from_mem(arg)
        print('== %s: terminal=%d instructions=%d memory_records=%d' % (
            arg, exp['terminal_status'], exp['instructions'], len(exp['memory'])))
        print(render_trace(exp['trace']), end='')
