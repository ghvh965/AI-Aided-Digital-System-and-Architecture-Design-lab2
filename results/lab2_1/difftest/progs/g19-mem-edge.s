	.set noat
	.set noreorder
	.set nomacro
	lda $r0, -5227
	lda $r1, -10938
	lda $r2, -22826
	lda $r3, 93
	lda $r4, 22335
	lda $r5, 23774
	lda $r6, 15213
	lda $r7, -118
	lda $r8, -22443
	lda $r9, -16009
	lda $r10, 16716
	lda $r14, 30079
	lda $r15, 23179
	lda $r16, 19455
	lda $r17, -8728
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	lda $r11, 0x1100	# base for signed offsets
	lda $r0, 0x1234
	lda $r1, -1
	lda $r2, 0
	lda $r3, 0x7fff
	lda $r4, -32767
	stq $r3, -256($r11)
	stq $r1, -264($r11)
	stq $r3, -8($r11)
	stq $r2, 0($r11)
	stq $r31, 8($r11)
	stq $r1, 16($r11)
	stq $r3, 256($r11)
	stq $r3, 1024($r11)
	stq $r3, 2040($r11)
	stq $r2, 3832($r11)
	ldq $r7, -256($r11)
	addq $r5, $r6, $r7
	ldq $r7, -264($r11)
	addq $r5, $r6, $r7
	ldq $r9, -8($r11)
	addq $r5, $r6, $r7
	ldq $r5, 0($r11)
	addq $r5, $r6, $r7
	ldq $r9, 8($r11)
	addq $r5, $r6, $r7
	ldq $r10, 16($r11)
	addq $r5, $r6, $r7
	ldq $r6, 256($r11)
	addq $r5, $r6, $r7
	ldq $r10, 1024($r11)
	addq $r5, $r6, $r7
	ldq $r10, 2040($r11)
	addq $r5, $r6, $r7
	ldq $r8, 3832($r11)
	addq $r5, $r6, $r7
	ldq $r8, 64($r11)
	ldq $r6, 128($r11)
	ldq $r10, 512($r11)
	ldq $r10, 1536($r11)
	ldq $r8, 2048($r11)
	lda $r5, 0xbeef
	stq $r5, 0x20($r11)
	ldq $r6, 0x20($r11)
	addq $r6, $r5, $r6
	stq $r6, 0x20($r11)
	addq $r11, 0x28, $r7	# r7 = 0x1128
	ldq $r8, -8($r7)
	stq $r8, 0x28($r7)
	ldq $r9, -0x20($r7)
	lda $r10, 0x1800
	lda $r13, 8
Lmemloop1:
	stq $r9, 0($r10)
	ldq $r16, 0x100($r10)
	addq $r10, 0x8, $r10
	addq $r9, 0x1, $r9
	subq $r13, 0x1, $r13
	bgt $r13, Lmemloop1
	lda $r10, 0x2000
	stq $r9, -8($r10)
	ldq $r17, -8($r10)
	stq $r31, 0x700($r12)
	ldq $r16, 0x700($r12)
	call_pal 0x555	# halt
