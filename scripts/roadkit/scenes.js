// Road scenes for the Permit course. x = east, z = south, 1 unit = 1 meter. Cars and people come from src/street.js.
// Traffic drives on the right: on a west-east road, cars going east are on the south side (z > 0).
const lights = [], SCENES = {}, NAMED = {};
const spots = []; const pine = (x, z, s, y) => spots.push([x, z, s || 1.2, y || 0]);
function finish() { const tg = std({ vertexColors: true, side: THREE.DoubleSide, flatShading: true }), geos = [treeGeo(), treeGeo(), treeGeo()];
  spots.forEach(([x, z, s, y], i) => { const o = new THREE.Mesh(geos[i % 3], tg); o.position.set(x, y, z); o.rotation.y = rnd() * 6; o.scale.set(s, s * mix(.95, 1.2), s); scene.add(o); place(x, z, 0, y); cyl("matte", 0, .6, 0, .14 * s, .2 * s, 1.4, 0x5b4030); });
  for (const k in pile) { const b = pile[k], g = new THREE.BufferGeometry(); for (const [n, a, s] of [["position", b.p, 3], ["normal", b.n, 3], ["uv", b.u, 2], ["color", b.c, 3]]) g.setAttribute(n, new THREE.Float32BufferAttribute(a, s)); scene.add(new THREE.Mesh(g, M[k])); } }
const FACES = { N: 0, S: PI, E: -PI / 2, W: PI / 2 };   // models face north
function auto(kind, x, z, f, y) { const c = car(kind); c.position.set(x, y || 0, z); c.rotation.y = typeof f === "number" ? f : FACES[f]; scene.add(c); return c; }
function who(kind, x, z, f, y) { const p = person(kind); p.position.set(x, y == null ? .15 : y, z); p.rotation.y = typeof f === "number" ? f : FACES[f]; scene.add(p); return p; }
function bank(x, z, r, y) { const g = new THREE.SphereGeometry(1, 11, 7), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const q = 1 + Math.sin(p.getX(i) * 7 + z + x) * .09 + Math.cos(p.getZ(i) * 8 + z) * .09; p.setXYZ(i, p.getX(i) * q, p.getY(i) * q, p.getZ(i) * q); } g.computeVertexNormals(); place(0, 0); put("matte", g, x, y || .1, z, 0, mix(0, 3), 0, 0xf4f9ff, [r, r * mix(.45, .7), r * .8]); }
const banks = (x0, x1, z, gap) => { for (let x = x0; x < x1; x += mix(1, 1.8)) if (!(gap || []).some(([a, b]) => x > a - .6 && x < b + .6)) bank(x, z + mix(-.12, .12), mix(.45, .85)); };
function hill(x, z, r, h, n) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 16), M.snow); m.scale.set(r, h, r); m.position.set(x, -4, z); scene.add(m); for (let i = 0; i < (n || 60); i++) { const a = rnd() * 6.28, q = Math.sqrt(rnd()) * .9; pine(x + Math.cos(a) * r * q, z + Math.sin(a) * r * q, mix(1.9, 3.4), h * Math.sqrt(1 - q * q) - 4.6); } }
// a west-east road: half = half its width; o.walks = sidewalks; o.lines = [[z, color, dash?]]
function road(half, o) { o = o || {}; const z0 = o.z || 0; ground(420, half * 2, 0, z0, .001, M.road); place(0, 0);
  for (const [z, col, dash] of o.lines || []) { if (dash) for (let x = -200; x < 200; x += dash[0] + dash[1]) line(x, z0 + z, dash[0], .12, col); else line(0, z0 + z, 400, .12, col); }
  if (o.walks !== false) for (const s of o.walks || [-1, 1]) { place(0, 0); box("slab", 0, .075, z0 + s * (half + 1.9), 420, .15, 3.6, 0xffffff); box("matte", 0, .078, z0 + s * (half + .06), 420, .156, .16, 0xb4b8b8); ground(420, 60, 0, z0 + s * (half + 33.6), .12, M.snow); } }
