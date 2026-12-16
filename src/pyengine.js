// ---------- Python engine: Brython (pure JavaScript, loaded with <script src>) ----------
// The artifact sandbox blocks fetch/XHR/wasm downloads (connect-src), which broke Pyodide.
// Brython needs only two plain scripts from cdn.jsdelivr.net/npm (allowed by script-src).
// The harness (src/pyharness.py) runs user code in a fresh namespace, captures stdout/stderr,
// feeds input() from the "Program input" box and gives open()/os.path an in-memory file store.
const PyEngine = (function () {
  const BASE = "https://cdn.jsdelivr.net/npm/brython@3.15.0/";
  const HARNESS = __PY_HARNESS__;
  const diag = [];
  document.addEventListener("securitypolicyviolation", e => diag.push("blocked " + (e.blockedURI || "?") + " (" + e.violatedDirective + ")"));
  let ready = null;
  function load(src) {
    return new Promise((res, rej) => {
      const s = document.createElement("script");
      s.src = src; s.onload = () => res(); s.onerror = () => rej(new Error("could not load " + src.split("/").pop()));
      document.head.append(s);
    });
  }
  async function start() {
    if (!window.__BRYTHON__) await load(BASE + "brython.min.js");
    if (!(window.__BRYTHON__.VFS && window.__BRYTHON__.VFS.traceback)) await load(BASE + "brython_stdlib.js");
    if (typeof window.hubPyRun !== "function") window.__BRYTHON__.runPythonSource(HARNESS, "hubpy");
    if (typeof window.hubPyRun !== "function") throw new Error("the Python engine did not start");
    return window.hubPyRun;
  }
  function get() {
    if (!ready) {
      ready = Promise.race([start(), new Promise((_, rej) => setTimeout(() => rej(new Error("Python took over 60 seconds to start" + (diag.length ? " [" + diag.slice(-4).join(" | ") + "]" : ""))), 60000))]);
      ready.catch(() => { ready = null; });
    }
    return ready;
  }
  return { get };
})();
