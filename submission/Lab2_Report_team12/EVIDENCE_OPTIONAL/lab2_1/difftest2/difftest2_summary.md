# lab2_1 differential verification of newer variants (difftest2)

Date (UTC): 2026-12-16
Verdict: **ALL MATCHED** — 0 mismatches across 9 newer variants × 30 random programs (270 variant-vs-baseline comparisons).

## Scope and comparison rules

- Baseline RTL: local `results/lab2_1/difftest/rtl_snap/base/verilog` (9 files, md5 identical to local `lab2/lab2_1/verilog` and node `~/var_diff1/base/verilog`).
- Variants tested (9-file RTL sets from local `configs/lab2_1/<cfg>/*.v`): `pipe-earlyld`, `pipe-bid`, `pipe-nohaz`, `pipe-alusub`, `pipe-combo`, `iter-mul16`, `iter-mul32`, `iter-mul4`, `iter-mul2`.
- Testbench and definitions copied unchanged from local `lab2/lab2_1/testbench` and `lab2/lab2_1/sys_defs.vh`.
- For each program and variant, compared against baseline:
  - exact line-by-line text equality of `writeback.out` (trailing whitespace stripped only),
  - exact line-by-line text equality of `memory.out` (trailing whitespace stripped only),
  - `metrics.json` `terminal_status` and `instructions` equality (cycle counts allowed to differ between microarchitectures).
- Programs: all 30 `base_ok`; no base errors. `g20-cmp-branch-illegal` ends with `terminal_status=3` (illegal instruction) as designed; all other 29 end with `terminal_status=2`.
- Baseline cycle counts for the original 20 programs reproduce the earlier `results/lab2_1/difftest/difftest_summary.txt` exactly (e.g. `g01-mixed` 689 cycles / 216 insts, `g13-mul` 362 cycles / 94 insts).

## Results table

| Variant (node scratch dir) | Programs run | Matched | Mismatched | Notes |
|---|---:|---:|---:|---|
| `pipe-earlyld` (`earlyld`) | 30 | 30 | 0 | writeback/memory/status/instructions identical; cycle delta range -30..+5 (sum -101) |
| `pipe-bid` (`bid`) | 30 | 30 | 0 | identical; cycle delta range -43..0 (sum -544) |
| `pipe-nohaz` (`nohaz`) | 30 | 30 | 0 | identical; cycle delta 0 on all 30 random programs (see diagnostic note below) |
| `pipe-alusub` (`alusub`) | 30 | 30 | 0 | identical; cycle delta 0 on all 30 (expected: EX ALU restructuring) |
| `pipe-combo` (`combo`) | 30 | 30 | 0 | merged 4-optimization variant; identical; cycle delta range -43..0 (sum -639) |
| `iter-mul16` (`mul16`) | 30 | 30 | 0 | identical; cycle delta range 0..+100 (sum +907) |
| `iter-mul32` (`mul32`) | 30 | 30 | 0 | identical; cycle delta range 0..+41 (sum +367) |
| `iter-mul4` (`mul4`) | 30 | 30 | 0 | identical; cycle delta range 0..+562 (sum +7446) |
| `iter-mul2` (`mul2`) | 30 | 30 | 0 | identical; cycle delta range 0..+1202 (sum +16566) |

Mismatches / findings: none. No program had a differing `writeback.out` line, differing `memory.out` line, differing terminal status, or differing instruction count.

## Programs

- Reused 20 existing random programs from node `~/var_diff1/progs/` copied to `~/vfy_diff2/progs/`: `g01-mixed`..`g12-mixed`, `g13-mul`..`g17-mul`, `g18-shift-edge`, `g19-mem-edge`, `g20-cmp-branch-illegal` (20 `.mem` + `.s`).
- Generated 10 new random programs in `~/vfy_diff2/progs/` using `scripts/gen_progs.py` (`ProgGen`, seed base 20261217):
  - `n21-mixed`..`n28-mixed` (8 mixed random programs, seeds `20261217 + i*7919`, 70–120 random ops each),
  - `n29-mul`, `n30-mul` (2 mul-heavy programs, seeds `20261217 + (8+i)*104729`).
- All 10 new programs were assembled with the bundled course assembler via `tools/assemble.py` (`gas-alpha`/`vs-asm`, Perl) into `.mem` images.
- Total: 30 programs (20 existing + 10 new), covering arithmetic/logic shifts edge cases, memory, branches, mul chains, and illegal-instruction termination.

## Node scratch layout and exact commands

Node login: `ssh -p 11136 s2400012891@10.129.70.17`
Node scratch root: `~/vfy_diff2` = `/home/s2400012891/vfy_diff2` (main lab dirs and `~/var_diff1` were not modified; `~/var_diff1` only read for existing `.mem` programs and copied `tools/`).

Layout under `/home/s2400012891/vfy_diff2`:
- `base/`, `earlyld/`, `bid/`, `nohaz/`, `alusub/`, `combo/`, `mul16/`, `mul32/`, `mul4/`, `mul2/`: each with `verilog/` (9 RTL files), `testbench/`, `sys_defs.vh`, `compile_unit.sv`, `compile.log`, `xcelium.d/`, `runs/<program>/{metrics.json,writeback.out,memory.out,sim.log,console.log}`.
- `progs/`: 30 `.mem` (and 30 `.s`) programs.
- `scripts/difftest.py`, `scripts/gen_progs.py` (copied from local `results/lab2_1/difftest/`).
- `tools/`: copied from `~/var_diff1/tools/` (course assembler) for assembling the 10 new programs.
- `run_full.log`: full console output of the 30-program × 10-variant run.
- `difftest_summary.json` / `difftest_summary.txt`: full-run machine-readable/text harness summaries (also backed up as `difftest_summary.full.json/.txt`).
- `diag/`: separate diagnostic programs (not part of the 30-program table).