const field = () => ground(900, 900, 0, 0, -.06, M.snow), YY = [[-.13, YEL], [.13, YEL]];
const glowlamp = (x, z, rot, pw) => { lamp(x, z, rot); const q = new V3(0, 5.4, 1.45).applyMatrix4(base); lights.push([q.x, q.y, q.z, pw || 260, "#FFCF8E"]); box("warm", 0, 5.47, 1.45, .2, .04, .5); };
const post = (x, z, rot, h, w, tall, bg, fg, text, y0) => { place(x, z, rot, .15); for (const s of [-1, 1]) box("metal", s * (w / 2 - .15), h / 2, 0, .1, h, .1); box("matte", 0, h, 0, w + .1, tall + .1, .08, 0xf4f5f3); sign(text, w, tall, bg, fg, 0, h, .05, 0, "Arial,sans-serif"); };

// ----- Module 1: the DMV office -----
SCENES["1"] = () => { field(); road(7.2, { lines: [...YY, [-4.9, WHITE], [4.9, WHITE]] });
  // a wide, low office with big windows and a covered door
  const W0 = 26, D0 = 13, Z = -13.4; place(0, Z, 0, .15);
  box("brick", 0, 2.3, -D0 / 2, W0, 4.6, D0, 0xc8a27c); box("matte", 0, .3, -D0 / 2, W0 + .1, .6, D0 + .1, 0x8b8a86); box("matte", 0, 4.75, -D0 / 2, W0 + .7, .36, D0 + .7, 0x2f5d7c); box("matte", 0, 4.98, -D0 / 2, W0 + .5, .16, D0 + .5, 0xf4f9ff);
  for (const x of [-10.8, -7.7, -4.6, 5.6, 8.7, 11.2]) win(x, 2.2, 0, x > 11 ? 1.6 : 2.3, 2.2, 0, 1, 0xf0ece2);
  for (const s of [-1, 1]) for (const k of [2.5, 6.5, 10.5]) win(s * W0 / 2, 2.2, -k, 1.8, 2, s, k < 5, 0xf0ece2);
  box("matte", .4, 1.6, .06, 3.5, 3.1, .12, 0x2f5d7c); for (const s of [-1, 1]) { box("warm", .4 + s * .82, 1.6, .13, 1.4, 2.6, .05); box("metal", .4 + s * .16, 1.45, .2, .06, .6, .08); box("matte", .4 + s * .82, 1.05, .165, 1.4, .1, .03, 0xf0ece2); }
  box("matte", .4, 3.55, 1.5, 6, .3, 3.2, 0xf0ece2); box("matte", .4, 3.76, 1.5, 5.9, .14, 3.1, 0xf4f9ff); for (const s of [-1, 1]) { box("brick", .4 + s * 2.6, 1.7, 2.7, .55, 3.4, .55, 0xc8a27c); }
  box("matte", .4, 4.42, 2.7, 5.2, 1.15, .22, 0x2f5d7c); sign("DMV OFFICE", 4.9, .95, "#2f5d7c", "#ffffff", .4, 4.42, 2.82, 0, "Arial,sans-serif"); lights.push([.4, 3.1, Z + 1.5, 30, "#FFD9A0"]);
  box("slab", .4, .03, 3.2, 4.4, .06, 6.4, 0xffffff); box("metal", -8, 5.6, -5, 2, 1, 1.4); box("metal", 7, 5.5, -7, 1.6, .8, 1.6);
  for (const [t, y, bg] of [["LICENSES", 1.52, "#1d6b46"], ["DRIVE TESTS", 1.02, "#2f5d7c"]]) { place(5.9, -9.9, -.18, .15); box("matte", 0, y, 0, 1.95, .44, .08, 0xf4f5f3); sign(t, 1.85, .36, bg, "#ffffff", 0, y, .045, 0, "Arial,sans-serif"); for (const s of [-1, 1]) box("metal", s * .8, .9, -.05, .07, 1.8, .07); }
  bench(-3.6, -12.2, 0); bench(-6.6, -12.2, 0);
  who("green", 1.5, -11.2, "N"); who("plum", 2.3, -10.4, "N"); who("blue", -.6, -9, .5); who("kid", -1.4, -8.9, "N"); who("cane", -8.9, -9, "E"); who("bag", 9.6, -9.1, "W");
  auto("white", -1.8, -6.1, "W"); auto("red", 10.6, -6.1, "W"); auto("blue", 5.4, 2.6, "E"); auto("green", -12.8, -2.4, "W");
  shop(25, -12.9, 0, 12, 11, 1, "brick", 0x9c4a3c, "PHOTO SHOP", 0x2d6a4f, 1); shop(-25.5, -12.9, 0, 12, 11, 1, "boards", 0x9fb7c4, "TIRE SHOP", 0x2f5d7c, 1); house(41, -14.5, 0, 9, 8, 0xe2cfa6, 0x2f5d7c); house(-41, -14.5, 0, 9, 8, 0xd2dbc9, 0x9b2f2f);
  for (const x of [-17.6, 17.6, 36]) lamp(x, -7.9, 0); for (const x of [-14.5, 14.5, 16.4, -16]) pine(x, -14 - Math.abs(x) % 3, mix(1, 1.3)); banks(-60, 60, -7.75, [[-1.5, 2.6]]); banks(-60, 60, 7.8); for (const x of [-12.2, -9.4, 12.4]) bank(x, -11.6, .8);
  hill(-60, -120, 90, 30, 90); hill(40, -140, 110, 38, 110); for (let i = 0; i < 40; i++) pine(mix(-70, 70), mix(-34, -50), mix(1.3, 2.1));
  return { cam: [-12, 8.6, 21], look: [.6, 1.7, -8.5], fov: 33, lights }; };
