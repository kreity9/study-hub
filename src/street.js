// ---------- the corner of Main and Oak in 3D ----------
// Used by the Permit stories. x = east, z = south, 1 unit = 1 meter. Loaded only when a story with view:"street" is open on a big screen.
// state = {at:"S|E|N|W" side you drive in from, lane:"left", back: meters before the line, light:"red|flasharrow|dark|green", dim, cars:[[kind, side, meters before the line, lane]], people:[[kind, x, z, facing]], yaw, fov}
Scenario.views.street = { file: "three/three.js", make(mount, THREE, drop) {
const HALF = 5.4, LANE = 3.6, WALK = 7.9, LINE = 10.6, V3 = THREE.Vector3;
const DIR = { S: [0, -1], N: [0, 1], E: [-1, 0], W: [1, 0] }, FACE = { N: [0, -1], S: [0, 1], W: [-1, 0], E: [1, 0] };
const turnTo = ([x, z]) => Math.atan2(-x, -z);   // models face north
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, mix = (a, b) => a + (b - a) * rnd();
const scene = new THREE.Scene(), ren = new THREE.WebGLRenderer({ antialias: true, powerPreference: "low-power" });
ren.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); ren.shadowMap.enabled = true; ren.shadowMap.autoUpdate = false; ren.shadowMap.type = THREE.PCFShadowMap; ren.toneMapping = THREE.ACESFilmicToneMapping;
const cv = ren.domElement; cv.tabIndex = 0; cv.setAttribute("role", "img"); mount.append(cv);

// ----- surfaces -----
function paint(w, h, f, rx, ry) { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rx) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1 / rx, 1 / ry); } return t; }
const speck = (g, w, h, n, cols, a, b) => { for (let i = 0; i < n; i++) { g.fillStyle = cols[i % cols.length]; const s = mix(a, b); g.fillRect(rnd() * w, rnd() * h, s, s); } };
const asphalt = paint(512, 512, (g, w, h) => { g.fillStyle = "#6d7176"; g.fillRect(0, 0, w, h); speck(g, w, h, 9000, ["#5f6368", "#7a7e83", "#676b70", "#85898d"], 1, 3); g.strokeStyle = "rgba(60,63,68,.5)"; g.lineWidth = 1.6; for (let k = 0; k < 5; k++) { g.beginPath(); let x = rnd() * w, y = rnd() * h; g.moveTo(x, y); for (let i = 0; i < 9; i++) g.lineTo(x += mix(-26, 30), y += mix(-20, 34)); g.stroke(); } }, 8, 8);
const brick = paint(256, 256, (g, w, h) => { g.fillStyle = "#cfc6bb"; g.fillRect(0, 0, w, h); for (let r = 0; r < 16; r++) for (let c = -1; c < 8; c++) { const v = Math.floor(mix(205, 255)); g.fillStyle = `rgb(${v},${v - 6},${v - 10})`; g.fillRect(c * 32 + (r % 2) * 16 + 1, r * 16 + 1, 30, 14); } }, 1.6, 1.2);
const boards = paint(64, 128, (g, w, h) => { g.fillStyle = "#fff"; g.fillRect(0, 0, w, h); for (let r = 0; r < 8; r++) { g.fillStyle = "#b9bec2"; g.fillRect(0, r * 16 + 13, w, 3); g.fillStyle = "#e9ecee"; g.fillRect(0, r * 16 + 9, w, 4); } }, 2, 1.6);
const slab = paint(256, 256, (g, w, h) => { g.fillStyle = "#c9cbca"; g.fillRect(0, 0, w, h); speck(g, w, h, 2600, ["#bfc1c0", "#d4d6d5", "#b6b9b8"], 1, 3); g.fillStyle = "#9da19f"; g.fillRect(0, 0, w, 4); g.fillRect(0, 0, 4, h); }, 1.7, 1.7);
const std = (o) => new THREE.MeshStandardMaterial(Object.assign({ roughness: .85, metalness: 0 }, o));
const M = { matte: std({ vertexColors: true }), brick: std({ vertexColors: true, map: brick }), boards: std({ vertexColors: true, map: boards }), slab: std({ vertexColors: true, map: slab }), road: std({ map: asphalt, roughness: .8 }), snow: std({ color: 0xf2f7fc, roughness: .95 }),
  glass: std({ color: 0x31485a, roughness: .12, metalness: .55 }), warm: std({ color: 0xffd9a0, emissive: 0xffb45e, emissiveIntensity: .75, roughness: .4 }), metal: std({ color: 0x5b6268, roughness: .45, metalness: .7 }) };

// ----- everything that never moves is glued into one mesh per surface -----
const pile = {}, T = new THREE.Matrix4(), W = new THREE.Matrix4(), E = new THREE.Euler(), Q = new THREE.Quaternion(), C = new THREE.Color(), P = new V3(), one = new V3(1, 1, 1);
let base = new THREE.Matrix4();   // where the thing being built stands
const place = (x, z, rot, y) => { base = new THREE.Matrix4().compose(new V3(x, y || 0, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, rot || 0, 0)), one); };
function put(mat, geo, x, y, z, rx, ry, rz, col, sc) {
  const g = geo.index ? geo.toNonIndexed() : geo, b = pile[mat] || (pile[mat] = { p: [], n: [], u: [], c: [] });
  T.compose(new V3(x, y, z), Q.setFromEuler(E.set(rx || 0, ry || 0, rz || 0)), sc ? new V3(...sc) : one); W.multiplyMatrices(base, T); g.applyMatrix4(W);
  b.p.push(...g.attributes.position.array); b.n.push(...g.attributes.normal.array); b.u.push(...g.attributes.uv.array); C.set(col == null ? 0xffffff : col); for (let i = 0; i < g.attributes.position.count; i++) b.c.push(C.r, C.g, C.b);
}
function box(mat, x, y, z, w, h, d, col, rx, ry, rz) {   // the picture on it is measured in meters
  const g = new THREE.BoxGeometry(w, h, d).toNonIndexed(), u = g.attributes.uv, n = g.attributes.normal; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * (Math.abs(n.getX(i)) > .5 ? d : w), u.getY(i) * (Math.abs(n.getY(i)) > .5 ? d : h));
  put(mat, g, x, y, z, rx, ry, rz, col);
}
const cyl = (mat, x, y, z, r1, r2, h, col, rx, rz, seg) => put(mat, new THREE.CylinderGeometry(r1, r2, h, seg || 14), x, y, z, rx, 0, rz, col);
const statics = new THREE.Group(); scene.add(statics);
function sign(text, w, h, bg, fg, x, y, z, rot, font) { const t = paint(Math.round(w * 160), Math.round(h * 160), (g, a, b) => { g.fillStyle = bg; g.fillRect(0, 0, a, b); g.fillStyle = fg; let s = b * .62; g.font = `700 ${s}px ${font || "Georgia,serif"}`; const m = g.measureText(text).width; if (m > a * .88) { s *= a * .88 / m; g.font = `700 ${s}px ${font || "Georgia,serif"}`; } g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, a / 2, b * .54); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), std({ map: t, roughness: .6 })); m.applyMatrix4(base.clone().multiply(T.compose(new V3(x, y, z), Q.setFromEuler(E.set(0, rot || 0, 0)), one))); statics.add(m); }

