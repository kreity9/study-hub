// ---------- Activities (match / order / fill) ----------
// Study Hub copy: a factory so each section gets its own scope (its own ms/save/openMod/ACT).
// Usage inside a section: const activityTab = makeActivityTab({ ms, ACT, el, save, openMod: (i, t) => openMod(i, t) });
function makeActivityTab(ctx) {
const { ms, ACT, el, save } = ctx;
const openMod = (i, t) => ctx.openMod(i, t);
if (!document.getElementById("act-css")) (function () {
  const st = document.createElement("style"); st.id = "act-css";
  st.textContent = ".mrow{display:grid;grid-template-columns:1fr 1fr;gap:10px}.mcell{padding:10px 12px;border-radius:10px;border:2px solid var(--line);background:var(--panel2);cursor:pointer;margin:6px 0}.mcell.pick{border-color:var(--yel,var(--orange,#FFC928))}.mcell.done{border-color:#4ADE80;background:#12351f;cursor:default}.mcell.bad{border-color:#FF6B6B}.ostep{display:flex;align-items:center;gap:8px;padding:10px 12px;margin:6px 0;border-radius:10px;border:2px solid var(--line);background:var(--panel2)}.ostep span{flex:1}.ostep button{padding:6px 12px;margin:0}.fill{margin:12px 0}.fill input{font:inherit;font-weight:700;width:150px;max-width:40vw;padding:6px 10px;border-radius:8px;border:2px solid var(--line);background:#0e1115;color:inherit}.fill input.ok{border-color:#4ADE80}.fill input.no{border-color:#FF6B6B}@media(max-width:600px){.mrow{grid-template-columns:1fr}}";
  document.head.append(st);
})();
function actShuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function actState(id) { const s = ms(id); return s.act || (s.act = { match: false, order: false, fill: false }); }
function activityTab(m, body, i) {
  const A = (typeof ACT !== "undefined" && ACT[m.id]) || null;
  if (!A) { body.append(el("div", { class: "msg info" }, "No activities for this module yet.")); return; }
  const as = actState(m.id);
  const doneAll = () => as.match && as.order && as.fill;
  const head = el("div", { class: "msg info" }, "Three short activities to check you understood the lesson. They help, and then the quiz is easy.");
  body.append(head);
  // MATCH
  const mc = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, "1. " + A.match.title), el("p", {}, A.match.intro || "Tap a term, then tap its meaning."));
  const left = actShuffle(A.match.pairs.map((p, k) => [p[0], k])), right = actShuffle(A.match.pairs.map((p, k) => [p[1], k]));
  let pick = null, matched = 0; const mmsg = el("div", {});
  const colL = el("div", {}), colR = el("div", {});
  const cells = [];
  function mk(txt, k, side, col) {
    const c = el("div", { class: "mcell" }, txt);
    c.addEventListener("click", () => {
      if (c.classList.contains("done")) return;
      if (!pick || pick.side === side) { if (pick) pick.c.classList.remove("pick"); pick = { c, k, side }; c.classList.add("pick"); return; }
      if (pick.k === k) { pick.c.classList.remove("pick", "bad"); pick.c.classList.add("done"); c.classList.add("done"); pick = null; matched++; if (matched === A.match.pairs.length) { as.match = true; save(); mmsg.replaceChildren(el("div", { class: "msg ok" }, "All matched! ✅")); refresh(); } }
      else { const p = pick.c; c.classList.add("bad"); p.classList.add("bad"); setTimeout(() => { c.classList.remove("bad"); p.classList.remove("bad", "pick"); }, 600); pick = null; }
    });
    col.append(c);
  }
  left.forEach(([t, k]) => mk(t, k, "L", colL)); right.forEach(([t, k]) => mk(t, k, "R", colR));
  mc.append(el("div", { class: "mrow" }, colL, colR), mmsg); if (as.match) mc.append(el("div", { class: "msg ok" }, "Done before ✅ (you can replay)"));
  body.append(mc);
  // ORDER
  const oc = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, "2. " + A.order.title), el("p", {}, A.order.prompt || "Put these steps in the right order."));
  let order = actShuffle(A.order.steps.map((s, k) => ({ s, k }))); if (order.every((o, k) => o.k === k)) order.reverse();
  const olist = el("div", {}), omsg = el("div", {});
  function drawO() {
    olist.replaceChildren(...order.map((o, k) => el("div", { class: "ostep" }, el("b", {}, String(k + 1) + "."), el("span", {}, o.s),
      el("button", { class: "alt", onclick: () => { if (k > 0) { [order[k - 1], order[k]] = [order[k], order[k - 1]]; drawO(); } } }, "↑"),
      el("button", { class: "alt", onclick: () => { if (k < order.length - 1) { [order[k + 1], order[k]] = [order[k], order[k + 1]]; drawO(); } } }, "↓"))));
  }
  drawO();
  oc.append(olist, el("button", { onclick: () => {
    const wrong = order.filter((o, k) => o.k !== k).length;
    if (!wrong) { as.order = true; save(); omsg.replaceChildren(el("div", { class: "msg ok" }, "Perfect order! ✅")); refresh(); }
    else omsg.replaceChildren(el("div", { class: "msg bad" }, `${wrong} step${wrong > 1 ? "s are" : " is"} in the wrong place. Move them and check again.`));
  } }, "Check the order"), omsg);
  if (as.order) oc.append(el("div", { class: "msg ok" }, "Done before ✅ (you can replay)"));
  body.append(oc);
  // FILL
  const fc = el("div", { class: "card", style: "margin-top:14px" }, el("h3", {}, "3. " + A.fill.title), el("p", {}, "Type the missing word in each blank."));
  const inputs = A.fill.items.map(it => { const inp = el("input", { type: "text", autocapitalize: "off", autocorrect: "off", spellcheck: "false", placeholder: it.hint || "" }); fc.append(el("div", { class: "fill" }, it.before + " ", inp, " " + it.after)); return inp; });
  const fmsg = el("div", {});
  fc.append(el("button", { onclick: () => {
    let ok = 0; inputs.forEach((inp, k) => { const good = inp.value.trim().toLowerCase() === String(A.fill.items[k].answer).trim().toLowerCase(); inp.className = good ? "ok" : "no"; if (good) ok++; });
    if (ok === inputs.length) { as.fill = true; save(); fmsg.replaceChildren(el("div", { class: "msg ok" }, "All correct! ✅")); refresh(); }
    else fmsg.replaceChildren(el("div", { class: "msg bad" }, `${ok} of ${inputs.length} right. Fix the red ones and check again.`));
  } }, "Check my answers"), fmsg);
  if (as.fill) fc.append(el("div", { class: "msg ok" }, "Done before ✅ (you can replay)"));
  body.append(fc);
  const nav = el("div", {});
  function refresh() { nav.replaceChildren(doneAll() ? el("div", { class: "msg ok" }, "All 3 activities done! Now take the quiz.") : "", el("button", { class: "alt", onclick: () => openMod(i, "quiz") }, "Go to the quiz →")); }
  refresh(); body.append(nav);
}
return activityTab;
}
