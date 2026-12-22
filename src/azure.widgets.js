// ---------- Azure section: interactive toys (simulations, no real Azure account) ----------
// Each toy: AZW[type](data, box, seen, el). seen() marks the toy as used. All numbers that look like
// prices are made up for practice and say so on screen.
const AZW = (function () {
function chips(el, list, cur, onPick) {
  return el("div", { class: "row" }, list.map(x => el("span", { class: "chipb" + (x.id === cur ? " on" : ""), role: "button", tabindex: "0", onclick: () => onPick(x.id) }, x.name)));
}
const W = {};

// 1. Shared responsibility sorter: pick a service type, then decide who looks after each row.
W.sorter = function (d, box, seen, el) {
  let type = 0; const picks = {}, area = el("div", {}), msg = el("div", {});
  const who = ["You", "Shared", "Microsoft"];
  function draw() {
    area.replaceChildren(chips(el, d.types.map((t, k) => ({ id: k, name: t })), type, k => { type = k; for (const r in picks) delete picks[r]; msg.replaceChildren(); draw(); }),
      ...d.rows.map((r, k) => el("div", { class: "pkt" }, el("b", {}, r.r), el("div", { class: "row" }, who.map(w =>
        el("span", { class: "chipb" + (picks[k] === w ? " on" : ""), role: "button", tabindex: "0", onclick: () => { picks[k] = w; draw(); } }, w))))));
  }
  const check = el("button", { onclick: () => {
    let ok = 0; const wrong = [];
    d.rows.forEach((r, k) => { if (picks[k] === r.a[type]) ok++; else wrong.push(`${r.r}: ${r.a[type]}`); });
    seen();
    msg.replaceChildren(el("div", { class: "msg " + (ok === d.rows.length ? "ok" : "bad") }, `${ok} of ${d.rows.length} right for ${d.types[type]}.`),
      wrong.length ? el("div", { class: "why" }, "Correct answers you missed: " + wrong.join(" · ")) : el("div", { class: "why" }, d.tip));
  } }, "Check my sorting");
  box.append(el("p", {}, "1. Pick a service type. 2. For each job, tap who looks after it. 3. Check."), area, check, msg, el("small", {}, d.source));
  draw();
};

// 2. Region and availability zone picker: where are your copies, and what survives an outage?
W.zonepicker = function (d, box, seen, el) {
  let des = d.designs[0].id, out = d.outages[0].id; const area = el("div", {});
  function draw() {
    const D = d.designs.find(x => x.id === des), O = d.outages.find(x => x.id === out);
    const down = (reg, z) => O.region === reg && (O.zone == null || O.zone === z);
    const alive = D.copies.filter(([reg, z]) => !down(reg, z)).length;
    const region = (reg) => el("div", { class: "card", style: "margin:8px 0;padding:10px" }, el("b", {}, `Region ${reg}` + (reg === "B" ? " (a second region far away)" : "")),
      el("div", { class: "row" }, [1, 2, 3].map(z => {
        const n = D.copies.filter(c => c[0] === reg && c[1] === z).length;
        return el("div", { class: "zone" + (down(reg, z) ? " down" : "") }, el("div", {}, `Zone ${z}`), el("div", { style: "font-size:1.3rem" }, n ? `${n} VM${n > 1 ? "s" : ""}` : "empty"), down(reg, z) ? el("small", {}, "outage") : null);
      })));
    area.replaceChildren(el("p", {}, el("b", {}, "Your design")), chips(el, d.designs, des, k => { des = k; draw(); }), el("p", { class: "sub" }, D.desc),
      el("p", {}, el("b", {}, "What goes wrong?")), chips(el, d.outages, out, k => { out = k; seen(); draw(); }),
      region("A"), D.copies.some(c => c[0] === "B") ? region("B") : null,
      el("div", { class: "msg " + (alive ? "ok" : "bad") }, alive ? `Your app stays up: ${alive} of ${D.copies.length} copies still run.` : "Your app goes down: every copy was in the broken area."),
      el("div", { class: "why" }, D.note));
  }
  box.append(area, el("small", {}, d.source)); draw();
};

// 3. Choose the right club (compute service) for each shot (task).
W.clubpicker = function (d, box, seen, el) {
  let k = 0, score = 0; const area = el("div", {});
  function draw() {
    if (k >= d.shots.length) { area.replaceChildren(el("div", { class: "msg ok" }, `You picked the best club ${score} of ${d.shots.length} times.`), el("button", { class: "alt", onclick: () => { k = 0; score = 0; draw(); } }, "Play again")); return; }
    const s = d.shots[k], fb = el("div", {}); let done = false;
    area.replaceChildren(el("div", { class: "card" }, el("small", {}, `Shot ${k + 1} of ${d.shots.length}`), el("p", {}, s.task)),
      el("div", { class: "row" }, d.clubs.map(c => el("span", { class: "chipb", role: "button", tabindex: "0", onclick: (e) => {
        if (done) return; done = true; seen(); const ok = c.id === s.best; if (ok) score++;
        e.currentTarget.classList.add("on");
        fb.replaceChildren(el("div", { class: "msg " + (ok ? "ok" : "bad") }, (ok ? "Good club. " : `Better club: ${d.clubs.find(x => x.id === s.best).name}. `) + s.why), el("button", { onclick: () => { k++; draw(); } }, "Next shot"));
      } }, c.name))), fb);
  }
  box.append(el("div", { class: "why" }, d.clubs.map(c => c.name + ": " + c.tip).join(" · ")), area); draw();
};

// 4. Build-a-virtual-network: subnets + NSG rules, then send test packets.
W.vnetbuilder = function (d, box, seen, el) {
  const rules = { web: [], db: [] }; const area = el("div", {});
  const DEF = [{ p: 65000, name: "AllowVNetInBound", src: "VirtualNetwork", port: "any", act: "Allow" }, { p: 65001, name: "AllowAzureLoadBalancerInBound", src: "AzureLoadBalancer", port: "any", act: "Allow" }, { p: 65500, name: "DenyAllInbound", src: "Any", port: "any", act: "Deny" }];
  const inVnet = (src) => src !== "Internet";
  function srcMatch(rule, src) { return rule.src === "Any" || rule.src === src || (rule.src === "VirtualNetwork" && inVnet(src)); }
  function evalPkt(pk) {
    const list = [...rules[pk.to], ...DEF].sort((a, b) => a.p - b.p);
    for (const r of list) if (srcMatch(r, pk.from) && (r.port === "any" || +r.port === pk.port)) return r;
  }
  const f = { nsg: el("select", {}, el("option", { value: "web" }, "web-nsg (on web subnet)"), el("option", { value: "db" }, "db-nsg (on db subnet)")),
    p: el("input", { type: "number", min: "100", max: "4096", value: "100", "aria-label": "priority" }),
    src: el("select", {}, d.sources.map(s => el("option", { value: s }, s))),
    port: el("select", {}, d.ports.map(([n, lb]) => el("option", { value: String(n) }, `${n} (${lb})`))),
    act: el("select", {}, el("option", {}, "Allow"), el("option", {}, "Deny")) };
  const fmsg = el("div", {});
  function add() {
    const p = Math.round(+f.p.value), nsg = f.nsg.value;
    if (!(p >= 100 && p <= 4096)) { fmsg.replaceChildren(el("div", { class: "msg bad" }, "Priority must be a number from 100 to 4096.")); return; }
    if (rules[nsg].some(r => r.p === p)) { fmsg.replaceChildren(el("div", { class: "msg bad" }, "Two rules in one NSG can't share a priority. Pick another number.")); return; }
    rules[nsg].push({ p, name: `${f.act.value}-${f.src.value}-${f.port.value}`, src: f.src.value, port: f.port.value, act: f.act.value });
    fmsg.replaceChildren(); seen(); draw();
  }
  function ruleTable(nsg) {
    const list = [...rules[nsg], ...DEF].sort((a, b) => a.p - b.p);
    return el("div", { style: "overflow-x:auto" }, el("table", {}, el("thead", {}, el("tr", {}, ["Priority", "Source", "Port", "Action", ""].map(h => el("th", {}, h)))),
      el("tbody", {}, list.map(r => el("tr", {}, el("td", {}, String(r.p)), el("td", {}, r.src), el("td", {}, r.port), el("td", {}, r.act),
        el("td", {}, r.p < 65000 ? el("button", { class: "alt", style: "padding:4px 10px;min-height:36px;margin:0", onclick: () => { rules[nsg] = rules[nsg].filter(x => x !== r); draw(); } }, "Delete") : el("small", {}, "default")))))));
  }
  function draw() {
    let good = 0;
    const res = d.packets.map(pk => { const r = evalPkt(pk), ok = r.act === pk.want; if (ok) good++;
      return el("div", { class: "pkt " + (ok ? "ok" : "no") }, el("b", {}, `${pk.from} to ${pk.to} subnet, port ${pk.port}`), el("div", {}, `Goal: ${pk.want}. Now: ${r.act} by rule ${r.p} ${r.name}. ${ok ? "That matches." : "That does not match yet."}`)); });
    area.replaceChildren(
      el("div", { class: "card", style: "padding:10px" }, el("b", {}, `Virtual network ${d.vnet.name} · address space ${d.vnet.space}`),
        el("div", { class: "row" }, d.vnet.subnets.map(s => el("div", { class: "zone", style: "text-align:left" }, el("b", {}, s.name + " subnet"), el("div", {}, s.cidr), el("small", {}, s.what))))),
      el("h3", { style: "margin-top:14px" }, "Add an NSG rule (inbound)"),
      el("div", { class: "row" }, f.nsg, f.p, f.src, f.port, f.act), el("button", { onclick: add }, "Add rule"), fmsg,
      el("h3", {}, "web-nsg rules"), ruleTable("web"), el("h3", { style: "margin-top:12px" }, "db-nsg rules"), ruleTable("db"),
      el("h3", { style: "margin-top:12px" }, `Test packets: ${good} of ${d.packets.length} match the goal`), ...res,
      good === d.packets.length ? el("div", { class: "msg ok" }, d.win) : el("div", { class: "why" }, d.hint));
  }
  box.append(area, el("small", {}, d.source)); draw();
};

// 5. Storage redundancy: pick an option, break something, see if the data survives.
W.redundancy = function (d, box, seen, el) {
  let opt = d.options[0].id, ev = d.events[0].id; const area = el("div", {});
  function draw() {
    const O = d.options.find(x => x.id === opt), E = d.events.find(x => x.id === ev), r = O.result[ev];
    area.replaceChildren(chips(el, d.options, opt, k => { opt = k; draw(); }), el("p", { class: "sub" }, O.desc),
      el("p", {}, el("b", {}, "Something breaks:")), chips(el, d.events, ev, k => { ev = k; seen(); draw(); }),
      el("div", { class: "msg " + (r[0] ? "ok" : "bad") }, `${E.name}: ` + r[1]));
  }
  box.append(area, el("small", {}, d.source)); draw();
};

// 6. RBAC scope puzzle: who can do what, where?
W.rbacscope = function (d, box, seen, el) {
  let k = 0, score = 0; const area = el("div", {});
  const tree = el("div", { class: "card", style: "padding:10px" }, d.tree.map(([depth, name, kind]) => el("div", { style: `padding-left:${depth * 18}px` }, (depth ? "└ " : "") , el("b", {}, name), el("small", {}, " " + kind))),
    el("h3", { style: "margin-top:10px" }, "Role assignments"), el("ul", {}, d.assign.map(a => el("li", {}, `${a[0]}: ${a[1]} at ${a[2]}`))),
    el("small", {}, d.roles));
  function draw() {
    if (k >= d.qs.length) { area.replaceChildren(el("div", { class: "msg ok" }, `You answered ${score} of ${d.qs.length} correctly.`), el("button", { class: "alt", onclick: () => { k = 0; score = 0; draw(); } }, "Play again")); return; }
    const q = d.qs[k], fb = el("div", {}); let done = false;
    const ans = (v) => { if (done) return; done = true; seen(); const ok = v === q.yes; if (ok) score++;
      fb.replaceChildren(el("div", { class: "msg " + (ok ? "ok" : "bad") }, (ok ? "Correct. " : "Not quite. ") + q.why), el("button", { onclick: () => { k++; draw(); } }, "Next question")); };
    area.replaceChildren(el("div", { class: "card", style: "margin-top:12px" }, el("small", {}, `Question ${k + 1} of ${d.qs.length}`), el("p", {}, q.q),
      el("button", { onclick: () => ans(true) }, "Yes, allowed"), el("button", { class: "alt", onclick: () => ans(false) }, "No, not allowed"), fb));
  }
  box.append(tree, area); draw();
};

// 7. Cost estimator with made-up round prices, tags and a dev shut-down switch.
W.costest = function (d, box, seen, el) {
  const lines = d.lines.map(x => Object.assign({}, x)); let nightOff = false; const area = el("div", {});
  const cost = (x) => x.unit === "hour" ? x.qty * x.price * (x.tag === "dev" && nightOff ? 10 : 24) * 30 : x.qty * x.price;
  function draw() {
    const tot = lines.reduce((a, x) => a + cost(x), 0), byTag = {};
    lines.forEach(x => byTag[x.tag] = (byTag[x.tag] || 0) + cost(x));
    area.replaceChildren(el("div", { class: "msg info" }, "Practice prices only. These are made-up round numbers, not real Azure prices. The real tool is the Azure pricing calculator."),
      ...lines.map((x, k) => { const inp = el("input", { type: "range", min: "0", max: String(x.max), step: "1", value: String(x.qty), "aria-label": x.name });
        inp.addEventListener("input", () => { x.qty = +inp.value; seen(); draw(); });
        return el("div", { class: "pkt" }, el("b", {}, `${x.name}: ${x.qty} ${x.unitLabel}`), el("small", {}, ` · tag env=${x.tag} · $${x.price} per ${x.unit === "hour" ? "hour each" : x.unitLabel.replace(/s$/, "")}`), inp, el("div", {}, `≈ $${cost(x).toFixed(0)} a month`)); }),
      el("label", { class: "chk" }, (() => { const c = el("input", { type: "checkbox" }); c.checked = nightOff; c.addEventListener("change", () => { nightOff = c.checked; seen(); draw(); }); return c; })(), el("span", {}, "Turn dev VMs off at night (run 10 hours a day instead of 24)")),
      el("h3", {}, `Practice monthly total ≈ $${tot.toFixed(0)}`),
      el("p", {}, "Cost by tag: " + Object.keys(byTag).map(t => `env=${t}: $${byTag[t].toFixed(0)}`).join(" · ")),
      el("div", { class: "why" }, d.tip));
  }
  box.append(area); draw();
};

// 8. AWS → Azure name match (verified mappings from Microsoft's comparison pages).
W.namematch = function (d, box, seen, el) {
  let k = 0, score = 0; const area = el("div", {}); const order = d.pairs.map((_, i) => i).sort(() => Math.random() - 0.5);
  function draw() {
    if (k >= order.length) { area.replaceChildren(el("div", { class: "msg ok" }, `You matched ${score} of ${order.length}.`), el("button", { class: "alt", onclick: () => { k = 0; score = 0; draw(); } }, "Play again")); return; }
    const p = d.pairs[order[k]], fb = el("div", {}); let done = false;
    const opts = [p.az, ...p.wrong].sort(() => Math.random() - 0.5);
    area.replaceChildren(el("div", { class: "card" }, el("small", {}, `Card ${k + 1} of ${order.length}`), el("h3", {}, "AWS: " + p.aws), el("p", {}, "Which Azure service is the closest match?")),
      ...opts.map(o => el("div", { class: "opt", role: "button", tabindex: "0", onclick: (e) => {
        if (done) return; done = true; seen(); const ok = o === p.az; if (ok) score++;
        e.currentTarget.classList.add(ok ? "right" : "wrong");
        fb.replaceChildren(el("div", { class: "why" }, (ok ? "Correct. " : `Closest match: ${p.az}. `) + p.note), el("button", { onclick: () => { k++; draw(); } }, "Next card"));
      } }, o)), fb);
  }
  box.append(area, el("small", {}, d.source)); draw();
};
return W;
})();
