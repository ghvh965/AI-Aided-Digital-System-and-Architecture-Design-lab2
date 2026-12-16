lab2_1 (pipe-fwd) Synopsys VCS independent cross-validation
===========================================================

Result:        PASS - ALL TEST CASES PASSED (56/56)
Simulator:     vcs
all_cases_passed: true
all_passed:    true
test_count:    56
mean_cpi:      3.160133088038037
RTL fingerprint: 06bee11447dc0457193e410df346667cfe98c5561646fbc68b22baf4eff7bb0d
Validation fingerprint: identical to xrun baseline run

Node run directory:
  /home/s2400012891/var_vcs1/build/sim/vcs/vcscheck_20261216T124742Z_29e9a5df

Baseline RTL source: results/lab2_1/rtl_pipe-fwd/*.v (9 files) copied to
  ~/var_vcs1/verilog/ on the XLAB node (10.129.70.17:11136).

Comparison with primary Cadence Xcelium run (results/lab2_1/sim_pipe-fwd/):
  xrun mean_cpi = 3.160133088038037
  vcs  mean_cpi = 3.160133088038037 (identical to all digits)
  All 56 per-case rows in cases.csv (status, cycles, instructions, CPI) are
  byte-for-byte equivalent between VCS and xrun; zero discrepancies.

Sanity check:
  compile/inputs/testbench/testbench.sv sha256
  = 5976c20d8ac5ba5edfb22d1aa145cdd4cfd171826bc56b5655393eabe6cc9085
  matches local lab2/lab2_1/testbench/testbench.sv exactly.

Command used on node:
  source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/var_vcs1 && \
  python3 run/run_tests.py --simulator vcs --name vcscheck

Files saved here:
  summary.json  - full VCS run summary (schema_version 1)
  cases.csv     - 56 per-case results
  README.txt    - this note
