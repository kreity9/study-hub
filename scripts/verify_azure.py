#!/usr/bin/env python3
"""Checks src/azure.content.json + azure.activities.json (structure, labels, SVGs, widget data, activities,
and that the VNet puzzle is solvable with NSG rules). Prints PASS or FAILED with reasons."""
import json, os, re, sys, xml.etree.ElementTree as ET
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src')
errs = []
e = errs.append
c = json.load(open(os.path.join(D, 'azure.content.json')))
a = json.load(open(os.path.join(D, 'azure.activities.json')))
TYPES = {1: 'sorter', 2: 'zonepicker', 3: 'clubpicker', 4: 'vnetbuilder', 5: 'redundancy', 6: 'rbacscope', 7: 'costest', 8: 'namematch'}
LABELS = {'VERIFIED', 'REPORTED', 'NOT CONFIRMED'}
mods = c['modules']
if [m['id'] for m in mods] != list(range(1, 9)): e('module ids must be 1..8')
if sum(m['minutes'] for m in mods) != 240: e('minutes != 240')
if not c['research']['sources'] or any(s['label'] not in ('VERIFIED', 'REPORTED') or not s['url'].startswith('https://') for s in c['research']['sources']): e('bad sources')
if not c.get('unverified_notes'): e('no NOT CONFIRMED notes')
if len(c['checklist']['items']) < 8: e('checklist too short')


def nsg_eval(rules, pk):
    DEF = [(65000, 'VirtualNetwork', 'any', 'Allow'), (65001, 'AzureLoadBalancer', 'any', 'Allow'), (65500, 'Any', 'any', 'Deny')]
    for p, src, port, act in sorted(rules + DEF):
        if (src == 'Any' or src == pk['from'] or (src == 'VirtualNetwork' and pk['from'] != 'Internet')) and (port == 'any' or str(port) == str(pk['port'])):
            return act


for m in mods:
    i, p = m['id'], f"M{m['id']}: "
    for k in ('title', 'area', 'goals', 'lesson', 'widget', 'scenario', 'quiz', 'recap'):
        if not m.get(k): e(p + 'missing ' + k)
    if not 4 <= len(m['lesson']) <= 6: e(p + 'lesson count')
    if not any(s.get('figure') or s.get('table') for s in m['lesson']): e(p + 'no figure or table')
    for s in m['lesson']:
        if s.get('label') not in LABELS: e(p + f"section without label: {s['heading']}")
        n = len(re.findall(r'[.!?](\s|$)', s['text']))
        if n > 6: e(p + f"long section {s['heading']} ({n} sentences)")
        if s.get('figure'):
            try:
                r = ET.fromstring(s['figure'])
                if r.get('viewBox') != '0 0 600 260' or '<script' in s['figure']: e(p + 'svg viewBox/script')
                if any(t.get('font-size') and int(t.get('font-size')) < 16 for t in r.iter()): e(p + 'svg font < 16')
            except Exception as x: e(p + f'svg parse {x}')
    if len(m['quiz']) != 4: e(p + 'quiz count')
    for q in m['quiz']:
        if len(q['options']) != 4 or not 0 <= q['answer'] < 4 or not q.get('why'): e(p + 'quiz item')
    if len({q['answer'] for q in m['quiz']}) < 3: e(p + 'quiz answers not varied')
    if len(m['scenario']['steps']) != 3: e(p + 'scenario steps')
    for st in m['scenario']['steps']:
        if len(st['options']) != 3 or sum(o['best'] for o in st['options']) != 1: e(p + 'scenario best')
    r = m['recap']
    if len(r['points']) < 4 or len(r['terms']) < 3 or not r['golf']: e(p + 'recap')
    w, d = m['widget'], m['widget']['data']
    if w['type'] != TYPES[i]: e(p + f"widget {w['type']}"); continue
    t = w['type']
    if t == 'sorter':
        if any(len(x['a']) != len(d['types']) or any(v not in ('You', 'Shared', 'Microsoft') for v in x['a']) for x in d['rows']): e(p + 'sorter rows')
    elif t == 'zonepicker':
        for x in d['designs']:
            if not x['copies'] or any(rg not in ('A', 'B') or z not in (1, 2, 3) for rg, z in x['copies']): e(p + 'zone copies')
    elif t == 'clubpicker':
        ids = {x['id'] for x in d['clubs']}
        if any(s['best'] not in ids for s in d['shots']) or len(d['shots']) < 5: e(p + 'club shots')
    elif t == 'vnetbuilder':
        if len(d['packets']) != 5: e(p + '5 packets')
        # solvable? try the intended 2-rule solution using only offered sources/ports
        sol = {'web': [(100, 'Internet', 443, 'Allow')], 'db': [(100, 'web-subnet', 22, 'Deny')]}
        if 'web-subnet' not in d['sources'] or 22 not in [x[0] for x in d['ports']]: e(p + 'solution needs web-subnet source and port 22')
        bad = [pk for pk in d['packets'] if nsg_eval(sol[pk['to']], pk) != pk['want']]
        if bad: e(p + f'vnet puzzle not solvable: {bad}')
        if all(nsg_eval([], pk) == pk['want'] for pk in d['packets']): e(p + 'puzzle already solved with defaults')
    elif t == 'redundancy':
        evs = {x['id'] for x in d['events']}
        for o in d['options']:
            if set(o['result']) != evs: e(p + f"redundancy results {o['id']}")
    elif t == 'rbacscope':
        if len(d['qs']) < 5 or not any(q['yes'] for q in d['qs']) or all(q['yes'] for q in d['qs']): e(p + 'rbac qs mix')
    elif t == 'costest':
        if any(x['unit'] not in ('hour', 'GB') for x in d['lines']): e(p + 'cost units')
    elif t == 'namematch':
        for x in d['pairs']:
            if len(x['wrong']) != 3 or x['az'] in x['wrong']: e(p + f"namematch {x['aws']}")
    A = a.get(str(i))
    if not A: e(p + 'no activities'); continue
    if len(A['match']['pairs']) != 6: e(p + 'match pairs')
    if not 4 <= len(A['order']['steps']) <= 6: e(p + 'order steps')
    if len(A['fill']['items']) != 3 or any(' ' in str(x['answer']).strip() for x in A['fill']['items']): e(p + 'fill items')
for f in ('azure.js', 'azure.widgets.js'):
    n = sum(1 for _ in open(os.path.join(D, f)))
    if n > 500: e(f'{f} has {n} lines (> 500)')
print('FAILED' if errs else 'PASS')
for x in errs: print(' -', x)
sys.exit(1 if errs else 0)
