import json

def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)

v = load('results/verify/vcs_final/lab2_1/summary.json')
x = load('results/verify/cleanroom21_final/summary.json')
b = load('results/lab2_1/sim_pipe-fwd/summary.json')
print('simulator:', v.get('simulator'), '| xrun ref:', x.get('simulator'))
print('created_utc:', v.get('created_utc'))
print('run_directory:', v.get('run_directory'))
for k in ['test_count', 'full_suite', 'all_passed', 'all_cases_passed', 'eligible_for_comparison']:
    print(k, (v.get(k), x.get(k), v.get(k) == x.get(k)))
print('mean_cpi vcs  :', repr(v['mean_cpi']))
print('mean_cpi xrun :', repr(x['mean_cpi']))
print('mean_cpi baseline:', repr(b['mean_cpi']))
print('mean_cpi exact match vcs==xrun:', v['mean_cpi'] == x['mean_cpi'], '| vcs==baseline:', v['mean_cpi'] == b['mean_cpi'])
print('selected_cases identical:', v['selected_cases'] == x['selected_cases'], len(v['selected_cases']))
fields = ['status', 'passed', 'cycles', 'instructions', 'cpi', 'terminal_status', 'expected_terminal_status', 'error']
vc = {c['case']: c for c in v['cases']}
xc = {c['case']: c for c in x['cases']}
print('cases count vcs/xrun:', len(vc), len(xc), 'same set:', set(vc) == set(xc),
      'same order:', [c['case'] for c in v['cases']] == [c['case'] for c in x['cases']])
mism = 0
for name in xc:
    for f in fields:
        if vc[name].get(f) != xc[name].get(f):
            mism += 1
            print('MISMATCH', name, f, vc[name].get(f), xc[name].get(f))
print('per-case field mismatches:', mism)
for k in ['rtl_fingerprint', 'input_files', 'validation_fingerprint', 'validation_inputs', 'schema_version']:
    print(k, 'identical:', v.get(k) == x.get(k))
mc = sum(c['cpi'] for c in v['cases']) / len(v['cases'])
print('recomputed mean CPI:', repr(mc), 'equals mean_cpi:', mc == v['mean_cpi'])
for k in sorted(set(v.keys()) | set(b.keys())):
    if v.get(k) != b.get(k):
        print('diff vs baseline key:', k)
