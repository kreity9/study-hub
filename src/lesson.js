// ---------- Lessons in the new format, and the two side panels ----------
// One part of a lesson = {id, heading, idea:[..], terms:[[word, meaning]], picture, fig, example, toy, mistake, turn}
// Old modules (no `idea`) keep the old lesson page until they are rewritten.
const Lesson = (function () {
const el = hubEl, COLORS = ["#B8432A", "#1D5F99", "#F2B927", "#2C7440", "#8E6BB0"];
const soft = l => { const t = l.reduce((a, x) => a + Math.exp(x), 0); return l.map(x => Math.exp(x) / t); };
// Round to whole percents that still add up to exactly 100.
function pct(ps) { const r = ps.map(p => Math.floor(p * 100)), left = 100 - r.reduce((a, b) => a + b, 0); ps.map((p, i) => [p * 100 - r[i], i]).sort((a, b) => b[0] - a[0]).slice(0, left).forEach(x => r[x[1]]++); return r; }
const num = x => (x < 0 ? "−" : "") + Math.abs(x).toFixed(1);
function table(words, scores, sel) {
  const p = soft(scores), r = pct(p);
  return el("div", { class: "stab", role: "table", "aria-label": "Scores and percentages" }, el("div", { class: "shead", role: "row" }, ["Word", "Raw score", "After softmax", ""].map(t => el("span", { role: "columnheader" }, t))),
    words.map((w, i) => el("div", { class: "sline" + (sel === i ? " me" : ""), role: "row" }, el("b", { role: "cell" }, w), el("span", { class: "raw1", role: "cell" }, num(scores[i])), el("span", { class: "sbar", role: "cell" }, el("i", { style: `width:${p[i] * 100}%` })), el("span", { class: "spc", role: "cell" }, r[i] + "%"))));
}
const FIG = {
  scores: f => table(f.rows.map(x => x[0]), f.rows.map(x => x[1])),
  compare: f => el("div", { class: "two" }, f.boxes.map(([h, t]) => el("div", { class: "cbox" }, el("small", {}, h), el("p", {}, t)))),
  steps: f => el("div", {}, el("ol", { class: "steps" + (f.loop ? " loop" : "") }, f.rows.map(([h, t]) => el("li", {}, el("b", {}, h), el("span", {}, t)))), f.loop ? el("p", { class: "again" }, UI.icon("undo"), "Back to step 1, with new text") : null)
};
function fig(f) { return el("figure", { class: "lfig" }, FIG[f.kind](f), f.cap ? el("figcaption", {}, f.cap) : null); }

// ---------- small things to play with inside a lesson ----------
const TOY = {
  scores(t, box) {
    const W = t.rows.map(x => x[0]), S = t.rows.map(x => x[1]), out = el("div", {}), lab = el("output", {}), sum = el("p", { class: "aft", role: "status" });
    const sl = el("input", { type: "range", min: "-2", max: "5", step: "0.04", value: String(S[0]), "aria-label": `Raw score for ${W[0]}` });
    const draw = () => { S[0] = +sl.value; const r = pct(soft(S)); lab.textContent = num(S[0]); out.replaceChildren(table(W, S, 0)); sum.textContent = `${r.join(" + ")} = 100. ` + (S[0] <= -1 ? "Even with a score below 0, " + W[0] + " keeps a small share." : S[0] >= 4 ? "A high score squeezes the others, but none of them reach zero." : "One score changed and every share moved."); };
    sl.addEventListener("input", draw); draw();
    box.append(el("label", { class: "slide" }, el("span", {}, `Raw score for ${W[0]}: `, lab), sl), out, sum);
  },
  spin(t, box) {
    const W = t.rows.map(x => x[0]), p = soft(t.rows.map(x => x[1])), exp = pct(p), got = W.map(() => 0); let n = 0, turn = 0, a = 0, busy = false;
    const at = f => [100 + 92 * Math.sin(f * 2 * Math.PI), 100 - 92 * Math.cos(f * 2 * Math.PI)], start = [];
    const slices = W.map((w, i) => { start.push(a); const A = at(a), B = at(a + p[i]), big = p[i] > .5 ? 1 : 0; a += p[i]; return `<path d="M100 100L${A}A92 92 0 ${big} 1 ${B}Z" fill="${COLORS[i]}" stroke="#F7EFDC" stroke-width="2"/>`; }).join("");
    const wheel = UI.svg(`<svg viewBox="0 0 200 212" role="img" aria-label="Prize wheel. ${W.map((w, i) => `${w} ${exp[i]} percent`).join(", ")}"><g transform="translate(0 12)"><circle cx="100" cy="100" r="97" fill="#C9973A"/><g class="wh">${slices}</g><circle cx="100" cy="100" r="9" fill="#C9973A" stroke="#F7EFDC" stroke-width="2"/></g><path d="M90 0h20l-10 24z" fill="#C8412B" stroke="#fff" stroke-width="1.5"/></svg>`, "wheel");
    const g = wheel.querySelector(".wh"), say = el("p", { class: "aft", role: "status" }, "No spins yet."), tab = el("div", { class: "tally2" });
    const pick = () => { let r = Math.random(), k = 0; while (k < p.length - 1 && r > p[k]) r -= p[k++]; got[k]++; n++; return k; };
    const draw = () => tab.replaceChildren(el("div", { class: "tl hd" }, el("span"), el("span", {}, "Word"), el("span", {}, "Slice"), el("span", {}, "You got")), ...W.map((w, i) => el("div", { class: "tl" }, el("i", { style: `background:${COLORS[i]}` }), el("b", {}, w), el("span", {}, exp[i] + "%"), el("span", {}, n ? `${got[i]} of ${n}` : "–"))));
    const aim = k => { const mid = (start[k] + p[k] * (.15 + Math.random() * .7)) * 360; turn += 720 + ((360 - mid) - (turn % 360) + 360) % 360; g.style.transform = `rotate(${turn}deg)`; };
    const one = UI.btn("Spin once", () => { if (busy) return; const k = pick(), still = UI.reduce(); busy = one.disabled = many.disabled = true; say.textContent = "Spinning"; aim(k); setTimeout(() => { busy = one.disabled = many.disabled = false; draw(); say.textContent = `It landed on ${W[k]}. "The snowman wore a ${W[k]}."`; }, still ? 0 : 1500); }, "", "play");
    const many = UI.btn("Spin 20 times", () => { let k; for (let i = 0; i < 20; i++) k = pick(); aim(k); draw(); const top = got.indexOf(Math.max(...got)); say.textContent = `After ${n} spins, ${W[top]} is in front with ${got[top]}. ` + (n < 60 ? "Keep going. The more you spin, the closer you usually get to the slices." : "Compare your counts with the slices."); }, "alt");
    draw(); box.append(el("div", { class: "spin" }, wheel, el("div", {}, tab, el("div", { class: "row2" }, one, many))), say);
  },
  train(t, box) {
    const first = [.12, .2, -.1, .2], out = el("div", {}), say = el("p", { class: "aft", role: "status" }), one = UI.btn("One practice round", () => go(1), "", "play"), ten = UI.btn("10 more rounds", () => go(10), "alt");
    let S = first.slice(), n = 0;
    const draw = () => out.replaceChildren(table(t.words, S, 0));
    // The real learning step for softmax: move each score by (what was true - what it guessed), times a small number.
    const go = k => { const was = pct(soft(S))[0]; for (let i = 0; i < k; i++) { const p = soft(S); S = S.map((x, j) => x + .4 * ((j === 0 ? 1 : 0) - p[j])); n++; } draw(); const now = pct(soft(S))[0]; say.textContent = `Round ${n}. It gave ${t.words[0]} ${was} percent. The page says ${t.words[0]}, so the numbers were nudged. Now it gives ${now} percent.`; };
    const reset = () => { S = first.slice(); n = 0; draw(); say.textContent = "Untrained. Every word gets about the same share."; };
    reset(); box.append(el("p", { class: "cover" }, t.text + " ", el("span", {}, "hidden word")), out, el("div", { class: "row2" }, one, ten, UI.btn("Start over", reset, "link", "undo")), say,
      el("small", {}, "This toy has 4 numbers and takes big steps so you can see them move. A real model has far more numbers and each nudge is tiny."));
  }
};
function turnBox(c, s, save) {
  const u = c.turn, T = s.turn || (s.turn = {}), mark = el("span", { class: "was" }), fb = el("div", { role: "status" }), did = () => { if (T[c.id]) mark.replaceChildren(UI.icon("check"), "Done"); };
  const bs = u.options.map((o, k) => el("button", { class: "opt", type: "button", onclick: () => {
    const y = k === u.answer; bs.forEach(b => b.classList.remove("wrong")); bs[k].classList.add(y ? "right" : "wrong");
    if (y) { T[c.id] = true; save(); did(); bs.forEach(b => b.disabled = true); }
    fb.replaceChildren(el("div", { class: "why" }, el("b", {}, y ? "Correct. " : "Not that one. "), o.why, y ? "" : " Try again."));
  } }, o.t));
  did(); return el("div", { class: "turn" }, el("h3", {}, "Your turn ", mark), el("p", {}, u.q), bs, fb);
}
const sid = (kind, m, c) => `${kind}-${m.id}-${c.id}`;
function jump(node) { node.scrollIntoView({ behavior: UI.reduce() ? "auto" : "smooth", block: "start" }); const h = node.querySelector("h2,legend") || node; h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
// o = {kind, m, body, s, save, next:[label, go]}
function render(o) {
  const { m, body, s, save, kind } = o, T = s.turn || (s.turn = {}), n = m.lesson.filter(c => T[c.id]).length, L = m.lesson.length;
  body.append(el("section", { class: "les first" }, m.picture ? el("img", { class: "hero-pic", src: m.picture.src, alt: m.picture.alt, width: "1528", height: "680" }) : null, m.picture ? el("p", { class: "idea" }, m.picture.text) : null,
    el("h2", {}, "What you will be able to do"), el("ul", { class: "goals" }, m.goals.map(g => el("li", {}, g))),
    m.video ? el("details", { class: "more" }, el("summary", {}, "Watch the lesson video"), el("video", { src: m.video, controls: true, preload: "metadata", playsinline: true })) : null));
  body.append(el("nav", { class: "les jump", "aria-label": "Parts of this lesson" }, el("h2", {}, `${L} small parts`), el("p", {}, n === L ? "You finished every turn. Come back to any part you want to see again." : n ? `You finished ${n} of ${L} turns. Pick up where you left off.` : "Take them one at a time. Each part ends with a turn for you."),
    el("ol", {}, m.lesson.map(c => el("li", {}, el("button", { class: "link", type: "button", onclick: () => jump(document.getElementById(sid(kind, m, c))) }, c.heading), T[c.id] ? el("span", { class: "was" }, UI.icon("check"), "Done") : null)))));
  m.lesson.forEach((c, k) => {
    const x = c.example, toy = c.toy ? el("div", { class: "toy" }, el("h3", {}, "Play with it"), el("p", {}, c.toy.say)) : null; if (toy) TOY[c.toy.kind](c.toy, toy);
    body.append(el("section", { class: "les part", id: sid(kind, m, c) }, el("p", { class: "nth" }, `Part ${k + 1} of ${L}`), el("h2", {}, c.heading), c.idea.map((t, j) => el("p", { class: j ? "" : "idea" }, t)),
      el("dl", { class: "words" }, c.terms.map(([w, d]) => el("div", {}, el("dt", {}, w), el("dd", {}, d)))),
      el("p", { class: "life" }, el("b", {}, "Picture it like this. "), c.picture), c.fig ? fig(c.fig) : null,
      x ? [el("h3", {}, "One worked example"), el("p", {}, x.say), x.fig ? fig(x.fig) : null, x.after ? el("p", {}, x.after) : null] : null, toy,
      c.mistake ? [el("h3", {}, "An easy mix-up"), el("div", { class: "two mix" }, el("div", { class: "cbox no" }, el("small", {}, "Not true"), el("p", {}, c.mistake.wrong)), el("div", { class: "cbox yes" }, el("small", {}, "True"), el("p", {}, c.mistake.right)))] : null,
      turnBox(c, s, save)));
  });
  body.append(el("div", { class: "gobar" }, UI.btn(o.next[0], o.next[1], "", "next")));
}

// ---------- side panels ----------
// sides(body, {kind, title, parts:[{label, node, done}], grid, right}) wraps the page: list on the left, helper on the right.
// right(at) gives the helper's content; `at` is the part you are reading. Narrow windows hide both (hub.css).
let live = null, tick = 0;
let held = -1;   // the part he just clicked: keeps its mark at the very bottom of the page, until he scrolls himself
["wheel", "touchmove", "keydown"].forEach(e => window.addEventListener(e, () => { held = -1; }, { passive: true }));
function sides(body, o) {
  held = -1;
  const at = { i: 0 }, btns = o.parts.map((p, i) => el("button", { type: "button", onclick: () => { if (p.node) { held = i; jump(p.node); if (live) live.find(); } } }, el("span", { class: "n" }), o.grid ? null : el("span", {}, p.label)));
  const left = el("nav", { class: "rail", "aria-label": o.title }, el("h2", {}, o.title), el("ol", { class: o.grid ? "rgrid" : "" }, btns.map(b => el("li", {}, b)))), right = el("div", { class: "rail" });
  const wrap = el("div", { class: "page sd-" + o.kind }, el("aside", { class: "side l" }, left), null, el("aside", { class: "side r", "aria-label": "Study helper" }, right));
  body.replaceWith(wrap); wrap.insertBefore(body, wrap.lastChild);
  live = { wrap, find() {   // the part you are reading: the last one whose top has passed under the menu
      if (!o.parts[0] || !o.parts[0].node) return; let i = 0; o.parts.forEach((p, k) => { if (p.node.getBoundingClientRect().top < Math.min(300, innerHeight * .35)) i = k; });
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) i = held >= 0 ? held : o.parts.length - 1; if (i !== at.i) { at.i = i; this.draw(); } },
    draw() {
      o.parts.forEach((p, i) => { const d = !!(p.done && p.done()), b = btns[i]; b.classList.toggle("on", i === at.i); b.classList.toggle("did", d); if (i === at.i) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
        b.firstChild.replaceChildren(d && !o.grid ? UI.icon("check") : String(i + 1)); b.setAttribute("aria-label", (o.grid ? "Question " + (i + 1) : p.label) + (d ? (o.grid ? ", answered" : ", done") : "")); });
      right.replaceChildren(...[o.right(at.i)].flat(3).filter(Boolean)); },
    go(i) { at.i = i; this.draw(); } };
  live.draw(); live.find();
  body.addEventListener("change", () => live && live.draw());
}
const on = () => live && live.wrap.isConnected ? live : (live = null);
window.addEventListener("scroll", () => { if (!tick) tick = requestAnimationFrame(() => { tick = 0; if (on()) live.find(); }); }, { passive: true });
document.addEventListener("hub:save", () => { if (on()) live.draw(); });
const card = (h, ...k) => el("section", { class: "rcard" }, el("h2", {}, h), k);
const meter = (n, of, what) => el("div", { class: "rmeter" }, el("p", {}, el("b", {}, `${n} of ${of}`), " " + what), el("div", { class: "bar" }, el("i", { style: `width:${of ? n / of * 100 : 0}%` })));
const checklist = rows => el("ul", { class: "rlist" }, rows.map(([t, d]) => el("li", { class: d ? "did" : "" }, el("span", { class: "n" }, d ? UI.icon("check") : ""), t)));
return { render, sides, card, meter, checklist, step: i => { if (on()) live.go(i); }, is: m => !!(m.lesson[0] && Array.isArray(m.lesson[0].idea)), id: sid };
})();
