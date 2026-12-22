"""Run everything on the Python pages in real Python and report anything that is not true.
Usage: python3 scripts/verify_py.py"""
import json, os, re, subprocess, sys, tempfile
PY = "/usr/local/bin/python3"
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, "..", "src")
C = json.load(open(os.path.join(SRC, "py.content.json"), encoding="utf-8"))
A = json.load(open(os.path.join(SRC, "py.activities.json"), encoding="utf-8"))
ROLL = "--strict" in sys.argv      # every module must have the new lessons, 10 questions and new activities
bad, count = [], {"programs": 0, "checks": 0, "questions": 0}


def run(code, stdin=""):
    count["programs"] += 1
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "program.py"), "w").write(code)
        p = subprocess.run([PY, "-I", "program.py"], cwd=d, input=stdin, capture_output=True, text=True, timeout=30)
    return p.stdout.rstrip("\n"), p.stderr.strip()


def graded(code, tests, stdin=""):
    """Same rules as the page: run the code, then the checks with __out__ and __src__."""
    count["checks"] += 1
    boot = f"""
import builtins, io, contextlib
src, tests, lines = {code!r}, {tests!r}, {stdin.split(chr(10)) if stdin else []!r}
buf = io.StringIO()
def fake(p=""):
    print(p, end="")
    if lines: return lines.pop(0)
    raise EOFError("EOF when reading a line")
builtins.input = fake
ns = {{"__name__": "__main__"}}
with contextlib.redirect_stdout(buf): exec(src, ns)
ns["__out__"], ns["__src__"] = buf.getvalue(), src
exec(tests, ns)
"""
    out, err = run(boot)
    return (not err and "PASS" in out), (err.split("\n")[-1] if err else out)


def say(tag, what): bad.append(f"{tag}: {what}")


assert len(C["modules"]) == 8
for m in C["modules"]:
    t, new = f"Module {m['id']}", bool(m["lesson"][0].get("examples"))
    if ROLL and not new: say(t, "still has the old lesson")
    for c in m["lesson"]:
        w = f"{t} / {c['heading']}"
        if not new:
            if c.get("code") and c.get("output") is not None:
                o, e = run(c["code"])
                if e or o.strip() != c["output"].strip(): say(w, f"prints {o!r}, page says {c['output']!r} {e[-120:]}")
            continue
        if len(c["examples"]) < 3: say(w, "fewer than 3 examples")
        for x in c["examples"]:
            o, e = run(x["code"], x.get("stdin", ""))
            if e or o != x["output"]: say(w, f"example prints {o!r}, page says {x['output']!r} {e[-120:]}")
        k = c["mistake"]; o, e = run(k["code"], k.get("stdin", ""))
        if k["silent"] == bool(e): say(w, "mistake breaks/doesn't break, page says the opposite")
        if (e.split("\n")[-1] if e else o or "(nothing)") != k["error"]: say(w, "mistake message differs")
        o, e = run(k["fix"], k.get("stdin", ""))
        if e or o != k["output"]: say(w, "the fixed version does not print what the page says")
        y = c["turn"]; ok, why = graded(y["answer"], y["tests"], y.get("stdin", ""))
        if not ok: say(w, f"turn ANSWER fails: {why}")
        ok, why = graded(y["starter"], y["tests"], y.get("stdin", ""))
        if ok: say(w, "turn passes before doing anything")
    seen = set()
    for q in m["quiz"]:
        count["questions"] += 1
        w = f"{t} quiz / {q['q'][:50]}"
        if not 0 <= q["answer"] < len(q["options"]): say(w, "answer index"); continue
        if len(set(q["options"])) != len(q["options"]) or len(q["options"]) != 4: say(w, "options")
        key = q["q"] + (q.get("code") or "")
        if key in seen: say(w, "repeated question")
        seen.add(key)
        if q.get("code"):
            o, e = run(q["code"], q.get("stdin", ""))
            if q.get("breaks"):
                if not e: say(w, "says it breaks, but it runs")
            elif q.get("asks") != "other":
                g = o.strip().replace("\n", ", ")
                if e or g != q["options"][q["answer"]]: say(w, f"prints {g!r}, marked {q['options'][q['answer']]!r} {e[-100:]}")
    if (new or ROLL) and len(m["quiz"]) != 10: say(t, f"{len(m['quiz'])} quiz questions")
    if new and len({q["answer"] for q in m["quiz"]}) < 4: say(t, "right answers are never in one of the 4 spots")
    a = A[str(m["id"])]
    if new or ROLL:
        if set(a) != {"match", "predict", "fix"}: say(t, f"activities are {list(a)}")
        for x in a.get("predict", {}).get("items", []):
            o, e = run(x["code"])
            if e or o != x["output"]: say(t, f"predict prints {o!r}, page says {x['output']!r}")
        for x in a.get("fix", {}).get("items", []):
            ok, why = graded(x["solution"], x["tests"], x.get("stdin", ""))
            if not ok: say(t, f"fix ANSWER fails: {x['goal'][:40]}: {why}")
            ok, why = graded(x["code"], x["tests"], x.get("stdin", ""))
            if ok: say(t, f"broken program already passes: {x['goal'][:40]}")
    x = m["exercise"]
    ok, why = graded(x["solution"], x["tests"], x.get("stdin", ""))
    if not ok: say(t, f"exercise ANSWER fails: {why}")
    ok, why = graded(x["starter"], x["tests"], x.get("stdin", ""))
    if ok: say(t, "exercise passes before doing anything")
print(count, "new-style modules:", [m["id"] for m in C["modules"] if m["lesson"][0].get("examples")])
print("\n".join("PROBLEM  " + b for b in bad) or "ALL PYTHON CONTENT IS TRUE"); sys.exit(bool(bad))
