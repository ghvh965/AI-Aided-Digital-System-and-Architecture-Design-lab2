# Given / Read-Only Lab Files Integrity Verification

- Date: 2026-12-16
- Method: SHA-256 (`hashlib` locally; `sha256sum` over SSH on node 10.129.70.17:11136, user s2400012891)
- Read-only: no git commands run; no files modified; this report is the only file written.
- Node SSH output filtered with `grep -v "post-quantum\|vulnerable\|upgraded"` equivalent (MOTD noise ignored; 438/438 hash lines parsed cleanly, 0 unparsed).

## Verdict

**PASS** — All given/read-only lab files (originals, workspace copies, node copies, and DSE config copies) are byte-identical to the original lab package. Only the allowed student files differ from the original templates, and they match the submitted RTL snapshots.

**Unexpected mismatches: NONE.**

## Summary table

| # | Check | Result | Evidence (counts) |
|---|-------|--------|-------------------|
| 1a | lab2_1 ORIG vs workspace (given files) | PASS | 137/137 given files identical (golden_result intentionally absent: 0 present, 280 in orig, allowed); 0 missing (excl. golden), 0 extra; 6/6 student modules differ from template = snapshot |
| 1b | lab2_1 ORIG vs node main | PASS | 417/417 given files identical, incl. 112/112 test_progs and 280/280 golden_result; path set 423 == 423; only extras are build artifacts (`build/`, `__pycache__/`); 6 student modules match snapshot |
| 1c | Node counts | PASS | test_progs = 112 files; golden_result = 280 files |
| 1d | Golden spot-hash (10 random, seed 42) node vs Downloads | PASS | 10/10 MATCH (plus full 280/280 verified above) |
| 2 | lab2_2 ORIG vs workspace & node main (given files) | PASS | 14/14 given files identical in both; path set 15 == 15; only extras on node are `build/` and `__pycache__/`; node `src/conv_accel.v` == submitted snapshot and != template |
| 3 | Node lab2_1/verilog six student modules vs `results/lab2_1/rtl_pipe-fwd/` | PASS | 6/6 identical (also 3/3 given support modules == originals) |
| 4 | `configs/lab2_*` support-module copies | PASS | 36/36 copies (regfile.v/icache.v/cachemem.v x 12 configs) == originals; 0 sys_defs.vh present; 0 testbench/golden files; only `.v` (118) + student `design_note.md` (6) |
| 5 | Original student templates differ from our submissions | PASS | 6/6 lab2_1 modules + 1/1 lab2_2 `conv_accel.v` differ (template hash != submitted hash) |

## File counts (originals / copies)

### lab2_1 original package (`C:\Users\DELL\Downloads\lab2\lab2\lab2_1`)

- Total files: **423**
- Student-allowed (6): `verilog/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v`
- Given/read-only (417):
  - `golden_result/*`: 280
  - `test_progs/*`: 112
  - Other given (25): `sys_defs.vh`, `Makefile`, `README.md`, `DSE_AREA.md`, `run_tests.sh`, `.gitignore`, `verilog/{regfile,icache,cachemem}.v` (3), `testbench/{mem.v,testbench.sv}` (2), `run/{common.py,run_tests.py}` (2), `dse/{core_area.v,dse.py,dse_lib.py,ideal_clock.sdc,rtl.f,synth_area.tcl}` (6), `tools/{assemble.py,original_test_hashes.json,program_images.json,assembler/{gas-alpha,objdump-alpha,vs-asm}}` (6)

### Workspace copy (`...\lab2\lab2_1`)

