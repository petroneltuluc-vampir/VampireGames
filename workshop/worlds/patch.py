import re,sys
s=open('old-flight.html').read(); bad=[]
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: bad.append((c,a[:120])); return
    s=s.replace(a,b)
def cut(a,b,new=''):
    global s
    i=s.find(a); j=s.find(b,i+1) if i>=0 else -1
    if i<0 or j<0 or s.count(a)!=1: bad.append(('cut',i,j,s.count(a),a[:90],b[:60])); return
    s=s[:i]+new+s[j:]
R("APP_VERSION = '32'","APP_VERSION = '33'")
# ---- world and mode
cut("const TRACK = (() =>","if (!isTouch) { $('howTilt')","""// Four worlds, and in each of them two games: a race along a course with gates, or capture the flag in an open world.
// TRACK is both together, for example 'desert-race'. The names from before there were two games everywhere still work.
const TRACK = (() => {
  const old = { forest: 'forest-flag', open: 'mushroom-flag', desert: 'desert-race', dust: 'dust-race', mushroom: 'mushroom-race' };
  for (const t of [new URLSearchParams(location.search).get('track'), store.get('track', null)]) { const q = old[t] || t; if (/^(forest|desert|dust|mushroom)-(race|flag)$/.test(q)) return q; }
  return 'forest-flag';
})();
const [WORLD, MODE] = TRACK.split('-'), CTF = MODE === 'flag'; // CTF: capture the flag, a wide world without a course
const FOREST = WORLD === 'forest', SHROOM = WORLD === 'mushroom', DUST = WORLD === 'dust', DESERT = WORLD === 'desert' || DUST, // the ship graveyard is a desert of its own
  VALLEY = SHROOM && CTF; // the mushroom world without a road, with ponds, crystals and two giants
const WORLD_NAMES = { forest: 'Alien forest', desert: 'Alien desert', dust: 'Ship graveyard', mushroom: 'Glowing mushrooms' };
const trackName = WORLD_NAMES[WORLD] + (CTF ? ', capture the flag' : ', race');
const KEY = '-' + WORLD + '-laser'; // best times are kept per world; the ones from before the lasers don't compare
""")
R("if (CTF) [[1, 1, 1, 1]","if (FOREST) [[1, 1, 1, 1]")
R("CTF ? 0.0046 : OPEN ? 0.0056 :","FOREST ? 0.0046 : VALLEY ? 0.0056 : CTF && !DUST ? 0.0044 :")
R("OPEN || DUST ? 1100 : DESERT ? 380 : 320)","CTF || DUST || FOREST ? 1100 : DESERT ? 380 : 320)")
R("CTF ? new THREE.Vector3(-0.5, 0.62, 0.5)","FOREST ? new THREE.Vector3(-0.5, 0.62, 0.5)")
R("const w = CTF ? 95 : DUST","const w = FOREST ? 95 : DUST"); R("SC.far = CTF ? 340 : 260","SC.far = FOREST ? 340 : 260")
# ---- the course
cut("// The open world: a round valley with two giant","// the alien forest: two bases","""// Capture the flag: a round valley. The mushroom valley has a giant behind each base, in its colour.
const WORLD_R = 370, GIANTS = VALLEY ? [{ x: -322, z: 0, col: '#ffc23d' }, { x: 322, z: 0, col: '#4fb4ff' }] : [];
const PONDS = VALLEY ? [[-45, 235, 34], [70, -78, 25], [-215, -215, 27], [235, 215, 30], [-70, 80, 22], [40, -270, 26]] : []; // x, z, radius
const RINGS = !CTF ? [] : VALLEY ? [[0, 0], [-150, -45], [150, 45], [-140, 270], [150, -270], [215, -190], [-215, 190]] : [[0, 0]]; // here several things to collect lie together; circles of small mushrooms in the mushroom valley
const CRYSTALS = VALLEY ? [[-20, -95], [185, 85], [-185, -85], [-110, -300], [100, 295], [290, 110], [-290, -110], [-20, 85], [120, -215], [-120, 215]] : [];

""")
R("// the alien forest: two bases with a flag each, and three wide bright paths from one to the other.","// two bases with a flag each, and three wide paths from one to the other.")
cut("const laneZ = (A, x)","const DOME_R","""// how much of its swing a path has at x, and how steep it is there. In the ship graveyard the paths run straight in the middle, through the ships
const laneF = DUST ? x => { const t = clamp((Math.abs(x) - 92) / 173, 0, 1); return .5 + .5 * Math.cos(t * Math.PI); } : x => Math.cos(clamp(x / 265, -1, 1) * Math.PI / 2);
const laneS = DUST ? x => { const t = clamp((Math.abs(x) - 92) / 173, 0, 1); return .5 * Math.PI / 173 * Math.sin(t * Math.PI); } : x => Math.PI / 530 * Math.sin(clamp(x / 265, -1, 1) * Math.PI / 2);
const laneZ = (A, x) => A * laneF(x);
const laneDist = (x, z) => { if (Math.abs(x) > 265) return Math.hypot(Math.abs(x) - 265, z); const f = laneF(x), g = laneS(x); return Math.min(...LANES.map(A => Math.abs(z - A * f) / Math.hypot(1, A * g))); }; // how far the middle of the nearest path is
""")
cut("function loopR(th)","// ---------------- the ship graveyard: five wrecks")
R("for (const s of SHIPS) { s.x = Math.cos(s.a) * s.d; s.z = Math.sin(s.a) * s.d; s.tx = -Math.sin(s.a + s.b); s.tz = Math.cos(s.a + s.b); }","""for (const s of SHIPS) { s.x = Math.cos(s.a) * s.d; s.z = Math.sin(s.a) * s.d; s.tx = -Math.sin(s.a + s.b); s.tz = Math.cos(s.a + s.b); }
if (CTF) for (const s of SHIPS) { // capture the flag: three ships lie on the three paths, two beside them
  const [x, z, a] = { battleship: [0, 0, 0], 'ring cruiser': [0, 165, 0], leviathan: [0, -165, Math.PI], carrier: [165, 262, -.22], freighter: [-165, -262, -.22] }[s.name]; s.x = x; s.z = z; s.tx = Math.cos(a); s.tz = Math.sin(a);
}""")
R("  if (DUST) { const L = dustCourse()","  if (DUST && !CTF) { const L = dustCourse()")
cut("    if (GIANT) { const q = loopR","    const r = SHROOM ? 292")
R(", t2 = th + .19;",";")
R(": 205 + 55 * Math.sin(3 * th + 0.4) + 16 * Math.sin(8 * th + 1.3); // the forest: only for the flight behind the menu",": 262 + 54 * Math.sin(3 * th + 0.4) + 20 * Math.sin(5 * th + 1.3) + 7 * Math.sin(9 * th + 2);")
R("DF_MIN = DESERT || OPEN ? -560","DF_MIN = DESERT || CTF || FOREST ? -560")
R("const trailDist = (x, z) => OPEN ? 60 : pathDist(x, z); // the open world has no road","const trailDist = (x, z) => CTF ? laneDist(x, z) : pathDist(x, z); // the road: the course, or the three paths")
cut("function groundH(x, z) {","  if (DUST) { // long dunes","""const smooth = t => t * t * (3 - 2 * t);
const rimH = (x, z) => { const rim = Math.max(0, Math.hypot(x, z) - WORLD_R - 6); return Math.min(75, rim * rim * .018 + rim * .12); }; // steep slopes all around an open world
function groundH(x, z) {
  let h = baseH(x, z) + (CTF || FOREST ? rimH(x, z) : 0);
  for (const [fx, fz, fr, fh] of FLATS) { const dx = x - fx, dz = z - fz, q = dx * dx + dz * dz; if (q < fr * fr * 2.9) h = lerp(fh, h, smooth(clamp((Math.sqrt(q) / fr - 1) / .7, 0, 1))); }
  return h;
}
function baseH(x, z) { // the hills of each world
  if (FOREST) return 15 * fbm(x / 210 + 7, z / 210, 2) - 7.5;
  if (VALLEY) return 17 * fbm(x / 210 + 3, z / 210, 3) - 8.5 + 1.5 * vnoise(x / 30, z / 30);
""")
cut("const smooth = t => t * t * (3 - 2 * t);\nfunction openH","for (const [x, z, q] of PONDS) FLATS.push","")
R("FLATS.push([x, z, q, openH(x, z) - .8])","FLATS.push([x, z, q, baseH(x, z) - .8])")
R("{ g.y = openH(g.x, g.z); FLATS.push([g.x, g.z, 34, g.y]); }","{ g.y = baseH(g.x, g.z); FLATS.push([g.x, g.z, 30, g.y]); }")
R("FLATS.push([T.x, T.z, 25, openH(T.x, T.z)]); FLATS.push([0, 0, 42, openH(0, 0)]); }","FLATS.push([T.x, T.z, 25, baseH(T.x, T.z)]); if (FOREST) FLATS.push([0, 0, 42, baseH(0, 0)]); }")
# ---- ground
R("const S = OPEN ? 1200 : DUST ? 1323 : DESERT ? 1120 : 900, T = OPEN || DUST ? 13 : DESERT ? 11 : 9, size = S / T, segs = CTF ? (DETAILED ? 42 : 30) : OPEN ? (DETAILED ? 32 : 22) :","const S = DUST ? 1323 : CTF || FOREST ? 1200 : DESERT ? 1120 : 900, T = CTF || FOREST || DUST ? 13 : DESERT ? 11 : 9, size = S / T, segs = FOREST ? (DETAILED ? 42 : 30) : CTF ? (DETAILED ? 34 : 24) :")
R("if (OPEN) { cMoss.set('#37a890'); cNeedle.set('#3a54ac'); cDark.set('#28347c'); }","if (VALLEY) { cMoss.set('#37a890'); cNeedle.set('#3a54ac'); cDark.set('#28347c'); cTrail.set('#7a5fb0'); }")
R("if (CTF) alienGround(m);","if (FOREST) alienGround(m);")
R("      const n = fbm(x / 22, z / 22, 3);\n","      if (FOREST) { col[i * 3] = Math.min(1, d / 40); continue; } // not a colour: how far the road is, for the shader\n      const n = fbm(x / 22, z / 22, 3);\n")
R("      if (GIANT) { // each part","      if (VALLEY) { // each part")
R("(OPEN ? .42 : .5)) * 3.4, 0, 1), 2) * (OPEN ? .5 : .35) : 0;","(VALLEY ? .42 : .5)) * 3.4, 0, 1), 2) * (VALLEY ? .5 : .35) : 0;")
R("if (OPEN) { const b = .5 + .5 * vnoise(x / 40, z / 40); gl.set([.015 * b + .05 * moss, .05 * b + .75 * moss, .085 * b + .62 * moss], i * 3); continue; }","if (VALLEY) { const b = .5 + .5 * vnoise(x / 40, z / 40); gl.set([.015 * b + .05 * moss, .05 * b + .75 * moss + .7 * edge, .085 * b + .62 * moss + .66 * edge], i * 3); continue; }")
R("rd[i] = OPEN ? lerp(8.4, 7.05, clamp((fbm(pos.getX(i) / 34 + 5, pos.getZ(i) / 34, 2) - .3) * 2.6, 0, 1)) : Math.min(60, trailDist(pos.getX(i), pos.getZ(i))); // open world: faint threads of light all over the ground","{ const x = pos.getX(i), z = pos.getZ(i), d = Math.min(60, trailDist(x, z)); rd[i] = VALLEY ? Math.min(d, lerp(8.4, 7.05, clamp((fbm(x / 34 + 5, z / 34, 2) - .3) * 2.6, 0, 1))) : d; } // the valley: faint threads of light all over the ground")
R("  float d = 1e3; ${'0., 165., -165.'","  float d = vColor.r*40.; ${!CTF ? '' : 'd = 1e3; ' + '0., 165., -165.'")
i=s.find("d = min(d, abs(p.y - (${A})"); j=s.find("float edge = d + (sn2(p*.11)",i); seg=s[i:j]
seg2=seg.replace(").join(' ')} d = mix(",").join(' ') + `d = mix(").replace("- 13.));\n","- 13.));`}\n")
if seg==seg2: bad.append('ground shader')
s=s[:i]+seg2+s[j:]
# ---- things in the world
R("const g = CTF ? new THREE.SphereGeometry(1, 16, 11)","const g = FOREST ? new THREE.SphereGeometry(1, 16, 11)")
R("if (DUST) for (const s of SHIPS) for (const k of [-1, 1]) { const o = k","if (CTF); else if (DUST) for (const s of SHIPS) for (const k of [-1, 1]) { const o = k")
R("else if (!OPEN) for (let i = 140;","else for (let i = 140;")
R("function nearGate(idx) { for","const nearBase = (x, z, m) => CTF && TEAMS.some(T => Math.hypot(x - T.x, z - T.z) < m);\nfunction nearGate(idx) { if (CTF) return false; for")
R("if (CTF) {\n  for (const t in TYPES) TYPES[t].store = makeStore();","if (FOREST) {\n  for (const t in TYPES) TYPES[t].store = makeStore();")
i=s.find("  for (const A of LANES) for (const x of A ? [-185, -95"); j=s.find("\n",i)
s=s[:i]+"""  const arch = (x, z, yaw) => { const s = rnd(1.02, 1.2); put('arch', x, z, s, yaw, tintAt(x), 1); for (const k of [-1, 1]) collAdd(x + Math.cos(yaw) * k * 11.6 * s, z - Math.sin(yaw) * k * 11.6 * s, 1.5 * s, 14); };
  if (CTF) for (const A of LANES) for (const x of A ? [-185, -95, 0, 95, 185] : [-170, -95, 95, 170]) arch(x, laneZ(A, x), Math.atan2(2, laneZ(A, x + 1) - laneZ(A, x - 1)));
  else for (let i = 215; i < LOOP - 60; i += 150) arch(PATH_X[i], PATH_Z[i], Math.atan2(PATH_TX[i], PATH_TZ[i]));"""+s[j:]
