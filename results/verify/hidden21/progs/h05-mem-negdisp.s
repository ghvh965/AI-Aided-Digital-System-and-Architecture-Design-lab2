# h05-mem-negdisp: LDA/LDQ/STQ negative and boundary displacements, unaligned EA mask, load-use
	.set noat
	.set noreorder
	.set nomacro

	lda $r20, 0x2000
	lda $r1, 0x1234
	lda $r2, -1
	stq $r1, 0x100($r20)
	stq $r2, -8($r20)
	stq $r1, -16($r20)
	stq $r2, 0($r20)
	ldq $r3, -8($r20)		# -1
	ldq $r4, -16($r20)		# 0x1234
	ldq $r5, 0($r20)		# -1
	ldq $r6, 0x100($r20)		# 0x1234
	ldq $r7, 0x10($r20)		# 0 (untouched)

	# LDA negative / positive / min-int16 / max-int16 displacement
	lda $r8, -8($r20)		# 0x1ff8
	lda $r9, 0x10($r20)		# 0x2010
	lda $r10, -32768($r20)		# 0x2000 - 0x8000 = 0xffffffffffffa000
	lda $r11, 32767($r20)		# 0x2000 + 0x7fff = 0x9fff
	lda $r12, -1($r31)		# -1 (base r31 = 0, disp sign-extended)

	# big negative displacement at 0x8000 base -> ea 0x7000 and 0x0000
	lda $r21, 0x4000
	sll $r21, 1, $r21		# 0x8000
	stq $r1, -4096($r21)		# ea 0x7000
	ldq $r13, -4096($r21)		# 0x1234
	ldq $r14, -32768($r21)		# ea 0x0000 -> mem[0] code word

	# unaligned effective addresses are masked to 8-byte alignment
	ldq $r15, 3($r20)		# ea 0x2003 -> 0x2000 -> -1
	stq $r1, 0x0b($r20)		# ea 0x200b -> 0x2008
	ldq $r16, 8($r20)		# ea 0x2008 -> 0x1234

	# store-load same address with immediate use (load-use stall + forward)
	stq $r2, 0x30($r20)
	ldq $r17, 0x30($r20)
	addq $r17, 1, $r18		# -1 + 1 = 0

	call_pal 0x555
