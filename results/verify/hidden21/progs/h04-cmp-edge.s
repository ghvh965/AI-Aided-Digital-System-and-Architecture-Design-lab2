# h04-cmp-edge: comparison boundary values and literals 0x7f/0x80/0xff (zero-extended 8-bit)
	.set noat
	.set noreorder
	.set nomacro

	lda $r1, 0			# 0
	lda $r2, 1			# 1
	lda $r3, -1			# 0xffffffffffffffff (-1)
	lda $r4, 1
	sll $r4, 63, $r4		# 0x8000000000000000 (min signed)
	lda $r5, -1
	srl $r5, 1, $r5			# 0x7fffffffffffffff (max signed)
	lda $r6, 0x7f			# 127
	lda $r7, 0x80			# 128
	lda $r8, 0xff			# 255

	# CMPEQ
	cmpeq $r4, $r5, $r10		# 0
	cmpeq $r3, $r3, $r10		# 1
	cmpeq $r6, 0x7f, $r10		# 1
	cmpeq $r7, 0x80, $r10		# 1 (literal zero-extended)
	cmpeq $r8, 0xff, $r10		# 1
	cmpeq $r3, 0xff, $r10		# 0 (0xffff..ff != 0xff)

	# CMPULT (unsigned)
	cmpult $r4, $r5, $r10		# 0 (0x8000.. > 0x7fff..)
	cmpult $r5, $r4, $r10		# 1
	cmpult $r1, $r2, $r10		# 1
	cmpult $r2, $r1, $r10		# 0
	cmpult $r3, 0xff, $r10		# 0
	cmpult $r3, 0x80, $r10		# 0
	cmpult $r6, 0x80, $r10		# 1 (127 < 128)

	# CMPULE (unsigned)
	cmpule $r4, $r4, $r10		# 1
	cmpule $r5, $r4, $r10		# 1
	cmpule $r4, $r5, $r10		# 0
	cmpule $r7, 0x80, $r10		# 1
	cmpule $r6, 0x80, $r10		# 1
	cmpule $r3, 0xff, $r10		# 0

	# CMPLT (signed)
	cmplt $r4, $r5, $r10		# 1 (min signed < max signed)
	cmplt $r5, $r4, $r10		# 0
	cmplt $r3, $r1, $r10		# 1 (-1 < 0)
	cmplt $r1, $r3, $r10		# 0
	cmplt $r3, 0x80, $r10		# 1 (-1 < 128, literal zext)
	cmplt $r1, 0x80, $r10		# 1 (0 < 128)
	cmplt $r7, 0x7f, $r10		# 0 (128 < 127 false)
	cmplt $r6, 0x80, $r10		# 1 (127 < 128)

	# CMPLE (signed)
	cmple $r4, $r5, $r10		# 1
	cmple $r5, $r4, $r10		# 0
	cmple $r4, $r4, $r10		# 1
	cmple $r1, $r2, $r10		# 1
	cmple $r2, $r1, $r10		# 0
	cmple $r3, 0x80, $r10		# 1 (-1 <= 128)
	cmple $r3, 0xff, $r10		# 1
	cmple $r7, 0x80, $r10		# 1
	cmple $r7, 0x7f, $r10		# 0

	call_pal 0x555
