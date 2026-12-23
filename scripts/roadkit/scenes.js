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

// ----- Module 3: painted lines, and the tractor -----
function bikeRider(x, z, f, col) { place(x, z, FACES[f], .02); for (const s of [-.52, .52]) { put("matte", new THREE.CylinderGeometry(.34, .34, .05, 22), 0, .34, s, 0, 0, PI / 2, 0x15181b); put("matte", new THREE.CylinderGeometry(.29, .29, .056, 22), 0, .34, s, 0, 0, PI / 2, 0xaab2b6); }
  box("matte", 0, .62, .05, .05, .06, .75, col); box("matte", 0, .5, -.3, .05, .5, .05, col, .35); box("matte", 0, .55, .28, .05, .55, .05, col, .25); box("matte", 0, .98, -.42, .5, .04, .04, 0x15181b); box("matte", 0, .86, .3, .16, .06, .26, 0x15181b);
  for (const s of [-1, 1]) { box("matte", s * .11, .68, .1, .13, .16, .46, 0x2c3a4a, .25); box("matte", s * .11, .42, -.08, .12, .46, .13, 0x2c3a4a); box("matte", s * .2, 1.16, -.2, .1, .1, .5, col, -.45); } box("matte", 0, 1.18, .12, .4, .58, .26, col, -.38); put("matte", new THREE.SphereGeometry(1, 14, 10), 0, 1.64, -.06, 0, 0, 0, 0xd9a07a, [.13, .15, .14]); put("matte", new THREE.SphereGeometry(1, 14, 8), 0, 1.72, -.05, 0, 0, 0, 0xf4f5f3, [.16, .11, .19]); }
function tractor(x, z, f) { place(x, z, FACES[f], 0); const red = 0xb8261f, dk = 0x1b1f22, wh = (sx, y, zz, r, w) => { put("matte", new THREE.CylinderGeometry(r, r, w, 24), sx, y, zz, 0, 0, PI / 2, dk); put("matte", new THREE.CylinderGeometry(r * .55, r * .55, w + .04, 18), sx, y, zz, 0, 0, PI / 2, 0xe8c23a); for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283; put("matte", new THREE.BoxGeometry(w + .02, .1, .14), sx, y + Math.cos(a) * r, zz + Math.sin(a) * r, a, 0, 0, 0x2a2f33); } };
  for (const s of [-1, 1]) { wh(s * .95, .86, .9, .86, .5); wh(s * .8, .48, -1.35, .48, .32); box("matte", s * .95, 1.78, .9, .56, .1, 1.5, red); }
  box("matte", 0, 1.12, -1.05, .85, .72, 1.9, red); box("matte", 0, 1.1, -2.02, .75, .6, .06, dk); box("matte", 0, .8, 0, .7, .5, 2.4, dk); box("matte", 0, 1.35, .85, 1.3, .8, 1.3, red); box("glass", 0, 2.2, .75, 1.32, 1, 1.32); box("matte", 0, 2.76, .75, 1.55, .13, 1.6, red); box("matte", 0, 2.87, .75, 1.5, .1, 1.55, 0xf4f9ff); for (const a of [-1, 1]) for (const b of [-1, 1]) box("matte", a * .67, 2.2, .75 + b * .67, .08, 1.05, .08, red);
  cyl("metal", .3, 1.95, -1.3, .05, .06, 1, 0x9aa2a6); put("matte", new THREE.CylinderGeometry(.34, .34, .05, 3), 0, 1.36, 1.54, PI / 2, 0, 0, 0xff7a1a); for (const s of [-1, 1]) box("matte", s * .55, 1.55, 1.54, .16, .1, .05, 0xd02a2a); }
SCENES["3"] = () => { field(); const h = 9.1; road(h, { lines: [...YY, [-3.65, WHITE, [3, 6]], [3.65, WHITE, [3, 6]], [-7.15, WHITE], [7.15, WHITE]] });
  for (const s of [-1, 1]) ground(400, 1.8, 0, s * 8.12, .008, std({ color: 0x3f9a5b, roughness: .95 }));
  for (const s of [-1, 1]) for (let x = -38; x < 60; x += 16) { const X = x + (s > 0 ? 5 : 0); place(X, s * 8.12, s > 0 ? -PI / 2 : PI / 2, .02); for (const q of [-.42, .42]) { put("matte", new THREE.CylinderGeometry(.33, .33, .01, 22), 0, 0, q, 0, 0, 0, 0xf4f6f6); put("matte", new THREE.CylinderGeometry(.23, .23, .014, 22), 0, 0, q, 0, 0, 0, 0x3f9a5b); } box("matte", 0, .003, 0, .07, .012, .8, 0xf4f6f6); box("matte", .16, .003, -.12, .3, .012, .07, 0xf4f6f6); box("matte", .16, .003, .2, .3, .012, .07, 0xf4f6f6); }
  auto("red", -3, -1.95, "W"); auto("white", 13, -5.4, "W"); auto("gray", 30, -1.95, "W"); auto("me", -7, 5.4, "E"); auto("yellow", 8, 1.95, "E"); auto("pickup", 22, 5.4, "E"); auto("blue", 38, 1.95, "E"); bikeRider(4.6, -8.1, "W", 0x2a62b0); bikeRider(2.5, 8.1, "E", 0xb8261f);
  const Z = -14.6; shop(-13, Z, 0, 11, 11, 2, "brick", 0x9c4a3c, "MUSIC STORE", 0x2f5d7c, 1); shop(-.6, Z, 0, 11, 11, 1, "boards", 0xe0d7c4, "NOODLE BAR", 0x9b2f2f, 1, 1); shop(11.6, Z, 0, 11, 11, 2, "brick", 0xc79a6b, "BIKE SHOP", 0x2d6a4f, 1); shop(24, Z, 0, 11, 11, 1, "boards", 0x9fb7c4, "GARDEN SHOP", 0x355f4a, 1); shop(36.5, Z, 0, 11, 11, 2, "brick", 0xb87a55, "LAUNDRY", 0x274b66, 0); shop(-25.5, Z, 0, 11, 11, 1, "brick", 0xd0b58a, "PET SHOP", 0x6b3d2a, 1);
  who("green", -4.6, -11.4, "E"); who("plum", -3.7, -11.4, "W"); who("bag", 9, -11.6, "E"); who("blue", 15, -11.2, "W"); who("kid", 15.8, -11.3, "W"); who("cane", -15, -11.4, "E");
  for (const x of [-19.4, -7, 5.4, 17.8, 30.2]) lamp(x, -9.8, 0); for (const x of [-10, 2, 14, 27]) pine(x, 13, .95, .15); banks(-60, 60, 9.75, []);
  hill(-60, -130, 90, 30, 80); hill(60, -140, 110, 36, 90); for (let i = 0; i < 40; i++) pine(mix(-60, 80), mix(-32, -46), mix(1.4, 2.2));
  return { cam: [-21, 15, 20], look: [3.4, 0, -2.6], fov: 36, lights: [] }; };
