	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 22399
	lda $r1, 4059
	lda $r2, 243
	lda $r3, 140
	lda $r4, -18921
	lda $r5, 12974
	lda $r6, 13103
	lda $r7, 10080
	lda $r8, 29
	lda $r9, 15101
	lda $r10, 224
	lda $r14, 8299
	lda $r15, 179
	lda $r16, -30693
	lda $r17, 190
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	subq $r5, $r8, $r4
	subq $r15, 0x7f, $r3
	cmplt $r2, 0x4a, $r9
	stq $r11, 32($r12)
	sll $r17, 33, $r3
	sll $r31, 0, $r10
	ornot $r0, $r3, $r6
	mulq $r11, 0x02, $r4
	ldq $r5, 1160($r11)
	mulq $r12, $r17, $r4
	stq $r0, 1736($r12)
	ldq $r7, 272($r11)
	bne $r12, Lb1
	cmplt $r9, 0xe4, $r8
	bic $r0, $r6, $r2
	bis $r8, 0x0f, $r0
Lb1:
	subq $r17, $r11, $r8
	mulq $r14, $r15, $r6
	mulq $r14, $r10, $r1
	mulq $r10, $r14, $r4
	stq $r10, 2016($r12)
	sll $r31, 35, $r1
	addq $r3, $r4, $r0
	stq $r2, 1328($r11)
	xor $r17, 0x0f, $r3
	ldq $r2, 1864($r12)
	bsr $r17, Lbsr2
	bic $r12, 0x3f, $r8
Lbsr2:
	subq $r31, $r11, $r0
	stq $r11, 1608($r11)
	and $r7, $r15, $r4
	subq $r7, $r15, $r3
	lda $r13, 6	# loop count
Lloop3:
	and $r4, $r14, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop3
	mulq $r3, 0x80, $r7
	stq $r9, 200($r11)
	blbc $r10, Lb4
	subq $r0, 0x7f, $r3
	addq $r1, 0xf6, $r3
	subq $r16, $r8, $r1
Lb4:
	stq $r6, 496($r12)
	bsr $r16, Lbsr5
	cmple $r8, $r9, $r9
Lbsr5:
	mulq $r0, 0x07, $r2
	bsr $r17, Lbsr6
	ornot $r17, 0x80, $r10
Lbsr6:
	lda $r13, 5	# loop count
Lloop7:
	subq $r6, $r2, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop7
	br Lbr8
	cmpeq $r6, $r4, $r10
	and $r31, $r15, $r10
Lbr8:
	subq $r15, $r14, $r3
	lda $r13, 3	# loop count
Lloop9:
	subq $r5, 0x08, $r9
	subq $r9, $r0, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop9
	bsr $r16, Lbsr10
	subq $r1, 0xb6, $r4
Lbsr10:
	lda $r13, 3	# loop count
Lloop11:
	xor $r2, 0xfe, $r2
	lda $r15, 255
	sll $r7, $r15, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop11
	stq $r1, 1008($r11)
	beq $r16, Lb12
	xor $r15, 0x20, $r7
Lb12:
	ldq $r0, 1616($r12)
	ble $r1, Lb13
	sll $r5, 37, $r7
	bis $r8, 0x07, $r7
	cmplt $r4, $r1, $r3
Lb13:
	addq $r1, $r0, $r4
	subq $r9, 0x07, $r0
	mulq $r17, $r15, $r0
	mulq $r4, 0x03, $r1
	mulq $r3, $r5, $r0
	mulq $r11, $r12, $r5
	mulq $r4, $r6, $r9
	mulq $r15, 0xfe, $r8
	cmplt $r12, 0xc8, $r6
	stq $r12, 1568($r12)
	mulq $r7, $r16, $r9
	ldq $r10, 960($r11)
	mulq $r12, $r14, $r2
	blbc $r10, Lb14
	xor $r31, $r15, $r4
Lb14:
	sll $r8, 2, $r4
	lda $r13, 3	# loop count
Lloop15:
	srl $r0, 32, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop15
	addq $r5, 0x3f, $r4
	cmpeq $r10, 0x6c, $r9
	mulq $r2, $r9, $r3
	xor $r5, 0x07, $r10
	ldq $r5, 152($r11)
	blt $r7, Lb16
	subq $r11, $r4, $r10
	sra $r2, 3, $r10
	subq $r11, 0xfa, $r0
Lb16:
	bsr $r17, Lbsr17
	addq $r10, 0x98, $r4
Lbsr17:
	ldq $r1, 1008($r12)
	ble $r15, Lb18
	addq $r2, 0xf0, $r10
	bic $r4, $r16, $r7
Lb18:
	bsr $r16, Lbsr19
	subq $r4, 0x7f, $r5
Lbsr19:
	bsr $r16, Lbsr20
	eqv $r9, $r11, $r0
Lbsr20:
	ldq $r0, 600($r11)
	mulq $r0, $r31, $r9
	lda $r13, 5	# loop count
Lloop21:
	sra $r14, 2, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop21
	br Lbr22
	addq $r16, 0x08, $r0
Lbr22:
	subq $r17, $r2, $r1
	mulq $r2, 0x80, $r1
	ldq $r9, 480($r11)
	stq $r8, 0($r11)
	blbc $r0, Lb23
	addq $r9, 0x81, $r2
Lb23:
	mulq $r2, $r2, $r2
	mulq $r16, 0x00, $r10
	blbc $r1, Lb24
	addq $r10, $r8, $r2
	addq $r31, $r1, $r1
Lb24:
	br Lbr25
	subq $r4, 0x51, $r7
Lbr25:
	addq $r4, $r11, $r0
	mulq $r4, $r31, $r3
	lda $r13, 4	# loop count
Lloop26:
	lda $r15, 33
	srl $r2, $r15, $r3
	addq $r1, $r10, $r4
	subq $r13, 0x1, $r13
	bgt $r13, Lloop26
	subq $r5, 0x0f, $r6
	bsr $r17, Lbsr27
	bic $r11, $r31, $r7
Lbsr27:
	bne $r0, Lb28
	bic $r4, $r15, $r3
	subq $r7, $r12, $r6
	and $r14, 0xfe, $r5
Lb28:
	sll $r6, 49, $r4
	lda $r13, 5	# loop count
Lloop29:
	cmplt $r17, 0x0b, $r3
	lda $r15, 0
	sll $r3, $r15, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop29
	subq $r15, $r4, $r10
	mulq $r3, 0x10, $r2
	bic $r11, $r16, $r2
	addq $r8, $r17, $r5
	call_pal 0x555	# halt
