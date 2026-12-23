"""Extra checks for the Python course: only words and commands that were already taught, short sentences, a fair story, no copied questions, no lost facts."""
import ast, json, os, re
import checks
# What each module teaches. A program in module N may use everything from modules 1 to N.
TAUGHT = {
 1: "print str int type | Module Expr Call Name Constant Assign AugAssign BinOp Add Sub Mult Div Load Store",
 2: "input float len .upper .lower .title .strip | Subscript Slice JoinedStr FormattedValue UnaryOp USub keyword",
 3: "round | If Compare BoolOp And Or Not Eq NotEq Lt LtE Gt GtE FloorDiv Mod Pow",
 4: "range | For While Break Continue",
 5: "sum min max sorted enumerate .append .insert .remove .pop .copy .sort .split .join | List In NotIn Tuple keyword Attribute",
 6: "| FunctionDef arguments arg Return Is IsNot",
 7: ".get .items .values .keys list dict | Dict Delete Del",
 8: "open .read .write .close .randint .exists random os ValueError TypeError NameError KeyError IndexError FileNotFoundError ZeroDivisionError | With withitem Try ExceptHandler Import alias Pass",
}
QUIET = {"Load", "Store", "Attribute", "keyword"}   # parts of other things, not something you write on its own
def allowed(n):
    ok = set()
    for k in range(1, n + 1): ok |= set(TAUGHT[k].replace("|", " ").split())
    return ok
def uses(code):
    t = ast.parse(code); made = {x.id for x in ast.walk(t) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)} | {x.arg for x in ast.walk(t) if isinstance(x, ast.arg)} | {x.name for x in ast.walk(t) if isinstance(x, (ast.FunctionDef, ast.ExceptHandler)) and x.name}
    got = set()
    for x in ast.walk(t):
        k = type(x).__name__
        if isinstance(x, ast.Name):
            if x.id not in made: got.add(x.id)
        elif isinstance(x, ast.Attribute): got.add("." + x.attr)
        if k not in QUIET: got.add(k)
    return got
def text(x):
    if isinstance(x, str): return [x]
    return [t for v in (x.values() if isinstance(x, dict) else x if isinstance(x, list) else []) for t in text(v)]
STOP = set("print input what this that with from your line program shows should does which code prints would about their have into then when there them right number text python answer".split())
def big(t): return {w for w in re.findall(r"[a-z_]{4,}", t.lower())} - STOP
def module(m, a, here, strict):
    n, bad, ok = m["id"], [], allowed(m["id"])
    say = bad.append
    P = []       # (where, program) that he reads or writes
    for c in m["lesson"]:
        P += [(c["id"], x["code"]) for x in c["examples"]] + [(c["id"] + " fix", c["mistake"]["fix"]), (c["id"] + " turn", c["turn"]["answer"])]
        for s in re.split(r"(?<=[.!?:])\s+", c["idea"] + " " + (c.get("picture") or "")):
            if len(s.split()) > 24: say(f"{c['id']}: long sentence: {s[:60]}")
        k = len(re.split(r"(?<=[.!?])\s+", c["idea"]))
        if k > 7: say(f"{c['id']}: idea has {k} sentences")
    P += [("quiz", q["code"]) for q in m["quiz"] if q.get("code") and not q.get("breaks")] + [("predict", x["code"]) for x in a["predict"]["items"]] + [("fix", x["solution"]) for x in a["fix"]["items"]] + [("exercise", m["exercise"]["solution"])]
    sc = m.get("scenario")
    P += [("story", x["code"]) for x in (sc or {}).get("steps", []) if x.get("code") and not x.get("error")]
    for w, code in P:
        try: extra = uses(code) - ok
        except SyntaxError as e: say(f"{w}: cannot read: {e}"); continue
        if extra: say(f"{w}: uses things not taught yet: {sorted(extra)}  in  {code[:50]!r}")
    if sc:
        checks.errs.clear(); checks.check_story(sc, "", os.path.join(here, "..")); bad.extend(checks.errs)
        if max(sum(x["answer"] == k for x in sc["steps"]) for k in range(3)) > 3: say("story answers bunched")
    elif strict: say("no story")
    if strict and not (m.get("picture") and os.path.exists(os.path.join(here, "..", m["picture"]["src"]))): say("no picture")
    for k in range(4):
        if sum(q["answer"] == k for q in m["quiz"]) > 4: say("quiz answers bunched")
    f = os.path.join(here, "facts", f"py-{n}.json")
    if not os.path.exists(f): say("no fact list")
    else:
        L = {c["id"]: " ".join(text(c)) for c in m["lesson"]}
        for fact, part, phrase in json.load(open(f)):
            if part not in L or phrase not in L[part]: say(f"fact lost: {fact} ({part}: {phrase})")
    # the same moment or program must not come back somewhere else
    G = {"turn": [c["turn"]["task"] + " " + c["turn"]["answer"] for c in m["lesson"]], "predict": [x["code"] for x in a["predict"]["items"]], "fix": [x["goal"] + " " + x["solution"] for x in a["fix"]["items"]],
         "quiz": [q["q"] + " " + (q.get("code") or q["options"][q["answer"]]) for q in m["quiz"]], "story": [x["happened"] + " " + x["ask"] + " " + (x.get("code") or "") for x in (sc or {}).get("steps", [])],
         "exercise": [m["exercise"]["intro"] + " " + m["exercise"]["solution"]] if m["exercise"].get("intro") else []}
    FILES = set() if int(n) < 8 else {"open", "read", "write", "file", "line", "strip", "except", "filenotfounderror"}   # nearly every file program needs these
    names = list(G)
    for i, g in enumerate(names):
        for h in names[i + 1:]:
            for x in G[g]:
                for y in G[h]:
                    X, Y = big(x) - FILES, big(y) - FILES; k = len(X & Y)
                    if k >= 4 and k / min(len(X), len(Y)) >= .5: say(f"too alike, {g} and {h}: {sorted(X & Y)}")
    if strict or m["exercise"].get("steps"):
        if "input(" in m["exercise"]["solution"] and not m["exercise"].get("stdin"): say("exercise asks for input but has no starting answers")
    return bad