SCENES["3-story"] = () => { field(); road(4.2, { walks: false, lines: [[-.15, YEL, [3, 6]], [.15, YEL], [-3.8, WHITE], [3.8, WHITE]] }); tractor(9, 2, "E"); auto("me", -.4, 2, "E");
  // a farm with a red barn
  place(31, -17, -.35, 0); box("boards", 0, 2.6, -6, 10, 5.2, 12, 0xa8352c); const g = new THREE.Shape(); g.moveTo(-5, 0); g.lineTo(5, 0); g.lineTo(3.4, 2.3); g.lineTo(0, 3.6); g.lineTo(-3.4, 2.3); put("boards", new THREE.ExtrudeGeometry(g, { depth: 12, bevelEnabled: false }), 0, 5.2, -12, 0, 0, 0, 0xa8352c);
  for (const s of [-1, 1]) { box("matte", s * 4.3, 6.42, -6, 2.95, .2, 12.8, 0xf4f9ff, 0, 0, -s * .963); box("matte", s * 1.72, 8.24, -6, 3.75, .2, 12.8, 0xf4f9ff, 0, 0, -s * .365); } box("matte", 0, 1.9, .05, 3.6, 3.8, .12, 0xf0ece2); box("matte", 0, 1.9, .1, 3.3, 3.5, .1, 0x8c2a22); for (const s of [-1, 1]) box("matte", 0, 1.9, .16, .16, 4.7, .05, 0xf0ece2, 0, 0, s * .74); box("matte", 0, 6.4, .06, 1.3, 1.3, .1, 0xf0ece2);
  place(22.6, -20, 0, 0); cyl("matte", 0, 4.5, 0, 1.7, 1.7, 9, 0xb9c2c7, 0, 0, 24); put("matte", new THREE.SphereGeometry(1.72, 24, 12), 0, 9, 0, 0, 0, 0, 0xf4f9ff); house(48, -15, -.2, 9, 8, 0xe2cfa6, 0x2f5d7c);
  for (const q of [-1, 1]) { place(0, 0); for (let x = -30; x < 110; x += 2.6) box("matte", x, .6, q * 8, .13, 1.25, .13, 0x7a5a3c); for (const y of [.55, .98]) box("matte", 40, y, q * 8, 140, .1, .06, 0x8b6846); }
  for (let i = 0; i < 9; i++) { const x = 16 + i % 3 * 3.2, z = 13 + Math.floor(i / 3) * 3.4; place(x, z, .3 * (i % 2), 0); put("matte", new THREE.CylinderGeometry(.85, .85, 1.3, 20), 0, .8, 0, 0, 0, PI / 2, 0xc9a55a); put("matte", new THREE.SphereGeometry(1, 14, 7), 0, 1.5, 0, 0, 0, 0, 0xf4f9ff, [.66, .2, .6]); }
  banks(-30, 110, -5.2); banks(-30, 110, 5.2); for (const [x, z, s] of [[-2, -14, 1.7], [4.5, -17, 1.4], [11, -13, 1.5], [41, -11.5, 1.2], [33, 14, 1.8], [40, 12, 1.5]]) pine(x, z, s);
  hill(120, -130, 100, 34, 110); hill(190, 20, 90, 30, 90); hill(10, -150, 80, 24, 70); for (let i = 0; i < 50; i++) pine(mix(20, 130), mix(-40, -56), mix(1.3, 2.2)); for (let i = 0; i < 24; i++) pine(mix(55, 130), mix(16, 44), mix(1.3, 2.2));
  return { cam: [-13.5, 6.2, 8.2], look: [9, 1.2, -2.2], fov: 34, lights: [] }; };

// ----- Module 4: painted curbs, and the on-ramp -----
const curbPaint = (x0, x1, z, col) => { place(0, 0); for (let x = x0; x < x1 - .01; x += (x1 - x0) / 3) box("matte", x + (x1 - x0) / 6, .082, z, (x1 - x0) / 3 - .03, .17, .19, col); };
function hydrant(x, z) { place(x, z, 0, .15); const c = 0xd9a11c; cyl("matte", 0, .06, 0, .22, .22, .12, c); cyl("matte", 0, .4, 0, .15, .16, .66, c); cyl("matte", 0, .74, 0, .2, .2, .07, c); put("matte", new THREE.SphereGeometry(.17, 16, 10), 0, .78, 0, 0, 0, 0, c); cyl("matte", 0, .97, 0, .05, .05, .09, 0x9b6f10); for (const s of [-1, 1]) cyl("matte", s * .2, .55, 0, .075, .075, .16, 0x9b6f10, 0, PI / 2); cyl("matte", 0, .5, .2, .1, .1, .14, 0x9b6f10, PI / 2); }
function flat(pts, mat, y, col) { const s = new THREE.Shape(); pts.forEach(([x, z], i) => i ? s.lineTo(x, -z) : s.moveTo(x, -z)); place(0, 0); put(mat, new THREE.ShapeGeometry(s), 0, y, 0, -PI / 2, 0, 0, col); }
SCENES["4"] = () => { field(); const h = 6.2, e = -(h + .06); road(h, { lines: YY }); const Z = -11.6;
  shop(-13.4, Z, 0, 11, 11, 2, "brick", 0xb0563f, "THE REX THEATER", 0x8c2f28, 1); shop(-1.2, Z, 0, 11, 11, 1, "boards", 0xe0d7c4, "CAKE HOUSE", 0x2d6a4f, 1, 1); shop(11, Z, 0, 11, 11, 2, "brick", 0xc79a6b, "HARDWARE", 0x2f5d7c, 1); shop(23.4, Z, 0, 11, 11, 1, "brick", 0x9fb7c4, "TOYS", 0x9b2f2f, 1); shop(-26, Z, 0, 11, 11, 1, "boards", 0xd9c48f, "BARBER", 0x355f4a, 1); shop(36, Z, 0, 11, 11, 2, "brick", 0x9c4a3c, "BANK", 0x274b66, 0);
  curbPaint(-15.5, -8.6, e, 0xf6f8f7); curbPaint(-6.6, .2, e, 0x2f9e57); curbPaint(2.4, 7.6, e, 0xd02a2a); curbPaint(9.8, 17, e, 0xf0b22a); hydrant(5, -7);
  auto("white", -13.6, -4.95, "W"); auto("me", -3.2, -4.95, "W"); auto("pickup", 13.2, -4.95, "W"); auto("red", 12.5, 2.1, "E"); auto("gray", 27, -4.95, "W");
  place(16.9, -7.5, 0, .15); for (const [x, y, zz, w] of [[0, .3, 0, .6], [.05, .78, 0, .5], [.75, .25, .1, .5]]) { box("matte", x, y, zz, w, w * .85, w, 0xb98a55); box("matte", x, y + w * .43, zz, w * .16, .01, w, 0xe0c79a); }
  who("kid", -11.3, -8.4, "N"); who("plum", -12.3, -8.5, "N"); who("cane", -5.6, -8.6, "E"); who("bag", 3, -8.7, "W"); who("blue", 15.7, -7.6, "E"); who("green", 9.3, -8.7, "W");
  post(-.9, -6.9, 0, 2.05, .62, .8, "#ffffff", "#1d6b46", "30 MIN"); for (const x of [-7.9, 8.8, 20.4]) lamp(x, -6.8, 0); banks(-60, 60, 6.75, []); pine(-16, 10, 1, .1);
  hill(-60, -130, 90, 30, 80); hill(50, -140, 110, 38, 90); for (let i = 0; i < 30; i++) pine(mix(-60, 60), mix(-34, -46), mix(1.4, 2.2));
  return { cam: [-3.5, 5.6, 7.6], look: [1.2, .75, -7], fov: 45, lights: [] }; };
