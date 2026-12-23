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
  steps: f => el("div", {}, el("ol", { class: "steps", style: `--n:${f.rows.length}` }, f.rows.map(([h, t]) => el("li", {}, el("b", {}, h), el("span", {}, t)))), f.loop ? el("p", { class: "again" }, UI.icon("undo"), f.loop === true ? "Back to step 1, with new text" : f.loop) : null),
  // plain shares in percent, no raw scores: f.head = [first column, second column]
  bars: f => el("div", { class: "stab", role: "table", "aria-label": f.head.join(" and ") }, el("div", { class: "shead pl", role: "row" }, [...f.head, ""].map(t => el("span", { role: "columnheader" }, t))),
    f.rows.map(([w, p]) => el("div", { class: "sline pl", role: "row" }, el("b", { role: "cell" }, w), el("span", { class: "sbar", role: "cell" }, el("i", { style: `width:${p}%` })), el("span", { class: "spc", role: "cell" }, p + "%")))),
  map: f => UI.svg(mapSvg(f.pts, null)),
  table: f => el("div", { class: "tscroll", tabindex: "0", role: "region", "aria-label": f.cap || f.head.join(", ") }, el("table", { class: "ltab" }, el("thead", {}, el("tr", {}, f.head.map(h => el("th", { scope: "col" }, h)))), el("tbody", {}, f.rows.map(r => el("tr", {}, r.map((c, i) => i ? el("td", {}, c) : el("th", { scope: "row" }, c))))))),
  // a drawing made for this course (scripts, never typed by a visitor)
  svg: f => { const d = el("div", { class: "fig" }); d.innerHTML = String(f.svg).replace(/<script[\s\S]*?<\/script>/gi, "").replace(/\son\w+\s*=/gi, " data-x="); return d; }
};
// where a fact comes from: read on an official page, or not checked yet (Azure course)
const LAB = { VERIFIED: "v", REPORTED: "r", "NOT CONFIRMED": "n" };
const label = l => l ? el("span", { class: "lab " + (LAB[l] || "n") }, l) : null;
// Words as dots on a flat map. pts = [[word, x, y]], x 0 to 640, y 0 to 300. sel = the dot he tapped.
const far = (a, b) => Math.hypot(a[1] - b[1], a[2] - b[2]);
function mapSvg(P, sel) {
  const near = sel === null ? null : P.map((p, i) => [far(p, P[sel]), i]).filter(x => x[1] !== sel).sort((a, b) => a[0] - b[0]), dot = (p, i) => `<circle cx="${p[1]}" cy="${p[2]}" r="${i === sel ? 11 : 8}" class="${i === sel ? "me" : ""}"/><text x="${p[1]}" y="${p[2] + 29}" text-anchor="middle">${p[0]}</text>`;
  const line = (i, c) => `<path d="M${P[sel][1]} ${P[sel][2]}L${P[i][1]} ${P[i][2]}" class="${c}"/>`;
  return `<svg class="wmap" viewBox="0 0 640 300" role="img" aria-label="Word map with ${P.map(p => p[0]).join(", ")}"><path class="gr" d="M0 75H640M0 150H640M0 225H640M160 0V300M320 0V300M480 0V300"/>${near ? line(near[near.length - 1][1], "fa") + line(near[0][1], "ne") : ""}${P.map(dot).join("")}</svg>`;
}
function fig(f) { return el("figure", { class: "lfig" }, FIG[f.kind](f), f.cap ? el("figcaption", {}, f.cap) : null); }

