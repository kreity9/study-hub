// ---------- Azure golf course section (own scope) ----------
// State slice "azure" = { mods: { "<id>": {quiz, quizDone, scen, scenBest, widget, act} }, check: { "<i>": true } }
// Hashes: azure, azure-module-N. Widgets live in azure.widgets.js (AZW).
const AZ = (function () {
const COURSE = __AZ_CONTENT__;
const ACT = __AZ_ACT__;
let state = Store.slice("azure");
function save() { Store.save(); }
function mergeState(remote) {
  const rm = (remote && remote.mods) || {};
  for (const id in rm) {
    const a = state.mods[id], b = rm[id];
    if (!b || typeof b !== "object") continue;
    if (!a) { state.mods[id] = b; continue; }
    a.quizDone = a.quizDone || b.quizDone; a.scen = a.scen || b.scen; a.widget = a.widget || b.widget;
    UI.mergeAct(a, b); UI.mergeSkip(a, b); UI.mergeScore(a, b, "quiz", 4);
    a.scenBest = Math.max(a.scenBest || 0, b.scenBest || 0);
  }
  const rc = (remote && remote.check) || {};
  for (const k in rc) if (rc[k]) state.check[k] = true;
}
Store.register("azure", mergeState);
function ms(id) { return state.mods[id] || (state.mods[id] = { quiz: 0, quizDone: false, scen: false, scenBest: 0, widget: false }); }
function modDone(id) { const s = state.mods[id]; return !!(s && s.quizDone && s.scen); }
const N = COURSE.modules.length;
function past(i) { const id = COURSE.modules[i].id; return modDone(id) || UI.skipped(ms(id)); }
function unlocked(i) { return i === 0 || past(i - 1) || past(i); }
function stateOf(m, i) { return modDone(m.id) ? "done" : UI.skipped(ms(m.id)) ? "skipped" : unlocked(i) ? "open" : "locked"; }
function skip(i) { UI.setSkip(ms(COURSE.modules[i].id), true); save(); }

const app = document.getElementById("azure-app");
const el = hubEl;
const LAB = { VERIFIED: "v", REPORTED: "r", "NOT CONFIRMED": "n" };
function lab(l) { return l ? el("span", { class: "lab " + (LAB[l] || "n") }, l) : null; }
function svgBox(svg, caption) {
  const d = el("div", { class: "fig" });
  d.innerHTML = String(svg).replace(/<script[\s\S]*?<\/script>/gi, "").replace(/\son\w+\s*=/gi, " data-x=");
  if (caption) d.append(el("div", { class: "cap" }, caption));
  return d;
}
function table(t) {
  return el("div", { style: "overflow-x:auto" }, el("table", {},
    el("thead", {}, el("tr", {}, t.head.map(h => el("th", {}, h)))),
    el("tbody", {}, t.rows.map(r => el("tr", {}, r.map(c => el("td", {}, c)))))));
}

// ---------- Home ----------
let armed = 0;
function home() {
  Hub.nav("azure");
  UI.courseHome({
    app, kind: "azure", word: "Hole", title: "Azure on the golf course", sub: `${N} holes, about ${Math.round(COURSE.modules.reduce((a, m) => a + m.minutes, 0) / 60)} hours. Hands-on demos that run right here, so you need no Azure account.`,
    rule: "Finish the scenario and pass the quiz to open the next hole. If your progress did not save, skip ahead. You can undo a skip.",
    mods: COURSE.modules.map((m, i) => ({ id: m.id, title: m.title, min: m.minutes, state: stateOf(m, i), bits: [["Scenario", ms(m.id).scen], ["Quiz", ms(m.id).quizDone]] })),
    open: i => openMod(i), skipTo: i => { for (let k = 0; k < i; k++) if (!past(k)) skip(k); openMod(i); },
    unskip: i => { UI.setSkip(ms(COURSE.modules[i].id), false); save(); home(); },
    after: el("div", {}, checklist(), el("details", { class: "more" }, el("summary", {}, "Where the lessons come from, and starting over"), about(),
      UI.btn("Erase my progress in this course", e => { if (Date.now() - armed < 4000) { armed = 0; state = Store.reset("azure"); save(); home(); } else { armed = Date.now(); e.target.textContent = "Tap again to erase it"; } }, "alt")))
  });
}
function about() {
  return [el("p", {}, `Built on the official AZ-900 study guide (${COURSE.research.outline}). Every fact in the lessons carries a label:`),
      el("p", {}, lab("VERIFIED"), " read on an official Microsoft page on ", COURSE.research.checked, ". ", lab("REPORTED"), " from a second-hand source. ", lab("NOT CONFIRMED"), " not checked on a page; double-check before you rely on it."),
      el("ul", {}, COURSE.research.sources.map(s => el("li", {}, s.note + " ", lab(s.label), " ", el("a", { href: s.url, target: "_blank", rel: "noopener" }, s.url)))),
      el("p", {}, el("b", {}, "NOT CONFIRMED (not read on an official page):")),
      el("ul", {}, COURSE.unverified_notes.map(n => el("li", {}, n))),
      el("p", {}, el("small", {}, "Prices and dollar amounts inside the toys are made-up round numbers for practice. They are not real Azure prices."))];
}
function checklist() {
  const c = COURSE.checklist, box = el("div", { class: "card", style: "margin-top:18px" });
  const n = c.items.filter((_, k) => state.check[k]).length;
  box.append(el("h3", {}, c.title), el("p", {}, c.intro), el("p", { class: "sub" }, `${n} of ${c.items.length} ticked`));
  c.items.forEach((it, k) => {
    const inp = el("input", { type: "checkbox" }); inp.checked = !!state.check[k];
    inp.addEventListener("change", () => { if (inp.checked) state.check[k] = true; else delete state.check[k]; save(); home(); });
    box.append(el("label", { class: "chk" }, inp, el("span", {}, it)));
  });
  return el("div", {}, el("h2", {}, "Final checklist"), box);
}


// ---------- Module ----------
function openMod(i, t) {
  const tab = t || "lesson", m = COURSE.modules[i], s = ms(m.id), body = el("div", { class: "in" });
  Hub.nav("azure-module-" + m.id, tab);
  app.replaceChildren(UI.modHead({
    kind: "azure", word: "Hole", m, sub: `Hole ${m.id} of ${N}, about ${m.minutes} minutes. AZ-900 area: ${m.area}`, s, done: modDone(m.id), cur: tab, back: home, go: k => openMod(i, k),
    tabs: [["lesson", "Lesson"], ["widget", "Try it", s.widget], ["activity", "Activities", activityTab.done(m.id)], ["scenario", "Scenario", s.scen], ["quiz", "Quiz", s.quizDone], ["recap", "Recap"]],
    skip: () => { skip(i); i + 1 < N ? openMod(i + 1) : home(); }, unskip: () => { UI.setSkip(s, false); save(); openMod(i, tab); }
  }), body);
  ({ lesson, widget: widgetTab, activity: activityTab, scenario, quiz, recap })[tab](m, body, i);
  window.scrollTo(0, 0);
}
function lesson(m, body, i) {
  body.append(el("section", { class: "les first" }, el("h2", {}, "What you will be able to do"), el("ul", { class: "goals" }, m.goals.map(g => el("li", {}, g))),
    m.video ? el("details", { class: "more" }, el("summary", {}, "Watch the lesson video"), el("video", { src: m.video, controls: true, preload: "metadata", playsinline: true })) : null));
  for (const sec of m.lesson) {
    const c = el("div", { class: "card" }, el("h3", {}, sec.heading, lab(sec.label)), el("p", {}, sec.text));
    if (sec.terms) c.append(el("ul", {}, sec.terms.map(([t, d]) => el("li", {}, el("span", { class: "term" }, t + ": "), d))));
    if (sec.table) c.append(table(sec.table));
    if (sec.figure) c.append(svgBox(sec.figure, sec.caption));
    if (sec.golf) c.append(el("div", { class: "msg golf" }, "In golf terms: " + sec.golf));
    body.append(c);
  }
  body.append(el("button", { onclick: () => openMod(i, "widget") }, "Next: try it yourself"));
}
function widgetTab(m, body, i) {
  const w = m.widget, s = ms(m.id);
  const box = el("div", { class: "card" }, el("h3", {}, w.title), el("p", {}, w.intro));
  body.append(box);
  const inner = el("div", {}); box.append(inner);
  try { AZW[w.type](w.data, inner, () => { if (!s.widget) { s.widget = true; save(); } }, el); }
  catch (e) { inner.append(el("div", { class: "msg bad" }, "This toy failed to load.")); }
  body.append(el("button", { onclick: () => openMod(i, "activity") }, "Next: activities"));
}

// ---------- Scenario ----------
function scenario(m, body, i) {
  const sc = m.scenario, s = ms(m.id); let k = 0, best = 0;
  const area = el("div", {});
  body.append(el("div", { class: "card" }, el("h3", {}, sc.title), el("p", {}, sc.setup)), area);
  if (s.scen) body.prepend(el("div", { class: "msg ok" }, `Scenario finished before (best choices: ${s.scenBest} of ${sc.steps.length}). You can replay it.`));
  function draw() {
    if (k >= sc.steps.length) {
      s.scen = true; s.scenBest = Math.max(s.scenBest || 0, best); save();
      area.replaceChildren(el("div", { class: "msg ok" }, `Scenario complete. You made the best choice ${best} of ${sc.steps.length} times.`),
        el("button", { onclick: () => openMod(i, "quiz") }, "Next: quiz"));
      return;
    }
    const st = sc.steps[k], fb = el("div", {}); let done = false;
    area.replaceChildren(el("div", { class: "card" }, el("small", {}, `Decision ${k + 1} of ${sc.steps.length}`), el("p", {}, st.situation),
      st.options.map(o => { const b = el("div", { class: "opt", role: "button", tabindex: "0", onclick: () => {
        if (done) return; done = true; if (o.best) best++;
        b.classList.add(o.best ? "right" : "wrong");
        fb.replaceChildren(el("div", { class: "why" }, (o.best ? "Best choice. " : "Not the best. ") + o.feedback), !o.best ? el("div", { class: "why" }, "Better: " + st.options.find(x => x.best).text) : "",
          el("button", { onclick: () => { k++; draw(); } }, k + 1 < sc.steps.length ? "Next decision" : "Finish scenario"));
      } }, o.text); return b; }), fb));
  }
  draw();
}

// ---------- Quiz ----------
function quiz(m, body, i) {
  const s = ms(m.id);
  UI.quiz({ body, qs: m.quiz, s, save, was: 4, name: "azure" + m.id + "q", retry: () => openMod(i, "quiz"), pass: () => [UI.btn(modDone(m.id) ? "Hole finished. See the recap" : "See the recap", () => openMod(i, "recap"), "", "next")] });
}

// ---------- Recap ----------
function recap(m, body, i) {
  const r = m.recap;
  body.append(el("div", { class: "card" }, el("h3", {}, "What you learned on this hole"), el("ul", {}, r.points.map(p => el("li", {}, p)))),
    el("div", { class: "card" }, el("h3", {}, "Words to know"), el("ul", {}, r.terms.map(([t, d]) => el("li", {}, el("span", { class: "term" }, t + ": "), d)))),
    el("div", { class: "msg golf" }, r.golf));
  if (!modDone(m.id)) body.append(el("div", { class: "msg info" }, "To finish this hole: " + [ms(m.id).scen ? null : "do the scenario", ms(m.id).quizDone ? null : `pass the quiz (${UI.need(m.quiz.length)} of ${m.quiz.length})`].filter(Boolean).join(" and ") + "."));
  else if (i + 1 < COURSE.modules.length) body.append(el("button", { onclick: () => openMod(i + 1) }, `Next hole: ${COURSE.modules[i + 1].title}`));
  else body.append(el("div", { class: "msg ok" }, "You finished all 8 holes! Open the final checklist on the course page."), el("button", { onclick: home }, "Course page and checklist"));
}

const activityTab = makeActivityTab({ ms, ACT, save, openMod });
function openById(id, t) { const k = COURSE.modules.findIndex(m => m.id == id); if (k >= 0 && unlocked(k)) openMod(k, t); else home(); }
function progress() { const st = COURSE.modules.map(stateOf); return { done: st.filter(x => x === "done").length, total: N, title: COURSE.title, states: st, next: COURSE.modules[st.indexOf("open")] }; }
return { home, openById, progress };
})();
