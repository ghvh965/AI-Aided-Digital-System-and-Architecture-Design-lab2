	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 22651
	lda $r1, -17182
	lda $r2, 23914
	lda $r3, -26158
	lda $r4, 26678
	lda $r5, 2804
	lda $r6, 2338
	lda $r7, 14301
	lda $r8, 83
	lda $r9, -28675
	lda $r10, 4250
	lda $r14, 3799
	lda $r15, 20385
	lda $r16, 5413
	lda $r17, 30884
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	mulq $r12, $r4, $r6
	stq $r7, 624($r11)
	subq $r16, 0x83, $r0
	stq $r17, 176($r12)
	stq $r3, 544($r11)
	mulq $r9, 0x80, $r8
	and $r7, 0x11, $r10
	bge $r14, Lb1
	addq $r5, $r6, $r10
	subq $r7, 0x10, $r1
Lb1:
	mulq $r9, 0xfe, $r9
	lda $r15, 255
	sra $r14, $r15, $r6
	sll $r8, 63, $r1
	and $r0, 0xff, $r0
	bne $r7, Lb2
	lda $r15, 65
	sra $r10, $r15, $r9
	eqv $r0, $r0, $r9
Lb2:
	bsr $r17, Lbsr3
	subq $r15, $r14, $r6
Lbsr3:
	mulq $r15, 0xfe, $r3
	stq $r15, 1456($r11)
	stq $r15, 1864($r12)
	mulq $r11, $r17, $r1
	mulq $r5, $r5, $r10
	addq $r6, $r12, $r10
	br Lbr4
	subq $r12, 0xfc, $r9
Lbr4:
	cmple $r6, 0x01, $r8
	bne $r10, Lb5
	bic $r7, 0x02, $r2
	bis $r10, 0x8f, $r9
Lb5:
	beq $r31, Lb6
	and $r9, $r1, $r1
Lb6:
	blt $r16, Lb7
	bis $r7, $r3, $r5
	cmple $r4, 0x07, $r0
	sll $r1, 3, $r6
Lb7:
	bgt $r16, Lb8
	subq $r31, 0x08, $r1
	sra $r17, 16, $r10
Lb8:
	mulq $r11, $r2, $r10
	lda $r13, 4	# loop count
Lloop9:
	lda $r15, 63
	srl $r31, $r15, $r5
	addq $r3, 0x7e, $r2
	subq $r13, 0x1, $r13
	bgt $r13, Lloop9
	blbc $r16, Lb10
	addq $r12, $r8, $r1
	bis $r1, $r3, $r8
	sll $r8, 32, $r4
Lb10:
	addq $r3, 0x02, $r8
	subq $r4, $r7, $r0
	addq $r31, 0x02, $r3
	addq $r6, 0xc8, $r3
	cmpult $r8, $r31, $r6
	mulq $r3, $r5, $r7
	bic $r10, $r17, $r7
	addq $r8, $r2, $r10
	lda $r15, 2
	srl $r3, $r15, $r0
	addq $r12, 0x40, $r10
	lda $r15, 0
	sra $r14, $r15, $r6
	subq $r8, 0x00, $r3
	mulq $r7, $r17, $r6
	bgt $r31, Lb11
	subq $r8, $r0, $r7
	subq $r12, $r4, $r6
Lb11:
	stq $r15, 216($r12)
	and $r17, $r2, $r8
	subq $r17, $r31, $r1
	mulq $r3, $r0, $r0
	stq $r10, 1728($r11)
	lda $r13, 3	# loop count
Lloop12:
	subq $r7, $r16, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop12
	lda $r15, 255
	srl $r12, $r15, $r4
	mulq $r3, 0x07, $r5
	mulq $r3, $r31, $r4
	stq $r10, 1256($r11)
	stq $r0, 1144($r11)
	mulq $r12, 0xfe, $r5
	br Lbr13
	subq $r0, $r2, $r10
	lda $r15, 64
	sll $r31, $r15, $r9
Lbr13:
	lda $r13, 5	# loop count
Lloop14:
	lda $r15, 64
	srl $r1, $r15, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop14
	sra $r5, 15, $r3
	mulq $r14, $r2, $r0
	lda $r15, 32
	sra $r31, $r15, $r2
	stq $r2, 840($r11)
	addq $r10, $r12, $r9
	beq $r16, Lb15
	sll $r11, 33, $r1
	lda $r15, 1
	srl $r12, $r15, $r0
Lb15:
	blt $r6, Lb16
	addq $r10, $r2, $r3
	cmpeq $r6, $r2, $r0
Lb16:
	ldq $r10, 1968($r11)
	mulq $r15, $r7, $r0
	stq $r31, 960($r12)
	bge $r12, Lb17
	sll $r3, 47, $r0
Lb17:
	stq $r9, 1096($r12)
	addq $r2, $r6, $r6
	cmpule $r8, $r7, $r7
	bsr $r16, Lbsr18
	subq $r7, 0xff, $r1
Lbsr18:
	mulq $r3, 0x02, $r1
	stq $r11, 1360($r11)
	lda $r13, 3	# loop count
Lloop19:
	lda $r15, 32
	sll $r4, $r15, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop19
	subq $r1, 0x08, $r9
	beq $r3, Lb20
	lda $r15, 31
	sll $r12, $r15, $r10
	xor $r0, $r12, $r9
	ornot $r16, 0x3f, $r0
Lb20:
	mulq $r2, $r9, $r0
	mulq $r2, $r5, $r3
	stq $r9, 984($r11)
	lda $r13, 6	# loop count
Lloop21:
	lda $r15, 31
	srl $r7, $r15, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop21
	eqv $r31, 0xc6, $r10
	mulq $r14, $r4, $r6
	bsr $r16, Lbsr22
	subq $r14, 0x41, $r10
Lbsr22:
	mulq $r17, 0x02, $r7
	blbs $r14, Lb23
	sra $r5, 47, $r1
	bis $r10, 0x41, $r0
	addq $r14, $r4, $r7
Lb23:
	call_pal 0x555	# halt
