# h02-jmp: JMP/JSR group (0x1a) tests, including hand-encoded jmp ($r5) = 0x6be50000
# Covers: jmp Ra=31 (no link write), jsr Ra!=31 (link = PC+4), unified 0x1a with Ra=2,
# load-use forwarding into JMP target, wrong-path suppression.
# All registers read are initialized first (regfile has no reset in RTL).
	.set noat
	.set noreorder
	.set nomacro

	# initialize marker/evidence registers
	lda $r1, 0x11			# PC 0x00
	lda $r2, 0x22			# PC 0x04
	lda $r3, 0x33			# PC 0x08
	lda $r9, 0x44			# PC 0x0c
	lda $r18, 0x55			# PC 0x10

	# Part 1: jmp ($r5), Ra=31 -> target R[5]=0x2c, no link write
	lda $r5, 0x2c			# PC 0x14
	.long 0x6be50000		# PC 0x18: jmp ($r5) -> 0x2c
	lda $r1, 0x7fff			# PC 0x1c skipped
	addq $r1, 1, $r1		# PC 0x20 skipped
	lda $r2, 0x1234			# PC 0x24 skipped
	lda $r3, 0x5678			# PC 0x28 skipped
	addq $r1, 0, $r7		# PC 0x2c: r7 = 0x11 (skip evidence)
	addq $r2, 0, $r8		# PC 0x30: r8 = 0x22 (skip evidence)
	addq $r3, 0, $r22		# PC 0x34: r22 = 0x33 (skip evidence)

	# Part 2: jsr $r1, ($r5), Ra=1, jsr PC=0x44 -> target 0x50, link R[1]=0x48
	lda $r1, 0x1111			# PC 0x38
	lda $r2, 0x2222			# PC 0x3c
	lda $r5, 0x50			# PC 0x40
	jsr $r1, ($r5)			# PC 0x44: target 0x50, link 0x48
	lda $r9, 0xdead			# PC 0x48 skipped (r9 stays 0x44)
	addq $r9, 1, $r9		# PC 0x4c skipped
	addq $r1, 0, $r10		# PC 0x50: r10 = link = 0x48
	subq $r1, 0x48, $r11		# PC 0x54: r11 = 0
	addq $r9, 0, $r23		# PC 0x58: r23 = 0x44 (skip evidence)

	# Part 3: unified 0x1a group Ra=2, Rb=5 (0x68450000): target=R[5]=0x70, link R[2]=PC+4=0x64
	lda $r5, 0x70			# PC 0x5c
	.long 0x68450000		# PC 0x60: jsr-style group, Ra=2, Rb=5
	lda $r13, 0xbad			# PC 0x64 skipped
	addq $r13, 1, $r13		# PC 0x68 skipped
	lda $r14, 0xbad			# PC 0x6c skipped
	addq $r2, 0, $r15		# PC 0x70: r15 = link = 0x64
	subq $r2, 0x64, $r16		# PC 0x74: r16 = 0
	lda $r17, 0x1234		# PC 0x78

	# Part 4: LDQ immediately followed by jmp ($r5) -> load-use stall + target forwarding
	lda $r20, 0x2000		# PC 0x7c
	lda $r5, 0xa0			# PC 0x80
	stq $r5, 0($r20)		# PC 0x84
	addq $r9, 0, $r31		# PC 0x88: write to r31 discarded
	ldq $r5, 0($r20)		# PC 0x8c
	.long 0x6be50000		# PC 0x90: jmp ($r5) -> 0xa0, Ra=31 no link
	lda $r18, 0xbad			# PC 0x94 skipped
	addq $r18, 1, $r18		# PC 0x98 skipped
	lda $r18, 0x3456		# PC 0x9c skipped
	addq $r18, 0, $r19		# PC 0xa0: r19 = 0x55 (skip evidence)
	addq $r5, 0, $r21		# PC 0xa4: r21 = 0xa0 (loaded target)
	call_pal 0x555			# PC 0xa8: halt
