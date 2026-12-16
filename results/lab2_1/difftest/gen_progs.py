#!/usr/bin/env python3
"""Generate random valid Alpha-subset (lab2_1) assembly programs for differential testing.

Programs are deterministic given SEED and use only instructions implemented by the
baseline RTL (id_stage.v) and accepted by the bundled gas-alpha assembler.
"""
import argparse
import random
from pathlib import Path

SEED = 20261216

# Register roles:
#   r0..r10  general data registers (writable, initialized)
#   r11      data base 0x1000 (constant)
#   r12      data base 0x1100 (constant)
#   r13      loop counter (reserved)
#   r14,r15  scratch / shift-amount registers
#   r16,r17  extra general data registers
GEN_DEST = [f"$r{i}" for i in range(11)]
GEN_SRC = [f"$r{i}" for i in range(11)] + ["$r14", "$r15", "$r16", "$r17"]
ALL_SRC = GEN_SRC + ["$r11", "$r12", "$r31"]

ALU_REG_OPS = ["addq", "subq"]
LOGIC_OPS = ["and", "bic", "bis", "ornot", "xor", "eqv"]
SHIFT_OPS = ["sll", "srl", "sra"]
CMP_OPS = ["cmpeq", "cmplt", "cmple", "cmpult", "cmpule"]
BR_OPS = ["beq", "bne", "blt", "ble", "bgt", "bge", "blbc", "blbs"]

LITS = [0, 1, 2, 3, 7, 8, 15, 16, 31, 32, 63, 64, 65, 127, 128, 129,
        200, 254, 255]
SHAMTS = [0, 1, 2, 3, 7, 8, 15, 16, 31, 32, 33, 47, 62, 63]


