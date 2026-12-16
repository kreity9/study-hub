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
    if (b.act) { a.act = a.act || {}; for (const k of ["match", "order", "fill"]) a.act[k] = a.act[k] || b.act[k]; }
    a.quiz = Math.max(a.quiz || 0, b.quiz || 0); a.scenBest = Math.max(a.scenBest || 0, b.scenBest || 0);
  }
  const rc = (remote && remote.check) || {};
  for (const k in rc) if (rc[k]) state.check[k] = true;
}
Store.register("azure", mergeState);
function ms(id) { return state.mods[id] || (state.mods[id] = { quiz: 0, quizDone: false, scen: false, scenBest: 0, widget: false }); }
function modDone(id) { const s = state.mods[id]; return !!(s && s.quizDone && s.scen); }
function unlocked(i) { return i === 0 || modDone(COURSE.modules[i - 1].id); }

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
function home() {
  Hub.nav("azure");
  if (!state.mods) state.mods = {};
  if (!state.check) state.check = {};
  const done = COURSE.modules.filter(m => modDone(m.id)).length;
  const total = COURSE.modules.reduce((a, m) => a + m.minutes, 0);
  app.replaceChildren(
    el("div", { class: "tee" }),
    el("h1", {}, "⛳ " + COURSE.title),
    el("p", { class: "sub" }, `${COURSE.modules.length} modules · about ${total / 60} hours · simulated hands-on, no Azure account needed`),
    el("div", { class: "bar" }, el("i", { style: `width:${done / COURSE.modules.length * 100}%` })),
    el("p", {}, `${done} of ${COURSE.modules.length} modules finished. Finish the scenario and pass the quiz (3 of 4) to unlock the next hole.`),
    el("div", { class: "grid" }, COURSE.modules.map((m, i) => {
      const s = state.mods[m.id] || {}, ok = unlocked(i);
      return el("div", { class: "card mod" + (ok ? "" : " locked"), onclick: () => ok ? openMod(i) : null },
        el("div", { class: "n" }, `Hole ${m.id} · ${m.minutes} min`),
        el("div", { class: "t" }, m.title),
        el("div", {},
          el("span", { class: "badge" + (s.scen ? " ok" : "") }, s.scen ? "Scenario ✓" : "Scenario"),
          el("span", { class: "badge" + (s.quizDone ? " ok" : "") }, s.quizDone ? "Quiz ✓" : "Quiz"),
          ok ? null : el("span", { class: "badge" }, "🔒 locked")));
    })),
    checklist(),
    el("h2", {}, "Where this came from"),
    el("div", { class: "card" },
      el("p", {}, `Built on the official AZ-900 study guide (${COURSE.research.outline}). Every fact in the lessons carries a label:`),
      el("p", {}, lab("VERIFIED"), " read on an official Microsoft page on ", COURSE.research.checked, ". ", lab("REPORTED"), " from a second-hand source. ", lab("NOT CONFIRMED"), " not checked on a page; double-check before you rely on it."),
      el("ul", {}, COURSE.research.sources.map(s => el("li", {}, s.note + " ", lab(s.label), " ", el("a", { href: s.url, target: "_blank", rel: "noopener" }, s.url)))),
      el("p", {}, el("b", {}, "NOT CONFIRMED (not read on an official page):")),
      el("ul", {}, COURSE.unverified_notes.map(n => el("li", {}, n))),
      el("p", {}, el("small", {}, "Prices and dollar amounts inside the toys are made-up round numbers for practice. They are not real Azure prices."))));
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
let tab = "lesson";
function openMod(i, t) {
  tab = t || "lesson";
  Hub.nav("azure-module-" + COURSE.modules[i].id, tab);
  const m = COURSE.modules[i], s = ms(m.id), body = el("div", {}), a = s.act || {};
  const names = { lesson: "📖 Lesson", widget: "🧪 Try it", activity: "🎮 Activities" + (a.match && a.order && a.fill ? " ✓" : ""), scenario: "💼 Scenario" + (s.scen ? " ✓" : ""), quiz: "🧠 Quiz" + (s.quizDone ? " ✓" : ""), recap: "🏁 Recap" };
  app.replaceChildren(
    el("a", { class: "back", onclick: home }, "← All holes"),
    el("h1", {}, `Hole ${m.id}: ${m.title}`),
    el("p", { class: "sub" }, `About ${m.minutes} minutes · AZ-900 area: ${m.area}`),
    el("div", { class: "tabs" }, Object.keys(names).map(k => el("div", { class: "tab" + (tab === k ? " on" : ""), role: "button", tabindex: "0", onclick: () => openMod(i, k) }, names[k]))),
    body);
  ({ lesson, widget: widgetTab, activity: activityTab, scenario, quiz, recap })[tab](m, body, i);
  window.scrollTo(0, 0);
}
function lesson(m, body, i) {
  body.append(el("div", { class: "card" }, el("h3", {}, "Lesson video"), m.video
    ? el("video", { src: m.video, controls: true, preload: "metadata", playsinline: true, style: "width:100%;border-radius:12px;background:#000;margin-top:8px" })
    : el("p", {}, "The video for this lesson is still being made. Read the lesson below for now.")));
  body.append(el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, "By the end you can:"), el("ul", {}, m.goals.map(g => el("li", {}, g)))));
  for (const sec of m.lesson) {
    const c = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, sec.heading, lab(sec.label)), el("p", {}, sec.text));
    if (sec.terms) c.append(el("ul", {}, sec.terms.map(([t, d]) => el("li", {}, el("span", { class: "term" }, t + ": "), d))));
    if (sec.table) c.append(table(sec.table));
    if (sec.figure) c.append(svgBox(sec.figure, sec.caption));
    if (sec.golf) c.append(el("div", { class: "msg golf" }, "⛳ Golf picture: " + sec.golf));
    body.append(c);
  }
  body.append(el("button", { onclick: () => openMod(i, "widget") }, "Next: try it yourself →"));
}
function widgetTab(m, body, i) {
  const w = m.widget, s = ms(m.id);
  const box = el("div", { class: "card" }, el("h3", {}, w.title), el("p", {}, w.intro));
  body.append(box);
  const inner = el("div", {}); box.append(inner);
  try { AZW[w.type](w.data, inner, () => { if (!s.widget) { s.widget = true; save(); } }, el); }
  catch (e) { inner.append(el("div", { class: "msg bad" }, "This toy failed to load.")); }
  body.append(el("button", { onclick: () => openMod(i, "activity") }, "Next: activities →"));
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
        el("button", { onclick: () => openMod(i, "quiz") }, "Next: quiz →"));
      return;
    }
    const st = sc.steps[k], fb = el("div", {}); let done = false;
    area.replaceChildren(el("div", { class: "card", style: "margin-top:14px" }, el("small", {}, `Decision ${k + 1} of ${sc.steps.length}`), el("p", {}, st.situation),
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
  const s = ms(m.id), picks = {}, box = el("div", {});
  m.quiz.forEach((q, qi) => {
    const wrap = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, `Question ${qi + 1}`), el("p", {}, q.q));
    q.options.forEach((o, oi) => {
      const lb = el("label", { class: "opt" }, el("input", { type: "radio", name: "azq" + qi }), o);
      lb.querySelector("input").addEventListener("change", () => { picks[qi] = oi; wrap.querySelectorAll(".opt").forEach(x => x.classList.remove("sel")); lb.classList.add("sel"); });
      wrap.append(lb);
    });
    wrap.append(el("div", { class: "whybox" })); box.append(wrap);
  });
  const result = el("div", {});
  const btn = el("button", { onclick: () => {
    if (Object.keys(picks).length < m.quiz.length) { result.replaceChildren(el("div", { class: "msg info" }, "Answer all 4 questions first.")); return; }
    let score = 0;
    box.querySelectorAll(".card").forEach((c, qi) => {
      const q = m.quiz[qi];
      c.querySelectorAll(".opt").forEach((o, oi) => { o.classList.remove("sel"); if (oi === q.answer) o.classList.add("right"); else if (oi === picks[qi]) o.classList.add("wrong"); o.querySelector("input").disabled = true; });
      if (picks[qi] === q.answer) score++;
      c.querySelector(".whybox").replaceChildren(el("div", { class: "why" }, (picks[qi] === q.answer ? "Correct. " : "Not quite. ") + q.why));
    });
    s.quiz = Math.max(s.quiz || 0, score); const pass = score >= 3; if (pass) s.quizDone = true; save(); btn.disabled = true;
    result.replaceChildren(el("div", { class: "msg " + (pass ? "ok" : "bad") }, pass ? `You got ${score} of 4. Quiz passed!` : `You got ${score} of 4. You need 3 to pass. Read the explanations, then try again.`),
      pass ? el("button", { onclick: () => openMod(i, "recap") }, modDone(m.id) ? "Hole complete → see the recap" : "See the recap (finish the scenario to unlock the next hole)") : el("button", { onclick: () => openMod(i, "quiz") }, "Try the quiz again"));
  } }, "Check my answers");
  body.append(box, btn, result);
  if (s.quizDone) body.prepend(el("div", { class: "msg ok" }, `You already passed this quiz (best ${s.quiz} of 4). You can retake it anytime.`));
}