// ----- roads, paint, sidewalks -----
place(0, 0);
const ground = (w, d, x, z, y, mat) => { const g = new THREE.PlaneGeometry(w, d), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * w, u.getY(i) * d); const m = new THREE.Mesh(g, mat); m.rotation.x = -Math.PI / 2; m.position.set(x, y, z); m.receiveShadow = true; statics.add(m); };
ground(HALF * 2, 240, 0, 0, 0, M.road); ground(240, HALF * 2, 0, 0, .002, M.road); ground(420, 420, 0, 0, -.05, M.snow);
[[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(([a, b]) => ground(4, 4, a * (HALF + 1.4), b * (HALF + 1.4), .001, M.road));
const WHITE = 0xf4f5f3, YEL = 0xf0b22a, line = (x, z, w, d, col) => box("matte", x, .012, z, w, .012, d, col);
for (const k of "SENW") {   // turned so that every side is built like the south side
  const [hx, hz] = DIR[k]; place(0, 0, turnTo([hx, hz]));
  line(-1.93, 61.5, .11, 101, YEL); line(-1.67, 61.5, .11, 101, YEL); line(1.8, 26, .12, 30, WHITE);
  for (let z = 44; z < 110; z += 6) line(1.8, z, .11, 2.2, WHITE);
  line(1.75, LINE, 6.9, .45, WHITE);
  for (let x = -4.8; x <= 4.81; x += 1.2) line(x, WALK, .55, 2.9, WHITE);
  line(-5.2, 62, .1, 100, WHITE); line(5.2, 62, .1, 100, WHITE);
  // arrow in the left-turn lane
  const ar = new THREE.Shape(); [[.12, 0], [.12, 1.5], [-.45, 1.5], [-.45, 1.95], [-1.05, 1.3], [-.45, .65], [-.45, 1.1], [-.12, 1.1], [-.12, 0]].forEach((p, i) => i ? ar.lineTo(...p) : ar.moveTo(...p));
  put("matte", new THREE.ShapeGeometry(ar), .25, .02, 17.5, -Math.PI / 2, 0, 0, WHITE);
}
function corner(off, r, h, y, mat) {   // one block with a rounded street corner
  const s = new THREE.Shape(), a = HALF + off, f = 118; s.moveTo(a + r, a); s.lineTo(f, a); s.lineTo(f, f); s.lineTo(a, f); s.lineTo(a, a + r); s.absarc(a + r, a + r, r, Math.PI, Math.PI * 1.5, false);
  for (let q = 0; q < 4; q++) { const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: 10 }); g.rotateX(Math.PI / 2); g.translate(0, y + h, 0); g.rotateY(q * Math.PI / 2); const m = new THREE.Mesh(g, mat); m.receiveShadow = true; statics.add(m); }
}
corner(0, 2.4, .15, 0, std({ map: slab })); corner(-.02, 2.42, .13, 0, std({ color: 0xb4b8b8 })); corner(3.6, 1.2, .3, 0, M.snow);
for (const k of "SENW") { place(0, 0, turnTo(DIR[k])); for (const s of [-1, 1]) { box("matte", s * (HALF + .45), .153, WALK, .8, .02, 1.6, 0xe0b437); 
  for (let z = 12.6; z < 100; z += mix(1, 1.7)) { const r = mix(.5, .95), g = new THREE.SphereGeometry(1, 9, 6); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const q = 1 + Math.sin(p.getX(i) * 7 + z) * .09 + Math.cos(p.getZ(i) * 8 + z) * .09; p.setXYZ(i, p.getX(i) * q, p.getY(i) * q, p.getZ(i) * q); } g.computeVertexNormals(); put("matte", g, s * (HALF + .5 + mix(-.1, .2)), .1, z, 0, mix(0, 3), 0, 0xeef4fa, [r * .75, r * mix(.45, .75), r * 1.35]); } } }

// ----- buildings: the front looks to local +z -----
function win(x, y, z, w, h, side, warm, trim) { const q = side ? Math.PI / 2 * side : 0, c = Math.cos(q), s = Math.sin(q), at = (mat, a, b, o, w1, h1, d1, col) => box(mat, x + a * c + o * s, y + b, z - a * s + o * c, w1, h1, d1, col, 0, q);
  at(warm ? "warm" : "glass", 0, 0, .02, w, h, .06); for (const k of [-1, 1]) { at("matte", k * w / 2, 0, .07, .1, h + .1, .12, trim); at("matte", 0, k * h / 2, .07, w + .1, .1, .12, trim); } at("matte", 0, 0, .06, w, .055, .08, trim); at("matte", 0, 0, .06, .055, h, .08, trim);
  at("matte", 0, -h / 2 - .12, .13, w + .3, .1, .26, 0xd8d5cd); at("matte", 0, -h / 2 - .045, .14, w + .22, .06, .22, 0xf4f9ff); at("matte", 0, h / 2 + .17, .06, w + .24, .2, .1, 0xd8d5cd); }
