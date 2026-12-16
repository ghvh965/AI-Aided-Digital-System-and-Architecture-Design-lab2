#!/usr/bin/env python3
"""Randomized differential test harness for lab2_1 CPU microarchitecture variants.

Compiles each variant RTL once with Xcelium (same flow as run/run_tests.py), runs
the provided assembled programs on every variant, and compares commit traces
(writeback.out), final memory (memory.out) and terminal status / instruction count
(metrics.json) against the baseline variant. Cycle counts are recorded but are
allowed to differ between microarchitectures.
"""
import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path


def run_command(command, cwd, logfile, timeout):
    with logfile.open('w', encoding='utf-8') as log:
        log.write('COMMAND: ' + repr(command) + '\n')
        log.flush()
        process = subprocess.Popen(command, cwd=str(cwd), stdout=log,
                                   stderr=subprocess.STDOUT,
                                   start_new_session=(os.name == 'posix'))
        try:
            return process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            if os.name == 'posix':
                os.killpg(process.pid, signal.SIGKILL)
            else:
                process.kill()
            process.wait()
            raise ValueError('Wall-clock timeout after {} seconds; inspect {}'.format(
                timeout, logfile))


def find_xrun():
    tool = shutil.which('xrun')
    if not tool:
        raise ValueError('Cannot find Xcelium xrun; run: source /etc/profile.d/eda.sh')
    return tool


def compile_variant(vdir, timeout=300):
    vdir = Path(vdir).resolve()
    rtl_dir = vdir / 'verilog'
    rtl_order = ['pipeline.v', 'regfile.v', 'icache.v', 'if_stage.v',
                 'id_stage.v', 'ex_stage.v', 'mem_stage.v', 'wb_stage.v',
                 'cachemem.v']
    rtl = [rtl_dir / name for name in rtl_order if (rtl_dir / name).is_file()]
    # Keep the dse/rtl.f order: pipeline.v carries the first `timescale directive,
    # which also covers cachemem.v (no `timescale of its own) in the include unit.
    extra = sorted(p for p in rtl_dir.glob('*.v') if p not in rtl)
    rtl.extend(extra)
    tb = [vdir / 'testbench' / 'mem.v', vdir / 'testbench' / 'testbench.sv']
    defs = vdir / 'sys_defs.vh'
    for p in [defs] + rtl + tb:
        if not p.is_file():
            raise ValueError('Missing design file: ' + str(p))
    if len(rtl) != 9:
        raise ValueError('Expected 9 RTL files in {}, found {}'.format(vdir / 'verilog', len(rtl)))
    sources = [defs] + rtl + tb
    unit = vdir / 'compile_unit.sv'
    unit.write_text(''.join('`include "' + p.as_posix().replace('"', '\\"') + '"\n'
                            for p in sources), encoding='utf-8')
    xrun = find_xrun()
    libdir = vdir / 'xcelium.d'
    if libdir.exists():
        shutil.rmtree(libdir)
    incdirs = ['+incdir+' + str(vdir), '+incdir+' + str(vdir / 'verilog'),
               '+incdir+' + str(vdir / 'testbench')]
    command = [xrun, '-64bit', '-sv', '-elaborate', '-top', 'testbench',
               '-snapshot', 'difftest', '-xmlibdirname', str(libdir),
               '-l', str(vdir / 'compile.log')] + incdirs + [str(unit)]
    t0 = time.time()
    rc = run_command(command, vdir, vdir / 'compile.console.log', timeout)
    dt = time.time() - t0
    if rc:
        raise ValueError('Compilation of {} failed (exit {}); inspect {}'.format(
            vdir.name, rc, vdir / 'compile.console.log'))
    return dt


def read_metrics(path):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc:
        return {'error': 'cannot parse metrics.json: {}'.format(exc)}
    return data


