// ---------- Python course section (own scope) ----------
const PY = (function () {
const COURSE = __PY_CONTENT__;
const ACT = __PY_ACT__;
const GH = { repo: "kreity9/python-class", live: __GH_LIVE__ };   // Davon's class folder on GitHub
let state = Store.slice("python");
const save = () => Store.save(), el = hubEl, app = document.getElementById("py-app"), N = COURSE.modules.length;
function mergeState(remote) {
  for (const id in remote) {
    const a = state[id], b = remote[id];
    if (!a) { state[id] = b; continue; }
    a.quizDone = a.quizDone || b.quizDone; a.ex = a.ex || b.ex; a.gh = a.gh || b.gh; a.scen = a.scen || b.scen;
    a.hints = Math.max(a.hints || 0, b.hints || 0);
    if (a.code == null && b.code != null) a.code = b.code;
    if (b.turn) { a.turn = a.turn || {}; for (const k in b.turn) a.turn[k] = a.turn[k] || b.turn[k]; }
    UI.mergeScore(a, b, "quiz", 4); UI.mergeScore(a, b, "scenBest", 5); UI.mergeAct(a, b); UI.mergeSkip(a, b);
  }
}
Store.register("python", mergeState);
function ms(id) { return state[id] || (state[id] = { quiz: 0, quizDone: false, ex: false, code: null, hints: 0 }); }
function modDone(id) { const s = ms(id); return !!(s.quizDone && s.ex); }
function past(i) { const id = COURSE.modules[i].id; return modDone(id) || UI.skipped(ms(id)); }
function unlocked(i) { return i === 0 || past(i - 1) || past(i); }
function stateOf(m, i) { return modDone(m.id) ? "done" : UI.skipped(ms(m.id)) ? "skipped" : unlocked(i) ? "open" : "locked"; }
function skip(i) { UI.setSkip(ms(COURSE.modules[i].id), true); save(); }
const activityTab = makeActivityTab({ ms, ACT, save, openMod: (i, t) => openMod(i, t) });

// ---------- Home ----------
let armed = 0;
function home() {
  Hub.nav("py");
  const hours = Math.round(COURSE.modules.reduce((a, m) => a + m.minutes, 0) / 60);
  UI.courseHome({
    app, kind: "py", word: "Module", title: "Python from zero", sub: `${N} modules, about ${hours} hours. You write real Python in every one.`,
    rule: "Pass the quiz and the coding exercise to open the next module. If your progress did not save, skip ahead. You can undo a skip.",
    mods: COURSE.modules.map((m, i) => ({ id: m.id, title: m.title, min: m.minutes, state: stateOf(m, i), bits: [["Quiz", ms(m.id).quizDone], ["Code", ms(m.id).ex]] })),
    open: i => openMod(i), skipTo: i => { for (let k = 0; k < i; k++) if (!past(k)) skip(k); openMod(i); },
    unskip: i => { UI.setSkip(ms(COURSE.modules[i].id), false); save(); home(); },
    after: el("details", { class: "more" }, el("summary", {}, "Where the lessons come from, and starting over"),
      el("ul", {}, (COURSE.research.sources || []).map(s => el("li", {}, s.label + ": ", el("a", { href: s.url, target: "_blank", rel: "noopener" }, s.url)))),
      UI.btn("Erase my Python progress", e => { if (Date.now() - armed < 4000) { armed = 0; state = Store.reset("python"); save(); home(); } else { armed = Date.now(); e.target.textContent = "Tap again to erase it"; } }, "alt"))
  });
  const st = COURSE.modules.map((m, i) => stateOf(m, i)), done = st.filter(x => x === "done").length, body = app.querySelector(":scope > .in");   // the sides of the course page
  Lesson.sides(body, { kind: "py", title: "Modules", parts: COURSE.modules.map((m, i) => ({ label: m.title, node: document.getElementById("py-st-" + m.id).closest("li"), done: () => st[i] === "done" })),
    right: k => { const m = COURSE.modules[k]; return [Lesson.card("In module " + m.id, pic(m), el("ul", { class: "rgoals" }, m.goals.map(g => el("li", {}, g)))), Lesson.card("Your progress", Lesson.meter(done, N, "modules finished"))]; } });
}
const pic = m => m.picture ? el("img", { src: m.picture.src, alt: "", width: "1528", height: "680" }) : null;

// ---------- Module ----------
function openMod(i, t) {
  const tab = t || "lesson", m = COURSE.modules[i], s = ms(m.id), body = el("div", { class: "in" });
  Hub.nav("py-module-" + m.id, tab);
  app.replaceChildren(UI.modHead({
    kind: "py", word: "Module", m, sub: `Module ${m.id} of ${N}, about ${m.minutes} minutes`, s, done: modDone(m.id), cur: tab, back: home, go: k => openMod(i, k),
    tabs: [["lesson", "Lesson"], ["activity", "Activities", activityTab.done(m.id)], m.scenario ? ["scenario", "Scenario", s.scen] : null, ["quiz", "Quiz", s.quizDone], ["exercise", "Code", s.ex]].filter(Boolean),
    skip: () => { skip(i); i + 1 < N ? openMod(i + 1) : home(); }, unskip: () => { UI.setSkip(s, false); save(); openMod(i, tab); }
  }), body);
  ({ lesson, activity: activityTab, scenario, quiz, exercise })[tab](m, body, i);
  addSides(m, body, tab, s);
  window.scrollTo(0, 0);
}
// Left: where you are on this page. Right: help that fits the page. Only the lesson shows the new code words.
function addSides(m, body, tab, s) {
  const C = Lesson.card, act = ACT[m.id], kinds = [...body.querySelectorAll("[data-act]")], qs = [...body.querySelectorAll("fieldset.q")], secs = [...body.querySelectorAll(":scope > section")];
  const turns = () => m.lesson.filter(c => (s.turn || {})[c.id]).length, acts = () => kinds.filter(x => (s.act || {})[x.dataset.act]).length;
  const todo = () => C("This module", Lesson.checklist([[`Your turns: ${turns()} of ${m.lesson.length}`, turns() === m.lesson.length], ["Activities", activityTab.done(m.id)], m.scenario ? ["Scenario", s.scen] : null, ["Quiz", s.quizDone], ["Code", s.ex]].filter(Boolean)));
  const P = {
    lesson: () => ({ title: "In this lesson", parts: m.lesson.map(c => ({ label: c.heading, node: document.getElementById(`py-${m.id}-${c.id}`), done: () => (s.turn || {})[c.id] })),
      right: k => [(m.lesson[k].words || []).length ? C("New code here", el("dl", { class: "rwords code" }, m.lesson[k].words.map(([w, d]) => el("div", {}, el("dt", {}, el("code", {}, w)), el("dd", {}, d))))) : null, C("Your progress", Lesson.meter(turns(), m.lesson.length, "turns done")), todo()] }),
    activity: () => ({ title: "Activities", parts: kinds.map(x => ({ label: act[x.dataset.act].title, node: x, done: () => (s.act || {})[x.dataset.act] })), right: () => [C("How this works", el("p", {}, "Nothing here is graded. A wrong try tells you what happened, and you can try again as many times as you want.")), C("Your progress", Lesson.meter(acts(), kinds.length, "activities done")), todo()] }),
    scenario: () => ({ title: m.scenario.title, parts: m.scenario.steps.map((x, k) => ({ label: "Decision " + (k + 1), node: null })), right: () => [C("How this works", el("p", {}, "One story, five decisions. The choices sit in a new order each time, so read them all. After each pick you see why it works or why it does not. Reach the end and the story counts as finished.")), todo()] }),
    quiz: () => ({ title: "Questions", grid: true, parts: qs.map(q => ({ node: q, done: () => !!q.querySelector("input:checked") })), right: () => { const n = qs.filter(q => q.querySelector("input:checked")).length; return [C("How this works", el("p", {}, `Get ${UI.need(m.quiz.length)} of ${m.quiz.length} right to pass. You can take it again as often as you want.`), s.quiz ? el("p", {}, `Best so far: ${s.quiz} of ${s.quizOf || 4}.`) : null), C("Your progress", Lesson.meter(n, qs.length, "answered")), todo()]; } }),
    exercise: () => ({ title: "On this page", parts: secs.map((x, k) => ({ label: ["The job", "Write it on GitHub", "Write it here"][k], node: x, done: () => k === 0 ? false : s.ex && (k === 1 ? s.gh : !s.gh) })), right: () => [C("How this works", el("p", {}, "Read the job first. Write one small piece, run it, then add the next piece. When a check fails, it tells you which part to look at.")), todo()] })
  };
  if (m.lesson[0].examples) Lesson.sides(body, Object.assign({ kind: "py" }, P[tab]()));
}
function scenario(m, body, i) { Scenario.run({ sc: m.scenario, s: ms(m.id), body, save, next: ["Next: quiz", () => openMod(i, "quiz")] }); }
// small drawings: a variable is a box with a name tag
function boxes(f) {
  return el("figure", { class: "boxes" }, el("div", { class: "brow" }, f.boxes.map((b, k) => [k && f.arrow ? el("span", { class: "arrow" }, el("small", {}, f.arrow), UI.icon("next")) : null,
    el("div", { class: "vbox" }, el("code", { class: "tag" }, b.name), el("div", { class: "in2" }, el("code", {}, b.value)), b.note ? el("small", {}, b.note) : null)])), f.caption ? el("figcaption", {}, f.caption) : null);
}
function example(x, id) {
  const out = el("div", { class: "exout" }), ran = el("div", {});
  const go = async () => { run.disabled = true; await UI.runInto(ran, ed.value, "", x.stdin || ""); out.hidden = true; run.disabled = false; };
  const ed = UI.editor({ value: x.code, id, label: "Example: " + x.say, onrun: go }), run = UI.btn("Run", go, "run", "play");
  out.append(el("div", { class: "prt" }, el("span", {}, "Prints"), el("pre", { class: "out" }, x.output)));
  return el("div", { class: "exa" }, el("p", {}, x.say), el("div", { class: "edbox" }, ed.box, run), out, ran, x.after ? el("p", { class: "aft" }, x.after) : null);
}
function lesson(m, body, i) {
  const s = ms(m.id);
  body.append(el("section", { class: "les first" }, m.picture ? el("img", { class: "hero-pic", src: m.picture.src, alt: m.picture.alt, width: "1528", height: "680" }) : null, m.picture ? el("p", { class: "idea" }, m.picture.text) : null, el("h2", {}, "What you will be able to do"), el("ul", { class: "goals" }, m.goals.map(g => el("li", {}, g))),
    m.video ? el("details", { class: "more" }, el("summary", {}, "Watch the lesson video"), el("video", { src: m.video, controls: true, preload: "metadata", playsinline: true })) : null));
  if (m.lesson[0].examples) {
    const T = s.turn || {}, n = m.lesson.filter(c => T[c.id]).length;
    body.append(el("nav", { class: "les jump", "aria-label": "Ideas in this lesson" }, el("h2", {}, `${m.lesson.length} small ideas`), el("p", {}, n === m.lesson.length ? "You have finished all of them. Come back to any one you want to see again." : n ? `You have finished ${n} of ${m.lesson.length}. Pick up where you left off.` : "Take them one at a time. Each one has examples to run and a turn for you."),
      el("ol", {}, m.lesson.map(c => el("li", {}, el("a", { href: "#", onclick: e => { e.preventDefault(); const h = document.getElementById(`py-${m.id}-${c.id}`); h.scrollIntoView(); h.querySelector("h2").focus({ preventScroll: true }); } }, c.heading), T[c.id] ? el("span", { class: "was" }, UI.icon("check"), "Done") : null)))));
  }
  m.lesson.forEach((c, k) => {
    if (!c.examples) {   // older lesson format
      body.append(el("section", { class: "les" }, el("h2", {}, c.heading), el("p", {}, c.text), c.code ? example({ say: "Change it and run it.", code: c.code, output: c.output || "" }) : null)); return;
    }
    const sec = el("section", { class: "les", id: `py-${m.id}-${c.id}` }, el("h2", { tabindex: "-1" }, c.heading), el("p", { class: "idea" }, c.idea), c.picture ? el("p", { class: "life" }, el("b", {}, "In real life: "), c.picture) : null, c.fig ? boxes(c.fig) : null,
      el("h3", {}, "See it work"), el("p", { class: "tip" }, k ? null : "Every box below is live. Change something, tap Run, and see what happens."), c.examples.map((x, n) => example(x, `py${m.id}-${c.id}-${n}`)));
    const w = c.mistake;
    if (w) {
      const o = el("div", {});
      sec.append(el("h3", {}, "A mistake everyone makes"), el("div", { class: "oops" }, el("p", {}, w.say), el("div", { class: "two" }, el("div", {}, el("small", {}, w.silent ? "Runs, but gives the wrong answer" : "Breaks"), UI.codeView(w.code), el("pre", { class: w.silent ? "out" : "err" }, w.error)), el("div", {}, el("small", {}, "Works"), UI.codeView(w.fix), w.output ? el("pre", { class: "out" }, w.output) : null)), o));
    }
    const u = c.turn;
    if (u) {
      const out = el("div", {}), help = el("div", {}), T = s.turn || (s.turn = {}); let n = 0;
      const mark = el("span", { class: "was" }), did = () => { if (T[c.id]) mark.replaceChildren(UI.icon("check"), "Done"); };
      const go = async () => { run.disabled = true; const r = await UI.runInto(out, ed.value, u.tests, u.stdin || ""); run.disabled = false; if (r && r.ok) { T[c.id] = true; save(); did(); out.append(el("div", { class: "msg ok" }, u.good || "That works. You wrote that yourself.")); } };
      const ed = UI.editor({ value: u.starter, id: `py${m.id}-${c.id}-turn`, label: "Your turn: " + c.heading, min: 4, onrun: go }), run = UI.btn("Check it", go, "", "play");
      did();
      sec.append(el("div", { class: "turn" }, el("h3", {}, "Your turn ", mark), el("p", {}, u.task), ed.box, el("div", { class: "row2" }, run, UI.btn("Hint", () => { n++; help.replaceChildren(el("div", { class: "msg info" }, u.hint), n > 1 ? UI.codeView(u.answer) : el("small", {}, "Tap Hint again to see one answer.")); }, "alt", "hint")), out, help));
    }
    body.append(sec);
  });
  body.append(el("div", { class: "gobar" }, UI.btn("Go to the activities", () => openMod(i, "activity"), "", "next")));
}
function quiz(m, body, i) {
  const s = ms(m.id);
  UI.quiz({ body, qs: m.quiz, s, save, was: 4, name: "py" + m.id + "q", retry: () => openMod(i, "quiz"),
    pass: () => [modDone(m.id) ? (i + 1 < N ? UI.btn("Next module", () => openMod(i + 1), "", "next") : el("div", { class: "msg ok" }, "You finished the whole course.")) : UI.btn("Go to the coding exercise", () => openMod(i, "exercise"), "", "next")] });
}

// ---------- Exercise: on GitHub (like a class), or right here ----------
const pad = id => String(id).padStart(2, "0");
async function fetchGrades() {
  const get = async (u, h) => { const r = await fetch(u, { headers: h || {}, cache: "no-store" }); if (!r.ok) throw new Error(String(r.status)); return r.json(); };
  try { return await get(`https://api.github.com/repos/${GH.repo}/contents/results.json?ref=grades`, { Accept: "application/vnd.github.raw+json" }); }
  catch (e) { return get(`https://raw.githubusercontent.com/${GH.repo}/grades/results.json?t=${Date.now()}`); }
}
function githubBox(m, i, onpass) {
  const s = ms(m.id), file = `module-${pad(m.id)}/exercise.py`, out = el("div", {}), canFetch = typeof claude === "undefined";
  const a = (t, u, c) => el("a", { class: "btn " + (c || ""), href: u, target: "_blank", rel: "noopener" }, t);
  const pass = () => { s.ex = true; s.gh = true; save(); out.replaceChildren(el("div", { class: "msg ok" }, "GitHub says this one passes. It is marked done here."), ...onpass()); };
  const check = UI.btn("Check my GitHub work", async () => {
    check.disabled = true; out.replaceChildren(el("div", { class: "msg info" }, "Asking GitHub for your grade."));
    try {
      const g = (await fetchGrades()).modules[m.id];
      if (g && g.ok) pass();
      else out.replaceChildren(el("div", { class: "msg bad" }, g ? "Not passing yet: " + g.msg : "No grade for this module yet."), g ? el("small", {}, "Graded " + new Date(g.at * 1000).toLocaleString() + ". A new commit takes about a minute to grade.") : null);
    } catch (e) { out.replaceChildren(el("div", { class: "msg info" }, "Could not read a grade. Either nothing has been graded yet, or GitHub is busy. Commit your work, wait a minute, and check again.")); }
    check.disabled = false;
  }, "", "check");
  const inp = el("input", { type: "text", id: "ghcode" + m.id, placeholder: "SH1:...", autocapitalize: "off", autocorrect: "off", spellcheck: "false" });
  const paste = el("div", { class: "paste" }, el("label", { for: inp.id }, "Paste the code GitHub gave you when your work passed"), el("div", { class: "ansrow" }, inp, UI.btn("Save it", () => {
    const was = s.ex; if (Store.importCode(inp.value) && ms(m.id).ex) pass(); else out.replaceChildren(el("div", { class: "msg bad" }, was ? "That code did not work, but this module was already done." : "That code did not work. Copy all of it, starting with SH1:")); })));
  return el("section", { class: "les gh" }, el("h2", {}, "Write it on GitHub"),
    el("p", {}, "This is how a coding class does it. You write the code in your own class folder (GitHub calls it a repo), save it with a commit, and GitHub grades it for you."),
    el("ol", { class: "steps" }, el("li", {}, "Open the class folder. A full code editor starts in your browser."), el("li", {}, "Open ", el("code", {}, file), " and write your code."), el("li", {}, "Test it in the terminal: ", el("code", { style: "white-space:nowrap" }, "python check.py " + m.id)), el("li", {}, "Commit and push. That hands it in."), el("li", {}, canFetch ? "Come back here and check your grade." : "Open the green check on GitHub, copy your code, and paste it here.")),
    GH.live ? el("div", { class: "row2" }, a("Open the class folder", `https://codespaces.new/${GH.repo}?quickstart=1`), a("Edit just this file", `https://github.com/${GH.repo}/edit/main/${file}`, "alt")) : el("div", { class: "msg info" }, "The class folder is not on GitHub yet. Use the editor below for now."),
    GH.live ? (canFetch ? check : paste) : null, out);
}
function exercise(m, body, i) {
  const s = ms(m.id), ex = m.exercise, out = el("div", {}), help = el("div", {});
  const nextBtns = () => [modDone(m.id) ? (i + 1 < N ? UI.btn("Next module", () => openMod(i + 1), "", "next") : el("div", { class: "msg ok" }, "You finished the whole course.")) : UI.btn("Go to the quiz", () => openMod(i, "quiz"), "", "next")];
  const stdin = el("textarea", { class: "ans", rows: "3", spellcheck: "false", id: "stdin" + m.id, placeholder: "One answer per line" });
  const go = async () => {
    run.disabled = true; const r = await UI.runInto(out, ed.value, ex.tests, stdin.value); run.disabled = false;
    if (r && r.ok) { s.ex = true; save(); out.append(el("div", { class: "msg ok", role: "status" }, "Every check passed. Nice work."), ...nextBtns()); }
  };
  const ed = UI.editor({ value: s.code != null ? s.code : ex.starter, id: `py${m.id}-ex`, label: ex.title, min: 14, onrun: go, onchange: v => { s.code = v; save(); } }), run = UI.btn("Run and check", go, "", "play");
  const hint = more => { if (more && s.hints < ex.hints.length) { s.hints++; save(); } help.replaceChildren(...ex.hints.slice(0, s.hints).map(h => el("div", { class: "msg info" }, h)), s.hints >= ex.hints.length ? UI.btn("Show a full answer", e => { e.target.replaceWith(UI.codeView(ex.solution)); }, "alt") : ""); };
  if (s.ex) body.append(el("div", { class: "msg ok" }, "You already passed this one. Keep experimenting if you like."));
  body.append(el("section", { class: "les first" }, el("h2", {}, ex.title), ex.steps ? [el("p", {}, ex.intro), el("ol", { class: "steps" }, ex.steps.map(x => el("li", {}, x)))] : el("p", { style: "white-space:pre-wrap" }, ex.instructions)),
    githubBox(m, i, nextBtns),
    el("section", { class: "les" }, el("h2", {}, "Or write it right here"), ed.box,
      /input\(/.test(ex.starter + ex.solution) ? el("div", { class: "paste" }, el("label", { for: stdin.id }, "Answers for input()"), stdin) : null,
      el("div", { class: "row2" }, run, UI.btn("Hint", () => hint(true), "alt", "hint"), UI.btn("Start this over", () => { ed.value = ex.starter; }, "alt", "undo")), out, help));
  if (s.hints) hint(false);
}
function openById(id, t) { const k = COURSE.modules.findIndex(m => m.id == id); if (k >= 0 && unlocked(k)) openMod(k, t); else home(); }
function progress() {
  const st = COURSE.modules.map(stateOf);
  return { done: st.filter(x => x === "done").length, total: N, title: COURSE.title, states: st, next: COURSE.modules[st.indexOf("open")] };
}
return { home, openById, progress };
})();
