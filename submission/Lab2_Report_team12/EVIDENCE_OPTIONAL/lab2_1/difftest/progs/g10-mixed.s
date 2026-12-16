	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 95
	lda $r1, 21254
	lda $r2, 150
	lda $r3, 14665
	lda $r4, 75
	lda $r5, 25879
	lda $r6, 8774
	lda $r7, -28858
	lda $r8, 24788
	lda $r9, 18363
	lda $r10, 245
	lda $r14, -18221
	lda $r15, 18561
	lda $r16, 1760
	lda $r17, 23
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	mulq $r16, $r8, $r2
	mulq $r3, 0x10, $r5
	br Lbr1
	subq $r16, $r12, $r5
	subq $r7, 0xf4, $r8
Lbr1:
	lda $r15, 31
	sra $r2, $r15, $r4
	br Lbr2
	sll $r6, 32, $r1
	lda $r15, 0
	srl $r0, $r15, $r10
Lbr2:
	ldq $r0, 1368($r11)
	addq $r9, 0xff, $r7
	mulq $r7, $r4, $r5
	mulq $r11, 0x01, $r7
	eqv $r1, $r7, $r1
	mulq $r7, $r6, $r3
	mulq $r11, 0xfe, $r6
	addq $r15, $r6, $r4
	stq $r0, 1488($r12)
	ornot $r0, 0x0e, $r6
	addq $r16, $r1, $r4
	stq $r17, 216($r11)
	addq $r2, $r8, $r5
	cmpult $r15, 0x41, $r6
	lda $r13, 6	# loop count
Lloop3:
	addq $r6, 0xff, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop3
	subq $r0, $r0, $r6
	addq $r11, 0x1f, $r6
	subq $r9, $r4, $r8
	ble $r5, Lb4
	xor $r12, $r3, $r4
	bic $r17, 0x01, $r0
Lb4:
	and $r12, $r4, $r4
	stq $r1, 1400($r11)
	blbc $r6, Lb5
	bis $r5, 0xc8, $r6
	addq $r10, $r5, $r6
	ornot $r8, 0x00, $r3
Lb5:
	blbs $r11, Lb6
	addq $r9, 0x20, $r3
Lb6:
	lda $r15, 64
	sra $r0, $r15, $r4
	mulq $r17, $r2, $r6
	br Lbr7
	cmplt $r12, $r2, $r4
	bic $r0, $r1, $r6
Lbr7:
	lda $r13, 5	# loop count
Lloop8:
	sra $r2, 33, $r5
	sra $r2, 33, $r9
	subq $r13, 0x1, $r13
	bgt $r13, Lloop8
	stq $r3, 656($r12)
	ldq $r5, 280($r11)
	blbs $r31, Lb9
	srl $r3, 32, $r6
	bis $r12, 0x07, $r3
	srl $r5, 15, $r10
Lb9:
	mulq $r10, 0x07, $r2
	sra $r3, 10, $r4
	sra $r0, 7, $r3
	br Lbr10
	subq $r4, 0x41, $r0
	sra $r17, 0, $r1
Lbr10:
	mulq $r8, $r31, $r7
	br Lbr11
	and $r9, $r0, $r6
	bic $r11, 0x0f, $r3
Lbr11:
	stq $r12, 1880($r11)
	mulq $r3, 0x02, $r9
	bgt $r8, Lb12
	ornot $r4, 0x01, $r0
	srl $r16, 1, $r7
	bis $r14, 0x61, $r7
Lb12:
	br Lbr13
	sra $r16, 49, $r5
	subq $r3, 0x30, $r10
Lbr13:
	xor $r14, 0x20, $r2
	stq $r14, 120($r12)
	lda $r13, 5	# loop count
Lloop14:
	subq $r6, $r17, $r8
	srl $r4, 38, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop14
	mulq $r10, $r11, $r4
	subq $r8, $r5, $r2
	mulq $r3, $r4, $r10
	subq $r10, $r15, $r3
	stq $r11, 1792($r12)
	ldq $r4, 2000($r12)
	lda $r13, 5	# loop count
Lloop15:
	addq $r17, $r6, $r3
	cmpeq $r2, $r1, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop15
	bsr $r17, Lbsr16
	lda $r15, 127
	srl $r15, $r15, $r4
Lbsr16:
	ble $r10, Lb17
	cmple $r5, 0x1f, $r9
Lb17:
	addq $r9, $r8, $r6
	subq $r8, 0x80, $r8
	br Lbr18
	srl $r15, 24, $r4
Lbr18:
	bic $r12, $r4, $r0
	cmplt $r0, 0xd9, $r9
	addq $r16, 0x40, $r1
	eqv $r7, 0x00, $r2
	lda $r15, 32
	sra $r3, $r15, $r4
	addq $r17, $r3, $r10
	sra $r17, 55, $r1
	subq $r7, $r31, $r3
	mulq $r16, $r12, $r9
	stq $r15, 528($r11)
	ble $r15, Lb19
	bic $r4, $r17, $r5
	eqv $r11, $r10, $r0
	ornot $r12, 0xc8, $r1
Lb19:
	blt $r5, Lb20
	bic $r1, 0x26, $r1
	bic $r3, 0xf6, $r2
	srl $r3, 47, $r2
Lb20:
	bis $r11, 0x20, $r8
	ldq $r6, 192($r11)
	br Lbr21
	srl $r10, 63, $r7
Lbr21:
	lda $r13, 6	# loop count
Lloop22:
	bic $r12, 0x3f, $r0
	and $r10, $r16, $r9
	subq $r13, 0x1, $r13
	bgt $r13, Lloop22
	srl $r8, 8, $r7
	stq $r5, 1304($r11)
	stq $r31, 768($r12)
	bge $r0, Lb23
	bic $r6, 0x1f, $r8
Lb23:
	mulq $r8, $r9, $r6
	stq $r31, 1960($r12)
	mulq $r31, $r5, $r1
	subq $r1, $r14, $r3
	br Lbr24
	subq $r4, 0x81, $r8
Lbr24:
	mulq $r14, $r10, $r9
	mulq $r6, $r6, $r9
	subq $r0, 0x5c, $r7
	sra $r14, 16, $r9
	mulq $r12, 0x7f, $r9
	xor $r8, $r10, $r4
	ble $r17, Lb25
	srl $r4, 31, $r5
Lb25:
	bsr $r17, Lbsr26
	bic $r0, $r8, $r3
Lbsr26:
	blbs $r6, Lb27
	addq $r15, 0x71, $r0
Lb27:
	subq $r31, 0x4a, $r1
	ldq $r1, 1696($r12)
	blt $r5, Lb28
	bic $r4, 0xcf, $r0
Lb28:
	stq $r0, 192($r12)
	stq $r15, 1488($r11)
	xor $r0, $r8, $r10
	stq $r16, 1200($r12)
	blbs $r12, Lb29
	bic $r12, 0x42, $r6
	addq $r12, $r7, $r8
	ornot $r0, 0x10, $r7
Lb29:
	cmplt $r0, 0x80, $r4
	cmpeq $r2, 0xe8, $r0
	br Lbr30
	bic $r1, $r16, $r3
Lbr30:
	and $r2, 0x3f, $r5
	mulq $r1, $r17, $r2
	addq $r7, $r1, $r9
	sra $r5, 6, $r5
	call_pal 0x555	# halt
