	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 6532
	lda $r1, 27433
	lda $r2, -2736
	lda $r3, 106
	lda $r4, 20017
	lda $r5, 28554
	lda $r6, -26621
	lda $r7, 534
	lda $r8, 20447
	lda $r9, 186
	lda $r10, 14564
	lda $r14, 14539
	lda $r15, 6599
	lda $r16, -31711
	lda $r17, 29733
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	ldq $r1, 592($r12)
	bic $r1, $r16, $r3
	sll $r2, 16, $r1
	mulq $r16, 0x01, $r7
	bsr $r17, Lbsr1
	subq $r6, 0x17, $r6
Lbsr1:
	bgt $r31, Lb2
	bic $r9, $r10, $r5
	subq $r3, 0x10, $r9
Lb2:
	bsr $r16, Lbsr3
	addq $r31, $r1, $r2
Lbsr3:
	bsr $r17, Lbsr4
	sll $r7, 17, $r2
Lbsr4:
	bgt $r12, Lb5
	sra $r12, 0, $r4
	eqv $r8, 0x41, $r5
Lb5:
	mulq $r31, 0x02, $r0
	cmplt $r7, $r4, $r0
	xor $r31, $r12, $r3
	bne $r1, Lb6
	subq $r3, $r12, $r5
Lb6:
	lda $r13, 3	# loop count
Lloop7:
	bic $r9, $r8, $r10
	lda $r15, 127
	sra $r31, $r15, $r9
	subq $r13, 0x1, $r13
	bgt $r13, Lloop7
	and $r31, 0x09, $r1
	addq $r0, $r9, $r9
	stq $r14, 1616($r11)
	ldq $r8, 520($r12)
	eqv $r7, $r12, $r6
	lda $r13, 3	# loop count
Lloop8:
	addq $r11, $r9, $r10
	and $r9, 0xff, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop8
	mulq $r31, $r31, $r3
	subq $r8, 0xa2, $r0
	mulq $r11, 0xff, $r1
	mulq $r6, $r3, $r6
	mulq $r4, $r7, $r6
	ldq $r1, 1336($r12)
	blbs $r7, Lb9
	sra $r2, 3, $r6
Lb9:
	lda $r13, 5	# loop count
Lloop10:
	cmpeq $r4, $r14, $r1
	lda $r15, 64
	srl $r14, $r15, $r9
	subq $r13, 0x1, $r13
	bgt $r13, Lloop10
	lda $r15, 63
	sra $r11, $r15, $r2
	bge $r12, Lb11
	addq $r16, $r5, $r10
	and $r0, $r4, $r4
Lb11:
	ornot $r1, 0x80, $r1
	bge $r0, Lb12
	subq $r11, 0x03, $r10
	bis $r16, 0x7f, $r9
	addq $r11, $r15, $r5
Lb12:
	blbc $r5, Lb13
	and $r4, $r12, $r8
	subq $r2, $r1, $r7
	subq $r15, $r10, $r6
Lb13:
	and $r6, $r4, $r1
	ldq $r0, 464($r11)
	ldq $r1, 552($r12)
	stq $r5, 1208($r11)
	lda $r13, 3	# loop count
Lloop14:
	cmpule $r3, 0x8f, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop14
	mulq $r16, $r12, $r10
	addq $r2, 0x04, $r10
	subq $r31, 0x02, $r10
	addq $r15, 0xff, $r7
	bne $r11, Lb15
	lda $r15, 1
	sra $r12, $r15, $r1
Lb15:
	cmpeq $r6, $r6, $r4
	blbc $r6, Lb16
	subq $r17, 0x8a, $r0
	srl $r0, 29, $r4
	sll $r9, 52, $r3
Lb16:
	blbc $r4, Lb17
	lda $r15, 0
	sra $r9, $r15, $r1
	and $r4, 0x08, $r5
	bic $r14, 0xff, $r3
Lb17:
	blbc $r17, Lb18
	bis $r15, $r17, $r3
Lb18:
	bsr $r17, Lbsr19
	addq $r9, 0xf3, $r10
Lbsr19:
	stq $r12, 1728($r11)
	mulq $r12, 0x80, $r1
	subq $r7, 0x80, $r0
	subq $r15, $r14, $r3
	stq $r1, 56($r11)
	ornot $r10, $r14, $r4
	mulq $r4, 0x07, $r4
	bsr $r17, Lbsr20
	lda $r15, 33
	srl $r3, $r15, $r6
Lbsr20:
	stq $r8, 408($r11)
	cmple $r5, $r15, $r1
	mulq $r2, $r7, $r4
	ldq $r7, 1104($r12)
	blbc $r11, Lb21
	addq $r16, $r15, $r2
Lb21:
	mulq $r7, 0x07, $r10
	mulq $r1, 0xff, $r2
	mulq $r11, $r5, $r1
	subq $r17, $r0, $r1
	stq $r11, 1736($r12)
	lda $r13, 4	# loop count
Lloop22:
	xor $r9, $r0, $r6
	addq $r6, 0x17, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop22
	mulq $r3, $r1, $r0
	ldq $r4, 1256($r12)
	addq $r9, 0x72, $r3
	mulq $r16, $r31, $r0
	srl $r1, 31, $r8
	and $r0, 0x7f, $r3
	beq $r6, Lb23
	bic $r6, $r16, $r1
Lb23:
	ldq $r7, 424($r11)
	mulq $r10, $r12, $r6
	ldq $r8, 1456($r11)
	mulq $r8, $r4, $r5
	bge $r3, Lb24
	addq $r4, 0xa7, $r8
Lb24:
	subq $r17, 0x20, $r1
	lda $r15, 33
	sra $r0, $r15, $r8
	mulq $r17, 0x07, $r7
	mulq $r16, $r14, $r0
	cmplt $r31, $r10, $r8
	mulq $r7, $r17, $r6
	ble $r4, Lb25
	bic $r5, 0xc8, $r3
Lb25:
	subq $r4, 0x8f, $r9
	ornot $r0, $r7, $r1
	bsr $r17, Lbsr26
	lda $r15, 127
	sra $r14, $r15, $r4
Lbsr26:
	bne $r8, Lb27
	addq $r10, 0xff, $r4
Lb27:
	ldq $r10, 624($r11)
	blbc $r6, Lb28
	addq $r15, 0xff, $r1
	bic $r2, 0x6b, $r10
	subq $r16, 0xfe, $r0
Lb28:
	and $r9, $r31, $r5
	lda $r13, 5	# loop count
Lloop29:
	subq $r6, 0xff, $r5
	eqv $r31, 0xfd, $r8
	subq $r13, 0x1, $r13
	bgt $r13, Lloop29
	mulq $r17, $r10, $r2
	stq $r1, 152($r11)
	xor $r0, 0x02, $r0
	bis $r9, 0xc2, $r8
	subq $r6, 0xf9, $r3
	addq $r17, $r16, $r7
	subq $r16, $r5, $r8
	ldq $r10, 832($r11)
	stq $r12, 1552($r11)
	blbs $r3, Lb30
	sra $r10, 31, $r2
	xor $r8, 0x3f, $r3
	addq $r4, $r9, $r7
Lb30:
	lda $r13, 4	# loop count
Lloop31:
	and $r7, $r4, $r4
	and $r6, 0x3f, $r2
	subq $r13, 0x1, $r13
	bgt $r13, Lloop31
	subq $r15, $r5, $r3
	subq $r4, $r17, $r8
	bsr $r16, Lbsr32
	xor $r14, 0xd5, $r8
Lbsr32:
	stq $r9, 1040($r11)
	ldq $r1, 640($r12)
	call_pal 0x555	# halt
