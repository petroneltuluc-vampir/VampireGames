import re,sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: print('NOT',c,'times:',a[:110]); sys.exit(1)
    s=s.replace(a,b)
rep("import { makeFleet, CHARS, CARS, AMMO, charOf, carOf } from './fleet.js';","import { makeFleet, CHARS, CARS, AMMO, charOf, carOf } from './fleet.js';\nimport { COURSES, layCourse, layCut } from './racing/courses.js';")
rep("const KEY = '-' + WORLD + '-laser'; // best times are kept per world; the ones from before the lasers don't compare","const KEY = '-' + WORLD + '-long'; // best times are kept per world; the ones from before the courses became longer don't compare")
# ships
a=s.index("// ---------------- the ship graveyard: five wrecks"); b=s.index("const HULLS = []; // closed walls")
s=s[:a]+"""// ---------------- the ship graveyard. The wrecks: h: half the length, tw: half width of the way through, hw: half width of the hull, top: height of the way through
const HULKS = { carrier: { h: 86, tw: 12, hw: 35, top: 13.4 }, 'ring cruiser': { h: 66, tw: 11.6, hw: 21.5, top: 14 }, freighter: { h: 76, tw: 13, hw: 34, top: 15, open: true }, leviathan: { h: 62, tw: 11.4, hw: 23, top: 14 }, battleship: { h: 92, tw: 12, hw: 37, top: 13.4, gap: 13 } };
// where they lie: [name, x, z, direction]. A race leads right through seven of them; capture the flag: three lie on the three paths, two beside them
const SHIPS = (!DUST ? [] : CTF ? [['carrier', 165, 262, -.22], ['ring cruiser', 0, 165, 0], ['freighter', -165, -262, -.22], ['leviathan', 0, -165, Math.PI], ['battleship', 0, 0, 0]] : COURSES.dust.ships).map(([name, x, z, a]) => ({ name, ...HULKS[name], x, z, tx: Math.cos(a), tz: Math.sin(a) }));
"""+s[b:]
a=s.index("function dustCourse() {"); b=s.index("const CITY_AZ = .12;"); s=s[:a]+s[b:]
# the course
a=s.index("const PATH_X = [], PATH_Z = [], PATH_TX = [], PATH_TZ = [];"); b=s.index("// The course is one closed loop; the lists simply repeat it")
s=s[:a]+"""// the course: one point per metre, and the direction there. Those of the other worlds are in racing/courses.js
const COURSE = COURSES[WORLD] || COURSES.forest, LAID = CY && !CTF ? CY : layCourse(COURSE), LOOP = LAID.X.length; // LOOP: metres in one lap
const PATH_X = [...LAID.X], PATH_Z = [...LAID.Z], PATH_TX = [...LAID.TX], PATH_TZ = [...LAID.TZ];
// the shortcuts: narrower side ways [metres along the course where they leave it and come back]; P: one point per metre, n: how long
const CUT_W = 4.6, CUTS = CTF || CY ? [] : COURSE.cuts.map(c => { const P = layCut(LAID, c); return { a: c[0], b: c[1], P, n: P.length - 1 }; });
"""+s[b:]
rep("for (const A of [PATH_X, PATH_Z, PATH_TX, PATH_TZ]) { const n = MAX_LAPS * LOOP + Math.min(240, A.length - LOOP); A.length = LOOP; for (let i = LOOP; i < n; i++) A.push(A[i - LOOP]); }","for (const A of [PATH_X, PATH_Z, PATH_TX, PATH_TZ]) for (let i = LOOP; i < MAX_LAPS * LOOP + 240; i++) A.push(A[i - LOOP]);")
a=s.index("// distance-to-trail field on a 4 m grid"); b=s.index("function trailIndex(x, z) {")
s=s[:a]+"""// how far each place is from the road (from the middle of a shortcut 3 m more: it is that much narrower), on a 4 m grid. DFI: which metre of the course is the nearest, DFC: 1 = it is a shortcut
const DF_C = 4, DF_MIN = DESERT || CTF || FOREST || CANYON ? -560 : -460, DF_N = -DF_MIN / 2 + 1;
const DF = new Float32Array(DF_N * DF_N).fill(1e18), DFI = new Int32Array(DF_N * DF_N).fill(-1), DFC = new Uint8Array(DF_N * DF_N);
{
  const near = (x, z, rr, fn) => {
    const ci = Math.round((x - DF_MIN) / DF_C), cj = Math.round((z - DF_MIN) / DF_C), b0 = Math.max(0, cj - rr), b1 = Math.min(DF_N - 1, cj + rr);
    for (let a = Math.max(0, ci - rr); a <= Math.min(DF_N - 1, ci + rr); a++) for (let b = b0, dx = DF_MIN + a * DF_C - x; b <= b1; b++) { const dz = DF_MIN + b * DF_C - z; fn(a * DF_N + b, dx * dx + dz * dz); }
  };
  for (let i = 0; i < LOOP; i += 2) near(PATH_X[i], PATH_Z[i], 31, (k, q) => { if (q < DF[k]) { DF[k] = q; DFI[k] = i; } });
  for (let k = 0; k < DF.length; k++) DF[k] = DF[k] < 1e17 ? Math.sqrt(DF[k]) : 1e9;
  for (const C of CUTS) for (let j = 0; j <= C.n; j += 2) near(...C.P[j], 13, (k, q) => { const d = Math.sqrt(q) + HALF_W - CUT_W; if (d < DF[k]) { DF[k] = d; DFI[k] = C.a + Math.round((C.b - C.a) * j / C.n); DFC[k] = 1; } });
}
const trailDist = (x, z) => CTF ? laneDist(x, z) : pathDist(x, z); // the road: the course with its shortcuts, or the three paths
function pathDist(x, z) {
  const fx = (x - DF_MIN) / DF_C, fz = (z - DF_MIN) / DF_C;
  const a = clamp(Math.floor(fx), 0, DF_N - 2), b = clamp(Math.floor(fz), 0, DF_N - 2), u = fx - a, v = fz - b;
  const k = a * DF_N + b;
  return lerp(lerp(DF[k], DF[k + DF_N], u), lerp(DF[k + 1], DF[k + DF_N + 1], u), v);
}
const inCut = (x, z) => CUTS.length > 0 && pathDist(x, z) < HALF_W && DFC[clamp(Math.round((x - DF_MIN) / DF_C), 0, DF_N - 1) * DF_N + clamp(Math.round((z - DF_MIN) / DF_C), 0, DF_N - 1)] === 1; // on a shortcut
"""+s[b:]
# statues
a=s.index("    const turn = (a, n) => { let m = 0; for (let i = a; i < a + n; i += 6)"); b=s.index("    CAST.forEach((name, k) => { let best = null;")
s=s[:a]+"""    const bi = COURSE.giant; put(STRIDER, PATH_X[bi], PATH_Z[bi], Math.atan2(-PATH_TX[bi], -PATH_TZ[bi]), bi); // the titan stands over the road
"""+s[b:]
rep("if (pathDist(x, z) < r + 9 && pathDist(x, z) < 1e8 || STATUES.some","if (trailDist(x, z) < r + 9 || STATUES.some")
# gates
a=s.index("if (CTF); else if (CANYON) for (const i of CY.gates) GATES.push"); b=s.index("const GATE_HALF = 6.2;")
s=s[:a]+"if (!CTF) for (const i of (CY || COURSE).gates) GATES.push({ i, passed: false, missed: false });\n"+s[b:]
# ramps
a=s.index("  // a race: the course itself climbs up and jumps, on the straightest pieces between two gates"); b=s.index("for (const q of STATUES) if (q.name === STRIDER) for (const d of CTF")
s=s[:a]+"""  // a race: the course itself climbs up and jumps. a: where the ramp begins
  const f = s => { const i = clamp(Math.floor(s), 0, NP - 2), t = s - i; return [lerp(PATH_X[i], PATH_X[i + 1], t), lerp(PATH_Z[i], PATH_Z[i + 1], t)]; }; f.len = NP;
  const KIND = FOREST ? ['log', 'top', 'gap'] : DARKW ? ['bones', 'obelisk', 'gap'] : MEGA ? ['obelisk', 'gap'] : SHROOM ? ['horn', 'gap', 'far'] : ['mount', 'gap']; let n = 0;
  if (DUST) COURSE.ramps.forEach(([a], k) => { const e = GATES.find(g => g.i > a).i, L = Math.round(clamp((e - a) * .32, 34, 54) / 2) * 2; clearway(f, a - 26, a, 4); addDeck(f, a, a + L, [[0, 0], [10, 1.6], [L, L * .27]], k % 3 === 2 ? { hw: 6.6, engines: true } : HULK([ORANGE_P, TEAL_P][k % 2])); clearway(f, a + L, Math.min(e, a + L + 80)); HIGH.push([f, a + L + 16, L * .27 + 4]); });
  else for (const [a, how] of COURSE.ramps) {
    const kind = how === 'pass' ? how : KIND[n++ % KIND.length];
    if (kind === 'log' || kind === 'horn' || kind === 'mount' || kind === 'obelisk' || kind === 'bones') { const L = 60; clearway(f, a - 26, a, 4); addDeck(f, a, a + L, kind === 'mount' ? [[0, 0], [10, 2], [44, 13], [60, 16.5]] : [[0, 0], [10, 1.8], [L, 15]], kind === 'log' ? LOG : kind === 'bones' ? BONES : kind === 'obelisk' ? OBELISK : kind === 'horn' ? HORN : MOUNT(10, 12)); HIGH.push([f, a + L + 18, 19], [f, a + 30, 0]); clearway(f, a + L, a + 145); }
    else if (kind === 'top') { addDeck(f, a, a + 50, [[0, 0], [36, 11], [50, 13.4]], TOPLOG); addDeck(f, a + 74, a + 122, [[0, 9], [14, 9], [48, 0]]); HIGH.push([f, a + 62, 16]); }
    else if (kind === 'gap') { addDeck(f, a, a + 48, [[0, 0], [34, 10], [48, 12.4]]); addDeck(f, a + 72, a + 120, DECK_STYLE === 'rock' ? [[0, 0], [8, 8.2], [16, 9], [48, 0]] : [[0, 8.6], [14, 8.8], [48, 0]]); HIGH.push([f, a + 60, 15]); if (SHROOM) CAPS.push({ f, s: a + 60, top: 5.5, r: 5, up: 13 }); }
    else if (kind === 'far') { addDeck(f, a, a + 50, [[0, 0], [12, 2], [50, 13]]); HIGH.push([f, a + 68, 17]); clearway(f, a + 50, a + 130); if (SHROOM) CAPS.push({ f, s: a + 116, top: 1.65, r: 4.2, up: 11 }); }
    else { addDeck(f, a, a + 120, [[0, 0], [38, 11.5], [60, 9], [84, 11.5], [120, 0]], { open: [40, 80, 7.5] }); HIGH.push([f, a + 60, 0]); }
  }
}
"""+s[b:]
# arches of the forest: over every ramp, in the middle between two gates, and over the shortcuts
rep("  else for (let i = 215; i < LOOP - 60; i += 150) arch(PATH_X[i], PATH_Z[i], Math.atan2(PATH_TX[i], PATH_TZ[i]));","""  else {
    const at = GATES.slice(1).map((g, k) => [GATES[k].i, g.i]).filter(([a, b]) => b - a > 120).map(([a, b]) => { const r = COURSE.ramps.find(q => q[0] > a && q[0] < b); return r ? r[0] + 61 : (a + b) >> 1; }); // over every ramp, else in the middle between two gates
    for (const i of at) arch(PATH_X[i], PATH_Z[i], Math.atan2(PATH_TX[i], PATH_TZ[i])); for (const C of CUTS) { const j = C.n >> 1; arch(...C.P[j], Math.atan2(C.P[j + 1][0] - C.P[j - 1][0], C.P[j + 1][1] - C.P[j - 1][1])); }
  }""")
