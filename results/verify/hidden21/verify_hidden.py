#!/usr/bin/env python3
"""Compare DUT outputs (logs/<stem>/) against isa_ref.py predictions for hidden21."""
import difflib
import json
from pathlib import Path

from isa_ref import expected_from_mem, parse_writeback, parse_memory, render_trace

ROOT = Path(__file__).resolve().parent
MEMS = ROOT / 'mems'
LOGS = ROOT / 'logs'


def main():
    results = []
    all_pass = True
    for mem in sorted(MEMS.glob('*.mem')):
        stem = mem.stem
        logdir = LOGS / stem
        entry = {'program': stem, 'pass': False}
        try:
            exp = expected_from_mem(mem)
            wb_text = (logdir / 'writeback.out').read_text(encoding='utf-8')
            mem_text = (logdir / 'memory.out').read_text(encoding='utf-8')
            metrics = json.loads((logdir / 'metrics.json').read_text(encoding='utf-8'))
            got_trace = parse_writeback(wb_text)
            got_memory = parse_memory(mem_text)
            checks = {
                'trace_match': got_trace == exp['trace'],
                'terminal_match': metrics.get('terminal_status') == exp['terminal_status'],
                'instructions_match': metrics.get('instructions') == exp['instructions'],
                'memory_match': got_memory == exp['memory'],
                'cycles_valid': isinstance(metrics.get('cycles'), int) and metrics['cycles'] > 0,
            }
            entry.update(checks)
            entry['expected_terminal'] = exp['terminal_status']
            entry['got_terminal'] = metrics.get('terminal_status')
            entry['expected_instructions'] = exp['instructions']
            entry['got_instructions'] = metrics.get('instructions')
            entry['cycles'] = metrics.get('cycles')
            entry['expected_trace_len'] = len(exp['trace'])
            entry['got_trace_len'] = len(got_trace)
            entry['expected_memory_records'] = len(exp['memory'])
            entry['got_memory_records'] = len(got_memory)
            entry['expected_trace_text_identical'] = (wb_text == render_trace(exp['trace']))
            if all(checks.values()):
                entry['pass'] = True
            else:
                all_pass = False
                if not checks['trace_match']:
                    exp_lines = [repr(x) + '\n' for x in exp['trace']]
                    got_lines = [repr(x) + '\n' for x in got_trace]
                    entry['trace_diff'] = ''.join(difflib.unified_diff(
                        exp_lines, got_lines, fromfile='isa_ref', tofile='dut'))
                if not checks['memory_match']:
                    exp_lines = [repr(x) + '\n' for x in exp['memory']]
                    got_lines = [repr(x) + '\n' for x in got_memory]
                    entry['memory_diff'] = ''.join(difflib.unified_diff(
                        exp_lines, got_lines, fromfile='isa_ref', tofile='dut'))
            print('[%s] %-24s trace=%s terminal=%s(%s) insts=%s(%s) mem=%s cycles=%s' % (
                'PASS' if entry['pass'] else 'FAIL', stem,
                'OK' if checks['trace_match'] else 'DIFF',
                metrics.get('terminal_status'), exp['terminal_status'],
                metrics.get('instructions'), exp['instructions'],
                'OK' if checks['memory_match'] else 'DIFF',
                metrics.get('cycles')))
            if not entry['pass']:
                print(entry.get('trace_diff', ''))
                print(entry.get('memory_diff', ''))
        except Exception as exc:
            all_pass = False
            entry['error'] = repr(exc)
            print('[ERROR] %-24s %s' % (stem, exc))
        results.append(entry)
    summary = {
        'program_count': len(results),
        'passed': sum(1 for r in results if r['pass']),
        'failed': sum(1 for r in results if not r['pass']),
        'all_passed': all_pass,
        'results': results,
    }
    (ROOT / 'verify_results.json').write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print('TOTAL: %d/%d passed' % (summary['passed'], summary['program_count']))
    return 0 if all_pass else 1


if __name__ == '__main__':
    raise SystemExit(main())