SCENES["4-story"] = () => { field(); const h = 5; road(h, { walks: false, lines: [[-4.4, YEL], [0, WHITE, [3, 6]]] }); road(h, { z: -19, walks: false, lines: [[4.4, YEL], [-4.4, WHITE], [0, WHITE, [3, 6]]] });
  // the ramp comes in from the lower left and becomes a third lane
  const c = x => x < 0 ? 6.9 + x * x * .0075 : 6.9, P = [], Q = [], L1 = [], L2 = []; for (let x = -52; x <= 70; x += 2) { P.push([x, c(x) + 2.4]); Q.unshift([x, c(x) - 2.6]); L1.push([x, c(x) + 1.9]); L2.push([x, c(x) - 2]); }
  flat([...P, [96, 5], ...Q], "road", .006); const band = (l, col) => { for (let i = 1; i < l.length; i++) { const [a, b] = l[i - 1], [x, z] = l[i]; flat([[a, b - .07], [x, z - .07], [x, z + .07], [a, b + .07]], "matte", .012, col); } }; band(L1, WHITE); band(L2.filter(([x]) => x <= -8), YEL); place(0, 0);
  line(-103, 4.4, 194, .14, WHITE); line(150, 4.4, 110, .14, WHITE); for (let x = -4; x < 78; x += 4) line(x, 4.4, 2, .16, WHITE);
  const ang = x => FACES.E - Math.atan((c(x + .5) - c(x - .5))); auto("me", -14, c(-14), ang(-14));
  auto("yellow", -17, 2.1, "E"); auto("pickup", 7, 2.1, "E"); auto("blue", -4, -2.3, "E"); auto("gray", 24, -2.3, "E"); auto("red", 42, 2.1, "E"); auto("white", -6, -16.8, "W"); auto("green", 13, -21.2, "W"); auto("blue", 30, -16.8, "W");
  // truck far ahead
  place(23, 2.1, FACES.E, 0); box("matte", 0, 2.2, 1.4, 2.4, 2.7, 7.4, 0xf0ece2); box("matte", 0, 3.6, 1.4, 2.4, .1, 7.4, 0xf4f9ff); box("matte", 0, .7, 1, 2.2, .3, 8, 0x22272b); box("matte", 0, 1.5, -3.6, 2.3, 2, 2, 0x2f5d7c); for (const s of [-1, 1]) for (const z of [-3.5, 2.6, 4]) { cyl("matte", s * 1.02, .48, z, .48, .48, .34, 0x15181b, 0, PI / 2, 22); } for (const s of [-1, 1]) box("matte", s * .95, .95, 5.12, .3, .18, .05, 0xd02a2a);
  // rail between the two directions, and a green sign over the road
  place(0, 0); for (const z of [-7.4, -11.6]) { for (let x = -60; x < 130; x += 3) box("metal", x, .4, z, .1, .8, .1); box("metal", 35, .68, z, 190, .28, .06); }
  place(37, 0, -PI / 2, 0); for (const x of [-7, 11.4]) box("metal", x, 3.4, 0, .28, 6.8, .28); box("metal", 2.2, 6.8, 0, 18.8, .24, .24); box("metal", 2.2, 5.7, 0, 18.8, .16, .16); box("matte", 0, 6.1, .2, 7.4, 2.3, .1, 0xf4f5f3); sign("PINE HILL  5 MILES", 7.1, 2, "#1d6b46", "#ffffff", 0, 6.1, .27, 0, "Arial,sans-serif");
  for (let x = -40; x < 60; x += 1.7) if (x < -24 || x > -100) bank(x, c(x) + 3.4, mix(.4, .75)); banks(-40, 120, -9.5); for (let x = -50; x < -16; x += 1.8) { const z = (c(x) - 2.6 + 5) / 2; if (z > 6.4) bank(x, z, .7); }
  for (const [x, z, s] of [[-2, 15.5, 1.5], [7, 18, 1.8], [16, 14.5, 1.4], [30, 16, 1.7], [44, 14, 1.6], [-36, 9.4, 1]]) pine(x, z, s); for (let i = 0; i < 50; i++) pine(mix(-40, 130), mix(-29, -52), mix(1.3, 2.4)); for (let i = 0; i < 24; i++) pine(mix(20, 130), mix(18, 46), mix(1.3, 2.2));
  hill(110, -120, 100, 36, 110); hill(200, 20, 90, 32, 90); hill(-20, -150, 90, 28, 70);
  return { cam: [-31, 8.6, 17.5], look: [2, .6, 1], fov: 36, lights: [] }; };