function shop(x, z, rot, w, d, floors, wall, col, name, awn, warm) {
  place(x, z, rot, .28); const H = 4 + floors * 3.3, trim = 0xf0ece2;
  box(wall, 0, H / 2, -d / 2, w, H, d, col); box("matte", 0, .25, -d / 2, w + .1, .5, d + .1, 0x8b8a86);
  const n = Math.max(2, Math.round((w - 1) / 2.6)), dw = 1.25, side = (w - .8 - dw) / 2;   // glass, door, glass
  for (const s of [-1, 1]) { const cx = s * (dw / 2 + .1 + side / 2); box(warm ? "warm" : "glass", cx, 1.75, .03, side - .2, 2.1, .06); for (let i = 0; i <= 2; i++) box("matte", cx - side / 2 + .1 + i * (side - .2) / 2, 1.75, .08, .09, 2.2, .14, trim); box("matte", cx, .66, .09, side, .14, .18, trim); box("matte", cx, 2.84, .08, side, .12, .14, trim); box("matte", cx, .72, .2, side - .1, .07, .2, 0xf4f9ff);
    for (let i = 0; i < 5; i++) box("matte", cx - side / 2 + .5 + i * (side - 1) / 4, .95 + rnd() * .1, .075, .3, .3 + rnd() * .5, .03, [0x9b3d2e, 0x3f6d8c, 0xd0a13a, 0x5a7a4b, 0x7b4a6b][i]); }
  box("matte", 0, 1.35, .06, dw, 2.55, .12, awn); box("glass", 0, 1.65, .13, dw - .45, 1.5, .03); box("metal", dw / 2 - .16, 1.3, .17, .05, .4, .06); box("matte", 0, .1, .55, dw + .5, .2, 1, 0x9a9a96);
  box("matte", 0, 3.72, .1, w - .3, .8, .22, 0x2d3b35); sign(name, w - .9, .62, "#2d3b35", "#f3e6c4", 0, 3.72, .222);
  const m = Math.round((w - .8) / .5); for (let i = 0; i < m; i++) box("matte", -(w - .8) / 2 + (i + .5) * (w - .8) / m, 2.98, .72, (w - .8) / m, .05, 1.5, i % 2 ? 0xf5efe1 : awn, .36);
  box("matte", 0, 3.29, .3, w - .9, .07, .5, 0xf4f9ff, .36);
  for (let f = 0; f < floors; f++) { const y = 5.75 + f * 3.3; for (let i = 0; i < n; i++) win(-w / 2 + (i + .5) * w / n, y, 0, 1.15, 1.75, 0, warm && (i + f) % 3 === 0, trim); const k = Math.max(2, Math.round(d / 3.2)); for (const s of [-1, 1]) for (let i = 0; i < k; i++) win(s * w / 2, y, -(i + .5) * d / k, 1.1, 1.7, s, warm && (i + f) % 3 === 1, trim); }
  for (const s of [-1, 1]) for (let i = 0; i < 2; i++) win(s * w / 2, 1.95, -d * (.28 + i * .44), 1.8, 1.8, s, warm && !i, trim);
  box("matte", 0, H - .12, -d / 2, w + .5, .24, d + .5, trim); box("matte", 0, H - .45, .1, w + .1, .1, .22, trim); for (let i = 0; i < w / .6; i++) box("matte", -w / 2 + .3 + i * .6, H - .32, .16, .2, .2, .2, trim);
  box(wall, 0, H + .3, -.12, w, .6, .24, col); box("matte", 0, H + .12, -d / 2, w - .1, .3, d - .2, 0xf4f9ff); box("matte", 0, H + .64, -.12, w + .1, .1, .36, 0xf4f9ff);
  box("brick", w * .28, H + .8, -d * .6, .9, 1.5, .9, 0x9c5a45); box("matte", w * .28, H + 1.6, -d * .6, 1.05, .14, 1.05, 0xf4f9ff); box("metal", -w * .25, H + .6, -d * .55, 1.5, .8, 1.1);
}
function house(x, z, rot, w, d, col, door) {
  place(x, z, rot, .28); box("boards", 0, 1.7, -d / 2, w, 3.4, d, col); box("matte", 0, .2, -d / 2, w + .1, .4, d + .1, 0x8f8b85);
  const g = new THREE.Shape(); g.moveTo(-w / 2, 0); g.lineTo(w / 2, 0); g.lineTo(0, w * .36); const e = () => new THREE.ExtrudeGeometry(g, { depth: d, bevelEnabled: false }); put("boards", e(), 0, 3.4, -d, 0, 0, 0, col);
  const L = Math.hypot(w / 2, w * .36) + .55, a = Math.atan2(w * .36, w / 2); for (const s of [-1, 1]) { box("matte", s * (w / 4 + .1), 3.4 + w * .18 + .02, -d / 2, L, .16, d + .9, 0x55504c, 0, 0, -s * a); box("matte", s * (w / 4 + .08), 3.4 + w * .18 + .2, -d / 2, L, .24, d + .8, 0xf4f9ff, 0, 0, -s * a); }
  win(-w * .3, 1.9, 0, 1.3, 1.5, 0, 0, 0xffffff); win(w * .3, 1.9, 0, 1.3, 1.5, 0, 0, 0xffffff); win(0, 4.4, 0, 1, 1.1, 0, 0, 0xffffff); for (const s of [-1, 1]) for (const k of [.3, .7]) win(s * w / 2, 1.9, -d * k, 1.2, 1.5, s, 0, 0xffffff);
  box("matte", 0, 1.4, .05, 1.05, 2.2, .1, door); box("matte", 0, .15, .9, 3, .3, 1.8, 0xa39a8e); for (const s of [-1, 1]) box("matte", s * 1.35, 1.5, 1.65, .14, 2.6, .14, 0xffffff); box("matte", 0, 2.85, .9, 3.3, .14, 2, 0x55504c); box("matte", 0, 2.99, .9, 3.2, .16, 1.9, 0xf4f9ff);
  box("brick", w * .24, 3.4 + w * .36, -d * .6, .8, 2, .8, 0x9c5a45); box("matte", w * .24, 4.45 + w * .36, -d * .6, .95, .12, .95, 0xf4f9ff); box("slab", 0, .02, 3, 1.2, .06, 3.4);
}
const PI = Math.PI, F = HALF + 5.2;
shop(16.4, -F, 0, 11, 11, 1, "brick", 0xb0563f, "OAK STREET BAKERY", 0x8c2f28, 1); shop(28.6, -F, 0, 11, 11, 1, "boards", 0x9fb7c4, "EYE DOCTOR", 0x2f5d7c, 1); shop(41, -F, 0, 11, 11, 2, "brick", 0xc79a6b, "BOOKS", 0x3f6b4a, 0);
shop(16.4, F, PI, 11, 11, 1, "brick", 0xc48d5d, "HARDWARE", 0x355f4a, 1); shop(28.6, F, PI, 11, 11, 1, "brick", 0x9c4a3c, "PHARMACY", 0x2d6a4f, 1); shop(41, F, PI, 11, 11, 1, "boards", 0xd9cba9, "FLOWERS", 0x8b3d58, 1);
shop(F, -28.5, -PI / 2, 11, 11, 1, "brick", 0xd0b58a, "GLASSES", 0x274b66, 1); shop(F, -41, -PI / 2, 11, 11, 2, "brick", 0x9a5140, "TEA ROOM", 0x7c3b2e, 1); shop(F, 28.6, -PI / 2, 11, 11, 1, "boards", 0x8fa88f, "BARBER", 0x9b2f2f, 1);
shop(-16.4, -F, 0, 11, 11, 1, "brick", 0x8f4a3a, "CORNER CAFE", 0x35563f, 1); shop(-F, -28.5, PI / 2, 11, 11, 1, "boards", 0xe0d7c4, "TOYS", 0x2f5d7c, 1); shop(-F, -41, PI / 2, 11, 11, 1, "brick", 0xb87a55, "SHOE REPAIR", 0x6b3d2a, 0);
house(-31, -13.5, 0, 8.5, 8, 0xc9d6dc, 0x9b2f2f); house(-45, -13.5, 0, 9, 8, 0xe2cfa6, 0x2f5d7c); house(-42, 13.5, PI, 9, 8, 0xb9c7b0, 0x7c3b2e); house(-57, 13.5, PI, 8.5, 8, 0xd8b7a4, 0x355f4a);
house(-13.5, 41, PI / 2, 8.5, 8, 0xd9dfe2, 0x355f4a); house(13.5, 43, -PI / 2, 9, 8, 0xe6d3b0, 0x8c2f28); house(13.5, 57, -PI / 2, 8.5, 8, 0xafc0cc, 0x7c3b2e); house(58, -13.5, 0, 8.5, 8, 0xd2dbc9, 0x9b2f2f); house(58, 13.5, PI, 8.5, 8, 0xe0d0c0, 0x2f5d7c); house(-13.5, -57, PI / 2, 8.5, 8, 0xcdd9e0, 0x8c2f28); house(13.5, -58, -PI / 2, 8.5, 8, 0xe2cfa6, 0x355f4a);

// ----- the small park on the southwest corner, lamps, mailbox, hydrant -----
function bench(x, z, r) { place(x, z, r, .3); for (let i = 0; i < 4; i++) box("matte", 0, .46, -.18 + i * .13, 1.7, .05, .1, 0x8a5a35); for (let i = 0; i < 3; i++) box("matte", 0, .62 + i * .14, -.27 - i * .03, 1.7, .1, .05, 0x8a5a35); for (const s of [-.7, .7]) { box("metal", s, .23, 0, .07, .46, .45); box("metal", s, .7, -.3, .07, .5, .06); } box("matte", 0, .51, 0, 1.6, .06, .42, 0xf4f9ff); }
bench(-12.2, 11.2, PI); bench(-11, 14, PI / 2); place(-15, 15, 0, .3);
cyl("matte", 0, .35, 0, 1.9, 2.1, .7, 0xa7aaa8, 0, 0, 20); cyl("matte", 0, .74, 0, 1.75, 1.75, .12, 0xf4f9ff, 0, 0, 20); cyl("matte", 0, 1.3, 0, .28, .4, 1.3, 0xa7aaa8); cyl("matte", 0, 2, 0, .95, .25, .3, 0xa7aaa8, 0, 0, 18); cyl("matte", 0, 2.2, 0, .85, .92, .14, 0xf4f9ff, 0, 0, 18);
const bulbs = [];
function lamp(x, z, rot) { place(x, z, rot, .15); cyl("metal", 0, .3, 0, .13, .2, .6); cyl("metal", 0, 3, 0, .06, .09, 5.4); box("metal", 0, 5.6, .7, .07, .07, 1.5); box("metal", 0, 5.55, 1.45, .26, .12, .6); box("matte", 0, 5.64, 1.4, .24, .06, .62, 0xf4f9ff); }
for (const d of [22, 46, 70]) { lamp(6.1, d, -PI / 2); lamp(-6.1, d + 8, PI / 2); lamp(6.1, -d - 6, -PI / 2); lamp(-6.1, -d, PI / 2); lamp(d + 6, 6.1, PI); lamp(d, -6.1, 0); lamp(-d - 4, 6.1, PI); lamp(-d, -6.1, 0); }
place(8.4, 12.6, -PI / 2, .15); box("matte", 0, .65, 0, .55, .8, .5, 0x2c4f86); cyl("matte", 0, 1.05, 0, .25, .25, .55, 0x2c4f86, 0, PI / 2); for (const s of [-.2, .2]) for (const k of [-.18, .18]) box("matte", s, .13, k, .06, .26, .06, 0x24406c); box("matte", 0, 1.32, 0, .5, .07, .4, 0xf4f9ff); box("matte", 0, .95, .26, .36, .05, .03, 0x182c4b);
place(-6.7, 17.4, 0, .15); cyl("matte", 0, .32, 0, .14, .17, .64, 0xb8322a); cyl("matte", 0, .7, 0, .08, .16, .16, 0xb8322a); cyl("matte", 0, .42, 0, .07, .07, .5, 0xb8322a, 0, PI / 2); cyl("matte", 0, .05, 0, .22, .22, .1, 0x8f8b85);
for (const [x, z] of [[-9.2, -12.2], [9.2, 17.5], [22.4, -9], [-8.3, 24]]) { place(x, z, 0, .15); cyl("matte", 0, .45, 0, .3, .26, .9, 0x3b4a42); cyl("matte", 0, .94, 0, .33, .33, .1, 0x28332d); cyl("matte", 0, 1.02, 0, .29, .31, .07, 0xf4f9ff); }

