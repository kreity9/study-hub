// ---------- Study Hub: one shared store, one router, the dashboard ----------
// Cloud doc data/users/<uid>/progress = { state: JSON.stringify({python, llm, permit, azure, last}), saved }
// Each section owns ONE slice and merges only that slice. One debounced writer for all three.
const Store = (function () {
  const KEY = "studyhub.v1";
  const SEED = '{"python":{"1":{"quiz":3,"quizDone":true,"ex":false,"code":null,"hints":0,"act":{"match":true,"order":false,"fill":false}}},"llm":{"1":{"quiz":4,"quizDone":true,"scen":true,"scenBest":3,"widget":true,"act":{"match":true,"order":false,"fill":false}}},"permit":{"mods":{"1":{"best":7,"done":true}},"tests":[]},"azure":{"mods":{"1":{"quiz":3,"quizDone":true,"scen":true,"scenBest":3,"widget":true,"act":{"match":true,"order":false,"fill":false}}},"check":{}},"last":{"h":"azure-module-2","t":"lesson","at":1797377781197}}';
  const blank = { python: () => ({}), llm: () => ({}), permit: () => ({ mods: {}, tests: [] }), azure: () => ({ mods: {}, check: {} }) };
  let data = { python: blank.python(), llm: blank.llm(), permit: blank.permit(), azure: blank.azure(), last: null, fmt: 2 };
  // Before format 2 a module had only the matching game to finish. A module he ticked back then stays ticked: act.was = true.
  const FMT = 2;
  function keepOld(o) {
    if (!o || typeof o !== "object" || o.fmt >= FMT) return o;
    for (const c of [o.python, o.llm, o.azure && o.azure.mods]) for (const id in c || {}) if (c[id] && c[id].act && c[id].act.match) c[id].act.was = true;
    return o;
  }
  try {
    // First visit on a new browser (e.g. the GitHub Pages copy): start from the progress saved in the Claude copy on 2026-12-15.
    let raw = localStorage.getItem(KEY);
    if (!raw || !/"quizDone":true|"done":true|"ex":true|"best":[1-9]/.test(raw)) raw = SEED; // blank or never-started copy: use the seed
    const s = JSON.parse(raw);
    if (s && typeof s === "object") {
      keepOld(s);
      if (s.python && typeof s.python === "object") data.python = s.python;
      if (s.llm && typeof s.llm === "object") data.llm = s.llm;
      if (s.permit && typeof s.permit === "object") data.permit = { mods: s.permit.mods || {}, tests: s.permit.tests || [] };
      if (s.azure && typeof s.azure === "object") data.azure = { mods: s.azure.mods || {}, check: s.azure.check || {} };
      if (s.last && typeof s.last.h === "string") data.last = s.last;
    }
  } catch (e) { try { localStorage.setItem(KEY + ".unread", localStorage.getItem(KEY) || ""); } catch (x) {} console.error("Saved progress could not be read. A copy is kept.", e); }   // never lose a save without a trace
  const merges = {};
  let sbReady = false;
  async function initSB() {   // GitHub copy: the online save (Supabase)
    if (!SB.on() || !SB.signedIn()) return;
    try { const remote = await SB.pull(); if (remote) mergeIn(remote); } catch (e) { return; }
    sbReady = true; save(); if (onCloud) onCloud();
  }
  function mergeIn(obj) {
    keepOld(obj);
    for (const name in merges) if (obj[name]) { try { merges[name](obj[name]); } catch (e) {} }
    if (obj.last && typeof obj.last.h === "string" && (!data.last || (obj.last.at || 0) > (data.last.at || 0))) data.last = obj.last;
  }
  let cloudDoc = null, cloudReady = false, cloudTimer = null, onCloud = null;
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) {}
    document.dispatchEvent(new Event("hub:save"));   // the side panels redraw their check marks
    if (typeof SB !== "undefined" && sbReady) SB.queue(data);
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
        try { remote = keepOld(JSON.parse(snap.data().state)); } catch (e) {}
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
      return this.mergeObj(obj);
    },
    mergeObj(obj) {
      if (!obj || typeof obj !== "object") return false;
      keepOld(obj);
      for (const name in merges) if (obj[name]) { try { merges[name](obj[name]); } catch (e) {} }
      if (obj.last && typeof obj.last.h === "string" && (!data.last || (obj.last.at || 0) > (data.last.at || 0))) data.last = obj.last;
      save(); return true;
    },
    setLast(h, t) { data.last = { h, t: t || null, at: Date.now() }; save(); },
    save, initCloud, initSB,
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
    document.querySelectorAll(".bnav a").forEach(a => { const on = a.dataset.v === which; a.classList.toggle("on", on); if (on) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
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
  const e = document.createElement(tag); kids = kids.flat(4);
  for (const k in (attrs || {})) {
    if (k === "class") e.className = attrs[k];
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), attrs[k]);
    else e.setAttribute(k, attrs[k]);
  }
  for (const c of kids) if (c != null && c !== false) e.append(c.nodeType ? c : document.createTextNode(c));
  return e;
}