- Total files: **143** = 137 given non-golden (112 test_progs + 25 other given) + 6 student modules
- `golden_result/`: intentionally not copied (absent; allowed). Everything else matches original.
- Given mismatches: **0/137**; missing: 0; extra: 0.
- Student modules: 6/6 differ from original templates and 6/6 equal `results\lab2_1\rtl_pipe-fwd\` snapshot.

### Node main tree (`~/ai-design-2026/lab2/lab2_1`)

- Files excluding `build/` and `__pycache__/`: **423** (path set exactly equals original 423: 0 missing, 0 extra)
- Given files identical: **417/417** (`test_progs` 112/112, `golden_result` 280/280, other given 25/25)
- Allowed differing files: exactly **6** — `verilog/{pipeline,if_stage,id_stage,ex_stage,mem_stage,wb_stage}.v`
- Node student modules vs `results\lab2_1\rtl_pipe-fwd\`: **6/6 identical** (see hash table below)
- Node support modules `verilog/{regfile,icache,cachemem}.v`: equal originals (3/3)
- Extra on node (build artifacts, not given files): `build/` tree + `dse/__pycache__/dse_lib.cpython-38.pyc` + `run/__pycache__/common.cpython-38.pyc` (3,325 entries beyond the 423 package files)
- `ls test_progs | wc -l` = **112**; `ls golden_result | wc -l` = **280**

### lab2_2 original package (`...\lab2\lab2_2`)

- Total files: **15** = 1 student-allowed (`src/conv_accel.v`) + 14 given
- Given (14): `.gitignore`, `DSE_AREA.md`, `Makefile`, `README.md`, `dse/{dse.py,dse_lib.py,ideal_clock.sdc,rtl.f,synth_area.tcl}` (5), `ref/{Eyeriss.pdf,Winograd.pdf,cuDNN.pdf}` (3), `run/conv.f`, `src/conv_accel_tb.sv`

| Location | Total | Given identical | Student differs from template | Notes |
|----------|-------|-----------------|-------------------------------|-------|
| Original | 15 | 14/14 (reference) | — | — |
| Workspace `lab2\lab2_2` | 15 | 14/14 | 1/1 | 0 missing, 0 extra; `conv_accel.v` == snapshot |
| Node `~/ai-design-2026/lab2/lab2_2` (excl. `build/`, `__pycache__/`) | 15 | 14/14 | 1/1 | path set 15 == 15; 0 missing, 0 extra; extra artifacts: `build/`, `dse/__pycache__/dse_lib.cpython-38.pyc` (129 entries) |

- Node `~/ai-design-2026/lab2/lab2_2/src/conv_accel.v` == `results\lab2_2\rtl_P_OC1\conv_accel.v`: **TRUE** (sha256 `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4`)
- Node `conv_accel.v` != original template (`990e1481f5580784d2ebf34fb2dfbb0959474bf785b600dbfee153307c8d37fe`): **TRUE**

### Golden spot-check (node vs Downloads, 10 random, `random.seed(42)`)

All 10 MATCH (and full 280/280 set matched by SHA-256):

| File | Result |
|------|--------|
| `07-btest1.s_pipeline.out` | MATCH |
| `01-noop.s_pipeline.out` | MATCH |
| `bubble.s_detailed.csv` | MATCH |
| `binary_JL.s_detailed.csv` | MATCH |
| `all_JL.s_writeback.out` | MATCH |
| `08-parallel_long.s_memory.out` | MATCH |
| `06-mult-lda.s_pipeline.out` | MATCH |
| `strlenw.s_writeback.out` | MATCH |
| `05-loop.s_writeback.out` | MATCH |
| `mult_noLSQ_nobranch.s_memory.out` | MATCH |

## Check 4 — DSE variant configs (`configs\lab2_1\*`, `configs\lab2_2\*`)

- Total config files: **124** = 118 `.v` + 6 `design_note.md` (student-authored notes in pipe-alusub, pipe-bid, pipe-combo, pipe-earlyld, pipe-nohaz, serial; not copies of given lab files)
- Directory layout:
  - `configs\lab2_1\*`: 13 dirs — 6 `iter-mul*` (9 `.v` each), 5 `pipe-*` full sets + `serial` (9 `.v` + `design_note.md` each), `pipe-nofwd` (1 `.v`: `pipeline.v`)
  - `configs\lab2_2\*`: 9 dirs (`P_OC1`, `P_OC2`, `P_OC2_TK2`, `P_OC3`, `P_OC3_TK2`, `P_OC3_TK2_OVL`, `P_OC3_TK3`, `P_OC3_TK5`, `P_OC3_TK9`), 1 `.v` (`conv_accel.v`) each
- Support-module copies verified: **36/36 identical to originals**
  - `regfile.v` x 12 (sha256 `1b83b2e12e73110bf211ae75709cc44e0a0db19d2a523e2ce42589ff3647d9fa`)
  - `icache.v` x 12 (sha256 `c2b46862dbfeb647401eedf8fd7b55606205b963a0430d355d70179c032da8d1`)
  - `cachemem.v` x 12 (sha256 `36ee837a06e0dab85f13b37222381b6f7187867496f123d9f0261a80c3ccb508`)
  - `sys_defs.vh`: 0 copies present (nothing to compare; no config supplies/modifies it)
- No `testbench/*`, `mem.v`, `testbench.sv`, `golden_result/*`, or any non-RTL/non-note file exists in any config dir: **0 suspicious files**.
- Config dirs contain only allowed student RTL variants (+ student design notes); no given/read-only testbench, golden, or sys_defs content is present or modified.

## Check 5 — Original templates vs submitted RTL (proof of replacement)

All 6 lab2_1 student modules and lab2_2 `conv_accel.v` differ between Downloads template and submission snapshot:

| File | Original template SHA-256 | Submitted snapshot SHA-256 |
|------|---------------------------|----------------------------|
| `lab2_1/verilog/pipeline.v` | `6bfd21f1dcd016e894ede06d49295edb1d70f77cb32c3118ee680a32f76086ae` | `03b0386f06ff7774f2ddd739bd1b63b2111362ce1955b779da445c71b858ca9c` |
| `lab2_1/verilog/if_stage.v` | `22a07e2bae44793fc9f8435a74e3915d02940bd3df9bcc0f378bb332676d8f6a` | `f09f60726e77697ab051cfaa4c1a80d598160bdc29696a9c1e1cbffbe004b1c0` |
| `lab2_1/verilog/id_stage.v` | `f4dedb9d65ab3b286d4a83d687df1882a2cbbcfa59c002b568be0c385d257ab9` | `5e4135193f5399efe8e8298226681d044da4dea4841a6d61c3a3b1261359d6aa` |
| `lab2_1/verilog/ex_stage.v` | `bde12ff4b61649f1cc7581dbf3a30ac874e1f8321e84ada079cb7cf9f3292817` | `15e55cf07920a8deae4b089f61548ccedf2a8d736a25057f44b0915851637dfe` |
| `lab2_1/verilog/mem_stage.v` | `bf5191a61e5ee340187184a51c12ceaa1ff579fc3416ef2f3ea6433a861ecaca` | `a56914a1d094823c45a92e821accba66e6dc51dbde33a79b2712b1f20bbd8559` |
| `lab2_1/verilog/wb_stage.v` | `060d72bd704b7a2d0909b65e595526300336fc54635403051df413dc482b2f7e` | `bf6e0a0837037dc0c082b3085927d4cf83e10026feb83521ff6798af3367b7e4` |
| `lab2_2/src/conv_accel.v` | `990e1481f5580784d2ebf34fb2dfbb0959474bf785b600dbfee153307c8d37fe` | `760e008effed8e5d1971e1044eb133be91bd6ffb10c91f79ddd0ff16eb6337f4` |

Support given files in `results\lab2_1\rtl_pipe-fwd\` equal originals:
- `cachemem.v` == orig (`36ee837a...`), `icache.v` == orig (`c2b46862...`), `regfile.v` == orig (`1b83b2e1...`).

## Check 3 — Node lab2_1 student modules vs `results\lab2_1\rtl_pipe-fwd\` snapshot

| Module | Node == snapshot? |
|--------|-------------------|
| `pipeline.v` | TRUE (`03b0386f06ff7774...`) |
| `if_stage.v` | TRUE (`f09f60726e77697a...`) |
| `id_stage.v` | TRUE (`5e4135193f5399ef...`) |
| `ex_stage.v` | TRUE (`15e55cf07920a8de...`) |
| `mem_stage.v` | TRUE (`a56914a1d094823c...`) |
| `wb_stage.v` | TRUE (`bf6e0a0837037dc0...`) |

## Explicit findings / mismatch list

1. **Given/read-only files unmodified**: PASS — 0 mismatches across originals vs workspace vs node for all 417 given lab2_1 files (incl. 280 golden_result, 112 test_progs, 25 other) and all 14 given lab2_2 files (workspace: 137/137 and 14/14, golden_result absent by design).
2. **Allowed student files only**: Exactly 6 lab2_1 modules and 1 lab2_2 file differ; all equal the submitted RTL snapshots (workspace and node).
3. **Node extras are build artifacts only**: `lab2_1/build/`, `lab2_1/dse/__pycache__/`, `lab2_1/run/__pycache__/`, `lab2_2/build/`, `lab2_2/dse/__pycache__/`; no extra/modified package files.
4. **Configs clean**: 36/36 support copies == originals; 0 sys_defs.vh; 0 testbench/golden files; only RTL variants + 6 student design notes.
5. **Templates replaced**: all 7 student templates differ from submitted versions.
