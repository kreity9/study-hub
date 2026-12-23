// ---------- Azure golf course section (own scope) ----------
// State slice "azure" = { mods: { "<id>": {quiz, quizDone, scen, scenBest, widget, act, turn} }, check: { "<i>": true } }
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
    UI.mergeAct(a, b); UI.mergeTurn(a, b); UI.mergeSkip(a, b); UI.mergeScore(a, b, "quiz", 4);
    UI.mergeScore(a, b, "scenBest", 3);   // the first stories had 3 decisions, new ones have 5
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
const lab = Lesson.label;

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
  const st = COURSE.modules.map(stateOf), done = st.filter(x => x === "done").length, body = app.querySelector(":scope > .in");   // the sides of the course page
  Lesson.sides(body, { kind: "azure", title: "Holes", parts: COURSE.modules.map((m, i) => ({ label: m.title, node: document.getElementById("azure-st-" + m.id).closest("li"), done: () => st[i] === "done" })),
    right: k => { const m = COURSE.modules[k]; return [Lesson.card("On hole " + m.id, m.picture ? el("img", { src: m.picture.src, alt: "", width: "1528", height: "680" }) : null, el("ul", { class: "rgoals" }, m.goals.map(g => el("li", {}, g)))), Lesson.card("Your progress", Lesson.meter(done, N, "holes finished"))]; } });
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
  addSides(m, body, i, tab, s);
  window.scrollTo(0, 0);
}
// Left: where you are on this page. Right: help that fits the page. Activities and quiz never show key words.
function addSides(m, body, i, tab, s) {
  const C = Lesson.card, act = ACT[m.id], kinds = [...body.querySelectorAll("[data-act]")], qs = [...body.querySelectorAll("fieldset.q")], cards = [...body.querySelectorAll(":scope > .card")];
  const turns = () => m.lesson.filter(c => (s.turn || {})[c.id]).length, acts = () => kinds.filter(x => (s.act || {})[x.dataset.act]).length;
  const todo = () => C("This hole", Lesson.checklist([[`Your turns: ${turns()} of ${m.lesson.length}`, turns() === m.lesson.length], ["Try it", s.widget], ["Activities", activityTab.done(m.id)], ["Scenario", s.scen], ["Quiz", s.quizDone]]));
  const P = {
    lesson: { title: "In this lesson", parts: m.lesson.map(c => ({ label: c.heading, node: document.getElementById(Lesson.id("azure", m, c)), done: () => (s.turn || {})[c.id] })),
      right: k => [C("Key words here", el("dl", { class: "rwords" }, m.lesson[k].terms.map(([w, d]) => el("div", {}, el("dt", {}, w), el("dd", {}, d))))), C("On the golf course", el("img", { src: m.picture.src, alt: "", width: "1528", height: "680" }), el("p", {}, m.lesson[k].cue)), C("Your progress", Lesson.meter(turns(), m.lesson.length, "turns done"))] },
    widget: { title: "On this page", parts: [{ label: m.widget.title, node: cards[0], done: () => s.widget }], right: () => [C("Things to try", el("ol", { class: "rtry" }, m.widget.tries.map(t => el("li", {}, t)))), todo()] },
    activity: { title: "Activities", parts: kinds.map(x => ({ label: act[x.dataset.act].title, node: x, done: () => (s.act || {})[x.dataset.act] })), right: () => [C("How this works", el("p", {}, "Nothing here is graded. A wrong pick tells you why, and you can try again as many times as you want.")), C("Your progress", Lesson.meter(acts(), kinds.length, "activities done")), todo()] },
    scenario: { title: m.scenario.title, parts: m.scenario.steps.map((x, k) => ({ label: "Decision " + (k + 1), node: null })), right: () => [C("How this works", el("p", {}, "One story, five decisions. The choices sit in a new order each time, so read them all. After each pick you see why it works or why it does not. Reach the end and the story counts as finished.")), todo()] },
    quiz: { title: "Questions", grid: true, parts: qs.map(q => ({ node: q, done: () => !!q.querySelector("input:checked") })), right: () => { const n = qs.filter(q => q.querySelector("input:checked")).length; return [C("How this works", el("p", {}, `Get ${UI.need(m.quiz.length)} of ${m.quiz.length} right to pass. You can take it again as often as you want.`), s.quiz ? el("p", {}, `Best so far: ${s.quiz} of ${s.quizOf || 4}.`) : null), C("Your progress", Lesson.meter(n, qs.length, "answered")), todo()]; } },
    recap: { title: "On this page", parts: [{ label: "What you learned", node: cards[0] }, { label: "Words to know", node: cards[1] }], right: () => [todo()] }
  };
  Lesson.sides(body, Object.assign({ kind: "azure" }, P[tab]));
}
function lesson(m, body, i) { Lesson.render({ kind: "azure", m, body, s: ms(m.id), save, next: ["Next: try it yourself", () => openMod(i, "widget")] }); }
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
  Scenario.run({ sc: m.scenario, s: ms(m.id), body, save, next: ["Next: quiz", () => openMod(i, "quiz")] });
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