// ---- big vehicles (models face north, 1 unit = 1 m) ----
const wheels = (xs, zs, r) => { for (const s of xs) for (const z of zs) { cyl("matte", s, r, z, r, r, .32, 0x15181b, 0, PI / 2, 24); cyl("metal", s + Math.sign(s) * .15, r, z, r * .52, r * .52, .06, 0xb9c0c4, 0, PI / 2, 20); } };
const hauler = (x, z, f, col, len, y) => { place(x, z, FACES[f] ?? f, y || 0); const L = len || 6.4, b = L / 2 + .3;
  box("matte", 0, 2.25, b - 1.4, 2.4, 2.6, L, 0xf1ede3); box("matte", 0, 3.6, b - 1.4, 2.46, .1, L + .06, 0xdfe6ea); for (const s of [-1, 1]) { box("matte", s * 1.215, 2.3, b - 1.4, .02, .5, L - .8, col); for (let i = 0; i < 5; i++) box("matte", s * 1.21, 2.25, b - 1.4 - L / 2 + .4 + i * (L - .8) / 4, .03, 2.5, .05, 0xd4d0c6); }
  box("matte", 0, .72, b - 2.2, 2.1, .3, L + 2.2, 0x22272b); const c = b - 1.4 - L / 2 - 1.15; box("matte", 0, 1.35, c, 2.25, 1.3, 2.05, col); box("matte", 0, 2.35, c + .2, 2.2, .85, 1.6, col); box("glass", 0, 2.33, c - .62, 1.98, .72, .05, 0x1d2c38, -.12); for (const s of [-1, 1]) { box("glass", s * 1.105, 2.33, c + .05, .03, .64, 1, 0x1d2c38); box("matte", s * 1.38, 2.2, c - .7, .16, .62, .12, 0x22272b); box("warm", s * .82, 1.08, c - 1.04, .34, .2, .04, 0xfff3d0); box("matte", s * .98, .95, b - 1.4 + L / 2 + .02, .22, .34, .04, 0xd62b2b); }
  box("matte", 0, .78, c - 1.05, 2.2, .26, .12, 0x2b3136); box("matte", 0, 1.35, c - 1.04, 1.1, .4, .04, 0x2b3136); box("matte", 0, 2.25, b - 1.4 + L / 2 + .02, .04, 2.4, .04, 0x9aa0a2);
  wheels([-1.02, 1.02], [c - .1, b - 1.4 + L / 2 - 1.1, b - 1.4 + L / 2 - 2.15], .48); };
const cityBus = (x, z, f, col, y) => { place(x, z, FACES[f] ?? f, y || 0); const L = 9.6; box("matte", 0, 1.15, 0, 2.5, 1.45, L, col); box("matte", 0, 2.35, 0, 2.44, 1.15, L - .1, 0xf3f0e6); box("matte", 0, 2.98, 0, 2.5, .22, L, col); box("matte", 0, 3.12, 0, 2.3, .1, L - .5, 0xf2f7fb); box("matte", 0, .42, 0, 2.52, .14, L + .02, 0x22272b);
  for (const s of [-1, 1]) for (let i = 0; i < 6; i++) box("glass", s * 1.225, 2.32, -3.75 + i * 1.5, .03, .86, 1.25, 0x22333f);
  for (const zz of [-3.75, .75]) { box("matte", 1.26, 1.62, zz, .03, 2.2, 1.16, 0x2b3136); for (const q of [-.28, .28]) box("glass", 1.28, 1.65, zz + q, .03, 1.95, .46, 0x31485a); }
  box("glass", 0, 2.2, -L / 2 - .02, 2.2, 1.2, .04, 0x1d2c38); sign("12 LAKESIDE", 1.9, .34, "#15181b", "#ffb547", 0, 2.98, -L / 2 - .03, PI, "Arial,sans-serif"); for (const s of [-1, 1]) { box("warm", s * .9, .85, -L / 2 - .02, .36, .22, .04, 0xfff3d0); box("matte", s * 1.05, 1.1, L / 2 + .02, .2, .4, .04, 0xd62b2b); box("matte", s * 1.42, 2.2, -L / 2 - .1, .14, .56, .16, 0x22272b); } box("glass", 0, 2.3, L / 2 + .01, 1.9, .8, .04, 0x1d2c38); wheels([-1.1, 1.1], [-2.6, 2.7], .5); };
const motoRider = (x, z, f, col) => { place(x, z, FACES[f] ?? f, 0); for (const w of [-.72, .72]) { cyl("matte", 0, .32, w, .32, .32, .15, 0x15181b, 0, PI / 2, 24); cyl("metal", 0, .32, w, .19, .19, .17, 0xc6ccd0, 0, PI / 2, 20); }
  box("matte", 0, .5, 0, .3, .36, .62, 0x2b3136); box("matte", 0, .8, -.2, .32, .26, .56, col); box("matte", 0, .78, .36, .28, .12, .66, 0x15181b); box("matte", 0, .74, .74, .2, .1, .26, col); box("metal", 0, .66, -.62, .08, .8, .08, 0xaab0b4, -.36); box("metal", 0, 1.06, -.46, .74, .05, .05, 0x3a4146); box("warm", 0, .86, -.74, .2, .2, .08, 0xfff3d0); box("matte", 0, .72, .9, .16, .08, .04, 0xd62b2b); cyl("metal", .2, .36, .5, .06, .07, .8, 0xc6ccd0, PI / 2, 0, 14);
  for (const s of [-1, 1]) { box("matte", s * .2, .72, .02, .15, .17, .52, 0x26394d, .15); box("matte", s * .22, .46, -.16, .14, .5, .15, 0x26394d, -.3); box("matte", s * .3, 1.22, -.16, .13, .13, .56, 0x7b3f2c, .5); } box("matte", 0, 1.18, .16, .42, .62, .28, 0x7b3f2c, -.22); cyl("matte", 0, 1.64, .04, .17, .17, .24, 0xf2f2ee, 0, 0, 22); put("matte", new THREE.SphereGeometry(.17, 22, 14), 0, 1.76, .04, 0, 0, 0, 0xf2f2ee); box("glass", 0, 1.66, -.1, .26, .13, .1, 0x1d2c38); };
SCENES["6"] = () => { ground(420, 420, 0, 0, -.06, M.snow); const h = 6.4; road(h, { lines: [...YY, [-3.3, WHITE, [3, 5]], [3.3, WHITE, [3, 5]]] });
  shop(-19, -15.2, 0, 10, 7, 3, "brick", 0x9c4a35, "MARKET", 0xc23b3b, 1); shop(-8, -15.4, 0, 10, 7, 2, "boards", 0xe6dcc2, "BAKERY", 0x2f7d5b, 1); shop(3, -15.2, 0, 10, 7, 3, "brick", 0xb5793f, "MUSIC", 0x2e5f8f, 1); shop(14, -15.4, 0, 10, 7, 2, "boards", 0x7d8d96, "SHOES", 0xc23b3b, 1); shop(25, -15.2, 0, 10, 7, 3, "brick", 0x9c4a35, "DELI", 0x2f7d5b, 1);
  cityBus(-7.6, -4.9, "W", 0x2f7d8f); hauler(9.6, -1.75, "W", 0xc9622e, 6.2); auto("white", 21, -4.9, "W");
  auto("me", -8, 1.7, "E"); motoRider(1.6, 1.7, "E", 0xb3282d); bikeRider(2.6, 5.5, "E", 0x2f9e57); auto("yellow", 13, 1.7, "E"); auto("blue", -19, 1.7, "E");
  who("bag", -11.4, -8.4, "S"); who("kid", -12.5, -8.5, "S"); who("plum", 4.6, -9, "E"); who("green", 15.5, -8.8, "W"); who("blue", 1, -9.2, "W");
  for (const x of [-14.5, -1.8, 11, 24]) lamp(x, -8, 0); banks(-40, 60, 8.6, []); for (let i = 0; i < 26; i++) pine(mix(-50, 60), mix(-30, -44), mix(1.4, 2.2)); hill(-50, -130, 90, 30, 80); hill(60, -140, 110, 38, 90);
  return { cam: [-6.6, 5.6, 14.4], look: [.2, 1.1, -3], fov: 43, lights: [] }; };
