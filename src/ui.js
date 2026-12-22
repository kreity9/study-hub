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
// The front page picture: one mountain, one run per course, one dot per module.
function trailMap(runs, open) {
  const box = el("div", { class: "map" });
  function draw() {
    const narrow = box.clientWidth < 700, stack = box.clientWidth < 960, H = narrow ? 640 : 560, W = narrow ? 600 : Math.max(stack ? 700 : 1100, H * box.clientWidth / (box.clientHeight || 560)), cx = narrow ? 300 : stack ? W / 2 : Math.min(W / 2 + 90, 1090), k = narrow ? .78 : 1;
    const X = (dx) => cx + dx * k, base = H - 74;
    const shapes = [
      [[-26, 120], [-96, 190], [-150, 250], [-250, 312], [-236, 376], [-330, base]],
      [[-8, 138], [-50, 214], [8, 268], [-86, 336], [-54, 392], [-116, base]],
      [[14, 132], [62, 206], [24, 280], [110, 334], [58, 398], [104, base]],
      [[28, 112], [118, 184], [170, 244], [214, 306], [262, 372], [326, base]]];
    const paths = runs.map((r, i) => `<path class="run0" d="${smooth(shapes[i].map(p => [X(p[0]), p[1]]))}"/><path class="run r-${r.k}" data-i="${i}" d="${smooth(shapes[i].map(p => [X(p[0]), p[1]]))}"/>`).join("");
    box.innerHTML = `<div class="mappic ${narrow ? "sc-phone" : "sc-map"}"></div><svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Trail map: ${runs.map(r => `${r.name} ${r.done} of ${r.total}`).join(", ")}">${paths}<g class="dots"></g></svg>`;
    // line the picture up with the runs: its peak is at 1090 (wide) or 350 (phone)
    const cw = box.clientWidth, ch = box.clientHeight, z = Math.max(cw / W, ch / H), pic = narrow ? [350, 700] : [1090, 2400];
    box.querySelector(".mappic").style.cssText = `left:${(cw - W * z) / 2 + (cx - pic[0]) * z}px;top:${ch - H * z}px;width:${pic[1] * z}px;height:${H * z}px`;
    const g = box.querySelector(".dots");
    runs.forEach((r, i) => {
      const p = box.querySelector(`.run[data-i="${i}"]`), L = p.getTotalLength(); let s = "";
      for (let n = 0; n < r.total; n++) { const q = p.getPointAtLength(L * (.05 + .88 * n / (r.total - 1))); s += `<circle class="dot r-${r.k} ${r.states[n]}" cx="${q.x}" cy="${q.y}" r="${r.states[n] === "done" ? 8.5 : 7}"/>`; }
      g.insertAdjacentHTML("beforeend", s);
    });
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
async function runInto(out, src, tests, stdin) {
  out.replaceChildren(el("div", { class: "msg info", role: "status" }, "Running. The first run takes a few seconds."));
  let runPy; try { runPy = await PyEngine.get(); } catch (e) { out.replaceChildren(el("div", { class: "msg bad" }, "Python could not start: " + e.message + ". Check the internet and try again.")); return null; }
  await new Promise(r => setTimeout(r, 20));
  let r; try { r = runPy(src, tests || "print('PASS')", stdin || ""); } catch (e) { r = ["", "Error: " + ((e && e.message) || e), false]; }
  const printed = String(r[0] || ""), err = r[1] ? String(r[1]) : "", check = /^AssertionError/.test(err.trim().split("\n").pop()), nodes = [];
  if (printed) nodes.push(el("div", { class: "prt" }, el("span", {}, "Printed"), el("pre", { class: "out" }, printed)));
  if (err) {
    nodes.push(el("div", { class: "msg bad", role: "status" }, explain(err)));
    if (!check) nodes.push(el("details", { class: "raw" }, el("summary", {}, "See Python's own error"), el("pre", { class: "err" }, err.trim().split("\n").slice(-6).join("\n"))));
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
    return { q, why, opts, box: el("fieldset", { class: "q" }, el("legend", {}, `${qi + 1}. ${q.q}`), q.code ? codeView(q.code) : null, opts, why) };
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
return { el, svg, icon, btn, mergeAct, mergeTurn, mergeSkip, mergeScore, skipped, setSkip, scene, trailMap, courseHome, modHead, codeView, editor, explain, runInto, quiz, need, paint, reduce };
})();
