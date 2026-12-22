// ---------- Supabase sync (Davon 2026-12-19) ----------
// One online save for every device (phone, library PC, Mac). Plain fetch, no library.
// Sign-in: email magic link -> tokens come back in the URL hash -> kept in localStorage.
// Table public.progress (user_id = auth.uid(), state jsonb), row-level security: only the signed-in user.
// The key below is the PUBLIC (publishable/anon) key: it is meant to be inside the page.
const SB = (function () {
  const URL_ = "https://txexvcmekqvxafjwgmps.supabase.co";
  const KEY = "/*SB_PUBLIC_KEY*/";
  const SITE = "https://kreity9.github.io/study-hub/";
  const SKEY = "studyhub.sb";
  let sess = null, timer = null, status = "", onChange = null;
  try { sess = JSON.parse(localStorage.getItem(SKEY) || "null"); } catch (e) {}
  const on = () => KEY.startsWith("sb_") || KEY.startsWith("eyJ");
  const keep = () => { try { localStorage.setItem(SKEY, JSON.stringify(sess)); } catch (e) {} };
  const set = s => { status = s; if (onChange) onChange(); };
  const hdr = tok => ({ apikey: KEY, Authorization: "Bearer " + (tok || KEY), "Content-Type": "application/json" });
  function jwtSub(t) { try { return JSON.parse(atob(t.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))).sub; } catch (e) { return null; } }
  function jwtEmail(t) { try { return JSON.parse(atob(t.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))).email; } catch (e) { return ""; } }
  // 1) after the magic link: #access_token=...&refresh_token=...&expires_in=...
  function takeHash() {
    const h = location.hash.replace(/^#/, "");
    if (!/access_token=/.test(h)) return false;
    const p = new URLSearchParams(h);
    sess = { at: p.get("access_token"), rt: p.get("refresh_token"), exp: Date.now() + (+p.get("expires_in") || 3600) * 1000 };
    keep(); history.replaceState(null, "", location.pathname + location.search); return true;
  }
  async function fresh() {
    if (!sess) return null;
    if (Date.now() < sess.exp - 60000) return sess.at;
    const r = await fetch(URL_ + "/auth/v1/token?grant_type=refresh_token", { method: "POST", headers: hdr(), body: JSON.stringify({ refresh_token: sess.rt }) });
    if (!r.ok) { sess = null; keep(); set("Signed out (link expired). Sign in again."); return null; }
    const j = await r.json(); sess = { at: j.access_token, rt: j.refresh_token, exp: Date.now() + (j.expires_in || 3600) * 1000 }; keep(); return sess.at;
  }
  async function sendLink(email) {
    const r = await fetch(URL_ + "/auth/v1/otp?redirect_to=" + encodeURIComponent(SITE), { method: "POST", headers: hdr(), body: JSON.stringify({ email, create_user: true }) });
    return r.ok ? "" : ((await r.json().catch(() => ({}))).msg || "Couldn't send the link (" + r.status + ").");
  }
  async function pull() {
    const t = await fresh(); if (!t) return null;
    const r = await fetch(URL_ + "/rest/v1/progress?select=state", { headers: hdr(t) });
    if (!r.ok) throw new Error("read " + r.status);
    const rows = await r.json(); return rows.length ? rows[0].state : null;
  }
  async function push(state) {
    const t = await fresh(); if (!t) return;
    const r = await fetch(URL_ + "/rest/v1/progress?on_conflict=user_id", { method: "POST",
      headers: Object.assign(hdr(t), { Prefer: "resolution=merge-duplicates,return=minimal" }),
      body: JSON.stringify({ user_id: jwtSub(t), state, updated_at: new Date().toISOString() }) });
    set(r.ok ? "Saved to your account ✓ " + new Date().toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }) : "Save failed (" + r.status + "). Will retry.");
  }
  return {
    on, takeHash, sendLink, pull,
    signedIn: () => !!sess, email: () => (sess ? jwtEmail(sess.at) : ""),
    status: () => status, onChange(fn) { onChange = fn; },
    queue(state) { if (!sess || !on()) return; clearTimeout(timer); timer = setTimeout(() => push(state).catch(() => set("Offline. Will save next time.")), 1500); },
    signOut() { sess = null; keep(); set(""); }
  };
})();
