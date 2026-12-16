import json, os, subprocess, sys, tempfile

PY = "/usr/local/bin/python3"
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src", "py.content.json")
print("loading", os.path.abspath(SRC))
data = json.load(open(SRC, encoding="utf-8"))
problems = []


def run(code, cwd):
    p = subprocess.run([PY, "-I", "-c", code], cwd=cwd, capture_output=True, text=True, timeout=30)
    return p.returncode, p.stdout, p.stderr


assert sum(m["minutes"] for m in data["modules"]) == 225, "minutes must total 225"
assert len(data["modules"]) == 8

for m in data["modules"]:
    mid = m["id"]
    tag = f"Module {mid}"
    if not 4 <= len(m["lesson"]) <= 6:
        problems.append(f"{tag}: lesson sections = {len(m['lesson'])}")
    if len(m["quiz"]) != 4:
        problems.append(f"{tag}: quiz count {len(m['quiz'])}")
    answers = [q["answer"] for q in m["quiz"]]
    print(tag, "quiz answers", answers)
    with tempfile.TemporaryDirectory() as d:
        # lesson code with expected output
        for s in m["lesson"]:
            if s.get("code") and s.get("output") is not None:
                rc, out, err = run(s["code"], d)
                if rc != 0 or out.strip() != s["output"].strip():
                    problems.append(f"{tag} lesson '{s['heading']}': output mismatch\n got {out!r}\n want {s['output']!r}\n {err[-200:]}")
        # quiz
        for q in m["quiz"]:
            if not (0 <= q["answer"] < len(q["options"]) == 4):
                problems.append(f"{tag} quiz bad answer index: {q['q']}")
                continue
            if q.get("code"):
                rc, out, err = run(q["code"], d)
                got = out.strip().replace("\n", ", ")
                if rc != 0 or got != q["options"][q["answer"]]:
                    problems.append(f"{tag} quiz code mismatch: real output {got!r} vs marked {q['options'][q['answer']]!r} ({err[-100:]})")
                if got in [o for i, o in enumerate(q["options"]) if i != q["answer"]]:
                    problems.append(f"{tag} quiz: duplicate correct option")
    # exercise
    ex = m["exercise"]
    with tempfile.TemporaryDirectory() as d:
        rc, out, err = run(ex["solution"] + "\n" + ex["tests"], d)
        if rc != 0 or not out.strip().endswith("PASS"):
            problems.append(f"{tag} SOLUTION fails tests:\n{out}\n{err[-500:]}")
        else:
            print(tag, "solution PASS")
    with tempfile.TemporaryDirectory() as d:
        rc, out, err = run(ex["starter"] + "\n" + ex["tests"], d)
        if rc == 0 and "PASS" in out:
            problems.append(f"{tag} STARTER already passes tests")
        else:
            last = (err.strip().splitlines() or ["?"])[-1]
            print(tag, "starter fails as expected:", last[:90])

if problems:
    print("\nPROBLEMS:")
    for p in problems:
        print("-", p)
    sys.exit(1)
print("\nALL 8 MODULES VERIFIED")