def run_program(vdir, prog_mem, prog_name, max_cycles=200000, timeout=60):
    vdir = Path(vdir).resolve()
    wdir = vdir / 'runs' / prog_name
    if wdir.exists():
        shutil.rmtree(wdir)
    wdir.mkdir(parents=True)
    shutil.copyfile(prog_mem, wdir / 'program.mem')
    xrun = find_xrun()
    command = [xrun, '-64bit', '-R', '-snapshot', 'difftest',
               '-xmlibdirname', str(vdir / 'xcelium.d'), '-l', 'sim.log',
               '+program=program.mem', '+max_cycles=' + str(max_cycles)]
    t0 = time.time()
    info = {'variant': vdir.name, 'program': prog_name, 'dir': str(wdir), 'ok': False}
    try:
        rc = run_command(command, wdir, wdir / 'console.log', timeout)
        info['exit_code'] = rc
        if rc != 0:
            tail = ''
            log = wdir / 'console.log'
            if log.is_file():
                tail = '\n'.join(log.read_text(encoding='utf-8', errors='replace').splitlines()[-15:])
            info['error'] = 'simulation exited {}; console tail:\n{}'.format(rc, tail)
            return info
        for fname in ['metrics.json', 'writeback.out', 'memory.out']:
            if not (wdir / fname).is_file() or not (wdir / fname).stat().st_size:
                info['error'] = 'missing or empty output: ' + fname
                return info
        metrics = read_metrics(wdir / 'metrics.json')
        if 'error' in metrics:
            info['error'] = metrics['error']
            return info
        info['metrics'] = metrics
        info['writeback'] = (wdir / 'writeback.out').read_text(encoding='utf-8', errors='replace')
        info['memory'] = (wdir / 'memory.out').read_text(encoding='utf-8', errors='replace')
        info['ok'] = True
    except ValueError as exc:
        info['error'] = str(exc)
    finally:
        info['elapsed_s'] = round(time.time() - t0, 3)
    return info


def norm_lines(text):
    return [line.rstrip() for line in text.splitlines()]


def first_diff(exp_lines, got_lines):
    n = max(len(exp_lines), len(got_lines))
    for i in range(n):
        a = exp_lines[i] if i < len(exp_lines) else '<EOF>'
        b = got_lines[i] if i < len(got_lines) else '<EOF>'
        if a != b:
            lo = max(0, i - 1)
            ctx_a = exp_lines[lo:i + 2]
            ctx_b = got_lines[lo:i + 2]
            return {
                'line_index': i + 1,
                'base_line': a,
                'variant_line': b,
                'base_context': ctx_a,
                'variant_context': ctx_b,
                'base_line_count': len(exp_lines),
                'variant_line_count': len(got_lines),
            }
    return None


def compare_runs(base, other):
    res = {'match': True, 'mismatches': []}
    if not base.get('ok'):
        res['match'] = False
        res['mismatches'].append('baseline failed: ' + str(base.get('error')))
        return res
    if not other.get('ok'):
        res['match'] = False
        res['mismatches'].append('variant failed: ' + str(other.get('error')))
        return res
    bm, om = base['metrics'], other['metrics']
    for key in ['terminal_status', 'instructions']:
        if bm.get(key) != om.get(key):
            res['match'] = False
            res['mismatches'].append('metrics.{} differs: base={} variant={}'.format(
                key, bm.get(key), om.get(key)))
    if 'cycles' in bm and 'cycles' in om:
        res['cycles_base'] = bm['cycles']
        res['cycles_variant'] = om['cycles']
        res['cycle_delta'] = om['cycles'] - bm['cycles']
    wb_b, wb_o = norm_lines(base['writeback']), norm_lines(other['writeback'])
    if wb_b != wb_o:
        res['match'] = False
        res['writeback_diff'] = first_diff(wb_b, wb_o)
        res['mismatches'].append('writeback.out differs at line {}'.format(
            res['writeback_diff']['line_index']))
    mem_b, mem_o = norm_lines(base['memory']), norm_lines(other['memory'])
    if mem_b != mem_o:
        res['match'] = False
        res['memory_diff'] = first_diff(mem_b, mem_o)
        res['mismatches'].append('memory.out differs at line {}'.format(
            res['memory_diff']['line_index']))
    return res


