// ---------- Study Hub: one shared store, one router, the dashboard ----------
// Cloud doc data/users/<uid>/progress = { state: JSON.stringify({python, llm, permit, azure, last}), saved }
// Each section owns ONE slice and merges only that slice. One debounced writer for all three.
const Store = (function () {
  const KEY = "studyhub.v1";
  const SEED = '{"python":{"1":{"quiz":3,"quizDone":true,"ex":false,"code":null,"hints":0,"act":{"match":true,"order":false,"fill":false}}},"llm":{"1":{"quiz":4,"quizDone":true,"scen":true,"scenBest":3,"widget":true,"act":{"match":true,"order":false,"fill":false}}},"permit":{"mods":{"1":{"best":7,"done":true}},"tests":[]},"azure":{"mods":{"1":{"quiz":3,"quizDone":true,"scen":true,"scenBest":3,"widget":true,"act":{"match":true,"order":false,"fill":false}}},"check":{}},"last":{"h":"azure-module-2","t":"lesson","at":1797377781197}}';
  const blank = { python: () => ({}), llm: () => ({}), permit: () => ({ mods: {}, tests: [] }), azure: () => ({ mods: {}, check: {} }) };
  let data = { python: blank.python(), llm: blank.llm(), permit: blank.permit(), azure: blank.azure(), last: null };
  try {
    // First visit on a new browser (e.g. the GitHub Pages copy): start from the progress saved in the Claude copy on 2026-12-15.
    let raw = localStorage.getItem(KEY);
    if (!raw || !/"quizDone":true|"done":true|"ex":true|"best":[1-9]/.test(raw)) raw = SEED; // blank or never-started copy: use the seed
    const s = JSON.parse(raw);
    if (s && typeof s === "object") {
      if (s.python && typeof s.python === "object") data.python = s.python;
      if (s.llm && typeof s.llm === "object") data.llm = s.llm;
      if (s.permit && typeof s.permit === "object") data.permit = { mods: s.permit.mods || {}, tests: s.permit.tests || [] };
      if (s.azure && typeof s.azure === "object") data.azure = { mods: s.azure.mods || {}, check: s.azure.check || {} };
      if (s.last && typeof s.last.h === "string") data.last = s.last;
    }
  } catch (e) {}
  const merges = {};
  let cloudDoc = null, cloudReady = false, cloudTimer = null, onCloud = null;
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) {}
    if (cloudDoc && cloudReady) {
      clearTimeout(cloudTimer);
      cloudTimer = setTimeout(() => { try { cloudDoc.set({ state: JSON.stringify(data), saved: Date.now() }); } catch (e) {} }, 1200);
    }
  }
  async function freshGet(doc) {
    let snap = await doc.get();
    for (let k = 0; k < 2 && !snap.exists && snap.metadata && snap.metadata.fromCache; k++) {
      await new Promise(r => setTimeout(r, 1500)); snap = await doc.get();
    }
    return snap;
  }
  async function initCloud() {
    try {
      if (typeof claude === "undefined") return;
      const db = await claude.use("db"), user = await claude.use("user");
      if (!db || !user) return;
      const uid = await user.id();
      const doc = db.doc("data/users/" + uid + "/progress");
      const snap = await freshGet(doc);
      if (snap.exists) {
        let remote = null;
        try { remote = JSON.parse(snap.data().state); } catch (e) {}
        if (remote && typeof remote === "object") {
          for (const name in merges) if (remote[name]) { try { merges[name](remote[name]); } catch (e) {} }
          if (remote.last && typeof remote.last.h === "string" && (!data.last || (remote.last.at || 0) > (data.last.at || 0))) data.last = remote.last;
        }
      }
      cloudDoc = doc; cloudReady = true;
      save();
      if (onCloud) onCloud();
    } catch (e) {}
  }
  return {
    get data() { return data; },
    slice(name) { return data[name]; },
    reset(name) {
      data[name] = blank[name]();
      const pre = { python: "py", llm: "llm", permit: "permit", azure: "azure" }[name];
      if (data.last && (data.last.h === pre || data.last.h.startsWith(pre + "-"))) data.last = null;
      return data[name];
    },
    register(name, mergeFn) { merges[name] = mergeFn; },
    // Sync between copies (Davon 12/19): the GitHub copy saves only in its browser, so it hands its progress
    // to the Claude copy as a code ("SH1:" + base64 JSON). Merging keeps the best of both, never erases.
    exportCode() { return "SH1:" + btoa(unescape(encodeURIComponent(JSON.stringify(data)))); },
    importCode(code) {
      const m = String(code || "").trim().match(/SH1:([A-Za-z0-9+\/=_-]+)/);
      if (!m) return false;
      let obj; try { obj = JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g, "+").replace(/_/g, "/"))))); } catch (e) { return false; }
      if (!obj || typeof obj !== "object") return false;
      for (const name in merges) if (obj[name]) { try { merges[name](obj[name]); } catch (e) {} }
      if (obj.last && typeof obj.last.h === "string" && (!data.last || (obj.last.at || 0) > (data.last.at || 0))) data.last = obj.last;
      save(); return true;
    },
    setLast(h, t) { data.last = { h, t: t || null, at: Date.now() }; save(); },
    save, initCloud,
    onCloud(fn) { onCloud = fn; },
    cloudOn: () => cloudReady
  };
})();