SCENES["6-story"] = () => { field(); const h = 5; road(h, { walks: false, lines: [[-4.4, YEL], [4.4, WHITE], [0, WHITE, [3, 6]]] }); road(h, { z: -19, walks: false, lines: [[4.4, YEL], [-4.4, WHITE], [0, WHITE, [3, 6]]] });
  ground(420, 3.6, 88, 6.4, .004, M.road);
  auto("me", -9, 2.2, "E"); beams(-9, 2.2, "E", 1500); auto("blue", -33, -2.2, "E"); hauler(33, 2.2, "E", 0x2f5d7c, 8); auto("white", 6, -16.8, "W"); beams(6, -16.8, "W", 700); auto("green", 28, -21.2, "W"); beams(28, -21.2, "W", 700);
  // tow truck on the shoulder, bed at the back, small car on the bed
  place(12.5, 6.9, FACES.E, 0); box("matte", 0, .8, .8, 2.1, .3, 7.2, 0x22272b); box("matte", 0, 1.4, -2.5, 2.2, 1.2, 2, 0xf0ece2); box("matte", 0, 2.3, -2.3, 2.1, .75, 1.5, 0xf0ece2); box("glass", 0, 2.28, -3.08, 1.9, .62, .05, 0x1d2c38, -.12); for (const s of [-1, 1]) box("glass", s * 1.06, 2.28, -2.35, .03, .56, .95, 0x1d2c38);
  box("matte", 0, 1.05, 1.9, 2.3, .16, 5.6, 0xc9622e); for (const s of [-1, 1]) box("matte", s * 1.13, 1.2, 1.9, .06, .16, 5.6, 0xc9622e); wheels([-1, 1], [-2.5, 2.2, 3.3], .46);
  box("matte", 0, 2.74, -2.2, 1.7, .08, .3, 0x22272b); for (const s of [-1, 1]) box("warm", s * .56, 2.88, -2.2, .5, .22, .26, 0xffa21a); for (const s of [-1, 1]) box("warm", s * .9, .95, 4.72, .3, .18, .05, 0xffa21a);
  auto("red", 10.6, 6.9, "E", 1.12); lights.push([14.7, 3.8, 5.4, 700, "#ffa21a"], [4.6, 3.2, 8, 420, "#ffa21a"], [7, 1.2, 6.4, 90, "#ffa21a"]);
  // the worker in a bright vest
  who("green", 6.6, 7.4, "E"); place(6.6, 7.4, FACES.E, 0); box("matte", 0, 1.16, 0, .5, .46, .34, 0xd8f03a); box("matte", 0, 1.16, 0, .515, .08, .355, 0xf4f5f3);
  for (const [x, z] of [[3.2, 5.6], [1, 5.9], [-1.4, 6.3]]) { place(x, z, 0, 0); cyl("matte", 0, .36, 0, .04, .2, .68, 0xff6a1f); cyl("matte", 0, .4, 0, .09, .13, .16, 0xf6f8f7); box("matte", 0, .03, 0, .46, .06, .46, 0xff6a1f); }
  place(0, 0); for (const z of [-7.4, -11.6]) { for (let x = -60; x < 130; x += 3) box("metal", x, .4, z, .1, .8, .1); box("metal", 35, .68, z, 190, .28, .06); } banks(-50, 120, -9.5); banks(-50, 120, 9.4);
  for (const [x, z, s] of [[-2, 14, 1.5], [6, 17, 1.9], [17, 13.5, 1.5], [27, 15, 1.8], [40, 13, 1.6], [54, 15, 1.7]]) pine(x, z, s); for (let i = 0; i < 50; i++) pine(mix(-40, 130), mix(-29, -52), mix(1.3, 2.4)); for (let i = 0; i < 26; i++) pine(mix(10, 130), mix(18, 46), mix(1.3, 2.2)); hill(110, -120, 100, 36, 110); hill(200, 20, 90, 32, 90); hill(-20, -150, 90, 28, 70);
  return { cam: [-20.5, 4.6, 9.4], look: [3.4, 1, 2.6], fov: 36, night: true, fill: 1.7, sun: .9, sky: ["#F0A878", "#8C8BB8", "#38508A"], lights }; };
const schoolBus = (x, z, f, y) => { place(x, z, FACES[f] ?? f, y || 0); const L = 8.4, Y = 0xf2a81d; box("matte", 0, 1.55, .9, 2.4, 1.75, L - 1.8, Y); box("matte", 0, 2.65, .9, 2.3, .6, L - 1.9, Y); box("matte", 0, 2.98, .9, 2.1, .14, L - 2.1, 0xf4f9ff); box("matte", 0, 1.2, -3.35, 2.05, 1.05, 1.75, Y); box("matte", 0, .62, .1, 2.44, .16, L, 0x15181b);
  for (const s of [-1, 1]) { for (const yy of [1.1, 1.52]) box("matte", s * 1.205, yy, .9, .02, .07, L - 1.85, 0x15181b); for (let i = 0; i < 6; i++) box("glass", s * 1.195, 2.2, -1.45 + i * .98, .04, .62, .82, 0x22333f); }
  box("glass", 0, 2.2, -2.42, 2.0, .8, .05, 0x1d2c38); sign("SCHOOL BUS", 1.7, .3, "#f2a81d", "#15181b", 0, 2.82, -2.44, PI, "Arial,sans-serif"); sign("SCHOOL BUS", 1.7, .3, "#f2a81d", "#15181b", 0, 2.76, 4.22, 0, "Arial,sans-serif"); box("glass", 0, 2.12, 4.21, 1.7, .62, .04, 0x1d2c38);
  for (const s of [-1, 1]) { for (const zz of [-2.46, 4.23]) { box("matte", s * .98, 2.84, zz, .3, .3, .05, 0x15181b); put("warm", new THREE.SphereGeometry(.11, 16, 12), s * .98, 2.84, zz, 0, 0, 0, 0xff3a2a, [1, 1, .6]); } box("warm", s * .8, 1.15, -4.24, .26, .26, .05, 0xfff3d0); box("matte", s * .95, 1.0, 4.22, .22, .3, .05, 0xd62b2b); }
  box("matte", 0, .72, -4.26, 2.2, .26, .14, 0x15181b); box("matte", 0, 1.1, -4.24, 1.0, .42, .05, 0x2b3136); box("glass", 1.215, 1.68, -2.0, .03, 1.85, .72, 0x31485a);
  // stop arm on the driver's side
  box("metal", -1.45, 1.72, -1.3, .5, .05, .05, 0x3a4146); put("matte", new THREE.CylinderGeometry(.33, .33, .04, 8), -1.86, 1.72, -1.3, PI / 2, PI / 8, 0, 0xc4161c); sign("STOP", .5, .22, "#c4161c", "#ffffff", -1.86, 1.72, -1.275, 0, "Arial,sans-serif"); sign("STOP", .5, .22, "#c4161c", "#ffffff", -1.86, 1.72, -1.325, PI, "Arial,sans-serif"); wheels([-1.02, 1.02], [-3.1, 2.6], .5); };
