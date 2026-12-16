	.set noat
	.set noreorder
	.set nomacro
	lda $r0, -1203
	lda $r1, -3542
	lda $r2, 48
	lda $r3, -10768
	lda $r4, 1551
	lda $r5, 69
	lda $r6, -10009
	lda $r7, -31496
	lda $r8, -3441
	lda $r9, 27983
	lda $r10, 15789
	lda $r14, 25724
	lda $r15, -24439
	lda $r16, -26427
	lda $r17, 11030
	lda $r11, 0x1000	# data base A
	lda $r12, 0x1100	# data base B
	lda $r13, 3	# loop counter init
	lda $r0, 0
	lda $r1, 1
	lda $r2, -1
	lda $r3, 1
	sll $r3, 63, $r3
	srl $r2, 1, $r4
	lda $r5, 0x5555
	sll $r5, 16, $r5
	lda $r6, 0x7fff
	sll $r6, 48, $r6
	sll $r0, 0, $r7
	sll $r0, 1, $r8
	sll $r0, 31, $r9
	sll $r0, 32, $r10
	sll $r0, 33, $r16
	sll $r0, 63, $r17
	srl $r0, 0, $r7
	srl $r0, 1, $r8
	srl $r0, 31, $r9
	srl $r0, 32, $r10
	srl $r0, 33, $r16
	srl $r0, 63, $r17
	sra $r0, 0, $r7
	sra $r0, 1, $r8
	sra $r0, 31, $r9
	sra $r0, 32, $r10
	sra $r0, 33, $r16
	sra $r0, 63, $r17
	sll $r1, 0, $r7
	sll $r1, 1, $r8
	sll $r1, 31, $r9
	sll $r1, 32, $r10
	sll $r1, 33, $r16
	sll $r1, 63, $r17
	srl $r1, 0, $r7
	srl $r1, 1, $r8
	srl $r1, 31, $r9
	srl $r1, 32, $r10
	srl $r1, 33, $r16
	srl $r1, 63, $r17
	sra $r1, 0, $r7
	sra $r1, 1, $r8
	sra $r1, 31, $r9
	sra $r1, 32, $r10
	sra $r1, 33, $r16
	sra $r1, 63, $r17
	sll $r2, 0, $r7
	sll $r2, 1, $r8
	sll $r2, 31, $r9
	sll $r2, 32, $r10
	sll $r2, 33, $r16
	sll $r2, 63, $r17
	srl $r2, 0, $r7
	srl $r2, 1, $r8
	srl $r2, 31, $r9
	srl $r2, 32, $r10
	srl $r2, 33, $r16
	srl $r2, 63, $r17
	sra $r2, 0, $r7
	sra $r2, 1, $r8
	sra $r2, 31, $r9
	sra $r2, 32, $r10
	sra $r2, 33, $r16
	sra $r2, 63, $r17
	sll $r3, 0, $r7
	sll $r3, 1, $r8
	sll $r3, 31, $r9
	sll $r3, 32, $r10
	sll $r3, 33, $r16
	sll $r3, 63, $r17
	srl $r3, 0, $r7
	srl $r3, 1, $r8
	srl $r3, 31, $r9
	srl $r3, 32, $r10
	srl $r3, 33, $r16
	srl $r3, 63, $r17
	sra $r3, 0, $r7
	sra $r3, 1, $r8
	sra $r3, 31, $r9
	sra $r3, 32, $r10
	sra $r3, 33, $r16
	sra $r3, 63, $r17
	sll $r4, 0, $r7
	sll $r4, 1, $r8
	sll $r4, 31, $r9
	sll $r4, 32, $r10
	sll $r4, 33, $r16
	sll $r4, 63, $r17
	srl $r4, 0, $r7
	srl $r4, 1, $r8
	srl $r4, 31, $r9
	srl $r4, 32, $r10
	srl $r4, 33, $r16
	srl $r4, 63, $r17
	sra $r4, 0, $r7
	sra $r4, 1, $r8
	sra $r4, 31, $r9
	sra $r4, 32, $r10
	sra $r4, 33, $r16
	sra $r4, 63, $r17
	sll $r5, 0, $r7
	sll $r5, 1, $r8
	sll $r5, 31, $r9
	sll $r5, 32, $r10
	sll $r5, 33, $r16
	sll $r5, 63, $r17
	srl $r5, 0, $r7
	srl $r5, 1, $r8
	srl $r5, 31, $r9
	srl $r5, 32, $r10
	srl $r5, 33, $r16
	srl $r5, 63, $r17
	sra $r5, 0, $r7
	sra $r5, 1, $r8
	sra $r5, 31, $r9
	sra $r5, 32, $r10
	sra $r5, 33, $r16
	sra $r5, 63, $r17
	sll $r6, 0, $r7
	sll $r6, 1, $r8
	sll $r6, 31, $r9
	sll $r6, 32, $r10
	sll $r6, 33, $r16
	sll $r6, 63, $r17
	srl $r6, 0, $r7
	srl $r6, 1, $r8
	srl $r6, 31, $r9
	srl $r6, 32, $r10
	srl $r6, 33, $r16
	srl $r6, 63, $r17
	sra $r6, 0, $r7
	sra $r6, 1, $r8
	sra $r6, 31, $r9
	sra $r6, 32, $r10
	sra $r6, 33, $r16
	sra $r6, 63, $r17
	lda $r15, 0
	sll $r2, $r15, $r7
	lda $r15, 1
	sll $r2, $r15, $r8
	lda $r15, 31
	sll $r2, $r15, $r9
	lda $r15, 32
	sll $r2, $r15, $r10
	lda $r15, 33
	sll $r2, $r15, $r16
	lda $r15, 63
	sll $r2, $r15, $r17
	lda $r15, 64
	sll $r2, $r15, $r7
	lda $r15, 65
	sll $r2, $r15, $r8
	lda $r15, 127
	sll $r2, $r15, $r9
	lda $r15, 255
	sll $r2, $r15, $r10
	lda $r15, 0
	srl $r2, $r15, $r16
	lda $r15, 1
	srl $r2, $r15, $r17
	lda $r15, 31
	srl $r2, $r15, $r7
	lda $r15, 32
	srl $r2, $r15, $r8
	lda $r15, 33
	srl $r2, $r15, $r9
	lda $r15, 63
	srl $r2, $r15, $r10
	lda $r15, 64
	srl $r2, $r15, $r16
	lda $r15, 65
	srl $r2, $r15, $r17
	lda $r15, 127
	srl $r2, $r15, $r7
	lda $r15, 255
	srl $r2, $r15, $r8
	lda $r15, 0
	sra $r2, $r15, $r9
	lda $r15, 1
	sra $r2, $r15, $r10
	lda $r15, 31
	sra $r2, $r15, $r16
	lda $r15, 32
	sra $r2, $r15, $r17
	lda $r15, 33
	sra $r2, $r15, $r7
	lda $r15, 63
	sra $r2, $r15, $r8
	lda $r15, 64
	sra $r2, $r15, $r9
	lda $r15, 65
	sra $r2, $r15, $r10
	lda $r15, 127
	sra $r2, $r15, $r16
	lda $r15, 255
	sra $r2, $r15, $r17
	lda $r15, 0
	sll $r3, $r15, $r7
	lda $r15, 1
	sll $r3, $r15, $r8
	lda $r15, 31
	sll $r3, $r15, $r9
	lda $r15, 32
	sll $r3, $r15, $r10
	lda $r15, 33
	sll $r3, $r15, $r16
	lda $r15, 63
	sll $r3, $r15, $r17
	lda $r15, 64
	sll $r3, $r15, $r7
	lda $r15, 65
	sll $r3, $r15, $r8
	lda $r15, 127
	sll $r3, $r15, $r9
	lda $r15, 255
	sll $r3, $r15, $r10
	lda $r15, 0
	srl $r3, $r15, $r16
	lda $r15, 1
	srl $r3, $r15, $r17
	lda $r15, 31
	srl $r3, $r15, $r7
	lda $r15, 32
	srl $r3, $r15, $r8
	lda $r15, 33
	srl $r3, $r15, $r9
	lda $r15, 63
	srl $r3, $r15, $r10
	lda $r15, 64
	srl $r3, $r15, $r16
	lda $r15, 65
	srl $r3, $r15, $r17
	lda $r15, 127
	srl $r3, $r15, $r7
	lda $r15, 255
	srl $r3, $r15, $r8
	lda $r15, 0
	sra $r3, $r15, $r9
	lda $r15, 1
	sra $r3, $r15, $r10
	lda $r15, 31
	sra $r3, $r15, $r16
	lda $r15, 32
	sra $r3, $r15, $r17
	lda $r15, 33
	sra $r3, $r15, $r7
	lda $r15, 63
	sra $r3, $r15, $r8
	lda $r15, 64
	sra $r3, $r15, $r9
	lda $r15, 65
	sra $r3, $r15, $r10
	lda $r15, 127
	sra $r3, $r15, $r16
	lda $r15, 255
	sra $r3, $r15, $r17
	lda $r15, 0
	sll $r4, $r15, $r7
	lda $r15, 1
	sll $r4, $r15, $r8
	lda $r15, 31
	sll $r4, $r15, $r9
	lda $r15, 32
	sll $r4, $r15, $r10
	lda $r15, 33
	sll $r4, $r15, $r16
	lda $r15, 63
	sll $r4, $r15, $r17
	lda $r15, 64
	sll $r4, $r15, $r7
	lda $r15, 65
	sll $r4, $r15, $r8
	lda $r15, 127
	sll $r4, $r15, $r9
	lda $r15, 255
	sll $r4, $r15, $r10
	lda $r15, 0
	srl $r4, $r15, $r16
	lda $r15, 1
	srl $r4, $r15, $r17
	lda $r15, 31
	srl $r4, $r15, $r7
	lda $r15, 32
	srl $r4, $r15, $r8
	lda $r15, 33
	srl $r4, $r15, $r9
	lda $r15, 63
	srl $r4, $r15, $r10
	lda $r15, 64
	srl $r4, $r15, $r16
	lda $r15, 65
	srl $r4, $r15, $r17
	lda $r15, 127
	srl $r4, $r15, $r7
	lda $r15, 255
	srl $r4, $r15, $r8
	lda $r15, 0
	sra $r4, $r15, $r9
	lda $r15, 1
	sra $r4, $r15, $r10
	lda $r15, 31
	sra $r4, $r15, $r16
	lda $r15, 32
	sra $r4, $r15, $r17
	lda $r15, 33
	sra $r4, $r15, $r7
	lda $r15, 63
	sra $r4, $r15, $r8
	lda $r15, 64
	sra $r4, $r15, $r9
	lda $r15, 65
	sra $r4, $r15, $r10
	lda $r15, 127
	sra $r4, $r15, $r16
	lda $r15, 255
	sra $r4, $r15, $r17
	lda $r15, 0
	sll $r5, $r15, $r7
	lda $r15, 1
	sll $r5, $r15, $r8
	lda $r15, 31
	sll $r5, $r15, $r9
	lda $r15, 32
	sll $r5, $r15, $r10
	lda $r15, 33
	sll $r5, $r15, $r16
	lda $r15, 63
	sll $r5, $r15, $r17
	lda $r15, 64
	sll $r5, $r15, $r7
	lda $r15, 65
	sll $r5, $r15, $r8
	lda $r15, 127
	sll $r5, $r15, $r9
	lda $r15, 255
	sll $r5, $r15, $r10
	lda $r15, 0
	srl $r5, $r15, $r16
	lda $r15, 1
	srl $r5, $r15, $r17
	lda $r15, 31
	srl $r5, $r15, $r7
	lda $r15, 32
	srl $r5, $r15, $r8
	lda $r15, 33
	srl $r5, $r15, $r9
	lda $r15, 63
	srl $r5, $r15, $r10
	lda $r15, 64
	srl $r5, $r15, $r16
	lda $r15, 65
	srl $r5, $r15, $r17
	lda $r15, 127
	srl $r5, $r15, $r7
	lda $r15, 255
	srl $r5, $r15, $r8
	lda $r15, 0
	sra $r5, $r15, $r9
	lda $r15, 1
	sra $r5, $r15, $r10
	lda $r15, 31
	sra $r5, $r15, $r16
	lda $r15, 32
	sra $r5, $r15, $r17
	lda $r15, 33
	sra $r5, $r15, $r7
	lda $r15, 63
	sra $r5, $r15, $r8
	lda $r15, 64
	sra $r5, $r15, $r9
	lda $r15, 65
	sra $r5, $r15, $r10
	lda $r15, 127
	sra $r5, $r15, $r16
	lda $r15, 255
	sra $r5, $r15, $r17
	sll $r1, 63, $r7
	sra $r7, 63, $r8
	srl $r7, 63, $r9
	sll $r9, 1, $r10
	sra $r2, 1, $r16
	srl $r2, 63, $r17
	sll $r2, $r31, $r16
	srl $r3, $r31, $r17
	call_pal 0x555	# halt
