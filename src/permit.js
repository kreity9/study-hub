// ---------- Permit study section (own scope) ----------
const PERMIT = (function () {
const COURSE = __PERMIT_CONTENT__, ACT = __PERMIT_ACT__;
const PASS = 0.8, READY = 0.9, STREAK = 3, TESTLEN = 20;
let state = Store.slice("permit");
function save() { Store.save(); }
function mergeState(r) {
  for (const id in (r.mods || {})) { const a = state.mods[id], b = r.mods[id]; if (!a) state.mods[id] = b; else { UI.mergeScore(a, b, "best", 8); UI.mergeSkip(a, b); UI.mergeAct(a, b); UI.mergeTurn(a, b); if (a.scenBest || b.scenBest) UI.mergeScore(a, b, "scenBest", 5); if (a.scen || b.scen) a.scen = true; a.done = a.done || b.done; } }
  const seen = new Set(state.tests.map(t => t.at));
  for (const t of (r.tests || [])) if (!seen.has(t.at)) state.tests.push(t);
  state.tests.sort((x, y) => x.at - y.at); state.tests = state.tests.slice(-60);
}
Store.register("permit", mergeState);
const app = document.getElementById("permit-app");
const el = hubEl;
function shuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function ms(id) { return state.mods[id] || (state.mods[id] = { best: 0, done: false }); }
function streak() { let n = 0; for (let i = state.tests.length - 1; i >= 0; i--) { const t = state.tests[i]; if (t.score / t.total >= READY) n++; else break; } return n; }

const N = COURSE.modules.length;
function stateOf(m) { return ms(m.id).done ? "done" : UI.skipped(ms(m.id)) ? "skipped" : "open"; }
function skip(i) { UI.setSkip(ms(COURSE.modules[i].id), true); save(); }
let armed = 0;
function home() {
  Hub.nav("permit");
  const tests = state.tests, last = tests.slice(-5).reverse(), st = streak();
  const avg = tests.length ? Math.round(tests.slice(-5).reduce((a, t) => a + t.score / t.total, 0) / Math.min(5, tests.length) * 100) : null;
  UI.courseHome({
    app, kind: "permit", word: "Module", title: "California permit study", sub: "Lessons and quizzes from the official California Driver Handbook.",
    rule: "Every module is open, so take them in any order. Then take practice tests until you are ready.",
    mods: COURSE.modules.map(m => ({ id: m.id, title: m.title, min: m.minutes, state: stateOf(m), bits: [["Quiz", ms(m.id).done]] })),
    open: i => openMod(i), skipTo: i => openMod(i), unskip: i => { UI.setSkip(ms(COURSE.modules[i].id), false); save(); home(); },
    before: el("section", { class: "tests" }, el("h2", {}, "Practice tests"),
      el("div", { class: "stats" }, [[String(tests.length), "taken"], [avg == null ? "none yet" : avg + "%", "average of your last 5"], [`${st} of ${STREAK}`, "in a row at 90% or higher"]].map(([a, b]) => el("div", { class: "stat" }, el("b", {}, a), b))),
      st >= STREAK ? el("div", { class: "msg ok" }, "You are ready. Tell Claude and we will book your DMV test.") : el("p", {}, `Goal: 90% or higher, ${STREAK} tests in a row. The real pass mark is 80%.`),
      last.length ? el("p", {}, "Your latest scores: " + last.map(t => `${t.score} of ${t.total}`).join(", ")) : null,
      UI.btn("Start a 20-question practice test", () => startTest(), "", "play"),
      el("p", {}, "New: 100 extra questions made from the handbook. Do a quick 10, pick a topic, or go over the ones you missed. Those scores stay on this phone or computer and don't count in the numbers above."),
      UI.btn("Open the 100 new questions", () => { location.href = "permit-practice/"; }, "alt", "play")),
    after: el("details", { class: "more" }, el("summary", {}, "About the real test, and starting over"), el("ul", {}, COURSE.test_notes.map(n => el("li", {}, n))), el("p", {}, el("small", {}, "Source: " + COURSE.source)),
      UI.btn("Erase my permit progress", e => { if (Date.now() - armed < 4000) { armed = 0; state = Store.reset("permit"); save(); home(); } else { armed = Date.now(); e.target.textContent = "Tap again to erase it"; } }, "alt"))
  });
  const ss = COURSE.modules.map(stateOf), done = ss.filter(x => x === "done").length, body = app.querySelector(":scope > .in");   // the sides of the course page
  Lesson.sides(body, { kind: "permit", title: "Modules", parts: COURSE.modules.map((m, i) => ({ label: m.title, node: document.getElementById("permit-st-" + m.id).closest("li"), done: () => ss[i] === "done" })),
    right: k => { const m = COURSE.modules[k]; return [Lesson.card("In module " + m.id, m.picture ? el("img", { src: m.picture.src, alt: "", width: "1528", height: "680" }) : null, el("ul", { class: "rgoals" }, m.lesson.map(c => el("li", {}, c.heading)))), Lesson.card("Your progress", Lesson.meter(done, N, "modules finished"))]; } });
}

function openMod(i, t) {
  const tab = t || "lesson", m = COURSE.modules[i], s = ms(m.id), body = el("div", { class: "in" });
  Hub.nav("permit-module-" + m.id, tab);
  app.replaceChildren(UI.modHead({
    kind: "permit", word: "Module", m, sub: `Module ${m.id} of ${N}, about ${m.minutes} minutes`, s, done: s.done, cur: tab, back: home, go: k => openMod(i, k),
    tabs: [["lesson", "Lesson"], ...(ACT[m.id] ? [["activity", "Activities", activityTab.done(m.id)]] : []), ...(m.scenario ? [["scenario", "Scenario", s.scen]] : []), ["quiz", "Quiz", s.done]],
    skip: () => { skip(i); i + 1 < N ? openMod(i + 1) : home(); }, unskip: () => { UI.setSkip(s, false); save(); openMod(i, tab); }
  }), body);
  if (tab === "activity" && ACT[m.id]) activityTab(m, body, i); else if (tab === "scenario" && m.scenario) scenario(m, body, i); else if (tab === "quiz") quizTab(m, body, i); else lesson(m, body, i);
  if (Lesson.is(m)) addSides(m, body, i, tab, s);
  window.scrollTo(0, 0);
}
const activityTab = makeActivityTab({ ms, ACT, save, openMod });
function scenario(m, body, i) { Scenario.run({ sc: m.scenario, s: ms(m.id), body, save, next: ["Next: quiz", () => openMod(i, "quiz")] }); }
// Left: where you are on this page. Right: help that fits the page. Activities, scenario and quiz never show key words.
function addSides(m, body, i, tab, s) {
  const C = Lesson.card, act = ACT[m.id], kinds = [...body.querySelectorAll("[data-act]")], qs = [...body.querySelectorAll("fieldset.q")];
  const turns = () => m.lesson.filter(c => (s.turn || {})[c.id]).length, acts = () => kinds.filter(x => (s.act || {})[x.dataset.act]).length;
  const todo = () => C("This module", Lesson.checklist([[`Your turns: ${turns()} of ${m.lesson.length}`, turns() === m.lesson.length], ["Activities", activityTab.done(m.id)], ["Scenario", s.scen], ["Quiz", s.done]]), el("p", {}, "Passing the quiz finishes the module. The rest is practice."));
  const P = {
    lesson: { title: "In this lesson", parts: m.lesson.map(c => ({ label: c.heading, node: document.getElementById(Lesson.id("permit", m, c)), done: () => (s.turn || {})[c.id] })),
      right: k => [C("Key words here", el("dl", { class: "rwords" }, m.lesson[k].terms.map(([w, d]) => el("div", {}, el("dt", {}, w), el("dd", {}, d))))), C("On the road", el("img", { src: m.picture.src, alt: "", width: "1528", height: "680" }), el("p", {}, m.lesson[k].cue)), C("Your progress", Lesson.meter(turns(), m.lesson.length, "turns done"))] },
    activity: { title: "Activities", parts: kinds.map(x => ({ label: act[x.dataset.act].title, node: x, done: () => (s.act || {})[x.dataset.act] })), right: () => [C("How this works", el("p", {}, "Nothing here is graded. A wrong pick tells you why, and you can try again as many times as you want.")), C("Your progress", Lesson.meter(acts(), kinds.length, "activities done")), todo()] },
    scenario: { title: m.scenario.title, parts: m.scenario.steps.map((x, k) => ({ label: "Decision " + (k + 1), node: null })), right: () => [C("How this works", el("p", {}, "One story, five decisions. The choices sit in a new order each time, so read them all. After each pick you see why it works or why it does not. Reach the end and the story counts as finished.")), todo()] },
    quiz: { title: "Questions", grid: true, parts: qs.map(q => ({ node: q, done: () => !!q.querySelector("input:checked") })), right: () => { const n = qs.filter(q => q.querySelector("input:checked")).length; return [C("How this works", el("p", {}, `Get ${UI.need(m.quiz.length)} of ${m.quiz.length} right to pass. You can take it again as often as you want.`), s.best ? el("p", {}, `Best so far: ${s.best} of ${s.bestOf || 8}.`) : null), C("Your progress", Lesson.meter(n, qs.length, "answered")), todo()]; } }
  };
  Lesson.sides(body, Object.assign({ kind: "permit" }, P[tab] || P.lesson));
}
function lesson(m, body, i) {
  if (Lesson.is(m)) { Lesson.render({ kind: "permit", m, body, s: ms(m.id), save, next: ["Next: activities", () => openMod(i, "activity")] }); return; }
  body.append(el("section", { class: "les first" }, el("h2", {}, "What you will be able to do"), el("ul", { class: "goals" }, m.goals.map(g => el("li", {}, g)))));
  for (const sec of m.lesson) body.append(el("div", { class: "card" }, el("h3", {}, sec.heading), el("p", {}, sec.text), sec.key && sec.key.length ? el("div", { class: "key" }, el("b", {}, "Remember:"), el("ul", {}, sec.key.map(k => el("li", {}, k)))) : null));
  body.append(el("button", { onclick: () => openMod(i, "quiz") }, "Take the quiz"));
}
// shared question renderer: returns {box, grade()}
function questionSet(qs, showRef) {
  const picks = {}, rows = [], box = el("div", {});
  qs.forEach((q, qi) => {
    const wrap = el("div", { class: "card" }, el("h3", {}, `Question ${qi + 1}`), el("p", { style: "white-space:pre-wrap" }, q.q));
    const labs = q.options.map((o, oi) => {
      const lab = el("label", { class: "opt" }, el("input", { type: "radio", name: "q" + qi }), el("span", {}, o));
      lab.querySelector("input").addEventListener("change", () => { picks[qi] = oi; labs.forEach(x => x.classList.toggle("sel", x === lab)); });
      return lab;
    });
    rows.push(labs); wrap.append(...UI.mixed(labs, q.q));
    wrap.append(el("div", { class: "whybox" })); box.append(wrap);
  });
  function grade() {
    let score = 0;
    box.querySelectorAll(".card").forEach((c, qi) => {
      const q = qs[qi];
      rows[qi].forEach((o, oi) => { o.classList.remove("sel"); if (oi === q.answer) o.classList.add("right"); else if (oi === picks[qi]) o.classList.add("wrong"); o.querySelector("input").disabled = true; });
      const ok = picks[qi] === q.answer; if (ok) score++;
      c.querySelector(".whybox").replaceChildren(el("div", { class: "why" }, (ok ? "Correct. " : "Not quite. ") + q.why, showRef && q.ref ? el("div", { class: "ref" }, "Handbook: " + q.ref) : null));
    });
    return score;
  }
  return { box, grade, answered: () => Object.keys(picks).length };
}
function quizTab(m, body, i) {
  UI.quiz({ body, qs: shuffle(m.quiz), s: ms(m.id), save, key: "best", doneKey: "done", was: 8, ref: true, name: "pm" + m.id + "q", retry: () => openMod(i, "quiz"),
    pass: () => [i + 1 < N ? UI.btn("Next module", () => openMod(i + 1), "", "next") : UI.btn("Take a practice test", () => startTest(), "", "play")] });
}
function startTest() {
  Hub.nav("permit-test");
  const all = COURSE.pool.concat(COURSE.modules.flatMap(m => m.quiz)), seen = new Set(), uniq = [];
  for (const q of shuffle(all)) { if (!seen.has(q.q)) { seen.add(q.q); uniq.push(q); } }
  const qs = uniq.slice(0, TESTLEN), set = questionSet(qs, true), res = el("div", {});
  const btn = el("button", { onclick: () => {
    const left = qs.length - set.answered();
    if (left > 0) { res.replaceChildren(el("div", { class: "msg info" }, `${left} question${left > 1 ? "s" : ""} not answered yet. Answer all of them first.`)); return; }
    const sc = set.grade(); state.tests.push({ at: Date.now(), score: sc, total: qs.length }); state.tests = state.tests.slice(-60); save(); btn.disabled = true;
    const pass = sc / qs.length >= PASS, great = sc / qs.length >= READY;
    res.replaceChildren(el("div", { class: "msg " + (pass ? "ok" : "bad") }, `${sc} of ${qs.length} (${Math.round(sc / qs.length * 100)}%). ` + (great ? "Ready-level score!" : pass ? "A pass, but aim for 90%+." : "Below the 80% pass mark. Review the explanations below.")),
      el("button", { onclick: startTest }, "Another practice test"), el("button", { class: "alt", onclick: home }, "Back to home"));
    res.scrollIntoView({ behavior: "smooth", block: "center" });
  } }, "Finish and grade the test");
  app.replaceChildren(el("header", { class: "band small" }, UI.scene("permit"), el("div", { class: "in" }, el("div", { class: "toprow" }, UI.btn("Permit course", home, "ghost", "back")), el("h1", {}, "Practice test"), el("p", {}, `${qs.length} random questions. The pass mark is 80%. You see the explanations after you finish.`))),
    el("div", { class: "in" }, set.box, btn, res));
  const cards = [...set.box.querySelectorAll(".card")], old = state.tests.slice(-5).reverse().map(t => `${t.score} of ${t.total}`), need = Math.ceil(qs.length * PASS);   // the sides: questions on the left, help on the right
  Lesson.sides(app.querySelector(":scope > .in"), { kind: "permit", title: "Questions", grid: true, parts: cards.map(c => ({ node: c, done: () => !!c.querySelector("input:checked") })),
    right: () => [Lesson.card("How this works", el("p", {}, `Get ${need} of ${qs.length} right to pass. Aim for ${Math.ceil(qs.length * READY)} or more, ${STREAK} tests in a row. Then you are ready for the real test.`), el("p", {}, "The questions come from all ten modules. Each test is a new mix.")),
      Lesson.card("Your progress", Lesson.meter(set.answered(), qs.length, "answered")), Lesson.card("Your last tests", el("p", {}, old.length ? old.join(", ") : "None yet. This is your first one."))] });
  window.scrollTo(0, 0);
}
function openById(id, t) { const idx = COURSE.modules.findIndex(m => m.id == id); if (idx >= 0) openMod(idx, t); else home(); }
function progress() { const st = COURSE.modules.map(stateOf); return { done: st.filter(x => x === "done").length, total: N, title: COURSE.title, states: st, next: COURSE.modules[st.indexOf("open")], tests: state.tests.length, streak: streak(), need: STREAK }; }
return { home, openById, startTest, progress };
})();