SCENES["7"] = () => { ground(420, 420, 0, 0, -.06, M.snow); const h = 3.9; road(h, { lines: YY });
  // the school
  place(3, -17, 0, .1); box("brick", 0, 3, 0, 27, 6, 9, 0xa9523d); box("matte", 0, 6.1, 0, 27.6, .3, 9.6, 0xf1ede3); box("matte", 0, 6.32, 0, 27.4, .18, 9.4, 0xf4f9ff); for (const fy of [1.8, 4.5]) for (let i = -5; i <= 5; i++) if (Math.abs(i) > 1 || fy > 3) win(i * 2.35, fy, 4.52, 1.3, 1.5, 0, Math.abs(i * 7 + fy * 2) % 3 < 1.6); box("matte", 0, 1.6, 4.7, 5, 3.2, .5, 0xf1ede3); for (const s of [-.62, .62]) box("glass", s, 1.35, 4.97, 1.1, 2.4, .05, 0x2d4654); sign("PINE HILL SCHOOL", 4.7, .56, "#1d3d33", "#ffffff", 0, 2.92, 4.98, 0, "Georgia,serif");
  schoolBus(1.2, -1.95, "W"); auto("me", 13.4, -1.95, "W");
  who("kid", -4.9, -1.2, "S"); who("kid", -5.6, .6, "S"); who("plum", -7.4, 4.9, "E"); who("bag", 9.5, -5.3, "W"); who("blue", 15, -5.2, "W"); who("kid", 8.4, -5.4, "W"); who("cane", -11, -5.2, "E");
  for (const x of [-9.4, 7.2]) lamp(x, -5.1, 0); post(14, -5.4, -.5, 2.5, 1.1, 1.1, "#f7d21a", "#15181b", "SCHOOL"); for (const [x, z, s] of [[-13.5, -13, 1.5], [19.5, -13, 1.6], [23, -17, 1.9], [-17, -17, 1.9]]) pine(x, z, s, .1); banks(-50, 50, 6.1, [[-6, -3]]); for (let i = 0; i < 28; i++) pine(mix(-60, 60), mix(-30, -46), mix(1.4, 2.3)); hill(-60, -130, 90, 30, 80); hill(50, -140, 110, 38, 90);
  return { cam: [-12, 4.9, 11.2], look: [.2, 1.2, -3.2], fov: 40, lights: [[-1.6, 2.9, -.9, 20, "#ff3a2a"]] }; };
SCENES["7-story"] = () => { ground(420, 420, 0, 0, -.06, M.snow); const h = 3.6; road(h, { lines: YY });
  // tracks run north-south across the road at x = 14
  const tx = 14; place(0, 0); ground(4.4, 200, tx, 0, .004, std({ color: 0x8c8983, roughness: 1 })); box("slab", tx, .035, 0, 4, .07, h * 2 + .3, 0x6c7074); for (let z = -90; z < 90; z += .75) if (Math.abs(z) > h + .4) box("matte", tx, .07, z, 2.6, .14, .26, 0x5d4433); for (const s of [-.72, .72]) box("metal", tx + s, Math.abs(1) * .13, 0, .09, .17, 180, 0x9aa2a8);
  // warehouse that hides the tracks on the left
  place(2.5, -11.6, 0, 0); box("boards", 0, 2.7, 0, 16, 5.4, 9, 0x9d4a3a); box("matte", 0, 5.5, 0, 16.6, .24, 9.6, 0xf4f9ff); box("matte", -3.4, 1.7, 4.53, 3.6, 3.2, .08, 0xe6dcc2); for (let i = 0; i < 6; i++) box("matte", -3.4, .4 + i * .54, 4.58, 3.5, .04, .04, 0xb9ad92); for (const x of [1.6, 4.6]) win(x, 2.7, 4.52, 1.5, 1.2, 0, 1); sign("HILLSIDE FURNITURE", 7, .8, "#1d3d33", "#ffffff", -.2, 4.5, 4.56, 0, "Georgia,serif"); for (const x of [6.6, 7.3]) box("matte", x, .5, 5.2, .9, .9, .8, 0xb98a55);
  // crossbucks: two white boards with red edges on a post
  for (const [z, x, d] of [[h + 1.1, tx - 4.6, -1], [-h - 1.1, tx + 4.6, 1]]) { place(x, z, d < 0 ? -PI / 2 : PI / 2, 0); box("matte", 0, 1.65, 0, .12, 3.3, .1, 0xf1f1ee); for (const a of [.72, -.72]) { box("matte", 0, 2.9, .055 + (a > 0 ? .03 : 0), 1.7, .3, .015, 0xb9bec0, 0, 0, a); box("matte", 0, 2.9, .08 + (a > 0 ? .03 : 0), 1.7, .3, .03, 0xc4161c, 0, 0, a); box("matte", 0, 2.9, .1 + (a > 0 ? .03 : 0), 1.62, .22, .03, 0xfafaf7, 0, 0, a); } }
  auto("me", -2.6, 1.8, "E"); auto("white", 27, 1.8, "E"); auto("green", 34, -1.8, "W");
  who("bag", -9.5, -4.8, "E"); who("cane", 21.5, -4.8, "W"); lamp(-10.6, -4.8, 0); lamp(22, 4.8, PI);
  house(29, -13, 0, 9, 7, 0xe6dcc2, 0x2e5f8f); house(42, -13.4, 0, 9, 7, 0x8fa88f, 0x9c4a35); for (const [x, z, s] of [[-13, -12, 1.8], [21, -12, 1.5], [20, 11, 1.7], [28, 10, 1.4], [35.5, -14, 1.7], [8, 13, 1.6]]) pine(x, z, s); banks(-50, 60, 5.7, [[tx - 5.6, tx + 3]]); banks(-50, 60, -5.7, [[-1.5, 11], [tx - 3, tx + 5.6]]);
  for (let i = 0; i < 40; i++) pine(mix(-50, 90), mix(-32, -52), mix(1.4, 2.4)); for (let i = 0; i < 22; i++) pine(mix(26, 100), mix(16, 44), mix(1.3, 2.1)); hill(90, -120, 100, 36, 110); hill(170, 20, 90, 30, 90); hill(-30, -150, 90, 28, 70);
  return { cam: [-10.4, 5, 10], look: [8, .9, -1.4], fov: 41, lights: [] }; };
