// ---------- Shared pieces: trail map, station list, code editor, quiz, skip, safe merges ----------
const UI = (function () {
const el = hubEl;
const reduce = () => window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;
function svg(html, cls) { const d = document.createElement("div"); d.className = cls || ""; d.innerHTML = html; return d; }
const P = { check: "M4 12.5l5 5L20 6.5", lock: "M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 017 0v3", play: "M8 5l11 7-11 7z", skip: "M5 6l7 6-7 6zM13 6l7 6-7 6z", flag: "M6 21V4l12 4-12 4", undo: "M9 7L4 12l5 5M4 12h10a5 5 0 010 10h-2", back: "M14 5l-7 7 7 7", next: "M10 5l7 7-7 7", hint: "M9 18h6M10 21h4M12 3a6 6 0 00-3.5 10.9c.6.5 1 1.3 1 2.1h5c0-.8.4-1.6 1-2.1A6 6 0 0012 3z" };
function icon(n) { const s = document.createElement("span"); s.className = "ic"; s.setAttribute("aria-hidden", "true"); s.innerHTML = `<svg viewBox="0 0 24 24"><path d="${P[n]}"/></svg>`; return s; }
function btn(label, onclick, cls, ic) { return el("button", { class: cls || "", type: "button", onclick }, ic ? icon(ic) : null, label); }

// ---------- saved progress: helpers every course uses in its merge ----------
function mergeAct(a, b) { if (!b.act) return; a.act = a.act || {}; for (const k in b.act) a.act[k] = !!(a.act[k] || b.act[k]); }
// skip is a switch that can be turned off again, so the newest choice wins
function mergeSkip(a, b) { if (b.skip && (!a.skip || (b.skip.at || 0) > (a.skip.at || 0))) a.skip = b.skip; }
// "your turn" boxes finished on either copy stay finished
function mergeTurn(a, b) { if (!b.turn) return; a.turn = a.turn || {}; for (const k in b.turn) a.turn[k] = a.turn[k] || b.turn[k]; }
// best score is kept together with how many questions that quiz had (old quizzes had 4 or 8)
function mergeScore(a, b, key, was) {
  const of = x => x[key + "Of"] || was, r = x => (x[key] || 0) / of(x);
  if (r(b) > r(a) || (r(b) === r(a) && of(b) > of(a))) { a[key] = b[key]; if (b[key + "Of"]) a[key + "Of"] = b[key + "Of"]; else delete a[key + "Of"]; }
}
// choices in a new random order, never the same order twice in a row. Code keeps each choice's own number, so scoring never depends on the order.
const lastMix = {};
function mixed(a, key) {
  const ix = a.map((_, i) => i); let r, t = 0;
  do { r = ix.slice(); for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; } } while (a.length > 1 && String(r) === lastMix[key] && ++t < 20);
  lastMix[key] = String(r); return r.map(i => a[i]);
}
function skipped(s) { return !!(s && s.skip && s.skip.on); }
function setSkip(s, on) { s.skip = { on, at: Date.now() }; }

// ---------- scenery ----------
// The pictures are made in Blender by scripts/scenery and picked in hub.css (day or night).
function scene(kind) { return el("div", { class: "scene sc-" + kind, "aria-hidden": "true" }); }

function smooth(pts, upto) {
  let d = `M${pts[0][0]} ${pts[0][1]}`;
  for (let i = 0; i < (upto == null ? pts.length - 1 : upto); i++) {
    const a = pts[i - 1] || pts[i], b = pts[i], c = pts[i + 1], e = pts[i + 2] || c;
    d += `C${b[0] + (c[0] - a[0]) / 6} ${b[1] + (c[1] - a[1]) / 6} ${c[0] - (e[0] - b[0]) / 6} ${c[1] - (e[1] - b[1]) / 6} ${c[0]} ${c[1]}`;
  }
  return d;
}
// The front page picture. The mountain, trails, lift towers and cables are part of the Blender picture;
// this adds what changes with your progress: a flag per module, a skier where you left off, a cabin on each lift.
// KEEP IN STEP with LANE and lane_x() in scripts/scenery/scenery.py (it prints the LIFTS numbers when it runs).
const LANE = { wide: { cx: 1090, s: 1, v0: 150, v1: 486 }, phone: { cx: 350, s: .56, v0: 186, v1: 566 } }, TRAIL_A = [-.64, -.2, .24, .68];
const LIFTS = {
  wide: [[[764.9, 400.9], [811.6, 350.3], [857.6, 298.7], [903.6, 246.5], [950.3, 194], [996.3, 140.9]], [[932.9, 400.8], [955.6, 349.2], [978.3, 298.3], [1000.3, 245.8], [1023, 193.2], [1045, 141]], [[1097.6, 399.8], [1097, 348.1], [1095.6, 295.7], [1094.3, 244.5], [1093.6, 193.5], [1092.3, 140.1]], [[1262.4, 400.9], [1237.7, 348], [1213.7, 297.5], [1189, 246.1], [1164.3, 192.3], [1140.3, 140.6]]],
  phone: [[[134.1, 478.2], [170.8, 404.9], [206.8, 329.7], [243.5, 255.8], [280.2, 182.1]], [[245.7, 478.6], [263.7, 405.6], [280.9, 328.2], [298.9, 256.2], [316.2, 178.7]], [[355, 476.3], [354.3, 402.2], [353.6, 329.8], [352.9, 255.9], [352.2, 180.6]], [[464.4, 478.7], [445.7, 404.6], [426.3, 329.9], [406.8, 255.7], [387.4, 180.2]]] };
const laneX = (L, i, y) => L.cx + (TRAIL_A[i] + .07 * Math.sin((y - L.v0) / (L.v1 - L.v0) * 8.2 + i * 1.9)) * (y - 56) * L.s;
const FLAG = '<path class="pole" d="M0 0V-19"/><path class="pen" d="M.6-18.6L13-14 .6-9.4z"/>';
const SKIER = '<path class="ski" d="M-11 2.2L9 .4q2-.2 2.6-1.5M-9 3.6L11 1.8"/><path class="pol" d="M6.5-9.5L11.5 1M-5-10.5L-9.5 0"/><path class="leg" d="M-2-10L2.6-6 .4 0M-2-10L1.2-5.4-1.6.8"/><path class="bod" d="M-1.8-10.6L2.4-17.2"/><path class="sle" d="M2-16.6L3.4-11.6 6.8-10M1.4-16.4L-1.8-12.6-4.6-11"/><circle class="hed" cx="4" cy="-20.8" r="2.7"/><path class="hat" d="M1.1-21a3 3 0 015.8-.4z"/><circle class="hat" cx="3.4" cy="-24.4" r="1"/>';
const CABIN = '<path class="arm" d="M0 0V7"/><rect class="cab" x="-9.5" y="7" width="19" height="16" rx="4"/><path class="win" d="M-6.5 10.5h5.6v5.5h-5.6zM.9 10.5h5.6v5.5H.9z"/>';
function trailMap(runs, open) {
  const box = el("div", { class: "map" });
  function draw() {
    const narrow = box.clientWidth < 700, stack = box.clientWidth < 960, H = narrow ? 640 : 560, W = narrow ? 600 : Math.max(stack ? 700 : 1100, H * box.clientWidth / (box.clientHeight || 560)), cx = narrow ? 300 : stack ? W / 2 : Math.min(W / 2 + 90, 1090);
    const L = narrow ? LANE.phone : LANE.wide, lifts = narrow ? LIFTS.phone : LIFTS.wide, dx = cx - L.cx, top = L.v0 + 26, low = L.v1 - (narrow ? 82 : 74);
    const put = (x, y, k, cls, art) => `<g class="${cls}" transform="translate(${(x + dx).toFixed(1)} ${y.toFixed(1)}) scale(${k.toFixed(2)})">${art}</g>`;
    const size = y => (narrow ? 1.15 : .8) + (narrow ? .3 : .4) * (y - top) / (low - top);   // things higher up look smaller
    let art = "";
    runs.forEach((r, i) => {
      const at = n => top + (low - top) * n / (r.total - 1), all = r.done === r.total, now = r.states.indexOf("open") >= 0 ? r.states.indexOf("open") : r.states.findIndex(x => x !== "done");
      const pts = lifts[i], t = r.done / r.total * (pts.length - 1), a = Math.min(Math.floor(t), pts.length - 2), q = [0, 1].map(j => pts[a][j] + (pts[a + 1][j] - pts[a][j]) * (t - a));
      art += put(q[0], q[1], narrow ? 1.25 : 1.05, "lift r-" + r.k, CABIN + (narrow ? "" : `<text y="36">${r.done} of ${r.total}</text>`));
      for (let n = 0; n < r.total; n++) if (n !== now) { const y = at(n); art += put(laneX(L, i, y), y, size(y), `flag r-${r.k} ${r.states[n]}`, FLAG); }
      const y = all ? low + 24 : at(now); art += put(laneX(L, i, y), y, size(y) * 1.25, "you r-" + r.k, SKIER);
    });
    box.innerHTML = `<div class="mappic ${narrow ? "sc-phone" : "sc-map"}"></div><svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Trail map: ${runs.map(r => `${r.name} ${r.done} of ${r.total}`).join(", ")}">${art}</svg><p class="mapkey">${narrow ? "Filled flag: done. Skier: next. Cabin: your total." : "Filled flag: module done. Skier: your next module. Lift cabin: how far you are in the course."}</p>`;
    // line the picture up with the flags: its peak is at 1090 (wide) or 350 (phone)
    const cw = box.clientWidth, ch = box.clientHeight, z = Math.max(cw / W, ch / H), pw = narrow ? 700 : 2400;
    box.querySelector(".mappic").style.cssText = `left:${(cw - W * z) / 2 + (cx - L.cx) * z}px;top:${ch - H * z}px;width:${pw * z}px;height:${H * z}px`;
    box.append(el("div", { class: "signs" }, runs.map(r => el("a", { class: "sgn r-" + r.k, href: "#" + r.k, onclick: e => { e.preventDefault(); open(r.k); } }, el("b", {}, r.name), el("span", {}, `${r.done} of ${r.total}`)))));
  }
  requestAnimationFrame(draw);
  let w = 0; const ro = new ResizeObserver(() => { const n = box.clientWidth; if (w !== n) { w = n; draw(); } }); ro.observe(box);
  return box;
}

// ---------- course front page: stations down the run ----------
// o = {app, kind, word, title, sub, rule, mods:[{id,title,min,state,bits}], open, skipTo, unskip, before, after}
function courseHome(o) {
  const done = o.mods.filter(m => m.state === "done").length, cur = o.mods.findIndex(m => m.state === "open");
  const list = el("ol", { class: "run-list" }, o.mods.map((m, i) => {
    const locked = m.state === "locked", here = i === cur;
    const mark = el("span", { class: "mark " + m.state + (here ? " here" : "") }, m.state === "done" ? icon("check") : m.state === "skipped" ? icon("skip") : String(m.id));
    const state = { done: "Finished", skipped: "Skipped", locked: "Locked", open: "" }[m.state];
    return el("li", { class: "station " + m.state + (here ? " here" : ""), style: `--k:${[0, .55, 1, .6][i % 4]}` }, mark,
      el("div", { class: "st" },
        el("button", { class: "stgo", type: "button", id: `${o.kind}-st-${m.id}`, onclick: () => locked ? null : o.open(i), ...(locked ? { disabled: "disabled" } : {}) }, m.title),
        el("div", { class: "meta" }, `${m.min} min`, state ? el("b", {}, state) : null, m.state === "done" ? null : m.bits.map(([n, ok]) => el("span", { class: ok ? "bit ok" : "bit" }, ok ? icon("check") : null, n))),
        here ? btn(`Start ${o.word.toLowerCase()} ${m.id}`, () => o.open(i), "", "play") : null,
        locked ? btn("Skip ahead to this one", () => o.skipTo(i), "link", "skip") : null,
        m.state === "skipped" ? btn("Undo skip", () => o.unskip(i), "link", "undo") : null));
  }));
  const run = el("div", { class: "runbox" }, list);
  o.app.replaceChildren(el("header", { class: "band" }, scene(o.kind), el("div", { class: "in" }, el("h1", {}, o.title), el("p", {}, o.sub), el("div", { class: "prog" }, el("div", { class: "count" }, el("b", {}, `${done} of ${o.mods.length}`), " finished"), el("div", { class: "bar" }, el("i", { style: `width:${done / o.mods.length * 100}%` }))))),
    el("div", { class: "in" }, o.note || null, el("p", { class: "lead" }, o.rule), o.before || null, run, o.after || null));
  const trail = () => {
    const old = run.querySelector("svg.trail"); if (old) old.remove();
    const R = run.getBoundingClientRect(), pts = [...run.querySelectorAll(".mark")].map(x => { const b = x.getBoundingClientRect(); return [b.left - R.left + b.width / 2, b.top - R.top + b.height / 2]; });
    if (pts.length < 2 || !R.width) return;
    const upto = Math.max(cur, 0), all = smooth(pts), sofar = cur === -1 ? all : upto ? smooth(pts, upto) : "";
    run.insertAdjacentHTML("afterbegin", `<svg class="trail" width="${R.width}" height="${R.height}" aria-hidden="true"><path class="t0" d="${all}"/>${sofar ? `<path class="t1" d="${sofar}"/>` : ""}</svg>`);
  };
  requestAnimationFrame(trail); const ro = new ResizeObserver(trail); ro.observe(run);
  window.scrollTo(0, 0);
}
// ---------- module page top: title, steps, skip ----------
function modHead(o) {   // {kind, word, m, sub, tabs:[[key,label,done]], cur, go, back, s, skip, unskip}
  return el("header", { class: "band small" }, scene(o.kind), el("div", { class: "in" },
    el("div", { class: "toprow" }, btn(`All ${o.word.toLowerCase()}s`, o.back, "ghost", "back"),
      o.done ? null : skipped(o.s) ? btn("Undo skip", o.unskip, "ghost", "undo") : btn(`Skip this ${o.word.toLowerCase()}`, o.skip, "ghost", "skip")),
    el("h1", {}, o.m.title), el("p", {}, o.sub),
    el("div", { class: "tabs", role: "tablist" }, o.tabs.map(([k, n, ok]) => el("button", { class: "tab" + (o.cur === k ? " on" : ""), type: "button", role: "tab", "aria-selected": String(o.cur === k), id: `${o.kind}-tab-${k}`, onclick: () => o.go(k) }, n, ok ? icon("check") : null)))));
}

// ---------- Python code editor: line numbers + colours, still a normal text box underneath ----------
const KW = new Set("and as assert break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield True False None".split(" "));
const BI = new Set("print input len str int float bool type range list dict set tuple sorted sum min max abs round open enumerate zip isinstance repr".split(" "));
const RE = /(#[^\n]*)|([fFrRbB]{0,2}(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)/g;
const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
function paint(src) {
  let out = "", at = 0, m; RE.lastIndex = 0;
  while ((m = RE.exec(src))) {
    out += esc(src.slice(at, m.index)); at = RE.lastIndex;
    const c = m[1] ? "c" : m[2] ? "s" : m[3] ? "n" : KW.has(m[4]) ? "k" : BI.has(m[4]) ? "b" : "";
    out += c ? `<i class="${c}">${esc(m[0])}</i>` : esc(m[0]);
    if (!m[0]) break;
  }
  return out + esc(src.slice(at));
}
function codeView(src) { const p = el("pre", { class: "code" }); p.innerHTML = paint(src); return p; }
function editor(o) {   // {value, onchange, id, label, min, onrun}
  const pre = el("pre", { "aria-hidden": "true" }), gut = el("div", { class: "gut", "aria-hidden": "true" });
  const ta = el("textarea", { spellcheck: "false", autocapitalize: "off", autocorrect: "off", autocomplete: "off", wrap: "off", "aria-label": o.label || "Python code", id: o.id || "ed" + Math.random().toString(36).slice(2, 8) });
  let free = false;
  function draw() {
    const v = ta.value, n = Math.max(v.split("\n").length, o.min || 1);
    pre.innerHTML = paint(v) + "\n".repeat(Math.max(1, n - v.split("\n").length + 1));
    gut.textContent = Array.from({ length: n }, (_, i) => i + 1).join("\n");
  }
  function put(t) { if (!document.execCommand || !document.execCommand("insertText", false, t)) { ta.setRangeText(t, ta.selectionStart, ta.selectionEnd, "end"); ta.dispatchEvent(new Event("input")); } }
  ta.value = o.value || "";
  ta.addEventListener("input", () => { draw(); if (o.onchange) o.onchange(ta.value); });
  ta.addEventListener("keydown", e => {
    if (e.key === "Escape") { free = true; return; }                       // Esc then Tab leaves the box (keyboard users)
    if (e.key === "Tab" && !free && !e.shiftKey) { e.preventDefault(); put("    "); }
    else if (e.key === "Enter" && (e.ctrlKey || e.metaKey) && o.onrun) { e.preventDefault(); o.onrun(); }
    else if (e.key === "Enter" && !e.isComposing) {
      const line = ta.value.slice(0, ta.selectionStart).split("\n").pop(), ind = line.match(/^ */)[0] + (/:\s*(#.*)?$/.test(line) ? "    " : "");
      if (ind) { e.preventDefault(); put("\n" + ind); }
    }
    if (e.key !== "Tab") free = false;
  });
  draw();
  const box = el("div", { class: "ed" }, gut, el("div", { class: "edin" }, el("div", { class: "edw" }, pre, ta)));
  return { box, get value() { return ta.value; }, set value(v) { ta.value = v; draw(); if (o.onchange) o.onchange(v); }, focus() { ta.focus(); } };
}
// Turn Python's error into one plain sentence.
function explain(err) {
  const last = String(err).trim().split("\n").pop(), q = (last.match(/'([^']*)'/) || [])[1], ln = [...String(err).matchAll(/line (\d+)/g)].map(m => m[1]).pop();
  const at = ln ? ` Look at line ${ln}.` : "";
  if (/^AssertionError/.test(last)) return last.replace(/^AssertionError:?\s*/, "") || "One check did not match yet.";
  if (/EndlessLoop/.test(last)) return "This loop never stops, so the page stopped it for you. Something inside the loop has to change until the while line is no longer True." + at;
  if (/^NameError/.test(last)) return `Python does not know the name ${q || "you used"}. Check the spelling, make it before you use it, or put quotes around it if it is text.` + at;
  if (/^IndentationError|^TabError/.test(last)) return "The spaces at the start of a line are off. Lines that belong together start at the same place." + at;
  if (/^SyntaxError/.test(last)) return "Python could not read this line. Usual causes: a missing quote, a missing ) or a missing colon." + at;
  if (/^TypeError/.test(last) && /str|concatenate|\+/.test(last)) return "Text and a number cannot be joined with +. Turn the number into text with str(...)." + at;
  if (/^ValueError/.test(last)) return "That value cannot be changed into the kind you asked for." + at;
  if (/^EOFError/.test(last)) return "Your code asked for input() more times than there are answers in the input box." + at;
  if (/^ZeroDivisionError/.test(last)) return "You divided by zero." + at;
  if (/^IndexError/.test(last)) return "You asked for a place in the list that does not exist. Counting starts at 0." + at;
  if (/^KeyError/.test(last)) return `The key ${q || ""} is not in the dictionary.` + at;
  if (/^AttributeError/.test(last)) return "That kind of value does not have that command." + at;
  return "Python stopped with an error." + at;
}
// Run code and show what happened. tests may be empty (just run it).
// What you type when a program asks with input(): one line for each question. Nothing shows if the program never asks.
function typed(answers, code) {
  if (!/input\(/.test(code)) return { box: null, value: () => answers || "" };
  const t = el("textarea", { class: "ans", rows: String((answers || "").split("\n").length), spellcheck: "false", autocapitalize: "off", autocorrect: "off", id: "ty" + Math.random().toString(36).slice(2, 8) }); t.value = answers || "";
  return { box: el("div", { class: "typed" }, el("label", { class: "lab2", for: t.id }, "What gets typed when it asks", el("small", {}, "One answer on each line. Change it if you like.")), t), value: () => t.value };
}
async function runInto(out, src, tests, stdin) {
  out.replaceChildren(el("div", { class: "msg info", role: "status" }, "Running. The first run takes a few seconds."));
  let runPy; try { runPy = await PyEngine.get(); } catch (e) { out.replaceChildren(el("div", { class: "msg bad" }, "Python could not start: " + e.message + ". Check the internet and try again.")); return null; }
  await new Promise(r => setTimeout(r, 20));
  let r; try { r = runPy(src, tests || "print('PASS')", stdin || ""); } catch (e) { r = ["", "Error: " + ((e && e.message) || e), false]; }
  const printed = String(r[0] || ""), err = r[1] ? String(r[1]) : "", check = /^AssertionError/.test(err.trim().split("\n").pop()), nodes = [];
  if (printed) nodes.push(el("div", { class: "prt" }, el("span", {}, "Printed"), el("pre", { class: "out" }, printed)));
  if (err) {
    nodes.push(el("div", { class: "msg bad", role: "status" }, explain(err)));
    if (!check) nodes.push(el("details", { class: "raw" }, el("summary", {}, /EndlessLoop/.test(err) ? "Where it was running" : "See Python's own error"), el("pre", { class: "err" }, err.trim().split("\n").slice(-6).join("\n"))));
  } else if (!printed && !tests) nodes.push(el("div", { class: "msg info" }, "It ran, but nothing was printed. Use print(...) to see something."));
  out.replaceChildren(...nodes);
  return { ok: r[2] === true && !err, printed, err };
}

// ---------- quiz: same for all four courses ----------
// o = {body, qs, s, save, key:"quiz"|"best", doneKey, was, ref, name, pass(score)->nodes, retry}
const need = n => Math.ceil(n * .7);
function quiz(o) {
  const { qs, s } = o, n = qs.length, picks = {}, key = o.key || "quiz", dk = o.doneKey || "quizDone";
  const cards = qs.map((q, qi) => {
    const why = el("div", { class: "whybox" }), opts = q.options.map((t, oi) => {
      const inp = el("input", { type: "radio", name: o.name + qi, id: `${o.name}${qi}-${oi}` });
      const lab = el("label", { class: "opt" }, inp, el("span", {}, t));
      inp.addEventListener("change", () => { picks[qi] = oi; opts.forEach(x => x.classList.toggle("sel", x === lab)); tell(); });
      return lab;
    });
    return { q, why, opts, box: el("fieldset", { class: "q" }, el("legend", {}, `${qi + 1}. ${q.q}`), q.code ? codeView(q.code) : null, mixed(opts, q.q), why) };
  });
  const left = el("span", { class: "left" }), result = el("div", { role: "status" });
  const tell = () => { left.textContent = `${Object.keys(picks).length} of ${n} answered`; };
  const go = btn("Check my answers", () => {
    const miss = cards.findIndex((_, i) => picks[i] == null);
    if (miss >= 0) { result.replaceChildren(el("div", { class: "msg info" }, `Question ${miss + 1} has no answer yet.`)); cards[miss].box.scrollIntoView({ behavior: reduce() ? "auto" : "smooth", block: "center" }); return; }
    let score = 0;
    cards.forEach((c, i) => {
      const ok = picks[i] === c.q.answer; if (ok) score++;
      c.opts.forEach((l, k) => { l.classList.remove("sel"); if (k === c.q.answer) l.classList.add("right"); else if (k === picks[i]) l.classList.add("wrong"); l.querySelector("input").disabled = true; });
      c.why.replaceChildren(el("div", { class: "why" }, el("b", {}, ok ? "Correct. " : "Not quite. "), c.q.why, o.ref && c.q.ref ? el("div", { class: "ref" }, "Handbook: " + c.q.ref) : null));
    });
    const pass = score >= need(n), one = {}; one[key] = score; one[key + "Of"] = n; mergeScore(s, one, key, o.was); if (pass) s[dk] = true; o.save(); go.disabled = true;
    result.replaceChildren(el("div", { class: "msg " + (pass ? "ok" : "bad") }, pass ? `${score} of ${n}. Passed!` : `${score} of ${n}. You need ${need(n)} to pass. Read the notes under the red ones, then try again.`),
      ...(pass ? o.pass(score) : []), btn(pass ? "Take it again" : "Try again", o.retry, pass ? "alt" : "", "undo"));
  });
  if (s[dk]) o.body.append(el("div", { class: "msg ok" }, `Passed before. Best score: ${s[key] || 0} of ${s[key + "Of"] || o.was}.`));
  o.body.append(el("p", { class: "lead" }, `${n} questions. ${need(n)} right is a pass, and you can retake it as often as you like.`), el("div", { class: "quiz" }, cards.map(c => c.box)), el("div", { class: "gobar" }, go, left), result);
  tell();
}
return { typed, mixed, el, svg, icon, btn, mergeAct, mergeTurn, mergeSkip, mergeScore, skipped, setSkip, scene, trailMap, courseHome, modHead, codeView, editor, explain, runInto, quiz, need, paint, reduce };
})();
