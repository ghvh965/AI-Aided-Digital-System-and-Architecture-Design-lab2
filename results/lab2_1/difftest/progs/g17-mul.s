	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 19986
	lda $r1, 169
	lda $r2, -16591
	lda $r3, -17878
	lda $r4, 11582
	lda $r5, 115
	lda $r6, -13111
	lda $r7, 21209
	lda $r8, 7836
	lda $r9, 1388
	lda $r10, 57
	lda $r14, 5068
	lda $r15, 26793
	lda $r16, 7895
	lda $r17, 3706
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
	mulq $r16, $r15, $r6
	mulq $r6, 0x01, $r0
	mulq $r0, $r3, $r0
	mulq $r0, $r3, $r9
	mulq $r9, $r31, $r6
	stq $r6, 1384($r11)
	ldq $r4, 1384($r11)
	mulq $r6, $r6, $r0
	mulq $r0, $r3, $r5
	mulq $r5, $r5, $r10
	mulq $r10, $r6, $r2
	mulq $r2, 0x01, $r9
	stq $r9, 368($r11)
	ldq $r0, 368($r11)
	mulq $r5, $r6, $r7
	mulq $r7, $r0, $r9
	mulq $r9, $r6, $r2
	mulq $r2, 0x80, $r9
	stq $r9, 784($r11)
	ldq $r4, 784($r11)
	mulq $r8, $r16, $r10
	mulq $r10, $r8, $r10
	mulq $r10, $r14, $r6
	mulq $r6, $r12, $r0
	mulq $r0, $r15, $r4
	stq $r4, 744($r11)
	ldq $r9, 744($r11)
	mulq $r10, $r1, $r2
	mulq $r0, $r1, $r6
	mulq $r2, $r1, $r10
	mulq $r14, $r9, $r8
	mulq $r5, $r3, $r1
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