SCENES["1-story"] = () => { field(); road(5.6, { lines: YY });
  shop(-1.5, -10.9, 0, 12, 11, 1, "brick", 0xb0563f, "THE EARLY LOAF", 0x8c2f28, 1); shop(-14.6, -10.9, 0, 11, 11, 1, "boards", 0x8fa88f, "BOOK SWAP", 0x355f4a, 0); shop(11.6, -10.9, 0, 11, 11, 2, "brick", 0xc79a6b, "SHOE REPAIR", 0x3f6b4a, 0); shop(24.2, -10.9, 0, 11, 11, 1, "boards", 0x9fb7c4, "TOYS", 0x2f5d7c, 0); house(-28, -12.5, 0, 9, 8, 0xd9dfe2, 0x355f4a);
  for (const x of [-4.6, 1.6]) { lights.push([x, 2.2, -9.3, 130, "#FFB968"]); } lights.push([-1.5, 3.1, -9.6, 40, "#FFC98A"]);
  // bread racks and a bread sign in front of the window
  place(2.9, -8.5, -.25, .15); for (const s of [-1, 1]) box("matte", 0, .55, s * .2, .75, 1.05, .05, 0x6b4a2e, s * .32); sign("FRESH BREAD", .62, .3, "#6b4a2e", "#f6e6c0", 0, .74, .3, 0); 
  place(-1.5, -10.9, 0, .28); for (const s of [-1, 1]) for (const y of [1.25, 1.95]) { box("matte", s * 3.1, y, .1, 4.5, .06, .3, 0x6b4a2e); for (let i = 0; i < 9; i++) put("matte", new THREE.SphereGeometry(1, 12, 8), s * 3.1 - 2 + i * .5, y + .14, .14, 0, 0, 0, i % 3 ? 0xb9763a : 0xd9a45c, [.2, .13, .13]); }
  auto("red", -.8, -4.35, "W"); who("green", -3.3, -8.6, "N"); who("bag", 5.9, -7.6, "W");
  glowlamp(-8, -6.2, 0); glowlamp(6.6, -6.2, 0); glowlamp(20, -6.2, 0); lamp(-22, -6.2, 0); banks(-60, 60, -6.05, [[-4.3, -2.1]]); banks(-60, 60, 6.1);
  for (const [x, z, s] of [[-21.5, -13, 1.2], [18, -12, .9], [-34, -13, 1.3], [32, -14, 1.5]]) pine(x, z, s); hill(-50, -120, 90, 30, 80); hill(50, -140, 110, 38, 90); for (let i = 0; i < 30; i++) pine(mix(-60, 60), mix(-32, -46), mix(1.3, 2.1));
  return { cam: [-7.4, 5.2, 15.5], look: [1.1, 2.5, -8], fov: 33, night: true, sky: ["#C98A6A", "#4C5C8C", "#16244C"], lights }; };
