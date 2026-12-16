// ---------- Python course section (own scope) ----------
const PY = (function () {
const COURSE = __PY_CONTENT__;
const ACT = __PY_ACT__;
let state = Store.slice("python");
function save() { Store.save(); }
function mergeState(remote) {
  for (const id in remote) {
    const a = state[id], b = remote[id];
    if (!a) { state[id] = b; continue; }
    a.quizDone = a.quizDone || b.quizDone; a.ex = a.ex || b.ex;
    a.quiz = Math.max(a.quiz || 0, b.quiz || 0); a.hints = Math.max(a.hints || 0, b.hints || 0);
    if (a.code == null && b.code != null) a.code = b.code;
    if (b.act) { a.act = a.act || {}; for (const k of ['match','order','fill']) a.act[k] = a.act[k] || b.act[k]; }
  }
}
Store.register("python", mergeState);
function ms(id) { return state[id] || (state[id] = { quiz: 0, quizDone: false, ex: false, code: null, hints: 0 }); }
function modDone(id) { const s = ms(id); return s.quizDone && s.ex; }
function unlocked(i) { return i === 0 || modDone(COURSE.modules[i - 1].id); }

const app = document.getElementById("py-app");
function el(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const k in (attrs || {})) {
    if (k === "class") e.className = attrs[k];
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), attrs[k]);
    else e.setAttribute(k, attrs[k]);
  }
  for (const c of kids.flat()) if (c != null) e.append(c.nodeType ? c : document.createTextNode(c));
  return e;
}
function snow() {
  const s = document.getElementById("snow");
  for (let i = 0; i < 32; i++) {
    const f = el("div", { class: "flake" }, i % 3 ? "❄" : "❅");
    f.style.left = Math.random() * 100 + "vw";
    f.style.fontSize = 10 + Math.random() * 18 + "px";
    f.style.animationDuration = 9 + Math.random() * 14 + "s";
    f.style.animationDelay = -Math.random() * 20 + "s";
    s.append(f);
  }
}

// ---------- Home ----------
function home() {
  Hub.nav("py");
  const done = COURSE.modules.filter(m => modDone(m.id)).length;
  const total = COURSE.modules.reduce((a, m) => a + m.minutes, 0);
  app.replaceChildren(
    el("h1", {}, "❄ " + COURSE.title),
    el("p", { class: "sub" }, `${COURSE.modules.length} modules · about ${Math.round(total / 60 * 10) / 10} hours · you type real code in every module`),
    el("div", { class: "bar" }, el("i", { style: `width:${done / COURSE.modules.length * 100}%` })),
    el("p", {}, `${done} of ${COURSE.modules.length} modules finished. Pass the quiz (3 of 4) and the coding exercise to unlock the next one.`),
    el("div", { class: "grid" }, COURSE.modules.map((m, i) => {
      const s = ms(m.id), ok = unlocked(i);
      return el("div", { class: "card mod" + (ok ? "" : " locked"), onclick: () => ok ? openMod(i) : null },
        el("div", { class: "n" }, `Module ${m.id} · ${m.minutes} min`),
        el("div", { class: "t" }, m.title),
        el("div", {},
          el("span", { class: "badge" + (s.quizDone ? " ok" : "") }, s.quizDone ? "Quiz ✓" : "Quiz"),
          el("span", { class: "badge" + (s.ex ? " ok" : "") }, s.ex ? "Code ✓" : "Code"),
          ok ? null : el("span", { class: "badge" }, "🔒 locked")));
    })),
    el("h2", {}, "How this course was built"),
    el("div", { class: "card" },
      el("p", {}, "Lessons follow the order of the official Python tutorial and other beginner guides. Sources:"),
      el("ul", {}, (COURSE.research.sources || []).map(s => el("li", {}, `${s.label}: `, el("a", { href: s.url, target: "_blank", rel: "noopener", style: "color:#BFE3FF" }, s.url), s.note ? " — " + s.note : ""))),
      el("button", { class: "alt", onclick: () => { if (confirm_reset()) { state = Store.reset("python"); save(); home(); } } }, "Reset my progress")));
}
let resetArmed = false;
function confirm_reset() { if (resetArmed) { resetArmed = false; return true; } resetArmed = true; setTimeout(() => resetArmed = false, 4000); alert_inline("Tap Reset again within 4 seconds to erase your progress."); return false; }
function alert_inline(t) { const m = el("div", { class: "msg info" }, t); app.prepend(m); setTimeout(() => m.remove(), 4000); }

