VCS  ?= vcs
XRUN ?= xrun
CASE ?=
WAVES ?= 0

.DEFAULT_GOAL := vcs
.PHONY: vcs xrun dse dse-lib

PYTHON ?= python3
DSE_ARGS ?=

dse:
	$(PYTHON) dse/dse.py run $(DSE_ARGS)

dse-lib:
	$(PYTHON) dse/dse.py prepare-lib

TOP := conv_accel_tb
FILELIST := run/conv.f
VCS_DIR := build/vcs
XRUN_DIR := build/xrun

ifneq ($(strip $(CASE)),)
  CASE_ARG := +case=$(CASE)
  PASS_LINE := TEST CASE $(CASE) PASSED
else
  PASS_LINE := ALL TEST CASES PASSED (10/10)
endif

ifeq ($(WAVES),1)
  VCS_DEBUG := -debug_access+all
  VCS_WAVE := +vcd
  XRUN_WAVE := -access +r +vcd +vcdfile=$(XRUN_DIR)/conv_accel.vcd
endif

vcs:
	mkdir -p $(VCS_DIR)
	$(VCS) -full64 -sverilog -top $(TOP) -f $(FILELIST) $(VCS_DEBUG) -Mdir=$(VCS_DIR)/csrc -o $(VCS_DIR)/simv -l $(VCS_DIR)/compile.log
	rm -f $(VCS_DIR)/sim.log
ifeq ($(WAVES),1)
	rm -f $(VCS_DIR)/conv_accel.vcd
endif
	cd $(VCS_DIR) && ./simv $(CASE_ARG) $(VCS_WAVE) -l sim.log
	@grep -Fxq '$(PASS_LINE)' $(VCS_DIR)/sim.log || { echo 'Expected PASS line not found in $(VCS_DIR)/sim.log'; exit 1; }
ifeq ($(WAVES),1)
	@test -s $(VCS_DIR)/conv_accel.vcd || { echo 'Missing VCD: $(VCS_DIR)/conv_accel.vcd'; exit 1; }
endif

xrun:
	mkdir -p $(XRUN_DIR)
	rm -f $(XRUN_DIR)/sim.log
ifeq ($(WAVES),1)
	rm -f $(XRUN_DIR)/conv_accel.vcd
endif
	$(XRUN) -64bit -sv -top $(TOP) -f $(FILELIST) -xmlibdirname $(XRUN_DIR)/xcelium.d -l $(XRUN_DIR)/sim.log $(CASE_ARG) $(XRUN_WAVE)
	@grep -Fxq '$(PASS_LINE)' $(XRUN_DIR)/sim.log || { echo 'Expected PASS line not found in $(XRUN_DIR)/sim.log'; exit 1; }
ifeq ($(WAVES),1)
	@test -s $(XRUN_DIR)/conv_accel.vcd || { echo 'Missing VCD: $(XRUN_DIR)/conv_accel.vcd'; exit 1; }
endif