const flakes = (n, x0, x1, z0, z1, y1) => { place(0, 0); for (let i = 0; i < n; i++) put("snow", new THREE.SphereGeometry(mix(.025, .05), 6, 5), mix(x0, x1), mix(.6, y1), mix(z0, z1)); };
SCENES["8"] = () => { ground(420, 420, 0, 0, -.06, M.snow); const h = 3.9; road(h, { lines: YY, walks: false });
  // snow on the road, with two dark wheel tracks in each lane
  place(0, 0); for (const [z, w] of [[-3.55, .8], [-1.95, .8], [-.42, .5], [.42, .5], [1.95, .8], [3.55, .8]]) box("snow", 0, .012, z, 160, .03, w, 0xeef4f8);
  auto("me", -4.4, 1.95, "E"); auto("gray", 12.5, 1.95, "E"); auto("red", 40, -1.95, "W");
  place(6.6, h + 2.3, -PI / 2 + .35, 0); cyl("metal", 0, 1.35, 0, .05, .05, 2.7, 0x7b858b); box("matte", 0, 2.6, .05, 1.16, 1.16, .05, 0x15181b, 0, 0, PI / 4); box("matte", 0, 2.6, .07, 1.08, 1.08, .05, 0xf7d21a, 0, 0, PI / 4); sign("ICY", 1.15, .56, "#f7d21a", "#15181b", 0, 2.6, .105, 0, "Arial,sans-serif");
  banks(-60, 80, 5.1, [[5.4, 7.8]]); banks(-60, 80, -5.1); for (let i = 0; i < 40; i++) pine(mix(-30, 90), mix(-9.5, -19), mix(1.3, 2.2)); for (let i = 0; i < 16; i++) pine(mix(12, 100), mix(10, 34), mix(1.4, 2.3));
  for (const [x, z, k] of [[-2, -8.5, 1.2], [11, -8, .8], [15, 8.4, 1]]) rock(x, .2, z, k); hill(20, -80, 60, 34, 90); hill(110, -70, 70, 44, 90); hill(140, 60, 70, 34, 90); hill(-50, -90, 60, 26, 70);
  return { cam: [-13, 5.6, 9.4], look: [4.6, .6, .3], fov: 42, lights: [], sky: ["#DFE8EE", "#C3D2DD", "#9FB6C6"] }; };
SCENES["8-story"] = () => { const h = 3.7, a = 6, b = 24; ground(200, 420, a - 100, 0, -.06, M.snow); ground(240, 420, b + 120, 0, -.06, M.snow); road(h, { lines: YY, walks: false });
  // the river lies in a cut under the bridge
  place(0, 0); box("slab", (a + b) / 2, -4.4, 0, b - a + 2, .2, 400, 0x5f86a0); for (const [x, s] of [[a, 1], [b, -1]]) { box("slab", x - s * .5, -2.3, 0, 1, 4.4, 400, 0xb9c6cf); for (let i = 0; i < 34; i++) { const q = mix(.5, 1.1); rock(x + s * mix(.3, 1.6), -4.2, mix(-60, 40), q); }; }
  place(0, 0); box("slab", (a + b) / 2, -.5, 0, b - a + 1, .9, h * 2 + 1.4, 0x8d959a); for (const x of [a + 5, b - 5]) box("slab", x, -2.6, 0, .9, 3.6, h * 2, 0x848c91);
  for (const z of [-h - .5, h + .5]) { for (let x = a; x <= b; x += 1.5) box("metal", x, .5, z, .12, 1.0, .12, 0x4c5a62); for (const y of [.55, .95]) box("metal", (a + b) / 2, y, z, b - a + .4, .1, .1, 0x4c5a62); box("snow", (a + b) / 2, 1.03, z, b - a, .06, .14, 0xf4f9ff); }
  for (const z of [-3.4, -1.85, 1.85, 3.4]) { box("snow", -35, .012, z, 80, .03, .6, 0xeef4f8); box("snow", 64, .012, z, 80, .03, .6, 0xeef4f8); }
  auto("me", -3.6, 1.85, "E"); beams(-3.6, 1.85, "E", 60);
  banks(-60, a - 1, 5, []); banks(-60, a - 1, -5, []); banks(b + 1, 90, 5, []); banks(b + 1, 90, -5, []);
  for (let i = 0; i < 26; i++) pine(mix(-40, a - 5), mix(-10, -36), mix(1.3, 2.4)); for (let i = 0; i < 40; i++) pine(mix(b + 5, 110), mix(-10, -46), mix(1.4, 2.6)); for (let i = 0; i < 26; i++) pine(mix(b + 5, 110), mix(10, 40), mix(1.3, 2.4));
  hill(-20, -100, 70, 40, 80); hill(110, -80, 80, 50, 110); hill(170, 40, 80, 40, 90); flakes(420, -12, 30, -10, 12, 9);
  return { cam: [-13, 7.4, 13.5], look: [8.4, 1.0, -2.4], fov: 42, night: true, fill: 2.6, sun: 1.4, sky: ["#F0A878", "#8C8BB8", "#38508A"], lights }; };
const papers = (x, z, f) => { place(x, z, FACES[f] ?? f, .16); box("matte", .12, 1.12, -.42, .3, .02, .4, 0xffffff, .5); };
SCENES["9"] = () => { ground(420, 420, 0, 0, -.06, M.snow); const h = 3.9; road(h, { lines: YY });
  auto("me", -2.6, 1.95, "E"); auto("blue", 2.35, 2.1, "E");
  place(-.1, 1.95, 0, 0); for (const [x, z, a] of [[-.1, .5, .3], [.25, -.7, 1.1], [.1, .95, 2]]) box("matte", x, .03, z, .22, .03, .12, 0xc4161c, 0, a); box("matte", -.05, .05, .2, .5, .05, .16, 0x2b3136, 0, .5);
  who("plum", -.55, 4.85, "E"); papers(-.55, 4.85, "E"); who("blue", .75, 4.85, "W"); papers(.75, 4.85, "W");
  shop(-13, -9.6, 0, 9, 7, 2, "brick", 0xa9523d, "SKI RENTAL", 0x1d3d33, 1); shop(-3.4, -9.6, 0, 9, 7, 2, "boards", 0xe6dcc2, "BAKERY", 0xb3372c, 1); shop(6.2, -9.6, 0, 9, 7, 2, "brick", 0x8c6a52, "BOOKS", 0x274e7a, 1); shop(15.8, -9.6, 0, 9, 7, 2, "boards", 0x7f9aa8, "FLOWERS", 0x7a2f57, 1);
  who("bag", -8.6, -4.9, "E"); who("green", 9.8, -4.9, "W"); who("cane", 14.8, -5, "W"); who("kid", 10.9, -5.1, "W"); lamp(-7.4, -5.1, 0); lamp(11.8, -5.1, 0); auto("white", 13.4, -1.95, "W"); banks(-50, 50, 6.1, []);
  for (let i = 0; i < 30; i++) pine(mix(-60, 60), mix(-20, -44), mix(1.4, 2.4)); hill(-40, -130, 90, 34, 80); hill(60, -140, 110, 40, 90);
  return { cam: [-6.4, 4.3, 12.6], look: [.6, 1.15, -.6], fov: 40, lights: [] }; };
