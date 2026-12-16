	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 1685
	lda $r1, -22766
	lda $r2, -11467
	lda $r3, 71
	lda $r4, 13670
	lda $r5, -27809
	lda $r6, 28138
	lda $r7, 3065
	lda $r8, 11237
	lda $r9, 31234
	lda $r10, 35
	lda $r14, 21599
	lda $r15, 23995
	lda $r16, 11282
	lda $r17, 42
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	br Lbr1
	and $r16, $r14, $r7
Lbr1:
	bsr $r16, Lbsr2
	subq $r0, 0xfe, $r8
Lbsr2:
	subq $r31, 0x21, $r10
	mulq $r1, 0x07, $r10
	mulq $r11, $r4, $r8
	lda $r15, 2
	sra $r15, $r15, $r7
	stq $r8, 1256($r12)
	mulq $r15, $r4, $r1
	stq $r5, 208($r11)
	subq $r5, $r8, $r8
	and $r0, $r16, $r8
	addq $r9, $r31, $r6
	mulq $r4, $r14, $r10
	lda $r15, 65
	sll $r9, $r15, $r1
	ornot $r3, 0x02, $r7
	mulq $r15, $r5, $r9
	beq $r8, Lb3
	subq $r31, 0x20, $r8
Lb3:
	addq $r10, $r5, $r0
	ldq $r4, 304($r11)
	and $r15, 0x80, $r9
	bsr $r17, Lbsr4
	subq $r11, $r31, $r4
Lbsr4:
	addq $r6, $r0, $r7
	stq $r31, 40($r12)
	bsr $r16, Lbsr5
	subq $r16, $r8, $r3
Lbsr5:
	bis $r14, $r10, $r1
	cmpult $r4, $r10, $r7
	ldq $r10, 528($r12)
	lda $r13, 3	# loop count
Lloop6:
	bic $r15, $r8, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop6
	ldq $r9, 1592($r12)
	beq $r16, Lb7
	subq $r31, $r31, $r4
	addq $r31, 0x03, $r2
	lda $r15, 255
	sra $r10, $r15, $r8
Lb7:
	ldq $r5, 1280($r11)
	mulq $r9, 0x07, $r1
	sra $r17, 46, $r0
	addq $r1, $r14, $r2
	bis $r6, $r11, $r3
	addq $r31, 0x00, $r3
	sll $r17, 46, $r3
	subq $r12, 0x48, $r4
	mulq $r12, 0x02, $r7
	mulq $r31, 0xff, $r2
	addq $r12, 0x3f, $r9
	ldq $r6, 1000($r11)
	bic $r1, $r1, $r0
	xor $r11, 0x41, $r6
	mulq $r15, 0xcc, $r0
	lda $r13, 5	# loop count
Lloop8:
	addq $r15, $r3, $r6
	bis $r0, $r10, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop8
	mulq $r8, 0x00, $r8
	cmple $r9, $r5, $r7
	stq $r2, 1496($r11)
	lda $r13, 6	# loop count
Lloop9:
	bic $r4, 0x20, $r0
	bis $r5, 0x01, $r10
	subq $r13, 0x1, $r13
	bgt $r13, Lloop9
	addq $r31, $r16, $r1
	br Lbr10
	and $r11, 0x80, $r1
	subq $r9, 0xfe, $r1
Lbr10:
	mulq $r15, $r3, $r6
	stq $r4, 1960($r11)
	blbs $r2, Lb11
	subq $r5, 0x0f, $r0
	sra $r16, 16, $r2
Lb11:
	lda $r13, 4	# loop count
Lloop12:
	sra $r1, 3, $r2
	subq $r13, 0x1, $r13
	bgt $r13, Lloop12
	ldq $r7, 1000($r12)
	stq $r15, 1816($r11)
	addq $r17, $r1, $r10
	bgt $r10, Lb13
	subq $r10, $r0, $r6
	and $r17, 0x3f, $r10
	subq $r31, 0x40, $r7
Lb13:
	bsr $r17, Lbsr14
	lda $r15, 2
	sll $r15, $r15, $r9
Lbsr14:
	sra $r31, 7, $r0
	blt $r10, Lb15
	addq $r31, 0x40, $r4
	srl $r8, 33, $r2
	lda $r15, 2
	sra $r14, $r15, $r9
Lb15:
	ldq $r2, 1888($r11)
	br Lbr16
	and $r12, $r9, $r1
Lbr16:
	lda $r13, 5	# loop count
Lloop17:
	subq $r17, $r16, $r5
	sra $r15, 47, $r7
	subq $r13, 0x1, $r13
	bgt $r13, Lloop17
	bgt $r6, Lb18
	xor $r15, $r11, $r8
	addq $r2, 0x02, $r6
Lb18:
	bis $r2, $r6, $r3
	bgt $r14, Lb19
	eqv $r15, $r1, $r2
	ornot $r12, $r11, $r5
Lb19:
	stq $r8, 280($r12)
	mulq $r31, $r12, $r1
	mulq $r12, 0x07, $r5
	br Lbr20
	sra $r11, 32, $r9
Lbr20:
	mulq $r10, 0xbc, $r9
	br Lbr21
	ornot $r5, 0x0b, $r0
Lbr21:
	subq $r6, 0x10, $r6
	cmplt $r8, 0xff, $r2
	lda $r13, 6	# loop count
Lloop22:
	bic $r2, $r14, $r9
	eqv $r17, 0x40, $r1
	subq $r13, 0x1, $r13
	bgt $r13, Lloop22
	eqv $r9, $r31, $r10
	bic $r9, $r16, $r2
	ldq $r8, 1608($r11)
	addq $r16, $r3, $r9
	bic $r9, 0x01, $r1
	mulq $r9, $r2, $r5
	bsr $r16, Lbsr23
	ornot $r7, $r9, $r3
Lbsr23:
	br Lbr24
	subq $r10, 0x15, $r7
	ornot $r14, $r5, $r2
Lbr24:
	mulq $r2, $r17, $r1
	addq $r17, $r14, $r1
	subq $r6, $r11, $r9
	subq $r8, $r5, $r5
	ornot $r10, $r0, $r4
	mulq $r4, $r5, $r2
	ldq $r10, 800($r11)
	blbs $r5, Lb25
	eqv $r7, $r16, $r1
	lda $r15, 33
	sll $r17, $r15, $r9
	addq $r6, 0x8b, $r5
Lb25:
	cmple $r31, 0xf3, $r2
	ldq $r10, 760($r11)
	ldq $r6, 1544($r11)
	lda $r15, 127
	srl $r15, $r15, $r5
	mulq $r9, $r7, $r4
	br Lbr26
	subq $r7, $r5, $r10
Lbr26:
	stq $r7, 248($r11)
	bsr $r17, Lbsr27
	addq $r0, 0xff, $r4
Lbsr27:
	br Lbr28
	addq $r31, 0x35, $r0
	and $r14, $r10, $r2
Lbr28:
	addq $r31, 0x81, $r4
	and $r10, 0x44, $r0
	call_pal 0x555	# halt