R("k < 9000 && TREES.length < 420; k++)","k < (CTF ? 9000 : 26000) && TREES.length < (CTF ? 420 : 760); k++)")
R("out = d > WORLD_R + 12, gap = out ? 27 : 30 + 26 * vnoise(x / 80 + 4, z / 80);","out = d > WORLD_R + 12, road = trailDist(x, z), beside = !CTF && road < 46, on = !CTF && road < HALF_W, gap = beside ? 13 : out ? 27 : 30 + 26 * vnoise(x / 80 + 4, z / 80);")
R("!out && (laneDist(x, z) < LANE_W + 9 || Math.hypot(x, z) < DOME_R + 18 || TEAMS.some(t => Math.hypot(x - t.x, z - t.z) < 44)) ||","!out && CTF && (road < LANE_W + 9 || Math.hypot(x, z) < DOME_R + 18 || nearBase(x, z, 44)) || !CTF && (on ? road < 3.5 || R() > .22 || nearGate(trailIndex(x, z)) : road < HALF_W + 3) ||")
R("const near = !out && laneDist(x, z) < 30, s = rnd(.72, 1.2) * (near ? .9 : 1.1)","const near = !out && road < 30, s = rnd(.72, 1.2) * (on ? .6 : near ? .9 : 1.1)")
R("  { // the middle of the world: three crossing arches","  if (CTF) { // the middle of the world: three crossing arches")
R("  if (OPEN) { // far apart, so there is room","  if (VALLEY) { // far apart, so there is room")
R("    const free = (x, z, m) => GIANTS.every(","    const free = (x, z, m) => trailDist(x, z) > HALF_W + 5 && !nearBase(x, z, 40) && GIANTS.every(")
R("Math.hypot(x - g.x, z - g.z) > 44 + m)","Math.hypot(x - g.x, z - g.z) > 40 + m)")
R("|| !free(x, z, 0) || pathDist(x, z) < 4 || Math.hypot(x - PATH_X[30], z - PATH_Z[30]) < 34)) continue;","|| !free(x, z, 0))) continue;")
R("if (pathDist(sx, sz) < 4) continue;","if (trailDist(sx, sz) < 4) continue;")
R("off = rnd(-26, 26), at = OPEN ? inWorld()","off = rnd(-26, 26), at = CTF ? inWorld()"); R("z1 = rnd(.55, 1.5) * (OPEN ? 1.35 : 1)","z1 = rnd(.55, 1.5) * (CTF ? 1.35 : 1)")
R("d = trailDist(x, z); if (d > 118 || inShip(x, z, 12)) continue;","d = trailDist(x, z); if ((CTF ? Math.hypot(x, z) > WORLD_R + 50 || nearBase(x, z, 40) || Math.hypot(x, z) < 20 : d > 118) || inShip(x, z, 12)) continue;")
R("if (R() > (on ? .4 : clamp((group - .3) * 1.5, .1, .62))) continue;","if (R() > (on ? CTF ? 0 : .4 : clamp((group - .3) * 1.5, .1, .62) * (CTF ? .5 : 1))) continue;")
R("  buildShips();\n} else if (DESERT)","""  buildShips();
  // capture the flag: the hulls are solid for everything, so nobody and no laser gets through the walls
  if (CTF) for (const [s, a, b] of HULLS) for (const k of [-1, 1]) { const at = (u, w, r) => collAdd(s.x + s.tx * u - s.tz * w * k, s.z + s.tz * u + s.tx * w * k, r, 14), m = (s.tw + s.hw) / 2, q = (s.hw - s.tw) / 2; for (let u = a + 1.6; u <= b - 1.4; u += 1.6) { at(u, s.tw + 1.6, 1.6); at(u, s.hw - 1.6, 1.6); } if (q > 1.6) for (let u = a + q; u <= b - q + 1; u += 3) at(u, m, q); for (let w = s.tw + 1.6; w <= s.hw - 1.6; w += 1.6) { at(a + 1.6, w, 1.6); at(b - 1.6, w, 1.6); } }
} else if (DESERT)""")
R("const d = trailDist(x, z); if (d > 120) continue;","const d = trailDist(x, z); if (CTF ? Math.hypot(x, z) > WORLD_R + 70 || nearBase(x, z, 40) || Math.hypot(x, z) < 26 || d < HALF_W + 3 : d > 120) continue;")
R("    if (R() > prob) continue;\n    let h = rnd(3.5, 11)","    if (CTF) prob = Math.hypot(x, z) > WORLD_R + 12 ? .3 : clamp((group - .42) * 1.1, .022, .26); // room to fly between them\n    if (R() > prob) continue;\n    let h = rnd(3.5, 11)")
R("if (R() < .05 && d > HALF_W + 6)","if (R() < (CTF ? .3 : .05) && d > HALF_W + 6)")
R("SHROOM ? shroomFlora() : CTF ? alienFlora()","SHROOM ? shroomFlora() : FOREST ? alienFlora()")
R("* (OPEN ? 1.7 : 1), inPond","* (CTF || FOREST ? 1.7 : 1), inPond")
R("if (OPEN) { [x, z] = inWorld(); if (vnoise(x / 26 + 3, z / 26) < (CTF ? .62 : .42) || (CTF && R() < .55) || inPond(x, z) || (CTF && (TEAMS.some(T => Math.hypot(x - T.x, z - T.z) < 12) || collide(x, z, .3) < 0))) continue; }","if (CTF || FOREST) { [x, z] = inWorld(); if (vnoise(x / 26 + 3, z / 26) < (FOREST ? .62 : .42) || (FOREST && R() < .55) || inPond(x, z) || nearBase(x, z, 12) || (FOREST && collide(x, z, .3) < 0)) continue; }")
R("if (CTF && (R() > .1 || laneDist(x, z) < LANE_W + 3)) continue;","if (FOREST && (R() > .1 || trailDist(x, z) < LANE_W + 3)) continue;")
R("if (R() < (CTF ? 1 : DESERT","if (R() < (FOREST ? 1 : DESERT"); R("CTF ? s * .85 : s, s));","FOREST ? s * .85 : s, s));"); R(": CTF ? rnd(1.1, 2.7) :",": FOREST ? rnd(1.1, 2.7) :")
R("  if (CTF) for (let k = 0; k < 9000; k++) { // small plants","  if (FOREST) for (let k = 0; k < 9000; k++) { // small plants")
R("if (bed < .55 || laneDist(x, z) < LANE_W + 2 || TEAMS.some(T => Math.hypot(x - T.x, z - T.z) < 20) ||","if (bed < .55 || trailDist(x, z) < LANE_W + 2 || nearBase(x, z, 20) ||")
R("    if (OPEN) { // most of them in beds","    if (VALLEY) { // most of them in beds")
R("[[rockGeo, CTF ? paint","[[rockGeo, FOREST ? paint"); R("[[F.geo, CTF ? paint","[[F.geo, FOREST ? paint")
R("const LOD_FULL = CTF ? {","const LOD_FULL = FOREST ? {"); R(": OPEN ? { near: 78",": VALLEY ? { near: 78"); R("DESERT ? { near: 90, far: 260,","DESERT ? { near: 90, far: CTF ? 340 : 260,")
R("if (!DESERT && !CTF) {","if (SHROOM) {"); R("const at = OPEN ? inWorld() : null, x = at ? at[0] : PATH_X[i] - PATH_TZ[i] * off","const at = CTF ? inWorld() : null, x = at ? at[0] : PATH_X[i] - PATH_TZ[i] * off")
R("if (!OPEN) makeGate(LINE_I, true);","if (!CTF) makeGate(LINE_I, true);")
R("the forest: the two bases and their flags","the two bases and their flags")
R("if (GIANT) {\n  const looks","if (VALLEY) {\n  const looks")
cut("    // a beam of light into the sky, and a ring on the ground","    const beam = beamMat(g.col);","    // a beam of light into the sky\n")
R("bm.renderOrder = 6; scene.add(bm); g.beam = beam;","bm.renderOrder = 6; scene.add(bm); beam.uniforms.a.value = .4;")
cut("    const ringMat = new THREE.MeshBasicMaterial({ color: g.col","  });\n  // ponds of shining water")
R("if (pathDist(x, z) < 5) continue;","if (trailDist(x, z) < HALF_W + 2) continue;")
R("P = CTF ? ['#f4ffd8'","P = FOREST ? ['#f4ffd8'")
R("  if (OPEN) for (const s of [-1, 1]) { // the pulse lasers","  for (const s of [-1, 1]) { // the pulse lasers")
# ---- rules
R("let ENDLESS = false; // open world only","let ENDLESS = false; // capture the flag only")
R("ENDLESS = OPEN && n === NO_END","ENDLESS = CTF && n === NO_END")
R("if (OPEN) { TKEY = KEY + '-' + LAPS + 'laps-laser'; S.best = store.get('best' + TKEY, null); return; } // here a best score, not a time","S.best = null; if (CTF) return;")
R("const lapText = n => CTF ? CTFLAPS(n) : n === NO_END || n === 1e6 ? 'no end' : n +","const lapText = n => CTF ? CTFLAPS(n) : n +")
cut("// ---------------- open world: laps around the giants","const timesText","// ---------------- the open world\n")
R("const ptText = n => n + (n === 1 ? ' point' : ' points');\n","")
cut("// has o flown around the giant","function edgeStep(o, dt)")
cut("function openStep(dt) {","// ---------------- ways through the forest:","""function openStep(dt) { if (edgeStep(S, dt) && S.msgT <= 0) showMsg('The edge of the ' + PLACE, 'You are turned around', .6); }
const PLACE = FOREST ? 'forest' : SHROOM ? 'valley' : 'desert', THING = FOREST ? 'tree' : SHROOM ? 'mushroom' : DUST ? 'wreck' : 'rock';
// The game ends for everybody at the same moment: when a team has enough flags, or when it is ended by hand.
function flagFinish() {
  S.state = 'done'; S.fin = S.t; $('pause').classList.add('hide');
  if (NET.role) netSend({ t: 'fin', id: NET.id, raceId: RACE.id, time: S.t });
  sfx.finish(); if (NET.role !== 'guest') { CT.over = true; ctfSend(); } ctfFinish(); setTimeout(() => { if (S.state === 'done') showDone(); }, 1500);
}
""")
R("  if (OPEN) { openFinish(); return; }","  if (CTF) { flagFinish(); return; }")
R("// ---------------- ways through the forest:","// ---------------- ways through the open world:")
R("// ================================================================ the forest: capture the flag","// ================================================================ capture the flag")
cut("// the big arrow: straight to the next giant","// radar: the giants")
R("// radar: the giants, the ponds","// radar: the bases, the ponds")
cut("  if (HOME) { const [a, b] = edge(HOME.x","  if (CTF) ctfRadar(g, edge, now);")
R("  if (CTF) { g.strokeStyle = 'rgba(255,214,190,.5)'","  for (const w of SHIPS) { const [a, b] = at(w.x - w.tx * w.h, w.z - w.tz * w.h), [c, d] = at(w.x + w.tx * w.h, w.z + w.tz * w.h); g.strokeStyle = 'rgba(170,190,210,.4)'; g.lineWidth = w.hw * 2 / RANGE * RAD; g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); }\n  { g.strokeStyle = 'rgba(255,214,190,.5)'")
R("  if (CTF) ctfRadar(g, edge, now);","  ctfRadar(g, edge, now);")
R("      if (OPEN) { putBack(S); S.state","      if (CTF) { putBack(S); S.state")
R("const base = S.v / fxStep(S, dt); S.v = (base + clamp(target * (CTF ? heavy(flagOf(meR()?.id)) : 1) - base, -22 * dt, 14 * dt)) * S.fx; // items: half or double speed","S.v += clamp(target * (CTF ? heavy(flagOf(meR()?.id)) : 1) - S.v, -22 * dt, 14 * dt);")
R("clamp(S.v / MAXV, 0, 1)) * (S.fx > 1 ? 1 + (S.fx - 1) * .45 : 1); // sharper turns at double speed, or no bend could be flown","clamp(S.v / MAXV, 0, 1));")
R("  if (OPEN) { openStep(dt); if","  if (CTF) { openStep(dt); if")
R("S.slowT = S.boostT = 0; S.fx = 1; S.crashT = 1.3; S.crashes++; if (!OPEN)","S.crashT = 1.3; S.crashes++; if (!CTF)")
R("OPEN ? '' : '+2 seconds'","CTF ? '' : '+2 seconds'")
R("  if (!S.misses && !S.crashes) bits.push(","  if (RACE.list.length > 1) bits.push(S.hits + ' shot down, shot down yourself ' + timesText(S.deaths));\n  if (!S.misses && !S.crashes) bits.push(")
R("    if (OPEN) barsHud(dt);","    barsHud(dt);")
cut("    if (OPEN) {\n      $('tBest').textContent = ptText","    $('prog').firstElementChild")
R("(S.fx > 1.05 || RACE.list.some(r => r.fx > 1.05) ? MAX_STEP / 2 : MAX_STEP)","MAX_STEP")
# ---- menu
cut("    <div class=\"row\"><span class=\"small\">Track</span>","    <button class=\"go\" id=\"bStart\">","""    <div class="row"><span class="small">World</span>
      <div class="seg" id="trk"><button data-t="forest">Alien forest</button><button data-t="desert">Alien desert</button><button data-t="dust">Ship graveyard</button><button data-t="mushroom">Mushrooms</button></div>
    </div>
    <div class="row"><span class="small">Game</span>
      <div class="seg" id="mode"><button data-m="race">Race</button><button data-m="flag">Capture the flag</button></div>
    </div>
""")
R("CTF ? 'flags' : OPEN ? 'laps-open' : 'laps'","CTF ? 'flags' : 'laps'"); R("store.get(BOTKEY, CTF ? 3 : 0)","store.get(BOTKEY, 3)")
R("return OPEN && n === NO_END","return CTF && n === NO_END")
cut("if (OPEN) {\n  for (const b of document.querySelectorAll('[data-l=\"99\"]'))","function refreshMenu() {","""for (const b of document.querySelectorAll('.more')) b.classList.remove('hide');
if (CTF) {
  for (const b of document.querySelectorAll('[data-l="99"]')) b.classList.remove('hide');
  for (const e of document.querySelectorAll('.rule')) e.innerHTML = '<b>Fly through the flag of the other team, then carry it to your own base.</b> The flag falls down when its carrier is shot down or crashes. Touch a carrier with your bike, or fly over your fallen flag, and it goes back home.';
  $('radar').classList.remove('hide'); $('prog').classList.add('hide'); $('hud').classList.add('open');
  for (const id of ['lapSeg', 'lLaps']) $(id).previousElementSibling.textContent = 'Flags to win'; $('bRoom').textContent = 'Play with others (create or join a room)'; $('roomEntry').querySelector('h1').textContent = 'Play with others'; $('lStart').textContent = 'Start the game';
}
const DESC = {
  'forest-race': 'Race through a strange bright forest. Fly through every gate, under the arches and around trees made of balls, bowls and spirals.',
  'forest-flag': 'Capture the flag on a strange bright planet. Two teams, two flags, three wide paths, and trees made of balls, bowls and spirals.',
  'desert-race': 'Race across an alien desert under a ringed planet. Weave between the stone pinnacles, fly through every gate and don\\'t hit the rocks.',
  'desert-flag': 'Capture the flag under a ringed planet. Two teams, two flags, and three wide tracks through a field of tall rocks.',
  'dust-race': 'A dead world of dust. After a battle in orbit, five giant ships have crashed outside a ruined city. Fly from wreck to wreck, and right through them.',
  'dust-flag': 'Capture the flag between five crashed spaceships. The three ways to the other base lead right through the wrecks.',
  'mushroom-race': 'Race through a world of giant glowing mushrooms. Fly through every gate and don\\'t hit the stems.',
  'mushroom-flag': 'Capture the flag in a wide valley of glowing mushrooms. Two teams, two flags, ponds and crystals, and a giant mushroom behind each base.'
};
""")
i=s.find("  $('mBest').innerHTML = CTF ?"); j=s.find("\n",i)
s=s[:i]+"  $('mBest').innerHTML = CTF ? (w => w.n ? 'Rounds won: <b>' + w.w + ' of ' + w.n + '</b>' : '')(store.get('ctf', { n: 0, w: 0 })) : S.best != null ? 'Your best time for ' + lapText(LAPS) + ': <b>' + fmt(S.best) + '</b>' : 'No time for ' + lapText(LAPS) + ' yet. Fly your first run!';"+s[j:]
cut("    if (OPEN) { tr.innerHTML = `<td>${i + 1}.</td><td><b>${ptText(+r.p)}","    tr.innerHTML = `<td>${i + 1}.</td><td><b>${fmt(r.t)}")
R("b.dataset.t === TRACK);\n","b.dataset.t === WORLD);\n  for (const b of $('mode').children) b.classList.toggle('on', b.dataset.m === MODE);\n  $('mDesc').textContent = DESC[TRACK];\n")
cut("  if (SHROOM) $('mDesc').textContent","  for (const b of $('snd').children)")
cut("$('trk').addEventListener('click'","$('snd').addEventListener('click'","""const goTrack = t => { if (t === TRACK) return; store.set('track', t); location.replace('flight.html?track=' + t); };
$('trk').addEventListener('click', e => { const t = e.target.dataset && e.target.dataset.t; if (t) goTrack(t + '-' + MODE); });
$('mode').addEventListener('click', e => { const m = e.target.dataset && e.target.dataset.m; if (m) goTrack(WORLD + '-' + m); });
""")
R("$('tBest').textContent = OPEN ? '' :","$('tBest').textContent = CTF ? '' :"); R("!OPEN || NET.role === 'guest')","!CTF || NET.role === 'guest')"); R("{ if (OPEN && RACE.on && S.state !== 'done') finish(); }","{ if (CTF && RACE.on && S.state !== 'done') finish(); }")
R("A new room races on the ' + trackName + ' (pick the track in the menu first). When you join, you get the room\\'s track.'","A new room plays ' + trackName + ' (choose the world and the game in the menu first). When you join, you get what the room plays.'")
R("// the room races on the other track: load it","// the room plays something else: load it")
R("text: 'Race with me in Alien Worlds'","text: CTF ? 'Play with me in Alien Worlds' : 'Race with me in Alien Worlds'")
# ---- racers
R("  if (OPEN) sp.userData.bars =","  sp.userData.bars =")
R(" if (r.halo) scene.remove(r.halo);","")
R("(OPEN && S.state === 'done')","(CTF && S.state === 'done')")
R("    if (OPEN) { if (b.crashT <= 0 && b.dead) goHome(b); else if (b.crashT <= 0) {","    if (b.dead) { if (b.crashT <= 0) goHome(b); return; }\n    if (CTF) { if (b.crashT <= 0) {")
R("if (OPEN) [tx, tz] = CTF ? wayTo(b, ctfGoal(b, dt), dt) : botGoal(b, dt);","if (CTF) [tx, tz] = wayTo(b, ctfGoal(b, dt), dt);")
R("see = b.fx > 1.05 ? 44 : OPEN ? 40 : 28;","see = CTF ? 40 : 28;"); R("rr + (OPEN ? 2.1 : 1.5);","rr + (CTF ? 2.1 : 1.5);")
R("Math.min(OPEN ? .55 : .35, Math.abs(ang) * (OPEN ? .6 : .45))","Math.min(CTF ? .55 : .35, Math.abs(ang) * (CTF ? .6 : .45))")
R("const base = b.v / fxStep(b, dt); b.v = (base + clamp(target * (CTF ? heavy(flagOf(b.id)) : 1) - base, -22 * dt, 14 * dt)) * b.fx;","b.v += clamp(target * (CTF ? heavy(flagOf(b.id)) : 1) - b.v, -22 * dt, 14 * dt);")
R("clamp(b.v / MAXV, 0, 1)) * (b.fx > 1 ? 1 + (b.fx - 1) * .45 : 1);","clamp(b.v / MAXV, 0, 1));")
R("  if (OPEN) {\n    if (CTF) brush(b, dt); edgeStep(b, dt);","  if (CTF) {\n    brush(b, dt); edgeStep(b, dt);")
i=s.find("    if (GIANT && roundGiant(b)"); s=s[:i]+s[s.find("\n",i)+1:]
R("b.crash = true; b.slowT = b.boostT = 0; b.fx = 1; b.crashT","b.crash = true; b.crashT",2)
R("  if (!b.have || b.have[0] + b.have[1] < ITEM_MAX) for","  if (b.sh < 75) for")
cut("// Computer players in the open world: collect shields","function nextSpore(")
R("  itemsStep(dt); if (OPEN) lasersStep(dt);","  itemsStep(dt); lasersStep(dt);"); R("r.invuln > 0 && OPEN && Math.floor","r.invuln > 0 && Math.floor")
R("r.label.position.set(r.dx, r.dy + 2.5, r.dz); if (OPEN) {","r.label.position.set(r.dx, r.dy + 2.5, r.dz); {")
R("  if (OPEN) return pointsOf(r) + ((r.me ? S.gate : r.gate) % 2) * .1;\n","")
i=s.find("  if (OPEN && RACE.on && ['fly'"); 
s=s[:i]+s[i:].replace("  if (OPEN && RACE.on","  if (CTF && RACE.on",1)
cut("  if (OPEN) {\n    RACE.list.filter(r => !r.gone || r.fin","  const rows = RACE.list.filter")
R("<td></td><td style=\"text-align:right\">${x.fin != null ? fmt","<td></td><td class=\"small\">${(x.r.me ? S : x.r).hits | 0} shot down</td><td style=\"text-align:right\">${x.fin != null ? fmt")
R(" + (OPEN ? (S.rec ? ' · new best score!' : '') : S.fin === S.best ? ' · new best time!' : '')"," + (S.fin === S.best ? ' · new best time!' : '')")
# ---- items
cut("// ================================================================ things to collect and throw","const ITEM_NAMES","""// ================================================================ things to collect
// Forest: purple and green seeds. Alien desert and ship graveyard: tumbleweeds and crystals. Mushrooms: orange and blue spores.
// Kind 0 gives 25 shield, kind 1 gives 50. They lie on the road in a race, and all over an open world.
// Everyone gets the same layout from the race number.
const OPEN_ITEMS = 130, ITEM_SHIELD = [25, 50], ITEM_GAP = 52;
""")
R("const ITEM_COLORS = CTF ? [","const ITEM_COLORS = FOREST ? [")
cut("const aItem = k =>","const ITEMS = {"); R("const ITEMS = { list: [], shots: [], bits: [], have: [0, 0], cool: 0, seed: 0, nextShot: 1 };","const ITEMS = { list: [], seed: 0 };")
R("  if (CTF) { const g = seedGeo(0, 1); return [g, g]; }","  if (FOREST) { const g = seedGeo(0, 1); return [g, g]; }"); R("const itemMat = k => CTF ? seedMat","const itemMat = k => FOREST ? seedMat")
R("it.kind = rg() < (OPEN ? .66 : .5) ? 0 : 1;","it.kind = rg() < .66 ? 0 : 1;"); R("  if (OPEN) for (let a = 0; a < (CTF ? 40 : 12); a++)","  if (CTF) for (let a = 0; a < 40; a++)")
cut("  for (const L of [ITEMS.list, ITEMS.shots","  ITEMS.have = [0, 0]","  for (const o of ITEMS.list) if (o.mesh) scene.remove(o.mesh); ITEMS.list.length = 0;\n")
R("ITEMS.have = [0, 0]; ITEMS.cool = 0; S.sh = 0;","S.sh = 0;"); R("if (GUN_MESH) lasersDraw();","lasersDraw();")
R(" S.slowT = S.boostT = 0; S.fx = 1; if (S.halo) S.halo.visible = false;","")
R("  if (OPEN) for (let k = 0; k < OPEN_ITEMS","  if (CTF) for (let k = 0; k < OPEN_ITEMS"); R("  showItems();\n}\nfunction takeItem","}\nfunction takeItem")
R("it.wait = OPEN ? 14 : 6;","it.wait = 14;")
cut("function applyFx(o, kind)","const rnd2 = (a, b)","""function fire() { if (S.state === 'fly' && RACE.on) GUN.tap = true; } // at least one shot, however short the tap
function onItemMsg(msg) {
  const num = v => typeof v === 'number' && isFinite(v);
  if (msg.t === 'pick') { const it = ITEMS.list[msg.i]; if (it && num(msg.n) && msg.n >= it.n) takeItem(it, msg.n); return; }
  const r = racerById(msg.v); if (r && msg.t === 'hit' && ownBike(r)) damage(r, msg.by); else if (r && msg.t === 'down' && !ownBike(r)) down(r, msg.by);
}
function itemsStep(dt) {
  for (const it of ITEMS.list) if (it.wait > 0 && (it.wait -= dt) <= 0) placeItem(it);
  for (const r of RACE.list) {
    if (r.gone || !ownBike(r)) continue;
    const p = r.me ? S : r;
    if (r.me ? S.state !== 'fly' : (r.crash || r.fin != null || !RACE.started)) continue;
    // collect: anything the bike passed over since the last step
    const ox = p.ix ?? p.x, oz = p.iz ?? p.z; p.ix = p.x; p.iz = p.z;
    for (const it of ITEMS.list) {
      if (p.sh >= FULL) break;
      if (it.wait > 0 || Math.abs(it.x - p.x) > 14 || Math.abs(it.z - p.z) > 14 || segDist(ox, oz, p.x, p.z, it.x, it.z) > 2.3) continue;
      p.sh = Math.min(FULL, p.sh + ITEM_SHIELD[it.kind]); const n = it.n; takeItem(it, n);
      if (NET.role) netSend({ t: 'pick', id: NET.id, raceId: RACE.id, i: it.k, n });
      if (r.me) { sfx.shield(true); showMsg('+' + ITEM_SHIELD[it.kind] + '% shield', '', .9); }
    }
  }
}
""")
# ---- lasers
R("the open worlds: pulse lasers, energy and shields","pulse lasers, energy and shields")
R("starts again at its home base. Things","starts again: at its base, or in a race at the last gate it passed. Things")
cut("const HOME = GIANT ?","function goHome(r) {","""// where a bike starts again: at its base; in a race at the last gate, or at the start
function homePose(r) {
  if (CTF) return spawnPose(r);
  const o = r.me ? S : r, G = GATES[Math.min(o.gate, GATES.length) - 1], g = G ? { i: G.i + 2, lat: 0 } : gridSlot(r.slot), i = clamp(g.i, 0, NP - 1), x = PATH_X[i] - PATH_TZ[i] * g.lat, z = PATH_Z[i] + PATH_TX[i] * g.lat;
  return { x, z, yaw: Math.atan2(PATH_TX[i], PATH_TZ[i]), y: groundH(x, z) + 2.1, idx: i };
}
// can a laser not get through here?
const wallAt = (x, z) => collide(x, z, 0) < 0 || (!CTF && HULLS.some(([s, a, b]) => { const [u, w] = shipLocal(s, x, z), W = Math.abs(w); return u > a && u < b && W > s.tw && W < s.hw; }));
""")
R("dead: false, ra: null, turn: 0, invuln: 3 });","dead: false, invuln: 3 });")
R("showMsg('Back at your base', 'Full energy', 1.5)","showMsg(CTF ? 'Back at your base' : S.gate ? 'Back at the last gate' : 'Back at the start', 'Full energy', 1.5)")
R("r.want = r.prey = null;","r.want = null;")
R("collide(x + (X - x) * i / n, z + (Z - z) * i / n, 0) < 0) return false; return true; };\nfunction laserTarget","wallAt(x + (X - x) * i / n, z + (Z - z) * i / n)) return false; return true; };\nfunction laserTarget")
R("if (collide(b.x, b.z, 0) < 0) { sparks","if (wallAt(b.x, b.z)) { sparks")
R("'You start again at your base', 2.2","CTF ? 'You start again at your base' : S.gate ? 'You start again at the last gate' : 'You start again at the start', 2.2")
R("GIANT ? '+' + DOWN_POINTS + ' points' : ''","''")
R("const GUN_MESH = OPEN ? (() => {","const GUN_MESH = (() => {"); R("return s; }) };\n})() : null;","return s; }) };\n})();")
R("const bubbleMat = OPEN && new","const bubbleMat = new"); R("const bubbleGeo = OPEN && new","const bubbleGeo = new")
R("  if (OPEN) { shieldsDraw(); lasersDraw(); }","  shieldsDraw(); lasersDraw();")
cut("  for (const h of ITEMS.shots) { h.mesh.position","  // a ring around the vehicle that a throw")
R("// a ring around the vehicle that a throw, or the lasers, would go for","// a ring around the vehicle that the lasers go for")
R("S.state === 'fly' ? OPEN ? laserTarget(me) : ITEMS.have[0] + ITEMS.have[1] > 0 ? targetFor(me) : null : null;","S.state === 'fly' ? laserTarget(me) : null;")
R("if (OPEN) { aimRing.material","{ aimRing.material")
cut("  const fx = S.slowT > 0 ?","}\nconst sporeSvg")
cut("const sporeSvg","if (OPEN) { // both buttons fire","")
R("if (OPEN) { // both buttons fire the lasers, for either thumb\n  for","{ // both buttons fire the lasers, for either thumb\n  for")
R("  $('bars').classList.remove('hide');\n","")
cut("function showItems(pop)","const holdGun =")
R("if (OPEN) holdGun(e.pointerId, true); else fire(k); });","holdGun(e.pointerId, true); });"); R("for (const [id, k] of [['bCone', 0], ['bNut', 1]]) $(id).addEv","for (const id of ['bCone', 'bNut']) $(id).addEv")
R("// PC: left mouse button or space throws, right mouse button or E throws the other kind. In the open worlds all of them fire the lasers","// PC: the mouse buttons, Space and E fire the lasers")
R("if (OPEN) holdGun(e.pointerId, true); else if (e.button === 0) fire(0); else if (e.button === 2) fire(1); });","holdGun(e.pointerId, true); });")
R("if (OPEN) {\n  for (const t of ['pointerup'","{\n  for (const t of ['pointerup'")
R("  if (OPEN && (e.code === 'Space' || e.code === 'KeyE')) { e.preventDefault(); holdGun('key', true); return; }","  if (e.code === 'Space' || e.code === 'KeyE') { e.preventDefault(); holdGun('key', true); }")
i=s.find("  if (e.code === 'Space') { e.preventDefault(); fire(0); }"); s=s[:i]+s[s.find("\n",i)+1:]
cut("  const [slow, fast] = ITEM_NAMES, s = w","  }\n}\n","""  const [slow, fast] = ITEM_NAMES, s = w => w + 's';
  for (const id of ['howTilt', 'howKeys']) {
    const add = h => { const l = document.createElement('li'); l.innerHTML = h; $(id).append(l); };
    add(`Your bike has <b>pulse lasers</b>. Hold ${id === 'howTilt' ? 'a red button (left or right)' : 'the mouse button or Space'} to fire. They aim by themselves at the bike with the white ring.`);
    add(`Each hit takes <b>10% energy</b>. With no energy left, you start again ${CTF ? 'at your home base' : 'at the last gate'} with full energy.`);
    add(`Collect <b>${s(slow)}</b> for <b>25% shield</b> and <b>${s(fast)}</b> for <b>50% shield</b>. Hits use up the shield first.`);
    if (CTF) add(`Three <b>wide paths</b> lead from base to base. You can also fly anywhere else. If you only brush a ${THING}, your bike slides past it. You crash when you hit it head-on.`);
""")
R('  <div id="fxBar"><span></span><i></i></div>\n',''); R('<div id="bars" class="hide">','<div id="bars">')
i=s.find("  #fxBar { position"); s=s[:i]+s[s.find("\n",i)+1:]; i=s.find("  #fxBar.on"); s=s[:i]+s[s.find("\n",i)+1:]
# ---- net
R("if (OPEN && msg.q && RACE.on)","if (msg.q && RACE.on)"); R("(t === 'pick' || t === 'shot' || t === 'hit'","(t === 'pick' || t === 'hit'")
R("if (OPEN && d[10] != null)","if (d[10] != null)"); R("if (OPEN && d[12] != null)","if (d[12] != null)")
R("LASER, HOME, damage","LASER, WORLD, MODE, wallAt, damage"); R(" fire, useItem, hitRacer, targetFor, itemsStep,"," fire, itemsStep,"); R(" pointsOf, lapsOf,","")
R("(rg() - .5) * 26 : 0); it.z","(rg() - .5) * (26 + a * 3) : 0); it.z"); R("(rg() - .5) * 26 : 0); it.idx","(rg() - .5) * (26 + a * 3) : 0); it.idx"); R("rg() * 9, o = c < 0","rg() * (9 + a * 1.5), o = c < 0")
R("the last ones lie in the mushroom circles","the last ones lie together; further away when something is in the way")
for b in bad: print(b)
for m in re.finditer(r".*\b(OPEN|GIANT|fxStep|slowT|boostT|have\[|ITEMS\.(have|cool|shots|bits)|openH|loopR|HOME|showItems|targetFor|aItem|ITEM_MAX|FX_TIME|ptText|pointsOf|lapsOf|fxBar|halo\b).*",s): print('LEFT',s[:m.start()].count('\n')+1,m.group(0)[:170])
open('/home/user/wizard-repo/flight.html','w').write(s)
