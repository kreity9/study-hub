import sys, builtins, os, traceback
from browser import window

_files = {}


class _VFile:
    def __init__(self, name, mode):
        self.name = name
        self.mode = mode
        self.closed = False
        self._pos = 0
        if "w" in mode:
            self._buf = ""
            _files[name] = ""
        elif "a" in mode:
            self._buf = _files.get(name, "")
            _files[name] = self._buf
            self._pos = len(self._buf)
        else:
            if name not in _files:
                raise FileNotFoundError(2, "No such file or directory", name)
            self._buf = _files[name]

    def read(self, n=-1):
        if n is None or n < 0:
            out = self._buf[self._pos:]
        else:
            out = self._buf[self._pos:self._pos + n]
        self._pos += len(out)
        return out

    def readline(self):
        i = self._buf.find("\n", self._pos)
        end = len(self._buf) if i < 0 else i + 1
        out = self._buf[self._pos:end]
        self._pos = end
        return out

    def readlines(self):
        lines = []
        while True:
            line = self.readline()
            if not line:
                return lines
            lines.append(line)

    def __iter__(self):
        return iter(self.readlines())

    def write(self, s):
        if not isinstance(s, str):
            raise TypeError("write() argument must be str, not " + type(s).__name__)
        if "r" in self.mode and "+" not in self.mode:
            raise OSError("not writable")
        self._buf = self._buf[:self._pos] + s + self._buf[self._pos + len(s):]
        self._pos += len(s)
        _files[self.name] = self._buf
        return len(s)

    def writelines(self, lines):
        for line in lines:
            self.write(line)

    def close(self):
        self.closed = True

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
        return False


def _open(file, mode="r", *args, **kwargs):
    return _VFile(str(file), mode)


def _exists(path):
    return str(path) in _files


def _remove(path):
    path = str(path)
    if path not in _files:
        raise FileNotFoundError(2, "No such file or directory", path)
    del _files[path]


class _Out:
    def __init__(self, parts):
        self.parts = parts

    def write(self, s):
        self.parts.append(str(s))
        return len(str(s))

    def flush(self):
        pass


def _same_words(text):
    # Say it the way Python on a computer says it, so the lesson and the screen match.
    head, sep, tail = text.rpartition("TypeError: unsupported operand type(s) for +")
    if sep:
        names = tail.split("'")
        if len(names) >= 4 and names[1] in ("str", "list", "tuple"):
            return head + 'TypeError: can only concatenate %s (not "%s") to %s\n' % (names[1], names[3], names[1])
    return text


def _fmt():
    et, ev, tb = sys.exc_info()
    try:
        frames = [f for f in traceback.extract_tb(tb) if f.filename == "<string>"]
        parts = (["Traceback (most recent call last):\n"] + traceback.format_list(frames)) if frames else []
        return _same_words("".join(parts + traceback.format_exception_only(et, ev)))
    except Exception:
        return traceback.format_exc()


_MAX_TURNS = 20000   # a while loop in this course never needs this many turns


class EndlessLoop(BaseException):
    pass


def _colon(line, i):
    # where the colon that ends "while ..." is. Skips quotes and brackets. -1 if it is not on this line.
    deep, quote = 0, ""
    while i < len(line):
        c = line[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote:
                quote = ""
        elif c in "'\"":
            quote = c
        elif c == "#":
            return -1
        elif c in "([{":
            deep += 1
        elif c in ")]}":
            deep -= 1
        elif c == ":" and not deep and line[i + 1:i + 2] != "=":
            return i
        i += 1
    return -1


def _guard(src):
    # Puts a counter in every while loop, on the same line, so a loop that never ends is stopped instead of freezing the page.
    lines, swaps = src.split("\n"), []
    for n, line in enumerate(lines):
        body = line.lstrip()
        if not body.startswith("while") or body[5:6] not in (" ", "("):
            continue
        at = len(line) - len(body) + 5
        end = _colon(line, at)
        if end < 0:
            continue
        lines[n] = line[:at] + " __turn__() and (" + line[at:end].strip() + ")" + line[end:]
        swaps.append((lines[n].strip(), line.strip()))
    return "\n".join(lines), swaps


def _run(user_src, tests, stdin_text):
    out = []
    lines = stdin_text.split("\n") if stdin_text else []
    turns = [0]

    def _input(prompt=""):
        out.append(str(prompt))
        if lines:
            answer = lines.pop(0)
            out.append(answer + "\n")   # a real terminal shows what you type
            return answer
        raise EOFError("EOF when reading a line")

    def _turn():
        turns[0] += 1
        if turns[0] > _MAX_TURNS:
            raise EndlessLoop("this loop never stops")
        return True

    guarded, swaps = _guard(user_src)

    def _again(typed=()):   # tests use this to run the whole program again with other answers
        keep_out, keep_lines = out[:], lines[:]
        del out[:]
        lines[:] = [str(t) for t in typed]
        turns[0] = 0
        try:
            exec(guarded, {"__name__": "__main__", "__turn__": _turn})
            return "".join(out).rstrip("\n")
        finally:
            out[:] = keep_out
            lines[:] = keep_lines

    saved = (sys.stdout, sys.stderr, builtins.input, builtins.open, os.path.exists, os.path.isfile, os.remove)
    _files.clear()
    sys.stdout = sys.stderr = _Out(out)
    builtins.input = _input
    builtins.open = _open
    os.path.exists = _exists
    os.path.isfile = _exists
    os.remove = _remove
    err = ""
    passed = False
    user_out = ""
    try:
        ns = {"__name__": "__main__", "__turn__": _turn}
        try:
            exec(guarded, ns)
        except BaseException:
            err = _fmt()
            for new, old in swaps:
                err = err.replace(new, old)
        user_out = "".join(out)
        if "EndlessLoop" in err and user_out.count("\n") > 12:
            user_out = "\n".join(user_out.split("\n")[:12]) + "\n... and on, and on"
        if not err:
            del out[:]
            ns["__out__"], ns["__src__"], ns["__run__"] = user_out.rstrip("\n"), user_src, _again   # what it printed, the code itself, and a way to run it again
            try:
                exec(tests, ns)
            except BaseException:
                err = _fmt()
            passed = (not err) and ("PASS" in "".join(out))
    finally:
        sys.stdout, sys.stderr, builtins.input, builtins.open, os.path.exists, os.path.isfile, os.remove = saved
    return [user_out.rstrip("\n"), err, passed]


window.hubPyRun = _run