// ---------- Dashboard ----------
// Section APIs (PY, LLM, PERMIT, AZ) are defined later in the bundle; these run only after bootHub().
const SECS = { py: { name: "Python", kind: "Write real code from day one" }, llm: { name: "AI models", kind: "How language models work" }, permit: { name: "Permit", kind: "California permit test" }, azure: { name: "Azure", kind: "Cloud basics, taught as golf" } };
const TABN = { lesson: "lesson", activity: "activities", quiz: "quiz", exercise: "coding exercise", widget: "try it", scenario: "scenario", recap: "recap" };
function api(k) { return { py: PY, llm: LLM, permit: PERMIT, azure: AZ }[k]; }
function routeLabel(last) {
  if (!last || !last.h) return null;
  const h = last.h, sec = SECS[h.split("-")[0]];
  if (!sec) return null;
  if (h === "permit-test") return "Permit practice test";
  const m = h.match(/-module-(\d+)$/);
  if (!m) return sec.name;
  return `${sec.name} ${h.startsWith("azure") ? "hole" : "module"} ${m[1]}` + (last.t && TABN[last.t] ? `, ${TABN[last.t]}` : "");
}
function dash() {
  Hub.nav("");
  const app = document.getElementById("dash-app"), el = hubEl, last = Store.data.last, label = routeLabel(last);
  const P = Object.keys(SECS).map(k => Object.assign({ k, name: SECS[k].name }, api(k).progress())), all = P.reduce((a, p) => a + p.done, 0), of = P.reduce((a, p) => a + p.total, 0);
  app.replaceChildren(
    el("header", { class: "hero" }, UI.trailMap(P),
      el("div", { class: "herotext" }, el("h1", {}, "Davon's Study Hub"), el("p", {}, `Four runs down one mountain. You have finished ${all} of ${of} stops.`),
        UI.btn(label ? "Keep going" : "Start Python", () => label ? route(last.h, last.t) : PY.home(), "big", "play"), label ? el("small", {}, label) : null)),
    el("div", { class: "in" },
      el("h2", { class: "sr" }, "Your courses"),
      el("div", { class: "runs" }, P.map(p => el("a", { class: "runrow r-" + p.k, href: "#" + p.k, onclick: e => { e.preventDefault(); api(p.k).home(); } },
        el("span", { class: "plate" }, p.name),
        el("span", { class: "what" }, el("b", {}, SECS[p.k].kind), el("span", {}, p.done === p.total ? "Finished" : p.next ? "Next: " + p.next.title : "Go back to a skipped one")),
        el("span", { class: "pips", role: "img", "aria-label": `${p.done} of ${p.total} finished` }, p.states.map(x => el("i", { class: x }))), el("span", { class: "tally" }, `${p.done} of ${p.total}`)))),
      syncCard()));
  // the sides of the front page: jump list on the left, how far you are on the right
  const rows = [...app.querySelectorAll(".runrow")], near = P.filter(p => p.done < p.total).sort((a, b) => b.done / b.total - a.done / a.total)[0], sync = app.querySelector(".cont.sync");
  Lesson.sides(app.querySelector(":scope > .in"), { kind: "py", title: "On this page",
    parts: [{ label: "Trail map", node: app.querySelector(".hero") }, ...P.map((p, i) => ({ label: p.name, node: rows[i], done: () => p.done === p.total })), ...(sync ? [{ label: "Copy progress", node: sync }] : [])],
    right: () => [Lesson.card("All four runs", Lesson.meter(all, of, "stops finished")),
      near ? Lesson.card("Closest to the lodge", el("p", {}, `${near.name}: ${near.total - near.done} ${near.total - near.done === 1 ? "stop" : "stops"} to go.`), near.next ? UI.btn("Open " + near.name, () => api(near.k).home(), "") : null) : null,
      Lesson.card("Permit practice test", el("p", {}, "Mixed questions from every permit module."), UI.btn("Start the test", () => PERMIT.startTest(), ""))] });
  window.scrollTo(0, 0);
}
// Davon's confirmed progress (12/19, from his phone + library PC): Permit 4/10, LLM 2/8, Azure 2/8.
// Merged on load with keep-best, so no copy can show less than this. Raise it when he reports more.
const _M = { quiz: 4, quizDone: true, scen: true, scenBest: 3, widget: true };
const BASELINE = {
  permit: { mods: { 1: { best: 7, done: true }, 2: { best: 7, done: true }, 3: { best: 7, done: true }, 4: { best: 7, done: true } }, tests: [] },
  llm: { 1: Object.assign({}, _M), 2: Object.assign({}, _M) },
  azure: { mods: { 1: Object.assign({}, _M), 2: Object.assign({}, _M) }, check: {} }
};
const CLAUDE_HUB = "https://claude.ai/artifact/2fMtnQ9iSFd3UuJSjZwsxi";
function syncCard() {
  if (typeof claude === "undefined" && SB.on()) return sbCard();
  return codeCard();
}
function sbCard() {
  const el = hubEl, msg = el("div", { class: "nx" }, SB.status());
  if (SB.signedIn()) return el("div", { class: "cont sync" },
    el("h3", {}, "Synced to your account"),
    el("div", { class: "where" }, (SB.email() || "Signed in") + ". Every device you sign in on shares this progress."),
    msg, el("button", { onclick: () => { SB.signOut(); dash(); } }, "Sign out of this device"));
  const inp = el("input", { type: "email", class: "synccode", placeholder: "your email", autocomplete: "email" });
  return el("div", { class: "cont sync" },
    el("h3", {}, "Save your progress on every device"),
    el("div", { class: "where" }, "Sign in once on each phone or computer. We email you a sign-in link (no password)."),
    inp,
    el("button", { onclick: async () => {
      const e = inp.value.trim(); if (!/.+@.+\..+/.test(e)) { msg.textContent = "Type your email first."; return; }
      msg.textContent = "Sending"; const err = await SB.sendLink(e);
      msg.textContent = err || "Check your email and tap the link on this same device.";
    } }, "Email me a sign-in link"), msg);
}
function codeCard() {
  // Both copies: copy this copy's progress as a code, or paste a code from the other copy (merge keeps the best).
  // (No redirect: the Claude copy doesn't open on Davon's iPhone browser, so the GitHub copy stays his phone copy.)
  const el = hubEl, cloud = typeof claude !== "undefined";
  const code = Store.exportCode(), out = el("textarea", { class: "synccode", readonly: "readonly", rows: "2" }); out.value = code;
  const inp = el("textarea", { class: "synccode", rows: "2", placeholder: "Paste a progress code that starts with SH1:" });
  const msg = el("div", { class: "nx" }, "");
  return el("details", { class: "cont sync" },
    el("summary", {}, cloud ? "Sync with your phone copy" : "Sync with your Claude copy (this copy saves only on this device)"),
    el("button", { onclick: async () => {
      let ok = false; try { await navigator.clipboard.writeText(code); ok = true; } catch (e) { out.select(); try { ok = document.execCommand("copy"); } catch (e2) {} }
      msg.textContent = ok ? "Progress code copied. Paste it in your other copy, or send it to Lyra on Discord." : "Copy the code below by hand.";
    } }, "Copy my progress code"),
    out, inp,
    el("button", { onclick: () => {
      if (Store.importCode(inp.value)) { msg.textContent = "Merged. Nothing was erased (best score kept)."; setTimeout(dash, 900); }
      else msg.textContent = "That code didn't work. Copy the whole thing, starting with SH1:";
    } }, "Merge pasted code"),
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
  if (typeof claude === "undefined") SB.takeHash();
  SB.onChange(() => { const st = document.querySelector('.sync .nx'); if (st && Hub.cur === "") st.textContent = SB.status(); });
  Store.mergeObj(BASELINE);   // every copy, every device, shows at least Davon's confirmed progress
  const h0 = location.hash.replace(/^#/, ""), last = Store.data.last;
  route(h0, last && last.h === h0 ? last.t : undefined);
  Store.initCloud();
  if (typeof claude === "undefined") Store.initSB();
}