class ProgGen:
    def __init__(self, rng):
        self.rng = rng
        self.lines = []
        self.lbl = 0

    def new_label(self, prefix="L"):
        self.lbl += 1
        return f"{prefix}{self.lbl}"

    def emit(self, text, comment=None):
        if comment:
            self.lines.append(f"\t{text}\t# {comment}")
        else:
            self.lines.append(f"\t{text}")

    def label(self, name):
        self.lines.append(f"{name}:")

    def pick(self, seq):
        return self.rng.choice(seq)

    def lit(self):
        if self.rng.random() < 0.6:
            return self.pick(LITS)
        return self.rng.randrange(0, 256)

    def shamt(self):
        if self.rng.random() < 0.6:
            return self.pick(SHAMTS)
        return self.rng.randrange(0, 64)

    def mem_off(self):
        return 8 * self.rng.randrange(0, 256)  # 0 .. 0x7f8

    def init_regs(self):
        self.emit(".set noat")
        self.emit(".set noreorder")
        self.emit(".set nomacro")
        for r in GEN_DEST + ["$r14", "$r15", "$r16", "$r17"]:
            mode = self.rng.random()
            if mode < 0.55:
                val = self.rng.randrange(0, 0x8000)
            elif mode < 0.8:
                val = self.rng.randrange(-32767, 0)
            else:
                val = self.rng.randrange(0, 256)
            self.emit(f"lda {r}, {val}")
        self.emit("lda $r11, 0x1000", "data base A")
        self.emit("lda $r12, 0x1100", "data base B")
        self.emit("lda $r13, 3", "loop counter init")

    # ---------- simple ALU instruction (never branches, never writes reserved) ----------
    def simple_alu(self, dest_pool=None):
        rng = self.rng
        pool = dest_pool or GEN_DEST
        rd = self.pick(pool)
        ra = self.pick(ALL_SRC)
        rb = self.pick(ALL_SRC)
        k = rng.random()
        if k < 0.22:
            op = self.pick(ALU_REG_OPS)
            self.emit(f"{op} {ra}, {rb}, {rd}")
        elif k < 0.40:
            op = self.pick(ALU_REG_OPS)
            self.emit(f"{op} {ra}, 0x{self.lit():02x}, {rd}")
        elif k < 0.55:
            op = self.pick(LOGIC_OPS)
            self.emit(f"{op} {ra}, {rb}, {rd}")
        elif k < 0.70:
            op = self.pick(LOGIC_OPS)
            self.emit(f"{op} {ra}, 0x{self.lit():02x}, {rd}")
        elif k < 0.82:
            op = self.pick(SHIFT_OPS)
            self.emit(f"{op} {ra}, {self.shamt()}, {rd}")
        elif k < 0.90:
            # register shift with freshly loaded shift amount (also tests dependency)
            op = self.pick(SHIFT_OPS)
            shv = self.pick([0, 1, 2, 31, 32, 33, 63, 64, 65, 127, 255])
            self.emit(f"lda $r15, {shv}")
            self.emit(f"{op} {ra}, $r15, {rd}")
        else:
            op = self.pick(CMP_OPS)
            if rng.random() < 0.5:
                self.emit(f"{op} {ra}, {rb}, {rd}")
            else:
                self.emit(f"{op} {ra}, 0x{self.lit():02x}, {rd}")

    # ---------- one random top-level instruction / block ----------
    def random_op(self, allow_loop=True, allow_bsr=True):
        rng = self.rng
        k = rng.random()
        if k < 0.34:
            self.simple_alu()
        elif k < 0.44:
            # mulq reg
            rd = self.pick(GEN_DEST)
            self.emit(f"mulq {self.pick(ALL_SRC)}, {self.pick(ALL_SRC)}, {rd}")
        elif k < 0.52:
            rd = self.pick(GEN_DEST)
            lit = self.pick([0, 1, 2, 3, 7, 16, 127, 128, 254, 255] +
                            [rng.randrange(0, 256)])
            self.emit(f"mulq {self.pick(ALL_SRC)}, 0x{lit:02x}, {rd}")
        elif k < 0.62:
            # store
            rs = self.pick(ALL_SRC)
            off = self.mem_off()
            base = self.pick(["$r11", "$r12"])
            self.emit(f"stq {rs}, {off}({base})")
        elif k < 0.72:
            # load
            rd = self.pick(GEN_DEST)
            off = self.mem_off()
            base = self.pick(["$r11", "$r12"])
            self.emit(f"ldq {rd}, {off}({base})")
        elif k < 0.86:
            # forward conditional branch over 1..3 simple instructions
            op = self.pick(BR_OPS)
            ra = self.pick(ALL_SRC)
            lbl = self.new_label("Lb")
            self.emit(f"{op} {ra}, {lbl}")
            for _ in range(rng.randint(1, 3)):
                self.simple_alu()
            self.label(lbl)
        elif k < 0.90:
            # forward unconditional br over 1..2 instructions
            lbl = self.new_label("Lbr")
            self.emit(f"br {lbl}")
            for _ in range(rng.randint(1, 2)):
                self.simple_alu()
            self.label(lbl)
        elif k < 0.93 and allow_bsr:
            # forward bsr with link register write
            link = self.pick(["$r16", "$r17"])
            lbl = self.new_label("Lbsr")
            self.emit(f"bsr {link}, {lbl}")
            self.simple_alu()
            self.label(lbl)
        elif allow_loop:
            # bounded loop with independent counter r13
            count = rng.randint(3, 6)
            lbl = self.new_label("Lloop")
            self.emit(f"lda $r13, {count}", "loop count")
            self.label(lbl)
            for _ in range(rng.randint(1, 2)):
                self.simple_alu()
            self.emit("subq $r13, 0x1, $r13")
            self.emit(f"bgt $r13, {lbl}")
        else:
            self.simple_alu()

    def finish_halt(self):
        self.emit("call_pal 0x555", "halt")

    def build_mixed(self, n_ops):
        self.init_regs()
        for _ in range(n_ops):
            self.random_op()
        self.finish_halt()

    # ---------- mul-focused program ----------
    def build_mulheavy(self):
        rng = self.rng
        self.init_regs()
        # Build some 64-bit-ish large operands with shifts/adds/bis.
        self.emit("lda $r0, 0x7fff")
        self.emit("sll $r0, 16, $r0")
        self.emit("lda $r1, -1")
        self.emit("srl $r1, 1, $r1", "0x7fff...ffff")
        self.emit("bis $r0, $r1, $r2")
        self.emit("lda $r3, 1")
        self.emit("sll $r3, 63, $r3", "0x8000...0000")
        self.emit("subq $r3, $r0, $r4")
        self.emit("lda $r5, 0x1234")
        self.emit("lda $r6, 0x5555")
        self.emit("sll $r6, 16, $r6")
        self.emit("addq $r6, $r5, $r6")
        for _ in range(rng.randint(3, 5)):
            # dependent mul chain
            a, b = self.pick(GEN_SRC), self.pick(GEN_SRC)
            d = self.pick(GEN_DEST)
            self.emit(f"mulq {a}, {b}, {d}")
            for _ in range(rng.randint(2, 4)):
                src = self.pick(ALL_SRC)
                d2 = self.pick(GEN_DEST)
                if rng.random() < 0.75:
                    self.emit(f"mulq {d}, {src}, {d2}")
                else:
                    lit = self.pick([0, 1, 2, 0x7f, 0x80, 0xff, rng.randrange(256)])
                    self.emit(f"mulq {d}, 0x{lit:02x}, {d2}")
                d = d2
            # result to memory and some independent muls
            off = self.mem_off()
            self.emit(f"stq {d}, {off}($r11)")
            self.emit(f"ldq {self.pick(GEN_DEST)}, {off}($r11)")
        # independent back-to-back muls
        for _ in range(rng.randint(4, 6)):
            r1, r2, r3 = self.pick(ALL_SRC), self.pick(ALL_SRC), self.pick(GEN_DEST)
            self.emit(f"mulq {r1}, {r2}, {r3}")
        # a small loop containing mulq (counter independent of mul operands)
        count = rng.randint(3, 5)
        lbl = self.new_label("Lmloop")
        self.emit(f"lda $r13, {count}")
        self.emit("lda $r10, 0x7")
        self.label(lbl)
        self.emit("mulq $r10, $r6, $r10")
        self.emit("mulq $r10, $r0, $r7")
        self.emit("addq $r7, $r0, $r8")
        self.emit("subq $r13, 0x1, $r13")
        self.emit(f"bgt $r13, {lbl}")
        # interleaved dependent mul + ldq/stq + conditional branch
        self.emit("mulq $r8, $r9, $r7")
        self.emit("stq $r7, 0x40($r11)")
        self.emit("ldq $r9, 0x40($r11)")
        self.emit("mulq $r9, $r9, $r10")
        self.emit("cmpeq $r10, $r31, $r16")
        self.emit("beq $r16, Lmskip")
        self.emit("mulq $r10, 0xff, $r10")
        self.emit("mulq $r10, 0x80, $r8")
        self.label("Lmskip")
        self.finish_halt()

    # ---------- shift edge program ----------
    def build_shift_edge(self):
        self.init_regs()
        # r0 = 0, r1 = 1, r2 = -1 (all ones), r3 = 0x8000...0,
        # r4 = 0x7fff...f, r5 = 0x5555...5555, r6 = mixed positive
        self.emit("lda $r0, 0")
        self.emit("lda $r1, 1")
        self.emit("lda $r2, -1")
        self.emit("lda $r3, 1")
        self.emit("sll $r3, 63, $r3")
        self.emit("srl $r2, 1, $r4")
        self.emit("lda $r5, 0x5555")
        self.emit("sll $r5, 16, $r5")
        self.emit("lda $r6, 0x7fff")
        self.emit("sll $r6, 48, $r6")
        dests = ["$r7", "$r8", "$r9", "$r10", "$r16", "$r17"]
        di = 0
        srcs = ["$r0", "$r1", "$r2", "$r3", "$r4", "$r5", "$r6"]
        # literal shifts by edge values
        for src in srcs:
            for op in SHIFT_OPS:
                for sh in [0, 1, 31, 32, 33, 63]:
                    d = dests[di % len(dests)]
                    di += 1
                    self.emit(f"{op} {src}, {sh}, {d}")
        # register shifts, with shift amounts including >= 64 (only low 6 bits matter)
        for src in ["$r2", "$r3", "$r4", "$r5"]:
            for op in SHIFT_OPS:
                for shv in [0, 1, 31, 32, 33, 63, 64, 65, 127, 255]:
                    d = dests[di % len(dests)]
                    di += 1
                    self.emit(f"lda $r15, {shv}")
                    self.emit(f"{op} {src}, $r15, {d}")
        # shift chains (dependent)
        self.emit("sll $r1, 63, $r7")
        self.emit("sra $r7, 63, $r8")
        self.emit("srl $r7, 63, $r9")
        self.emit("sll $r9, 1, $r10")
        self.emit("sra $r2, 1, $r16")
        self.emit("srl $r2, 63, $17" if False else "srl $r2, 63, $r17")
        # register shift reading r31 (always zero)
        self.emit("sll $r2, $r31, $r16")
        self.emit("srl $r3, $r31, $r17")
        self.finish_halt()

    # ---------- memory edge program ----------
    def build_mem_edge(self):
        self.init_regs()
        self.emit("lda $r11, 0x1100", "base for signed offsets")
        self.emit("lda $r0, 0x1234")
        self.emit("lda $r1, -1")
        self.emit("lda $r2, 0")
        self.emit("lda $r3, 0x7fff")
        self.emit("lda $r4, -32767")
        # stores with positive and negative 16-bit displacements
        for off in [-0x100, -0x108, -8, 0, 8, 0x10, 0x100, 0x400, 0x7f8, 0xef8]:
            src = self.pick(["$r0", "$r1", "$r2", "$r3", "$r4", "$r31"])
            self.emit(f"stq {src}, {off}($r11)")
        # load them back at same and nearby offsets
        for off in [-0x100, -0x108, -8, 0, 8, 0x10, 0x100, 0x400, 0x7f8, 0xef8]:
            d = self.pick(["$r5", "$r6", "$r7", "$r8", "$r9", "$r10"])
            self.emit(f"ldq {d}, {off}($r11)")
            self.emit("addq $r5, $r6, $r7")
        # load from untouched (zero) memory region
        for off in [0x40, 0x80, 0x200, 0x600, 0x800]:
            d = self.pick(["$r5", "$r6", "$r8", "$r9", "$r10"])
            self.emit(f"ldq {d}, {off}($r11)")
        # store-load same address, overwrite, then load with negative offset
        self.emit("lda $r5, 0xbeef")
        self.emit("stq $r5, 0x20($r11)")
        self.emit("ldq $r6, 0x20($r11)")
        self.emit("addq $r6, $r5, $r6")
        self.emit("stq $r6, 0x20($r11)")
        self.emit("addq $r11, 0x28, $r7", "r7 = 0x1128")
        self.emit("ldq $r8, -8($r7)")
        self.emit("stq $r8, 0x28($r7)")
        self.emit("ldq $r9, -0x20($r7)")
        # pointer-walk loop storing/loading 8 slots
        self.emit("lda $r10, 0x1800")
        self.emit("lda $r13, 8")
        lbl = self.new_label("Lmemloop")
        self.label(lbl)
        self.emit("stq $r9, 0($r10)")
        self.emit("ldq $r16, 0x100($r10)")
        self.emit("addq $r10, 0x8, $r10")
        self.emit("addq $r9, 0x1, $r9")
        self.emit("subq $r13, 0x1, $r13")
        self.emit(f"bgt $r13, {lbl}")
        # store to highest data area and read back
        self.emit("lda $r10, 0x2000")
        self.emit("stq $r9, -8($r10)")
        self.emit("ldq $r17, -8($r10)")
        self.emit("stq $r31, 0x700($r12)")
        self.emit("ldq $r16, 0x700($r12)")
        self.finish_halt()

    # ---------- compare / branch / illegal edge program ----------
    def build_cmp_branch_edge(self):
        self.init_regs()
        # edge values in r0..r6
        self.emit("lda $r0, 0")
        self.emit("lda $r1, 1")
        self.emit("lda $r2, -1", "all ones (-1)")
        self.emit("lda $r3, 1")
        self.emit("sll $r3, 63, $r3", "min signed")
        self.emit("srl $r2, 1, $r4", "max signed")
        self.emit("lda $r5, 0x7fff")
        self.emit("addq $r5, 0x1, $r5", "0x8000")
        self.emit("lda $r6, 0x5555")
        vals = ["$r0", "$r1", "$r2", "$r3", "$r4", "$r5", "$r6"]
        def is_neg(r):
            # only for description, not needed
            return r
        # all comparison ops on pairs of edge values
        for a in vals:
            for b in vals:
                op = self.pick(CMP_OPS)
                self.emit(f"{op} {a}, {b}, $r7")
                self.emit("addq $r8, $r7, $r8")
        # literal comparisons with edge literals (0..255 zero-extended)
        for a in ["$r0", "$r1", "$r2", "$r3", "$r4", "$r5", "$r6"]:
            for op in CMP_OPS:
                for lit in [0x00, 0x01, 0x7f, 0x80, 0xff]:
                    self.emit(f"{op} {a}, 0x{lit:02x}, $r9")
                    self.emit("addq $r10, $r9, $r10")
        # all conditional branch types: taken and not-taken, forward skip 1..2
        for op in BR_OPS:
            for a in ["$r0", "$r1", "$r2", "$r3", "$r4"]:
                lbl = self.new_label("Lc")
                self.emit(f"{op} {a}, {lbl}")
                self.emit("addq $r16, 0x1, $r16")
                self.emit("xor $r17, $r16, $r17")
                self.label(lbl)
        # unconditional br forward
        lbl = self.new_label("Lubr")
        self.emit(f"br {lbl}")
        self.emit("addq $r16, 0x2, $r16")
        self.label(lbl)
        # bsr forward with link register
        lbl = self.new_label("Lbsr")
        self.emit(f"bsr $r17, {lbl}")
        self.emit("addq $r17, 0x1, $r17")
        self.label(lbl)
        # writes to r31 must be discarded; reads of r31 must yield zero
        self.emit("addq $r0, 0x1, $r31")
        self.emit("lda $r31, 0x55")
        self.emit("mulq $r1, 0x7, $r31")
        self.emit("addq $r31, $r1, $r10")
        self.emit("stq $r31, 0x30($r11)")
        self.emit("ldq $r16, 0x30($r11)")
        # illegal instruction ends the program with terminal status 3
        self.emit("call_pal 0xDECAF", "illegal instruction")