SCENES["9-story"] = () => { ground(420, 420, 0, 0, -.06, M.snow); place(0, 0); ground(46, 17, 2, 3.4, .004, M.road);
  for (let i = -5; i <= 6; i++) box("matte", i * 2.9, .02, -1.2, .12, .02, 5, 0xf4f9ff); for (const [x, z, a, b] of [[-3, 5.4, 3.6, 1.4], [7, 4.2, 2.6, 1.1], [.5, 8.6, 4.2, 1.3], [12, 8, 3, 1.2]]) put("glass", new THREE.CylinderGeometry(1, 1, .02, 24), x, .02, z, 0, .2, 0, 0xbfdbe8, [a, 1, b]);
  box("slab", 2, .08, -5.4, 46, .16, 3.2, 0xb9bfc2);
  shop(-9.4, -11, 0, 10, 8, 1, "boards", 0xe6dcc2, "HARDWARE", 0x274e7a, 1); shop(1.4, -11, 0, 11, 8, 1, "brick", 0xa9523d, "CORNER MARKET", 0x1d6b46, 1); shop(12.4, -11, 0, 10, 8, 1, "boards", 0x7f9aa8, "PIZZA", 0xb3372c, 1);
  auto("me", -1.45, -.9, "N"); auto("blue", 7.25, -.9, "N"); auto("red", -13, -.9, "N"); auto("white", 13, -.9, "N");
  who("plum", .55, -4.9, "S"); who("green", 1.7, -5, "S"); place(1.7, -5, PI, .16); box("matte", 0, 1.0, -.48, .5, .26, .3, 0xc99a5e);
  who("bag", 9.4, -5.6, "W"); who("cane", -7.4, -5.8, "E"); who("kid", 12, -5.8, "E"); for (const x of [-5.6, 5.6]) glowlamp(x, -4.2, 0);
  banks(-21, 25, 12.6, []); for (let i = 0; i < 40; i++) pine(mix(-60, 60), mix(-20, -44), mix(1.5, 2.6)); hill(-40, -130, 90, 34, 80); hill(60, -140, 110, 40, 90);
  const L2 = []; for (const x of [-9.4, 1.4, 12.4]) L2.push([x, 2.2, -5.6, 90, "#FFC98A"]);
  return { cam: [-7.6, 4.8, 10.4], look: [1.3, 1.2, -4], fov: 42, night: true, fill: 2.4, sun: 1, sky: ["#F0A878", "#8C8BB8", "#38508A"], lights: L2 }; };
const cone = (x, z) => { place(0, 0); box("matte", x, .03, z, .42, .05, .42, 0x23272b); cyl("matte", x, .38, z, .035, .16, .66, 0xf26a1b); cyl("matte", x, .42, z, .085, .112, .14, 0xffffff); };
SCENES["10"] = () => { ground(420, 420, 0, 0, -.06, M.snow); road(3.9, { lines: YY });
  auto("me", 4.6, 2.55, "W"); hydrant(-4.6, 4.75);
  place(0, 0); box("matte", -1.1, .2, 4.45, 6.6, .03, .2, 0xffd21f); for (let i = 0; i <= 13; i++) box("matte", -4.3 + i * .49, .22, 4.45, .05, .016, .2, 0x23272b);
  who("plum", -4.0, 5.6, "E"); who("blue", 2.2, 5.0, "W"); place(2.2, 5.0, FACES.W, .16); box("matte", .1, 1.0, -.42, .2, .2, .1, 0xffd21f);
  for (const [x, c, n, a, k] of [[-14, 0xe6dcc2, "TOYS", 0x7a2f57, "boards"], [-4.4, 0xa9523d, "CAFE", 0x1d6b46, "brick"], [5.2, 0x7f9aa8, "BIKES", 0x274e7a, "boards"], [14.8, 0x8c6a52, "MUSIC", 0xb3372c, "brick"]]) shop(x, -9.6, 0, 9, 7, 2, k, c, n, a, 1);
  who("bag", -9, -4.9, "E"); who("green", 1.2, -4.9, "E"); who("kid", 2.4, -4.9, "W"); lamp(-1.4, -5.1, 0); auto("red", -12, -1.95, "W"); banks(-50, 50, 7.0, []);
  for (let i = 0; i < 30; i++) pine(mix(-60, 60), mix(-20, -44), mix(1.4, 2.4)); hill(-40, -130, 90, 34, 80);
  return { cam: [-6.6, 4.0, 13.4], look: [-.2, .9, 1.2], fov: 38, lights: [] }; };
SCENES["10-story"] = () => { ground(420, 420, 0, 0, -.06, M.snow); place(0, 0); ground(38, 26, 1, -1, .004, M.road);
  for (let x = -12; x <= 4; x += 2) cone(x, 4.4); for (let x = -12; x <= -2; x += 2) cone(x, -1.6); for (let z = -3.6; z >= -11; z -= 2) { cone(-2, z); cone(4, z); } for (const z of [2.4, .4, -1.6]) cone(4, z);
  auto("me", -8.2, 1.6, "E"); auto("gray", 1.4, -8.6, "N"); auto("red", 12.6, -7.2, "S"); auto("blue", 15.8, -7.2, "S");
  who("green", -6.2, 5.9, "E"); who("plum", -4.7, 5.9, "W"); papers(-4.7, 5.9, "W");
  place(9.4, 2.6, 0); box("boards", 0, .82, 0, 2.6, .08, .9, 0xb98a57); for (const a of [-1.15, 1.15]) for (const b of [-.35, .35]) box("matte", a, .4, b, .08, .8, .08, 0x7a5835); cyl("metal", -.6, 1.12, 0, .2, .2, .5, 0xb3372c); for (const a of [.1, .35, .6, .85]) cyl("matte", a, .93, .05, .06, .05, .14, 0xffffff);
  who("bag", 8.2, 1.4, "S"); who("blue", 10.4, 1.4, "S"); who("kid", 11.6, 2.8, "W"); who("cane", 7.2, 3.2, "E");
  banks(-18, 20, 13.2, []); banks(-18, 20, -15, []); for (let i = 0; i < 70; i++) pine(mix(-60, 60), mix(-19, -46), mix(1.5, 3)); hill(-40, -130, 90, 34, 80); hill(60, -140, 110, 40, 90);
  return { cam: [-13.2, 7.4, 17], look: [.2, .3, -.6], fov: 42, lights: [] }; };
