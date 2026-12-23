"""Runs a program in real Python the way the page does: answers typed for input() show on the screen, like in a real terminal.
run(code, stdin) -> (what it printed, error text). graded(code, tests, stdin) -> (passed, why). Used by make_py.py and verify_py.py."""
import json, os, subprocess, tempfile
PY = "/usr/local/bin/python3"
BOOT = r'''
import sys, json, builtins, io, contextlib
J = json.load(open(sys.argv[1], encoding="utf-8")); src, tests = J["code"], J["tests"]
def answers(text):
    lines = text.split("\n") if text else []
    def ask(p=""):
        print(p, end="")
        if not lines: raise EOFError("EOF when reading a line")
        a = lines.pop(0); print(a); return a
    return ask
builtins.input = answers(J["stdin"])
if tests is None:
    exec(compile(src, "program.py", "exec"), {"__name__": "__main__"})
else:
    def go(ns):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): exec(compile(src, "program.py", "exec"), ns)
        return buf.getvalue().rstrip("\n")
    def again(typed=()):          # tests use this to run the whole program again with other answers
        old = builtins.input; builtins.input = answers("\n".join(str(t) for t in typed))
        try: return go({"__name__": "__main__"})
        finally: builtins.input = old
    ns = {"__name__": "__main__"}; ns["__out__"] = go(ns); ns["__src__"] = src; ns["__run__"] = again
    exec(compile(tests, "tests", "exec"), ns)
'''
def _go(code, tests, stdin):
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as w:
        j = os.path.join(d, "job.json"); json.dump(dict(code=code, tests=tests, stdin=stdin), open(j, "w", encoding="utf-8"))
        b = os.path.join(d, "boot.py"); open(b, "w").write(BOOT)
        try: p = subprocess.run([PY, "-I", b, j], cwd=w, input="", capture_output=True, text=True, timeout=5)
        except subprocess.TimeoutExpired: return "", "EndlessLoop: this program never stops"
    return p.stdout.rstrip("\n"), p.stderr.strip()
def run(code, stdin=""): return _go(code, None, stdin)
def graded(code, tests, stdin=""):
    o, e = _go(code, tests, stdin)
    return (not e and "PASS" in o), (e.split("\n")[-1] if e else o)
