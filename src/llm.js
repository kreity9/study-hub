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
    if (b.act) { a.act = a.act || {}; for (const k of ['match','order','fill']) a.act[k] = a.act[k] || b.act[k]; }
    a.quiz = Math.max(a.quiz || 0, b.quiz || 0); a.scenBest = Math.max(a.scenBest || 0, b.scenBest || 0);
  }
}
Store.register("llm", mergeState);
function ms(id) { return state[id] || (state[id] = { quiz: 0, quizDone: false, scen: false, scenBest: 0, widget: false }); }
function modDone(id) { const s = ms(id); return s.quizDone && s.scen; }
function unlocked(i) { return i === 0 || modDone(COURSE.modules[i - 1].id); }

const app = document.getElementById("llm-app");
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
function svgBox(svg, caption) {
  const d = el("div", { class: "fig" });
  const clean = String(svg).replace(/<script[\s\S]*?<\/script>/gi, "").replace(/\son\w+\s*=/gi, " data-x=");
  d.innerHTML = clean;
  if (caption) d.append(el("div", { class: "cap" }, caption));
  return d;
}

// ---------- Home ----------
function home() {
  Hub.nav("llm");
  const done = COURSE.modules.filter(m => modDone(m.id)).length;
  const total = COURSE.modules.reduce((a, m) => a + m.minutes, 0);
  app.replaceChildren(
    el("h1", {}, "🤖 " + COURSE.title),
    el("p", { class: "sub" }, `${COURSE.modules.length} modules · about ${total / 60} hours · diagrams, interactive toys, real-world scenarios`),
    el("div", { class: "bar" }, el("i", { style: `width:${done / COURSE.modules.length * 100}%` })),
    el("p", {}, `${done} of ${COURSE.modules.length} modules finished. Finish the scenario and pass the quiz (3 of 4) to unlock the next one.`),
    el("div", { class: "grid" }, COURSE.modules.map((m, i) => {
      const s = ms(m.id), ok = unlocked(i);
      return el("div", { class: "card mod" + (ok ? "" : " locked"), onclick: () => ok ? openMod(i) : null },
        el("div", { class: "n" }, `Module ${m.id} · ${m.minutes} min`),
        el("div", { class: "t" }, m.title),
        el("div", {},
          el("span", { class: "badge" + (s.scen ? " ok" : "") }, s.scen ? "Scenario ✓" : "Scenario"),
          el("span", { class: "badge" + (s.quizDone ? " ok" : "") }, s.quizDone ? "Quiz ✓" : "Quiz"),
          ok ? null : el("span", { class: "badge" }, "🔒 locked")));
    })),
    el("h2", {}, "Where this came from"),
    el("div", { class: "card" },
      el("p", {}, "Lessons follow the sources below, which were opened and read while the course was built."),
      el("ul", {}, (COURSE.research.sources || []).map(s => el("li", {}, `${s.label}: `, el("a", { href: s.url, target: "_blank", rel: "noopener", style: "color:#4DE1FF" }, s.url), s.note ? " — " + s.note : ""))),
      COURSE.unverified_notes && COURSE.unverified_notes.length ? el("div", {}, el("p", {}, el("b", {}, "NOT CONFIRMED (general knowledge, not read from a page):")), el("ul", {}, COURSE.unverified_notes.map(n => el("li", {}, n)))) : null,
      el("button", { class: "alt", onclick: resetProgress }, "Reset my progress")));
}
let resetArmed = false;
function resetProgress() {
  if (resetArmed) { resetArmed = false; state = Store.reset("llm"); save(); home(); return; }
  resetArmed = true; setTimeout(() => resetArmed = false, 4000);
  const m = el("div", { class: "msg info" }, "Tap Reset again within 4 seconds to erase your progress."); app.prepend(m); setTimeout(() => m.remove(), 4000);
}