// ----- a road that bends and climbs away from the camera: x = fx(z), y = fy(z) -----
function windy(fx, fy, half, z0, z1, o) { o = o || {}; const strip = (a, b, up, mat, col, dash) => { const p = [], c = [], idx = [], k = new THREE.Color(col); let n = 0; const st = .5;
    for (let z = z0; z > z1; z -= st) { if (dash && Math.floor((z0 - z) / 3) % 3) continue; for (const q of [z, z - st]) for (const s of [a, b]) { p.push(fx(q) + s, fy(q) + up, q); c.push(k.r, k.g, k.b); } idx.push(n, n + 1, n + 2, n + 1, n + 3, n + 2); n += 4; }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); g.setIndex(idx); g.computeVertexNormals(); scene.add(new THREE.Mesh(g, mat)); };
  const flat = std({ vertexColors: true, side: THREE.DoubleSide, roughness: .95 }); strip(-half, half, 0, flat, 0x4d555b);
  for (const s of [-.13, .13]) strip(s - .06, s + .06, .02, flat, YEL); for (const s of [-1, 1]) strip(s * (half - .35) - .06, s * (half - .35) + .06, .02, flat, WHITE);
  const R = o.right == null ? .62 : o.right, L = o.left == null ? -.34 : o.left, H = (x, z) => { const d = x - fx(z), a = Math.abs(d) - half - 1, y = fy(z); if (a <= 0) return y - .05; const w = Math.sin(x * .31 + z * .17) * .5 + Math.sin(x * .11 - z * .23) * .9, b = Math.min(1, a / 7); return y - .05 + (d > 0 ? R : L) * Math.min(a, o.cap || 60) * b + w * b; };
  const p = [], c = [], idx = [], NX = 150, NZ = 150, X0 = -110, X1 = 110, sx = u => { const v = u * 2 - 1; return Math.sign(v) * Math.pow(Math.abs(v), 1.7) * 110; };
  for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) { const z = z0 + 6 + (z1 - z0 - 6) * j / NZ, x = fx(z) + sx(i / NX); p.push(x, H(x, z), z); c.push(.955, .975, 1); if (i < NX && j < NZ) { const a = j * (NX + 1) + i; idx.push(a, a + 1, a + NX + 1, a + 1, a + NX + 2, a + NX + 1); } }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); g.setIndex(idx); g.computeVertexNormals(); scene.add(new THREE.Mesh(g, flat)); return H; }
function rock(x, y, z, r) { const g = new THREE.SphereGeometry(1, 7, 5), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const q = 1 + Math.sin(p.getX(i) * 5 + x) * .16 + Math.cos(p.getZ(i) * 6 + z) * .16; p.setXYZ(i, p.getX(i) * q, p.getY(i) * q, p.getZ(i) * q); } g.computeVertexNormals(); place(0, 0); put("matte", g, x, y, z, 0, mix(0, 3), 0, [0x7d7f82, 0x8d8a85, 0x6f7478][Math.floor(rnd() * 3)], [r, r * mix(.7, 1.1), r * .9]); }