// ---------- small things to play with inside a lesson ----------
const TOY = {
  // press the button, one piece is added, and the whole text is read again
  loop(t, box) {
    const text = el("p", { class: "cover grow" }), say = el("p", { class: "aft", role: "status" }); let n = 0;
    const draw = () => { text.replaceChildren(t.start, ...t.pieces.slice(0, n).map((w, i) => el("span", { class: i === n - 1 ? "new" : "" }, w))); add.disabled = n === t.pieces.length;
      say.textContent = !n ? `The text so far has ${t.count} pieces.` : `Round ${n}. It read ${t.count + n - 1} pieces and added one: "${t.pieces[n - 1].trim()}".` + (n === t.pieces.length ? " The reply is finished. That took " + n + " rounds." : ""); };
    const add = UI.btn("Add the next piece", () => { n++; draw(); }, "", "play"); draw();
    box.append(text, el("div", { class: "row2" }, add, UI.btn("Start over", () => { n = 0; draw(); }, "link", "undo")), say, el("small", {}, t.note));
  },
  // tap a word, see its closest and farthest neighbor on the map
  near(t, box) {
    const P = t.pts, out = el("div", {}), say = el("p", { class: "aft", role: "status" }), bs = P.map((p, i) => el("button", { class: "alt", type: "button", "aria-pressed": "false", onclick: () => draw(i) }, p[0]));
    const draw = i => { bs.forEach((b, k) => b.setAttribute("aria-pressed", String(k === i))); const o = P.filter((x, k) => k !== i).sort((a, b) => far(a, P[i]) - far(b, P[i])); out.replaceChildren(UI.svg(mapSvg(P, i))); say.textContent = `${P[i][0]}: closest is ${o[0][0]}, farthest is ${o[o.length - 1][0]}.`; };
    draw(0); box.append(el("div", { class: "row2 picks" }, bs), out, say, el("small", {}, t.note));
  },
  // choose one of a few settings, see what changes
  pick(t, box) {
    const out = el("div", {}), say = el("p", { class: "aft", role: "status" }), bs = t.picks.map((p, i) => el("button", { class: "alt", type: "button", "aria-pressed": "false", onclick: () => draw(i) }, p.label));
    const draw = i => { const p = t.picks[i]; bs.forEach((b, k) => b.setAttribute("aria-pressed", String(k === i))); out.replaceChildren(...[p.show ? p.show.map(x => el("p", { class: "slip" }, x)) : null, p.fig ? FIG[p.fig.kind](p.fig) : null].flat().filter(Boolean)); say.textContent = p.after; };
    draw(0); box.append(el("div", { class: "row2 picks" }, bs), out, say, ...(t.note ? [el("small", {}, t.note)] : []));
  },
  // tick parts of a work order, watch what is left to guess
  build(t, box) {
    const on = t.parts.map(() => false), out = el("p", { class: "slip" }), say = el("div", { class: "aft", role: "status" });
    const draw = () => { out.textContent = [t.start, ...t.parts.filter((p, i) => on[i]).map(p => p.text)].join(" "); const g = t.parts.filter((p, i) => !on[i]).map(p => p.guess); say.replaceChildren(g.length ? el("p", {}, `${t.left || "The model still has to guess"}: ${g.join("; ")}.`) : el("p", {}, t.full)); };
    box.append(el("div", { class: "ticks" }, t.parts.map((p, i) => { const c = el("input", { type: "checkbox" }); c.addEventListener("change", () => { on[i] = c.checked; draw(); }); return el("label", {}, c, el("span", {}, p.label)); })), out, say); draw();
  },
  // top-k and top-p: cut the menu, then share the wheel again
  trim(t, box) {
    const R = t.rows, out = el("div", {}), say = el("p", { class: "aft", role: "status" }), lab = el("output", {}); let mode = "k";
    const sl = el("input", { type: "range" }), name = el("span", {}), bs = ["k", "p"].map(k => el("button", { class: "alt", type: "button", onclick: () => set(k) }, "Top-" + k));
    const set = k => { mode = k; bs.forEach((b, i) => b.setAttribute("aria-pressed", String("kp"[i] === k))); [sl.min, sl.max, sl.step] = k === "k" ? ["1", String(R.length), "1"] : ["30", "100", "5"]; sl.value = k === "k" ? "3" : "90"; sl.setAttribute("aria-label", "Top-" + k); draw(); };
    const draw = () => { const v = +sl.value; let n = 0, sum = 0; if (mode === "k") { n = v; sum = R.slice(0, n).reduce((a, r) => a + r[1], 0); } else while (n < R.length && sum < v) sum += R[n++][1];
      const now = pct(R.map((r, i) => i < n ? r[1] / sum : 0)), of = R.slice(0, n).map(r => r[1]).join(" + "); name.textContent = "Top-" + mode + ": "; lab.textContent = mode === "k" ? String(v) : (v / 100).toFixed(2);
      out.replaceChildren(el("div", { class: "stab" }, el("div", { class: "shead" }, ["Word", "Before", "On the wheel now", ""].map(x => el("span", {}, x))), R.map((r, i) => el("div", { class: "sline" + (i < n ? "" : " cut") }, el("b", {}, r[0]), el("span", { class: "raw1" }, r[1] + "%"), el("span", { class: "sbar" }, el("i", { style: `width:${now[i]}%` })), el("span", { class: "spc" }, i < n ? now[i] + "%" : "out")))));
      say.textContent = mode === "k" ? `Keep the best ${n}. The other ${R.length - n} can never be picked.` : `${of}${n > 1 ? " = " + sum : ""}. That is the smallest group that reaches ${v} percent, so ${n === 1 ? "1 word stays" : n + " words stay"}.`; };
    sl.addEventListener("input", draw); box.append(el("div", { class: "row2 picks" }, bs), el("label", { class: "slide" }, el("span", {}, name, lab), sl), out, say); set("k");
  },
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
  did(); return el("div", { class: "turn" }, el("h3", {}, "Your turn ", mark), el("p", {}, u.q), UI.mixed(bs, u.q), fb);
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
    body.append(el("section", { class: "les part", id: sid(kind, m, c) }, el("p", { class: "nth" }, `Part ${k + 1} of ${L}`), el("h2", {}, c.heading, label(c.label)), c.idea.map((t, j) => el("p", { class: j ? "" : "idea" }, t)),
      el("dl", { class: "words" }, c.terms.map(([w, d]) => el("div", {}, el("dt", {}, w), el("dd", {}, d)))),
      (c.notes || []).map(([l, t]) => el("p", { class: "lnote" }, label(l), t)),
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
return { FIG, label, render, sides, card, meter, checklist, step: i => { if (on()) live.go(i); }, is: m => !!(m.lesson[0] && Array.isArray(m.lesson[0].idea)), id: sid };
})();