// ---------- Module ----------
let tab = "lesson";
function openMod(i, t) {
  tab = t || "lesson";
  Hub.nav("py-module-" + COURSE.modules[i].id, tab);
  const m = COURSE.modules[i], s = ms(m.id);
  const body = el("div", {});
  const tabs = el("div", { class: "tabs" }, ["lesson", "activity", "quiz", "exercise"].map(k =>
    el("div", { class: "tab" + (tab === k ? " on" : ""), onclick: () => openMod(i, k) },
      { lesson: "📖 Lesson", activity: "🎮 Activities" + (((s.act || {}).match && (s.act || {}).order && (s.act || {}).fill) ? " ✓" : ""), quiz: "🧠 Quiz" + (s.quizDone ? " ✓" : ""), exercise: "💻 Code" + (s.ex ? " ✓" : "") }[k])));
  app.replaceChildren(
    el("a", { class: "back", onclick: home }, "← All modules"),
    el("h1", {}, `Module ${m.id}: ${m.title}`),
    el("p", { class: "sub" }, `About ${m.minutes} minutes`),
    tabs, body);
  if (tab === "lesson") lesson(m, body, i);
  else if (tab === "activity") activityTab(m, body, i);
  else if (tab === "quiz") quiz(m, body, i);
  else exercise(m, body, i);
  window.scrollTo(0, 0);
}
function lesson(m, body, i) {
  body.append(el("div", { class: "card" }, el("h3", {}, "Lesson video"), m.video
    ? el("video", { src: m.video, controls: true, preload: "metadata", playsinline: true, style: "width:100%;border-radius:12px;background:#000;margin-top:8px" })
    : el("p", {}, "The video for this lesson is still being made. Read the lesson below for now.")));
  body.append(el("div", { class: "card" }, el("h3", {}, "By the end you can:"), el("ul", { class: "goals" }, m.goals.map(g => el("li", {}, g)))));
  for (const sec of m.lesson) {
    const c = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, sec.heading), el("p", {}, sec.text));
    if (sec.code) c.append(el("pre", {}, sec.code));
    if (sec.output) { c.append(el("small", {}, "Output:")); c.append(el("pre", { class: "out" }, sec.output)); }
    body.append(c);
  }
  body.append(el("button", { class: "gold", onclick: () => openMod(i, "activity") }, "I read it — try the activities →"));
}
function quiz(m, body, i) {
  const s = ms(m.id), picks = {};
  const box = el("div", {});
  m.quiz.forEach((q, qi) => {
    const wrap = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, `Question ${qi + 1}`), el("p", { style: "white-space:pre-wrap" }, q.q), q.code ? el("pre", {}, q.code) : null);
    q.options.forEach((o, oi) => {
      const lab = el("label", { class: "opt" }, el("input", { type: "radio", name: "q" + qi }), o);
      lab.querySelector("input").addEventListener("change", () => { picks[qi] = oi; wrap.querySelectorAll(".opt").forEach(x => x.classList.remove("sel")); lab.classList.add("sel"); });
      wrap.append(lab);
    });
    wrap.append(el("div", { class: "whybox" }));
    box.append(wrap);
  });
  const result = el("div", {});
  const btn = el("button", { class: "gold", onclick: () => {
    if (Object.keys(picks).length < m.quiz.length) { result.replaceChildren(el("div", { class: "msg info" }, "Answer all 4 questions first.")); return; }
    let score = 0;
    box.querySelectorAll(".card").forEach((c, qi) => {
      const q = m.quiz[qi], opts = c.querySelectorAll(".opt");
      opts.forEach((o, oi) => { o.classList.remove("sel"); if (oi === q.answer) o.classList.add("right"); else if (oi === picks[qi]) o.classList.add("wrong"); o.querySelector("input").disabled = true; });
      if (picks[qi] === q.answer) score++;
      c.querySelector(".whybox").replaceChildren(el("div", { class: "why" }, (picks[qi] === q.answer ? "Correct. " : "Not quite. ") + q.why));
    });
    s.quiz = Math.max(s.quiz || 0, score);
    const pass = score >= 3;
    if (pass) s.quizDone = true;
    save();
    btn.disabled = true;
    result.replaceChildren(
      el("div", { class: "msg " + (pass ? "ok" : "bad") }, pass ? `You got ${score} of 4. Quiz passed! ❄` : `You got ${score} of 4. You need 3 to pass. Read the explanations, then try again.`),
      pass ? el("button", { class: "gold", onclick: () => openMod(i, "exercise") }, "Next: coding exercise →") : el("button", { onclick: () => openMod(i, "quiz") }, "Try the quiz again"));
  } }, "Check my answers");
  body.append(box, btn, result);
  if (s.quizDone) body.prepend(el("div", { class: "msg ok" }, `You already passed this quiz (best ${s.quiz} of 4). You can retake it anytime.`));
}