// ----- traffic lights: one arm on the far side of every approach -----
const lamps = [], off = { r: 0x3a1210, y: 0x3a2e0c, g: 0x0d3020 }, lit = { r: 0xff2a1c, y: 0xffb300, g: 0x1fe08a };
const arrowTex = paint(64, 64, (g) => { g.fillStyle = "#000"; g.fillRect(0, 0, 64, 64); g.fillStyle = "#fff"; g.beginPath(); [[6, 32], [30, 10], [30, 24], [58, 24], [58, 40], [30, 40], [30, 54]].forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.fill(); });
const walkTex = paint(64, 64, (g) => { g.fillStyle = "#000"; g.fillRect(0, 0, 64, 64); g.strokeStyle = "#fff"; g.fillStyle = "#fff"; g.lineWidth = 7; g.lineCap = "round"; g.beginPath(); g.arc(35, 11, 6, 0, 7); g.fill(); g.beginPath(); g.moveTo(33, 22); g.lineTo(31, 38); g.lineTo(43, 56); g.moveTo(31, 38); g.lineTo(20, 56); g.moveTo(33, 24); g.lineTo(46, 33); g.moveTo(33, 24); g.lineTo(20, 34); g.stroke(); });
const handTex = paint(64, 64, (g) => { g.fillStyle = "#000"; g.fillRect(0, 0, 64, 64); g.strokeStyle = "#fff"; g.fillStyle = "#fff"; g.lineWidth = 6.5; g.lineCap = "round"; g.fillRect(20, 32, 25, 24); g.beginPath(); [[23, 12], [31, 8], [39, 11], [46, 18]].forEach(([x, y], i) => { g.moveTo(22 + i * 6.7, 36); g.lineTo(x, y); }); g.moveTo(22, 50); g.lineTo(11, 36); g.stroke(); });
function bulb(side, what, col, x, y, z, r, tex) { const m = new THREE.MeshBasicMaterial({ color: 0x111111, toneMapped: false }); if (tex) { m.map = tex; } const o = new THREE.Mesh(tex === walkTex || tex === handTex ? new THREE.PlaneGeometry(.34, .34) : new THREE.CircleGeometry(r, 22), m); o.applyMatrix4(base.clone().multiply(T.compose(new V3(x, y, z), Q.setFromEuler(E.set(0, 0, 0)), one))); statics.add(o); lamps.push({ side, what, col, m }); }
for (const k of "SENW") {
  place(0, 0, turnTo(DIR[k]));   // this side drives toward local -z, its lights hang past the crossing and look back at it
  const Z = -11.2, X = 7.6; cyl("metal", X, .35, Z, .24, .3, .7); cyl("metal", X, 3.3, Z, .11, .16, 6.6); cyl("metal", X / 2 - .6, 6.35, Z, .1, .06, X + 1.4, null, 0, PI / 2); box("matte", X / 2 - .6, 6.46, Z, X + 1, .05, .12, 0xf4f9ff);
  for (const [x, arrow] of [[LANE, 0], [0, 1]]) { box("matte", x, 5.75, Z + .16, .68, 1.62, .06, 0x17191b); box("matte", x, 5.75, Z + .3, .42, 1.34, .26, 0x23272a); box("matte", x, 6.6, Z + .24, .66, .06, .3, 0xf4f9ff);
    ["r", "y", "g"].forEach((c, i) => { const y = 6.18 - i * .43; bulb(k, arrow ? "arrow" : "main", c, x, y, Z + .44, .165, arrow ? arrowTex : null); put("matte", new THREE.CylinderGeometry(.2, .2, .26, 16, 1, true, -PI / 2, PI), x, y, Z + .54, PI / 2, 0, 0, 0x1b1e20); }); }
  box("matte", 1.8, 6.02, Z + .1, .03, .3, .03, 0x55595c);
  sign(DIR[k][0] ? "MAIN ST" : "OAK ST", 1.9, .42, "#1d6b46", "#ffffff", 6.05, 5.95, Z + .14, 0, "Arial,sans-serif"); box("matte", 6.05, 5.95, Z + .1, 1.98, .5, .05, 0xffffff);
  // the box that talks to people who cross this side of the road (they walk across local x)
  for (const s of [-1, 1]) { const rot = turnTo(DIR[k]); const px = s * 7.1; place(0, 0, rot); cyl("metal", px, 1.55, 9.7, .05, .06, 2.9); 
    const wx = new V3(px, 0, 9.7).applyMatrix4(base); place(wx.x, wx.z, rot - s * PI / 2); box("matte", 0, 2.62, 0, .5, .5, .24, 0x24282b); box("matte", 0, 2.9, 0, .5, .06, .26, 0xf4f9ff); bulb(k, "hand", "r", 0, 2.62, .13, 0, handTex); bulb(k, "walk", "w", 0, 2.62, .132, 0, walkTex); box("matte", 0, 1.1, .08, .16, .24, .08, 0xe0b437); }
}
function signals(st, on) {
  const ns = st.at === "S" || st.at === "N", my = k => (k === "S" || k === "N") === ns;
  for (const L of lamps) {
    let now = null, dark = st.light === "dark", mine = my(L.side);
    if (!dark) { const go = st.light === "red" ? !mine : mine;
      if (L.what === "main") now = go ? "g" : "r"; else if (L.what === "arrow") now = go ? (st.light === "flasharrow" && on ? "y" : null) : "r"; else now = go ? "r" : "w"; }   // people cross the road whose cars are stopped
    const shine = now === L.col && !(L.what === "walk" && now !== "w") && !(L.what === "hand" && now !== "r");
    L.m.color.set(shine ? (L.what === "hand" ? 0xff7a1a : L.col === "w" ? 0xffffff : lit[L.col]) : L.what === "hand" || L.what === "walk" ? 0x050505 : off[L.col]); if (L.what === "walk") L.m.visible = shine; 
  }
}

// ----- evergreens -----
function treeGeo() { const p = [], c = [], tri = (a, b, d, ca, cb, cd) => { p.push(...a, ...b, ...d); c.push(...ca, ...cb, ...cd); }, G1 = [.045, .13, .085], G2 = [.08, .2, .12], SN = [.86, .92, .98], n = 18;
  for (let t = 0; t < 7; t++) { const y = .9 + t * .72, r = 1.75 * (1 - t / 7.6), top = [0, y + 1.35, 0]; const ring = [...Array(n)].map((_, i) => { const a = i / n * PI * 2 + t * .7, q = i % 2 ? .66 : 1, j = .9 + rnd() * .2; return [Math.cos(a) * r * q * j, y - (i % 2 ? -.14 : .16) + rnd() * .08, Math.sin(a) * r * q * j]; });
    for (let i = 0; i < n; i++) { const a = ring[i], b = ring[(i + 1) % n], h = .5, ma = a.map((v, k) => v + (top[k] - v) * h), mb = b.map((v, k) => v + (top[k] - v) * h), s = rnd() > .3 ? SN : G2; tri(b, a, ma, G2, G1, s); tri(b, ma, mb, G2, s, s); tri(mb, ma, top, s, s, rnd() > .2 ? SN : G2); tri(a, b, [0, y + .1, 0], G1, G1, G1); } }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals(); return g; }
