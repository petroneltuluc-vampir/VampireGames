s=open('base.html').read(); bad=[]
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: bad.append((c,a[:140])); return
    s=s.replace(a,b)
R("APP_VERSION = '36'","APP_VERSION = '37'")
R('<button data-t="mushroom">Mushrooms</button></div>','<button data-t="mushroom">Mushrooms</button><button data-t="megalith">Forgotten Megaliths</button></div>')
R("// Four worlds, and","// Five worlds, and"); R("(forest|desert|dust|mushroom)-(race|flag)","(forest|desert|dust|mushroom|megalith)-(race|flag)")
R("DUST = WORLD === 'dust', DESERT = WORLD === 'desert' || DUST, // the ship graveyard is a desert of its own","DUST = WORLD === 'dust', MEGA = WORLD === 'megalith', DESERT = WORLD === 'desert' || DUST || MEGA, // the ship graveyard and the meadows of the megaliths are built like the desert")
R("mushroom: 'Glowing mushrooms' };","mushroom: 'Glowing mushrooms', megalith: 'Forgotten Megaliths' };")
R("""  'mushroom-race': 'Race""","""  'megalith-race': 'The planet of a lost race. Only its gigantic statues are left. Race past the minotaur and the knight, between the legs of the titan, and up the fallen obelisks.',
  'megalith-flag': 'Capture the flag at the feet of gigantic statues that a lost race has left behind. The minotaur guards one base, the knight the other.',
  'mushroom-race': 'Race""")
# light and sky
R("DUST ? '#dcc096' : DESERT ? '#e6a88c'","DUST ? '#dcc096' : MEGA ? '#d5e2c4' : DESERT ? '#e6a88c'")
R("const FOG_DENSITY = FOREST ?","const FOG_DENSITY = MEGA ? 0.0027 : FOREST ?"); R("CTF || DUST || FOREST ? 1100","CTF || DUST || FOREST || MEGA ? 1100")
R("const SUN_DIR = DUST ?","const SUN_DIR = MEGA ? new THREE.Vector3(-0.62, 0.6, 0.5).normalize() : DUST ?")
R("DUST ? new THREE.HemisphereLight('#b9cbdc'","MEGA ? new THREE.HemisphereLight('#cfeaf0', '#8a9a62', 1.6) : DUST ? new THREE.HemisphereLight('#b9cbdc'")
R("DUST ? '#fff0cc' : DESERT ? '#ffe2b0'","DUST || MEGA ? '#fff0cc' : DESERT ? '#ffe2b0'"); R("SHROOM ? 1.5 : DESERT ? 2.5","SHROOM ? 1.5 : MEGA ? 2.2 : DESERT ? 2.5")
R("DUST ? 75 : 60;","DUST || MEGA ? 80 : 60;"); R("SC.far = FOREST ? 340 : 260;","SC.far = MEGA ? 520 : FOREST ? 340 : 260;"); R("S.x + SUN_DIR.x * 120, S.y + SUN_DIR.y * 120, S.z + SUN_DIR.z * 120","S.x + SUN_DIR.x * SUN_D, S.y + SUN_DIR.y * SUN_D, S.z + SUN_DIR.z * SUN_D"); R("const SC = sun.shadow.camera;","const SUN_D = MEGA ? 230 : 120, SC = sun.shadow.camera; // far enough away that the statues cast their whole shadow\n")
R("DUST ? '#54808e' : DESERT","DUST ? '#54808e' : MEGA ? '#2c8a9c' : DESERT"); R("DUST ? wreckFrag : DESERT ? nightFrag : dayFrag","DUST ? wreckFrag : MEGA ? [['vec3(1., .58, .56), vec3(1., .74, .62), vec3(1., .9, .66)', 'vec3(.9, .74, .5), vec3(.97, .86, .62), vec3(.7, .93, .84)'], ['vec3(.62, .52, .92), vec3(.74, .64, .98), vec3(.86, .8, 1.)', 'vec3(.4, .62, .64), vec3(.52, .74, .73), vec3(.85, .97, .92)'], ['vec3(.5, .6, .88)', 'vec3(.4, .62, .6)'], ['vec3(.5, .42, .86)', 'vec3(.28, .48, .44)']].reduce((f, [a, b]) => f.replace(a, b), dayFrag) : DESERT ? nightFrag : dayFrag")
R("DUST ? inkMat(.0028, '#1f2430') :","DUST ? inkMat(.0028, '#1f2430') : MEGA ? inkMat(.003, '#22333c') :"); R("if (DESERT && !DUST) {\n  R = mulberry(808);","if (DESERT && !DUST && !MEGA) {\n  R = mulberry(808);")
# course and ground
R(": DESERT ? 262 + 58",": MEGA ? 272 + 44 * Math.sin(2 * th + .4) + 30 * Math.sin(3 * th + 2) + 8 * Math.sin(8 * th + 1)\n                     : DESERT ? 262 + 58")
R("const S = DUST ? 1323 : CTF || FOREST ? 1200","const S = DUST || MEGA ? 1323 : CTF || FOREST ? 1200"); R("T = CTF || FOREST || DUST ? 13","T = CTF || FOREST || DUST || MEGA ? 13")
R("CTF && !DUST ? 0.0044","CTF && !DUST ? 0.0044")
R("  };\n  mat.customProgramCacheKey = () => 'sandy';","""    if (MEGA) for (const [a, b] of [['vec3(.72, .37, .2)', 'vec3(.22, .4, .3)'], ['vec3(.86, .5, .27)', 'vec3(.34, .54, .31)'], ['vec3(.97, .66, .38)', 'vec3(.52, .68, .36)'], ['vec3(.62, .28, .17)', 'vec3(.55, .56, .48)'], ['vec3(.7, .34, .2)', 'vec3(.68, .67, .56)'], ['c*vec3(.8, .7, .72)', 'c*vec3(.8, .92, .86)']]) sh.fragmentShader = sh.fragmentShader.replace(a, b); // meadows, and old paved roads
  };
  mat.customProgramCacheKey = () => 'sandy';""")
