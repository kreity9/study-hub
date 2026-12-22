#!/usr/bin/env python3
"""Counts how often the right answer can be guessed from its length, for every question in the Study Hub.
  python3 scripts/fair.py            every course
  python3 scripts/fair.py --ref X    the same count on an older git version (branch, tag or commit)
  python3 scripts/fair.py llm 3      list every question of one module with its length rank
Guessing the longest answer should work about 1 time in 4 with four choices, 1 in 3 with three."""
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ref = None
args = sys.argv[1:]
if '--ref' in args:
    i = args.index('--ref'); ref = args[i + 1]; del args[i:i + 2]


def load(name):
    if ref:
        r = subprocess.run(['git', 'show', f'{ref}:src/{name}'], cwd=ROOT, capture_output=True, text=True)
        return json.loads(r.stdout) if r.returncode == 0 else None
    p = ROOT / 'src' / name
    return json.loads(p.read_text()) if p.exists() else None


def groups():
    """yield course, module, kind, question, [option texts], right index, [feedback texts]"""
    for c in ('llm', 'azure', 'permit', 'py'):
        d, act = load(f'{c}.content.json'), load(f'{c}.activities.json') or {}
        for m in d['modules']:
            for q in m.get('quiz', []):
                yield c, m['id'], 'quiz', q['q'], q['options'], q['answer'], [q.get('why', '')]
            les = m.get('lesson')
            for s in les if isinstance(les, list) else []:
                if (s.get('turn') or {}).get('options'):
                    u = s['turn']; yield c, m['id'], 'turn', u['q'], [o['t'] for o in u['options']], u['answer'], [o['why'] for o in u['options']]
            for st in (m.get('scenario') or {}).get('steps', []):
                o = st['options']
                if 'answer' in st:
                    yield c, m['id'], 'scenario', st.get('ask', ''), [x['t'] for x in o], st['answer'], [x['why'] for x in o]
                else:
                    yield c, m['id'], 'scenario', st['situation'], [x['text'] for x in o], next(i for i, x in enumerate(o) if x['best']), [x['feedback'] for x in o]
            for k, a in (act.get(str(m['id'])) or {}).items():
                for it in (a.get('items', []) if isinstance(a, dict) else []):
                    if isinstance(it, dict) and it.get('options') and isinstance(it.get('answer'), int):
                        o = it['options']; yield c, m['id'], 'activity', it.get('q', ''), [x['t'] if isinstance(x, dict) else x for x in o], it['answer'], [x.get('why', '') for x in o if isinstance(x, dict)]
        for q in d.get('pool', []) if c == 'permit' else []:
            yield c, 'test', 'practice test', q['q'], q['options'], q['answer'], [q.get('why', '')]


POS = re.compile(r'\b(all|none|both|neither) of the (above|below|other)|\b(above|below)\b answers?|\b(first|second|third|last|other) (one|option|choice|answer)\b|\b(option|answer|choice) [A-D1-4]\b|\bA and [BC]\b', re.I)
TELL = re.compile(r'\b(always|never|only|every|all|nothing|anything)\b', re.I)

if __name__ == '__main__':
    rows = list(groups())
    if len(args) == 2:
        for c, mid, kind, q, o, a, fb in rows:
            if c == args[0] and str(mid) == args[1]:
                L = [len(x) for x in o]
                print(f"{kind:9} right {L[a]:3} of {sorted(L)}  {'LONGEST' if L[a] == max(L) and L.count(L[a]) == 1 else 'shortest' if L[a] == min(L) and L.count(L[a]) == 1 else 'middle'}  {q[:60]}")
        sys.exit()
    T = {}
    for c, mid, kind, q, o, a, fb in rows:
        L = [len(x) for x in o]
        t = T.setdefault((c, kind), [0] * 7)
        t[0] += 1; t[1] += L[a] == max(L) and L.count(L[a]) == 1; t[2] += L[a] == min(L) and L.count(L[a]) == 1
        t[3] += 1 / len(o); t[4] += max(L) / max(1, min(L))
        t[5] += bool(TELL.search(' '.join(x for i, x in enumerate(o) if i != a))) and not TELL.search(o[a]); t[6] += bool(TELL.search(o[a]))
    print(f"{'course':7} {'type':14} {'n':>4} {'longest':>8} {'shortest':>9} {'chance':>7} {'long/short':>11}")
    for (c, k), t in T.items():
        print(f"{c:7} {k:14} {t[0]:4} {t[1]:4} {100 * t[1] / t[0]:3.0f}% {t[2]:4} {100 * t[2] / t[0]:3.0f}% {100 * t[3] / t[0]:6.0f}% {t[4] / t[0]:10.1f}x")
    bad = [(c, mid, kind, x) for c, mid, kind, q, o, a, fb in rows for x in o + fb if POS.search(x)]
    print(f"\nwords that depend on the order of the choices: {len(bad)}")
    for b in bad:
        print('  ', b[0], b[1], b[2], '|', b[3][:150])
