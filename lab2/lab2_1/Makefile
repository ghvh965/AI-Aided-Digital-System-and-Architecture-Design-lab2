PYTHON ?= python3
SIM ?= vcs
CASE ?=
WAVES ?= 0
NAME ?= baseline
MAX_CYCLES ?= 2000000
TIMEOUT ?= 60
TEST_ARGS ?=
DSE_ARGS ?=
SIM_SUMMARY ?=

.DEFAULT_GOAL := test
.PHONY: all test vcs xrun dse dse-lib

RUN_ARGS = --name $(NAME) --max-cycles $(MAX_CYCLES) --timeout $(TIMEOUT)
ifneq ($(strip $(CASE)),)
RUN_ARGS += --case $(CASE)
endif
ifeq ($(WAVES),1)
RUN_ARGS += --waves
endif

all: test

test:
	$(PYTHON) run/run_tests.py --simulator $(SIM) $(RUN_ARGS) $(TEST_ARGS)

vcs:
	$(PYTHON) run/run_tests.py --simulator vcs $(RUN_ARGS) $(TEST_ARGS)

xrun:
	$(PYTHON) run/run_tests.py --simulator xrun $(RUN_ARGS) $(TEST_ARGS)

dse:
	$(PYTHON) dse/dse.py run $(if $(strip $(SIM_SUMMARY)),--sim-summary "$(SIM_SUMMARY)") $(DSE_ARGS)

dse-lib:
	$(PYTHON) dse/dse.py prepare-lib