i=s.index("if (CTF) { for (const T of TEAMS) FLATS.push"); j=s.index("\n",i)
s=s[:j]+"""
// ---------------- the statues of the lost race. s: metres per unit (a standing figure is 10 units tall), up: how far its feet are above the ground
// foot: [x, z, half width, half depth] of everything that stands on the ground, in units; R: the radius around it
const FIGURES = { minotaur: { s: 6.2, up: 1.55, R: 5.6, foot: [[0, 0, 5.35, 3.3]] }, knight: { s: 6.4, up: 1.55, R: 5, foot: [[0, 0, 4.05, 4.05]] }, oracle: { s: 6, up: 1.55, R: 4.8, foot: [[0, 0, 3.95, 3.95]] }, sphinx: { s: 5.6, up: 1.25, R: 8.6, foot: [[0, 0, 4.6, 9.15]] },
  giant: { s: 5.6, up: .45, R: 8.2, foot: [[0, .3, 7.6, 4.6], [-6.2, 2.4, 1.6, 1.6], [6.4, 3.2, 1.5, 1.5]] }, titan: { s: 6.6, up: .85, R: 6, foot: [[-3.3, .15, 1.65, 2.3], [3.3, .15, 1.65, 2.3]] } };
const STATUES = [];
if (MEGA) {
  const put = (name, x, z, yaw, i = null) => { const F = FIGURES[name], q = { name, x, z, yaw, i, s: F.s, r: F.R * F.s, up: F.up }; q.feet = F.foot.map(([a, b, w, d]) => ({ a: a * F.s, b: b * F.s, w: w * F.s, d: d * F.s })); STATUES.push(q); FLATS.push([x, z, name === 'titan' ? 30 : q.r * .8, baseH(x, z)]); };
  if (CTF) { put('minotaur', -334, 0, Math.PI / 2); put('knight', 338, 0, -Math.PI / 2); put('titan', 0, 165, -Math.PI / 2); put('titan', 0, -165, Math.PI / 2); put('giant', 24, 306, Math.PI); put('sphinx', -24, -306, Math.PI / 2); put('oracle', -212, 214, 2.3); put('oracle', 212, -214, 2.3 - Math.PI); }
  else {
    const turn = (a, n) => { let m = 0; for (let i = a; i < a + n; i += 6) m = Math.max(m, Math.abs(Math.atan2(PATH_TX[i] * PATH_TZ[i + 20] - PATH_TZ[i] * PATH_TX[i + 20], PATH_TX[i] * PATH_TX[i + 20] + PATH_TZ[i] * PATH_TZ[i + 20]))); return m; };
    let bi = 0, bt = 9; for (let i = 215; i < LOOP - 260; i += 150) { const t = turn(i - 45, 80); if (t < bt) { bt = t; bi = i; } } // the titan stands over the road, on a straight piece between two gates
    put('titan', PATH_X[bi], PATH_Z[bi], Math.atan2(-PATH_TX[bi], -PATH_TZ[bi]), bi);
    ['minotaur', 'knight', 'sphinx', 'oracle', 'giant'].forEach((name, k) => { let best = null; for (let d = 0; d < 175 && !best; d += 7) for (const e of [1, -1]) for (const m of [1, -1]) { if (best) break;
      const i = Math.round((bi + LOOP * (k + 1) / 6 + d * e + LOOP) % LOOP), r = FIGURES[name].R * FIGURES[name].s, o = (r + 13) * m, x = PATH_X[i] - PATH_TZ[i] * o, z = PATH_Z[i] + PATH_TX[i] * o; if (pathDist(x, z) < r + 9 && pathDist(x, z) < 1e8 || STATUES.some(q => Math.hypot(q.x - x, q.z - z) < q.r + r + 50)) continue;
      const w = (i - 95 + LOOP) % LOOP; best = [x, z, Math.atan2(PATH_X[w] - x, PATH_Z[w] - z), i]; } if (best) put(name, ...best); }); // the others look at whoever comes along the road
  }
}
function statueGap(x, z) { let n = 1e9; for (const q of STATUES) { const dx = x - q.x, dz = z - q.z; if (Math.abs(dx) > 90 || Math.abs(dz) > 90) continue; const c = Math.cos(q.yaw), e = Math.sin(q.yaw), a = dx * c - dz * e, b = dx * e + dz * c; for (const f of q.feet) n = Math.min(n, Math.hypot(Math.max(0, Math.abs(a - f.a) - f.w), Math.max(0, Math.abs(b - f.b) - f.d)) || Math.max(Math.abs(a - f.a) - f.w, Math.abs(b - f.b) - f.d)); } return n; }"""+s[j:]
R("  let n = 1e9; for (const q of segsAt(x, z) || []) { if (q.disc || (q.u > -1e8","  let n = MEGA ? statueGap(x, z) : 1e9; for (const q of segsAt(x, z) || []) { if (q.disc || (q.u > -1e8")
R("  let n = 1e9; for (const D of DECKS) for (let i = 0;","  let n = MEGA ? statueGap(x, z) : 1e9; for (const D of DECKS) for (let i = 0;")
# upper level
R("DUST ? 'ship' : 'rock';","DUST ? 'ship' : MEGA ? 'temple' : 'rock';")
R("const MOUNT = (H, F)","const OBELISK = { style: 'obelisk', hw: 6.2, thick: 12.5, skirt: 2.6 };\nconst MOUNT = (H, F)")
R("[60, 14], [90, 18]], LOG); else","[60, 14], [90, 18]], LOG); else if (MEGA) addDeck(f, a, b, [[0, 0], [10, 1.6], [90, 19]], OBELISK); else")
R("(FOREST ? ['log', 'pass', 'top', 'gap'] :","(FOREST ? ['log', 'pass', 'top', 'gap'] : MEGA ? ['obelisk', 'pass', 'obelisk', 'gap'] :")
R("if (kind === 'log' || kind === 'horn' || kind === 'mount') {","if (kind === 'log' || kind === 'horn' || kind === 'mount' || kind === 'obelisk') {"); R("kind === 'log' ? LOG : kind === 'horn'","kind === 'log' ? LOG : kind === 'obelisk' ? OBELISK : kind === 'horn'")
R("took.every(t => Math.abs(t - g) > 160)) took.push(g);","took.every(t => Math.abs(t - g) > 160) && !STATUES.some(q => q.name === 'titan' && Math.abs(q.i - g - 75) < 110)) took.push(g);")
R("for (const c of CAPS) { if (c.f)","for (const q of STATUES) if (q.name === 'titan') for (const d of CTF ? [0] : [-24, 0, 24]) CLEARWAY.push([q.x + Math.sin(q.yaw) * d, q.z + Math.cos(q.yaw) * d, 13]);\nfor (const c of CAPS) { if (c.f)")
R("flat = !SHROOM && !DUST && paint(","flat = !SHROOM && !DUST && paint(")
R("    if (D.style === 'log') {","    if (D.style === 'obelisk') { obeliskDeck(D, at, foot, show, flat, lamp); continue; }\n    if (D.style === 'log') {")
R("k = D.style; B.part = T.part = 3;","old = D.style === 'temple', k = old ? 'ribbon' : D.style, SOFT = old ? '#5f7480' : LILAC, HARD = old ? '#a3b1b2' : IVORY; B.part = T.part = 3;")
R("    const way = x => { const t = clamp(x / 230, -1, 1);","    const way = x => { if (old) return '#8497a0'; const t = clamp(x / 230, -1, 1);")
R("const col = k === 'ribbon' ?","const col = old ? (w, j) => [Math.abs(w) > .72 ? j % 8 < 2 ? '#e0b04a' : '#8497a0' : Math.abs(w) > .1 ? (j >> 1) % 3 === (w > 0) * 1 ? '#c6c3ae' : (j >> 1) % 3 ? '#b4b29f' : '#d3cfba' : (j >> 1) % 2 ? '#a9a895' : '#8f9890', '#000', 0] : k === 'ribbon' ?")
R("[mix('#e9d2f0', LILAC, t), '#000', 0]","[mix(old ? HARD : '#e9d2f0', SOFT, t), '#000', 0]"); R("['#b48bff', .35] : [LILAC,","['#b48bff', .35] : [SOFT,") if "['#b48bff', .35] : [LILAC," in s else R("'#b48bff', .35] : [LILAC, '#000', 0]","'#b48bff', .35] : [SOFT, '#000', 0]")
R("['#1f9f9a', '#46ffe0', .9] : ['#ffffff', '#000', 0]","['#1f9f9a', '#46ffe0', .9] : [old ? '#97a8ac' : '#ffffff', '#000', 0]"); R("['#ffe2a8', '#fff', 0] : ['#ff5f8e', '#000', 0]","['#ffe2a8', '#fff', 0] : [old ? '#e0a83a' : '#ff5f8e', '#000', 0]")
R("[mix(LILAC, IVORY, v), '#000', 0]); ballTo(T, 10, p.x - p.tz * s * (hw + .1), p.y + .9, p.z + p.tx * s * (hw + .1), .85, way(p.x), '#ffffff')","[mix(SOFT, HARD, v), '#000', 0]); ballTo(T, 10, p.x - p.tz * s * (hw + .1), p.y + .9, p.z + p.tx * s * (hw + .1), old ? .6 : .85, old ? '#c98a2a' : way(p.x), old ? '#ffd97a' : '#ffffff')")
R("function mountain(D, at, B, BAND) {",r"""function obeliskDeck(D, at, foot, show, mat, lamp) { // a gigantic obelisk that has fallen on its broken foot: its tip lies in the ground, its back is the way up
  const { P, hw } = D, n = P.length - 1, B = new SurfaceBuilder(), T = new SurfaceBuilder(), G = new Metal(), W = j => 6.4 + 1.7 * j / n, deep = 12.5, seed = P[0].x * .13 + 5, e = P[n], a0 = P[0], rg = mulberry(400 + Math.round(Math.abs(P[0].x * 3)));
  const crack = j => Math.abs(j - Math.round(n * .46)) < 1, tone = (j, r) => { const m = vnoise(j * .3 + seed, r * 1.7); return crack(j) ? '#4f626c' : j % 15 === 14 ? '#d9a840' : m > .66 ? '#6f9a72' : m > .42 ? '#8fa0a5' : '#7b8d95'; }, jag = (w, d) => 1.2 + 2.6 * vnoise(w * .7 + seed, d * .6) + (Math.round(w + d) % 2 ? .7 : 0), go = (c, k) => [c[0] + e.tx * k, c[1] + e.g * k, c[2] + e.tz * k], J = v => Math.round(v * n);
  for (const [a, b] of [[-1, -.8], [-.8, -.16], [-.16, .16], [.16, .8], [.8, 1]]) T.sheet(1, n, (u, v) => { const j = J(v), w = lerp(a, b, u) * W(j), c = at(j, w, .03 - (Math.abs(a + b) < .1 ? .02 : 0)); return j === n ? go(c, jag(w, 0) * .5) : c; }, (u, v) => { const j = J(v), m = Math.abs(a + b) / 2; return [m > .8 ? j % 15 === 14 ? '#e0b04a' : '#8496a0' : m < .1 ? '#5d717d' : crack(j) ? '#6a7a80' : vnoise(j * .4, a * 4 + seed) > .62 ? '#9db694' : (j >> 2) % 2 ? '#b3bcb6' : '#a5b0ad', '#000', 0]; }, false);
  for (const s of [-1, 1]) B.sheet(6, n, (u, v) => { const j = J(v), r = s > 0 ? u : 1 - u, w = W(j) + (r > .1 && r < .9 ? -.25 : 0) - (crack(j) ? .5 : 0), c = at(j, s * w, -r * deep), f = foot(j, s * w)[1] - .4; c[1] = Math.max(c[1], f); return j === n ? go(c, jag(s * w, r * deep)) : c; }, (u, v) => [tone(J(v), Math.round((s > 0 ? u : 1 - u) * 6)), '#000', 0], false);
  B.sheet(2, n, (u, v) => { const j = J(v), c = at(j, (1 - u * 2) * W(j), -deep); c[1] = Math.max(c[1], P[j].lo - 1.4); return j === n ? go(c, 1.5) : c; }, () => ['#5f7480', '#000', 0], false);
  T.sheet(8, 7, (u, v) => { const w = (1 - u * 2) * W(n), d = v * deep, r = u === 0 || u === 1 || v === 0 || v === 1, c = at(n, -w * -1, -d); return go(c, r ? jag(w, d) * (v === 0 ? .5 : 1) : 1 + 2.2 * vnoise(u * 9 + seed, v * 8)); }, (u, v) => [vnoise(u * 6 + seed, v * 6) > .5 ? '#c3cbc3' : '#aab5b2', '#000', 0], false); // the broken end
  for (const [w0, w1] of [[-1, 1]]) for (const [A, Bq] of [[[-1, 0], [1, 0]], [[1, 0], [1, -1]], [[-1, -1], [-1, 0]]]) B.sheet(1, 1, (u, v) => { const q = lerp(A[0], Bq[0], u), d = lerp(A[1], Bq[1], u), k = 1 - v, c = at(0, -q * 6.4 * -1 * k, d * 9 * k - 4.4 * v); return [c[0] - a0.tx * 11 * v, c[1], c[2] - a0.tz * 11 * v]; }, () => ['#d9a840', '#000', 0], false); // the tip, covered with gold
  // glowing signs along both sides and down the middle
  const sign = (o, x, y, h) => { for (let k = 0; k < 4; k++) { const v = rg() < .5, i = Math.floor(rg() * 3), l = rg() < .4 ? .5 : 1, a = v ? [(i - 1) * .38 * h - .07, -.5 * h * l, (i - 1) * .38 * h + .07, .5 * h * l] : [-.42 * h * l, (i - 1) * .42 * h - .07, .42 * h * l, (i - 1) * .42 * h + .07]; G.quad(o(x + a[0], y + a[1]), o(x + a[2], y + a[1]), o(x + a[2], y + a[3]), o(x + a[0], y + a[3]), rg() < .16 ? '#ffd257' : '#59f0e0'); } };
  for (let m = 5; m < n * 2 - 4; m += 3.4) { const j = Math.floor(m / 2), f = m / 2 - j, on = (s, dy) => (x, y) => { const k = clamp(j + f + x / 2, 0, n - .01), i = Math.floor(k), t = k - i, A = s ? at(i, s * (W(i) + .06), dy + y) : at(i, y, .06), Z = s ? at(i + 1, s * (W(i + 1) + .06), dy + y) : at(i + 1, y, .06); return A.map((q, h) => lerp(q, Z[h], t)); }; if (crack(j)) continue; sign(on(0, 0), 0, 0, 1.5); for (const s of [-1, 1]) for (const dy of [-3.4, -7.6]) if (P[j].y + dy - 2 > P[j].lo) sign(on(s, dy), 0, 0, 2.6); }
  // the foot it has broken off from
  { const p = P[n - 5], yaw = Math.atan2(p.tx, p.tz), y0 = groundH(p.x, p.z) - 1.5, top = p.y - deep + .6; if (top - y0 > 2.5) { let y = y0; for (const [w, h] of [[11, .4], [9.3, .35], [7.8, .25]]) { const H = (top - y0) * h; stone(B, w * 2, H, w * 1.5, p.x, y, p.z, yaw, '#7f9198', '#8fae86'); y += H; } collAdd(p.x, p.z, 7.5, top - y0); } }
  show(bare(B), mat); show(bare(T), mat, false); const g = new THREE.Mesh(G.geo(), lamp); scene.add(g);
}
// a block of stone, a little uneven: sides and top. k: how wide it is at the top
function stone(B, w, h, d, x, y, z, yaw = 0, col = '#8fa0a5', top = '#93b083', k = 1) {
  const c = Math.cos(yaw), s = Math.sin(yaw), at = (a, b, e) => { const q = e ? k : 1, X = a * w / 2 * q, Z = b * d / 2 * q; return [x + X * c + Z * s, y + e * h, z - X * s + Z * c]; }, C = [[-1, 1], [1, 1], [1, -1], [-1, -1]], low = mix(col, '#4c606c', .45);
  for (let i = 0; i < 4; i++) { const A = C[i], E = C[(i + 1) % 4]; B.sheet(1, 1, (u, v) => at(lerp(A[0], E[0], u), lerp(A[1], E[1], u), v), (u, v) => [v ? col : low, '#000', 0], false); }
  B.sheet(1, 1, (u, v) => at(u * 2 - 1, 1 - v * 2, 1), () => [top, '#000', 0], false);
}
// ruins between the statues: columns, standing stones, gates of three stones, little obelisks, walls, and trees that have grown there since
function megaTypes() {
  const mat = paint(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }), .14), T = {}, S1 = '#9fb0b2', S2 = '#87999f', MOSS = '#8bb07a';
  const drum = (B, n, r, y0, y1, jag = 0, lean = 0) => { B.sheet(n * 2, 3, (u, v) => { const a = -u * 6.2832, q = r * (1 - .1 * v) * (Math.round(u * n * 2) % 2 ? .88 : 1), y = lerp(y0, y1 - jag * vnoise(u * 7, r * 40), v); return [Math.cos(a) * q + lean * y, y, Math.sin(a) * q]; }, (u, v) => [mix(S2, S1, v), '#000', 0]); B.sheet(n * 2, 1, (u, v) => { const a = -u * 6.2832, q = r * .9 * (1 - v), y = y1 - jag * vnoise(u * 7, r * 40) * (1 - v); return [Math.cos(a) * q + lean * y, y, Math.sin(a) * q]; }, () => [MOSS, '#000', 0]); };
  const make = {
    column: [.12, (B, n) => { stone(B, .3, .07, .3, 0, 0, 0); drum(B, n, .1, .07, .9); stone(B, .28, .1, .28, 0, .9, 0, 0, S1, MOSS, 1.15); }], stump: [.24, (B, n) => { stone(B, .62, .14, .62, 0, 0, 0); drum(B, n, .21, .14, .95, .34); }],
    menhir: [.19, B => { stone(B, .36, .6, .26, 0, 0, 0, .2, S2, S2, .88); stone(B, .32, .4, .23, 0, .6, 0, .2, S1, MOSS, .62); }], gate: [.6, B => { stone(B, .26, .78, .3, -.4, 0, 0, 0, S2, S2, .92); stone(B, .26, .78, .3, .4, 0, 0, .06, S2, S2, .92); stone(B, 1.24, .22, .34, 0, .78, 0, .03, S1, MOSS, .96); }],
    spike: [.13, B => { stone(B, .34, .1, .34, 0, 0, 0); stone(B, .22, .76, .22, 0, .1, 0, 0, S1, S1, .72); stone(B, .158, .14, .158, 0, .86, 0, 0, '#e0b04a', '#e0b04a', .04); }], wall: [.62, B => { for (const [x, y, w, h] of [[-.5, 0, .5, .36], [.02, 0, .5, .36], [.52, 0, .46, .36], [-.38, .36, .5, .34], [.14, .36, .48, .34], [-.5, .7, .34, .3]]) stone(B, w, h, .36, x, y, 0, x * .06, y > .3 ? S1 : S2, MOSS); }],
    tree: [.06, (B, n) => { tubeTo(B, 6, 4, t => [.06 * Math.sin(t * 3), t * .62, 0], t => .055 - .025 * t, '#6a5a4a', '#8d7a5e'); for (const [x, y, z, r, c] of [[0, .72, 0, .27, 0], [.21, .6, .08, .18, 1], [-.2, .57, -.06, .17, 1], [.03, .6, -.2, .16, 0]]) ballTo(B, n, x, y, z, r, c ? '#2f7a5c' : '#377f4e', c ? '#8fc86a' : '#a9d672', .82); }]
  };
  for (const t in make) { const g = n => { const B = new SurfaceBuilder(); make[t][1](B, n); return bare(B); }, near = g(10), far = g(6); T[t] = { rad: make[t][0], near: [[near, mat, 1, true], [near, INK, 1, false]], far: [[far, mat, 1, false], [far, INK, 1, false]] }; } T.tree2 = T.tree && { ...T.tree }; return T;
}
// the statues come from their own file: for each a fine and a coarse shape. Positions in 16 bits, normals, and one byte for the material and for how shaded a place is
async function buildStatues() {
  let b; try { const r = await fetch('./megaliths.bin'); if (!r.ok) throw 0; b = await r.arrayBuffer(); } catch (e) { return; }
  const n = new DataView(b).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))), pad = x => x + (-x & 3), cols = ['#9fb0b5', '#e0aa3e', '#59f0e0', '#26323c'].map(c => new THREE.Color(c));
  const mat = new THREE.MeshLambertMaterial({ vertexColors: true }); mat.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 aM; varying vec2 vM; varying vec3 vO; varying float vUp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvM = aM; vO = position*6.; vUp = normal.y;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vM; varying vec3 vO; varying float vUp;\n' + GLSL_NOISE + '\n' + GLSL_STEP).replace('#include <color_fragment>', `
{ float a = sn2(vO.xy*.16 + vO.z*.11)*.6 + sn2(vO.zy*.34 + vO.x*.2)*.4, st = 1. - step(.5, vM.x); vec3 c = vColor.rgb; c = mix(c, c*vec3(.82, .87, .9), st*(1. - step2(.42, a))); c = mix(c, c*vec3(1.13, 1.11, 1.05), st*step2(.6, a));
  float run = sn2(vec2(vO.x*.9 + vO.z*.8, vO.y*.08)); c = mix(c, c*vec3(.72, .8, .82), st*step2(.72, run)*.6);
  float moss = step2(.62, vUp + (a - .5)*.9); c = mix(c, mix(vec3(.3, .47, .27), vec3(.45, .62, .34), step2(.52, a)), moss*st);
  float sh = vM.y; c *= mix(.5, 1., smoothstep(.12, .62, sh)); diffuseColor.rgb = c; }`).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb*(vM.x > 1.5 && vM.x < 2.5 ? 1.5 : vM.x > .5 && vM.x < 1.5 ? .3 : .12);'); }; mat.customProgramCacheKey = () => 'statue';
  const geo = {}; for (const f of H) geo[f.name] = f.lod.map(L => {
    let o = 4 + n + L.o; const v = new Uint16Array(b, o, L.n * 3), p = new Float32Array(L.n * 3), c = new Float32Array(L.n * 3), m = new Float32Array(L.n * 2); o += pad(L.n * 6); const I = new Uint16Array(b, o, L.t * 3); o += pad(L.t * 6); const N = new Int8Array(b, o, L.n * 3); o += pad(L.n * 3); const M = new Uint8Array(b, o, L.n);
    for (let i = 0; i < L.n; i++) { for (let j = 0; j < 3; j++) p[i * 3 + j] = L.lo[j] + v[i * 3 + j] / 65535 * (L.hi[j] - L.lo[j]); cols[M[i] >> 6].toArray(c, i * 3); m[i * 2] = M[i] >> 6; m[i * 2 + 1] = (M[i] & 63) / 63; }
    const nf = new Float32Array(L.n * 3); for (let i = 0; i < nf.length; i++) nf[i] = N[i] / 127;
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nf, 3)); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.setAttribute('aM', new THREE.BufferAttribute(m, 2)); g.setIndex(new THREE.BufferAttribute(I, 1)); g.computeBoundingSphere(); return g; });
  for (const q of STATUES) { const [A, F] = geo[q.name]; q.near = new THREE.Mesh(A, mat); q.far = new THREE.Mesh(F, mat); q.ink = new THREE.Mesh(A, INK); for (const m of [q.near, q.far, q.ink]) { m.position.set(q.x, groundH(q.x, q.z) + q.up * q.s, q.z); m.rotation.y = q.yaw; m.scale.setScalar(q.s); m.castShadow = m.receiveShadow = m !== q.ink; m.updateMatrixWorld(); m.matrixAutoUpdate = false; scene.add(m); } }
}
function statuesDraw() { const c = camera.position; for (const q of STATUES) { if (!q.near) continue; const d = Math.hypot(q.x - c.x, q.z - c.z) - q.r, n = d < LOD.near * 1.9; q.near.visible = n; q.far.visible = !n; q.ink.visible = d < 200; } }
function mountain(D, at, B, BAND) {""")
R("DUST ? dustTypes() : DESERT ? desertTypes()","DUST ? dustTypes() : MEGA ? megaTypes() : DESERT ? desertTypes()")
# place things
R("    if (CTF) prob = Math.hypot(x, z) > WORLD_R + 12 ? .3 : clamp((group - .42) * 1.1, .022, .26); // room to fly between them","    if (CTF) prob = Math.hypot(x, z) > WORLD_R + 12 ? .3 : clamp((group - .42) * 1.1, .022, .26); // room to fly between them\n    if (MEGA) prob *= d < HALF_W + 3 ? .55 : .42;")
R("    const T = TYPES[pick(names)];\n    const y = groundH(x, z) - 0.3;","    const wood = MEGA && R() < .55, T = TYPES[wood && d > HALF_W + 2 ? 'tree' : pick(names)]; if (MEGA) { w = rnd(.85, 1.2); h = T === TYPES.tree ? Math.max(h, 6) * 1.25 : T.rad > .5 ? clamp(h, 4, 11) : h; if (d < HALF_W + T.rad * h && T.rad > .3) continue; }\n    const y = groundH(x, z) - 0.3;")
R("collAdd(x, z, .17 * h * w * .9 + 0.1, h * .9); TREE_COUNT++;","collAdd(x, z, T.rad * h * w * .9 + 0.1, h * .9); TREE_COUNT++;")
R("const fernStore = makeStore(), rockStore","""if (MEGA) {
  for (const q of STATUES) { // solid: circles along the edge of each foot, and big ones inside
    const c = Math.cos(q.yaw), e = Math.sin(q.yaw), at = (a, b, r) => collAdd(q.x + a * c + b * e, q.z - a * e + b * c, r, 40);
    for (const f of q.feet) { for (let a = -f.w + 1.8; ; a = Math.min(a + 2.6, f.w - 1.8)) { at(f.a + a, f.b - f.d + 1.8, 1.8); at(f.a + a, f.b + f.d - 1.8, 1.8); if (a >= f.w - 1.81) break; } for (let b = -f.d + 1.8; ; b = Math.min(b + 2.6, f.d - 1.8)) { at(f.a - f.w + 1.8, f.b + b, 1.8); at(f.a + f.w - 1.8, f.b + b, 1.8); if (b >= f.d - 1.81) break; } const r = Math.min(f.w, f.d) - 1.5, l = Math.max(0, Math.max(f.w, f.d) - Math.min(f.w, f.d)); for (let t = -l; t <= l + .01; t += Math.max(3, r * .8)) f.w > f.d ? at(f.a + t, f.b, r) : at(f.a, f.b + t, r); }
  }
  await buildStatues();
}
const fernStore = makeStore(), rockStore""")
R("if (DESERT && R() < .7) continue; // the desert is bare","if (DESERT && R() < (MEGA ? .25 : .7)) continue; // the desert is bare"); R("(FOREST ? 1 : DESERT ? .45 : .06)","(FOREST ? 1 : MEGA ? .12 : DESERT ? .45 : .06)")
R("DUST ? new THREE.Color().setHSL(rnd(.08, .12), rnd(.05, .2)","MEGA ? new THREE.Color().setHSL(rnd(.4, .55), rnd(.03, .12), rnd(.66, .85)) : DUST ? new THREE.Color().setHSL(rnd(.08, .12), rnd(.05, .2)")
R("DUST ? new THREE.Color().setRGB(","MEGA ? new THREE.Color().setHSL(R() < .12 ? rnd(.02, .14) : rnd(.2, .36), rnd(.4, .65), rnd(.6, .8)) : DUST ? new THREE.Color().setRGB(")
R("color: DUST ? '#c8b496' : DESERT ? '#e8a880' : '#8a8ae0', map: DESERT && !DUST","color: DUST ? '#c8b496' : MEGA ? '#a3b2b0' : DESERT ? '#e8a880' : '#8a8ae0', map: DESERT && !DUST && !MEGA")
R("DUST ? { near: 85, far: 430, fern: 60, rock: 110 }","DUST || MEGA ? { near: 85, far: 430, fern: MEGA ? 80 : 60, rock: 110 }")
R("if (DUST) shipsDraw();","if (DUST) shipsDraw(); if (MEGA) statuesDraw();")
R("SHROOM ? 'valley' : 'desert', THING","SHROOM ? 'valley' : MEGA ? 'meadows' : 'desert', THING"); R("DUST ? 'wreck' : 'rock';","DUST ? 'wreck' : MEGA ? 'stone' : 'rock';")
R("DUST ? '#fff0d0' : DESERT","DUST ? '#fff0d0' : MEGA ? '#f6ffd8' : DESERT")
R("DESERT ? ['#5a6c9c', '#8c98b8'","MEGA ? ['#9fd8e0', '#cfe8d8', '#fff2c8', '#3d5a3a', '#1c3022'] : DESERT ? ['#5a6c9c', '#8c98b8'")
R("DESERT ? ['tumbleweed', 'crystal']","MEGA ? ['golden ring', 'crystal'] : DESERT ? ['tumbleweed', 'crystal']")
R("  return [mergeParts(weed), mergeParts(cry)];","""  if (MEGA) { const o = [[new THREE.TorusGeometry(.62, .11, 6, 22), '#ffc247'], [new THREE.OctahedronGeometry(.26), '#59f0e0']]; for (let k = 0; k < 8; k++) { const a = k * .7854; o.push([put(new THREE.BoxGeometry(.16, .22, .3), Math.cos(a) * .62, Math.sin(a) * .62, 0, 0, 0, a), k % 2 ? '#fff0a8' : '#e08a2a']); } return [mergeParts(o), mergeParts(cry)]; }
  return [mergeParts(weed), mergeParts(cry)];""")
R(": 'Drive up the <b>mountain</b> between its two peaks'}",": MEGA ? 'Drive up the <b>fallen obelisks</b>' : 'Drive up the <b>mountain</b> between its two peaks'}")
R("window.__FLIGHT = {","window.__FLIGHT = { STATUES, statueGap,")
for b in bad: print(b)
open('/home/user/wizard-repo/flight.html','w').write(s)
