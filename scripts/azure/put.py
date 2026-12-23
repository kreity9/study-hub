"""Writes one whole Azure module into src/: lesson, picture, tries, quiz, activities, story, and the two check lists. Used by scripts/azure/mN.py.
Kept from the old module: title, minutes, area, the widget with its data, the recap and the sources."""
import importlib.util
import json
from pathlib import Path
_s = importlib.util.spec_from_file_location('ai_put', Path(__file__).resolve().parents[1] / 'ai' / 'put.py')
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
opts, report = _m.opts, _m.report   # same fairness print-out as the AI course
SRC, HERE = Path(__file__).resolve().parents[2] / 'src', Path(__file__).resolve().parents[1]
V, N = 'VERIFIED', 'NOT CONFIRMED'



def old(n, i, cap=None):
    """The diagram of the old lesson part (counted from 0), taken from the backup branch."""
    import subprocess
    d = json.loads(subprocess.run(['git', 'show', 'checkpoint-1222-before-scenarios:src/azure.content.json'], cwd=SRC, check=True, capture_output=True, text=True).stdout)
    s = d['modules'][n - 1]['lesson'][i]
    return dict(kind='svg', svg=s['figure'], **({'cap': cap or s.get('caption')} if cap or s.get('caption') else {}))


def part(id, heading, label, idea, terms, picture, example, mistake, turn, cue, notes=(), toy=None, fig=None):
    c = dict(id=id, heading=heading, label=label, idea=idea, terms=[list(t) for t in terms], picture=picture)
    if notes: c['notes'] = [list(n) for n in notes]
    if fig: c['fig'] = fig
    c['example'] = example
    if toy: c['toy'] = toy
    c['mistake'] = dict(wrong=mistake[0], right=mistake[1])
    c['turn'] = dict(q=turn[0], options=opts(turn[1]), answer=turn[2])
    c['cue'] = cue
    return c


def module(n, picture, lesson, tries, quiz, match, sort, decide, story, facts, taught, goals=None, recap=None):
    P, A = SRC / 'azure.content.json', SRC / 'azure.activities.json'
    raw, arw = P.read_text(), A.read_text()
    d, a = json.loads(raw), json.loads(arw)
    m = d['modules'][n - 1]
    assert m['id'] == n and len(story['steps']) == 5 and len(quiz) == 10 and len(tries) == 3
    if goals: m['goals'] = goals
    if recap: m['recap'].update(recap)
    m['picture'] = {'src': f'img/pic/azure-{n}.webp', 'alt': picture[0], 'text': picture[1]}
    m['lesson'], m['widget']['tries'] = lesson, tries
    m['quiz'] = [dict(q=q, options=o, answer=k, why=w) for q, o, k, w in quiz]
    m['scenario'] = dict(title=story['title'], setup=story['setup'], needs=story['needs'], picture={'src': f'img/pic/azure-{n}-story.webp', 'alt': story['alt']},
                         steps=[dict(happened=h, see=see, need=need, ask=ask, options=opts(o), answer=k) for h, see, need, ask, o, k in story['steps']], end=story['end'])
    act = dict(match=dict(title=match[0], intro=match[1], pairs=[list(p) for p in match[2]]),
               sort=dict(title=sort[0], intro=sort[1], groups=sort[2], items=[dict(t=t, g=g, why=w) for t, g, w in sort[3]]),
               decide=dict(title=decide[0], intro=decide[1], items=[dict(q=q, options=opts(o), answer=k) for q, o, k in decide[2]]))
    a[str(n)] = act
    ind = lambda s: None if '\n' not in s.strip() else len(s.split('\n')[1]) - len(s.split('\n')[1].lstrip())
    P.write_text(json.dumps(d, ensure_ascii=False, indent=ind(raw)) + ('\n' if raw.endswith('\n') else ''))
    A.write_text(json.dumps(a, ensure_ascii=False, indent=ind(arw)) + ('\n' if arw.endswith('\n') else ''))
    (HERE / 'facts' / f'azure-{n}.json').write_text(json.dumps(facts, ensure_ascii=False, indent=0))
    (HERE / 'facts' / f'azure-{n}-taught.json').write_text(json.dumps(taught, ensure_ascii=False, indent=1))
    report(m, act)
