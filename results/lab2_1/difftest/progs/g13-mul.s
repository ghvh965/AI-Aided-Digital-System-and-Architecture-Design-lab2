	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 2596
	lda $r1, 18912
	lda $r2, 240
	lda $r3, -25265
	lda $r4, 22843
	lda $r5, 31090
	lda $r6, 112
	lda $r7, 14086
	lda $r8, 9022
	lda $r9, 23895
	lda $r10, 175
	lda $r14, 408
	lda $r15, -29224
	lda $r16, 5808
	lda $r17, -12152
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	lda $r0, 0x7fff
	sll $r0, 16, $r0
	lda $r1, -1
	srl $r1, 1, $r1	# 0x7fff...ffff
	bis $r0, $r1, $r2
	lda $r3, 1
	sll $r3, 63, $r3	# 0x8000...0000
	subq $r3, $r0, $r4
	lda $r5, 0x1234
	lda $r6, 0x5555
	sll $r6, 16, $r6
	addq $r6, $r5, $r6
	mulq $r5, $r16, $r2
	mulq $r2, 0x10, $r1
	mulq $r1, $r8, $r4
	stq $r4, 648($r11)
	ldq $r4, 648($r11)
	mulq $r4, $r14, $r2
	mulq $r2, $r9, $r0
	mulq $r0, $r5, $r10
	mulq $r10, $r10, $r1
	mulq $r1, $r12, $r6
	stq $r6, 624($r11)
	ldq $r8, 624($r11)
	mulq $r17, $r0, $r1
	mulq $r1, $r4, $r3
	mulq $r3, $r7, $r0
	mulq $r0, $r16, $r9
	mulq $r9, $r6, $r10
	stq $r10, 1272($r11)
	ldq $r5, 1272($r11)
	mulq $r17, $r5, $r6
	mulq $r6, $r4, $r4
	mulq $r4, $r12, $r8
	mulq $r8, $r5, $r9
	mulq $r9, $r14, $r2
	stq $r2, 2016($r11)
	ldq $r0, 2016($r11)
	mulq $r1, $r8, $r2
	mulq $r2, 0xff, $r3
	mulq $r3, $r15, $r0
	mulq $r0, $r5, $r3
	mulq $r3, $r8, $r2
	stq $r2, 136($r11)
	ldq $r2, 136($r11)
	mulq $r11, $r10, $r8
	mulq $r6, $r10, $r10
	mulq $r6, $r6, $r2
	mulq $r6, $r9, $r7
	mulq $r12, $r16, $r8
	lda $r13, 3
	lda $r10, 0x7
Lmloop1:
	mulq $r10, $r6, $r10
	mulq $r10, $r0, $r7
	addq $r7, $r0, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lmloop1
	mulq $r8, $r9, $r7
	stq $r7, 0x40($r11)
	ldq $r9, 0x40($r11)
	mulq $r9, $r9, $r10
	cmpeq $r10, $r31, $r16
	beq $r16, Lmskip
	mulq $r10, 0xff, $r10
	mulq $r10, 0x80, $r8
Lmskip:
	call_pal 0x555	# halt
