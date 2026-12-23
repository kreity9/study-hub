"""Puts one AI module's new story, quiz choices, turns and activity choices into src/. Used by scripts/ai/mN.py.
Lengths are checked here so a long right answer can't slip in."""
import json
from pathlib import Path
SRC = Path(__file__).resolve().parents[2] / 'src'
HERE = Path(__file__).resolve().parents[1]


def opts(rows): return [{'t': t, 'why': w} for t, w in rows]


def put(n, story, quiz, turns, decide, taught, match=None, sort=None):
    P, A, T = SRC / 'llm.content.json', SRC / 'llm.activities.json', HERE / 'facts' / f'llm-{n}-taught.json'
    raw, arw = P.read_text(), A.read_text()
    d, a, t = json.loads(raw), json.loads(arw), json.loads(T.read_text())
    m, act = d['modules'][n - 1], a[str(n)]
    assert m['id'] == n and len(story['steps']) == 5
    st = {k: story[k] for k in ('title', 'setup', 'needs')}
    st['picture'] = {'src': f'img/pic/llm-{n}-story.webp', 'alt': story['alt']}
    st['view'] = 'street' if story.get('view') else None
    if not st['view']: del st['view']
    st['steps'] = [{'happened': h, 'see': see, 'need': need, 'ask': ask, 'options': opts(o), 'answer': k} for h, see, need, ask, o, k in story['steps']]
    st['end'] = story['end']
    m['scenario'] = st
    for i, v in quiz.items():
        q = m['quiz'][i]
        if 'q' in v: q['q'] = v['q']
        if 'o' in v: q['options'] = v['o']
        if 'a' in v: q['answer'] = v['a']
        if 'why' in v: q['why'] = v['why']
        assert len(q['options']) == 4
    for i, v in turns.items():
        u = m['lesson'][i]['turn']
        if 'q' in v: u['q'] = v['q']
        u['options'] = opts(v['o']); u['answer'] = v['a']
    for i, v in decide.items():
        u = act['decide']['items'][i]
        if 'q' in v: u['q'] = v['q']
        u['options'] = opts(v['o']); u['answer'] = v['a']
    for i, v in (match or {}).items(): act['match']['pairs'][i] = v
    for i, v in (sort or {}).items(): act['sort']['items'][i] = v
    t['scenario'] = taught
    ind = lambda s: None if '\n' not in s.strip() else len(s.split('\n')[1]) - len(s.split('\n')[1].lstrip())
    P.write_text(json.dumps(d, ensure_ascii=False, indent=ind(raw)) + ('\n' if raw.endswith('\n') else ''))
    A.write_text(json.dumps(a, ensure_ascii=False, indent=ind(arw)) + ('\n' if arw.endswith('\n') else ''))
    T.write_text(json.dumps(t, ensure_ascii=False, indent=1))
    report(m, act)


def report(m, act):
    """every question: is the right answer clearly longer or shorter than the rest?"""
    for kind, rows in (('story', [([o['t'] for o in s['options']], s['answer']) for s in m['scenario']['steps']]),
                       ('quiz', [(q['options'], q['answer']) for q in m['quiz']]),
                       ('turn', [([o['t'] for o in c['turn']['options']], c['turn']['answer']) for c in m['lesson']]),
                       ('decide', [([o['t'] for o in i['options']], i['answer']) for i in act['decide']['items']])):
        L = [[len(x) for x in o] for o, a in rows]
        big = [l[a] == max(l) and l.count(max(l)) == 1 for l, (o, a) in zip(L, rows)]
        small = [l[a] == min(l) and l.count(min(l)) == 1 for l, (o, a) in zip(L, rows)]
        wide = [(i + 1, l) for i, l in enumerate(L) if max(l) > (1.25 if kind == 'story' else 1.45) * min(l) and max(l) - min(l) > 6]
        print(f"{kind:7}longest {sum(big)}/{len(rows)} shortest {sum(small)}/{len(rows)} places {[a for o, a in rows]} uneven {wide}")
