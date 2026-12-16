	.set noat
	.set noreorder
	.set nomacro
	lda $r0, -30715
	lda $r1, 10965
	lda $r2, 21227
	lda $r3, 22407
	lda $r4, -28319
	lda $r5, 16238
	lda $r6, 2255
	lda $r7, 23341
	lda $r8, 21296
	lda $r9, 88
	lda $r10, 24884
	lda $r14, 32651
	lda $r15, 12194
	lda $r16, 27
	lda $r17, 31888
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	bis $r16, 0x07, $r10
	ldq $r1, 1672($r12)
	mulq $r0, 0x10, $r7
	bis $r0, 0xb7, $r8
	ldq $r9, 224($r12)
	stq $r15, 880($r12)
	mulq $r1, $r12, $r7
	beq $r11, Lb1
	srl $r12, 7, $r10
	cmplt $r3, 0x20, $r6
Lb1:
	cmplt $r16, 0x0f, $r3
	lda $r15, 32
	srl $r0, $r15, $r6
	blbc $r7, Lb2
	lda $r15, 2
	sll $r9, $r15, $r10
Lb2:
	xor $r6, $r15, $r9
	xor $r10, $r0, $r6
	stq $r0, 1944($r12)
	ldq $r2, 872($r11)
	stq $r14, 1736($r11)
	subq $r0, 0x07, $r8
	stq $r0, 1040($r11)
	blbc $r6, Lb3
	ornot $r4, $r3, $r4
	subq $r10, $r1, $r7
	subq $r31, $r14, $r3
Lb3:
	ornot $r12, 0x0f, $r9
	br Lbr4
	subq $r11, $r6, $r8
Lbr4:
	bge $r0, Lb5
	cmpule $r0, $r2, $r10
Lb5:
	eqv $r1, $r12, $r4
	mulq $r7, 0x03, $r2
	mulq $r15, $r5, $r7
	ldq $r7, 1616($r12)
	sll $r1, 37, $r9
	mulq $r16, $r5, $r8
	bgt $r14, Lb6
	lda $r15, 32
	sra $r3, $r15, $r3
Lb6:
	br Lbr7
	bis $r0, $r0, $r0
Lbr7:
	beq $r17, Lb8
	sra $r0, 1, $r6
	cmpeq $r15, 0x07, $r0
Lb8:
	ornot $r12, 0x89, $r5
	blbc $r14, Lb9
	cmple $r5, 0x0e, $r3
Lb9:
	mulq $r8, 0x7f, $r7
	addq $r10, 0x75, $r9
	and $r1, $r10, $r0
	ldq $r4, 1544($r11)
	mulq $r4, 0xff, $r4
	stq $r7, 920($r12)
	stq $r3, 344($r12)
	br Lbr10
	addq $r3, $r5, $r6
Lbr10:
	eqv $r14, 0x71, $r7
	stq $r0, 96($r12)
	bsr $r17, Lbsr11
	and $r8, $r15, $r4
Lbsr11:
	subq $r8, 0x10, $r5
	bge $r4, Lb12
	cmple $r5, $r5, $r10
	subq $r3, $r16, $r7
Lb12:
	xor $r0, 0x64, $r6
	blbs $r11, Lb13
	bis $r11, $r10, $r10
Lb13:
	lda $r13, 5	# loop count
Lloop14:
	subq $r6, 0xe6, $r0
	subq $r13, 0x1, $r13
	bgt $r13, Lloop14
	mulq $r17, 0xfe, $r3
	stq $r3, 1912($r12)
	stq $r7, 1472($r12)
	stq $r1, 1568($r12)
	subq $r0, 0x03, $r1
	ldq $r8, 1200($r12)
	bne $r14, Lb15
	and $r15, $r14, $r8
Lb15:
	br Lbr16
	addq $r14, $r4, $r8
	subq $r9, $r4, $r8
Lbr16:
	addq $r17, 0x7f, $r1
	stq $r14, 648($r12)
	ldq $r1, 1912($r12)
	ldq $r1, 1280($r12)
	srl $r6, 33, $r3
	srl $r11, 62, $r2
	sra $r4, 2, $r10
	ldq $r5, 976($r12)
	ornot $r14, 0x6f, $r10
	subq $r11, $r3, $r6
	mulq $r4, $r17, $r1
	subq $r16, $r16, $r6
	beq $r6, Lb17
	subq $r9, 0x80, $r0
	bic $r0, 0x41, $r2
	cmpeq $r15, 0x1f, $r9
Lb17:
	mulq $r10, 0xff, $r8
	br Lbr18
	subq $r16, 0x8b, $r1
	addq $r11, $r14, $r0
Lbr18:
	bne $r15, Lb19
	ornot $r7, 0x00, $r9
	cmplt $r3, 0x3f, $r9
	addq $r10, 0x7f, $r10
Lb19:
	ldq $r5, 1568($r12)
	bsr $r16, Lbsr20
	sra $r10, 44, $r10
Lbsr20:
	stq $r10, 1608($r11)
	mulq $r5, $r3, $r5
	and $r16, $r1, $r9
	bge $r16, Lb21
	subq $r14, 0xce, $r2
	addq $r7, $r8, $r7
	subq $r14, $r6, $r0
Lb21:
	eqv $r16, 0x10, $r6
	lda $r13, 4	# loop count
Lloop22:
	ornot $r10, $r17, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop22
	blbs $r8, Lb23
	and $r0, 0x9f, $r8
	subq $r14, $r16, $r4
Lb23:
	xor $r8, $r7, $r5
	bis $r0, $r4, $r9
	subq $r16, $r14, $r0
	eqv $r9, $r1, $r1
	mulq $r3, 0x7f, $r10
	eqv $r0, 0x41, $r2
	blt $r10, Lb24
	subq $r0, $r4, $r6
Lb24:
	ldq $r4, 488($r11)
	srl $r31, 3, $r9
	ldq $r8, 1896($r11)
	mulq $r6, 0x07, $r10
	addq $r10, $r3, $r10
	bis $r2, $r1, $r2
	ldq $r6, 1624($r12)
	stq $r31, 1968($r12)
	mulq $r16, 0x7f, $r9
	mulq $r9, $r8, $r2
	ldq $r2, 1072($r11)
	call_pal 0x555	# halt
