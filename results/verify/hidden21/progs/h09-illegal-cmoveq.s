# h09-illegal-cmoveq: INTL fn 0x24 (CMOVEQ) is listed in sys_defs but unimplemented -> illegal, no commit
	.set noat
	.set noreorder
	.set nomacro

	lda $r1, 5
	eqv $r1, 0, $r2
	cmoveq $r1, $r2, $r3
	call_pal 0x555