// ---------- Router ----------
// Hashes are plain names (the artifact URL only passes #name): "" dashboard, py, py-module-3,
// llm, llm-module-2, permit, permit-module-4, permit-test, azure, azure-module-5.
const Hub = (function () {
  const views = { dash: "dash", py: "sec-py", llm: "sec-llm", permit: "sec-permit", azure: "sec-azure" };
  let cur = null;
  function show(which) {
    for (const k in views) { const v = document.getElementById(views[k]); if (v) v.hidden = k !== which; }
    document.querySelectorAll(".bnav a").forEach(a => a.classList.toggle("on", a.dataset.v === which));
  }
  // Every section calls nav() instead of writing location.hash itself.
  function nav(h, tab) {
    if (h !== cur) window.scrollTo(0, 0);
    cur = h;
    if (location.hash.replace(/^#/, "") !== h) location.hash = h;
    const sec = h ? h.split("-")[0] : "dash";
    show(views[sec] ? sec : "dash");
    if (h.includes("-")) Store.setLast(h, tab); // only modules and the practice test count as "where you left off"
  }
  return { nav, show, get cur() { return cur; }, setCur(h) { cur = h; } };
})();
function hubEl(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const k in (attrs || {})) {
    if (k === "class") e.className = attrs[k];
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), attrs[k]);
    else e.setAttribute(k, attrs[k]);
  }
  for (const c of kids.flat()) if (c != null) e.append(c.nodeType ? c : document.createTextNode(c));
  return e;
}