# plants: nothing grows on a shortcut; more of everything that is counted along the road
rep("!CTF && (on ? road < 3.5 || R() > .22 || nearGate(trailIndex(x, z)) : road < HALF_W + 3)","!CTF && (on ? road < 3.5 || R() > .22 || nearGate(trailIndex(x, z)) || inCut(x, z) : road < HALF_W + 3)")
rep("if (d < HALF_W) { if (d < 2.2 || nearGate(idx)) continue; prob = .085; }","if (d < HALF_W) { if (d < 2.2 || nearGate(idx) || inCut(x, z)) continue; prob = .085; }")
rep("on = d < HALF_W + 2; if (on && near) continue;","on = d < HALF_W + 2; if (on && (near || inCut(x, z))) continue;")
rep("if (d < HALF_W) { if (nearGate(idx)) continue; prob = d < 2.4 ? 0.07 : 0.13; }","if (d < HALF_W) { if (nearGate(idx) || inCut(x, z)) continue; prob = d < 2.4 ? 0.07 : 0.13; }")
rep("const SP = 15, m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion(), Y = V3(0, 1, 0), names = Object.keys(TYPES);\n  for (let gx = -440; gx < 440; gx += SP) for (let gz = -440; gz < 440; gz += SP) {","const SP = 15, E = CTF ? 440 : 555, m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion(), Y = V3(0, 1, 0), names = Object.keys(TYPES);\n  for (let gx = -E; gx < E; gx += SP) for (let gz = -E; gz < E; gz += SP) {")
rep("  const N = 130, jm = new THREE.ShaderMaterial(","  const N = CTF ? 130 : 195, jm = new THREE.ShaderMaterial(")
rep("(DETAILED ? 30000 : 15000) * (CTF || FOREST ? 1.7 : 1)","(DETAILED ? 30000 : 15000) * (CTF || FOREST ? 1.7 : 1.5)")
rep("  const n = 90, im = new THREE.InstancedMesh(geo, mat, n);","  const n = CTF ? 90 : 135, im = new THREE.InstancedMesh(geo, mat, n);")
# progress along the course, also on a shortcut
a=s.index("function nearestIdx(x, z, from) {"); b=s.index("}\n",s.index("  return best;",a))+2; print(s[a:b])
s=s[:a]+"""// which metre of the course is the nearest? From the last known place on, so that another part of the course that happens to be close does not count.
// A shortcut counts like the piece of the course that it leaves out. WAY: how far away the middle of the way is, and its direction there
const WAY = { off: 0, tx: 0, tz: 1, cut: null };
function nearestIdx(x, z, from) {
  let best = from, bd = 1e12;
  for (let i = Math.max(0, from - 40); i <= Math.min(NP - 1, from + 60); i++) { const d = (PATH_X[i] - x) ** 2 + (PATH_Z[i] - z) ** 2; if (d < bd) { bd = d; best = i; } }
  WAY.tx = PATH_TX[best]; WAY.tz = PATH_TZ[best]; WAY.cut = null;
  const l = from % LOOP; for (const C of CUTS) { if (l < C.a - 40 || l > C.b + 40) continue;
    let k = -1; for (let j = 0; j <= C.n; j++) { const d = (C.P[j][0] - x) ** 2 + (C.P[j][1] - z) ** 2; if (d < bd) { bd = d; k = j; } }
    if (k >= 0) { best = from - l + C.a + Math.round((C.b - C.a) * k / C.n); const [ax, az] = C.P[Math.max(0, k - 2)], [bx, bz] = C.P[Math.min(C.n, k + 2)], q = Math.hypot(bx - ax, bz - az); WAY.tx = (bx - ax) / q; WAY.tz = (bz - az) / q; WAY.cut = C; } }
  WAY.off = Math.sqrt(bd); return best;
}
"""+s[b:]
rep("  const off = Math.hypot(S.x - PATH_X[S.idx], S.z - PATH_Z[S.idx]);\n  const dirDot = Math.sin(S.yaw) * PATH_TX[S.idx] + Math.cos(S.yaw) * PATH_TZ[S.idx];","  const off = WAY.off, dirDot = Math.sin(S.yaw) * WAY.tx + Math.cos(S.yaw) * WAY.tz;")
open(F,'w',encoding='utf-8').write(s); print('ok',len(s))
