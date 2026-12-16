	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 73
	lda $r1, 164
	lda $r2, 24958
	lda $r3, 29221
	lda $r4, 23616
	lda $r5, 22407
	lda $r6, -18290
	lda $r7, 203
	lda $r8, 186
	lda $r9, 27466
	lda $r10, 4937
	lda $r14, 6809
	lda $r15, 32330
	lda $r16, 19656
	lda $r17, -25909
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	sll $r8, 9, $r2
	ldq $r10, 1360($r11)
	addq $r3, $r12, $r1
	sll $r8, 15, $r6
	blbs $r15, Lb1
	subq $r3, 0xa3, $r8
	addq $r1, $r7, $r0
	srl $r11, 18, $r6
Lb1:
	blt $r0, Lb2
	xor $r14, $r0, $r8
Lb2:
	subq $r0, 0xd4, $r1
	mulq $r6, 0x00, $r4
	blt $r8, Lb3
	sra $r17, 8, $r0
Lb3:
	bis $r11, $r11, $r3
	srl $r1, 33, $r9
	bis $r2, 0xc8, $r5
	bgt $r16, Lb4
	addq $r0, $r7, $r8
Lb4:
	addq $r31, 0x80, $r10
	xor $r0, 0x08, $r1
	blbs $r9, Lb5
	bis $r7, 0x08, $r0
	srl $r4, 54, $r5
	addq $r10, $r6, $r1
Lb5:
	bis $r2, $r3, $r2
	lda $r15, 2
	srl $r3, $r15, $r4
	blbs $r5, Lb6
	xor $r31, 0x07, $r6
Lb6:
	lda $r13, 6	# loop count
Lloop7:
	subq $r14, $r12, $r9
	subq $r17, 0xd5, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop7
	addq $r6, $r6, $r9
	mulq $r7, 0x00, $r9
	bsr $r17, Lbsr8
	addq $r11, $r6, $r6
Lbsr8:
	beq $r6, Lb9
	eqv $r2, $r16, $r0
	bic $r10, $r6, $r8
Lb9:
	lda $r13, 6	# loop count
Lloop10:
	bis $r6, 0x8e, $r1
	ornot $r12, $r11, $r4
	subq $r13, 0x1, $r13
	bgt $r13, Lloop10
	addq $r3, 0x00, $r7
	subq $r10, $r9, $r6
	mulq $r2, 0x58, $r1
	subq $r3, 0xf5, $r2
	bge $r7, Lb11
	eqv $r0, 0x80, $r1
	lda $r15, 1
	srl $r8, $r15, $r5
	subq $r11, $r2, $r7
Lb11:
	eqv $r8, 0x7f, $r5
	mulq $r9, 0xff, $r9
	lda $r15, 2
	sra $r3, $r15, $r9
	bne $r10, Lb12
	cmplt $r1, 0x01, $r2
	subq $r10, $r3, $r4
	subq $r12, $r0, $r2
Lb12:
	beq $r9, Lb13
	lda $r15, 33
	srl $r31, $r15, $r5
	ornot $r1, 0x92, $r3
Lb13:
	subq $r10, 0xd1, $r5
	br Lbr14
	addq $r16, $r11, $r1
	eqv $r7, $r4, $r8
Lbr14:
	mulq $r14, $r3, $r0
	stq $r3, 1256($r12)
	blbc $r11, Lb15
	ornot $r9, $r0, $r4
Lb15:
	lda $r13, 6	# loop count
Lloop16:
	addq $r15, 0x29, $r8
	lda $r15, 33
	sll $r2, $r15, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop16
	addq $r14, $r16, $r9
	sll $r16, 31, $r4
	mulq $r14, $r15, $r2
	addq $r16, $r31, $r10
	stq $r9, 864($r12)
	addq $r6, $r31, $r6
	addq $r14, 0x80, $r2
	mulq $r31, 0x01, $r3
	mulq $r8, $r16, $r7
	ble $r10, Lb17
	xor $r9, 0xd4, $r6
Lb17:
	beq $r2, Lb18
	srl $r15, 7, $r6
Lb18:
	stq $r15, 1872($r11)
	eqv $r16, 0x80, $r0
	cmple $r11, 0x08, $r0
	mulq $r31, 0xff, $r9
	blbc $r12, Lb19
	sra $r0, 56, $r7
Lb19:
	stq $r6, 120($r11)
	mulq $r12, $r11, $r5
	bis $r14, $r4, $r2
	bsr $r17, Lbsr20
	xor $r4, $r17, $r9
Lbsr20:
	lda $r13, 4	# loop count
Lloop21:
	xor $r0, $r1, $r1
	subq $r13, 0x1, $r13
	bgt $r13, Lloop21
	eqv $r17, 0x01, $r9
	ldq $r3, 1600($r11)
	bge $r15, Lb22
	subq $r8, $r11, $r8
	subq $r5, 0x3f, $r5
Lb22:
	ldq $r2, 184($r11)
	lda $r13, 5	# loop count
Lloop23:
	bic $r14, $r1, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop23
	cmpule $r10, $r17, $r1
	blbs $r14, Lb24
	addq $r8, $r0, $r6
	sra $r11, 32, $r7
Lb24:
	mulq $r17, 0x03, $r4
	subq $r0, 0x0f, $r4
	subq $r31, 0x21, $r10
	mulq $r8, $r10, $r10
	mulq $r14, 0x07, $r6
	call_pal 0x555	# halt
