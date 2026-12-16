	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 23174
	lda $r1, -26332
	lda $r2, 4436
	lda $r3, 25537
	lda $r4, 91
	lda $r5, 15474
	lda $r6, 5
	lda $r7, 124
	lda $r8, 14335
	lda $r9, 228
	lda $r10, 33
	lda $r14, 29821
	lda $r15, -29739
	lda $r16, -4461
	lda $r17, 222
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
	mulq $r10, $r1, $r9
	mulq $r9, $r31, $r2
	mulq $r2, 0x01, $r0
	mulq $r0, 0x01, $r2
	stq $r2, 1544($r11)
	ldq $r2, 1544($r11)
	mulq $r10, $r2, $r9
	mulq $r9, $r16, $r1
	mulq $r1, 0xff, $r2
	mulq $r2, $r6, $r5
	stq $r5, 1632($r11)
	ldq $r4, 1632($r11)
	mulq $r6, $r16, $r9
	mulq $r9, $r5, $r3
	mulq $r3, $r4, $r1
	mulq $r1, $r5, $r2
	stq $r2, 1928($r11)
	ldq $r5, 1928($r11)
	mulq $r16, $r1, $r5
	mulq $r5, $r3, $r4
	mulq $r4, 0xff, $r2
	mulq $r2, $r8, $r3
	mulq $r3, $r11, $r4
	stq $r4, 1928($r11)
	ldq $r2, 1928($r11)
	mulq $r15, $r1, $r7
	mulq $r5, $r9, $r5
	mulq $r8, $r5, $r7
	mulq $r4, $r31, $r3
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
