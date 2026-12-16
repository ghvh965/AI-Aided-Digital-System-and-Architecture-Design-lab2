	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 8899
	lda $r1, -5258
	lda $r2, -26243
	lda $r3, 53
	lda $r4, 19600
	lda $r5, 4440
	lda $r6, -4452
	lda $r7, 11060
	lda $r8, 160
	lda $r9, 196
	lda $r10, -27071
	lda $r14, 30022
	lda $r15, -3649
	lda $r16, 30331
	lda $r17, -14523
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	bis $r5, $r7, $r2
	ldq $r3, 1032($r11)
	ldq $r0, 1048($r11)
	mulq $r9, 0x80, $r6
	addq $r6, $r0, $r4
	ldq $r4, 1672($r11)
	br Lbr1
	subq $r15, $r9, $r8
Lbr1:
	mulq $r7, 0x00, $r1
	ldq $r10, 640($r12)
	stq $r11, 2024($r12)
	addq $r3, 0x81, $r6
	mulq $r12, $r10, $r10
	blt $r5, Lb2
	addq $r4, $r11, $r1
	srl $r11, 32, $r2
	eqv $r15, 0x40, $r9
Lb2:
	blbc $r7, Lb3
	srl $r11, 32, $r5
Lb3:
	ldq $r9, 1448($r12)
	mulq $r15, $r3, $r8
	addq $r3, 0x03, $r8
	subq $r11, $r15, $r5
	lda $r13, 5	# loop count
Lloop4:
	lda $r15, 33
	sra $r12, $r15, $r3
	subq $r4, 0xff, $r6
	subq $r13, 0x1, $r13
	bgt $r13, Lloop4
	addq $r5, 0xfe, $r8
	bne $r15, Lb5
	ornot $r5, 0x5d, $r3
	addq $r9, $r1, $r10
	bic $r7, $r10, $r6
Lb5:
	mulq $r4, $r11, $r10
	and $r11, 0x1f, $r1
	ldq $r3, 1384($r12)
	bge $r10, Lb6
	ornot $r7, $r3, $r3
Lb6:
	ldq $r9, 1824($r12)
	mulq $r12, $r9, $r8
	ornot $r31, 0x64, $r6
	sll $r1, 16, $r4
	subq $r4, 0x0a, $r9
	srl $r15, 28, $r0
	subq $r8, $r0, $r7
	mulq $r12, 0x02, $r7
	lda $r15, 63
	sll $r6, $r15, $r6
	lda $r13, 3	# loop count
Lloop7:
	addq $r10, $r6, $r5
	subq $r13, 0x1, $r13
	bgt $r13, Lloop7
	cmpule $r0, 0x02, $r8
	beq $r5, Lb8
	subq $r11, $r17, $r2
	addq $r2, $r8, $r7
	bic $r31, 0xaa, $r1
Lb8:
	mulq $r5, $r7, $r4
	ldq $r7, 1040($r12)
	ldq $r8, 1352($r11)
	ldq $r10, 992($r11)
	blbs $r5, Lb9
	ornot $r14, $r17, $r9
Lb9:
	mulq $r3, $r10, $r4
	bne $r6, Lb10
	subq $r3, $r4, $r1
	bis $r31, 0x0f, $r3
Lb10:
	blt $r4, Lb11
	bis $r7, $r8, $r9
	addq $r16, $r8, $r3
Lb11:
	ldq $r6, 1536($r11)
	lda $r15, 32
	sll $r6, $r15, $r0
	lda $r13, 3	# loop count
Lloop12:
	and $r16, 0x41, $r4
	subq $r13, 0x1, $r13
	bgt $r13, Lloop12
	ldq $r4, 1376($r11)
	mulq $r4, $r5, $r8
	addq $r15, 0x60, $r0
	mulq $r0, 0x10, $r9
	cmplt $r9, $r12, $r5
	xor $r2, $r3, $r1
	mulq $r9, $r16, $r9
	bge $r17, Lb13
	addq $r3, $r7, $r6
Lb13:
	subq $r17, 0x00, $r4
	ble $r10, Lb14
	cmpeq $r5, 0x27, $r2
Lb14:
	stq $r10, 1608($r12)
	bsr $r16, Lbsr15
	subq $r11, $r10, $r8
Lbsr15:
	ldq $r7, 656($r11)
	mulq $r16, $r3, $r8
	beq $r8, Lb16
	ornot $r2, $r1, $r4
	cmple $r9, 0xe5, $r10
Lb16:
	mulq $r4, 0x01, $r0
	ldq $r1, 376($r12)
	cmpult $r10, 0x80, $r1
	cmpult $r6, $r7, $r1
	subq $r6, 0x10, $r1
	xor $r31, $r0, $r10
	subq $r15, $r1, $r5
	addq $r12, $r31, $r10
	stq $r31, 600($r12)
	ldq $r10, 1640($r11)
	and $r8, $r8, $r6
	subq $r0, $r6, $r2
	xor $r4, 0x81, $r0
	addq $r3, $r17, $r2
	blbc $r3, Lb17
	xor $r6, $r16, $r3
	addq $r3, $r8, $r8
	bis $r15, $r14, $r2
Lb17:
	stq $r7, 1032($r11)
	stq $r2, 936($r11)
	stq $r6, 1088($r11)
	sra $r8, 43, $r4
	stq $r4, 752($r12)
	call_pal 0x555	# halt