def write_summary(root, summary):
    (root / 'difftest_summary.json').write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    lines = []
    lines.append('lab2_1 randomized differential test summary')
    lines.append('created_utc: ' + summary['created_utc'])
    lines.append('programs: {}'.format(len(summary['programs'])))
    lines.append('variants: {}'.format(', '.join(summary['variants'])))
    lines.append('compile:')
    for v, st in summary['compile'].items():
        lines.append('  {:<8} status={} seconds={} log={}'.format(
            v, st.get('status'), st.get('seconds', ''), st.get('log', '')))
    lines.append('')
    lines.append('per-variant totals:')
    for v in summary['variants_compared']:
        t = summary['variant_totals'].get(v, {})
        lines.append('  {:<8} programs={} matched={} mismatched={} base_errors={}'.format(
            v, t.get('programs_run', 0), t.get('matched', 0), t.get('mismatched', 0),
            t.get('base_errors', 0)))
    lines.append('')
    lines.append('per-program results:')
    for p in summary['programs']:
        bm = p.get('base_metrics', {})
        base_desc = 'ok' if p.get('base_ok') else 'BASE_ERROR: ' + str(p.get('base_error', ''))
        line = '  {:<28} base=({}) cycles={} insts={} status={}'.format(
            p['name'], base_desc, bm.get('cycles'), bm.get('instructions'),
            bm.get('terminal_status'))
        lines.append(line)
        for v in summary['variants_compared']:
            c = p.get('comparisons', {}).get(v)
            if not c:
                continue
            vm = p.get('variant_metrics', {}).get(v, {})
            status = 'MATCH' if c.get('match') else 'MISMATCH'
            lines.append('      {:<8} {} cycles={} (delta={}) insts={} status={}{}'.format(
                v, status, vm.get('cycles'), c.get('cycle_delta', ''),
                vm.get('instructions'), vm.get('terminal_status'),
                '' if c.get('match') else ' :: ' + '; '.join(c.get('mismatches', []))))
            if not c.get('match'):
                for dkey in ['writeback_diff', 'memory_diff']:
                    d = c.get(dkey)
                    if d:
                        lines.append('        {} line {}: base="{}" variant="{}"'.format(
                            dkey.replace('_diff', ''), d['line_index'],
                            d['base_line'], d['variant_line']))
                        lines.append('          base_ctx={}'.format(d['base_context']))
                        lines.append('          variant_ctx={}'.format(d['variant_context']))
                if not c.get('writeback_diff') and not c.get('memory_diff'):
                    lines.append('          detail: ' + str(c.get('mismatches')))
    (root / 'difftest_summary.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=str(Path.home() / 'var_diff1'))
    ap.add_argument('--variants', nargs='+', default=['base', 'nofwd', 'mul8', 'mul1'])
    ap.add_argument('--baseline', default='base')
    ap.add_argument('--progs', default=None, help='directory with .mem (default <root>/progs)')
    ap.add_argument('--only', nargs='*', default=None, help='program stems to run')
    ap.add_argument('--skip-compile', action='store_true')
    ap.add_argument('--max-cycles', type=int, default=200000)
    ap.add_argument('--timeout', type=float, default=60)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    progs_dir = Path(args.progs).resolve() if args.progs else root / 'progs'
    variants = args.variants
    if args.baseline not in variants:
        variants = [args.baseline] + variants
    variants_compared = [v for v in variants if v != args.baseline]
    mem_files = sorted(progs_dir.glob('*.mem'))
    if args.only:
        wanted = set(x[:-2] if x.endswith('.s') else x for x in args.only)
        mem_files = [p for p in mem_files if p.stem in wanted]
    if not mem_files:
        print('No programs found in ' + str(progs_dir), file=sys.stderr)
        return 1
    stamp = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
    summary = {
        'created_utc': stamp,
        'root': str(root),
        'variants': variants,
        'baseline': args.baseline,
        'variants_compared': variants_compared,
        'max_cycles': args.max_cycles,
        'programs': [],
        'compile': {},
        'variant_totals': {v: {'programs_run': 0, 'matched': 0, 'mismatched': 0,
                               'base_errors': 0} for v in variants_compared},
    }
    # 1) compile each variant once
    compiled = {}
    for v in variants:
        vdir = root / v
        if args.skip_compile and (vdir / 'xcelium.d').exists():
            summary['compile'][v] = {'status': 'SKIPPED (existing xcelium.d)'}
            compiled[v] = True
            continue
        print('[COMPILE] ' + v, flush=True)
        try:
            dt = compile_variant(vdir, timeout=300)
            summary['compile'][v] = {'status': 'OK', 'seconds': round(dt, 2),
                                     'log': str(vdir / 'compile.log')}
            compiled[v] = True
            print('  OK ({:.1f}s)'.format(dt), flush=True)
        except Exception as exc:
            summary['compile'][v] = {'status': 'FAIL', 'error': str(exc),
                                     'log': str(vdir / 'compile.console.log')}
            compiled[v] = False
            print('  FAIL: ' + str(exc), flush=True)
    # 2) run programs
    for mem in mem_files:
        name = mem.stem
        print('[PROGRAM] ' + name, flush=True)
        pentry = {'name': name, 'mem': str(mem), 'comparisons': {}, 'variant_metrics': {}}
        base = None
        if compiled.get(args.baseline):
            base = run_program(root / args.baseline, mem, name, args.max_cycles, args.timeout)
            pentry['base_ok'] = bool(base.get('ok'))
            pentry['base_metrics'] = base.get('metrics', {})
            pentry['base_seconds'] = base.get('elapsed_s')
            if not base.get('ok'):
                pentry['base_error'] = base.get('error')
                print('  BASE ERROR: ' + str(base.get('error'))[:300], flush=True)
            else:
                bm = base['metrics']
                print('  base   ok cycles={} insts={} status={} ({:.2f}s)'.format(
                    bm.get('cycles'), bm.get('instructions'), bm.get('terminal_status'),
                    base.get('elapsed_s', 0)), flush=True)
        else:
            pentry['base_ok'] = False
            pentry['base_error'] = 'baseline did not compile'
        for v in variants_compared:
            tot = summary['variant_totals'][v]
            tot['programs_run'] += 1
            if not compiled.get(v):
                c = {'match': False, 'mismatches': ['variant did not compile']}
                pentry['comparisons'][v] = c
                tot['mismatched'] += 1
                continue
            other = run_program(root / v, mem, name, args.max_cycles, args.timeout)
            pentry['variant_metrics'][v] = other.get('metrics', {})
            c = compare_runs(base, other)
            pentry['comparisons'][v] = c
            if not base.get('ok'):
                tot['base_errors'] += 1
            elif c.get('match'):
                tot['matched'] += 1
            else:
                tot['mismatched'] += 1
            vm = other.get('metrics', {})
            print('  {:<6} {} cycles={} (d={}) insts={} status={} ({:.2f}s)'.format(
                v, 'MATCH   ' if c.get('match') else 'MISMATCH', vm.get('cycles'),
                c.get('cycle_delta', '?'), vm.get('instructions'),
                vm.get('terminal_status'), other.get('elapsed_s', 0)), flush=True)
            if not c.get('match'):
                print('    ' + '; '.join(str(x) for x in c.get('mismatches', []))[:500], flush=True)
                for dkey in ['writeback_diff', 'memory_diff']:
                    d = c.get(dkey)
                    if d:
                        print('    {} line {}: base="{}" variant="{}"'.format(
                            dkey, d['line_index'], d['base_line'], d['variant_line']), flush=True)
        summary['programs'].append(pentry)
        write_summary(root, summary)
    summary['finished_utc'] = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
    write_summary(root, summary)
    print('Summary written to {}/difftest_summary.txt and .json'.format(root), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