const spots = []; for (const p of [[-19.5, 10.8], [-23, 15], [-18.5, 21], [-12, 20.5], [-26.5, 11.2], [-29, 19], [-23.5, 26], [-13.2, 27.5], [-31.5, 27]]) spots.push([...p, mix(.85, 1.25)]);
for (let i = 0; i < 260; i++) { const x = mix(-112, 112), z = mix(-112, 112), a = Math.abs(x), b = Math.abs(z); if (Math.min(a, b) < 24 && !(Math.min(a, b) > 11 && Math.max(a, b) > 66)) continue; if (Math.min(a, b) < 26 && Math.max(a, b) < 64) continue; spots.push([x, z, mix(.9, 1.7)]); }
const hills = [[-70, -205, 90, 34], [30, -225, 120, 48], [150, -120, 80, 26], [205, 0, 100, 42], [130, 140, 90, 28], [0, 215, 110, 44], [-120, 140, 95, 30], [-215, 30, 105, 46], [-160, -100, 80, 24]];
for (const [x, z, r, h] of hills) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 16), M.snow); m.scale.set(r, h, r); m.position.set(x, -4, z); statics.add(m); for (let i = 0; i < 120; i++) { const a = rnd() * 6.28, q = Math.sqrt(rnd()) * .9; const hx = x + Math.cos(a) * r * q, hz = z + Math.sin(a) * r * q; if (Math.min(Math.abs(hx), Math.abs(hz)) < 8 && Math.max(Math.abs(hx), Math.abs(hz)) < 116) continue; spots.push([hx, hz, mix(1.9, 3.4), h * Math.sqrt(1 - q * q) - 4.6]); } }
const trees = new THREE.InstancedMesh(treeGeo(), std({ vertexColors: true, side: THREE.DoubleSide, flatShading: true }), spots.length); spots.forEach(([x, z, s, y], i) => trees.setMatrixAt(i, T.compose(new V3(x, y == null ? .25 : y, z), Q.setFromEuler(E.set(0, rnd() * 6, 0)), new V3(s, s * mix(.95, 1.2), s)))); trees.castShadow = trees.receiveShadow = true; statics.add(trees);
place(0, 0); for (const [x, z, s, y] of spots.slice(0, 90)) if (y == null) cyl("matte", x, .6, z, .14 * s, .2 * s, 1.4, 0x5b4030);
for (const k in pile) { const b = pile[k], g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(b.p, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(b.n, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(b.u, 2)); g.setAttribute("color", new THREE.Float32BufferAttribute(b.c, 3)); const m = new THREE.Mesh(g, M[k]); m.castShadow = m.receiveShadow = true; statics.add(m); delete pile[k]; }

// ----- cars: built facing north, front bumper at z = -length/2 -----
const mesh = (g, m, x, y, z, rx, ry, rz) => { const o = new THREE.Mesh(g, m); o.position.set(x || 0, y || 0, z || 0); o.rotation.set(rx || 0, ry || 0, rz || 0); o.castShadow = o.receiveShadow = true; return o; };
const bx = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const rubber = std({ color: 0x17191b, roughness: .9 }), rim = std({ color: 0xc6ccd0, roughness: .3, metalness: .8 }), dark = std({ color: 0x1c1f22, roughness: .6 }), pane = std({ color: 0x1d2a33, roughness: .08, metalness: .6 }), headM = std({ color: 0xf2f6ff, emissive: 0xfff2d8, emissiveIntensity: .25, roughness: .2 }), tailM = std({ color: 0xa3140f, emissive: 0xd81a10, emissiveIntensity: .5, roughness: .3 }), chrome = std({ color: 0xd9dee2, roughness: .2, metalness: .9 }), plate = std({ color: 0xf3f3ee });
function side(pts, width, bevel) { const s = new THREE.Shape(); pts(s); const b = bevel || .06, g = new THREE.ExtrudeGeometry(s, { depth: width - b * 2, bevelEnabled: true, bevelThickness: b, bevelSize: b * .8, bevelSegments: 3, curveSegments: 14 }); g.translate(0, 0, -(width - b * 2) / 2); g.rotateY(PI / 2); return g; }   // drawn as (back to front... x = -z, y)
function taper(g, y0, k) { const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setX(i, p.getX(i) * (1 - Math.max(0, p.getY(i) - y0) * k)); g.computeVertexNormals(); return g; }
// a mirror that really shows the road behind you
const back = new THREE.WebGLRenderTarget(384, 120), rear = new THREE.PerspectiveCamera(17, 3.2, 3, 400); back.texture.wrapS = THREE.RepeatWrapping; back.texture.repeat.x = -1; back.texture.offset.x = 1; back.texture.colorSpace = THREE.SRGBColorSpace;
const glassy = new THREE.MeshBasicMaterial({ map: back.texture });
function wheel(x, z) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.33, .33, .22, 26), rubber, 0, 0, 0, 0, 0, PI / 2), mesh(new THREE.CylinderGeometry(.215, .215, .235, 20), rim, 0, 0, 0, 0, 0, PI / 2), mesh(new THREE.CylinderGeometry(.06, .06, .25, 10), dark, 0, 0, 0, 0, 0, PI / 2)); for (let i = 0; i < 5; i++) { const a = i / 5 * PI * 2; g.add(mesh(bx(.242, .05, .1), dark, 0, Math.cos(a + .63) * .15, Math.sin(a + .63) * .15, a + .63)); } g.position.set(x, .33, z); return g; }
function car(kind) {
  const PAL = { white: 0xf2f4f5, blue: 0x2a62b0, pickup: 0x2f6fae, green: 0x3f7a55, red: 0xb8261f, gray: 0x747b82, me: 0x1f8a86, yellow: 0xe0a92e }, pk = kind === "pickup", L = pk ? 5.3 : 4.5, h = L / 2, col = new THREE.MeshPhysicalMaterial({ color: PAL[kind], roughness: .35, metalness: .25, clearcoat: 1, clearcoatRoughness: .1 });
  const g = new THREE.Group(), up = new THREE.Group(), w1 = -(h - .88), w2 = h - .95, lift = pk ? .1 : 0;   // up = roof and windows, hidden when you sit inside
  const by = .86 + lift, body = mesh(side(s => {   // x: rear (-h) to front (+h)
    s.moveTo(-h + .08, .34 + lift); s.lineTo(-w2 - .42 + 0, .28 + lift); s.absarc(-w2, .33, .41, PI, 0, true); s.lineTo(-w1 - .42, .26 + lift); s.absarc(-w1, .33, .41, PI, 0, true); s.lineTo(h - .06, .3 + lift); s.quadraticCurveTo(h + .02, .5, h - .03, .66 + lift); s.quadraticCurveTo(h - .1, .78 + lift, h - .5, .82 + lift); s.lineTo(pk ? .95 : .82, by + .06); s.lineTo(-h + .5, by + .07); s.quadraticCurveTo(-h + .06, by + .05, -h + .02, .72 + lift); s.closePath(); }, 1.8, .09), col); g.add(body);
  const cab = pk ? { a: -.62, b: -.45, c: .6, d: 1.15, t: 1.62 } : { a: -h + .55, b: -h + 1.25, c: .25, d: .98, t: 1.44 }, y0 = by + .02;
  const prof = (i, lo) => s => { s.moveTo(cab.a + i, y0 + (lo || 0)); s.lineTo(cab.b + i, cab.t - i * .6); s.lineTo(cab.c - i, cab.t - i * .6); s.lineTo(cab.d - i, y0 + (lo || 0)); s.closePath(); };
  up.add(mesh(taper(side(prof(.05), 1.58, .04), y0, .28), pane));
  up.add(mesh(taper(side(s => { s.moveTo(cab.b - .03, cab.t - .05); s.quadraticCurveTo((cab.b + cab.c) / 2, cab.t + .07, cab.c + .04, cab.t - .05); s.closePath(); }, 1.62, .05), y0, .28), col));
  for (const s of [-1, 1]) {   // door frames around the side windows
    const sh = new THREE.Shape(); prof(-.02)(sh); const m = pk ? .12 : (cab.b + cab.c) / 2 + .1, holes = pk ? [[cab.a + .14, m - .03], [m + .05, cab.d - .12]] : [[cab.a + .2, m - .05], [m + .05, cab.d - .14]];
    holes.forEach(([a, b], i) => { const q = new THREE.Path(), hi = cab.t - .1, sl = i ? (cab.d - cab.c) * .82 : (cab.b - cab.a) * .82; if (i) { q.moveTo(a, y0 + .06); q.lineTo(a, hi); q.lineTo(b - sl, hi); q.lineTo(b, y0 + .06); } else { q.moveTo(a, y0 + .06); q.lineTo(a + sl, hi); q.lineTo(b, hi); q.lineTo(b, y0 + .06); } sh.holes.push(q); });
    const f = new THREE.ExtrudeGeometry(sh, { depth: .03, bevelEnabled: false }); f.translate(0, 0, -.015); f.rotateY(PI / 2); f.translate(s * .8, 0, 0); up.add(mesh(taper(f, y0, .28), col));
    g.add(wheel(s * .8, w1), wheel(s * .8, w2)); g.add(mesh(bx(.36, .13, .1), headM, s * .62, .66 + lift, -h + .06, .25), mesh(bx(.3, .15, .08), tailM, s * .67, .74 + lift, h - .02), mesh(bx(.18, .05, .06), std({ color: 0xff9a2a }), s * .7, .52 + lift, -h + .03));
    g.add(mesh(bx(.2, .13, .1), col, s * .98, by + .13, -cab.d + .22), mesh(bx(.17, .1, .02), kind === "me" ? glassy : chrome, s * .98, by + .13, -cab.d + .28)); for (const z of pk ? [-.15] : [-.1, .85]) g.add(mesh(bx(.03, .03, .16), chrome, s * .915, by - .1, z)); for (const z of pk ? [-.95, .3] : [-.85, .12, 1]) g.add(mesh(bx(.012, .46, .014), dark, s * .902, .6 + lift, z)); g.add(mesh(bx(.03, .07, L - 2.9), dark, s * .9, .36 + lift, 0));
  }
  g.add(mesh(bx(1, .14, .05), dark, 0, .56 + lift, -h + .01), mesh(bx(.95, .025, .06), chrome, 0, .56 + lift, -h), mesh(bx(1.66, .12, .12), dark, 0, .37 + lift, -h + .05), mesh(bx(1.66, .12, .12), dark, 0, .4 + lift, h - .05), mesh(bx(.42, .2, .03), plate, 0, .58 + lift, h + .02), mesh(bx(.42, .16, .03), plate, 0, .42 + lift, -h - .02));
  if (pk) { g.add(mesh(bx(1.5, .05, 1.85), dark, 0, by + .1, 1.6)); for (const s of [-1, 1]) g.add(mesh(bx(.13, .3, 2.05), col, s * .82, by + .2, 1.58)); g.add(mesh(bx(1.72, .32, .12), col, 0, by + .19, h - .12), mesh(bx(1.45, .16, 1.75), M.snow, 0, by + .2, 1.58)); }
  else up.add(mesh(bx(1.05, .04, .95), M.snow, 0, cab.t + .01, .75));
  g.add(up); if (kind === "me") { const hood = mesh(side(s => { s.moveTo(.86, .5); s.lineTo(.86, by + .05); s.quadraticCurveTo(1.3, by + .03, h - .5, .84); s.quadraticCurveTo(h - .08, .8, h - .04, .66); s.lineTo(h - .1, .5); s.closePath(); }, 1.74, .09), col); g.add(hood); g.userData = { L, up, body, hood }; return g; }
  g.userData = { L, up }; return g;
}
const cars = {}; const getCar = k => cars[k] || (scene.add(cars[k] = car(k)), cars[k]);
function park(c, at, d, lane) { const [hx, hz] = DIR[at], q = lane === "left" ? 0 : LANE, far = LINE + .25 + d + c.userData.L / 2; c.position.set(-hx * far - hz * q, 0, -hz * far + hx * q); c.rotation.y = turnTo([hx, hz]); c.visible = true; }
for (const [x, z, r, k] of [[-24.5, -17, 0, "yellow"], [-38, -17.5, 0, "gray2"], [20.5, 47, PI / 2, "red2"]]) { const c = car(k.replace("2", "")); c.position.set(x, .3, z); c.rotation.y = r; scene.add(c); }   // parked in driveways, away from the road

