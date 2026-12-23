// ---------- scenarios: one story, five decisions, same player for every course ----------
// o = {sc, s, body, save, next:[label, go]}
// sc = {title, setup:[text], picture:{src,alt}, needs, view, steps:[{happened, see, need, ask, options:[{t,why}], answer, picture, scene}]}
// The older stories ({situation, options:[{text,best,feedback}]}) still play here until they are rewritten.
// Choices are shuffled every time. The right one is found by its own number, never by where it sits.
const Scenario = (function () {
const el = hubEl;
const views = {};   // name -> {file, make(mount, THREE)} added by files like street.js
function modern(st) {
  if (st.happened) return st;
  return { plain: st.situation, ask: "What would you do?", options: st.options.map(o => ({ t: o.text, why: o.feedback })), answer: st.options.findIndex(o => o.best) };
}
let loading = {};
function load(src) {
  return loading[src] || (loading[src] = new Promise((ok, no) => {
    const s = document.createElement("script"), t = setTimeout(() => { delete loading[src]; no(new Error("slow")); }, 20000);
    s.src = src; s.onload = () => { clearTimeout(t); ok(); }; s.onerror = () => { clearTimeout(t); s.remove(); delete loading[src]; no(new Error("could not load " + src)); }; document.head.append(s);
  }));
}
// 3D only on a wide screen, with motion allowed and a device that is not weak or saving data
function can3d() {
  const n = navigator, weak = (n.deviceMemory && n.deviceMemory < 4) || (n.hardwareConcurrency && n.hardwareConcurrency < 4) || (n.connection && n.connection.saveData);
  if (UI.reduce() || weak || !matchMedia("(min-width:700px)").matches) return false;
  try { return !!document.createElement("canvas").getContext("webgl2"); } catch (e) { return false; }
}
// a picture that can turn into the 3D view. show(step) keeps both in step with the story.
function stage(sc) {
  const img = el("img", { alt: "", width: "1528", height: "680" }), mount = el("div", { class: "v3d", hidden: true }), bar = el("div", { class: "vbar", role: "group", "aria-label": "Where you look from" }), cap = el("figcaption", {});
  const fig = el("figure", { class: "spic" }, el("div", { class: "sbox" }, img, mount), bar, cap);
  let v = null, st = null, seat = true, dead = false;
  const seats = el("button", { type: "button", class: "pickb", onclick: () => { seat = true; look(); } }, "Driver's seat"), above = el("button", { type: "button", class: "pickb", onclick: () => { seat = false; look(); } }, "From above");
  function look() {
    const p = (st && st.picture) || sc.picture, a = p && p.above;
    if (p) { img.src = !seat && a ? a : p.src; img.alt = p.alt || ""; }
    seats.classList.toggle("on", seat); above.classList.toggle("on", !seat); seats.setAttribute("aria-pressed", String(seat)); above.setAttribute("aria-pressed", String(!seat));
    if (v) try { v.show(st.scene, seat); } catch (e) { drop(); }
  }
  function drop() { if (v) try { v.stop(); } catch (e) {} v = null; mount.hidden = true; img.hidden = false; mount.replaceChildren(); cap.textContent = sc.view ? "Tap a button to look from the other place." : ""; }
  if (sc.view) {
    bar.append(seats, above); cap.textContent = "Tap a button to look from the other place.";
    if (can3d()) (async () => {
      try {
        const V = views[sc.view]; await load(V.file); if (dead) return;
        v = V.make(mount, window.THREE, drop); mount.hidden = false; v.show(st.scene, seat); img.hidden = true; cap.textContent = "Drag the picture to look around. The buttons put you back.";
        const gone = new MutationObserver(() => { if (!fig.isConnected) { dead = true; gone.disconnect(); if (v) v.stop(); v = null; } }); gone.observe(document.body, { childList: true, subtree: true });
      } catch (e) { console.info("3D view not available, the picture stays:", e && e.message); drop(); }
    })();
  }
  return { fig, show(step) { st = step; look(); } };
}
function run(o) {
  const { sc, s, body, save } = o, S = sc.steps.map(modern), n = S.length, got = []; let k = 0;
  const setup = [].concat(sc.setup), area = el("div", {}), pic = sc.picture || sc.view ? stage(sc) : null;
  const intro = el("section", { class: "card story" }, el("h2", {}, sc.title), setup.map(t => el("p", {}, t)));
  const again = el("details", { class: "more" }, el("summary", {}, "Read the start of the story again"), setup.map(t => el("p", {}, t))); again.hidden = true;
  const was = el("div", { class: "msg ok" }, `Finished before. Best choices: ${s.scenBest || 0} of ${s.scenBestOf || 3}. You can play it again.`);
  if (s.scen) body.append(was);
  body.append(intro, again, pic ? pic.fig : "", area);
  const dots = () => el("ol", { class: "sdots", "aria-label": "Your decisions" }, S.map((x, i) => el("li", { class: got[i] == null ? (i === k ? "on" : "") : got[i] ? "yes" : "no", "aria-label": `Decision ${i + 1}` + (got[i] == null ? "" : got[i] ? ", best choice" : ", not the best choice") }, got[i] ? UI.icon("check") : String(i + 1))));
  // Python stories: a step can show a program and what it printed, and the choices can be code
  const prog = st => st.code ? el("div", { class: "scode" }, UI.codeView(st.code), st.output ? el("div", { class: "prt" }, el("span", {}, "Prints"), el("pre", { class: "out" }, st.output)) : null, st.error ? el("div", { class: "prt" }, el("span", {}, "Then stops"), el("pre", { class: "err" }, st.error)) : null) : null;
  const said = (st, op) => st.codeopts ? UI.codeView(op.t) : op.t;
  const row = (h, t) => t ? el("div", {}, el("dt", {}, h), el("dd", {}, Array.isArray(t) ? el("ul", {}, t.map(x => el("li", {}, x))) : t)) : null;
  function draw(jump) {
    if (k >= n) return finish();
    const st = S[k], fb = el("div", { role: "status" }); let done = false;
    Lesson.step(k); if (pic) pic.show(st);
    intro.hidden = k > 0; again.hidden = k === 0;
    const bs = st.options.map((op, i) => el("button", { class: "opt", type: "button", onclick: () => {
      if (done) return; done = true; const y = i === st.answer, best = st.options[st.answer]; got[k] = y;
      bs.forEach((b, j) => { if (j === st.answer) b.classList.add("right"); else if (j === i) b.classList.add("wrong"); b.disabled = true; });
      head.replaceChildren(dots());
      fb.replaceChildren(el("div", { class: "after" }, y ? el("p", {}, el("b", {}, "Best choice. "), op.why) : [el("p", {}, el("b", {}, "Why yours does not work. "), op.why), el("p", {}, el("b", {}, "Why the green one works best. "), best.why)]),
        UI.btn(k + 1 < n ? "Next decision" : "See how the story ends", () => { k++; draw(true); }, "", "next"));
    } }, said(st, op)));
    if (st.codeopts) bs.forEach(b => b.classList.add("copt"));
    const head = el("div", {}, dots()), h = el("h3", { tabindex: "-1" }, st.ask);
    const card = el("section", { class: "card dec" }, head, el("p", { class: "nth" }, `Decision ${k + 1} of ${n}`), st.plain ? el("p", {}, st.plain) : el("dl", { class: "sfacts" }, row("What happened", st.happened), row("What you can see", st.see), row(sc.needs || "What you need", st.need)), prog(st), h, el("div", { class: "opts" }, UI.mixed(bs, st.ask + (st.plain || st.happened))), fb);
    area.replaceChildren(card);
    if (jump) { (pic ? pic.fig : card).scrollIntoView({ behavior: UI.reduce() ? "auto" : "smooth", block: "start" }); h.focus({ preventScroll: true }); }
  }
  function finish() {
    was.remove();   // the old score would sit next to the new one
    const best = got.filter(Boolean).length; s.scen = true; UI.mergeScore(s, { scenBest: best, scenBestOf: n }, "scenBest", 3); save();
    area.replaceChildren(el("section", { class: "card dec" }, dots(), el("div", { class: "msg ok" }, `Story finished. You made the best choice ${best} of ${n} times.`), sc.end ? el("p", {}, sc.end) : null,
      el("h3", { tabindex: "-1" }, "The best choice each time"), el("ol", { class: "srecap" }, S.map(x => el("li", {}, el("span", {}, x.ask + " "), x.codeopts ? said(x, x.options[x.answer]) : el("b", {}, x.options[x.answer].t)))),
      el("div", { class: "gobar" }, UI.btn(o.next[0], o.next[1], "", "next"), UI.btn("Play it again", () => { k = 0; got.length = 0; draw(true); }, "alt", "undo"))));
    area.querySelector("h3").focus({ preventScroll: true }); area.scrollIntoView({ behavior: UI.reduce() ? "auto" : "smooth", block: "nearest" });
  }
  draw(false);
}
return { run, views, load };
})();
