	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 67
	lda $r1, 17308
	lda $r2, 31778
	lda $r3, 14333
	lda $r4, 590
	lda $r5, 31999
	lda $r6, 13208
	lda $r7, 8932
	lda $r8, 18567
	lda $r9, 82
	lda $r10, 1672
	lda $r14, 10389
	lda $r15, 29
	lda $r16, 132
	lda $r17, 204
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	ldq $r2, 1936($r11)
	mulq $r9, 0xfe, $r1
	mulq $r1, $r3, $r6
	lda $r13, 3	# loop count
Lloop1:
	sra $r17, 57, $r3
	ornot $r6, 0x03, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop1
	lda $r15, 0
	sll $r16, $r15, $r4
	ldq $r8, 824($r11)
	ldq $r10, 1016($r11)
	lda $r13, 6	# loop count
Lloop2:
	lda $r15, 127
	srl $r3, $r15, $r2
	xor $r12, 0xcd, $r9
	subq $r13, 0x1, $r13
	bgt $r13, Lloop2
	ldq $r4, 1960($r11)
	ldq $r9, 120($r11)
	lda $r13, 4	# loop count
Lloop3:
	addq $r6, $r16, $r5
	ornot $r14, 0x83, $r10
	subq $r13, 0x1, $r13
	bgt $r13, Lloop3
	stq $r7, 400($r12)
	addq $r4, $r16, $r8
	mulq $r15, 0x07, $r10
	addq $r9, $r11, $r10
	ldq $r4, 408($r11)
	srl $r3, 31, $r6
	stq $r0, 1208($r12)
	lda $r15, 32
	sra $r6, $r15, $r9
	mulq $r3, 0x7f, $r6
	addq $r31, 0x00, $r4
	lda $r15, 31
	sra $r14, $r15, $r10
	blbs $r11, Lb4
	subq $r10, 0xff, $r5
Lb4:
	bsr $r16, Lbsr5
	cmple $r16, 0xac, $r4
Lbsr5:
	subq $r10, $r11, $r6
	mulq $r8, $r0, $r3
	lda $r13, 4	# loop count
Lloop6:
	cmple $r17, $r9, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop6
	bsr $r17, Lbsr7
	subq $r31, $r12, $r6
Lbsr7:
	mulq $r9, $r14, $r10
	addq $r7, 0x1f, $r3
	addq $r2, 0x57, $r9
	mulq $r1, $r8, $r0
	ldq $r3, 2000($r12)
	beq $r4, Lb8
	addq $r31, 0xa2, $r1
	and $r12, 0x77, $r9
	eqv $r7, 0x40, $r6
Lb8:
	stq $r15, 88($r12)
	ldq $r7, 2008($r11)
	addq $r31, 0x40, $r2
	xor $r17, 0xe2, $r1
	br Lbr9
	sll $r3, 33, $r4
Lbr9:
	xor $r7, $r10, $r8
	addq $r4, 0xab, $r2
	bis $r31, 0x3f, $r2
	lda $r15, 255
	sll $r0, $r15, $r5
	bis $r1, 0x0f, $r4
	mulq $r3, $r15, $r8
	subq $r5, $r16, $r1
	sll $r1, 33, $r1
	mulq $r7, $r17, $r0
	and $r15, 0x91, $r4
	mulq $r0, $r0, $r10
	bis $r5, 0x40, $r0
	blbc $r12, Lb10
	bis $r1, 0x02, $r6
Lb10:
	subq $r1, 0xbc, $r1
	mulq $r5, $r12, $r7
	mulq $r9, 0x10, $r3
	addq $r5, $r4, $r6
	subq $r16, $r14, $r9
	cmpule $r3, $r3, $r8
	blbc $r4, Lb11
	subq $r16, $r7, $r8
	sra $r5, 63, $r9
	addq $r11, 0x81, $r4
Lb11:
	blbs $r7, Lb12
	and $r1, $r1, $r10
	bic $r16, 0x20, $r0
	bic $r1, $r6, $r3
Lb12:
	lda $r15, 32
	sra $r2, $r15, $r2
	ldq $r5, 176($r12)
	subq $r6, $r6, $r7
	ldq $r2, 1464($r12)
	cmplt $r3, 0x40, $r3
	blbs $r6, Lb13
	subq $r2, $r3, $r9
	subq $r3, 0xff, $r4
Lb13:
	bis $r11, $r7, $r0
	bsr $r17, Lbsr14
	subq $r10, 0xa1, $r6
Lbsr14:
	mulq $r5, 0xff, $r1
	br Lbr15
	addq $r31, $r10, $r8
	subq $r14, 0x08, $r5
Lbr15:
	ldq $r8, 664($r12)
	ldq $r10, 1824($r11)
	ble $r4, Lb16
	eqv $r11, $r31, $r2
	sll $r11, 63, $r7
Lb16:
	mulq $r8, 0x80, $r2
	sra $r11, 2, $r2
	ldq $r5, 424($r11)
	mulq $r1, $r3, $r7
	bge $r1, Lb17
	cmpule $r10, $r14, $r4
	bis $r6, $r11, $r9
	subq $r3, 0x07, $r5
Lb17:
	bne $r6, Lb18
	bic $r12, $r9, $r5
	lda $r15, 127
	sll $r11, $r15, $r4
	subq $r3, 0xa3, $r8
Lb18:
	mulq $r8, $r2, $r9
	stq $r6, 1584($r12)
	addq $r15, 0x81, $r8
	stq $r3, 1008($r11)
	subq $r31, $r6, $r6
	mulq $r3, $r1, $r3
	sra $r0, 0, $r2
	addq $r7, 0xd6, $r8
	ldq $r9, 584($r12)
	mulq $r12, $r16, $r9
	bsr $r16, Lbsr19
	sra $r14, 9, $r9
Lbsr19:
	lda $r15, 64
	srl $r0, $r15, $r7
	br Lbr20
	cmpeq $r11, 0xa5, $r7
Lbr20:
	bis $r1, 0x41, $r5
	mulq $r14, 0x03, $r1
	bge $r12, Lb21
	eqv $r7, $r17, $r10
Lb21:
	beq $r9, Lb22
	addq $r15, 0x0f, $r7
Lb22:
	cmpeq $r12, 0x20, $r10
	stq $r17, 1664($r11)
	mulq $r1, 0x7f, $r9
	addq $r7, $r11, $r4
	ble $r1, Lb23
	xor $r17, $r16, $r10
Lb23:
	call_pal 0x555	# halt
