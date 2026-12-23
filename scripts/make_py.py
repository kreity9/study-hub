"""Put the hand-written lessons in scripts/py_modules/mN.py into src/py.content.json and src/py.activities.json.
Every program is run in real Python here, so the outputs and error messages on the page are real.
Usage: python3 scripts/make_py.py"""
import importlib.util, json, os
from pyrun import run, graded
D = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(D, "..", "src")
def must(code, what, stdin=""):
    o, e = run(code, stdin)
    if e: raise SystemExit("%s broke:\n%s\n%s" % (what, code, e))
    return o
def story(sc, where):
    """Run the program in every decision, and check that only the marked choice reaches the goal."""
    for k, x in enumerate(sc["steps"]):
        w = "%s decision %d" % (where, k + 1)
        if x.get("code"):
            o, e = run(x["code"], x.get("stdin", "")); x["output"], x["error"] = o, e.split("\n")[-1] if e else ""
            if bool(e) != bool(x.pop("breaks", False)): raise SystemExit("%s: breaks or not? %s" % (w, e or o))
        t = x.pop("check", None)
        if x.get("codeopts") and not t: raise SystemExit(w + ": code choices need a check")
        for i, op in enumerate(x["options"] if t else []):
            r = op.pop("run", None)   # run = the code behind a choice written in words
            code = r if r and "\n" in r else t["code"].replace("@@", r or op["t"])
            ok, why = graded(code, t["tests"], t.get("stdin", ""))
            if ok != (i == x["answer"]): raise SystemExit("%s: choice %r passes=%s (%s)\n%s" % (w, op["t"], ok, why, code))
    return sc
def main():
    cp, ap = os.path.join(SRC, "py.content.json"), os.path.join(SRC, "py.activities.json")
    C, A = json.load(open(cp)), json.load(open(ap))
    for m in C["modules"]:
        f = os.path.join(D, "py_modules", "m%s.py" % m["id"])
        if not os.path.exists(f): continue
        s = importlib.util.spec_from_file_location("mod", f); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
        for c in M.LESSON:
            for x in c["examples"]:   # breaks=True: this example is meant to stop with an error
                o, e = run(x["code"], x.get("stdin", "")); x["output"] = o
                if bool(e) != bool(x.pop("breaks", False)): raise SystemExit("%s: example breaks or not?\n%s\n%s" % (c["id"], x["code"], e))
                if e: x["error"] = e.split("\n")[-1]
            w = c["mistake"]; o, e = run(w["code"], w.get("stdin", ""))
            w["error"] = e.split("\n")[-1] if e else (o or "(nothing)")
            w["silent"] = not e; w["output"] = must(w["fix"], c["id"] + " fix", w.get("stdin", "")) or ""
        for x in M.ACT["predict"]["items"]: x["output"] = must(x["code"], "predict", x.get("stdin", ""))
        m.update(goals=M.GOALS, lesson=M.LESSON, quiz=M.QUIZ); m["exercise"].update(M.EXERCISE)
        if getattr(M, "MINUTES", None): m["minutes"] = M.MINUTES
        if getattr(M, "STORY", None): m["scenario"] = story(M.STORY, "module %s" % m["id"])
        if getattr(M, "PICTURE", None): m["picture"] = M.PICTURE
        A[str(m["id"])] = {**dict(match=A[str(m["id"])]["match"]), **M.ACT}
        print("module", m["id"], ":", len(M.LESSON), "ideas,", sum(len(c["examples"]) for c in M.LESSON), "examples,", len(M.QUIZ), "quiz questions")
    json.dump(C, open(cp, "w"), ensure_ascii=False, indent=1); json.dump(A, open(ap, "w"), ensure_ascii=False, indent=1)
main()
