# h08-illegal-ldah: LDAH (opcode 0x09) is listed in sys_defs but unimplemented -> illegal, no commit
	.set noat
	.set noreorder
	.set nomacro

	lda $r1, 5
	addq $r1, 1, $r2
	ldah $r3, 1($r2)
	call_pal 0x555
