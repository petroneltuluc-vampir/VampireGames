import re
f='fleet.js'; s=open(f).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,('MISSING',a[:90]); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
# cape: black outside with a red hem, red inside
R("const g = cloth(rows); P.put('matte', L.cape, flip(g)); g.translate(0, 0, .012); g.userData.noInk = true; P.put('matte', L.lining, g);",
  "const g = cloth(rows); P.put('matte', L.cape, g.clone()); const hem = cloth([4.55, 5].map(q => rows[4].map((p, j) => { const u = q - 4, r = rows[5][j]; return [p[0] + (r[0] - p[0]) * u, p[1] + (r[1] - p[1]) * u - .004, p[2] + (r[2] - p[2]) * u - .012]; }))); hem.userData.noInk = true; P.put('matte', L.lining, hem); const g2 = flip(g); g2.translate(0, 0, .012); g2.userData.noInk = true; P.put('matte', L.lining, g2); g.dispose();")
R("reflectivity: .3 })","reflectivity: .17 })")
R("scale: .84, at: [0, .05, -.02]","scale: .74, at: [0, .08, -.02]")
R("lerp(new THREE.Color('#ffffff'), .3) }","lerp(new THREE.Color('#ffffff'), K.id === 'cube' ? .06 : .3) }")
R("  function rider(B, who, {","  function rider(B, who, {".replace("rider(","rider("))
R("cape = 1, left = null, leftFoot = null } = {}) {","cape = 1, left = null, leftFoot = null } = {}) { if (!who) return; // an empty vehicle, for its picture")
R("charOf(who).id, C, body)","who && charOf(who).id, C, body)")
open(f,'w').write(s)