// ---------- Recap ----------
function recap(m, body, i) {
  const r = m.recap;
  body.append(el("div", { class: "card" }, el("h3", {}, "What you learned on this hole"), el("ul", {}, r.points.map(p => el("li", {}, p)))),
    el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, "Words to know"), el("ul", {}, r.terms.map(([t, d]) => el("li", {}, el("span", { class: "term" }, t + ": "), d)))),
    el("div", { class: "msg golf" }, "⛳ " + r.golf));
  if (!modDone(m.id)) body.append(el("div", { class: "msg info" }, "To finish this hole: " + [ms(m.id).scen ? null : "do the scenario", ms(m.id).quizDone ? null : "pass the quiz (3 of 4)"].filter(Boolean).join(" and ") + "."));
  else if (i + 1 < COURSE.modules.length) body.append(el("button", { onclick: () => openMod(i + 1) }, `Next hole: ${COURSE.modules[i + 1].title} →`));
  else body.append(el("div", { class: "msg ok" }, "You finished all 8 holes! Open the final checklist on the course page."), el("button", { onclick: home }, "Course page and checklist →"));
}

const activityTab = makeActivityTab({ ms, ACT, el, save, openMod });
function openById(id, t) { const idx = COURSE.modules.findIndex(m => m.id == id); if (idx >= 0 && unlocked(idx)) openMod(idx, t); else home(); }
function progress() { return { done: COURSE.modules.filter(m => modDone(m.id)).length, total: COURSE.modules.length, title: COURSE.title, next: COURSE.modules.find((m, i) => unlocked(i) && !modDone(m.id)) }; }
return { home, openById, progress };
})();