// ----- people in winter clothes -----
const skin = [0xe2b08c, 0x8d5b3e, 0xc98f68, 0xf0c7a6], cap = (r, l) => new THREE.CapsuleGeometry(r, l, 5, 12), ball = r => new THREE.SphereGeometry(r, 18, 12);
function person(kind) {
  const K = { bag: { coat: 0xb23a48, leg: 0x2c3444, hat: 0xf0e6d2, sk: 0, hair: 0x6b4226 }, cane: { coat: 0xb9853f, leg: 0x3d4247, hat: 0x2f3b34, sk: 1, hair: 0x9a9a98 }, blue: { coat: 0x2f6690, leg: 0x33302e, hat: 0xd9a441, sk: 2, hair: 0x221a16 }, green: { coat: 0x4c7a52, leg: 0x2d3340, hat: 0x9b2f2f, sk: 3, hair: 0x8a5a2b }, plum: { coat: 0x6d3f66, leg: 0x24272b, hat: 0xe7e2d8, sk: 1, hair: 0x14110f }, kid: { coat: 0xe28a2b, leg: 0x2f4a72, hat: 0x3a7f8c, sk: 0, hair: 0x5c3a20 } }[kind];
  const g = new THREE.Group(), m = c => std({ color: c, roughness: .9 }), coat = m(K.coat), leg = m(K.leg), sk = m(skin[K.sk]), hat = m(K.hat), boot = m(0x3a2a20), a = .32;
  for (const s of [-1, 1]) { const q = s * a; g.add(mesh(cap(.075, .3), leg, s * .1, .66, -Math.sin(q) * .16, q), mesh(cap(.065, .3), leg, s * .1, .3, -Math.sin(q) * .36, q * .6 - .12), mesh(bx(.12, .11, .28), boot, s * .1, .07, -Math.sin(q) * .46 - .05)); 
    const arm = kind === "cane" && s > 0 ? 1.0 : kind === "bag" && s > 0 ? .05 : -q; g.add(mesh(cap(.06, .27), coat, s * .27, 1.2, -Math.sin(arm) * .12, arm, 0, s * .12), mesh(cap(.052, .22), coat, s * .3, 1.2 - Math.cos(arm) * .2 - Math.cos(arm + .35) * .14, -Math.sin(arm) * .3 - Math.sin(arm + .35) * .12, arm + .35), mesh(ball(.06), hat, s * .3, 1.2 - Math.cos(arm) * .2 - Math.cos(arm + .35) * .32, -Math.sin(arm) * .3 - Math.sin(arm + .35) * .28)); }
  g.add(mesh(new THREE.CylinderGeometry(.2, .27, .72, 18), coat, 0, 1.08, 0), mesh(ball(.205), coat, 0, 1.42, 0), mesh(new THREE.CylinderGeometry(.075, .09, .1, 12), sk, 0, 1.55, 0), mesh(new THREE.TorusGeometry(.105, .05, 8, 18), hat, 0, 1.53, 0, PI / 2), mesh(bx(.09, .3, .04), hat, .07, 1.36, -.21, -.05), mesh(ball(.125), sk, 0, 1.7, 0), mesh(new THREE.SphereGeometry(.135, 16, 10, 0, PI * 2, 0, PI * .55), m(K.hair), 0, 1.695, .02, .5), mesh(new THREE.SphereGeometry(.142, 16, 10, 0, PI * 2, 0, PI * .5), hat, 0, 1.73, .005), mesh(new THREE.TorusGeometry(.135, .028, 8, 20), hat, 0, 1.745, .005, PI / 2), mesh(ball(.04), hat, 0, 1.89, .005), mesh(ball(.022), sk, 0, 1.69, -.125));
  for (const s of [-1, 1]) g.add(mesh(ball(.014), dark, s * .045, 1.71, -.115)); for (let i = 0; i < 4; i++) g.add(mesh(ball(.018), dark, 0, 1.35 - i * .15, -.2 - i * .016));
  if (kind === "bag") g.add(mesh(bx(.12, .34, .32), m(0xd9b27a), .33, .62, 0), mesh(new THREE.TorusGeometry(.09, .012, 6, 14, PI), m(0x8a6a40), .33, .79, 0, 0, PI / 2), mesh(bx(.07, .16, .06), m(0x4f8a4a), .33, .85, .08, .3), mesh(bx(.08, .08, .2), m(0xc98f4e), .33, .83, -.06, .5));
  if (kind === "cane") { const a1 = new V3(.3, .95, -.52), b1 = new V3(.12, .03, -1.25), d = b1.clone().sub(a1), L = d.length(), o = mesh(new THREE.CylinderGeometry(.017, .013, L, 10), std({ color: 0xffffff, roughness: .4 })); o.position.copy(a1).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new V3(0, -1, 0), d.clone().normalize()); const t = mesh(new THREE.CylinderGeometry(.02, .018, .22, 10), std({ color: 0xd1261c })); t.position.copy(a1).addScaledVector(d, .88); t.quaternion.copy(o.quaternion); g.add(o, t, mesh(bx(.13, .04, .02), dark, 0, 1.71, -.12)); }
  if (kind === "kid") g.scale.setScalar(.68); return g;
}
for (const [k, x, z, f] of [["blue", 20.5, -8.6, "E"], ["plum", 26.8, -8.9, "N"], ["kid", 26, -8.8, "N"], ["green", -8.7, -31, "N"], ["bag", 8.8, -25, "N"], ["plum", 27.6, 8.7, "S"], ["blue", -7.6, 33, "S"]]) { const p = person(k); p.position.set(x, .15, z); p.rotation.y = turnTo(FACE[f]); scene.add(p); }
const people = {};
function crowd(list) { for (const k in people) people[k].visible = false; (list || []).forEach(([k, x, z, f], i) => { const id = k + i, p = people[id] || (scene.add(people[id] = person(k)), people[id]); p.visible = true; p.position.set(x, Math.max(Math.abs(x), Math.abs(z)) > HALF && Math.min(Math.abs(x), Math.abs(z)) > HALF ? .15 : 0, z); p.rotation.y = turnTo(FACE[f]); }); }