Variant staging from local workspace (Git Bash):
```bash
cd "C:/Users/DELL/Documents/Qoder/2026-12-16/347c81ab"
tar -czf - results/lab2_1/difftest/rtl_snap/base/verilog \
  configs/lab2_1/pipe-earlyld configs/lab2_1/pipe-bid configs/lab2_1/pipe-nohaz \
  configs/lab2_1/pipe-alusub configs/lab2_1/pipe-combo configs/lab2_1/iter-mul16 \
  configs/lab2_1/iter-mul32 configs/lab2_1/iter-mul4 configs/lab2_1/iter-mul2 \
  lab2/lab2_1/testbench lab2/lab2_1/sys_defs.vh \
  results/lab2_1/difftest/difftest.py results/lab2_1/difftest/gen_progs.py \
  | ssh -p 11136 -o BatchMode=yes s2400012891@10.129.70.17 \
    'rm -rf ~/vfy_diff2/stage && mkdir -p ~/vfy_diff2/stage && tar -xzf - -C ~/vfy_diff2/stage'
```
Then on node: copied `stage/results/.../base/verilog/*.v` -> `base/verilog/`; copied each `stage/configs/lab2_1/<cfg>/*.v` -> `<scratch_variant>/verilog/` (`pipe-earlyld`->`earlyld`, `pipe-bid`->`bid`, `pipe-nohaz`->`nohaz`, `pipe-alusub`->`alusub`, `pipe-combo`->`combo`, `iter-mul16`->`mul16`, `iter-mul32`->`mul32`, `iter-mul4`->`mul4`, `iter-mul2`->`mul2`); copied `stage/lab2/lab2_1/{testbench,sys_defs.vh}` into every variant dir; copied `scripts/difftest.py` + `scripts/gen_progs.py`; `cp -a ~/var_diff1/progs/*.mem progs/` and `cp -a ~/var_diff1/tools .`. Every variant dir has exactly 9 RTL `.v` files.

Extra program generation and assembly (node):
```bash
cd ~/vfy_diff2
python3 - <<'PY'
import random, sys
sys.path.insert(0, "scripts")
import gen_progs as gp
out = gp.Path("progs")
for i in range(8):
    idx = 21 + i
    g = gp.ProgGen(random.Random(20261217 + i * 7919))
    nops = random.Random(9000 + i).randint(70, 120)
    g.build_mixed(nops)
    gp.write_program(out / ("n%02d-mixed.s" % idx), g.lines)
for i in range(2):
    idx = 29 + i
    g = gp.ProgGen(random.Random(20261217 + (8 + i) * 104729))
    g.build_mulheavy()
    gp.write_program(out / ("n%02d-mul.s" % idx), g.lines)
PY
python3 tools/assemble.py progs/n2*-mixed.s progs/n29-mul.s progs/n30-mul.s
```

Sanity run (2 programs, base + combo):
```bash
ssh -p 11136 -o BatchMode=yes s2400012891@10.129.70.17 \
  'source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/vfy_diff2 && python3 scripts/difftest.py --root ~/vfy_diff2 --variants base combo --only g01-mixed g13-mul'
```

Full run (30 programs × baseline + 9 variants):
```bash
ssh -p 11136 -o BatchMode=yes s2400012891@10.129.70.17 \
  'source /etc/profile.d/eda.sh >/dev/null 2>&1; cd ~/vfy_diff2 && python3 scripts/difftest.py --root ~/vfy_diff2 --variants base earlyld bid nohaz alusub combo mul16 mul32 mul4 mul2 > ~/vfy_diff2/run_full.log 2>&1; echo EXIT=$?'
```
Result: `EXIT=0`, `created_utc=20261216T133039Z`, `finished_utc=20261216T133338Z` (~3 min; all 10 compiles OK ~0.62–0.67 s each via Xcelium `xrun`; no synthesis run).

Fetching summaries to local:
```bash
mkdir -p results/verify
scp -P 11136 -o BatchMode=yes s2400012891@10.129.70.17:~/vfy_diff2/difftest_summary.json results/verify/difftest2_summary.json
scp -P 11136 -o BatchMode=yes s2400012891@10.129.70.17:~/vfy_diff2/difftest_summary.txt results/verify/difftest2_summary.txt
```

## Diagnostic note on `pipe-nohaz`

Because `pipe-nohaz` showed cycle delta 0 on all 30 random programs despite identical output, a separate looped load-use diagnostic was run with the same compiled snapshots (`~/vfy_diff2/diag/diag-loaduse-loop.mem`: 50-iteration `ldq` -> dependent `addq` loop): baseline 583 cycles vs `nohaz` 534 cycles (delta -49), `writeback.out`/`memory.out`/instructions/status all matched. This confirms the `nohaz` snapshot is active and differs from baseline when load-use stalls dominate; the zero delta on the random suite is observed behavior for those program memory/timing patterns, not a stale compile. (Diagnostic runs were excluded from the main summary table/artifacts.)

## Artifacts

- `results/verify/difftest2_summary.md` (this file)
- `results/verify/difftest2_summary.json` (full-run machine-readable results, 30 programs × 9 comparisons, includes per-program cycle deltas and mismatch fields)
- `results/verify/difftest2_summary.txt` (full-run harness text summary)
