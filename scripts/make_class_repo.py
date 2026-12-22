"""Build the Python class repo from the same exercises the Study Hub uses.
Usage: python3 scripts/make_class_repo.py [folder] [github-name]
Never overwrites an exercise.py that already exists, so Davon's work is safe."""
import json, os, shutil, sys
D = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(D, "class_repo")
out = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/python-class"); owner = sys.argv[2] if len(sys.argv) > 2 else "kreity9"
C = json.load(open(os.path.join(D, "..", "src", "py.content.json"), encoding="utf-8"))
def put(path, text, keep=False):
    p = os.path.join(out, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    if keep and os.path.exists(p): print("kept", path); return
    open(p, "w", encoding="utf-8").write(text)
tests, rows = {}, []
for m in C["modules"]:
    x = m["exercise"]
    if not x.get("steps"): continue          # only modules that have the new lessons
    n = str(m["id"]); d = f"module-{m['id']:02d}"
    head = [f"Module {n}: {x['title']}", "", x["intro"], ""] + [f"{i}. {s}" for i, s in enumerate(x["steps"], 1)] + ["", f"Test it:     python check.py {n}", "Hand it in:  commit, then push"]
    start = "\n".join(("# " + l).rstrip() for l in head) + "\n\n" + x["starter"]
    put(d + "/exercise.py", start, keep=True)
    tests[n] = {"title": x["title"], "tests": x["tests"], "starter": start, "stdin": x.get("stdin", "")}
    rows.append(f"| [{n}. {m['title']}]({d}/exercise.py) | {x['title']} |")
put("grader/tests.json", json.dumps(tests, indent=1, ensure_ascii=False))
put(".github/workflows/grade.yml", open(os.path.join(T, "grade.yml")).read())
put("check.py", open(os.path.join(T, "check.py")).read())
put("README.md", open(os.path.join(T, "README.md")).read().replace("{OWNER}", owner).replace("{ROWS}", "\n".join(rows)))
put(".gitignore", "__pycache__/\nresults.json\n.venv/\n.env\n.claude-flow/\n")
put(".devcontainer/devcontainer.json", json.dumps({"name": "Python class", "image": "mcr.microsoft.com/devcontainers/python:3", "customizations": {"vscode": {"extensions": ["ms-python.python"]}, "codespaces": {"openFiles": ["README.md", "module-01/exercise.py"]}}}, indent=2) + "\n")
print("built", out, "modules", ", ".join(tests))
