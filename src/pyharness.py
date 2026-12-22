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


def _run(user_src, tests, stdin_text):
    out = []
    lines = stdin_text.split("\n") if stdin_text else []

    def _input(prompt=""):
        if prompt:
            out.append(str(prompt))
        if lines:
            return lines.pop(0)
        raise EOFError("EOF when reading a line")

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
        ns = {"__name__": "__main__"}
        try:
            exec(user_src, ns)
        except BaseException:
            err = _fmt()
        user_out = "".join(out)
        if not err:
            del out[:]
            ns["__out__"], ns["__src__"] = user_out, user_src   # what it printed, and the code itself
            try:
                exec(tests, ns)
            except BaseException:
                err = _fmt()
            passed = (not err) and ("PASS" in "".join(out))
    finally:
        sys.stdout, sys.stderr, builtins.input, builtins.open, os.path.exists, os.path.isfile, os.remove = saved
    return [user_out.rstrip("\n"), err, passed]


window.hubPyRun = _run
