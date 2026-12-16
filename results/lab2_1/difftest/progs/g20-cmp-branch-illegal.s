	.set noat
	.set noreorder
	.set nomacro
	lda $r0, 31585
	lda $r1, 247
	lda $r2, 189
	lda $r3, 2379
	lda $r4, 16561
	lda $r5, 66
	lda $r6, 6310
	lda $r7, 24941
	lda $r8, 2928
	lda $r9, 16464
	lda $r10, -10963
	lda $r14, 17
	lda $r15, 22477
	lda $r16, 13098
	lda $r17, 30910
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	lda $r0, 0
	lda $r1, 1
	lda $r2, -1	# all ones (-1)
	lda $r3, 1
	sll $r3, 63, $r3	# min signed
	srl $r2, 1, $r4	# max signed
	lda $r5, 0x7fff
	addq $r5, 0x1, $r5	# 0x8000
	lda $r6, 0x5555
	cmplt $r0, $r0, $r7
	addq $r8, $r7, $r8
	cmplt $r0, $r1, $r7
	addq $r8, $r7, $r8
	cmple $r0, $r2, $r7
	addq $r8, $r7, $r8
	cmpult $r0, $r3, $r7
	addq $r8, $r7, $r8
	cmpeq $r0, $r4, $r7
	addq $r8, $r7, $r8
	cmpeq $r0, $r5, $r7
	addq $r8, $r7, $r8
	cmpule $r0, $r6, $r7
	addq $r8, $r7, $r8
	cmplt $r1, $r0, $r7
	addq $r8, $r7, $r8
	cmplt $r1, $r1, $r7
	addq $r8, $r7, $r8
	cmple $r1, $r2, $r7
	addq $r8, $r7, $r8
	cmpeq $r1, $r3, $r7
	addq $r8, $r7, $r8
	cmplt $r1, $r4, $r7
	addq $r8, $r7, $r8
	cmple $r1, $r5, $r7
	addq $r8, $r7, $r8
	cmpule $r1, $r6, $r7
	addq $r8, $r7, $r8
	cmpeq $r2, $r0, $r7
	addq $r8, $r7, $r8
	cmpult $r2, $r1, $r7
	addq $r8, $r7, $r8
	cmpult $r2, $r2, $r7
	addq $r8, $r7, $r8
	cmpule $r2, $r3, $r7
	addq $r8, $r7, $r8
	cmple $r2, $r4, $r7
	addq $r8, $r7, $r8
	cmpule $r2, $r5, $r7
	addq $r8, $r7, $r8
	cmpule $r2, $r6, $r7
	addq $r8, $r7, $r8
	cmpule $r3, $r0, $r7
	addq $r8, $r7, $r8
	cmpeq $r3, $r1, $r7
	addq $r8, $r7, $r8
	cmplt $r3, $r2, $r7
	addq $r8, $r7, $r8
	cmpeq $r3, $r3, $r7
	addq $r8, $r7, $r8
	cmpule $r3, $r4, $r7
	addq $r8, $r7, $r8
	cmpeq $r3, $r5, $r7
	addq $r8, $r7, $r8
	cmpeq $r3, $r6, $r7
	addq $r8, $r7, $r8
	cmpeq $r4, $r0, $r7
	addq $r8, $r7, $r8
	cmpeq $r4, $r1, $r7
	addq $r8, $r7, $r8
	cmpult $r4, $r2, $r7
	addq $r8, $r7, $r8
	cmplt $r4, $r3, $r7
	addq $r8, $r7, $r8
	cmple $r4, $r4, $r7
	addq $r8, $r7, $r8
	cmplt $r4, $r5, $r7
	addq $r8, $r7, $r8
	cmple $r4, $r6, $r7
	addq $r8, $r7, $r8
	cmpule $r5, $r0, $r7
	addq $r8, $r7, $r8
	cmpule $r5, $r1, $r7
	addq $r8, $r7, $r8
	cmplt $r5, $r2, $r7
	addq $r8, $r7, $r8
	cmpule $r5, $r3, $r7
	addq $r8, $r7, $r8
	cmple $r5, $r4, $r7
	addq $r8, $r7, $r8
	cmpult $r5, $r5, $r7
	addq $r8, $r7, $r8
	cmple $r5, $r6, $r7
	addq $r8, $r7, $r8
	cmpule $r6, $r0, $r7
	addq $r8, $r7, $r8
	cmplt $r6, $r1, $r7
	addq $r8, $r7, $r8
	cmpult $r6, $r2, $r7
	addq $r8, $r7, $r8
	cmpule $r6, $r3, $r7
	addq $r8, $r7, $r8
	cmpult $r6, $r4, $r7
	addq $r8, $r7, $r8
	cmpeq $r6, $r5, $r7
	addq $r8, $r7, $r8
	cmplt $r6, $r6, $r7
	addq $r8, $r7, $r8
	cmpeq $r0, 0x00, $r9
	addq $r10, $r9, $r10
	cmpeq $r0, 0x01, $r9
	addq $r10, $r9, $r10
	cmpeq $r0, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpeq $r0, 0x80, $r9
	addq $r10, $r9, $r10
	cmpeq $r0, 0xff, $r9
	addq $r10, $r9, $r10
	cmplt $r0, 0x00, $r9
	addq $r10, $r9, $r10
	cmplt $r0, 0x01, $r9
	addq $r10, $r9, $r10
	cmplt $r0, 0x7f, $r9
	addq $r10, $r9, $r10
	cmplt $r0, 0x80, $r9
	addq $r10, $r9, $r10
	cmplt $r0, 0xff, $r9
	addq $r10, $r9, $r10
	cmple $r0, 0x00, $r9
	addq $r10, $r9, $r10
	cmple $r0, 0x01, $r9
	addq $r10, $r9, $r10
	cmple $r0, 0x7f, $r9
	addq $r10, $r9, $r10
	cmple $r0, 0x80, $r9
	addq $r10, $r9, $r10
	cmple $r0, 0xff, $r9
	addq $r10, $r9, $r10
	cmpult $r0, 0x00, $r9
	addq $r10, $r9, $r10
	cmpult $r0, 0x01, $r9
	addq $r10, $r9, $r10
	cmpult $r0, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpult $r0, 0x80, $r9
	addq $r10, $r9, $r10
	cmpult $r0, 0xff, $r9
	addq $r10, $r9, $r10
	cmpule $r0, 0x00, $r9
	addq $r10, $r9, $r10
	cmpule $r0, 0x01, $r9
	addq $r10, $r9, $r10
	cmpule $r0, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpule $r0, 0x80, $r9
	addq $r10, $r9, $r10
	cmpule $r0, 0xff, $r9
	addq $r10, $r9, $r10
	cmpeq $r1, 0x00, $r9
	addq $r10, $r9, $r10
	cmpeq $r1, 0x01, $r9
	addq $r10, $r9, $r10
	cmpeq $r1, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpeq $r1, 0x80, $r9
	addq $r10, $r9, $r10
	cmpeq $r1, 0xff, $r9
	addq $r10, $r9, $r10
	cmplt $r1, 0x00, $r9
	addq $r10, $r9, $r10
	cmplt $r1, 0x01, $r9
	addq $r10, $r9, $r10
	cmplt $r1, 0x7f, $r9
	addq $r10, $r9, $r10
	cmplt $r1, 0x80, $r9
	addq $r10, $r9, $r10
	cmplt $r1, 0xff, $r9
	addq $r10, $r9, $r10
	cmple $r1, 0x00, $r9
	addq $r10, $r9, $r10
	cmple $r1, 0x01, $r9
	addq $r10, $r9, $r10
	cmple $r1, 0x7f, $r9
	addq $r10, $r9, $r10
	cmple $r1, 0x80, $r9
	addq $r10, $r9, $r10
	cmple $r1, 0xff, $r9
	addq $r10, $r9, $r10
	cmpult $r1, 0x00, $r9
	addq $r10, $r9, $r10
	cmpult $r1, 0x01, $r9
	addq $r10, $r9, $r10
	cmpult $r1, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpult $r1, 0x80, $r9
	addq $r10, $r9, $r10
	cmpult $r1, 0xff, $r9
	addq $r10, $r9, $r10
	cmpule $r1, 0x00, $r9
	addq $r10, $r9, $r10
	cmpule $r1, 0x01, $r9
	addq $r10, $r9, $r10
	cmpule $r1, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpule $r1, 0x80, $r9
	addq $r10, $r9, $r10
	cmpule $r1, 0xff, $r9
	addq $r10, $r9, $r10
	cmpeq $r2, 0x00, $r9
	addq $r10, $r9, $r10
	cmpeq $r2, 0x01, $r9
	addq $r10, $r9, $r10
	cmpeq $r2, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpeq $r2, 0x80, $r9
	addq $r10, $r9, $r10
	cmpeq $r2, 0xff, $r9
	addq $r10, $r9, $r10
	cmplt $r2, 0x00, $r9
	addq $r10, $r9, $r10
	cmplt $r2, 0x01, $r9
	addq $r10, $r9, $r10
	cmplt $r2, 0x7f, $r9
	addq $r10, $r9, $r10
	cmplt $r2, 0x80, $r9
	addq $r10, $r9, $r10
	cmplt $r2, 0xff, $r9
	addq $r10, $r9, $r10
	cmple $r2, 0x00, $r9
	addq $r10, $r9, $r10
	cmple $r2, 0x01, $r9
	addq $r10, $r9, $r10
	cmple $r2, 0x7f, $r9
	addq $r10, $r9, $r10
	cmple $r2, 0x80, $r9
	addq $r10, $r9, $r10
	cmple $r2, 0xff, $r9
	addq $r10, $r9, $r10
	cmpult $r2, 0x00, $r9
	addq $r10, $r9, $r10
	cmpult $r2, 0x01, $r9
	addq $r10, $r9, $r10
	cmpult $r2, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpult $r2, 0x80, $r9
	addq $r10, $r9, $r10
	cmpult $r2, 0xff, $r9
	addq $r10, $r9, $r10
	cmpule $r2, 0x00, $r9
	addq $r10, $r9, $r10
	cmpule $r2, 0x01, $r9
	addq $r10, $r9, $r10
	cmpule $r2, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpule $r2, 0x80, $r9
	addq $r10, $r9, $r10
	cmpule $r2, 0xff, $r9
	addq $r10, $r9, $r10
	cmpeq $r3, 0x00, $r9
	addq $r10, $r9, $r10
	cmpeq $r3, 0x01, $r9
	addq $r10, $r9, $r10
	cmpeq $r3, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpeq $r3, 0x80, $r9
	addq $r10, $r9, $r10
	cmpeq $r3, 0xff, $r9
	addq $r10, $r9, $r10
	cmplt $r3, 0x00, $r9
	addq $r10, $r9, $r10
	cmplt $r3, 0x01, $r9
	addq $r10, $r9, $r10
	cmplt $r3, 0x7f, $r9
	addq $r10, $r9, $r10
	cmplt $r3, 0x80, $r9
	addq $r10, $r9, $r10
	cmplt $r3, 0xff, $r9
	addq $r10, $r9, $r10
	cmple $r3, 0x00, $r9
	addq $r10, $r9, $r10
	cmple $r3, 0x01, $r9
	addq $r10, $r9, $r10
	cmple $r3, 0x7f, $r9
	addq $r10, $r9, $r10
	cmple $r3, 0x80, $r9
	addq $r10, $r9, $r10
	cmple $r3, 0xff, $r9
	addq $r10, $r9, $r10
	cmpult $r3, 0x00, $r9
	addq $r10, $r9, $r10
	cmpult $r3, 0x01, $r9
	addq $r10, $r9, $r10
	cmpult $r3, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpult $r3, 0x80, $r9
	addq $r10, $r9, $r10
	cmpult $r3, 0xff, $r9
	addq $r10, $r9, $r10
	cmpule $r3, 0x00, $r9
	addq $r10, $r9, $r10
	cmpule $r3, 0x01, $r9
	addq $r10, $r9, $r10
	cmpule $r3, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpule $r3, 0x80, $r9
	addq $r10, $r9, $r10
	cmpule $r3, 0xff, $r9
	addq $r10, $r9, $r10
	cmpeq $r4, 0x00, $r9
	addq $r10, $r9, $r10
	cmpeq $r4, 0x01, $r9
	addq $r10, $r9, $r10
	cmpeq $r4, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpeq $r4, 0x80, $r9
	addq $r10, $r9, $r10
	cmpeq $r4, 0xff, $r9
	addq $r10, $r9, $r10
	cmplt $r4, 0x00, $r9
	addq $r10, $r9, $r10
	cmplt $r4, 0x01, $r9
	addq $r10, $r9, $r10
	cmplt $r4, 0x7f, $r9
	addq $r10, $r9, $r10
	cmplt $r4, 0x80, $r9
	addq $r10, $r9, $r10
	cmplt $r4, 0xff, $r9
	addq $r10, $r9, $r10
	cmple $r4, 0x00, $r9
	addq $r10, $r9, $r10
	cmple $r4, 0x01, $r9
	addq $r10, $r9, $r10
	cmple $r4, 0x7f, $r9
	addq $r10, $r9, $r10
	cmple $r4, 0x80, $r9
	addq $r10, $r9, $r10
	cmple $r4, 0xff, $r9
	addq $r10, $r9, $r10
	cmpult $r4, 0x00, $r9
	addq $r10, $r9, $r10
	cmpult $r4, 0x01, $r9
	addq $r10, $r9, $r10
	cmpult $r4, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpult $r4, 0x80, $r9
	addq $r10, $r9, $r10
	cmpult $r4, 0xff, $r9
	addq $r10, $r9, $r10
	cmpule $r4, 0x00, $r9
	addq $r10, $r9, $r10
	cmpule $r4, 0x01, $r9
	addq $r10, $r9, $r10
	cmpule $r4, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpule $r4, 0x80, $r9
	addq $r10, $r9, $r10
	cmpule $r4, 0xff, $r9
	addq $r10, $r9, $r10
	cmpeq $r5, 0x00, $r9
	addq $r10, $r9, $r10
	cmpeq $r5, 0x01, $r9
	addq $r10, $r9, $r10
	cmpeq $r5, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpeq $r5, 0x80, $r9
	addq $r10, $r9, $r10
	cmpeq $r5, 0xff, $r9
	addq $r10, $r9, $r10
	cmplt $r5, 0x00, $r9
	addq $r10, $r9, $r10
	cmplt $r5, 0x01, $r9
	addq $r10, $r9, $r10
	cmplt $r5, 0x7f, $r9
	addq $r10, $r9, $r10
	cmplt $r5, 0x80, $r9
	addq $r10, $r9, $r10
	cmplt $r5, 0xff, $r9
	addq $r10, $r9, $r10
	cmple $r5, 0x00, $r9
	addq $r10, $r9, $r10
	cmple $r5, 0x01, $r9
	addq $r10, $r9, $r10
	cmple $r5, 0x7f, $r9
	addq $r10, $r9, $r10
	cmple $r5, 0x80, $r9
	addq $r10, $r9, $r10
	cmple $r5, 0xff, $r9
	addq $r10, $r9, $r10
	cmpult $r5, 0x00, $r9
	addq $r10, $r9, $r10
	cmpult $r5, 0x01, $r9
	addq $r10, $r9, $r10
	cmpult $r5, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpult $r5, 0x80, $r9
	addq $r10, $r9, $r10
	cmpult $r5, 0xff, $r9
	addq $r10, $r9, $r10
	cmpule $r5, 0x00, $r9
	addq $r10, $r9, $r10
	cmpule $r5, 0x01, $r9
	addq $r10, $r9, $r10
	cmpule $r5, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpule $r5, 0x80, $r9
	addq $r10, $r9, $r10
	cmpule $r5, 0xff, $r9
	addq $r10, $r9, $r10
	cmpeq $r6, 0x00, $r9
	addq $r10, $r9, $r10
	cmpeq $r6, 0x01, $r9
	addq $r10, $r9, $r10
	cmpeq $r6, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpeq $r6, 0x80, $r9
	addq $r10, $r9, $r10
	cmpeq $r6, 0xff, $r9
	addq $r10, $r9, $r10
	cmplt $r6, 0x00, $r9
	addq $r10, $r9, $r10
	cmplt $r6, 0x01, $r9
	addq $r10, $r9, $r10
	cmplt $r6, 0x7f, $r9
	addq $r10, $r9, $r10
	cmplt $r6, 0x80, $r9
	addq $r10, $r9, $r10
	cmplt $r6, 0xff, $r9
	addq $r10, $r9, $r10
	cmple $r6, 0x00, $r9
	addq $r10, $r9, $r10
	cmple $r6, 0x01, $r9
	addq $r10, $r9, $r10
	cmple $r6, 0x7f, $r9
	addq $r10, $r9, $r10
	cmple $r6, 0x80, $r9
	addq $r10, $r9, $r10
	cmple $r6, 0xff, $r9
	addq $r10, $r9, $r10
	cmpult $r6, 0x00, $r9
	addq $r10, $r9, $r10
	cmpult $r6, 0x01, $r9
	addq $r10, $r9, $r10
	cmpult $r6, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpult $r6, 0x80, $r9
	addq $r10, $r9, $r10
	cmpult $r6, 0xff, $r9
	addq $r10, $r9, $r10
	cmpule $r6, 0x00, $r9
	addq $r10, $r9, $r10
	cmpule $r6, 0x01, $r9
	addq $r10, $r9, $r10
	cmpule $r6, 0x7f, $r9
	addq $r10, $r9, $r10
	cmpule $r6, 0x80, $r9
	addq $r10, $r9, $r10
	cmpule $r6, 0xff, $r9
	addq $r10, $r9, $r10
	beq $r0, Lc1
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc1:
	beq $r1, Lc2
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc2:
	beq $r2, Lc3
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc3:
	beq $r3, Lc4
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc4:
	beq $r4, Lc5
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc5:
	bne $r0, Lc6
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc6:
	bne $r1, Lc7
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc7:
	bne $r2, Lc8
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc8:
	bne $r3, Lc9
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc9:
	bne $r4, Lc10
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc10:
	blt $r0, Lc11
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc11:
	blt $r1, Lc12
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc12:
	blt $r2, Lc13
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc13:
	blt $r3, Lc14
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc14:
	blt $r4, Lc15
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc15:
	ble $r0, Lc16
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc16:
	ble $r1, Lc17
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc17:
	ble $r2, Lc18
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc18:
	ble $r3, Lc19
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc19:
	ble $r4, Lc20
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc20:
	bgt $r0, Lc21
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc21:
	bgt $r1, Lc22
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc22:
	bgt $r2, Lc23
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc23:
	bgt $r3, Lc24
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc24:
	bgt $r4, Lc25
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc25:
	bge $r0, Lc26
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc26:
	bge $r1, Lc27
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc27:
	bge $r2, Lc28
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc28:
	bge $r3, Lc29
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc29:
	bge $r4, Lc30
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc30:
	blbc $r0, Lc31
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc31:
	blbc $r1, Lc32
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc32:
	blbc $r2, Lc33
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc33:
	blbc $r3, Lc34
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc34:
	blbc $r4, Lc35
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc35:
	blbs $r0, Lc36
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc36:
	blbs $r1, Lc37
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc37:
	blbs $r2, Lc38
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc38:
	blbs $r3, Lc39
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc39:
	blbs $r4, Lc40
	addq $r16, 0x1, $r16
	xor $r17, $r16, $r17
Lc40:
	br Lubr41
	addq $r16, 0x2, $r16
Lubr41:
	bsr $r17, Lbsr42
	addq $r17, 0x1, $r17
Lbsr42:
	addq $r0, 0x1, $r31
	lda $r31, 0x55
	mulq $r1, 0x7, $r31
	addq $r31, $r1, $r10
	stq $r31, 0x30($r11)
	ldq $r16, 0x30($r11)
	call_pal 0xDECAF	# illegal instruction
