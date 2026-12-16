	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 21
	lda $r1, 29483
	lda $r2, 17365
	lda $r3, 21610
	lda $r4, 6081
	lda $r5, -1431
	lda $r6, 213
	lda $r7, 4362
	lda $r8, -15398
	lda $r9, -21039
	lda $r10, 141
	lda $r14, 23158
	lda $r15, 10306
	lda $r16, 21734
	lda $r17, 10368
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	br Lbr1
	cmplt $r6, 0x6c, $r0
Lbr1:
	ldq $r10, 1976($r12)
	addq $r6, 0xd2, $r6
	beq $r3, Lb2
	addq $r11, 0x79, $r8
	and $r11, $r7, $r6
	xor $r15, 0x0f, $r10
Lb2:
	blbs $r14, Lb3
	addq $r14, 0x03, $r3
	cmpule $r4, $r4, $r0
Lb3:
	stq $r6, 472($r12)
	mulq $r17, 0x10, $r10
	addq $r1, $r2, $r1
	blt $r8, Lb4
	lda $r15, 64
	sra $r16, $r15, $r5
	lda $r15, 2
	sll $r8, $r15, $r4
	subq $r7, $r6, $r5
Lb4:
	lda $r13, 3	# loop count
Lloop5:
	subq $r11, $r15, $r6
	addq $r7, $r11, $r10
	subq $r13, 0x1, $r13
	bgt $r13, Lloop5
	blt $r6, Lb6
	srl $r15, 19, $r2
Lb6:
	br Lbr7
	subq $r5, 0x6e, $r8
Lbr7:
	lda $r15, 65
	srl $r3, $r15, $r2
	subq $r16, 0x10, $r4
	lda $r15, 2
	sll $r0, $r15, $r8
	lda $r13, 3	# loop count
Lloop8:
	addq $r7, 0xde, $r4
	eqv $r16, 0xf4, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop8
	bsr $r17, Lbsr9
	cmpule $r6, 0x03, $r2
Lbsr9:
	and $r9, $r16, $r5
	stq $r8, 1384($r11)
	mulq $r3, 0xff, $r3
	and $r3, 0xc8, $r9
	ble $r7, Lb10
	sll $r12, 3, $r7
Lb10:
	lda $r15, 64
	srl $r16, $r15, $r7
	beq $r15, Lb11
	eqv $r4, 0x1f, $r4
	subq $r7, 0x1b, $r0
Lb11:
	mulq $r11, 0x01, $r3
	blt $r8, Lb12
	srl $r1, 47, $r3
	subq $r3, $r14, $r6
	cmple $r5, 0x49, $r3
Lb12:
	ldq $r5, 1136($r11)
	lda $r13, 6	# loop count
Lloop13:
	addq $r5, $r5, $r9
	subq $r10, 0x00, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop13
	mulq $r15, 0x07, $r0
	lda $r13, 3	# loop count
Lloop14:
	lda $r15, 127
	srl $r15, $r15, $r10
	sra $r6, 32, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop14
	lda $r13, 5	# loop count
Lloop15:
	bic $r6, 0x02, $r5
	addq $r4, $r14, $r2
	subq $r13, 0x1, $r13
	bgt $r13, Lloop15
	cmpeq $r15, $r12, $r8
	blt $r16, Lb16
	sll $r17, 15, $r2
	addq $r15, $r15, $r8
	and $r2, 0x92, $r9
Lb16:
	cmpult $r14, $r31, $r4
	stq $r17, 864($r12)
	blt $r15, Lb17
	sll $r6, 32, $r1
	bis $r14, 0x75, $r0
Lb17:
	lda $r13, 5	# loop count
Lloop18:
	addq $r12, $r4, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop18
	mulq $r31, 0x03, $r2
	mulq $r7, 0xfe, $r4
	subq $r2, $r5, $r9
	br Lbr19
	addq $r15, $r11, $r6
	lda $r15, 32
	sra $r3, $r15, $r2
Lbr19:
	bsr $r17, Lbsr20
	lda $r15, 31
	sll $r3, $r15, $r1
Lbsr20:
	mulq $r1, 0x00, $r4
	bsr $r17, Lbsr21
	ornot $r6, $r1, $r10
Lbsr21:
	mulq $r12, $r4, $r2
	addq $r10, 0x3a, $r6
	bge $r7, Lb22
	lda $r15, 64
	sll $r9, $r15, $r1
	and $r17, 0xaf, $r2
Lb22:
	subq $r4, $r17, $r0
	lda $r13, 4	# loop count
Lloop23:
	cmpult $r12, $r0, $r8
	and $r11, 0x2f, $r4
	subq $r13, 0x1, $r13
	bgt $r13, Lloop23
	br Lbr24
	addq $r7, $r7, $r6
	subq $r31, 0x3f, $r8
Lbr24:
	ldq $r0, 1888($r12)
	stq $r5, 152($r11)
	bis $r0, $r2, $r4
	addq $r17, 0xd3, $r3
	and $r15, 0xc8, $r8
	bgt $r31, Lb25
	addq $r10, $r15, $r9
Lb25:
	lda $r15, 65
	sra $r0, $r15, $r2
	ble $r7, Lb26
	bis $r7, 0xc8, $r10
Lb26:
	ldq $r2, 1728($r11)
	lda $r13, 3	# loop count
Lloop27:
	eqv $r4, 0x07, $r5
	cmpule $r1, 0x3f, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop27
	addq $r14, 0x07, $r3
	addq $r17, $r8, $r6
	ornot $r31, 0xc0, $r3
	mulq $r11, $r4, $r0
	ornot $r4, 0x5a, $r6
	lda $r13, 3	# loop count
Lloop28:
	addq $r3, 0x60, $r3
	addq $r14, $r6, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop28
	bge $r1, Lb29
	addq $r15, 0x0f, $r4
Lb29:
	mulq $r7, 0x00, $r9
	addq $r10, $r1, $r9
	ldq $r8, 1136($r11)
	bis $r7, 0x08, $r5
	bne $r6, Lb30
	cmple $r3, 0x5f, $r1
	bic $r6, $r1, $r6
	addq $r1, 0x0f, $r8
Lb30:
	ble $r11, Lb31
	addq $r3, $r31, $r7
Lb31:
	call_pal 0x555	# halt
