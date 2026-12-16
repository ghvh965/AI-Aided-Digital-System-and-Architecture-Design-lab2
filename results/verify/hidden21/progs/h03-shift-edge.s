# h03-shift-edge: shift boundary/edge cases not exercised in public tests
# sra of negative by 63, sll by 63, literal/register shift amounts >= 64
	.set noat
	.set noreorder
	.set nomacro

	# all-ones (-1) shifts
	lda $r1, -1
	sra $r1, 63, $r2		# -1
	srl $r1, 63, $r3		# 1
	sll $r1, 63, $r4		# 0x8000000000000000
	sll $r1, 1, $r5			# 0xfffffffffffffffe
	sra $r1, 1, $r6			# -1

	# min signed 0x8000000000000000 shifts
	lda $r7, 1
	sll $r7, 63, $r7
	sra $r7, 63, $r8		# -1
	srl $r7, 63, $r9		# 1
	sll $r7, 63, $r10		# 0
	sra $r7, 1, $r11		# 0xc000000000000000

	# max signed 0x7fffffffffffffff shifts
	lda $r12, -1
	srl $r12, 1, $r12
	sra $r12, 63, $r13		# 0
	sll $r12, 1, $r14		# 0xfffffffffffffffe
	srl $r12, 32, $r15		# 0x000000007fffffff

	# 64-bit constant 0x1234567800005678
	lda $r16, 0x1234
	sll $r16, 16, $r16
	lda $r17, 0x5678
	bis $r16, $r17, $r16		# 0x12345678
	sll $r16, 32, $r16
	lda $r17, 0x5678
	bis $r16, $r17, $r16		# 0x1234567800005678

	# literal shift amounts above 63 (only low 6 bits used)
	sll $r1, 127, $r18		# <<63 -> 0x8000000000000000
	sra $r1, 127, $r19		# >>63 -> -1
	srl $r1, 127, $r20		# >>63 -> 1
	sra $r1, 128, $r21		# shamt 0 -> -1
	sll $r1, 128, $r22		# shamt 0 -> -1
	sll $r16, 0x80, $r23		# literal 0x80=128, shamt 0 -> 0x1234567800005678

	# register shift amounts 64, 65, 127, 255
	lda $r24, 64
	sll $r1, $r24, $r25		# shamt 0 -> -1
	lda $r24, 65
	srl $r1, $r24, $r26		# shamt 1 -> 0x7fffffffffffffff
	lda $r24, 127
	sra $r1, $r24, $r27		# shamt 63 -> -1
	lda $r24, 255
	sll $r1, $r24, $r28		# shamt 63 -> 0x8000000000000000
	lda $r24, 63
	sra $r7, $r24, $r29		# negative sra by reg 63 -> -1

	call_pal 0x555