// ----- the inside of your car -----
const me = getCar("me"), inside = new THREE.Group(); me.add(inside);
const EYE = new V3(-.38, 1.24, .3);
(function () {
  const soft = std({ color: 0x2b3034, roughness: .92 }), trim = std({ color: 0x3d444a, roughness: .7 }), cloth = std({ color: 0x8d8a84, roughness: 1 }), glow = (t, w, h, x, y, z, rx) => { const m = mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: false }), x, y, z, rx || 0); m.castShadow = false; inside.add(m); };
  const add = (...o) => o.forEach(x => { x.castShadow = false; inside.add(x); });
  add(mesh(side(s => { s.moveTo(.3, .6); s.lineTo(.3, .93); s.quadraticCurveTo(.36, 1.02, .55, 1.01); s.lineTo(.98, .95); s.lineTo(.98, .6); s.closePath(); }, 1.62, .03), soft));
  add(mesh(side(s => { s.moveTo(.3, .97); s.quadraticCurveTo(.4, 1.1, .56, 1.03); s.lineTo(.56, .97); s.closePath(); }, .46, .03), soft, -.38));
  add(mesh(bx(1.6, .5, .1), soft, 0, .6, -.34), mesh(bx(1.7, .04, 2.2), dark, 0, .24, .5), mesh(bx(.2, .28, 1), soft, 0, .45, .35)); for (const s of [-1, 1]) add(mesh(cap(.085, .42), std({ color: 0x33415c, roughness: 1 }), -.38 + s * .12, .6, .12, PI / 2 - .12));
  add(mesh(bx(1.58, .018, .012), trim, 0, .9, -.262)); for (const x of [-.7, .12, .3, .68]) { add(mesh(bx(.15, .07, .03), dark, x, .84, -.262)); for (let i = 0; i < 3; i++) add(mesh(bx(.14, .006, .012), trim, x, .82 + i * .02, -.243)); }
  const dial = paint(512, 200, (g, w, h) => { g.fillStyle = "#07090b"; g.fillRect(0, 0, w, h); for (const [x, n, a] of [[128, "0", 2.35], [384, "", 3.6]]) { g.strokeStyle = "#cfe9ef"; g.lineWidth = 5; g.beginPath(); g.arc(x, 104, 78, 2.35, 7.07); g.stroke(); for (let i = 0; i < 11; i++) { const t = 2.35 + i * .472; g.beginPath(); g.moveTo(x + Math.cos(t) * 62, 104 + Math.sin(t) * 62); g.lineTo(x + Math.cos(t) * 74, 104 + Math.sin(t) * 74); g.stroke(); } g.strokeStyle = "#ff5a3c"; g.lineWidth = 6; g.beginPath(); g.moveTo(x, 104); g.lineTo(x + Math.cos(a) * 60, 104 + Math.sin(a) * 60); g.stroke(); g.fillStyle = "#fff"; g.font = "700 34px Arial"; g.textAlign = "center"; g.fillText(n, x, 166); } });
  glow(dial, .38, .13, -.38, .985, -.262, -.2);
  add(mesh(bx(.34, .2, .03), dark, .06, 1.0, -.33, -.15)); const scr = paint(340, 190, (g, w, h) => { g.fillStyle = "#1b2b33"; g.fillRect(0, 0, w, h); g.fillStyle = "#24404a"; for (const [x, y, a, b] of [[8, 8, 120, 60], [200, 8, 132, 60], [200, 118, 132, 64]]) g.fillRect(x, y, a, b); g.fillStyle = "#2c5a43"; g.fillRect(8, 118, 120, 64); g.strokeStyle = "#8fa5ad"; g.lineWidth = 9; g.beginPath(); g.moveTo(165, 0); g.lineTo(165, h); g.moveTo(0, 93); g.lineTo(w, 93); g.stroke(); g.translate(-5, 32); g.fillStyle = "#4de1ff"; g.beginPath(); g.moveTo(170, 100); g.lineTo(185, 138); g.lineTo(170, 128); g.lineTo(155, 138); g.fill(); }); glow(scr, .3, .165, .06, 1.0, -.313, -.15);
  const sw = new THREE.Group(); sw.add(mesh(new THREE.TorusGeometry(.185, .017, 12, 48), dark), mesh(new THREE.CylinderGeometry(.062, .062, .04, 24), dark, 0, -.01, 0, PI / 2), mesh(bx(.14, .032, .018), trim, -.115, -.005, 0), mesh(bx(.14, .032, .018), trim, .115, -.005, 0), mesh(bx(.034, .13, .018), trim, 0, -.115, 0), mesh(new THREE.TorusGeometry(.026, .004, 6, 20), chrome, 0, -.01, .022)); sw.position.set(-.38, .89, -.04); sw.rotation.x = -.42; add(sw); sw.traverse(o => o.castShadow = false);
  add(mesh(bx(.03, .02, .16), dark, -.6, .95, -.14, 0, .9), mesh(bx(.03, .02, .16), dark, -.16, .95, -.14, 0, -.9));
  const bar = (a, b, r, mt) => { const A = new V3(...a), B = new V3(...b), d = B.clone().sub(A), o = mesh(new THREE.CylinderGeometry(r, r, d.length(), 10), mt); o.position.copy(A).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new V3(0, 1, 0), d.normalize()); add(o); };
  for (const s of [-1, 1]) { bar([s * .82, .93, -.98], [s * .64, 1.46, -.18], .026, cloth); bar([s * .64, 1.46, -.18], [s * .64, 1.47, .9], .03, cloth); bar([s * .8, .9, .55], [s * .65, 1.46, .5], .045, cloth); add(mesh(bx(.09, .06, 1.6), soft, s * .83, .93, -.15), mesh(bx(.05, .4, 1.6), trim, s * .84, .72, -.15)); }
  bar([-.66, 1.47, -.19], [.66, 1.47, -.19], .03, cloth); add(mesh(bx(1.3, .03, 1.3), cloth, 0, 1.485, .45)); for (const x of [-.38, .38]) add(mesh(bx(.42, .012, .14), trim, x, 1.44, -.13, .15));
})();
{ const g = new THREE.Group(); g.add(mesh(bx(.29, .085, .022), dark), mesh(new THREE.PlaneGeometry(.268, .068), glassy, 0, 0, .0125), mesh(bx(.02, .06, .02), dark, 0, .06, -.01)); g.position.set(.02, 1.385, -.2); g.rotation.set(.06, -.35, 0); g.traverse(o => o.castShadow = false); inside.add(g); }
const tag = new THREE.Sprite(new THREE.SpriteMaterial({ map: paint(256, 128, (g) => { g.fillStyle = "#fff"; g.strokeStyle = "#12303a"; g.lineWidth = 8; g.beginPath(); g.roundRect(16, 8, 224, 80, 24); g.fill(); g.stroke(); g.fillStyle = "#12303a"; g.beginPath(); g.moveTo(104, 90); g.lineTo(152, 90); g.lineTo(128, 122); g.fill(); g.font = "800 58px Arial"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("YOU", 128, 51); }), depthTest: false, toneMapped: false })); tag.scale.set(3.4, 1.7, 1); tag.position.set(0, 2.7, .9); me.add(tag);

