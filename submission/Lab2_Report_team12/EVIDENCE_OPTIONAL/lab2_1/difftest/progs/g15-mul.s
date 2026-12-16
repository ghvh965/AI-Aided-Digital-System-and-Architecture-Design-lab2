	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 250
	lda $r1, 3594
	lda $r2, 216
	lda $r3, 22254
	lda $r4, 23115
	lda $r5, 6969
	lda $r6, 27919
	lda $r7, 10289
	lda $r8, 29
	lda $r9, 9667
	lda $r10, 20300
	lda $r14, 25499
	lda $r15, 29439
	lda $r16, -4682
	lda $r17, 29986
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
	mulq $r3, $r9, $r7
	mulq $r7, $r8, $r6
	mulq $r6, $r15, $r6
	mulq $r6, $r10, $r2
	mulq $r2, $r0, $r2
	stq $r2, 1696($r11)
	ldq $r8, 1696($r11)
	mulq $r16, $r5, $r6
	mulq $r6, $r10, $r7
	mulq $r7, $r5, $r4
	mulq $r4, $r8, $r5
	mulq $r5, $r14, $r2
	stq $r2, 1000($r11)
	ldq $r10, 1000($r11)
	mulq $r1, $r1, $r4
	mulq $r4, $r7, $r3
	mulq $r3, $r17, $r0
	stq $r0, 1040($r11)
	ldq $r2, 1040($r11)
	mulq $r6, $r15, $r10
	mulq $r10, $r4, $r10
	mulq $r10, $r5, $r3
	stq $r3, 1376($r11)
	ldq $r8, 1376($r11)
	mulq $r2, $r15, $r9
	mulq $r9, $r9, $r6
	mulq $r6, $r0, $r1
	mulq $r1, 0xff, $r9
	mulq $r9, 0x80, $r0
	stq $r0, 1936($r11)
	ldq $r7, 1936($r11)
	mulq $r6, $r16, $r7
	mulq $r16, $r17, $r7
	mulq $r15, $r16, $r5
	mulq $r8, $r11, $r8
	mulq $r6, $r8, $r2
	lda $r13, 5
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
