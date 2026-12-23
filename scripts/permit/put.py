"""Writes one whole Permit module into src/: lesson, picture, quiz, activities, story, and the check lists. Used by scripts/permit/mN.py.
Kept from the old module: title, minutes and goals. Permit modules have no widget. Quiz questions keep the handbook section they come from."""
import importlib.util
import json
from pathlib import Path
_s = importlib.util.spec_from_file_location('ai_put', Path(__file__).resolve().parents[1] / 'ai' / 'put.py')
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
opts, report = _m.opts, _m.report
SRC, HERE = Path(__file__).resolve().parents[2] / 'src', Path(__file__).resolve().parents[1]


def signs(*rows, cap=None):
    return dict(kind='signs', rows=[list(r) for r in rows], **({'cap': cap} if cap else {}))


def road(v, cap=None):
    return dict(kind='road', v=v, **({'cap': cap} if cap else {}))


def table(head, *rows, cap=None):
    return dict(kind='table', head=list(head), rows=[list(r) for r in rows], **({'cap': cap} if cap else {}))


def part(id, heading, idea, terms, picture, example, mistake, turn, cue, notes=(), toy=None, fig=None):
    c = dict(id=id, heading=heading, idea=idea, terms=[list(t) for t in terms], picture=picture)
    if notes: c['notes'] = [list(n) for n in notes]
    if fig: c['fig'] = fig
    c['example'] = example if isinstance(example, dict) else dict(say=example[0], after=example[1])
    if toy: c['toy'] = toy
    c['mistake'] = dict(wrong=mistake[0], right=mistake[1])
    c['turn'] = dict(q=turn[0], options=opts(turn[1]), answer=turn[2])
    c['cue'] = cue
    return c


def module(n, picture, lesson, quiz, match, sort, decide, story, facts, taught):
    P, A = SRC / 'permit.content.json', SRC / 'permit.activities.json'
    d, a = json.loads(P.read_text()), json.loads(A.read_text())
    m = d['modules'][n - 1]
    assert m['id'] == n and len(story['steps']) == 5 and len(quiz) == 10
    m['picture'] = {'src': f'img/pic/permit-{n}.webp', 'alt': picture[0], 'text': picture[1]}
    m['lesson'] = lesson
    m['quiz'] = [dict(q=q, options=list(o), answer=k, why=w, ref=r) for q, o, k, w, r in quiz]
    m['scenario'] = dict(title=story['title'], setup=story['setup'], needs=story['needs'], picture={'src': f'img/pic/permit-{n}-story.webp', 'alt': story['alt']},
                         steps=[dict(happened=h, see=see, need=need, ask=ask, options=opts(o), answer=k) for h, see, need, ask, o, k in story['steps']], end=story['end'])
    act = dict(match=dict(title=match[0], intro=match[1], pairs=[list(p) for p in match[2]]),
               sort=dict(title=sort[0], intro=sort[1], groups=sort[2], items=[dict(t=t, g=g, why=w) for t, g, w in sort[3]]),
               decide=dict(title=decide[0], intro=decide[1], items=[dict(q=q, options=opts(o), answer=k) for q, o, k in decide[2]]))
    a[str(n)] = act
    P.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    A.write_text(json.dumps(a, ensure_ascii=False, indent=1))
    (HERE / 'facts' / f'permit-{n}.json').write_text(json.dumps([list(f) for f in facts], ensure_ascii=False, indent=1))
    (HERE / 'facts' / f'permit-{n}-taught.json').write_text(json.dumps(taught, ensure_ascii=False, indent=1))
    report(m, act)
