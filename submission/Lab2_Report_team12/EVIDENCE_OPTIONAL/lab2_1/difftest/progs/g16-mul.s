	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 18473
	lda $r1, 8879
	lda $r2, -30512
	lda $r3, 20670
	lda $r4, 28263
	lda $r5, 20782
	lda $r6, -18471
	lda $r7, -26443
	lda $r8, 10425
	lda $r9, 6693
	lda $r10, 76
	lda $r14, -12989
	lda $r15, -19621
	lda $r16, 108
	lda $r17, 19386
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
	mulq $r4, $r1, $r1
	mulq $r1, $r0, $r2
	mulq $r2, $r15, $r6
	mulq $r6, $r17, $r3
	mulq $r3, $r10, $r7
	stq $r7, 664($r11)
	ldq $r10, 664($r11)
	mulq $r3, $r8, $r10
	mulq $r10, $r7, $r8
	mulq $r8, 0x00, $r10
	stq $r10, 424($r11)
	ldq $r3, 424($r11)
	mulq $r8, $r8, $r7
	mulq $r7, $r16, $r6
	mulq $r6, $r4, $r6
	mulq $r6, $r6, $r7
	stq $r7, 1968($r11)
	ldq $r2, 1968($r11)
	mulq $r3, $r15, $r10
	mulq $r10, $r16, $r6
	mulq $r6, $r4, $r3
	mulq $r3, 0xff, $r5
	mulq $r5, $r10, $r5
	stq $r5, 400($r11)
	ldq $r7, 400($r11)
	mulq $r4, $r17, $r10
	mulq $r7, $r5, $r1
	mulq $r6, $r6, $r0
	mulq $r3, $r10, $r3
	mulq $r16, $r5, $r9
	lda $r13, 4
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
