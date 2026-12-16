#!/usr/bin/env python3
"""Node-side runner for hidden21: compile baseline RTL once with xrun, assemble
hidden programs with the course assembler, run each program, save per-program
logs under ~/vfy_hidden21/runs/<stem>/ and a summary JSON."""
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path.home() / 'vfy_hidden21'
BUILD = ROOT / 'build_hidden'
RUNS = ROOT / 'runs'
SNAP = 'hid'
MAX_CYCLES = 20000
TIMEOUT = 60


def run_command(cmd, cwd, logfile, timeout):
    with logfile.open('w', encoding='utf-8') as log:
        log.write('COMMAND: ' + repr(cmd) + '\n')
        log.flush()
        p = subprocess.Popen(cmd, cwd=str(cwd), stdout=log, stderr=subprocess.STDOUT,
                             start_new_session=(os.name == 'posix'))
        try:
            return p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            if os.name == 'posix':
                os.killpg(p.pid, signal.SIGKILL)
            else:
                p.kill()
            p.wait()
            return 124


def compile_design():
    BUILD.mkdir(parents=True, exist_ok=True)
    rtl_order = ['pipeline.v', 'regfile.v', 'icache.v', 'if_stage.v',
                 'id_stage.v', 'ex_stage.v', 'mem_stage.v', 'wb_stage.v', 'cachemem.v']
    rtl = [ROOT / 'verilog' / n for n in rtl_order]
    sources = [ROOT / 'sys_defs.vh'] + rtl + [ROOT / 'testbench' / 'mem.v',
                                             ROOT / 'testbench' / 'testbench.sv']
    for s in sources:
        if not s.is_file():
            raise SystemExit('missing design file: ' + str(s))
    unit = BUILD / 'compile_unit.sv'
    unit.write_text(''.join('`include "' + p.as_posix().replace('"', '\\"') + '"\n'
                            for p in sources), encoding='utf-8')
    libdir = BUILD / 'xcelium.d'
    if libdir.exists():
        shutil.rmtree(libdir)
    incdirs = ['+incdir+' + str(ROOT), '+incdir+' + str(ROOT / 'verilog'),
               '+incdir+' + str(ROOT / 'testbench')]
    cmd = ['xrun', '-64bit', '-sv', '-elaborate', '-top', 'testbench',
           '-snapshot', SNAP, '-xmlibdirname', str(libdir),
           '-l', str(BUILD / 'compile.log')] + incdirs + [str(unit)]
    rc = run_command(cmd, BUILD, BUILD / 'compile.console.log', 300)
    if rc != 0:
        raise SystemExit('compile failed rc=%d; see %s' % (rc, BUILD / 'compile.console.log'))
    return libdir


def main():
    compile_design()
    RUNS.mkdir(parents=True, exist_ok=True)
    prog_dir = ROOT / 'progs'
    mem_out_dir = BUILD / 'progs_mem'
    if mem_out_dir.exists():
        shutil.rmtree(mem_out_dir)
    mem_out_dir.mkdir(parents=True)
    summary = {'programs': []}
    for src in sorted(prog_dir.glob('*.s')):
        if '.template.' in src.name:
            continue
        stem = src.stem
        mem = mem_out_dir / (stem + '.mem')
        asm_log = BUILD / ('asm_' + stem + '.log')
        rc = run_command([sys.executable, str(ROOT / 'tools' / 'assemble.py'),
                          str(src), '--output', str(mem)],
                         ROOT, asm_log, 60)
        entry = {'name': stem, 'assembled': rc == 0}
        if rc != 0:
            entry['error'] = 'assemble failed rc=%d' % rc
            summary['programs'].append(entry)
            print('[ASM FAIL] ' + stem)
            continue
        wdir = RUNS / stem
        if wdir.exists():
            shutil.rmtree(wdir)
        wdir.mkdir(parents=True)
        shutil.copyfile(mem, wdir / 'program.mem')
        libdir = BUILD / 'xcelium.d'
        cmd = ['xrun', '-64bit', '-R', '-snapshot', SNAP,
               '-xmlibdirname', str(libdir), '-l', 'sim.log',
               '+program=program.mem', '+max_cycles=' + str(MAX_CYCLES)]
        t0 = time.time()
        rc = run_command(cmd, wdir, wdir / 'console.log', TIMEOUT)
        entry['sim_rc'] = rc
        entry['elapsed_s'] = round(time.time() - t0, 2)
        ok = rc == 0 and all((wdir / f).is_file() and (wdir / f).stat().st_size
                             for f in ['metrics.json', 'writeback.out', 'memory.out'])
        entry['ok'] = ok
        if ok:
            entry['metrics'] = json.loads((wdir / 'metrics.json').read_text(encoding='utf-8'))
            print('[RUN OK] %-24s cycles=%s instructions=%s status=%s' % (
                stem, entry['metrics'].get('cycles'), entry['metrics'].get('instructions'),
                entry['metrics'].get('terminal_status')))
        else:
            tail = ''
            logp = wdir / 'console.log'
            if logp.is_file():
                tail = '\n'.join(logp.read_text(encoding='utf-8', errors='replace').splitlines()[-10:])
            entry['error'] = 'sim failed rc=%d; tail=%s' % (rc, tail)
            print('[RUN FAIL] %-24s rc=%d' % (stem, rc))
        summary['programs'].append(entry)
    (BUILD / 'summary_node.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
    print('done')


if __name__ == '__main__':
    main()