f='flight.html'; s=open(f).read()
R("import * as THREE from './three.module.min.js';","import * as THREE from './three.module.min.js';\nimport { makeFleet, CHARS, CARS, AMMO, charOf, carOf } from './fleet.js';")
# the old bike goes, the fleet comes
a=s.index("function makeBike(paintCol"); b=s.index("// floating dust motes (gives")
s=s[:a]+'''const FLEET = makeFleet({ THREE, ink: BIKE_INK, glowTex: texGlow, mirror: texMirror });
// my own choice: the character and the vehicle
const ME = { who: charOf(store.get('who', 'vlad')).id, car: carOf(store.get('car', 'bike')).id };
let bike = FLEET.make(ME); scene.add(bike);
function setMyVehicle(look) { const k = JSON.stringify(look); if (bike.userData.key === k) return; scene.remove(bike); FLEET.free(bike); bike = FLEET.make(look); bike.userData.key = k; scene.add(bike); }
// what everybody else drives, picked at random, and as different as possible
function mixUp(racers) {
  const mix = L => { const a = L.map(x => x.id); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const free = (all, k) => { const used = racers.map(r => r[k]).filter(Boolean); return mix(all).sort((a, b) => used.includes(a) - used.includes(b)); }, W = free(CHARS, 'who'), C = free(CARS, 'car');
  for (const r of racers) { r.who ||= W.shift() || 'vlad'; r.car ||= C.shift() || 'bike'; } return racers;
}

'''+s[b:]
R("  const fl = .55 + S.v / MAXV * .9 + Math.random() * .15;\n  B.flames.forEach(f => f.scale.set(fl, fl, fl));","  const fl = .55 + S.v / MAXV * .9 + Math.random() * .15;\n  B.flames.forEach(f => f.scale.setScalar(fl * f.userData.k)); B.anim?.(now, S.v);")
R("Math.random() * .15; B.flames.forEach(f => f.scale.set(fl, fl, fl));","Math.random() * .15; B.flames.forEach(f => f.scale.setScalar(fl * f.userData.k)); B.anim?.(now + r.slot * 700, r.v || 0);")
R("scene.remove(r.mesh); scene.remove(r.label); }","scene.remove(r.mesh); FLEET.free(r.mesh); scene.remove(r.label); r.label.material.map.dispose(); r.label.material.dispose(); }")
R("fin: null, gone: false };","fin: null, gone: false, who: charOf(x.who).id, car: carOf(x.car).id };")
R("r.mesh = makeBike(r.color[0], r.color[1]); scene.add(r.mesh);","r.mesh = FLEET.make(lookOf(r)); scene.add(r.mesh);")
a=s.index("function setMyColors("); b=s.index("const simulateBots =")
s=s[:a]+'''// capture the flag: the vehicle has the colour of the team. In a race it keeps its own colours, and its lights have the colour of the racer
function lookOf(r) { return CTF ? { car: r.car, who: r.who, team: TEAMS[r.team].col, ...(r.car === 'bike' ? { trim: r.color[1] } : {}) } : { car: r.car, who: r.who, light: r.color[0], ...(r.car === 'bike' ? { paint: r.color[0], trim: r.color[1] } : {}) }; }
'''+s[b:]
R("if (mine) setMyColors(mine.color[0], mine.color[1]);","if (mine) setMyVehicle(lookOf(mine));")
# solo and room racers
R("const racers = [{ id: 'me', name: 'You' }];","const racers = [{ id: 'me', name: 'You', ...ME }];")
R("if (CTF) shareTeams(racers, 'mix');\n  beginRace({","if (CTF) shareTeams(racers, 'mix'); mixUp(racers);\n  beginRace({")
R("racers = [...NET.players.values()].map(p => ({ id: p.id, name: p.name }));","racers = [...NET.players.values()].map(p => ({ id: p.id, name: p.name, who: p.who, car: p.car }));")
R("if (CTF) shareTeams(racers, NET.side);\n","if (CTF) shareTeams(racers, NET.side); mixUp(racers);\n")
R(".map(p => ({ id: p.id, name: p.name })) };",".map(p => ({ id: p.id, name: p.name, who: p.who, car: p.car })) };")
R("{ id: NET.id, name: NET.name, seen: Date.now() }","{ id: NET.id, name: NET.name, ...ME, seen: Date.now() }")
R("{ t: 'join', id: NET.id, name: NET.name }","{ t: 'join', id: NET.id, name: NET.name, ...ME }",0)
R("p = { id: msg.id, name: nm }; NET.players.set(msg.id, p); publishRoom();\n      }","p = { id: msg.id, name: nm, ...lookFrom(msg) }; NET.players.set(msg.id, p); publishRoom();\n      } else if (t === 'join') { const l = lookFrom(msg); if (l.who !== p.who || l.car !== p.car) { Object.assign(p, l); publishRoom(); } }")
R("function applyState(id, d) {","const lookFrom = m => ({ who: CHARS.some(c => c.id === m.who) ? m.who : undefined, car: CARS.some(c => c.id === m.car) ? m.car : undefined }); // somebody with an older version of the game has none\nfunction applyState(id, d) {")
# shots
R("  GUN.bolts.push({ by, target, x, z, y, yaw, v, life: LASER.life, col: r.col, own: ownBike(r) });","  GUN.bolts.push({ by, target, x, z, y, yaw, v, life: LASER.life, col: r.col, own: ownBike(r), ammo: carOf(r.car).ammo, age: 0 });")
R("const boltColor = r => new THREE.Color(","const boltColor = r => new THREE.Color(AMMO[carOf(r.car).ammo] ||= '') || (".replace("AMMO[carOf(r.car).ammo] ||= '') || (","AMMO[carOf(r.car).ammo] || ("))
R("BOLT_COLORS[r.slot % BOLT_COLORS.length]);","BOLT_COLORS[r.slot % BOLT_COLORS.length]));")
R("if (r.me) sfx.laser(1); else if (d < 100) sfx.laser(.45 * (1 - d / 100));","if (r.me) sfx.shot(carOf(r.car).ammo, 1); else if (d < 100) sfx.shot(carOf(r.car).ammo, .45 * (1 - d / 100));")
R("b.life -= dt; let gone","b.life -= dt; b.age += dt; let gone")
a=s.index("  GUN.bolts.forEach((b, i) => {\n    const w = Math.max(1"); b=s.index("  GUN.sparks.forEach((s, i) =>",a)
s=s[:a]+'''  for (const k in SHOTS) SHOTS[k].n = 0; let nr = 0;
  const t = performance.now() / 1000;
  GUN.bolts.forEach((b, i) => {
    const w = Math.max(1, Math.hypot(b.x - camera.position.x, b.z - camera.position.z) * .045), rod = b.ammo === 'pulse' ? 4.2 : b.ammo === 'ray' ? 13 : 0; gQ.setFromEuler(gE.set(0, b.yaw, 0));
    if (rod) { const k = b.ammo === 'ray' ? w * .62 : w, l = Math.min(rod, 1 + b.age * b.v); gP.set(b.x - Math.sin(b.yaw) * l * .4, b.y, b.z - Math.cos(b.yaw) * l * .4); gM.compose(gP, gQ, gS.set(k, k, l)); for (const m of [glow, body, core]) m.setMatrixAt(nr, gM); glow.setColorAt(nr, b.col); body.setColorAt(nr, b.col); core.setColorAt(nr, WHITE); nr++; return; }
    SHOTS[b.ammo].draw(b, i, w, t);
  });
  for (const m of [glow, body, core]) { m.count = nr; m.visible = nr > 0; if (nr) m.instanceMatrix.needsUpdate = m.instanceColor.needsUpdate = true; }
  for (const k in SHOTS) { const s = SHOTS[k]; for (const m of s.meshes) { m.count = s.n * (m.userData.per || 1); m.visible = s.n > 0; if (s.n) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; } } }
'''+s[b:]
R("const gM = new THREE.Matrix4(), gQ = new THREE.Quaternion(), gE = new THREE.Euler(), gP = new THREE.Vector3(), gS = new THREE.Vector3();",'''const gM = new THREE.Matrix4(), gQ = new THREE.Quaternion(), gE = new THREE.Euler(), gP = new THREE.Vector3(), gS = new THREE.Vector3();
// What the other vehicles shoot. Everything flies equally fast and takes the same energy: only the look and the sound are different.
const SHOTS = (() => {
  const N = 90, mat = (op, x = {}) => new THREE.MeshBasicMaterial({ transparent: op < 1, opacity: op, depthWrite: op >= 1, toneMapped: false, fog: false, ...x }), inst = (g, m, per = 1) => { const o = new THREE.InstancedMesh(g, m, N * per); o.setColorAt(0, WHITE); o.userData.per = per; o.count = 0; o.visible = false; o.frustumCulled = false; o.renderOrder = 7; scene.add(o); return o; };
  const at = (m, i, x, y, z, rx, ry, rz, sx, sy = sx, sz = sx, col = WHITE) => { gP.set(x, y, z); gQ.setFromEuler(gE.set(rx, ry, rz, 'YXZ')); gM.compose(gP, gQ, gS.set(sx, sy, sz)); m.setMatrixAt(i, gM); m.setColorAt(i, col); };
  const S = (meshes, f) => { const s = { meshes, n: 0, draw(b, i, w, t) { f(s.n++, b, w, t, Math.sin(b.yaw), Math.cos(b.yaw)); } }; return s; };
  const ballG = new THREE.IcosahedronGeometry(1, 2), out = {};
  const halo = () => mat(.34, { blending: THREE.AdditiveBlending, depthWrite: false });
  // plasma: a bright heart in a pulsing shell, and two sparks that circle around it
  const plasma = () => { const shell = inst(ballG, halo()), heart = inst(ballG, mat(1)), mid = inst(ballG, mat(.62)), moon = inst(new THREE.IcosahedronGeometry(1, 0), mat(1), 2); return S([shell, mid, heart, moon], (n, b, w, t, fx, fz) => { const q = .34 * w * (1 + .13 * Math.sin(t * 38 + n)); at(shell, n, b.x, b.y, b.z, 0, 0, 0, q * 1.75, q * 1.75, q * 1.75, b.col); at(mid, n, b.x, b.y, b.z, 0, 0, 0, q, q, q, b.col); at(heart, n, b.x, b.y, b.z, 0, 0, 0, q * .55); for (let k = 0; k < 2; k++) { const a = b.age * 26 + k * Math.PI; at(moon, n * 2 + k, b.x + fz * Math.cos(a) * q * 1.7, b.y + Math.sin(a) * q * 1.7, b.z - fx * Math.cos(a) * q * 1.7, a, a, 0, q * .2, q * .2, q * .2, b.col); } }); };
  out.blue = out.green = out.red = plasma();
  { const cone = inst(new THREE.ConeGeometry(.12, 1.7, 7).rotateX(Math.PI / 2), mat(1)), ring = inst(new THREE.ConeGeometry(.2, .42, 7).rotateX(Math.PI / 2), mat(1)), tail = inst(new THREE.ConeGeometry(.12, 2.6, 6).rotateX(-Math.PI / 2).translate(0, 0, -1.6), mat(.28, { depthWrite: false })), dark = new THREE.Color('#5a7a1c'); out.spike = S([cone, ring, tail], (n, b, w) => { at(cone, n, b.x, b.y, b.z, 0, b.yaw, b.age * 20, w, w, 1 + .2 * w, b.col); at(ring, n, b.x - Math.sin(b.yaw) * .6, b.y, b.z - Math.cos(b.yaw) * .6, 0, b.yaw, b.age * 20, w, w, w, dark); at(tail, n, b.x, b.y, b.z, 0, b.yaw, 0, w, w, 1, b.col); }); }
  { const tor = inst(new THREE.TorusGeometry(1, .09, 6, 28), mat(.95, { depthWrite: false }), 3); out.ring = S([tor], (n, b, w, t, fx, fz) => { for (let k = 0; k < 3; k++) { const q = w * (.28 + .17 * k + .06 * Math.sin(t * 30 - k)) * Math.min(1, .4 + b.age * 6); at(tor, n * 3 + k, b.x - fx * k * .75, b.y, b.z - fz * k * .75, 0, b.yaw, 0, q, q, q, b.col); } }); }
  { const wing = s => { const sh = new THREE.Shape([[0, .14], [.3, .3], [1, .34], [.86, -.02], [.62, -.16], [.4, -.02], [.2, -.2], [0, -.16]].map(p => new THREE.Vector2(p[0] * s, p[1]))); return new THREE.ShapeGeometry(sh).rotateX(Math.PI / 2); }, m = mat(1, { side: THREE.DoubleSide }), L = inst(wing(-1), m), Q = inst(wing(1), m), B = inst(new THREE.IcosahedronGeometry(.16, 1).scale(.8, .8, 1.5), mat(1)), G = inst(ballG, halo()), dark = new THREE.Color('#24101c'); out.bats = S([L, Q, B, G], (n, b, w, t) => { const f = Math.sin(b.age * 42 + n) * .8, q = .72 * w, y = b.y + Math.sin(b.age * 14) * .12; at(L, n, b.x, y, b.z, 0, b.yaw, -f, q, q, q, dark); at(Q, n, b.x, y, b.z, 0, b.yaw, f, q, q, q, dark); at(B, n, b.x, y, b.z, 0, b.yaw, 0, q, q, q, dark); at(G, n, b.x, y, b.z, 0, 0, 0, q * .9, q * .55, q * .9, b.col); }); }
  { const K = 5, seg = inst(new THREE.BoxGeometry(1, 1, 1), mat(1), K), gl = inst(new THREE.BoxGeometry(1, 1, 1), halo(), K), pale = new THREE.Color('#eaffff'); out.bolt = S([seg, gl], (n, b, w, t, fx, fz) => { const j = i => { const h = Math.sin((Math.floor(t * 24) + n * 7 + i * 3.7) * 12.9898) * 43758.5; return (h - Math.floor(h) - .5) * (i && i < K ? 1.1 : .1) * w; }; for (let k = 0; k < K; k++) { const a = j(k), c = j(k + 1), u = j(k + 20), v = j(k + 21), l = 1.05, z = -(k + .5) * l, X = (a + c) / 2, Y = (u + v) / 2; for (const [m, th, col] of [[seg, .09, pale], [gl, .3, b.col]]) at(m, n * K + k, b.x + fx * z + fz * X, b.y + Y, b.z + fz * z - fx * X, -Math.atan2(u - v, l), b.yaw + Math.atan2(a - c, l), 0, th * w, th * w, Math.hypot(l, a - c, u - v) * 1.04, col); } }); }
  { const K = 5, puff = inst(new THREE.IcosahedronGeometry(1, 1), mat(.85, { depthWrite: false }), K), cols = ['#fff3b0', '#ffc23a', '#ff8a1e', '#f0501a', '#8a2a1a'].map(c => new THREE.Color(c)), G = inst(ballG, halo()); out.fire = S([G, puff], (n, b, w, t, fx, fz) => { for (let k = K - 1; k >= 0; k--) { const q = .4 * w * (1 - k * .15), a = t * 9 + k * 2 + n; at(puff, n * K + k, b.x - fx * k * .62 + Math.sin(a) * .07 * k, b.y + Math.cos(a * 1.3) * .07 * k, b.z - fz * k * .62, a, a * .7, 0, q, q, q, cols[k]); } at(G, n, b.x, b.y, b.z, 0, 0, 0, w * .8, w * .8, w * .8, b.col); }); }
  return out;
})();
for (const k of ['blue', 'green', 'red']) if (k !== 'blue') delete SHOTS[k]; // all three kinds of plasma are drawn together
''')
R("SHOTS[b.ammo].draw(b, i, w, t);","(SHOTS[b.ammo] || SHOTS.blue).draw(b, i, w, t);")
R("  hitmark() {","""  shot(kind, k) { // every kind of ammo has its own sound
    if (!AU.ctx || k <= .02) return; if (kind === 'pulse') return sfx.laser(k); const C = AU.ctx, t = C.currentTime;
    const v = (type, f0, f1, d, a, at = 0) => { const o = C.createOscillator(), g = C.createGain(); o.type = type; o.frequency.setValueAtTime(f0, t + at); o.frequency.exponentialRampToValueAtTime(f1, t + at + d); g.gain.setValueAtTime(a * k, t + at); g.gain.exponentialRampToValueAtTime(.0001, t + at + d + .03); o.connect(g); g.connect(AU.master); o.start(t + at); o.stop(t + at + d + .05); };
    if (kind === 'spike') { noiseBurst(.07, 3800, 900, .3 * k, 1.4); v('triangle', 900, 300, .06, .12); }
    else if (kind === 'ray') { v('sawtooth', 2600, 900, .2, .055); v('sine', 1300, 1250, .2, .07); }
    else if (kind === 'ring') { v('sine', 1800, 3400, .12, .07); v('sine', 1750, 3300, .12, .05, .05); }
    else if (kind === 'bats') { v('triangle', 2400, 3300, .05, .08); v('triangle', 2700, 2100, .06, .08, .06); noiseBurst(.1, 1400, 500, .12 * k, .8); }
    else if (kind === 'bolt') { noiseBurst(.13, 5200, 1200, .3 * k, .5); v('square', 170, 60, .12, .06); }
    else if (kind === 'fire') { noiseBurst(.26, 900, 200, .5 * k, .6); v('sine', 150, 60, .2, .16); }
    else { const f = kind === 'red' ? 260 : kind === 'green' ? 420 : 640; v('sine', f, f * 2.1, .06, .16); v('sine', f * 2, f * .6, .17, .13, .05); }
  },
  hitmark() {""")
R("o.bubble.scale.set(1.75 * k, 1.45 * k, 2.7 * k); }","const tall = r.car === 'surf' || r.car === 'skull' ? 1.32 : 1; o.bubble.position.y += (tall - 1) * .9; o.bubble.scale.set(1.75 * k, 1.45 * k * tall, 2.7 * k); }")
R("function clearRacers() {","function clearRacers() { ".rstrip())
open(f,'w').write(s)