// ---------- Module ----------
let tab = "lesson";
function openMod(i, t) {
  tab = t || "lesson";
  Hub.nav("llm-module-" + COURSE.modules[i].id, tab);
  const m = COURSE.modules[i], s = ms(m.id), body = el("div", {});
  const names = { lesson: "📖 Lesson", widget: "🧪 Try it", activity: "🎮 Activities" + (((s.act || {}).match && (s.act || {}).order && (s.act || {}).fill) ? " ✓" : ""), scenario: "💼 Scenario" + (s.scen ? " ✓" : ""), quiz: "🧠 Quiz" + (s.quizDone ? " ✓" : "") };
  app.replaceChildren(
    el("a", { class: "back", onclick: home }, "← All modules"),
    el("h1", {}, `Module ${m.id}: ${m.title}`),
    el("p", { class: "sub" }, `About ${m.minutes} minutes`),
    el("div", { class: "tabs" }, Object.keys(names).map(k => el("div", { class: "tab" + (tab === k ? " on" : ""), onclick: () => openMod(i, k) }, names[k]))),
    body);
  ({ lesson, widget: widgetTab, activity: activityTab, scenario, quiz })[tab](m, body, i);
  window.scrollTo(0, 0);
}
function lesson(m, body, i) {
  body.append(el("div", { class: "card" }, el("h3", {}, "Lesson video"), m.video
    ? el("video", { src: m.video, controls: true, preload: "metadata", playsinline: true, style: "width:100%;border-radius:12px;background:#000;margin-top:8px" })
    : el("p", {}, "The video for this lesson is still being made. Read the lesson below for now.")));
  body.append(el("div", { class: "card" }, el("h3", {}, "By the end you can:"), el("ul", {}, m.goals.map(g => el("li", {}, g)))));
  for (const sec of m.lesson) {
    const c = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, sec.heading), el("p", {}, sec.text));
    if (sec.figure) c.append(svgBox(sec.figure, sec.caption));
    body.append(c);
  }
  body.append(el("button", { class: "or", onclick: () => openMod(i, "widget") }, "Next: try it yourself →"));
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
    const go = el("button", { class: "or", onclick: () => { const w = sampleFrom(d.prompts[cur].next); text += " " + w; line.textContent = text + " …"; seen(); } }, "🎲 Pick the next word");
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
    const go = el("button", { class: "or", onclick: () => { line.textContent = d.prompt + " " + sampleFrom(rw()); } }, "🎲 Sample a word");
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
        el("button", { onclick: () => judge(true, c, fb) }, "👍 Good answer"), el("button", { class: "alt", onclick: () => judge(false, c, fb) }, "👎 Bad answer"), fb);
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
  body.append(el("button", { class: "or", onclick: () => openMod(i, "activity") }, "Next: activities →"));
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
        el("button", { class: "or", onclick: () => openMod(i, "quiz") }, "Next: quiz →"));
      return;
    }
    const st = sc.steps[k], fb = el("div", {}); let done = false;
    area.replaceChildren(el("div", { class: "card", style: "margin-top:14px" }, el("small", {}, `Decision ${k + 1} of ${sc.steps.length}`), el("p", {}, st.situation),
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
  const s = ms(m.id), picks = {}, box = el("div", {});
  m.quiz.forEach((q, qi) => {
    const wrap = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, `Question ${qi + 1}`), el("p", { style: "white-space:pre-wrap" }, q.q), q.code ? el("pre", {}, q.code) : null);
    q.options.forEach((o, oi) => {
      const lab = el("label", { class: "opt" }, el("input", { type: "radio", name: "q" + qi }), o);
      lab.querySelector("input").addEventListener("change", () => { picks[qi] = oi; wrap.querySelectorAll(".opt").forEach(x => x.classList.remove("sel")); lab.classList.add("sel"); });
      wrap.append(lab);
    });
    wrap.append(el("div", { class: "whybox" })); box.append(wrap);
  });
  const result = el("div", {});
  const btn = el("button", { class: "or", onclick: () => {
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
      pass ? (modDone(m.id) ? (i + 1 < COURSE.modules.length ? el("button", { class: "or", onclick: () => openMod(i + 1) }, "Module complete → next module") : el("div", { class: "msg ok" }, "You finished the whole course! 🎉")) : el("button", { class: "or", onclick: () => openMod(i, "scenario") }, "Finish the scenario to unlock the next module")) : el("button", { onclick: () => openMod(i, "quiz") }, "Try the quiz again"));
  } }, "Check my answers");
  body.append(box, btn, result);
  if (s.quizDone) body.prepend(el("div", { class: "msg ok" }, `You already passed this quiz (best ${s.quiz} of 4). You can retake it anytime.`));
}

const activityTab = makeActivityTab({ ms, ACT, el, save, openMod });
function openById(id, t) { const idx = COURSE.modules.findIndex(m => m.id == id); if (idx >= 0 && unlocked(idx)) openMod(idx, t); else home(); }
function progress() { return { done: COURSE.modules.filter(m => modDone(m.id)).length, total: COURSE.modules.length, title: COURSE.title, next: COURSE.modules.find((m, i) => unlocked(i) && !modDone(m.id)) }; }
return { home, openById, progress };
})();
