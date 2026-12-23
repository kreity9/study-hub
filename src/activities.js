// ---------- Activities ----------
// Every module keeps the matching game. The rest depends on the course:
//   match   tap a word, then its meaning
//   predict read the code, type what it prints            (Python)
//   fix     a broken program: repair it and run it        (Python)
//   sort    put each thing in the right group             (AI models, Azure)
//   decide  read a real situation, pick what you would do (AI models, Azure)
// Usage: const activityTab = makeActivityTab({ ms, ACT, save, openMod }); activityTab.done(id)
function makeActivityTab(ctx) {
const { ms, ACT, save } = ctx, el = hubEl, KINDS = ["match", "predict", "fix", "sort", "decide"];
const kindsOf = id => KINDS.filter(k => ACT[id] && ACT[id][k]);
function shuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function done(id) { const a = (ms(id).act || {}), k = kindsOf(id); return k.length > 0 && (!!a.was || k.every(x => a[x])); }   // was: finished before the new activities existed (store.js)
const good = t => el("div", { class: "msg ok", role: "status" }, t), bad = t => el("div", { class: "msg bad", role: "status" }, t);

const R = {
  match(A, box, win) {
    const L = shuffle(A.pairs.map((p, k) => [p[0], k])), Q = shuffle(A.pairs.map((p, k) => [p[1], k]));
    let pick = null, n = 0; const fb = el("div", { role: "status" });
    const cell = side => ([t, k]) => {
      const c = el("button", { class: "mcell", type: "button", onclick: () => {
        if (!pick || pick.side === side) { if (pick) pick.c.classList.remove("pick"); pick = { c, k, side }; c.classList.add("pick"); return; }
        const p = pick; pick = null; p.c.classList.remove("pick");
        if (p.k === k) { fb.replaceChildren(); for (const x of [p.c, c]) { x.classList.add("done"); x.disabled = true; } if (++n === A.pairs.length) win("All matched."); }
        else { const w = side === "L" ? k : p.k, d = side === "L" ? p.k : k;   // w = the word you tapped, d = the meaning you tapped
          fb.replaceChildren(el("div", { class: "why" }, el("b", {}, "Not a match. "), `"${A.pairs[d][1]}" goes with ${A.pairs[d][0]}, not with ${A.pairs[w][0]}. Try again.`));
          p.c.classList.add("no"); c.classList.add("no"); setTimeout(() => { p.c.classList.remove("no"); c.classList.remove("no"); }, 700); }
      } }, t);
      return c;
    };
    box.append(el("div", { class: "mrow" }, el("div", {}, L.map(cell("L"))), el("div", {}, Q.map(cell("R")))), fb);
  },
  predict(A, box, win) {
    const ok = new Set(), norm = s => s.replace(/\r/g, "").split("\n").map(x => x.trim()).filter(Boolean).join("\n");
    A.items.forEach((it, k) => {
      const lines = it.output.split("\n").length, fb = el("div", {}); let tries = 0;
      const inp = el("textarea", { class: "ans", rows: String(lines), spellcheck: "false", autocapitalize: "off", autocorrect: "off", id: `pr-${k}-${Math.random().toString(36).slice(2, 7)}`, placeholder: lines > 1 ? `${lines} lines` : "Type what it prints" });
      const check = UI.btn("Check", () => {
        const a = norm(inp.value), b = norm(it.output); if (!a) return; tries++;
        if (a === b) { ok.add(k); inp.disabled = true; check.disabled = true; fb.replaceChildren(good("Yes. " + it.why)); if (ok.size === A.items.length) win("You read all " + A.items.length + " programs correctly."); }
        else fb.replaceChildren(bad(a.toLowerCase() === b.toLowerCase() ? "So close. Check your capital letters." : /^["']|["']$/.test(a) ? "Leave the quotes out. Python does not print them." : tries < 2 ? "Not that. Read it one line at a time, from the top." : "Not yet. " + it.hint),
          tries >= 2 ? UI.btn("Run it and show me", async () => { const o = el("div", {}); fb.replaceChildren(o); await UI.runInto(o, it.code); o.append(el("div", { class: "why" }, it.why)); }, "alt", "play") : null);
      });
      box.append(el("div", { class: "item" }, UI.codeView(it.code), el("label", { class: "lab2", for: inp.id }, "What will it print?"), el("div", { class: "ansrow" }, inp, check), fb));
    });
  },
  fix(A, box, win) {
    const ok = new Set();
    A.items.forEach((it, k) => {
      const out = el("div", {}), more = el("div", {}); let shown = 0;
      const go = async () => {
        run.disabled = true; const r = await UI.runInto(out, ed.value, it.tests, ty.value()); run.disabled = false;
        if (r && r.ok) { ok.add(k); out.append(good("Fixed. " + it.why)); if (ok.size === A.items.length) win("All " + A.items.length + " bugs fixed."); }
      };
      const ed = UI.editor({ value: it.code, label: "Broken program " + (k + 1), min: 3, onrun: go }), ty = UI.typed(it.stdin, it.code + it.solution), run = UI.btn("Run it", go, "", "play");
      box.append(el("div", { class: "item" }, el("p", { class: "want" }, it.goal), ed.box, ty.box, el("div", { class: "row2" }, run,
        UI.btn("Hint", () => { shown++; more.replaceChildren(el("div", { class: "msg info" }, it.hint), shown > 1 ? UI.codeView(it.solution) : el("small", {}, "Tap Hint again to see the answer.")); }, "alt", "hint")), out, more));
    });
  },
  sort(A, box, win) {
    const picks = {}, fb = el("div", {}), items = shuffle(A.items.map((it, k) => Object.assign({ k }, it)));
    const rows = items.map(it => {
      const why = el("div", {}), bs = A.groups.map((g, gi) => el("button", { class: "pickb", type: "button", "aria-pressed": "false", onclick: () => { picks[it.k] = gi; bs.forEach((b, x) => { b.classList.toggle("on", x === gi); b.classList.remove("no", "ok"); b.setAttribute("aria-pressed", String(x === gi)); }); why.replaceChildren(); } }, g));
      return { it, bs, why, box: el("div", { class: "srow" }, el("p", {}, it.t), el("div", { class: "pickrow" }, bs), why) };
    });
    box.append(...rows.map(r => r.box), UI.btn("Check my groups", () => {
      const left = items.filter(it => picks[it.k] == null).length; if (left) { fb.replaceChildren(el("div", { class: "msg info" }, `${left} still to sort.`)); return; }
      let n = 0; rows.forEach(r => { const g = picks[r.it.k], y = g === r.it.g; if (y) n++; r.bs[g].classList.add(y ? "ok" : "no"); r.why.replaceChildren(y ? "" : el("div", { class: "why" }, r.it.why)); });
      if (n === items.length) { fb.replaceChildren(); win("Everything is in the right group."); } else fb.replaceChildren(bad(`${n} of ${items.length} right. Move the red ones and check again.`));
    }), fb);
  },
  decide(A, box, win) {
    const ok = new Set();
    A.items.forEach((it, k) => {
      const fb = el("div", {});
      const bs = it.options.map((o, oi) => el("button", { class: "opt", type: "button", onclick: () => {
        bs.forEach(b => b.classList.remove("wrong")); const y = oi === it.answer; bs[oi].classList.add(y ? "right" : "wrong");
        if (y) { ok.add(k); bs.forEach(b => b.disabled = true); }
        fb.replaceChildren(el("div", { class: "why" }, el("b", {}, y ? "Good call. " : "Think again. "), o.why)); if (ok.size === A.items.length) win("You worked through every situation.");
      } }, o.t));
      box.append(el("div", { class: "item" }, el("p", { class: "want" }, it.q), UI.mixed(bs, it.q), fb));
    });
  }
};
function activityTab(m, body, i) {
  const A = ACT[m.id], ks = kindsOf(m.id);
  if (!ks.length) { body.append(el("div", { class: "msg info" }, "No activities for this module yet.")); return; }
  const s = ms(m.id), as = s.act || (s.act = {}), end = el("div", { class: "gobar" });
  const refresh = () => end.replaceChildren(UI.btn("Go to the quiz", () => ctx.openMod(i, "quiz"), done(m.id) ? "" : "alt", "next"), el("span", { class: "left" }, `${ks.filter(k => as[k]).length} of ${ks.length} activities done` + (as.was && !ks.every(k => as[k]) ? ". You finished this page before, so the new ones are extra practice." : "")));
  for (const k of ks) {
    const inner = el("div", {}), msg = el("div", {}), was = as[k] ? el("p", { class: "was" }, UI.icon("check"), "Done before. Play it again any time.") : null;
    body.append(el("section", { class: "les", "data-act": k }, el("h2", {}, A[k].title), was, A[k].intro ? el("p", {}, A[k].intro) : null, inner, msg));
    R[k](A[k], inner, t => { as[k] = true; save(); msg.replaceChildren(good(t)); refresh(); });
  }
  refresh(); body.append(end);
}
activityTab.done = done;
return activityTab;
}
