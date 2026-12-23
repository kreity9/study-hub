"""Checks your work the same way the Study Hub does.

    python check.py 1      check module 1
    python check.py        check every module
"""
import base64, builtins, contextlib, io, json, os, sys, time, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = json.load(open(os.path.join(HERE, "grader", "tests.json"), encoding="utf-8"))


def run(code, tests, answers=""):
    """Run your code, keep what it printed, then run the checks on it. Returns (passed, message, printed)."""
    waiting = answers.split("\n") if answers else []
    screen = io.StringIO()

    def fake_input(prompt=""):
        print(prompt, end="")
        if waiting:
            answer = waiting.pop(0)
            print(answer)  # a real terminal shows what you type
            return answer
        raise EOFError("your code asked for more answers than the checker has")

    def run_again(typed=()):
        """Run your whole program again with other answers, and give back what it printed."""
        waiting[:] = [str(t) for t in typed]
        again = io.StringIO()
        with contextlib.redirect_stdout(again):
            exec(compile(code, "exercise.py", "exec"), {"__name__": "__main__"})
        return again.getvalue().rstrip("\n")

    real_input, folder = builtins.input, os.getcwd()
    builtins.input = fake_input
    names = {"__name__": "__main__"}
    try:
        with contextlib.redirect_stdout(screen), contextlib.redirect_stderr(screen):
            try:
                exec(compile(code, "exercise.py", "exec"), names)
            except BaseException as e:
                line = next((f.lineno for f in reversed(traceback.extract_tb(e.__traceback__)) if f.filename == "exercise.py"), getattr(e, "lineno", None))
                where = f"Line {line}: " if line else ""
                return False, f"{where}{type(e).__name__}: {e}", screen.getvalue()
            printed = screen.getvalue()
            names["__out__"], names["__src__"], names["__run__"] = printed.rstrip("\n"), code, run_again
            try:
                exec(tests, names)
            except AssertionError as e:
                return False, str(e) or "One of the checks did not pass.", printed
            except BaseException as e:
                return False, f"{type(e).__name__}: {e}", printed
            return True, "Every check passed.", printed
    finally:
        builtins.input = real_input
        os.chdir(folder)


def grade(number):
    t = TESTS[number]
    path = os.path.join(HERE, f"module-{int(number):02d}", "exercise.py")
    if not os.path.exists(path):
        return False, "exercise.py is missing.", "", False
    code = open(path, encoding="utf-8").read()
    ok, message, printed = run(code, t["tests"], t.get("stdin", ""))
    return ok, message, printed, code.strip() != t["starter"].strip()


def main():
    ci = "--ci" in sys.argv
    pick = [a for a in sys.argv[1:] if a.isdigit()] or list(TESTS)
    results, summary, passed = {}, ["# Your grades", ""], {}
    for n in pick:
        if n not in TESTS:
            print(f"There is no module {n} here yet.")
            continue
        ok, message, printed, started = grade(n)
        title = TESTS[n]["title"]
        if not started:
            message = "Not started yet."
        results[n] = {"ok": ok, "msg": message, "at": int(time.time())}
        print(f"\nModule {n}: {title}")
        if printed.strip() and started:
            print("  Your code printed:")
            print("\n".join("    " + line for line in printed.rstrip().split("\n")))
        print("  PASS. " + message if ok else "  NOT YET. " + message)
        summary += [f"## Module {n}: {title}", "**Pass.** " + message if ok else "**Not yet.** " + message.replace("<", "&lt;"), ""]
        if ok:
            passed[n] = {"quiz": 0, "quizDone": False, "ex": True, "gh": True, "code": None, "hints": 0}
    if ci:
        json.dump({"modules": results}, open("results.json", "w"), indent=1)
        if passed:
            code = "SH1:" + base64.b64encode(json.dumps({"python": passed}).encode()).decode()
            summary += ["## Save it in the Claude copy of the Study Hub", "Copy this whole line and paste it on the Code tab:", "", "```", code, "```"]
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write("\n".join(summary) + "\n")
    elif results and not all(r["ok"] for r in results.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