// ----- Module 2: lights at dusk, and the mountain road -----
// lit windows for house(): call right after it with the same w and d
const litHouse = (w, d) => { for (const [x, y, ww, h] of [[-w * .3, 1.9, 1.24, 1.44], [w * .3, 1.9, 1.24, 1.44], [0, 4.4, .94, 1.04]]) box("warm", x, y, .055, ww, h, .03); for (const s of [-1, 1]) for (const k of [.3, .7]) box("warm", s * (w / 2 + .055), 1.9, -d * k, .03, 1.44, 1.14); };
const beams = (x, z, f, pw) => { const d = f === "W" ? -1 : 1; for (const s of [-.62, .62]) { lights.push([x + d * 2.25, .68, z + s, pw || 1500, "#FFF0CF", "spot", x + d * 22, -.6, z + s, 34]); place(0, 0); put("warm", new THREE.SphereGeometry(1, 14, 10), x + d * 2.16, .68, z + s, 0, 0, 0, 0xffffff, [.06, .16, .2]); } };
SCENES["2"] = () => { field(); road(4.4, { walks: false, lines: [...YY, [-3.9, WHITE], [3.9, WHITE]] });
  auto("red", 3, -2.1, "W"); beams(3, -2.1, "W"); auto("white", 27, -2.1, "W"); beams(27, -2.1, "W"); auto("pickup", 62, -2.1, "W"); beams(62, -2.1, "W"); auto("blue", 13, 2.1, "E"); beams(13, 2.1, "E");
  house(17, -13.5, -.25, 10, 8, 0xe2cfa6, 0x9b2f2f); litHouse(10, 8); house(43, -17, -.2, 9, 8, 0xb8604c, 0x355f4a); litHouse(9, 8);
  for (const q of [-1, 1]) { place(0, 0); for (let x = -40; x < 120; x += 2.6) { box("matte", x, .6, q * 8.2, .13, 1.25, .13, 0x7a5a3c); } for (const y of [.55, .98]) box("matte", 40, y, q * 8.2, 160, .1, .06, 0x8b6846); }
  banks(-30, 110, -5.4, [[15, 19]]); banks(-30, 110, 5.4); for (const [x, z, s] of [[4, -16, 1.5], [25, -13, 1.7], [28.5, -11, 1.1], [-4, -13, 1.6], [33, 12, 1.6], [24, 13.5, 1.9], [46, 12, 1.7]]) pine(x, z, s);
  hill(120, -130, 100, 34, 110); hill(190, 20, 90, 30, 90); hill(140, 110, 90, 26, 60); for (let i = 0; i < 50; i++) pine(mix(40, 130), mix(-34, -52), mix(1.3, 2.2)); for (let i = 0; i < 30; i++) pine(mix(50, 130), mix(22, 44), mix(1.3, 2.2));
  lights.push([17, 2.4, -8.6, 60, "#FFC27A"]);
  return { cam: [-15, 4.6, 7.5], look: [12, 1.5, -2.6], fov: 32, night: true, fill: 1.15, sun: .5, sky: ["#F0A878", "#8C8BB8", "#38508A"], lights }; };
SCENES["2-story"] = () => { const fx = z => { const t = -z; return 11 * Math.sin(t / 27) * Math.min(1, t / 30 + .15); }, fy = z => { const t = Math.max(0, -z); return t * .085 + t * t * .00012; };
  const H = windy(fx, fy, 3.5, 34, -210, {}); const ang = z => Math.atan2(-(fx(z - .5) - fx(z + .5)), 1), zc = -5, c = auto("me", fx(zc) + 1.9, zc, ang(zc), fy(zc) + .02); c.rotation.order = "YXZ"; c.rotation.x = Math.atan((fy(zc - 1) - fy(zc + 1)) / 2);
  place(0, 0); for (let z = 30; z > -190; z -= mix(1.1, 1.8)) for (const s of [-1, 1]) { const x = fx(z) + s * 4.5; bank(x, z, mix(.5, .85), fy(z) + .05); }
  for (let z = 26; z > -190; z -= 6) { const x = fx(z) - 4.1; place(0, 0); box("matte", x, fy(z) + .6, z, .12, 1.2, .12, 0x5c4632); box("matte", x, fy(z) + 1.08, z, .13, .16, .13, 0xf4a02a); }
  for (let i = 0; i < 46; i++) { const z = mix(24, -170), x = fx(z) + mix(6, 13); { const r = mix(.4, 1.5); rock(x, H(x, z) - r * .25, z, r); }; }
  for (let i = 0; i < 330; i++) { const z = mix(16, -200), s = rnd() < .55 ? 1 : -1, x = fx(z) + s * (s > 0 ? mix(9, 70) : mix(9, 80)); if (z > -2 && Math.abs(x) < 16) continue; pine(x, z, mix(1.2, 2.6), H(x, z) - .2); }
  hill(-120, -330, 130, 90, 60); hill(60, -380, 170, 130, 60);
  return { cam: [-2.6, 5.4, 15], look: [2.4, 3.4, -22], fov: 38, lights: [] }; };