// ---------- Exercise (Python runs in Brython, see pyengine.js) ----------
function exercise(m, body, i) {
  const s = ms(m.id), ex = m.exercise;
  const editor = el("textarea", { spellcheck: "false", autocapitalize: "off", autocorrect: "off" });
  editor.value = s.code != null ? s.code : ex.starter;
  editor.addEventListener("input", () => { s.code = editor.value; save(); });
  editor.addEventListener("keydown", e => { if (e.key === "Tab") { e.preventDefault(); const p = editor.selectionStart; editor.setRangeText("    ", p, editor.selectionEnd, "end"); s.code = editor.value; save(); } });
  const stdinBox = el("textarea", { class: "small", spellcheck: "false", placeholder: "Only needed if your program uses input(). Type one answer per line." });
  const out = el("div", {});
  const hintBox = el("div", {});
  const status = el("div", { class: "msg info" }, "Python loads the first time you tap Run (a few seconds).");
  const run = el("button", { class: "gold", onclick: async () => {
    run.disabled = true; out.replaceChildren(el("div", { class: "msg info" }, "Running…"));
    try {
      const runPy = await PyEngine.get();
      await new Promise(r => setTimeout(r, 30)); // let "Running…" paint before Python runs
      let r;
      try { r = runPy(editor.value, ex.tests, stdinBox.value); } catch (e) { r = ["", "The Python engine hit an internal error: " + String((e && e.message) || e), false]; }
      const userOut = String(r[0] || ""), err = r[1] ? String(r[1]) : null, passed = r[2] === true;
      const nodes = [];
      if (userOut) nodes.push(el("small", {}, "Your program printed:"), el("pre", { class: "out" }, userOut));
      if (err) {
        const tail = err.trim().split("\n").slice(-6).join("\n");
        nodes.push(el("div", { class: "msg bad" }, "Not there yet. Read the last line below, it tells you what to fix."), el("pre", { class: "err" }, tail));
      } else if (passed) {
        s.ex = true; save();
        nodes.push(el("div", { class: "msg ok" }, "All checks passed! ❄ Nice work."));
        nodes.push(modDone(m.id) ? (i + 1 < COURSE.modules.length ? el("button", { class: "gold", onclick: () => openMod(i + 1) }, "Module complete → next module") : el("div", { class: "msg ok" }, "You finished the whole course! 🎉")) : el("button", { class: "gold", onclick: () => openMod(i, "quiz") }, "Finish the quiz to unlock the next module"));
      } else nodes.push(el("div", { class: "msg bad" }, "Your code ran, but the checks did not print PASS."));
      out.replaceChildren(...nodes);
    } catch (e) {
      out.replaceChildren(el("div", { class: "msg bad" }, "Python could not start: " + e.message + ". Check the internet connection and try again."));
    }
    status.remove(); run.disabled = false;
  } }, "▶ Run my code");
  const hint = el("button", { class: "alt", onclick: () => {
    if (s.hints < ex.hints.length) s.hints++; save();
    hintBox.replaceChildren(...ex.hints.slice(0, s.hints).map((h, k) => el("div", { class: "msg info" }, `Hint ${k + 1}: ${h}`)),
      s.hints >= ex.hints.length ? el("button", { class: "alt", onclick: () => { hintBox.append(el("pre", {}, ex.solution)); } }, "Show a full solution (try first!)") : "");
  } }, "💡 Hint");
  const reset = el("button", { class: "alt", onclick: () => { editor.value = ex.starter; s.code = ex.starter; save(); } }, "Reset code");
  body.append(
    el("div", { class: "card" }, el("h3", {}, ex.title), el("p", { style: "white-space:pre-wrap" }, ex.instructions)),
    el("div", { style: "margin-top:12px" }, editor),
    el("p", {}, el("small", {}, "Program input (optional)")), stdinBox,
    el("div", {}, run, hint, reset), status, out, hintBox);
  if (s.ex) body.prepend(el("div", { class: "msg ok" }, "You already passed this exercise. You can keep experimenting."));
  if (s.hints) hint.click(), s.hints--, save();
}

const activityTab = makeActivityTab({ ms, ACT, el, save, openMod });
snow();
function openById(id, t) { const idx = COURSE.modules.findIndex(m => m.id == id); if (idx >= 0 && unlocked(idx)) openMod(idx, t); else home(); }
function progress() { return { done: COURSE.modules.filter(m => modDone(m.id)).length, total: COURSE.modules.length, title: COURSE.title, next: COURSE.modules.find((m, i) => unlocked(i) && !modDone(m.id)) }; }
return { home, openById, progress };
})();