def write_program(path, lines):
    path.write_text("\n".join(lines) + "\n", encoding="ascii")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--seed", type=int, default=SEED)
    args = ap.parse_args()
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    programs = []
    # 12 mixed random programs
    for i in range(1, 13):
        g = ProgGen(random.Random(args.seed + i * 7919))
        g.build_mixed(rng.randint(70, 110))
        name = f"g{i:02d}-mixed.s"
        write_program(out / name, g.lines)
        programs.append(name)
    # 5 mul-heavy programs
    for i in range(13, 18):
        g = ProgGen(random.Random(args.seed + i * 104729))
        g.build_mulheavy()
        name = f"g{i:02d}-mul.s"
        write_program(out / name, g.lines)
        programs.append(name)
    g = ProgGen(random.Random(args.seed + 18 * 31337))
    g.build_shift_edge()
    name = "g18-shift-edge.s"
    write_program(out / name, g.lines)
    programs.append(name)
    g = ProgGen(random.Random(args.seed + 19 * 31337))
    g.build_mem_edge()
    name = "g19-mem-edge.s"
    write_program(out / name, g.lines)
    programs.append(name)
    g = ProgGen(random.Random(args.seed + 20 * 31337))
    g.build_cmp_branch_edge()
    name = "g20-cmp-branch-illegal.s"
    write_program(out / name, g.lines)
    programs.append(name)
    print(f"Generated {len(programs)} programs in {out}")
    for p in programs:
        print(" ", p)


if __name__ == "__main__":
    main()
