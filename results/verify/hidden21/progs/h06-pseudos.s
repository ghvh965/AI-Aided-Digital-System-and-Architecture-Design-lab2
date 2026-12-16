# h06-pseudos: pseudo-instructions, r31 behavior, branch on r31, beq/bne on negative, br/bsr links
	.set noat
	.set noreorder
	.set nomacro

	# pseudo-instructions: negq, not, eqv, ornot, mov, clr, or
	lda $r1, 5
	negq $r1, $r2			# -5
	not $r1, $r3			# ~5
	lda $r4, 0xff
	not $r4, $r5			# ~0xff
	eqv $r1, $r4, $r6		# ~(5 ^ 0xff)
	eqv $r1, 0x7f, $r7		# ~(5 ^ 0x7f) literal form
	ornot $r1, $r4, $r8		# 5 | ~0xff
	ornot $r1, 0x80, $r9		# 5 | ~0x80 literal form
	mov $r1, $r10			# 5
	clr $r11			# 0
	or $r1, $r4, $r12		# 0xff

	# writes to r31 discarded; reads of r31 yield 0
	addq $r1, 1, $r31
	lda $r31, 0x55
	mulq $r1, 7, $r31
	addq $r31, 0, $r13		# 0

	# all conditional branches on r31 (always 0)
	lda $r20, 0
	blbc $r31, Lb1			# taken (bit0==0)
	lda $r20, 1
Lb1:
	lda $r21, 0
	blbs $r31, Lb2			# not taken
	lda $r21, 1
Lb2:
	lda $r22, 0
	beq $r31, Lb3			# taken
	lda $r22, 1
Lb3:
	lda $r23, 0
	bne $r31, Lb4			# not taken
	lda $r23, 1
Lb4:
	lda $r24, 0
	blt $r31, Lb5			# not taken
	lda $r24, 1
Lb5:
	lda $r25, 0
	ble $r31, Lb6			# taken
	lda $r25, 1
Lb6:
	lda $r26, 0
	bge $r31, Lb7			# taken
	lda $r26, 1
Lb7:
	lda $r27, 0
	bgt $r31, Lb8			# not taken
	lda $r27, 1
Lb8:

	# beq/bne with negative (nonzero) register -1
	lda $r14, -1
	lda $r15, 0
	beq $r14, Lb9			# not taken
	lda $r15, 1			# executed -> r15=1
Lb9:
	lda $r16, 0
	bne $r14, Lb10			# taken
	lda $r16, 1			# skipped -> r16=0
Lb10:

	# br with Ra=31 (no link) vs br Ra!=31 (link write) and bsr link write
	lda $r17, 0
	br Lbr1				# Ra=31, no link
	lda $r17, 1			# skipped
Lbr1:
	lda $r18, 0
	br $r18, Lbr2			# writes r18 = PC+4
	lda $r18, 0xbad			# skipped
Lbr2:
	bsr $r19, Lbr3			# writes r19 = PC+4
	lda $r19, 0xbad			# skipped
Lbr3:

	# lda with base register and negative displacement; derived lda example
	lda $r28, 0x10
	lda $r29, -8($r28)		# 8

	call_pal 0x555