// ----- light and sky -----
const sun = new THREE.DirectionalLight(0xffe3bd, 3), sky = new THREE.HemisphereLight(0xcfe4ff, 0xb9c3cc, 1.4); sun.position.set(38, 40, 52); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); Object.assign(sun.shadow.camera, { left: -52, right: 52, top: 52, bottom: -52, near: 5, far: 170 }); sun.shadow.bias = -.0004; sun.shadow.normalBias = .04; scene.add(sun, sky);
const skies = {}, pm = new THREE.PMREMGenerator(ren);
function heaven(dim) { if (skies[dim]) return skies[dim]; const t = paint(1024, 512, (g, w, h) => { const q = g.createLinearGradient(0, 0, 0, h * .56); (dim ? [[0, "#59646f"], [.6, "#7f8a94"], [1, "#a9b2b9"]] : [[0, "#4f93cf"], [.55, "#9cc8ea"], [1, "#e9f1f5"]]).forEach(x => q.addColorStop(...x)); g.fillStyle = q; g.fillRect(0, 0, w, h); const s = seed; seed = 11; for (let i = 0; i < (dim ? 90 : 26); i++) { const x = rnd() * w, y = mix(dim ? .05 : .22, .46) * h, r = mix(30, dim ? 130 : 80); for (let k = 0; k < 9; k++) { const a = x + mix(-r, r), b = y + mix(-r * .16, r * .12), c = mix(r * .2, r * .5), z = g.createRadialGradient(a, b, 0, a, b, c), col = dim ? (k % 2 ? "72,82,92" : "150,159,167") : "255,255,255"; z.addColorStop(0, `rgba(${col},.2)`); z.addColorStop(1, `rgba(${col},0)`); g.fillStyle = z; g.fillRect(a - c, b - c * .6, c * 2, c * 1.2); } } seed = s; g.fillStyle = dim ? "#a9b2b9" : "#e3edf4"; g.fillRect(0, h * .56, w, h); });
  t.mapping = THREE.EquirectangularReflectionMapping; return skies[dim] = { t, env: pm.fromEquirectangular(t).texture }; }
const cam = new THREE.PerspectiveCamera(44, 2.247, .05, 460); let S = null, seat = true, yaw = 0, pit = 0, on = true, dead = false, queued = 0, timer = 0;
function draw() {
  queued = 0; if (dead || !S) return; const w = mount.clientWidth, h = mount.clientHeight; if (!w || !h) return; const pr = ren.getPixelRatio(); if (cv.width !== Math.round(w * pr) || cv.height !== Math.round(h * pr)) { ren.setSize(w, h, false); }
  cam.aspect = w / h; signals(S, on); inside.visible = seat; me.userData.up.visible = me.userData.body.visible = !seat; me.userData.hood.visible = seat; tag.visible = !seat;
  if (S.hero) { cam.fov = 33; cam.position.set(-23, 14.5, 32); cam.lookAt(1.5, 1, -2); me.visible = false; }
  else if (seat) { cam.fov = S.fov || 46; cam.position.copy(EYE).applyMatrix4(me.matrixWorld.identity() && (me.updateMatrixWorld(true), me.matrixWorld)); cam.rotation.set(0, 0, 0); cam.rotation.order = "YXZ"; cam.rotation.y = me.rotation.y + (S.yaw || 0) * PI / 180 + yaw; cam.rotation.x = -.035 + pit; }
  else { cam.fov = S.wide || 40; const a = me.rotation.y + yaw, r = 37 - Math.max(0, pit) * 10, u = 31 - pit * 22; const b0 = 1.5 + (S.back || 0) * .55, tx = Math.sin(me.rotation.y) * b0, tz = Math.cos(me.rotation.y) * b0; cam.position.set(tx + Math.sin(a) * r, u, tz + Math.cos(a) * r); cam.lookAt(tx, 0, tz); }
  cam.updateProjectionMatrix();
  if (seat && !S.hero) { rear.position.copy(EYE).applyMatrix4(me.matrixWorld); rear.rotation.set(0, me.rotation.y + PI, 0); inside.visible = false; const v = me.visible; me.visible = false; ren.setRenderTarget(back); ren.render(scene, rear); ren.setRenderTarget(null); me.visible = v; inside.visible = true; }
  ren.render(scene, cam);
}
const ask = () => { if (!queued && !dead) queued = requestAnimationFrame(draw); };
function set(st) {
  S = st; const d = st.dim ? 1 : 0, k = heaven(d); scene.background = k.t; scene.environment = k.env; scene.environmentIntensity = d ? .55 : .5; sun.intensity = d ? .55 : 3; sun.color.set(d ? 0xd5dee8 : 0xffe0b5); sky.intensity = d ? 1.05 : .9; scene.fog = new THREE.Fog(d ? 0x9fa9b1 : 0xdfeaf2, d ? 45 : 90, d ? 230 : 330); ren.toneMappingExposure = d ? 1 : .92;
  M.warm.emissiveIntensity = st.light === "dark" ? 0 : .75; M.warm.color.set(st.light === "dark" ? 0x3a4a56 : 0xffd9a0); headM.emissiveIntensity = d ? 4 : .3; tailM.emissiveIntensity = d ? 1.3 : .5;
  for (const c in cars) if (c !== "me") cars[c].visible = false; me.visible = true; park(me, st.at, st.back || 0, st.lane); for (const [c, at, m, lane] of st.cars || []) park(getCar(c), at, m, lane); crowd(st.people);
  clearInterval(timer); on = true; if (st.light === "flasharrow") timer = setInterval(() => { on = !on; ask(); }, 600);
}
// drag or arrow keys to look around
const lim = (v, a, b) => Math.max(a, Math.min(b, v)); let grab = null; const move = (dx, dy) => { yaw = seat ? lim(yaw + dx, -1.35, 1.35) : yaw + dx; pit = lim(pit + dy, seat ? -.3 : -.35, seat ? .3 : 1); ask(); };
cv.addEventListener("pointerdown", e => { grab = [e.clientX, e.clientY]; cv.setPointerCapture(e.pointerId); }); cv.addEventListener("pointermove", e => { if (!grab) return; move((e.clientX - grab[0]) * (seat ? .0028 : -.005), (e.clientY - grab[1]) * .0024); grab = [e.clientX, e.clientY]; }); for (const t of ["pointerup", "pointercancel"]) cv.addEventListener(t, () => grab = null);
cv.addEventListener("keydown", e => { const k = { ArrowLeft: [.12, 0], ArrowRight: [-.12, 0], ArrowUp: [0, .08], ArrowDown: [0, -.08] }[e.key]; if (k) { e.preventDefault(); move(...k); } });
cv.addEventListener("webglcontextlost", e => { e.preventDefault(); if (!dead) drop(); }); const ro = new ResizeObserver(ask); ro.observe(mount);
return {
  show(st, inCar, alt) { if (st !== S) set(st); seat = inCar; yaw = pit = 0; ren.shadowMap.needsUpdate = true; cv.setAttribute("aria-label", alt || "3D view of the corner"); cancelAnimationFrame(queued); draw(); },
  stop() { if (dead) return; dead = true; clearInterval(timer); cancelAnimationFrame(queued); ro.disconnect(); scene.traverse(o => { if (o.geometry) o.geometry.dispose(); [].concat(o.material || []).forEach(m => { if (m.map) m.map.dispose(); m.dispose(); }); }); for (const k in skies) { skies[k].t.dispose(); skies[k].env.dispose(); } back.dispose(); pm.dispose(); ren.dispose(); ren.forceContextLoss(); cv.remove(); }
};
} };