// ---------- Dashboard ----------
// Section APIs (PY, LLM, PERMIT, AZ) are defined later in the bundle; these run only after bootHub().
const SECS = { py: { name: "Python", kind: "Python course", c: "#5CB8FF" }, llm: { name: "LLM", kind: "How AI language models work", c: "#FF8A5B" }, permit: { name: "Permit", kind: "California permit test", c: "#FFC928" }, azure: { name: "Azure", kind: "Azure cloud fundamentals", c: "#9BE15D" } };
const TABN = { lesson: "Lesson", activity: "Activities", quiz: "Quiz", exercise: "Code", widget: "Try it", scenario: "Scenario", recap: "Recap" };
function api(k) { return { py: PY, llm: LLM, permit: PERMIT, azure: AZ }[k]; }
function routeLabel(last) {
  if (!last || !last.h) return null;
  const h = last.h, sec = SECS[h.split("-")[0]];
  if (!sec) return null;
  if (h === "permit-test") return "Permit · practice test";
  const m = h.match(/-module-(\d+)$/);
  if (!m) return sec.name + " · all modules";
  return `${sec.name} · Module ${m[1]}` + (last.t && TABN[last.t] ? ` · ${TABN[last.t]}` : "");
}
function dash() {
  Hub.nav("");
  const app = document.getElementById("dash-app"), el = hubEl;
  const last = Store.data.last, label = routeLabel(last);
  const cards = Object.keys(SECS).map(k => {
    const s = SECS[k], p = api(k).progress(), pct = Math.round(p.done / p.total * 100);
    const extra = k === "permit"
      ? el("div", { class: "nx" }, `${p.tests} practice test${p.tests === 1 ? "" : "s"} taken · ${p.streak} of ${p.need} in a row at 90%+`)
      : el("div", { class: "nx" }, p.next ? `Next: Module ${p.next.id} · ${p.next.title}` : (p.done === p.total ? "Course finished" : ""));
    return el("div", { class: "card scard", style: `--acc:${s.c}` },
      el("div", { class: "kind" }, s.kind),
      el("div", { class: "t" }, p.title),
      el("div", { class: "big" }, `${p.done}`, el("span", {}, ` of ${p.total} modules ${k === "permit" ? "passed" : "done"}`)),
      el("div", { class: "bar" }, el("i", { style: `width:${pct}%` })),
      extra,
      el("button", { onclick: () => api(k).home(), style: `--acc:${s.c}` }, "Open " + s.name));
  });
  app.replaceChildren(
    el("div", { class: "hero" }, el("h1", {}, "Davon's Study Hub"), el("p", {}, "Python, AI language models, the permit test and Azure cloud in one place. Progress saves to your Claude account.")),
    el("div", { class: "cont", style: last && SECS[last.h.split("-")[0]] ? `--acc:${SECS[last.h.split("-")[0]].c}` : "" },
      el("h3", {}, "Continue where you left off"),
      el("div", { class: "where" }, label || "Nothing started yet. Python module 1 is a good first step."),
      el("button", { onclick: () => label ? route(last.h, last.t) : PY.home() }, label ? "Continue →" : "Start Python →")),
    syncCard(),
    el("div", { class: "grid" }, cards),
    el("p", { class: "note" }, "Each course keeps its own progress. Finishing modules in one never changes another."));
  window.scrollTo(0, 0);
}
const CLAUDE_HUB = "https://claude.ai/artifact/2fMtnQ9iSFd3UuJSjZwsxi";
function syncCard() {
  const el = hubEl;
  if (typeof claude === "undefined") {   // GitHub copy: hand the progress over to the Claude copy
    const code = Store.exportCode(), box = el("textarea", { class: "synccode", readonly: "readonly", rows: "3" });
    box.value = code;
    const msg = el("div", { class: "nx" }, "");
    return el("div", { class: "cont sync", style: "--acc:#FFC928" },
      el("h3", {}, "⚠️ This copy only saves on this device"),
      el("div", { class: "where" }, "Send your progress to your Claude Study Hub once. After that it syncs on every device."),
      el("button", { onclick: async () => {
        let ok = false; try { await navigator.clipboard.writeText(code); ok = true; } catch (e) { box.select(); try { ok = document.execCommand("copy"); } catch (e2) {} }
        localStorage.setItem("studyhub.moved", "1");
        msg.textContent = ok ? "Code copied ✓ In the Claude Study Hub, paste it in the 'Bring progress' box and tap Merge." : "Copy the code below by hand, then paste it in the Claude Study Hub.";
        window.open(CLAUDE_HUB, "_blank");
      } }, "Copy my progress + open Claude Hub →"),
      msg, box);
  }
  const inp = el("textarea", { class: "synccode", rows: "2", placeholder: "Paste your SH1:… progress code here" });
  const msg = el("div", { class: "nx" }, "");
  return el("details", { class: "cont sync" },
    el("summary", {}, "Bring progress from another copy (phone / GitHub link)"),
    inp,
    el("button", { onclick: () => {
      if (Store.importCode(inp.value)) { msg.textContent = "Merged ✓ Saved to your Claude account. Nothing was erased."; setTimeout(dash, 900); }
      else msg.textContent = "That code didn't work. Copy the whole thing, starting with SH1:";
    } }, "Merge"),
    msg);
}
function route(h, tab) {
  h = String(h || "").replace(/^#/, "");
  const m = h.match(/^(py|llm|permit|azure)(?:-module-(\d+))?$/);
  if (m) { if (m[2]) api(m[1]).openById(m[2], tab || undefined); else api(m[1]).home(); return; }
  if (h === "permit-test") { PERMIT.startTest(); return; }
  dash();
}
function bootHub() {
  document.querySelectorAll(".bnav a").forEach(a => a.addEventListener("click", e => {
    e.preventDefault(); const v = a.dataset.v; route(v === "dash" ? "" : v);
  }));
  window.addEventListener("hashchange", () => { const h = location.hash.replace(/^#/, ""); if (h !== Hub.cur) route(h); });
  // After the cloud loads: re-render only list views (dashboard / a section's home), never a module in progress.
  Store.onCloud(() => { const c = Hub.cur; if (c === "" || c === null) dash(); else if (c === "py" || c === "llm" || c === "permit" || c === "azure") api(c).home(); });
  if (typeof claude === "undefined" && localStorage.getItem("studyhub.moved") === "1" && !/[?&]stay/.test(location.search)) {
    document.getElementById("dash-app").replaceChildren(hubEl("div", { class: "hero" }, hubEl("h1", {}, "Your Study Hub moved"),
      hubEl("p", {}, "Your progress now lives in your Claude Study Hub, so it syncs everywhere."),
      hubEl("p", {}, hubEl("a", { href: CLAUDE_HUB }, "Open the Claude Study Hub →"), "  ·  ", hubEl("a", { href: "?stay=1" }, "stay on this copy"))));
    setTimeout(() => { location.href = CLAUDE_HUB; }, 2500); return;
  }
  const h0 = location.hash.replace(/^#/, ""), last = Store.data.last;
  route(h0, last && last.h === h0 ? last.t : undefined);
  Store.initCloud();
}
