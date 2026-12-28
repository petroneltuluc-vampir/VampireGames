# the bite that heals, the allies, the watchman
import sys; sys.path.insert(0,sys.path[0]); from ed import Ed
e=Ed()
# ---- who can be bitten
e.r("for (const e of [...G.h, ...G.v]) { if (e.npc || e.k === 'v' && e.e >= Math.floor(G.energy) && !(HO && houseCalm(e))) continue;","for (const e of S.cure && G.story ? [...G.z, ...G.h, ...G.v] : [...G.h, ...G.v]) { if (e.npc || e.k === 'z' && !biteable(e) || e.k === 'v' && e.e >= Math.floor(G.energy) && !(HO && houseCalm(e))) continue;")
e.r("const s = d - c; if (s < bs) { bs = s; b = e; } } return b; }\n/* a claw takes energy","const s = d - c + (S.cure && e.k !== 'z' ? 2.5 : 0); if (s < bs) { bs = s; b = e; } } return b; }\nconst biteable = e => !e.wall && !e.leap && !e.land && !e.held && !(e.fall > 0) && !(e.roof && G.me.bat);\n/* a claw takes energy")
e.r("if (e.k === 'z') { e.mem = 6; if (--e.hp <= 0) { sfx.zdie(e); zdown(e); } else sfx.zhurt(e); } }","if (e.k === 'z') { e.mem = 6; if (S.cure && G.story) { e.stun = 1.5; sfx.zhurt(e); } else if (--e.hp <= 0) { sfx.zdie(e); zdown(e); } else sfx.zhurt(e); } }")
e.r("if (o.k === 'z') { if (--o.hp <= 0) { sfx.zdie(o); zdown(o); } else sfx.zhurt(o); }","if (o.k === 'z') { if (S.cure && G.story) { o.stun = 1.6; sfx.zhurt(o); } /* they hold him for you */ else if (--o.hp <= 0) { sfx.zdie(o); zdown(o); } else sfx.zhurt(o); }")
e.r("pop('+10'); } else if (e.lives > 1) lordBit(e);","pop('+10'); } else if (e.k === 'z') { e.held = 0; S.cure === 2 ? allyIn(e) : heal(e); } else if (e.lives > 1) lordBit(e);")
e.r("(G.h.includes(e) || G.v.includes(e))) { m.lunge = null;","(G.h.includes(e) || G.v.includes(e) || S.cure && G.z.includes(e) && biteable(e))) { m.lunge = null;")
e.r("m.bite = { e, t: e.k === 'h' ? .5 : .75 };","m.bite = { e, t: { h: .5, z: .42, v: .75 }[e.k] };")
e.r("if (e.k === 'h') sfx.bitten(e); else sfx.snarl(e); }","({ h: sfx.bitten, z: sfx.zhurt, v: sfx.snarl })[e.k](e); }")
e.r("...(S.big && G.story && S.big.locks > 0 ? [S.big] : [])","...(S.big && G.story && S.big.locks > 0 && S.big.st !== 'sleep' ? [S.big] : [])")
# ---- the others
e.r("  for (const e of [...G.z]) {\n    if (e.roof && roofFoe(","  for (const e of [...G.z]) {\n    if (e.held) { e.run *= .8; continue; } if (e.roof && roofFoe(")
e.r("* f * (sn ? sn.z : 1)); G.zMax = zMax;","* f * (sn ? sn.z * (sn.steps[ST.s]?.z ?? 1) : 1)); G.zMax = zMax;")
e.r("  robots(dt); if (G.story) storyStep(dt); voices(dt);","  robots(dt); if (G.story) { if (S.al.length) allies(dt); storyStep(dt); } voices(dt);")
# ---- drawing
e.r("if (!e.wall && !e.rest) blob(e.p.x, e.leap ? floorAt(e.p.x, e.p.z, 1) : e.p.y, e.p.z, 1.25, e.fall ? .4 : .62); } showRobots(dt);","if (!e.wall && !e.rest) blob(e.p.x, e.leap ? floorAt(e.p.x, e.p.z, 1) : e.p.y, e.p.z, 1.25, e.fall ? .4 : .62); } if (!FM && G.story && S.al?.length) showAllies(dt); showRobots(dt);")
e.r("lineUp(P.lod[me || Math.hypot(x - c.x, z - c.z) < near ? 0 : 1], v);","lineUp(P.lod[me > 0 || Math.hypot(x - c.x, z - c.z) < (me < 0 ? 4.2 : near) ? 0 : 1], v);")
e.r("w4.near = !!o.near;","w4.near = +(o.near || 0);")
e.r("/^vamp/.test(id) ? 18 : /^(hum|zom)/.test(id) ? 14 : 2","/^vamp/.test(id) ? 18 : /^zom/.test(id) ? 24 : /^hum/.test(id) ? 14 : 2")
e.r("for (const e of G.z) if (e.d < 49) dot(e, e.mem > 0 ? '#c9e04a' : '#7f8f45', 1.9);","for (const e of G.z) if (e.d < 49) dot(e, e.mem > 0 ? '#c9e04a' : '#7f8f45', 1.9); if (G.story) for (const e of S.al) dot(e, '#38e8ff', 1.7);")
# ---- blue eyes: this one works for you
e.r("varying float vFl, vCp; varying vec3 vT;\nvoid bone(","varying float vFl, vCp, vAl; varying vec3 vT;\nvoid bone(")
e.r("vFl = iG.y; vCp = aC; vB = position; vT = iT.rgb;","vFl = iG.y; vCp = aC; vB = position; vT = iT.rgb; vAl = step(4., vT.r); vT.r -= 8.*vAl;")
e.r("'#include <common>\\nvarying float vFl, vCp; varying vec3 vT, vB; uniform vec3 uEye;","'#include <common>\\nvarying float vFl, vCp, vAl; varying vec3 vT, vB; uniform vec3 uEye;")
e.r("outgoingLight += tx.rgb*glowE*2.2 + uEye*eyeE*${COMIC && dead ? '5.' : '1.1'};","outgoingLight += tx.rgb*glowE*2.2 + uEye*eyeE*${COMIC && dead ? '5.' : '1.1'}*(1. - vAl); ${dead ? 'outgoingLight += vAl*(vec3(.06,1.5,3.2)*eyeE + vec3(.01,.30,.62)*(rim*.8 + .05));' : ''}")
# ---- healing
e.block("/* ---------- healing ---------- */","/* ---------- the watchman: a robot dog as big as a truck ---------- */","""/* ---------- the bite that heals, and on the last night the bite that makes allies ---------- */
const zdown = e => { G.stats.z++; die(G.z, e); }, zOut = e => { G.stats.z++; const i = G.z.indexOf(e); if (i >= 0) G.z.splice(i, 1); };
function heal(e) { // a zombie wakes up as a human
  zOut(e); G.energy = Math.max(Math.min(G.energy, 5), G.energy - 5); G.life = Math.min(100, G.life + 10); S.healed = (S.healed || 0) + 1; const h = being('h', { ...e.p }, { npc: 1, well: 1, yaw: e.yaw, seed: e.seed, sc: e.sc, tint: hex(choose(COATS)), d: e.d }); G.h.push(h); sparks(e.p.x, e.p.y + 1, e.p.z, '#fff0b0', 26, 0); sfx.rank(); const w = G.h.filter(q => q.well); if (w.length > 14) G.h.splice(G.h.indexOf(w[0]), 1);
  if (S.healed === 1) radio('Human', 'Where am I? I had such a long dream.'); else if (S.healed === 5) radio('You', 'My bite can heal them. So why did somebody bite ME?');
}
const ALLIES = 20, HOLD = { easy: 8, normal: 10, hard: 12 }, DAZE = { easy: 4.6, normal: 3.8, hard: 3.1 };
function ally(e) { Object.assign(e, { al: 1, keep: 1, held: 0, hold: 0, mem: 0, stun: 0, wind: 0, fall: 0, roof: 0, kx: 0, kz: 0, st: 'go', t: 0, cd: rand(.5, 2), pose: null, pph: undefined, tint: [8 + (e.tint?.[0] ?? .5) * .55, (e.tint?.[1] ?? .5) * .85, Math.min(1.6, (e.tint?.[2] ?? .5) * 1.15 + .06)] }); S.al.push(e); return e; }
function allyIn(e) { // a short bite, and he listens to you
  zOut(e); if (S.al.length >= ALLIES) { G.life = Math.min(100, G.life + 6); return; } ally(e); e.st = 'up'; e.t = 1.05; e.pose = 'kneel'; G.life = Math.min(100, G.life + 6); const n = ST.t.al = S.al.length; keep(); sparks(e.p.x, e.p.y + 1.3, e.p.z, '#40c8ff', 20, 0); sfx.hacked(); pop(n + ' of ' + ALLIES, n === 1 ? 'He belongs to you now' : 'A new ally');
  if (n === 1) radio('You', 'Get up. You come with me.'); else if (n === 5) radio('Emil', 'Look at their eyes! They are blue now. They listen only to you.'); else if (n === 12) radio(FRIEND(), 'They walk behind you like ducklings. Very ugly ducklings.');
}
/* where they wait in front of the church, and where they stand on the tower */
const guardAt = i => { const k = i >> 1; return { x: (i % 2 ? 1 : -1) * (2.5 + k % 4 * 1.45), z: 17.5 + (k >> 2) * 1.55 }; }, topAtAlly = i => { const a = (i % 2 ? 1 : -1) * (.62 + (i >> 1) % 5 * .37), r = 3.7 + (i >> 1 > 4 ? 1.7 : 0); return { a, r }; };
function alliesBack() { // after a pause in the game everybody is here again
  const s = ST.s, m = G.me, n = s === 2 ? Math.min(ST.t.al || 0, ALLIES) : s > 2 ? ALLIES : 0; S.post = s > 3 && s < 7 ? 1 : 0; for (let i = 0; i < n; i++) { const a = i / n * TAU, r = 2.4 + i % 3, g = guardAt(i), p = s === 5 || s === 6 ? { x: g.x, y: 0, z: g.z } : { x: m.p.x + Math.sin(a) * r, y: m.p.y, z: m.p.z + Math.cos(a) * r }; pushOut(p, .36); if (Math.abs(hAt(p.x, p.z)) > 1 && m.p.y < 1) Object.assign(p, m.p); p.y = floorAt(p.x, p.z, p.y + .5); ally(being('z', p, { hp: 9, seed: (i % 4 + rand(.1, .9)) / 4, tint: hex(choose(RAGS), 1.7), d: 9 })); } if (s > 6) toTower();
}
function gather(dt) { if ((S.wave -= dt) > 0) return; S.wave = 1.1; if (G.z.length < 9) spawn('z', 20, 42); for (const z of G.z) if (z.d < 60) z.mem = Math.max(z.mem, 7); }
function toss(e, x, z, v) { const l = Math.hypot(x, z) || 1; Object.assign(e, { st: 'toss', hold: 0, pose: null, vx: x / l * v, vz: z / l * v, vy: rand(4.5, 7), dieT: .05, fall: .01, act: 0, v: 0, run: 0, yaw: Math.atan2(-x, -z) }); if (e.d < 30 && Math.random() < .5) sfx.zhurt(e); }
const bigSpot = (B, k) => { const back = k > 15, a = (k % 16 + .5) / 16 * TAU, x = back ? (k % 2 ? .34 : -.34) : Math.sin(a) * 1.32, z = back ? -1 + (k - 16) * .62 : Math.cos(a) * 2.5, s = Math.sin(B.yaw), c = Math.cos(B.yaw); return { x: B.p.x + x * c + z * s, z: B.p.z - x * s + z * c, y: back ? lerp(2, 1.12, clamp(B.fall / .55, 0, 1)) : 0 }; };
function grip(B) { const free = Array.from({ length: 20 }, (_, i) => i), l = S.al.filter(e => dist(e.p, B.p) < 38).sort((a, b) => dist(a.p, B.p) - dist(b.p, B.p)); for (const e of S.al) e.sl = -1; for (const e of l) { let b = 0, bd = 1e9; free.forEach((k, i) => { const q = bigSpot(B, k), d = Math.hypot(q.x - e.p.x, q.z - e.p.z) + (k > 15 ? 1.5 : 0); if (d < bd) { bd = d; b = i; } }); e.sl = free.splice(b, 1)[0]; } }
function shakeOff(B) { let n = 0; for (const e of S.al) if (e.hold) { n++; toss(e, e.p.x - B.p.x + rand(-.4, .4), e.p.z - B.p.z + rand(-.4, .4), rand(3, 5.5)); } if (n) { sfx.clank(B); G.shake = Math.max(G.shake, .2); } }
function allies(dt) {
  const l = S.al, m = G.me, B = S.big, up = m.p.y > 4, busy = B && (B.st === 'daze' || B.st === 'down'), sb = B ? Math.sin(B.yaw) : 0, cb = B ? Math.cos(B.yaw) : 1; if (S.post === 3) { for (const e of l) { e.d = dist(e.p, m.p); e.act = Math.max(0, e.act - dt * 2.4); } return; }
  S.alY = S.alY == null ? G.cam.yaw : S.alY + wrapA(G.cam.yaw - S.alY) * (1 - Math.exp(-dt * 1.6)); const fx = Math.sin(S.alY), fz = Math.cos(S.alY);
  if (S.post === 2 && !inChurch(m.p) && Math.hypot(m.p.x, m.p.z - 17) > 34) { toTower(); return; }
  l.forEach((e, i) => {
    e.d = dist(e.p, m.p); e.act = Math.max(0, e.act - dt * 2.4); e.cd -= dt; e.t -= dt; if ((e.look = (e.look ?? Math.random() * .3) - dt) <= 0) { e.look = .3; e.see = e.d < 34 && sees(e.p.x, e.p.z, m.p.x, m.p.z); }
    if (e.st === 'toss') { e.vy -= 17 * dt; e.p.x += e.vx * dt; e.p.z += e.vz * dt; e.p.y += e.vy * dt; pushOut(e.p, .36); e.dieT = Math.min(.72, e.dieT + dt * 1.5); const g = groundAt(e.p.x, e.p.z); if (e.p.y <= g && e.vy < 0) { e.p.y = g; e.st = 'lie'; e.t = rand(.5, 1.3); if (e.d < 26) sfx.thud2(e); for (let k = 0; k < 3; k++) puff(e.p.x + rand(-.4, .4), g + .1, e.p.z + rand(-.4, .4), { s0: .3, s1: 1, a: .35, life: .5, c: [.3, .25, .28] }); } return; }
    if (e.st === 'lie') { e.dieT = Math.min(1.05, e.dieT + dt * 1.8); if (e.t <= 0) e.st = 'rise'; return; }
    if (e.st === 'rise') { if ((e.dieT -= dt * 1.15) < .06) { e.fall = 0; e.dieT = undefined; e.st = 'go'; } return; }
    if (e.st === 'up') { step(e, 0, 0, 0, dt); if (e.t <= 0) { e.st = 'go'; e.pose = null; } return; }
    let tx, tz, sp = 8.6, way = false, face = null, stop = .45;
    if (busy && e.sl >= 0) { // onto the watchman
      const q = bigSpot(B, e.sl), dx = q.x - e.p.x, dz = q.z - e.p.z, d = Math.hypot(dx, dz); if (d < (e.hold ? 1.2 : .5)) { if (!e.hold) { e.hold = 1; e.grip = 0; sfx.zattack(e); } e.grip = Math.min(1, e.grip + dt * 2.6); const k = 1 - Math.exp(-dt * 14); e.p.x += dx * k; e.p.z += dz * k; e.p.y += (q.y + groundAt(q.x, q.z) - e.p.y) * k; e.v = 0; e.run *= .8; e.kx = e.kz = 0; e.pose = e.sl > 15 ? 'coil' : null; e.act = .52 + .1 * Math.sin(U.t.value * 9 + e.seed * 40); e.yaw += wrapA((e.sl > 15 ? B.yaw + (e.sl % 2 ? -1.2 : 1.2) : Math.atan2(B.p.x - e.p.x, B.p.z - e.p.z)) - e.yaw) * (1 - Math.exp(-dt * 10)); return; }
      e.hold = 0; e.pose = null; tx = q.x; tz = q.z; stop = .1; sp = 9.2;
    } else if (e.hold) { e.hold = 0; e.pose = null; return; }
    else if (S.post) { const g = guardAt(i), d = Math.hypot(g.x - e.p.x, g.z - e.p.z); if (d > 9) { if (e.d > 42 && !e.see && Math.hypot(g.x - m.p.x, g.z - m.p.z) > 24) { e.p = { x: g.x, y: 0, z: g.z }; return; } const w = ahead(e.p, field(0, 17.5), 3); if (w) { tx = w.x; tz = w.z; } } if (tx == null) { tx = g.x; tz = g.z; } if (S.post === 2 && d < 1.5) { if (e.d < 13 && e.pose !== 'kneel') { e.pose = 'kneel'; e.pph = undefined; } } face = m.p; stop = .3; }
    else { const s = i % 2 ? 1 : -1, k = i >> 1, a = s * (2.1 + k % 3 * 1.25 + (i * .37) % .5), b = 2.5 - Math.floor(k / 3) * 1.5 + (i * .61) % .6; tx = m.p.x + fx * b - fz * a; tz = m.p.z + fz * b + fx * a; if (e.d > 80) { const p = spot(20, 36); if (p) { e.p = p; e.v = 0; } return; } way = e.d > 7 && (!e.see || e.stuck > .3 || e.det > 0) || up && e.d > 9; if (e.stuck > .3) e.det = .8; e.det = (e.det || 0) - dt; if (up && e.d < 9) { tx = e.p.x; tz = e.p.z; } }
    const dx = tx - e.p.x, dz = tz - e.p.z, d = Math.hypot(dx, dz), w = way ? wayTo(e, false) : null; if (e.pose === 'kneel' && S.post === 2) { step(e, 0, 0, 0, dt); e.yaw += wrapA(Math.atan2(m.p.x - e.p.x, m.p.z - e.p.z) - e.yaw) * (1 - Math.exp(-dt * 2)); return; }
    if (w) step(e, w[0], w[1], 8.8, dt, 11); else if (d > stop) step(e, dx, dz, Math.min(sp, .5 + d * 2.7), dt, 11); else { step(e, 0, 0, 0, dt); const y = face ? Math.atan2(face.x - e.p.x, face.z - e.p.z) : S.alY + Math.sin(e.seed * 90 + U.t.value * .3) * .5; e.yaw += wrapA(y - e.yaw) * (1 - Math.exp(-dt * 3)); }
    if (hAt(e.p.x, e.p.z) > e.p.y + 1) { const p = spot(18, 34); if (p) e.p = p; }
    if (busy && B) { const x = e.p.x - B.p.x, z = e.p.z - B.p.z, lx = x * cb - z * sb, lz = x * sb + z * cb, r = Math.hypot(lx / 1.2, lz / 2.35); if (r < 1 && r > .01) { const f = 1 / r; e.p.x = B.p.x + lx * f * cb + lz * f * sb; e.p.z = B.p.z - lx * f * sb + lz * f * cb; } }
    { const x = e.p.x - m.p.x, z = e.p.z - m.p.z, q = Math.hypot(x, z); if (!up && q < .95 && q > .001) { e.p.x += x / q * (.95 - q); e.p.z += z / q * (.95 - q); } } // he never pushes you
    if (e.cd <= 0 && !S.post) for (const o of [...G.z, ...G.v]) { if (o.npc || o.boss || o.held || o.wall || o.leap || o.roof || o.stun > .2 || Math.abs(o.p.y - e.p.y) > 1.2 || dist(o.p, e.p) > 1.5) continue; e.cd = rand(2.6, 4); e.act = 1; e.yaw = Math.atan2(o.p.x - e.p.x, o.p.z - e.p.z); o.stun = o.k === 'z' ? 1.5 : .7; o.wind = 0; if (e.d < 25) sfx.zattack(e); break; } // holds an enemy for you
  });
  for (let i = 0; i < l.length; i++) { const a = l[i]; if (a.hold || a.st !== 'go') continue; for (const b of l) { if (b === a || b.st === 'toss') continue; const x = a.p.x - b.p.x, z = a.p.z - b.p.z, d = x * x + z * z; if (d < .6 && d > 1e-5) { const q = Math.sqrt(d), k = (.78 - q) / q * .22; a.p.x += x * k; a.p.z += z * k; } } }
}
function showAllies(dt) { const c = camera.position; for (const e of S.al) { if ((e.d || 0) > 110 || Math.hypot(e.p.x - c.x, e.p.y + 1.2 - c.y, e.p.z - c.z) < 1.7) continue; drawPerson(e.hum ? 'hum' + Math.floor(e.seed * 3.999) : figOf(e), e, dt, { near: -1 }); blob(e.p.x, e.st === 'toss' ? groundAt(e.p.x, e.p.z) : e.p.y, e.p.z, 1.25, e.fall ? .4 : .6); } }

""")
# ---- the watchman
e.block("function bigIn() {","/* ---------- things to see ---------- */\nfunction mastBody","""function bigIn() { const p = { ...PL.base }; pushOut(p, 1.2); S.hold = S.holdT = 0; S.big = { k: 'big', p, yaw: 2.2, want: 2.2, v: 0, ph: 0, run: 0, act: 0, fall: 1, flash: 0, stun: 0, kx: 0, kz: 0, cd: 0, seed: .4, st: 'sleep', t: 0, locks: 5, led: [.2, .012, .006], d: 99 }; }
function bigTick(dt) {
  const e = S.big, m = G.me; if (!e) return; e.d = dist(e.p, m.p); e.flash = Math.max(0, e.flash - dt * 4); e.act = Math.max(0, e.act - dt * 2); e.t -= dt; const up = m.p.y > 4, st = e.st; S.hold = S.al.reduce((n, a) => n + (a.hold ? 1 : 0), 0); if (S.odd) hunter(dt, 4);
  if (st === 'sleep') { if (e.go && !up && e.d < 17) { e.st = 'wake'; e.t = 2.7; e.see = 0; sfx.dgrowl(e); sfx.servo(e); noise(1.6, 240, 60, .4, .7); G.shake = .3; say('It wakes up!', 'Get out of its way when it runs.', 2.6); } }
  else if (st === 'wake') { step(e, 0, 0, 0, dt); if (e.t < 1.2) e.yaw += wrapA(Math.atan2(m.p.x - e.p.x, m.p.z - e.p.z) - e.yaw) * (1 - Math.exp(-dt * 3)); if (Math.random() < dt * 9) sparks(e.p.x + rand(-1, 1), e.p.y + 1.6, e.p.z + rand(-1, 1), '#ff5030', 2, 0); if (e.t <= 0) { e.st = 'walk'; e.t = 1.3; sfx.bark(e); } }
  else if (e.d > 60 && !up && st !== 'dead') { const p = spot(24, 40); if (p) { shakeOff(e); e.p = p; e.st = 'walk'; e.t = 1.5; } }
  if (e.st === 'walk') { const w = e.see === false || e.stuck > .3 ? wayTo(e, false) : null; if ((e.look = (e.look || 0) - dt) <= 0) { e.look = .25; e.see = sees(e.p.x, e.p.z, m.p.x, m.p.z); } step(e, w ? w[0] : m.p.x - e.p.x, w ? w[1] : m.p.z - e.p.z, up || e.d < 4 ? 0 : 5.2, dt, 6); if (e.t <= 0 && !up && e.see && e.d < 26) { e.st = 'aim'; e.t = 1.05; sfx.dgrowl(e); noise(.5, 300, 90, .3, .8); } }
  else if (e.st === 'aim') { step(e, 0, 0, 0, dt); if (e.t > .3) e.yaw += wrapA(Math.atan2(m.p.x - e.p.x, m.p.z - e.p.z) - e.yaw) * (1 - Math.exp(-dt * 9)); if (e.t <= 0) { e.st = 'rush'; e.t = Math.min(1.7, (e.d + 11) / 17); e.v = 17; e.hitme = 0; sfx.bark(e); } }
  else if (e.st === 'rush') { const s = 17, n = 3; let wall = 0; for (let i = 0; i < n; i++) { e.p.x += Math.sin(e.yaw) * s * dt / n; e.p.z += Math.cos(e.yaw) * s * dt / n; const ox = e.p.x, oz = e.p.z; pushOut(e.p, 1.1); if (Math.hypot(e.p.x - ox, e.p.z - oz) > s * dt / n * .55) wall = 1; } e.run = 1.2; e.ph += s * dt * .9; if (!e.hitme && dist(e.p, m.p) < 2.2 && m.p.y < 3) { e.hitme = 1; e.act = 1; hurt(26, 'The watchman ran over you.', e); }
    for (const a of S.al) if (a.st === 'go' && Math.abs(a.p.y - e.p.y) < 2 && dist(a.p, e.p) < 2.1) { const x = a.p.x - e.p.x, z = a.p.z - e.p.z, q = x * Math.cos(e.yaw) - z * Math.sin(e.yaw) > 0 ? 1 : -1; toss(a, Math.cos(e.yaw) * q + Math.sin(e.yaw) * .7, -Math.sin(e.yaw) * q + Math.cos(e.yaw) * .7, rand(5, 8)); sfx.clank(e); } // it throws your friends aside
    if (wall || e.t <= 0) { e.st = 'daze'; e.t = DAZE[G.diff] + (wall ? 1 : 0); e.v = 0; e.more = 0; S.holdT = 0; grip(e); sfx.servo(e); for (let i = 0; i < 3; i++) sparks(e.p.x, e.p.y + 1.6, e.p.z, '#ffb040', 8, 0); if (wall) G.shake = clamp(1 - e.d / 30, 0, .5); if (!S.toldD) { S.toldD = 1; say('It stands still for a moment', 'Your allies jump at it!', 2.4); } } }
  else if (e.st === 'daze') { e.v = 0; e.run *= .8; e.yaw += Math.sin(U.t.value * 23) * dt * .06 * S.hold; if (Math.random() < dt * (2 + S.hold)) sparks(e.p.x + rand(-1, 1), e.p.y + 1.8, e.p.z + rand(-1, 1), '#ffb040', 2, 0); if (S.hold >= HOLD[G.diff]) { if ((S.holdT += dt) > .4) { e.st = 'down'; e.t = 4.6 + (mira() ? 1.8 : 0); e.open = 1; G.shake = clamp(1 - e.d / 30, 0, .5); sfx.down(e); for (let i = 0; i < 3; i++) sparks(e.p.x, e.p.y + 1.6, e.p.z, '#60e0ff', 8, 0); if (!S.toldBig) { S.toldBig = 1; say('They hold it down!', 'Run to it and use your claws on the blue light.', 2.8); } else say('They hold it down!', 'Now, your claws!', 1.6); } }
    if (e.t <= 0 && e.st === 'daze') { if (S.hold >= HOLD[G.diff] - 3 && !e.more) { e.more = 1; e.t = .9; } else { shakeOff(e); e.st = 'walk'; e.t = rand(1.2, 2.2); if (!S.toldF || G.t - S.toldF > 25) { S.toldF = G.t; say('It shook them off', 'Stay near it, so that more of them can hold it.', 2.6); } } } }
  else if (e.st === 'down') { e.v = 0; e.run *= .8; if (Math.random() < dt * 8) sparks(e.p.x, e.p.y + 1.4, e.p.z, '#60e0ff', 2, 0); if (e.t <= 0) { shakeOff(e); e.st = 'walk'; e.t = rand(1.2, 2.2); sfx.servo(e); } }
  const F = { sleep: 1, down: .55, daze: .1, dead: 1 }[e.st] ?? 0; e.fall = clamp(e.fall + clamp(F - e.fall, -dt * (e.st === 'wake' ? .5 : 2.5), dt * 3), 0, 1); pushOut(e.p, 1.1); if (hAt(e.p.x, e.p.z) > 1) { const p = spot(16, 30); if (p) e.p = p; } e.p.y = groundAt(e.p.x, e.p.z); { const x = m.p.x - e.p.x, z = m.p.z - e.p.z, l = Math.hypot(x, z); if (l < 1.5 && l > .01 && m.p.y < 2.5) { m.p.x += x / l * (1.5 - l); m.p.z += z / l * (1.5 - l); } }
  const pu = .5 + .5 * Math.sin(U.t.value * 1.6), c = e.st === 'down' ? [.05, .6, 1] : e.st === 'aim' ? [2, .05, .02] : e.st === 'daze' ? [1, .5, .04] : e.st === 'sleep' ? [.05 + .3 * pu, .01, .005] : [1, .1, .03], k = 1 - Math.exp(-dt * 8); for (let i = 0; i < 3; i++) e.led[i] += (c[i] - e.led[i]) * k; const f = Math.floor(e.ph / Math.PI); if (f !== e.fN) { e.fN = f; if (e.d < 32 && e.run > .15) { sfx.dstep(e); G.shake = Math.max(G.shake, .1 * (1 - e.d / 32)); } }
}
function bigHit() { const e = S.big, m = G.me; if (!e || e.locks <= 0 || dist(e.p, m.p) > 4) return 0; if (e.st !== 'down') { sfx.clank(e); if (e.st === 'sleep' && !S.toldS) { S.toldS = 1; say('It does not even wake up', 'You are too weak for it alone.', 2.2); } return 1; } if (!e.open) return 1; e.open = 0; e.locks--; e.flash = 1; e.t = Math.min(e.t, .75); sfx.hacked(); sfx.clank(e); for (let i = 0; i < 4; i++) sparks(e.p.x, e.p.y + 1.6, e.p.z, '#50f0ff', 10, 0); if (e.locks > 0) say('Lock broken', e.locks + ' to go.', 1.6); if (e.locks === 2) { hunterIn(); radio('The voice', 'Come back to your ambulance. You will feel nothing. I promise.'); }
  if (e.locks <= 0) { e.st = 'dead'; hunterOut(); sfx.down(e); for (const a of S.al) { a.hold = 0; a.pose = null; a.sl = -1; a.act = 1; } G.life = Math.min(100, G.life + 40); radio('You', 'You did that. All twenty of you.'); for (let i = 0; i < 6; i++) sparks(e.p.x, e.p.y + rand(.5, 2.4), e.p.z, '#ffb040', 14, 0); } return 1; }

""")
# ---- steps of the last night
e.r("if (!S.big) bigIn(); S.big.st = 'wake'; S.big.t = 2.6; for (const e of [...G.v])","if (!S.big) bigIn(); S.big.go = 1; for (const e of [...G.v])")
e.r("set() { S.met = 0; S.cand = null; S.cure = 0; noFoes();","set() { S.met = 0; S.cand = null; S.cure = 0; S.post = 1; noFoes();")
e.r("set() { S.crown = 1; CH.door.u = 4.4; if (G.energy < 160)","set() { S.crown = 1; if (S.post !== 3) S.post = 2; CH.door.u = 4.4; if (G.energy < 160)")
e.r("S.robe = S.robeT = S.crown = S.hold = S.view = 0; S.al = [];","S.robe = S.robeT = S.crown = S.hold = S.view = S.post = 0; S.alY = null; S.al = [];")
# ---- first simple version of the tower
e.r("/* ---------- the endings ---------- */","""/* ---------- the endings ---------- */
function toTower() { S.post = 3; const p = PL.top; S.al.forEach((e, i) => { const { a, r } = topAtAlly(i), x = p.x + Math.sin(a) * r, z = p.z + Math.cos(a) * r; Object.assign(e, { p: { x, y: p.y, z }, st: 'go', pose: null, hold: 0, fall: 0, v: 0, run: 0, yaw: Math.atan2(p.x - x, p.z - z) }); }); }
function roofRow(k) { if (S.post !== 3) toTower(); }""")
e.done()
