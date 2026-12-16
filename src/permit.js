// ---------- Permit study section (own scope) ----------
const PERMIT = (function () {
const COURSE = __PERMIT_CONTENT__;
const PASS = 0.8, READY = 0.9, STREAK = 3, TESTLEN = 20;
let state = Store.slice("permit");
function save() { Store.save(); }
function mergeState(r) {
  for (const id in (r.mods || {})) { const a = state.mods[id], b = r.mods[id]; if (!a) state.mods[id] = b; else { a.best = Math.max(a.best || 0, b.best || 0); a.done = a.done || b.done; } }
  const seen = new Set(state.tests.map(t => t.at));
  for (const t of (r.tests || [])) if (!seen.has(t.at)) state.tests.push(t);
  state.tests.sort((x, y) => x.at - y.at); state.tests = state.tests.slice(-60);
}
Store.register("permit", mergeState);
const app = document.getElementById("permit-app");
function el(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const k in (attrs || {})) { if (k === "class") e.className = attrs[k]; else if (k.startsWith("on")) e.addEventListener(k.slice(2), attrs[k]); else e.setAttribute(k, attrs[k]); }
  for (const c of kids.flat()) if (c != null) e.append(c.nodeType ? c : document.createTextNode(c));
  return e;
}
function shuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function ms(id) { return state.mods[id] || (state.mods[id] = { best: 0, done: false }); }
function streak() { let n = 0; for (let i = state.tests.length - 1; i >= 0; i--) { const t = state.tests[i]; if (t.score / t.total >= READY) n++; else break; } return n; }

function home() {
  Hub.nav("permit");
  const done = COURSE.modules.filter(m => ms(m.id).done).length;
  const tests = state.tests, last = tests.slice(-5).reverse(), st = streak();
  const avg = tests.length ? Math.round(tests.slice(-5).reduce((a, t) => a + t.score / t.total, 0) / Math.min(5, tests.length) * 100) : null;
  app.replaceChildren(
    el("div", { class: "road" }),
    el("h1", {}, "🚗 " + COURSE.title),
    el("p", { class: "sub" }, "Lessons and quizzes from the official California Driver Handbook. Study, then take practice tests until you are ready."),
    el("div", { class: "bar" }, el("i", { style: `width:${done / COURSE.modules.length * 100}%` })),
    el("p", {}, `${done} of ${COURSE.modules.length} modules passed (7 of 8 on the quiz).`),
    el("div", { class: "card" },
      el("h3", {}, "Practice tests"),
      el("span", { class: "stat" }, el("b", {}, String(tests.length)), "taken"),
      el("span", { class: "stat" }, el("b", {}, avg == null ? "—" : avg + "%"), "last 5 average"),
      el("span", { class: "stat" }, el("b", {}, `${st} / ${STREAK}`), "in a row at 90%+"),
      st >= STREAK ? el("div", { class: "msg ok" }, "You are ready. Tell Claude and we will book your DMV test.") : el("p", { class: "sub" }, `Goal: score 90% or higher ${STREAK} tests in a row (the real pass mark is 80%).`),
      last.length ? el("p", {}, "Recent: ", last.map(t => el("span", { class: "badge" + (t.score / t.total >= PASS ? " ok" : "") }, `${t.score}/${t.total}`))) : null,
      el("button", { onclick: () => startTest() }, "▶ Start a 20-question practice test")),
    el("div", { class: "grid" }, COURSE.modules.map((m, i) => {
      const s = ms(m.id);
      return el("div", { class: "card mod", onclick: () => openMod(i) },
        el("div", { class: "n" }, `Module ${m.id} · ${m.minutes} min`), el("div", { class: "t" }, m.title),
        el("span", { class: "badge" + (s.done ? " ok" : "") }, s.done ? `Quiz passed (${s.best}/8)` : (s.best ? `Best ${s.best}/8` : "Quiz not taken")));
    })),
    el("h2", {}, "About the test"),
    el("div", { class: "card" }, el("ul", {}, COURSE.test_notes.map(n => el("li", {}, n))), el("p", {}, el("small", {}, "Source: " + COURSE.source)),
      el("button", { class: "alt", onclick: resetAll }, "Reset my progress")));
}
let armed = false;
function resetAll() {
  if (armed) { armed = false; state = Store.reset("permit"); save(); home(); return; }
  armed = true; setTimeout(() => armed = false, 4000);
  const m = el("div", { class: "msg info" }, "Tap Reset again within 4 seconds to erase your progress."); app.prepend(m); setTimeout(() => m.remove(), 4000);
}

let tab = "lesson";
function openMod(i, t) {
  tab = t || "lesson"; Hub.nav("permit-module-" + COURSE.modules[i].id, tab);
  const m = COURSE.modules[i], s = ms(m.id), body = el("div", {});
  app.replaceChildren(el("div", { class: "road" }), el("a", { class: "back", onclick: home }, "← All modules"), el("h1", {}, `Module ${m.id}: ${m.title}`), el("p", { class: "sub" }, `About ${m.minutes} minutes`),
    el("div", { class: "tabs" }, [["lesson", "📖 Lesson"], ["quiz", "🧠 Quiz" + (s.done ? " ✓" : "")]].map(([k, n]) => el("div", { class: "tab" + (tab === k ? " on" : ""), onclick: () => openMod(i, k) }, n))), body);
  if (tab === "lesson") lesson(m, body, i); else quizTab(m, body, i);
  window.scrollTo(0, 0);
}
function lesson(m, body, i) {
  body.append(el("div", { class: "card" }, el("h3", {}, "By the end you can:"), el("ul", {}, m.goals.map(g => el("li", {}, g)))));
  for (const sec of m.lesson) body.append(el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, sec.heading), el("p", {}, sec.text), sec.key && sec.key.length ? el("div", { class: "key" }, el("b", {}, "Remember:"), el("ul", {}, sec.key.map(k => el("li", {}, k)))) : null));
  body.append(el("button", { onclick: () => openMod(i, "quiz") }, "I read it — take the quiz →"));
}
// shared question renderer: returns {box, grade()}
function questionSet(qs, showRef) {
  const picks = {}, box = el("div", {});
  qs.forEach((q, qi) => {
    const wrap = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, `Question ${qi + 1}`), el("p", { style: "white-space:pre-wrap" }, q.q));
    q.options.forEach((o, oi) => {
      const lab = el("label", { class: "opt" }, el("input", { type: "radio", name: "q" + qi }), o);
      lab.querySelector("input").addEventListener("change", () => { picks[qi] = oi; wrap.querySelectorAll(".opt").forEach(x => x.classList.remove("sel")); lab.classList.add("sel"); });
      wrap.append(lab);
    });
    wrap.append(el("div", { class: "whybox" })); box.append(wrap);
  });
  function grade() {
    let score = 0;
    box.querySelectorAll(".card").forEach((c, qi) => {
      const q = qs[qi];
      c.querySelectorAll(".opt").forEach((o, oi) => { o.classList.remove("sel"); if (oi === q.answer) o.classList.add("right"); else if (oi === picks[qi]) o.classList.add("wrong"); o.querySelector("input").disabled = true; });
      const ok = picks[qi] === q.answer; if (ok) score++;
      c.querySelector(".whybox").replaceChildren(el("div", { class: "why" }, (ok ? "Correct. " : "Not quite. ") + q.why, showRef && q.ref ? el("div", { class: "ref" }, "Handbook: " + q.ref) : null));
    });
    return score;
  }
  return { box, grade, answered: () => Object.keys(picks).length };
}
function quizTab(m, body, i) {
  const qs = shuffle(m.quiz), set = questionSet(qs, true), res = el("div", {}), s = ms(m.id);
  const need = Math.ceil(qs.length * PASS);
  const btn = el("button", { onclick: () => {
    if (set.answered() < qs.length) { res.replaceChildren(el("div", { class: "msg info" }, `Answer all ${qs.length} questions first.`)); return; }
    const sc = set.grade(); s.best = Math.max(s.best || 0, sc); const pass = sc >= need; if (pass) s.done = true; save(); btn.disabled = true;
    res.replaceChildren(el("div", { class: "msg " + (pass ? "ok" : "bad") }, pass ? `You got ${sc} of ${qs.length}. Passed!` : `You got ${sc} of ${qs.length}. You need ${need} to pass. Read the explanations and try again.`),
      pass && i + 1 < COURSE.modules.length ? el("button", { onclick: () => openMod(i + 1) }, "Next module →") : "", el("button", { class: "alt", onclick: () => openMod(i, "quiz") }, "Retake (new order)"));
  } }, "Check my answers");
  if (s.done) body.append(el("div", { class: "msg ok" }, `Already passed (best ${s.best}/${qs.length}). You can retake it anytime.`));
  body.append(set.box, btn, res);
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
  app.replaceChildren(el("div", { class: "road" }), el("a", { class: "back", onclick: home }, "← Back"), el("h1", {}, "Practice test"), el("p", { class: "sub" }, `${qs.length} random questions. Pass mark 80%. The real test does not show explanations, but this one does after you finish.`), set.box, btn, res);
  window.scrollTo(0, 0);
}
function openById(id, t) { const idx = COURSE.modules.findIndex(m => m.id == id); if (idx >= 0) openMod(idx, t); else home(); }
function progress() { return { done: COURSE.modules.filter(m => ms(m.id).done).length, total: COURSE.modules.length, title: COURSE.title, tests: state.tests.length, streak: streak(), need: STREAK, last: state.tests.length ? state.tests[state.tests.length - 1] : null }; }
return { home, openById, startTest, progress };
})();
