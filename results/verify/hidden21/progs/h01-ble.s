# h01-ble: targeted BLE (opcode 0x3b) taken/not-taken and branch edge cases
# Not exercised by the 56 public test programs.
	.set noat
	.set noreorder
	.set nomacro

	# case 1: r1 = 0 -> BLE taken (marker r10 stays 0)
	lda $r1, 0
	lda $r10, 0
	ble $r1, L1
	lda $r10, 1
L1:

	# case 2: r1 = 1 (>0) -> BLE not taken (r11 = 1)
	lda $r1, 1
	lda $r11, 0
	ble $r1, L2
	lda $r11, 1
L2:

	# case 3: r1 = -1 (all ones) -> BLE taken (r12 stays 0)
	lda $r1, -1
	lda $r12, 0
	ble $r1, L3
	lda $r12, 1
L3:

	# case 4: r1 = 0x8000000000000000 (min signed) -> BLE taken (r13 stays 0)
	lda $r1, 1
	sll $r1, 63, $r1
	lda $r13, 0
	ble $r1, L4
	lda $r13, 1
L4:

	# case 5: r1 = 0x7fffffffffffffff (max signed) -> BLE not taken (r14 = 1)
	lda $r1, -1
	srl $r1, 1, $r1
	lda $r14, 0
	ble $r1, L5
	lda $r14, 1
L5:

	# case 6: r1 = 2 -> BLE not taken (r15 = 1)
	lda $r1, 2
	lda $r15, 0
	ble $r1, L6
	lda $r15, 1
L6:

	# case 7: backward BLE exit from a countdown loop (r16 accumulates 3)
	lda $r2, 3
	lda $r16, 0
Lloop:
	addq $r16, 1, $r16
	subq $r2, 1, $r2
	ble $r2, Lexit
	br $r31, Lloop
Lexit:

	# case 8: load-use into BLE (ldq 0 immediately before ble) -> taken, r17 stays 0
	lda $r20, 0x2000
	stq $r31, 0($r20)
	lda $r17, 0
	ldq $r1, 0($r20)
	ble $r1, L8
	lda $r17, 1
L8:

	# case 9: ALU result forwarded into BLE (addq produces 0) -> taken, r21 stays 0
	addq $r31, 0, $r1
	lda $r21, 0
	ble $r1, L9
	lda $r21, 1
L9:

	# case 10: load-use into BLE with positive value 5 -> not taken, r22 = 1
	lda $r1, 5
	stq $r1, 8($r20)
	ldq $r1, 8($r20)
	lda $r22, 0
	ble $r1, L10
	lda $r22, 1
L10:

	call_pal 0x555
