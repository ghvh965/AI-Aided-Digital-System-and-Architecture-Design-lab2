	.set noat
	.set noreorder
	.set nomacro
	lda $r0, -7647
	lda $r1, 13153
	lda $r2, 204
	lda $r3, -24805
	lda $r4, 136
	lda $r5, 12413
	lda $r6, -12012
	lda $r7, 7
	lda $r8, -14671
	lda $r9, 26554
	lda $r10, 28576
	lda $r14, 15807
	lda $r15, 227
	lda $r16, -2439
	lda $r17, 7967
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	stq $r11, 1256($r11)
	cmple $r5, 0x0f, $r0
	subq $r2, 0x32, $r1
	br Lbr1
	and $r12, 0xec, $r2
	cmpeq $r2, 0x3f, $r3
Lbr1:
	subq $r6, 0x10, $r10
	srl $r3, 3, $r7
	cmpult $r31, 0x4e, $r0
	addq $r3, $r14, $r7
	ldq $r8, 696($r11)
	blt $r2, Lb2
	sra $r0, 2, $r7
Lb2:
	bsr $r17, Lbsr3
	and $r1, $r7, $r5
Lbsr3:
	ble $r15, Lb4
	xor $r12, $r9, $r5
	bis $r12, $r15, $r2
Lb4:
	lda $r15, 0
	sll $r15, $r15, $r6
	mulq $r9, $r0, $r5
	lda $r15, 1
	sra $r9, $r15, $r7
	subq $r5, $r11, $r9
	lda $r13, 4	# loop count
Lloop5:
	xor $r15, $r8, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop5
	subq $r5, $r16, $r1
	addq $r1, 0x7f, $r7
	ldq $r8, 1752($r11)
	stq $r8, 1048($r11)
	ldq $r2, 1304($r12)
	subq $r15, $r15, $r0
	ldq $r8, 160($r11)
	mulq $r8, 0x03, $r3
	bsr $r16, Lbsr6
	addq $r15, 0x0f, $r1
Lbsr6:
	br Lbr7
	addq $r11, 0x8b, $r2
Lbr7:
	bge $r31, Lb8
	ornot $r14, $r6, $r5
	subq $r16, $r31, $r0
Lb8:
	ldq $r6, 1752($r12)
	ornot $r0, 0x7f, $r10
	eqv $r9, 0x0f, $r10
	stq $r11, 456($r11)
	addq $r31, $r3, $r6
	lda $r13, 4	# loop count
Lloop9:
	srl $r2, 11, $r0
	ornot $r12, $r6, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop9
	bge $r8, Lb10
	ornot $r16, $r1, $r2
Lb10:
	lda $r13, 3	# loop count
Lloop11:
	ornot $r2, $r15, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop11
	stq $r15, 560($r12)
	lda $r13, 3	# loop count
Lloop12:
	lda $r15, 127
	sll $r16, $r15, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop12
	mulq $r6, $r6, $r3
	sra $r14, 33, $r5
	sll $r9, 2, $r4
	blbc $r5, Lb13
	bic $r31, 0x10, $r2
Lb13:
	addq $r6, 0xfe, $r8
	stq $r5, 896($r12)
	ble $r14, Lb14
	addq $r7, $r11, $r8
Lb14:
	lda $r13, 6	# loop count
Lloop15:
	sll $r6, 34, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop15
	blbc $r16, Lb16
	bis $r2, 0xe3, $r4
	eqv $r4, $r3, $r7
Lb16:
	stq $r6, 648($r11)
	cmplt $r0, $r2, $r0
	ble $r16, Lb17
	xor $r6, $r2, $r8
Lb17:
	lda $r13, 5	# loop count
Lloop18:
	addq $r16, $r16, $r0
	addq $r2, $r4, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop18
	mulq $r7, $r6, $r9
	lda $r15, 127
	srl $r1, $r15, $r4
	stq $r0, 1328($r12)
	ble $r14, Lb19
	subq $r0, $r14, $r10
Lb19:
	mulq $r10, $r3, $r5
	br Lbr20
	bis $r9, 0x00, $r7
Lbr20:
	bsr $r17, Lbsr21
	and $r10, $r6, $r5
Lbsr21:
	subq $r14, $r16, $r10
	stq $r5, 32($r12)
	subq $r9, 0x08, $r10
	subq $r0, 0x92, $r4
	stq $r14, 0($r12)
	addq $r2, $r31, $r1
	blbc $r15, Lb22
	subq $r4, 0x3a, $r4
	cmplt $r2, $r16, $r1
	cmplt $r16, $r3, $r4
Lb22:
	addq $r9, $r31, $r5
	srl $r4, 48, $r10
	mulq $r31, 0xfe, $r0
	mulq $r16, $r17, $r5
	lda $r15, 255
	sll $r17, $r15, $r0
	mulq $r11, $r3, $r2
	ldq $r6, 880($r12)
	bsr $r16, Lbsr23
	sll $r1, 42, $r8
Lbsr23:
	bsr $r17, Lbsr24
	lda $r15, 2
	sra $r3, $r15, $r9
Lbsr24:
	mulq $r11, $r14, $r9
	stq $r4, 80($r11)
	ldq $r5, 1584($r11)
	ldq $r9, 1320($r12)
	bsr $r16, Lbsr25
	eqv $r3, $r17, $r3
Lbsr25:
	mulq $r5, $r17, $r2
	call_pal 0x555	# halt
