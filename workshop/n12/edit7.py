import sys; sys.path.insert(0,sys.path[0]); from ed import Ed; e=Ed()
# --- the picture of the wake-up: zoom to the name on the bag
e.r("#wPic { position:absolute; inset:-3%; background:#0a0508 50% 50%/cover no-repeat; filter:blur(16px) brightness(.6); transform:scale(1.05); transform-origin:50% 44%;","#wPic { position:absolute; inset:-3%; background:#0a0508 38% 42%/cover no-repeat; filter:blur(16px) brightness(.6); transform:scale(1.05); transform-origin:45% 47%;")
e.r("#wake.near #wPic { transform:scale(1.42); }","#wake.near #wPic { transform:scale(1.42); } @media (min-aspect-ratio:1/1) { #wPic { transform-origin:41.5% 52%; } }")
# --- the crown
e.r("PEOPLE[id] = { sex: s, lod: ix.map(x => body(x)), dark: body(ix[1], true) };","PEOPLE[id] = { sex: s, lod: ix.map(x => body(x)), dark: body(ix[1], true), F, W, head: bone('Head') };")
e.r("max = { dog: 12, watch: 1, drone: 8, bat: 40, camp: 1, sack: 1, sack2: 1 };","max = { dog: 12, watch: 1, drone: 12, bat: 40, camp: 1, sack: 1, sack2: 1, crown: 1 };")
e.r("kind('drone', droneBody(), 8); kind('bag', bagBody(), 8);","kind('drone', droneBody(), 12); kind('bag', bagBody(), 12);")
e.r("function toTower() {","""const crownLoad = () => crownLoad.q ||= loadMachines(`vampire-crown${COMIC ? '-comic' : ''}.bin`).catch(() => { crownLoad.q = null; }), GEMS = [1.25, 1.1, 1.1];
const CMa = new THREE.Matrix4(), CMb = new THREE.Matrix4(), CQ = new THREE.Quaternion(), CE = new THREE.Euler(), CP = new THREE.Vector3(), CS = new THREE.Vector3();
function crownHead({ P, v }) { // the crown follows the head in every movement: the same sum of the recorded movements as on the graphics chip
  const { F, W, head: b } = P, u = v[8] > 1.5 ? v[8] - 2 : v[8], e = CMa.elements; for (let j = 0; j < 3; j++) for (let q = 0; q < 4; q++) { const at = f => F[(f * W + b * 3 + j) * 4 + q]; e[q * 4 + j] = (1 - u) * lerp(at(v[4]), at(v[5]), v[6]) + u * at(v[7]); } e[3] = e[7] = e[11] = 0; e[15] = 1;
  CMa.multiply(CMb.makeRotationX(-.05).setPosition(0, 1.742, .022)); CMb.makeRotationY(v[3]).scale(CS.setScalar(v[10])).setPosition(v[0], v[1], v[2]); CMa.premultiply(CMb).decompose(CP, CQ, CS); CE.setFromQuaternion(CQ, 'YZX'); draw('crown', CP.x, CP.y, CP.z, CE.y, 0, 0, 0, CE.z, 0, 0, 0, CS.y, GEMS, CE.x);
}
function crownFall(u) { // it drops out of the dust, jumps twice, wobbles and lies still
  let y = 1.2 - 4.9 * u * u, w = .5; if (u > .49) { const a = u - .49, b = a - .34; y = .024 + (b < 0 ? 4.9 * a * (.34 - a) : Math.max(0, 4.9 * b * (.18 - b))); w = .42 * Math.exp(-a * 2.6); } draw('crown', .06, KERB + Math.max(.024, y) + Math.abs(Math.sin(u * 13)) * w * .1, -9, 1.9 - 1.5 * Math.exp(-u * 1.8), 0, 0, 0, Math.sin(u * 13) * w * .6, 0, 0, 0, 1.08, GEMS, Math.cos(u * 13) * w * .5);
}
function toTower() {""")
# --- the film: only the crown is left
e.r("if (k > .62 && !F.dr.gone) { F.dr.gone = 1; poof(0, KERB, -9, 40); bell(.7); } }","if (k > .62 && !F.dr.gone) { F.dr.gone = 1; F.cr = 0; poof(0, KERB, -9, 40); bell(.7); } if (F.cr != null) { const c = F.cr; F.cr += dt; for (const [q, g] of [[.49, .5], [.83, .28], [1.01, .14]]) if (c < q && F.cr >= q) { play('clank', g, null, 1.7) || tone(1400, 1250, .12, 'triangle', g * .3); tone(2350, 2300, .5, 'sine', g * .12); } } }")
e.r("function filmShow(dt) { dt *= FM.k ?? 1; ","function filmShow(dt) { dt *= FM.k ?? 1; if (FM.cr != null) crownFall(FM.cr); ")
e.r("FM.shots = f.dust ? [[0, (F, t) => [[1.7 + t * .12, 1.7 + t * .12, -4.6 + t * .35], [0, 1.3 + t * .12, -8.6]], 1]] :","FM.shots = f.dust ? [[0, (F, t) => [[1.7 + t * .12, 1.7 + t * .12, -4.6 + t * .35], [0, 1.3 + t * .12, -8.6]], 1], [3, (F, t) => [[.95 - t * .07, .66 - t * .02, -7.75 - t * .07], [.05, .2, -9]], 1, 34]] :")
e.r("FM.T = f.dust ? 5.2 : 8.6;","FM.T = f.dust ? 6.8 : 8.6;")
# --- where everybody stands in the endings
e.r("function roofRow(k) { if (S.post !== 3) toTower(); }","""function roofRow() { if (S.post !== 3) toTower(); }
const SUNY = Math.atan2(.52, .69), SUND = new THREE.Vector3(.52, .4, .69).normalize(), ROWS = [[1.6, 1.2, 2.5], [2.9, .65, 1.95, 3.25], [4.2, 1.25, 2.55], [5.4, .65, 1.95, 3.2]].flatMap(([b, ...l]) => l.flatMap(x => [[-x, -b], [x, -b]])); // the sun comes up where he looks; the moon and the mast are behind him
const endAt = (side, front, y = 0) => { const p = PL.top, s = Math.sin(SUNY), c = Math.cos(SUNY), f = 7.4 + front; return { x: p.x + s * f - c * side, y: p.y + y, z: p.z + c * f + s * side }; };
function endStage() { // he stands at the edge of the roof, the twenty stand behind him
  const m = G.me; for (const l of [G.f, G.r]) l.length = 0; Object.assign(m, { p: endAt(0, 0), v: 0, vx: 0, vz: 0, vy: 0, run: 0, bat: 0, air: 0, act: 0, yaw: SUNY, pose: null, hop: null, bite: null, lunge: null }); G.cam.yaw = SUNY;
  S.al.forEach((e, i) => { const [x, f] = ROWS[i % ROWS.length]; Object.assign(e, { p: endAt(x, f), at: x, st: 'end', pose: null, hum: 0, hold: 0, fall: 0, act: 0, v: 0, run: 0, yaw: SUNY + (e.seed - .5) * .24, tk: S.end === 'human' ? 4.9 + i * .23 : 5.1 + (i >> 1) * .3 + e.seed * .18 }); }); S.fl = [...Array(8)].map((_, i) => ({ a: SUNY + (i + .5) / 8 * TAU, t: S.end === 'human' ? 1 + i % 4 * .5 + (i >> 2) * .25 : 9.4 + Math.abs(i - 3.5) * .28, s: Math.random() })); crownLoad();
}""")
e.r("['In your other hand lies the black crown. Whoever wears it is obeyed. Forever.'","['In your hand lies the black crown. Whoever wears it is obeyed. Forever.'") if False else e.r("'In your other hand lies the black crown. Whoever wears it is obeyed. Forever.'","'In your hand lies the black crown. Whoever wears it is obeyed. Forever.'")
e.block("function endTick(dt) {","function endText() {","""/* Both endings are small films on the roof of the tower. Every shot: from when on, [side, before him, height] of the camera and of the point it looks at, width of the picture */
const ENDSHOTS = { human: [[0, t => [[.35 - t * .05, 2.3 + t * .24, 1.42 + t * .03], [0, 0, 1.5]], 42], [4.4, t => [[3.3 - t * .2, 1.5 + t * .1, 1.9], [-.5, -3, 1.05]], 54], [9.9, t => [[2.1, -8.6 - t * .1, 2.7 + t * .3], [.5, 8, 2 + t * .1]], 54]],
  rule: [[0, t => [[.1, 1.75 + t * .17, 1.15 - t * .02], [0, 0, 1.68]], 40], [4.7, t => [[.05, 3.1 + t * .5, 1.05], [0, -1, 1.4]], 52], [9.8, t => [[0, 7.5 + t * 1.7, 1.25 + t * .1], [0, 0, 2.7 + t * .1]], 48]] };
const ENDSAY = { human: () => [[.4, 'You', 'One glass. Take it to everybody.'], [5.4, 'The voice', 'To everybody. And then I stop. Thank you.'], [10.8, bitten() ? 'A human' : 'Ilka', 'Look! The sun. And they look at it too!']], rule: () => [[.5, 'You', 'You wanted to rest, father. I will stay awake for you.'], [5.4, 'The voice', 'What do you wish, highest lord?'], [10.4, 'Everybody', 'We hear you.']] };
const chord = (l, d, g, type = 'triangle') => { for (const f of l) tone(f, f * 1.002, d, type, g, 0, 1400); };
function endTick(dt) {
  const m = G.me, q0 = S.endT, q = S.endT += dt, h = S.end === 'human', k = clamp((q - (h ? 2.5 : .3)) / (h ? 9 : 5), 0, 1), s = k * k * (3 - 2 * k), at = t => q0 < t && q >= t || !q0 && !t; m.safe = 9; IN.x = IN.y = IN.hit = IN.fly = 0; m.yaw = SUNY; G.cam.idle = 0; S.eye = ENDSHOTS[S.end].filter(l => q >= l[0]).at(-1); setDawn(h ? s : -s);
  const L = ENDSAY[S.end](), n = S.endSaid; if (L[n] && q >= L[n][0]) { S.endSaid++; radio(L[n][1], L[n][2]); } if (at(h ? .8 : 0)) h ? sfx.gulp() : bell(.8);
  if (h) { if (at(4.4)) chord([196, 247, 294, 392], 5, .05); if (at(9.9)) chord([131, 196, 262, 330, 392, 523], 6.5, .055); } else { if (at(0)) chord([73, 110, 147, 175], 5, .07, 'sawtooth'); if (at(4.7)) chord([58, 87, 117, 175], 5.5, .07, 'sawtooth'); if (at(9.8)) { chord([73, 110, 147, 220, 294], 6.5, .06, 'sawtooth'); bell(.8); } }
  for (const e of S.al) { const t = q - e.tk; if (h) { if (t > -.9 && t < .55) e.pose = 'kneel'; else e.pose = null; if (t >= 0 && !e.hum) { e.hum = 1; e.tint = hex(choose(COATS)); e.fade = e.lastF = e.lastA = 0; e.pk = undefined; sparks(e.p.x, e.p.y + .9, e.p.z, '#ffe9a0', 22, 0); if (at(e.tk) || Math.random() < .3) tone(660 + e.seed * 500, 990 + e.seed * 500, .35, 'sine', .035); } if (q > 9.9) e.yaw = SUNY + (e.seed - .5) * .5; } else if (t >= 0 && e.pose !== 'kneel') { e.pose = 'kneel'; sfx.step(e, .9); } }
  if (h && q > .9 && q < 2.6 && Math.random() < dt * 14) sparks(m.p.x, m.p.y + 1.25, m.p.z, '#ff4058', 1, 0); if (!h && q < 2.2 && Math.random() < dt * 16) sparks(m.p.x + rand(-.15, .15), m.p.y + 1.95, m.p.z + rand(-.15, .15), '#c050ff', 1, 0);
}
function endShow() { // the drones: they carry the glasses into the city, or they hang over the tower like a second crown
  const q = S.endT, h = S.end === 'human'; for (const d of S.fl || []) { const u = q - d.t; if (u < 0) continue; const up = soft(clamp(u / 2.6, 0, 1)); let p, yaw = d.a, tilt = 0; if (h) { const w = Math.max(0, u - 2.4), r = 5 + w * w * 1.5, c = endAt(0, -2.4); p = { x: c.x + Math.sin(d.a) * r, y: c.y - 7 + up * 10.2 + Math.sin(U.t.value * 2 + d.s * 9) * .08 - Math.max(0, r - 14) * .1, z: c.z + Math.cos(d.a) * r }; tilt = .32 * clamp(w, 0, 1); if (r > 95) continue; } else { const b = (d.a - SUNY) / TAU * Math.PI; p = endAt(Math.cos(b) * 5.6, -6.6, lerp(-7, .9 + Math.sin(b) * 5.6, up) + Math.sin(U.t.value * 1.7 + d.s * 9) * .07); yaw = SUNY; }
    draw('drone', p.x, p.y, p.z, yaw, 0, 0, 0, 0, 0, 0, d.s, 1.25, h ? MINE : [.85, .16, 1], tilt); if (h) draw('bag', p.x, p.y - .52, p.z, yaw, 0, 0, 0, 0, 0, 0, 0, 1.5, WHITE); }
}
function endCam() { const [t0, f, w] = S.eye, [a, b] = f(S.endT - t0), p = endAt(...a), g = endAt(...b), q = U.t.value; camera.position.set(p.x + Math.sin(q * 1.7) * .014, p.y + Math.sin(q * 2.3 + 1) * .012, p.z); camera.lookAt(g.x, g.y, g.z); G.cam.yaw = Math.atan2(g.x - p.x, g.z - p.z); const fov = innerWidth < innerHeight ? Math.min(82, w * 1.38) : w; if (camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); } }
""")
e.r("roofRow(1); $('hud').classList.add('cine'); }, tick: endTick, done: () => S.endT > 15 }","roofRow(); endStage(); $('hud').classList.add('cine'); }, tick: endTick, done: () => S.endT > 16 }")
e.r("set() { noFoes(); roofRow(0); lastTalk(); }","set() { noFoes(); roofRow(); lastTalk(); }")
# --- light: in the morning it comes from the sun
e.r("function setDawn(k) { dawnK = k;","let LDIR = MOON_DIR; function setDawn(k) { dawnK = k; LDIR = k > .02 && S.endT > 4.4 ? SUND : MOON_DIR; if (!k) S.eye = null;")
e.r("addScaledVector(MOON_DIR, 95)","addScaledVector(LDIR, 95)")
e.r("o = moon.target.position, D = MOON_DIR, near","o = moon.target.position, D = LDIR, near")
# --- drawing
e.r("draw('mast', p.x, p.y, p.z, 0, 0, 0, 0, 0, 0, 0, 0, 1.9, dawnK ? [1, .75, .3] : [1, .06, .1]); }","draw('mast', p.x, p.y, p.z, 0, 0, 0, 0, 0, 0, 0, 0, 1.9, dawnK > 0 ? [1, .75, .3] : dawnK ? [.8, .14, 1] : [1, .06, .1]); if (S.eye) endShow(); }")
e.r("m, dt, { near: 1, bite: m.bite, lunge: m.lunge, air: m.air ? .5 : 0 }); }","m, dt, { near: 1, bite: m.bite, lunge: m.lunge, air: m.air ? .5 : 0 }); if (S.eye && S.end === 'rule' && crowdN) crownHead(CROWD[crowdN - 1]); }")
e.r("  if (HO) { houseCam(dt); return; }\n","  if (HO) { houseCam(dt); return; } if (S.eye) { endCam(); return; }\n")
# --- small texts
e.r("Nobody has rung it for a hundred years.","Nobody has rung it for years.")
e.r("set() { S.won = 0; S.big = null; dracIn(); }","set() { S.won = 0; S.big = null; dracIn(); crownLoad(); }")
e.r("set() { S.crown = 1; if (S.post !== 3) S.post = 2;","set() { if (S.post !== 3) S.post = 2; crownLoad(); pop('The black crown', 'You take it with you');")
e.r("S.robe = S.robeT = S.crown = S.hold","S.robe = S.robeT = S.hold")
e.done()
