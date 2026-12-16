	.set noat
	.set noreorder
	.set nomacro
	lda $r0, -19170
	lda $r1, -9835
	lda $r2, -2902
	lda $r3, -16807
	lda $r4, 26708
	lda $r5, -31794
	lda $r6, -31352
	lda $r7, -18430
	lda $r8, 26024
	lda $r9, 30727
	lda $r10, 5676
	lda $r14, 65
	lda $r15, 28551
	lda $r16, 17612
	lda $r17, 168
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	mulq $r1, $r7, $r10
	stq $r4, 784($r11)
	ldq $r2, 768($r12)
	mulq $r15, $r31, $r7
	subq $r2, $r11, $r4
	srl $r17, 32, $r5
	mulq $r16, $r4, $r8
	mulq $r12, 0x03, $r6
	sll $r0, 3, $r4
	srl $r16, 7, $r8
	mulq $r31, $r16, $r8
	lda $r15, 64
	sra $r17, $r15, $r2
	bic $r12, $r10, $r8
	ornot $r8, 0x33, $r6
	beq $r8, Lb1
	eqv $r14, 0x3f, $r1
	srl $r1, 61, $r10
	cmplt $r14, $r17, $r9
Lb1:
	bgt $r12, Lb2
	eqv $r31, 0x20, $r10
	addq $r2, 0x99, $r7
Lb2:
	cmpult $r7, $r14, $r0
	sll $r3, 57, $r5
	blbc $r31, Lb3
	subq $r16, $r1, $r3
	cmpeq $r12, 0x81, $r5
Lb3:
	blbs $r17, Lb4
	bic $r16, 0xc8, $r0
Lb4:
	sll $r14, 36, $r9
	lda $r15, 1
	srl $r3, $r15, $r2
	addq $r15, $r7, $r3
	stq $r0, 1968($r12)
	lda $r13, 6	# loop count
Lloop5:
	bis $r17, 0x80, $r5
	and $r14, 0x20, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop5
	cmple $r10, 0x01, $r3
	lda $r13, 4	# loop count
Lloop6:
	cmple $r9, $r16, $r0
	sll $r10, 20, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop6
	blbc $r14, Lb7
	addq $r2, $r6, $r1
	cmpeq $r17, $r12, $r6
Lb7:
	beq $r9, Lb8
	addq $r8, 0x10, $r7
	bic $r12, $r0, $r7
Lb8:
	beq $r14, Lb9
	addq $r15, $r16, $r2
Lb9:
	mulq $r7, 0x07, $r6
	xor $r7, $r31, $r4
	br Lbr10
	subq $r31, $r11, $r2
Lbr10:
	addq $r16, 0x10, $r2
	blbc $r16, Lb11
	and $r7, $r9, $r10
	sll $r16, 0, $r3
Lb11:
	cmple $r1, 0xfe, $r9
	lda $r15, 0
	srl $r4, $r15, $r0
	beq $r3, Lb12
	lda $r15, 63
	srl $r1, $r15, $r8
Lb12:
	xor $r7, 0x97, $r8
	lda $r15, 64
	sll $r12, $r15, $r4
	mulq $r31, $r14, $r1
	addq $r1, 0x87, $r2
	ldq $r1, 1040($r12)
	blbs $r12, Lb13
	cmple $r16, 0x00, $r10
	subq $r2, 0x1f, $r4
	xor $r8, 0x10, $r2
Lb13:
	bne $r10, Lb14
	subq $r1, 0x10, $r4
	addq $r4, 0xea, $r4
Lb14:
	ldq $r9, 960($r12)
	sra $r1, 12, $r0
	mulq $r6, 0x01, $r7
	blbc $r1, Lb15
	subq $r1, 0x20, $r9
	and $r8, 0xfe, $r0
	lda $r15, 31
	sra $r11, $r15, $r9
Lb15:
	beq $r3, Lb16
	and $r7, 0xdf, $r4
Lb16:
	stq $r17, 552($r11)
	bgt $r9, Lb17
	and $r2, $r5, $r2
Lb17:
	br Lbr18
	addq $r1, 0xfe, $r3
Lbr18:
	and $r8, $r1, $r5
	blt $r8, Lb19
	sll $r2, 45, $r7
Lb19:
	mulq $r3, $r9, $r3
	stq $r3, 704($r12)
	bic $r11, $r6, $r6
	ldq $r9, 1272($r11)
	and $r1, 0x14, $r5
	subq $r8, 0x07, $r8
	lda $r13, 3	# loop count
Lloop20:
	subq $r31, 0x4a, $r6
	and $r1, 0x41, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop20
	lda $r13, 3	# loop count
Lloop21:
	cmpule $r6, 0x41, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop21
	mulq $r4, 0x01, $r0
	subq $r4, $r1, $r1
	bne $r10, Lb22
	bis $r4, 0x90, $r7
	lda $r15, 63
	sra $r10, $r15, $r10
	cmplt $r4, 0x40, $r6
Lb22:
	lda $r15, 0
	sra $r9, $r15, $r1
	addq $r1, $r4, $r8
	mulq $r2, 0xfe, $r7
	bic $r7, 0x0f, $r4
	mulq $r8, 0x00, $r8
	mulq $r0, 0x00, $r8
	blbs $r12, Lb23
	lda $r15, 33
	sll $r10, $r15, $r8
Lb23:
	mulq $r9, 0x03, $r1
	lda $r15, 63
	sll $r1, $r15, $r4
	subq $r9, 0x3d, $r2
	br Lbr24
	subq $r8, $r1, $r2
	cmple $r3, $r2, $r8
Lbr24:
	eqv $r8, 0x79, $r0
	stq $r17, 360($r12)
	sra $r7, 62, $r9
	xor $r31, 0x3f, $r8
	lda $r13, 4	# loop count
Lloop25:
	lda $r15, 2
	sll $r4, $r15, $r4
	subq $r13, 0x1, $r13
	bgt $r13, Lloop25
	ldq $r8, 712($r12)
	and $r31, 0x40, $r4
	subq $r12, 0x41, $r6
	ldq $r4, 728($r11)
	subq $r5, 0x00, $r9
	lda $r13, 5	# loop count
Lloop26:
	ornot $r1, $r4, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop26
	mulq $r8, $r0, $r2
	addq $r11, $r7, $r4
	mulq $r8, $r2, $r9
	addq $r5, 0xe8, $r7
	mulq $r2, $r4, $r2
	ldq $r2, 1192($r12)
	bic $r3, 0x3a, $r5
	lda $r13, 3	# loop count
Lloop27:
	addq $r10, $r1, $r3
	subq $r13, 0x1, $r13
	bgt $r13, Lloop27
	ldq $r8, 344($r11)
	lda $r15, 0
	srl $r6, $r15, $r1
	lda $r13, 3	# loop count
Lloop28:
	addq $r5, 0x92, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop28
	bge $r7, Lb29
	cmpeq $r0, 0xc5, $r5
Lb29:
	lda $r13, 5	# loop count
Lloop30:
	bic $r3, 0xa4, $r10
	subq $r13, 0x1, $r13
	bgt $r13, Lloop30
	bgt $r31, Lb31
	subq $r31, $r31, $r7
	sra $r31, 54, $r3
	cmpule $r31, $r14, $r0
Lb31:
	lda $r15, 1
	srl $r12, $r15, $r7
	call_pal 0x555	# halt
