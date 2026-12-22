// ---------- LLM robot course section (own scope) ----------
const LLM = (function () {
const COURSE = __LLM_CONTENT__;
const ACT = __LLM_ACT__;
let state = Store.slice("llm");
function save() { Store.save(); }
function mergeState(remote) {
  for (const id in remote) {
    const a = state[id], b = remote[id];
    if (!a) { state[id] = b; continue; }
    a.quizDone = a.quizDone || b.quizDone; a.scen = a.scen || b.scen; a.widget = a.widget || b.widget;
    UI.mergeAct(a, b); UI.mergeTurn(a, b); UI.mergeSkip(a, b); UI.mergeScore(a, b, "quiz", 4);
    a.scenBest = Math.max(a.scenBest || 0, b.scenBest || 0);
  }
}
Store.register("llm", mergeState);
function ms(id) { return state[id] || (state[id] = { quiz: 0, quizDone: false, scen: false, scenBest: 0, widget: false }); }
function modDone(id) { const s = ms(id); return s.quizDone && s.scen; }
const N = COURSE.modules.length;
function past(i) { const id = COURSE.modules[i].id; return modDone(id) || UI.skipped(ms(id)); }
function unlocked(i) { return i === 0 || past(i - 1) || past(i); }
function stateOf(m, i) { return modDone(m.id) ? "done" : UI.skipped(ms(m.id)) ? "skipped" : unlocked(i) ? "open" : "locked"; }
function skip(i) { UI.setSkip(ms(COURSE.modules[i].id), true); save(); }

const app = document.getElementById("llm-app");
const el = hubEl;
function svgBox(svg, caption) {
  const d = el("div", { class: "fig" });
  const clean = String(svg).replace(/<script[\s\S]*?<\/script>/gi, "").replace(/\son\w+\s*=/gi, " data-x=");
  d.innerHTML = clean;
  if (caption) d.append(el("div", { class: "cap" }, caption));
  return d;
}

// ---------- Home ----------
let armed = 0;
function home() {
  Hub.nav("llm");
  UI.courseHome({
    app, kind: "llm", word: "Module", title: "How AI models work", sub: `${N} modules, about ${Math.round(COURSE.modules.reduce((a, m) => a + m.minutes, 0) / 60)} hours. Diagrams, hands-on demos and real situations.`,
    rule: "Finish the scenario and pass the quiz to open the next module. If your progress did not save, skip ahead. You can undo a skip.",
    mods: COURSE.modules.map((m, i) => ({ id: m.id, title: m.title, min: m.minutes, state: stateOf(m, i), bits: [["Scenario", ms(m.id).scen], ["Quiz", ms(m.id).quizDone]] })),
    open: i => openMod(i), skipTo: i => { for (let k = 0; k < i; k++) if (!past(k)) skip(k); openMod(i); },
    unskip: i => { UI.setSkip(ms(COURSE.modules[i].id), false); save(); home(); },
    after: el("div", {}, el("details", { class: "more" }, el("summary", {}, "Where the lessons come from, and starting over"), about(),
      UI.btn("Erase my progress in this course", e => { if (Date.now() - armed < 4000) { armed = 0; state = Store.reset("llm"); save(); home(); } else { armed = Date.now(); e.target.textContent = "Tap again to erase it"; } }, "alt")))
  });
  const st = COURSE.modules.map((m, i) => stateOf(m, i)), done = st.filter(x => x === "done").length, body = app.querySelector(":scope > .in");   // the sides of the course page
  Lesson.sides(body, { kind: "llm", title: "Modules", parts: COURSE.modules.map((m, i) => ({ label: m.title, node: document.getElementById("llm-st-" + m.id).closest("li"), done: () => st[i] === "done" })),
    right: k => { const m = COURSE.modules[k]; return [Lesson.card("In module " + m.id, m.picture ? el("img", { src: m.picture.src, alt: "", width: "1528", height: "680" }) : null, el("ul", { class: "rgoals" }, m.goals.map(g => el("li", {}, g)))), Lesson.card("Your progress", Lesson.meter(done, N, "modules finished"))]; } });
}
function about() {
  return [el("p", {}, "Lessons follow the sources below, which were opened and read while the course was built."),
    el("ul", {}, (COURSE.research.sources || []).map(s => el("li", {}, s.label + ": ", el("a", { href: s.url, target: "_blank", rel: "noopener" }, s.url), s.note ? ". " + s.note : ""))),
    COURSE.unverified_notes && COURSE.unverified_notes.length ? el("div", {}, el("p", {}, el("b", {}, "NOT CONFIRMED (general knowledge, not read from a page):")), el("ul", {}, COURSE.unverified_notes.map(n => el("li", {}, n)))) : null];
}

// ---------- Module ----------
function openMod(i, t) {
  const tab = t || "lesson", m = COURSE.modules[i], s = ms(m.id), body = el("div", { class: "in" });
  Hub.nav("llm-module-" + m.id, tab);
  app.replaceChildren(UI.modHead({
    kind: "llm", word: "Module", m, sub: `Module ${m.id} of ${N}, about ${m.minutes} minutes`, s, done: modDone(m.id), cur: tab, back: home, go: k => openMod(i, k),
    tabs: [["lesson", "Lesson"], ["widget", "Try it", s.widget], ["activity", "Activities", activityTab.done(m.id)], ["scenario", "Scenario", s.scen], ["quiz", "Quiz", s.quizDone]],
    skip: () => { skip(i); i + 1 < N ? openMod(i + 1) : home(); }, unskip: () => { UI.setSkip(s, false); save(); openMod(i, tab); }
  }), body);
  ({ lesson, widget: widgetTab, activity: activityTab, scenario, quiz })[tab](m, body, i);
  if (Lesson.is(m)) addSides(m, body, i, tab, s);
  window.scrollTo(0, 0);
}
// Left: where you are on this page. Right: help that fits the page. Activities and quiz never show key words.
function addSides(m, body, i, tab, s) {
  const C = Lesson.card, act = ACT[m.id], kinds = [...body.querySelectorAll("[data-act]")], qs = [...body.querySelectorAll("fieldset.q")];
  const turns = () => m.lesson.filter(c => (s.turn || {})[c.id]).length, acts = () => kinds.filter(x => (s.act || {})[x.dataset.act]).length;
  const todo = () => C("This module", Lesson.checklist([[`Your turns: ${turns()} of ${m.lesson.length}`, turns() === m.lesson.length], ["Try it", s.widget], ["Activities", activityTab.done(m.id)], ["Scenario", s.scen], ["Quiz", s.quizDone]]));
  const P = {
    lesson: { title: "In this lesson", parts: m.lesson.map(c => ({ label: c.heading, node: document.getElementById(Lesson.id("llm", m, c)), done: () => (s.turn || {})[c.id] })),
      right: k => [C("Key words here", el("dl", { class: "rwords" }, m.lesson[k].terms.map(([w, d]) => el("div", {}, el("dt", {}, w), el("dd", {}, d))))), C("The workshop", el("img", { src: m.picture.src, alt: "", width: "1528", height: "680" }), el("p", {}, m.lesson[k].cue)), C("Your progress", Lesson.meter(turns(), m.lesson.length, "turns done"))] },
    widget: { title: "On this page", parts: [{ label: m.widget.title, node: body.querySelector(".card"), done: () => s.widget }], right: () => [C("Things to try", el("ol", { class: "rtry" }, m.widget.tries.map(t => el("li", {}, t)))), todo()] },
    activity: { title: "Activities", parts: kinds.map(x => ({ label: act[x.dataset.act].title, node: x, done: () => (s.act || {})[x.dataset.act] })), right: () => [C("How this works", el("p", {}, "Nothing here is graded. A wrong pick tells you why, and you can try again as many times as you want.")), C("Your progress", Lesson.meter(acts(), kinds.length, "activities done")), todo()] },
    scenario: { title: m.scenario.title, parts: m.scenario.steps.map((x, k) => ({ label: "Decision " + (k + 1), node: null })), right: () => [C("How this works", el("p", {}, "Pick what you would do. Each choice gets a short explanation. Reach the end and the scenario counts as finished.")), todo()] },
    quiz: { title: "Questions", grid: true, parts: qs.map(q => ({ node: q, done: () => !!q.querySelector("input:checked") })), right: () => { const n = qs.filter(q => q.querySelector("input:checked")).length; return [C("How this works", el("p", {}, `Get ${UI.need(m.quiz.length)} of ${m.quiz.length} right to pass. You can take it again as often as you want.`), s.quiz ? el("p", {}, `Best so far: ${s.quiz} of ${s.quizOf || 4}.`) : null), C("Your progress", Lesson.meter(n, qs.length, "answered")), todo()]; } }
  };
  Lesson.sides(body, Object.assign({ kind: "llm" }, P[tab]));
}
function lesson(m, body, i) {
  if (Lesson.is(m)) { Lesson.render({ kind: "llm", m, body, s: ms(m.id), save, next: ["Next: try it yourself", () => openMod(i, "widget")] }); return; }
  body.append(el("section", { class: "les first" }, el("h2", {}, "What you will be able to do"), el("ul", { class: "goals" }, m.goals.map(g => el("li", {}, g))),
    m.video ? el("details", { class: "more" }, el("summary", {}, "Watch the lesson video"), el("video", { src: m.video, controls: true, preload: "metadata", playsinline: true })) : null));
  for (const sec of m.lesson) {
    const c = el("div", { class: "card" }, el("h3", {}, sec.heading), el("p", {}, sec.text));
    if (sec.figure) c.append(svgBox(sec.figure, sec.caption));
    body.append(c);
  }
  body.append(el("button", { class: "or", onclick: () => openMod(i, "widget") }, "Next: try it yourself"));
}

// ---------- Widgets ----------
function pbars(items, hi) {
  return el("div", {}, items.map(([w, p], k) => el("div", { class: "prow" }, el("div", { class: "w" }, w), el("div", { class: "b" }, el("i", { style: `width:${Math.round(p * 100)}%` })), el("div", { class: "p" }, Math.round(p * 100) + "%"))));
}
function sampleFrom(items) { let r = Math.random(), a = 0; for (const [w, p] of items) { a += p; if (r <= a) return w; } return items[items.length - 1][0]; }
const W = {
  tokenizer(d, box, seen) {
    const ta = el("textarea", { spellcheck: "false" }); ta.value = d.samples[0];
    const out = el("div", {}), cnt = el("p", {});
    const colors = ["#4DE1FF", "#FF9F43", "#5CF2A0", "#F7E26B", "#C7A6FF", "#FF8FB1"];
    function tok(t) {
      const parts = []; const re = /\s?[A-Za-z']+|\s?\d+|\s?[^\sA-Za-z\d]/g; let m;
      while ((m = re.exec(t))) { let w = m[0]; while (w.replace(/^\s/, "").length > 6) { const lead = /^\s/.test(w) ? 1 : 0; parts.push(w.slice(0, lead + 4)); w = w.slice(lead + 4); } parts.push(w); }
      return parts;
    }
    function draw() { const p = tok(ta.value); out.replaceChildren(...p.map((x, k) => el("span", { class: "chip", style: `background:${colors[k % colors.length]}` }, x.replace(/ /g, "␣")))); cnt.textContent = `${p.length} pieces for ${ta.value.length} characters`; seen(); }
    ta.addEventListener("input", draw);
    box.append(el("div", {}, d.samples.map((s, k) => el("button", { class: "alt", onclick: () => { ta.value = s; draw(); } }, "Sample " + (k + 1)))), ta, cnt, out,
      el("small", {}, "A simplified splitter for learning. Real models use a learned vocabulary, so real token counts differ. The ␣ mark shows a space."));
    draw();
  },
  nextword(d, box, seen) {
    let cur = 0, text = d.prompts[0].text; const line = el("h3", {}), bars = el("div", {});
    function draw() { line.textContent = text + " …"; bars.replaceChildren(pbars(d.prompts[cur].next)); }
    const btns = d.prompts.map((p, k) => el("button", { class: "alt", onclick: () => { cur = k; text = p.text; draw(); } }, "Prompt " + (k + 1)));
    const go = el("button", { class: "or", onclick: () => { const w = sampleFrom(d.prompts[cur].next); text += " " + w; line.textContent = text + " …"; seen(); } }, "Pick the next word");
    box.append(el("div", {}, btns), el("div", { class: "card", style: "margin:10px 0" }, line), bars, go,
      el("small", {}, "The model scores every possible next word, then picks one. Picking again can give a different word."));
    draw();
  },
  temperature(d, box, seen) {
    let T = 1; const bars = el("div", {}), lab = el("h3", {}), line = el("p", { style: "font-size:1.15rem" }, d.prompt + " …");
    const rw = () => { const a = d.next.map(([w, p]) => [w, Math.pow(p, 1 / T)]); const s = a.reduce((x, y) => x + y[1], 0); return a.map(([w, v]) => [w, v / s]); };
    function draw() { lab.textContent = `Temperature: ${T.toFixed(1)} ` + (T < 0.5 ? "(very predictable)" : T > 1.3 ? "(very random)" : "(balanced)"); bars.replaceChildren(pbars(rw())); }
    const sl = el("input", { type: "range", min: "0.1", max: "2", step: "0.1", value: "1" });
    sl.addEventListener("input", () => { T = +sl.value; draw(); seen(); });
    const go = el("button", { class: "or", onclick: () => { line.textContent = d.prompt + " " + sampleFrom(rw()); } }, "Sample a word");
    box.append(line, lab, sl, bars, go, el("small", {}, "Low temperature sharpens the favorite. High temperature flattens the odds so rarer words get picked more often."));
    draw();
  },
  attention(d, box, seen) {
    let sel = null; const row = el("div", { style: "margin:10px 0" }), note = el("p", {});
    function draw() {
      row.replaceChildren(...d.tokens.map(t => {
        const f = sel && d.focus[sel] ? d.focus[sel][t] : 0;
        const can = d.focus[t];
        const e = el("span", { class: "tok" + (sel === t ? " focus" : ""), style: `cursor:${can ? "pointer" : "default"};` + (f ? `background:rgba(255,159,67,${0.2 + f * 0.8})` : "") }, t + (f ? ` ${Math.round(f * 100)}%` : ""));
        if (can) e.addEventListener("click", () => { sel = t; draw(); seen(); });
        return e;
      }));
      note.textContent = sel ? `When the model reads "${sel}", the glowing words are the ones it pays the most attention to.` : "Tap a word with a pointer cursor (the ones that have attention data).";
    }
    box.append(el("p", {}, d.sentence), row, note, el("small", {}, "Illustrative numbers made for teaching. Real models run many attention heads at once."));
    draw();
  },
  contextwindow(d, box, seen) {
    let lim = d.limit; const lab = el("h3", {}), list = el("div", {});
    const total = d.messages.reduce((a, m) => a + m.tokens, 0);
    function draw() {
      let sum = 0; const keep = new Set();
      for (let k = d.messages.length - 1; k >= 0; k--) { if (sum + d.messages[k].tokens <= lim) { sum += d.messages[k].tokens; keep.add(k); } else break; }
      lab.textContent = `Window size: ${lim} tokens — the model can see ${keep.size} of ${d.messages.length} messages`;
      list.replaceChildren(...d.messages.map((m, k) => el("div", { class: "msgrow " + (keep.has(k) ? "in" : "out") }, el("b", {}, m.who + " "), `(${m.tokens} tokens) `, m.text)));
    }
    const sl = el("input", { type: "range", min: String(Math.min(...d.messages.map(m => m.tokens))), max: String(total), step: "1", value: String(lim) });
    sl.addEventListener("input", () => { lim = +sl.value; draw(); seen(); });
    box.append(lab, sl, list, el("small", {}, "Messages that do not fit in the window are not seen by the model at all. It cannot remember what fell out."));
    draw();
  },
  rag(d, box, seen) {
    let q = 0; const qbox = el("h3", {}), docs = el("div", {}), res = el("div", {});
    function draw() {
      qbox.textContent = `Question ${q + 1} of ${d.questions.length}: ${d.questions[q].q}`; res.replaceChildren();
      docs.replaceChildren(...d.docs.map((doc, k) => el("div", { class: "card", style: "margin:8px 0;cursor:pointer", onclick: () => pick(k) }, el("b", {}, doc.title), el("div", { style: "color:#9FB7C8;font-size:.95rem" }, doc.text))));
    }
    function pick(k) {
      const ok = k === d.questions[q].best; seen();
      res.replaceChildren(el("div", { class: "msg " + (ok ? "ok" : "bad") }, ok ? "Good retrieval! The AI now reads this document and answers from it." : `That is not the best match. The best one is "${d.docs[d.questions[q].best].title}". Retrieval quality decides answer quality.`),
        q + 1 < d.questions.length ? el("button", { class: "or", onclick: () => { q++; draw(); } }, "Next question") : el("div", { class: "msg info" }, "You finished all the questions."));
    }
    box.append(qbox, el("small", {}, "Tap the document a retrieval system should fetch before the AI answers."), docs, res);
    draw();
  },
  agentloop(d, box, seen) {
    let n = 0; const goal = el("div", { class: "card" }, el("h3", {}, "Goal"), d.goal), list = el("div", {});
    const btn = el("button", { class: "or", onclick: () => {
      if (n < d.steps.length) { const s = d.steps[n++]; list.append(el("div", { class: "step " + s.type }, el("b", {}, s.type), el("div", {}, s.text))); seen(); }
      if (n >= d.steps.length) btn.disabled = true;
    } }, "▶ Next step");
    box.append(goal, list, btn, el("small", {}, "An agent repeats: think, use a tool, read the result, then decide what to do next until it can answer."));
  },
  evals(d, box, seen) {
    let k = 0, score = 0; const area = el("div", {});
    function draw() {
      if (k >= d.cases.length) { area.replaceChildren(el("div", { class: "msg ok" }, `You judged ${score} of ${d.cases.length} correctly.`), el("button", { class: "alt", onclick: () => { k = 0; score = 0; draw(); } }, "Play again")); return; }
      const c = d.cases[k], fb = el("div", {});
      area.replaceChildren(el("div", { class: "card" }, el("small", {}, `Case ${k + 1} of ${d.cases.length}`), el("p", {}, el("b", {}, "Prompt: "), c.prompt), el("p", {}, el("b", {}, "AI answer: "), c.response)),
        el("button", { onclick: () => judge(true, c, fb) }, "Good answer"), el("button", { class: "alt", onclick: () => judge(false, c, fb) }, "Bad answer"), fb);
    }
    function judge(v, c, fb) {
      if (fb.childNodes.length) return; seen();
      const ok = v === c.good; if (ok) score++;
      fb.replaceChildren(el("div", { class: "msg " + (ok ? "ok" : "bad") }, (ok ? "Correct. " : "Not quite. ") + c.why), el("button", { class: "or", onclick: () => { k++; draw(); } }, "Next"));
    }
    box.append(area); draw();
  }
};
function widgetTab(m, body, i) {
  const w = m.widget, s = ms(m.id);
  const box = el("div", { class: "card" }, el("h3", {}, w.title), el("p", {}, w.intro));
  body.append(box);
  const inner = el("div", {}); box.append(inner);
  try { W[w.type](w.data, inner, () => { if (!s.widget) { s.widget = true; save(); } }); } catch (e) { inner.append(el("div", { class: "msg bad" }, "This toy failed to load.")); }
  body.append(el("button", { class: "or", onclick: () => openMod(i, "activity") }, "Next: activities"));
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
        el("button", { class: "or", onclick: () => openMod(i, "quiz") }, "Next: quiz"));
      return;
    }
    Lesson.step(k);
    const st = sc.steps[k], fb = el("div", {}); let done = false;
    area.replaceChildren(el("div", { class: "card" }, el("small", {}, `Decision ${k + 1} of ${sc.steps.length}`), el("p", {}, st.situation),
      st.options.map(o => { const b = el("div", { class: "opt", onclick: () => {
        if (done) return; done = true; if (o.best) best++;
        b.classList.add(o.best ? "right" : "wrong");
        fb.replaceChildren(el("div", { class: "why" }, (o.best ? "Best choice. " : "Not the best. ") + o.feedback), !o.best ? el("div", { class: "why" }, "Better: " + st.options.find(x => x.best).text) : "",
          el("button", { class: "or", onclick: () => { k++; draw(); } }, k + 1 < sc.steps.length ? "Next decision" : "Finish scenario"));
      } }, o.text); return b; }), fb));
  }
  draw();
}

// ---------- Quiz ----------
function quiz(m, body, i) {
  const s = ms(m.id);
  UI.quiz({ body, qs: m.quiz, s, save, was: 4, name: "llm" + m.id + "q", retry: () => openMod(i, "quiz"), pass: () => [modDone(m.id) ? (i + 1 < N ? UI.btn("Next module", () => openMod(i + 1), "", "next") : el("div", { class: "msg ok" }, "You finished the whole course.")) : UI.btn("Finish the scenario to open the next module", () => openMod(i, "scenario"), "", "next")] });
}

const activityTab = makeActivityTab({ ms, ACT, save, openMod });
function openById(id, t) { const k = COURSE.modules.findIndex(m => m.id == id); if (k >= 0 && unlocked(k)) openMod(k, t); else home(); }
function progress() { const st = COURSE.modules.map(stateOf); return { done: st.filter(x => x === "done").length, total: N, title: COURSE.title, states: st, next: COURSE.modules[st.indexOf("open")] }; }
return { home, openById, progress };
})();
