/* ================= robot dogs, drones and ambulances =================
   Both machines are designed and built here, plate by plate. Parts: 9 fixed, 10-13 legs, 14 trunk, 15 head, 16 drone, 20-23 rotors, 25 blur of a rotor. */
class Robot extends Body {
  plate(p0, p1, w0, t0, w1, t1, col, o = {}) { // a beam with cut edges from p0 to p1; w: width, t: thickness
    const a = v3(...p0), b = v3(...p1), d = b.clone().sub(a), L = d.length(); d.divideScalar(L); const s = Math.abs(d.x) < .9 ? v3(1, 0, 0) : v3(0, 0, 1); s.addScaledVector(d, -s.dot(d)).normalize(); const u = d.clone().cross(s), c = hex(col), i0 = this.p.length / 3, e = Math.min(o.cut ?? .018, L * .3), k = o.k ?? .28, at = this.i.length;
    const ring = (f, w, t, q) => { const x = w / 2 * q, y = t / 2 * q, h = Math.min(x, y) * 2 * k; for (const [m, n] of [[x - h, -y], [x, -y + h], [x, y - h], [x - h, y], [-x + h, y], [-x, y - h], [-x, -y + h], [-x + h, -y]]) { const r = a.clone().addScaledVector(d, f).addScaledVector(s, m).addScaledVector(u, n); this.v(r.x, r.y, r.z, c, o.part || 0, o.bend || 0, o.tint || 0, o.glow || 0); } };
    ring(0, w0, t0, .82); ring(e, w0, t0, 1); ring(L - e, w1, t1, 1); ring(L, w1, t1, .82); for (let r = 0; r < 3; r++) for (let q = 0; q < 8; q++) { const A = i0 + r * 8 + q, D = i0 + r * 8 + (q + 1) % 8; this.i.push(A, D, A + 8, D, D + 8, A + 8); }
    for (let q = 1; q < 7; q++) this.i.push(i0, i0 + q + 1, i0 + q, i0 + 24, i0 + 24 + q, i0 + 24 + q + 1); return this.outward(at);
  }
  outward(at) { let V = 0; const P = this.p, g = i => v3(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]); for (let k = at; k < this.i.length; k += 3) V += g(this.i[k]).dot(g(this.i[k + 1]).cross(g(this.i[k + 2]))); if (V < 0) for (let k = at; k < this.i.length; k += 3) { const t = this.i[k]; this.i[k] = this.i[k + 1]; this.i[k + 1] = t; } return this; }
  hoop(x, y, z, r, w, col, o, n = 18) { const b = this.p.length / 3, c = hex(col), at = this.i.length; for (let i = 0; i < n; i++) for (let q = 0; q < 4; q++) { const a = i / n * TAU, e = q / 4 * TAU, R = r + Math.cos(e) * w; this.v(x + Math.cos(a) * R, y + Math.sin(e) * w * 1.5, z + Math.sin(a) * R, c, o.part, 0, 0, 0); } for (let i = 0; i < n; i++) for (let q = 0; q < 4; q++) { const A = b + i * 4 + q, B = b + i * 4 + (q + 1) % 4, C = b + (i + 1) % n * 4 + q, D = b + (i + 1) % n * 4 + (q + 1) % 4; this.i.push(A, B, C, B, D, C); } return this.outward(at); }
  disc(x, y, z, r, col, part, n = 16) { const c = hex(col), b = this.v(x, y, z, c, part, 0, 0, 0); for (let i = 0; i < n; i++) this.v(x + Math.cos(i / n * TAU) * r, y, z + Math.sin(i / n * TAU) * r, c, part, 0, 0, 0); for (let i = 0; i < n; i++) this.i.push(b, b + 1 + (i + 1) % n, b + 1 + i); return this; }
}
const R_DARK = '#30343e', R_MID = '#5a616e', R_SHELL = '#8f95a1', R_RED = '#8c1d2b', R_RUB = '#15161a';
function dogBody() {
  const b = new Robot(), T = { part: 14 }, H = { part: 15 }, led = { tint: 1, glow: 1 };
  b.plate([0, .655, -.43], [0, .675, .43], .27, .2, .3, .23, R_DARK, T); b.plate([0, .775, -.4], [0, .8, .05], .2, .07, .27, .1, R_SHELL, T); b.plate([0, .8, .07], [0, .79, .42], .28, .11, .2, .08, R_SHELL, T); // trunk and back plates
  b.plate([0, .845, -.3], [0, .856, .0], .035, .02, .035, .02, '#ffffff', { ...T, ...led });
  for (const s of [-1, 1]) {
    b.plate([s * .152, .69, -.2], [s * .162, .7, .2], .035, .13, .035, .15, R_RED, T); b.plate([s * .172, .7, -.14], [s * .182, .71, .14], .016, .022, .016, .022, '#ffffff', { ...T, ...led });
    for (const [z, p] of [[.33, s < 0 ? 10 : 11], [-.33, s < 0 ? 12 : 13]]) {
      b.plate([s * .12, .63, z], [s * .27, .63, z], .17, .17, .15, .15, R_MID, { ...T, k: .42 }); b.plate([s * .265, .63, z], [s * .285, .63, z], .09, .09, .07, .07, R_RED, { ...T, k: .42, cut: .006 });
      const L = { part: p }, S = { part: p, bend: 1 }; b.plate([s * .225, .67, z + .01], [s * .225, .355, z - .115], .075, .15, .055, .085, R_SHELL, L); b.plate([s * .185, .6, z - .02], [s * .185, .4, z - .1], .02, .06, .02, .04, R_DARK, L);
      b.plate([s * .18, .36, z - .11], [s * .27, .36, z - .11], .085, .085, .085, .085, R_DARK, { ...L, k: .42 }); b.plate([s * .225, .37, z - .115], [s * .225, .07, z + .01], .05, .075, .035, .045, R_MID, S); b.plate([s * .225, .33, z - .075], [s * .225, .17, z - .012], .022, .022, .018, .018, '#c9ced6', S); b.plate([s * .225, .085, z - .02], [s * .225, .0, z + .02], .065, .09, .075, .12, R_RUB, { ...S, k: .4 });
    }
    b.plate([s * .06, 1.03, .56], [s * .085, 1.2, .47], .045, .075, .012, .02, R_SHELL, H); b.plate([s * .062, 1.04, .585], [s * .083, 1.15, .52], .02, .03, .008, .01, R_RED, H); // ears
    b.plate([s * .05, .925, .7], [s * .035, .9, .89], .03, .05, .02, .035, R_RED, H);
  }
  b.plate([0, .76, .36], [0, .97, .54], .13, .15, .11, .13, R_DARK, H); b.plate([0, .8, .33], [0, .95, .46], .07, .05, .06, .04, R_SHELL, H);
  b.plate([0, .975, .43], [0, .975, .74], .17, .13, .19, .17, R_SHELL, H); b.plate([0, .945, .71], [0, .915, .92], .14, .12, .09, .075, R_DARK, H); b.plate([0, .885, .6], [0, .87, .88], .1, .035, .06, .025, R_MID, H); b.plate([0, .925, .915], [0, .925, .935], .05, .035, .04, .028, R_RUB, H); b.plate([0, 1.0, .728], [0, .995, .75], .165, .05, .15, .04, '#ffffff', { ...H, ...led, cut: .006 }); // visor
  b.plate([0, .76, -.4], [0, 1.02, -.6], .03, .03, .012, .012, R_DARK, T); b.plate([0, 1.02, -.6], [0, 1.06, -.63], .028, .028, .028, .028, '#ffffff', { ...T, ...led }); return b;
}
function droneBody() {
  const b = new Robot(), T = { part: 16 }, led = { ...T, tint: 1, glow: 1 }, A = .36;
  b.plate([0, .01, -.2], [0, .01, .22], .22, .1, .26, .13, R_DARK, T); b.plate([0, .085, -.16], [0, .085, .16], .14, .06, .19, .08, R_SHELL, { ...T, k: .4 }); b.plate([0, .122, -.09], [0, .127, .07], .03, .014, .03, .014, '#ffffff', led); b.plate([0, .01, .215], [0, .01, .235], .2, .05, .18, .04, '#ffffff', led);
  b.plate([0, -.05, .1], [0, -.11, .12], .07, .07, .06, .06, R_MID, T); b.ball(0, -.15, .13, .06, .06, .06, R_RUB, T, 9); b.plate([0, -.155, .18], [0, -.155, .195], .05, .05, .04, .04, '#ffffff', { ...led, k: .42 });
  let i = 0; for (const z of [-1, 1]) for (const s of [-1, 1]) {
    const x = s * A, q = z * A, r = { part: 20 + i++ }; b.plate([s * .08, .02, z * .1], [x, .03, q], .06, .035, .035, .028, R_RED, T); b.plate([x, -.01, q], [x, .1, q], .075, .075, .06, .06, R_MID, { ...T, k: .42 }); b.plate([x, -.035, q], [x, -.012, q], .05, .05, .05, .05, '#ffffff', { ...led, k: .42 }); b.hoop(x, .1, q, .265, .011, R_SHELL, T);
    for (const a of [0, 2.094, 4.189]) b.plate([x + Math.cos(a) * .03, .03, q + Math.sin(a) * .03], [x + Math.cos(a) * .262, .092, q + Math.sin(a) * .262], .014, .014, .01, .01, R_DARK, T);
    for (const a of [0, Math.PI]) b.plate([x + Math.cos(a) * .012, .112, q + Math.sin(a) * .012], [x + Math.cos(a) * .24, .118, q + Math.sin(a) * .24], .04, .008, .022, .006, '#8a8f9a', r); b.disc(x, .116, q, .245, '#8a90a0', 25);
    b.plate([s * .1, -.04, z * .09], [s * .17, -.24, z * .1], .02, .02, .016, .016, R_DARK, T);
  }
  for (const s of [-1, 1]) b.plate([s * .17, -.24, -.2], [s * .17, -.24, .2], .022, .022, .022, .022, R_RUB, T); return b;
}
function bagBody() { const b = new Robot(), P = { part: 9 }; b.plate([0, -.12, 0], [0, .12, 0], .17, .055, .15, .035, '#b30f22', { ...P, glow: .25, k: .2 }); b.plate([0, -.05, 0], [0, .05, 0], .11, .061, .11, .057, '#efe9e2', { ...P, cut: .003 }); b.plate([0, -.028, 0], [0, .028, 0], .02, .066, .02, .062, '#c4182c', { ...P, cut: .003, glow: .3 }); b.plate([-.028, 0, 0], [.028, 0, 0], .064, .02, .064, .02, '#c4182c', { ...P, cut: .003, glow: .3 }); b.plate([0, .11, 0], [0, .16, 0], .06, .02, .05, .016, '#dcd8d2', P); for (const s of [-1, 1]) b.plate([s * .035, -.12, 0], [s * .04, -.2, 0], .014, .014, .01, .01, '#e8c9c4', P); return b; }
kind('dog', dogBody(), 12); kind('drone', droneBody(), 8); kind('bag', bagBody(), 8);

/* ---------- rules ---------- */
const BAG = 20, BAGS = 10, REFILL = 60, DOGS = 2, DRONES = 2, RANGE = 110, HACKT = 1.2, WILD = [1, .36, .02], MINE = [.02, .72, 1]; // colours of the lights
const AMB = []; let use = null, robT = 0;
function resetRobots() {
  for (const a of AMB) dropTag(a); AMB.length = 0; for (const c of CARPARK.ambulance) if (c[7] < 9) { const L = CARS.ambulance.L / 2 - .5; AMB.push({ p: { x: c[0], y: c[1], z: c[2] }, d: 999, yaw: c[3], bx: c[0] - Math.sin(c[3]) * L, bz: c[2] - Math.cos(c[3]) * L, bags: BAGS, t: Math.random() * REFILL }); }
  G.r = []; G.f = []; use = null; robT = 0; IN.use = 0; G.stats.hack = G.stats.bags = 0; wild('r', 12, 26); wild('f', 16, 34); wild('r', 40, 80); wild('f', 45, 85);
}
function wild(k, a, b) { const p = spot(a, b); if (!p) return; G[k].push(being(k, p, { mine: 0, hp: 8, off: 0, hy: 2.5, tilt: 0, roll: 0, vx: 0, vy: 0, vz: 0, sc: 1, st: 'wait', led: [...WILD], hack: 0, d: dist(p, G.me.p) })); }
const crew = l => l.filter(e => e.mine).length;
function pickUse() { // what the third button would do right now
  const m = G.me; let b = null, bd = 5; if (m.bite || m.lunge) return null; for (const l of [G.r, G.f]) if (crew(l) < (l === G.r ? DOGS : DRONES)) for (const e of l) if (!e.mine && !e.odd && Math.abs(e.p.y - m.p.y) < 6) { const d = dist(e.p, m.p); if (d < bd) { bd = d; b = e; } } if (b) return { e: b, k: 'hack' };
  if (!m.bat && m.p.y < 4) for (const a of AMB) if (a.bags > 0 && atAmb(a, m.p)) return { e: a, k: 'blood' }; return null;
}
const atAmb = (a, p) => { const s = Math.sin(a.yaw), c = Math.cos(a.yaw), x = p.x - a.p.x, z = p.z - a.p.z, u = Math.max(0, Math.abs(x * s + z * c) - 3.77), v = Math.max(0, Math.abs(x * c - z * s) - 1.25); return Math.hypot(u, v) < 1.5; };
function useStep(dt) {
  const m = G.me; if (use) { const e = use.e; let ok = !m.bite && !m.lunge; if (use.k === 'hack') ok &&= !e.mine && dist(e.p, m.p) < 8 && G[e.k].includes(e); else ok &&= !m.bat && e.bags > 0 && atAmb(e, m.p); if (!ok) { use = null; if (e.k) e.hack = 0; } else {
    use.t += dt; const T = use.k === 'hack' ? hackT() : 1.6; use.q = use.t / T; if (use.k === 'hack') { e.hack = use.q; if (Math.random() < dt * 40) { const q = Math.random(), y = e.p.y + (e.k === 'f' ? e.hy : .8); puff(lerp(m.p.x, e.p.x, q), lerp(m.p.y + 1.2, y, q), lerp(m.p.z, e.p.z, q), { s0: .16, s1: .05, a: 1, add: 1, life: .3, c: [.2, 1, 1.2] }); } }
    if (use.t >= T) { if (use.k === 'hack') hacked(e); else { e.bags--; G.stats.bags++; gain(BAG, m.p.x, m.p.y + 1.2, m.p.z); sfx.gulp(); pop('+' + BAG, 'Blood bag'); } use = null; } } }
  if (IN.use) { IN.use = 0; if (!use) { const t = pickUse(); if (t) { use = { ...t, t: 0, q: 0 }; t.k === 'hack' ? sfx.hack() : sfx.bag(); } else if (!isTouch) IN.hit = .25; } }
}
function hacked(e) {
  e.mine = 1; e.his = e.hack = 0; e.hp = dogHp(); if (G.story) { if (e.k === 'r' && crew(G.r) === 1) e.named = 1; recording(); } G.stats.hack++; sfx.hacked(); if (e.k === 'r') { e.act = .7; sfx.bark(e); } else { e.p.y += e.hy; e.st = 'wait'; } sparks(e.p.x, e.p.y + .6, e.p.z, '#40f0ff', 22, 0); const n = crew(e.k === 'r' ? G.r : G.f);
  if (e.k === 'r') say('Robot dog hacked', n > 1 ? n + ' dogs guard you now.' : 'It walks around you and keeps zombies and vampires off your back.', 2.6); else say('Drone hacked', 'It fetches blood bags from the nearest ambulance. ' + BAG + ' energy each.', 2.8);
}
/* ---------- the whole system, once per step ---------- */
function robots(dt) {
  const m = G.me, E = Math.floor(G.energy); useStep(dt);
  for (const a of AMB) { a.d = dist(a.p, m.p); if ((a.t += dt) >= REFILL) { a.t -= REFILL; if (a.bags < BAGS) { const was = a.bags; a.bags = BAGS; if (!was && a.d < RANGE && G.f.some(f => f.mine && f.st === 'wait')) { sfx.refill(); say('Ambulance refilled', 'Your drone is on its way.', 1.8); } } } }
  for (const l of [G.r, G.f]) for (let i = l.length; i--;) { const e = l[i]; e.d = dist(e.p, m.p); e.act = Math.max(0, e.act - dt * 2.6); e.flash = Math.max(0, e.flash - dt * 5); e.cd -= dt; if (!e.mine && !e.keep && e.d > 135) l.splice(i, 1); const c = e.odd ? VIOLET : e.mine ? MINE : e.his ? [1, .02, .03] : WILD, k = 1 - Math.exp(-dt * 6); for (let q = 0; q < 3; q++) e.led[q] += (c[q] * (e.hack ? .5 + .5 * Math.sin(U.t.value * 40) : 1) - e.led[q]) * k; }
  if ((robT -= dt) <= 0) { robT = 2; if (G.r.length - crew(G.r) < 3) wild('r', 45, 100); if (G.f.length - crew(G.f) < 2) wild('f', 45, 100); }
  dogs(dt, m, E); G.f.forEach(e => e.odd ? 0 : e.mine ? drone(e, dt, m) : e.hack ? (e.v *= .9, e.vx = e.vz = 0) : (wander(e, 2.6, dt), e.hy = 2.5 + Math.sin(U.t.value * 1.7 + e.seed * 20) * .18, e.tilt = e.v * .06));
  for (const l of [G.r, G.f]) for (const e of l) if (!e.mine && !e.odd && e.d < 13 && !G.told['m' + e.k] && sees(e.p.x, e.p.z, m.p.x, m.p.z)) { G.told['m' + e.k] = 1; e.k === 'r' ? say('A robot dog', 'Go close and press Hack. Then it guards you.', 3) : say('A drone', 'Go close and press Hack. Then it brings you blood.', 3); }
  hum(dt);
}
/* ---------- the dogs: a wall behind you ---------- */
function dogs(dt, m, E) {
  const pack = G.r.filter(e => e.mine), up = m.p.y > 4, foes = up ? [] : [...G.z, ...G.v].filter(e => !e.held && !e.wall && !e.leap && e.mem > 0 && e.d < 14 && (e.k === 'z' || e.e >= E)); const f = forward(m);
  for (const e of foes) { const c = ((e.p.x - m.p.x) * f[0] + (e.p.z - m.p.z) * f[1]) / (e.d || 1); e.rank = e.d + (c > .3 ? 4 : 0); } foes.sort((a, b) => a.rank - b.rank); // what comes from behind first
  const on = pack.filter(e => !(e.off > 0)), taken = new Set(); for (const q of foes.slice(0, on.length)) { let b = null, bd = 16; for (const e of on) if (!taken.has(e)) { const d = dist(e.p, q.p); if (d < bd) { bd = d; b = e; } } if (b) { taken.add(b); b.foe = q; } }
  let i = 0; for (const e of G.r) {
    if (!e.mine) { if (e.his) hisDog(e, dt, m); else if (e.hack) step(e, 0, 0, 0, dt); else wander(e, 1.7, dt); steps(e); continue; }
    if (e.off > 0) { e.off -= dt; step(e, 0, 0, 0, dt); e.fall = Math.min(1, (e.fall || 0) + dt * 3); if (Math.random() < dt * 5) sparks(e.p.x, e.p.y + .5, e.p.z, '#ffb040', 2, 0); if (e.off <= 0) { e.hp = dogHp(); sfx.hacked(e); } continue; } e.fall = Math.max(0, (e.fall || 0) - dt * 2.5);
    const n = on.length, k = i++, q = taken.has(e) ? e.foe : null; e.guard = q; let tx, tz, a;
    if (q) { const d = Math.max(q.d, .01), r = clamp(d - .9, .9, 3); tx = m.p.x + (q.p.x - m.p.x) / d * r; tz = m.p.z + (q.p.z - m.p.z) / d * r; } // stand between the enemy and me
    else { const quiet = m.run < .15, w = U.t.value; a = quiet && !up ? w * .55 + k * TAU / n : m.yaw + Math.PI + (k - (n - 1) / 2) * (n > 2 ? .72 : .95) + Math.sin(w * .9 + k * 2.1) * .28; const r = quiet ? 2.7 : 2.3 + (k % 2) * .5; tx = m.p.x + Math.sin(a) * r + (m.vx || 0) * .22; tz = m.p.z + Math.cos(a) * r + (m.vz || 0) * .22; }
    const dx = tx - e.p.x, dz = tz - e.p.z, d = Math.hypot(dx, dz), far = dist(e.p, m.p); if (far > 75) { const p = spot(18, 34); if (p) { e.p = p; e.v = 0; continue; } }
    if (d < .3 || up && far < 9) { step(e, 0, 0, 0, dt); const y = q ? Math.atan2(q.p.x - e.p.x, q.p.z - e.p.z) : Math.atan2(e.p.x - m.p.x, e.p.z - m.p.z); e.yaw += wrapA(y - e.yaw) * (1 - Math.exp(-dt * 4)); }
    else { const sp = Math.min(11.5, 1.2 + d * 3.4 + (m.v > 3 && d > .8 ? 2 : 0)); let w = null; if (far > 5 && (e.stuck > .25 || (e.det = (e.det || 0) - dt) > 0 || !sees(e.p.x, e.p.z, tx, tz))) { if (e.stuck > .25) e.det = .7; w = wayTo(e, false); } step(e, w ? w[0] : dx, w ? w[1] : dz, w ? 11.5 : sp, dt, 13); }
    for (const o of pack) if (o !== e) { const x = e.p.x - o.p.x, z = e.p.z - o.p.z, l = Math.hypot(x, z); if (l < .95 && l > .001) { const s = (.95 - l) / l * .4; e.p.x += x * s; e.p.z += z * s; } }
    { const x = e.p.x - m.p.x, z = e.p.z - m.p.z, l = Math.hypot(x, z); if (!up && l < 1 && l > .001) { const s = (1 - l) / l; e.p.x += x * s; e.p.z += z * s; } }
    pushOut(e.p, .36); if (hAt(e.p.x, e.p.z) > 1) { const p = spot(18, 34); if (p) e.p = p; }
    for (const o of [...G.z, ...G.v]) { if (o.wall || o.leap) continue; // nobody walks through a dog
      if (o.held || o.k === 'v' && o.e < E || Math.abs(o.p.y - e.p.y) > 1.5) continue; const x = o.p.x - e.p.x, z = o.p.z - e.p.z, l = Math.hypot(x, z) || .01; if (l > 2) continue; if (l < 1.05) { const s = (1.05 - l) / l; o.p.x += x * s; o.p.z += z * s; pushOut(o.p, .36); }
      if (e.cd <= 0 && l < 1.9 && !(o.stun > .3)) { e.cd = rand(.8, 1.1); e.act = 1; e.yaw = Math.atan2(x, z); const ax = o.p.x - m.p.x, az = o.p.z - m.p.z, al = Math.hypot(ax, az) || 1; o.kx = ax / al * 9 + x / l * 3; o.kz = az / al * 9 + z / l * 3; o.stun = .8; o.flash = 1; o.wind = 0; o.mem = Math.max(o.mem, 3); sfx.snap(e); if (Math.random() < .5) sfx.bark(e); if (o.k === 'z') { if (--o.hp <= 0) { sfx.zdie(o); zdown(o); } else sfx.zhurt(o); } else { if (o.boss) bossPain(o, 4); sfx.snarl(o); } }
      else if (o.stun <= 0 && o.cd <= 0 && l < 1.5 && o.mem > 0) { o.act = 1; o.cd = 1.2; e.hp -= o.k === 'v' ? 3 : 1; e.flash = 1; e.kx = -x / l * 3; e.kz = -z / l * 3; sfx.clank(e); o.k === 'z' ? sfx.zattack(o) : 0; if (e.hp <= 0) { e.off = 10; e.act = 0; sfx.down(e); if (!G.told.off) { G.told.off = 1; say((G.story && e.named ? ST.dog : 'A dog') + ' broke down', 'It repairs itself in 10 seconds.', 2); } } }
    }
    if ((e.say = (e.say ?? rand(2, 6)) - dt) <= 0) { e.say = q ? rand(1.4, 3) : rand(7, 15); q ? (Math.random() < .6 ? sfx.bark(e) : sfx.dgrowl(e)) : sfx.servo(e); } steps(e);
  }
}
function steps(e) { if (e.d > 26) return; const s = Math.floor(e.ph / Math.PI); if (s !== e.stepN) { e.stepN = s; if (e.run > .12) sfx.dstep(e); } }
function flyTo(e, dt, tx, ty, tz, top) { // over the houses to a point; returns how far it still is
  const dx = tx - e.p.x, dz = tz - e.p.z, d = Math.hypot(dx, dz), ux = dx / (d || 1), uz = dz / (d || 1); let need = ty; const at = Math.min(d, 20); // houses in the way: over them
  if (d > 3) { need = Math.max(ty, d > 14 ? 7 : 0); for (let s = 0; s <= at; s += 1.4) need = Math.max(need, (hAt(e.p.x + ux * s, e.p.z + uz * s) || -9) + 1.7); } const low = hAt(e.p.x + ux * 1.6, e.p.z + uz * 1.6) > e.p.y - .7;
  const sp = low ? 0 : Math.min(top, d * 2.6), kk = 1 - Math.exp(-dt * (low ? 9 : 3.2)); e.vx += (ux * sp - e.vx) * kk; e.vz += (uz * sp - e.vz) * kk; e.vy += (clamp((need - e.p.y) * 2.6, -7, 12) - e.vy) * (1 - Math.exp(-dt * 6)); e.p.x += e.vx * dt; e.p.z += e.vz * dt; e.p.y = Math.max(e.p.y + e.vy * dt, floorAt(e.p.x, e.p.z, e.p.y + 1) + .7); e.v = Math.hypot(e.vx, e.vz);
  const want = e.v > 1.2 ? Math.atan2(e.vx, e.vz) : e.st === 'wait' ? G.me.yaw : e.yaw; e.yaw += wrapA(want - e.yaw) * (1 - Math.exp(-dt * 5)); e.tilt = lerp(e.tilt, clamp(e.v * .045, 0, .5), 1 - Math.exp(-dt * 5)); return d;
}
/* ---------- the drones: blood by air ---------- */
function goAmb(e, m) { let b = null, bd = RANGE; for (const a of AMB) { const wait = G.f.filter(f => f !== e && f.goal === a && (f.st === 'go' || f.st === 'load')).length; if (a.bags - wait > 0 && a.d < bd) { bd = a.d; b = a; } } return b; }
function drone(e, dt, m) {
  let tx, ty, tz; const k = G.f.filter(f => f.mine).indexOf(e), side = k % 2 ? -1 : 1, bob = Math.sin(U.t.value * 2.1 + e.seed * 9) * .12;
  if (e.st === 'wait') { if ((e.t -= dt) <= 0) { e.t = .5; const a = goAmb(e, m); if (a) { e.goal = a; e.st = 'go'; sfx.beep(e); } else if (!G.told.dry) { G.told.dry = 1; say('No blood left nearby', 'Your drone stays with you until an ambulance is refilled.', 2.8); } } }
  else if (e.st === 'go' && (e.goal.bags <= 0 || e.goal.d > RANGE + 45)) { e.st = 'wait'; e.t = 0; }
  if (e.st === 'wait') { const c = Math.cos(m.yaw), s = Math.sin(m.yaw); tx = m.p.x - s * 2.3 + c * 1.35 * side; tz = m.p.z - c * 2.3 - s * 1.35 * side; ty = m.p.y + (m.bat ? .6 : 2.75) + bob; }
  else if (e.st === 'back') { tx = m.p.x + Math.sin(m.yaw + side) * .9; tz = m.p.z + Math.cos(m.yaw + side) * .9; ty = m.p.y + (m.bat ? .9 : 2.5); }
  else { tx = e.goal.bx; tz = e.goal.bz; ty = e.goal.p.y + 3.7 + bob; }
  const d = flyTo(e, dt, tx, ty, tz, e.st === 'wait' ? 15 : 12.5);
  if (e.st === 'go' && d < .7 && Math.abs(e.p.y - ty) < .7) { e.st = 'load'; e.t = 1.8; }
  else if (e.st === 'load') { if ((e.t -= dt) <= 0) { const a = e.goal; if (a.bags > 0) { a.bags--; e.st = 'back'; e.bag = 1; sfx.bag(e); } else { e.st = 'wait'; e.t = 0; } } }
  else if (e.st === 'back' && d < 1.7 && Math.abs(e.p.y - ty) < 1.6) { e.bag = 0; G.stats.bags++; gain(BAG, e.p.x, e.p.y - .4, e.p.z); sfx.bag(); sfx.gulp(); pop('+' + BAG, 'Your drone brought blood'); e.st = 'wait'; e.t = .25; }
}
/* ---------- other vampires want the bags too ---------- */
function loot(e, dt) {
  if (e.amb) { const a = e.amb; if (a.bags <= 0 || e.took >= 3 || (e.lootT += dt) > 26) { e.amb = null; e.thirst = rand(35, 80); return false; } if (!atAmb(a, e.p)) { chase(e, a.p, 5.2, dt, true); return true; } step(e, a.p.x - e.p.x, a.p.z - e.p.z, .3, dt); if ((e.sip = (e.sip ?? 2) - dt) <= 0) { e.sip = 2.6; e.took++; a.bags--; e.e += BAG; e.act = .6; sfx.sip(e); if (a.d < 45 && !G.told.steal) { G.told.steal = 1; say('A vampire steals blood', 'Each bag makes it ' + BAG + ' stronger. Ambulances refill every minute.', 3); } } return true; }
  e.thirst = (e.thirst ?? rand(4, 40)) - dt; if (e.thirst > 0) return false; e.thirst = 6; const a = nearest(AMB, e.p, 45, a => a.bags > 0 && sees(e.p.x, e.p.z, a.bx, a.bz)); if (a) { e.amb = a; e.took = 0; e.lootT = 0; e.sip = 1.5; } return !!a;
}
/* ---------- humans who saved themselves on a roof ---------- */
const flat = (x, z, h) => Math.abs(hAt(x + .55, z) - h) < .1 && Math.abs(hAt(x - .55, z) - h) < .1 && Math.abs(hAt(x, z + .55) - h) < .1 && Math.abs(hAt(x, z - .55) - h) < .1;
function roofFolk(a, b) {
  const m = G.me; for (let t = 0; t < 60; t++) { const q = Math.random() * TAU, d = rand(a, b), x = m.p.x + Math.sin(q) * d, z = m.p.z + Math.cos(q) * d, h = hAt(x, z); if (h < 3 || h > 17.5 || !flat(x, z, h) || dist({ x, z }, m.p) < 14) continue; let n = 0; for (const [u, v] of [[3, 0], [-3, 0], [0, 3], [0, -3]]) if (Math.abs(hAt(x + u, z + v) - h) < .1) n++; if (n < 2 || G.h.some(e => e.roof && dist(e.p, { x, z }) < 30)) continue;
    const g = G.roofs = (G.roofs || 0) + 1, want = 2 + Math.floor(Math.random() * 3); for (let i = 0, k = 0; i < want && k < 30; k++) { const X = x + rand(-3.5, 3.5), Z = z + rand(-3.5, 3.5); if (!flat(X, Z, h)) continue; const p = { x: X, y: h, z: Z }; if (pushOut(p, .36) && !flat(p.x, p.z, h)) continue; G.h.push(being('h', p, { roof: h, g, tint: hex(choose(COATS)) })); i++; } return true; } return false;
}
function roofHuman(e, dt, m) { // never over the edge
  if (e.npc) { step(e, 0, 0, 0, dt); e.yaw += wrapA(Math.atan2(m.p.x - e.p.x, m.p.z - e.p.z) - e.yaw) * (1 - Math.exp(-dt * 3)); e.p.y = e.roof; return; } const ox = e.p.x, oz = e.p.z, h = e.roof; if (e.d < 15 && m.p.y > h - 3.5) { if (e.mem <= 0) sfx.scream(e); e.mem = 4; } else e.mem -= dt;
  if (e.mem > 0) { const ax = (ox - m.p.x) / (e.d || 1), az = (oz - m.p.z) / (e.d || 1); let b = null, bv = -.35; for (let i = 0; i < 12; i++) { const a = i / 12 * TAU, x = Math.sin(a), z = Math.cos(a); if (!flat(ox + x * .7, oz + z * .7, h)) continue; const room = flat(ox + x * 2, oz + z * 2, h) ? .5 : 0, v = x * ax + z * az + room + (x * Math.sin(e.yaw) + z * Math.cos(e.yaw)) * .3; if (v > bv) { bv = v; b = [x, z]; } } b ? step(e, b[0], b[1], 4.3, dt, 12) : step(e, 0, 0, 0, dt); }
  else wander(e, 1.1, dt); if (!flat(e.p.x, e.p.z, h)) { e.p.x = ox; e.p.z = oz; e.v = 0; e.kx = e.kz = 0; e.hit = true; } e.p.y = h;
}
/* ---------- drawing ---------- */
function ambTag(t, a) { const wait = Math.ceil(REFILL - a.t), k = 'A' + a.bags + (a.bags ? '' : ':' + wait); if (t.key === k) return; t.key = k; const g = t.c.getContext('2d'), full = a.bags > 0; g.clearRect(0, 0, 192, 80); g.fillStyle = full ? 'rgba(246,240,236,.95)' : 'rgba(40,34,42,.88)'; g.beginPath(); g.roundRect(20, 6, 152, 54, 14); g.fill(); g.fillStyle = full ? '#d3122c' : '#8a7f88'; g.fillRect(48, 15, 13, 36); g.fillRect(36, 27, 37, 13); g.beginPath(); g.moveTo(84, 60); g.lineTo(96, 76); g.lineTo(108, 60); g.fillStyle = full ? '#f6f0ec' : '#28222a'; g.fill(); g.fillStyle = full ? '#7a0c1c' : '#d8ccd4'; g.font = `800 ${full ? 42 : 34}px "Bricolage Grotesque",Arial,sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(full ? a.bags : '0:' + String(Math.min(59, wait)).padStart(2, '0'), 120, 35); t.x.needsUpdate = true; }
function showRobots(dt) {
  for (const e of G.r || []) if (e.d < 110) { draw('dog', e.p.x, e.p.y, e.p.z, e.yaw, e.ph * 1.25, Math.min(1, e.run * 1.25), e.guard ? 1 : 0, e.act, e.fall || 0, e.flash * .6, e.seed, 1, e.off > 0 ? [.3, .03, .01] : e.led); blob(e.p.x, e.p.y, e.p.z, 1.45, .6); }
  for (const e of G.f || []) if (e.d < 130) { const y = e.p.y + (e.mine ? 0 : e.hy); if (Math.hypot(e.p.x - camera.position.x, y - camera.position.y, e.p.z - camera.position.z) < 1.9) continue; draw('drone', e.p.x, y, e.p.z, e.yaw, 0, 0, 0, clamp(wrapA(e.yaw - (e.oy ?? e.yaw)) * -4, -.4, .4), 0, 0, e.seed, 1.25, e.led, e.tilt); e.oy = lerp(e.oy ?? e.yaw, e.yaw, .12); if (e.bag) draw('bag', e.p.x, y - .52, e.p.z, e.yaw, 0, 0, 0, 0, 0, 0, 0, 1.5, WHITE); const f = floorAt(e.p.x, e.p.z, e.p.y + .1); if (y - f < 9) blob(e.p.x, f, e.p.z, 1.3, .4 * (1 - (y - f) / 10)); }
  const play = G.mode === 'play'; for (const a of AMB) { const c = camera.position, d = Math.hypot(a.p.x - c.x, a.p.y - c.y, a.p.z - c.z); if (!play || d > 62) { dropTag(a); continue; } if ((a.look = (a.look ?? 0) - dt) <= 0) { a.look = .3; a.see = d < 9 || sees(c.x, c.z, a.p.x, a.p.z); } if (!a.see) { if (a.tag) a.tag.s.visible = false; continue; } a.tag ||= tagFor(); ambTag(a.tag, a); const s = clamp(d * .075, .8, 3.6) * (innerWidth < innerHeight ? 1.2 : 1); a.tag.s.visible = true; a.tag.s.visible = !FM && !inChurch(G.me?.p || camera.position); /* aTagIn */ a.tag.s.position.set(a.p.x, a.p.y + 3 + s * .26, a.p.z); a.tag.s.scale.set(s * 1.2, s * .5, 1); }
}
let useK = ''; function hudRobots() {
  const t = use || pickUse(), b = $('bUse'), k = t ? t.k : ''; if (k !== useK) { useK = k; b.classList.toggle('hide', !t); b.classList.toggle('blood', k === 'blood'); $('useTxt').textContent = k === 'blood' ? 'Take' : 'Hack'; $('useIcon').setAttribute('d', k === 'blood' ? 'M12 8H28V28Q28 32 24 32H16Q12 32 12 28ZM20 14V26M14 20H26M20 32V38M20 3V8' : 'M9 9H31V31H9ZM16 16H24V24H16ZM15 3V9M25 3V9M15 31V37M25 31V37M3 15H9M3 25H9M31 15H37M31 25H37'); } const q = use ? Math.round(use.q * 50) * 2 : 0; if (q !== hudRobots.q) b.style.setProperty('--q', (hudRobots.q = q) + '%');
  const n = crew(G.r), f = G.f.filter(e => e.mine), s = n + '|' + f.length + '|' + f.some(e => e.st !== 'wait') + '|' + G.r.some(e => e.off > 0); if (s !== hudRobots.k) { hudRobots.k = s; $('crew').innerHTML = (n ? `<b><svg viewBox="0 0 24 20"><path d="M3 9H16L18 4L20 6L23 8V10H20L18 13V19H16V14H7V19H5V13L2 6Z"/></svg>${n}</b>` + (G.story && G.r.some(e => e.named) ? `<i>${dogName(ST.dog)}</i>` : '') : '') + (f.length ? `<b><svg viewBox="0 0 24 20"><path d="M1 5H10V7H1ZM14 5H23V7H14ZM5 7H7V9H17V7H19V11H15L16 16H14L13 12H11L10 16H8L9 11H5Z"/></svg>${f.length}</b><i>${f.some(e => e.st !== 'wait') ? 'fetching blood' : 'waiting for blood'}</i>` : ''); }
}
/* the propellers: one endless sound for each of the two nearest drones */
const HUM = []; let humT = -1; function hum(dt, off) {
  if (!AC || !SND.rotor || !off && AC.currentTime - humT < .08 && AC.currentTime >= humT) return; humT = AC.currentTime; if (!HUM.length) for (let i = 0; i < 2; i++) { const s = AC.createBufferSource(), g = AC.createGain(), f = AC.createBiquadFilter(), p = AC.createStereoPanner ? AC.createStereoPanner() : null; s.buffer = SND.rotor[0]; s.loop = true; s.loopStart = .06; s.loopEnd = Math.min(s.buffer.duration - .03, 2.06); f.type = 'lowpass'; g.gain.value = 0; s.connect(f); f.connect(g); if (p) { g.connect(p); p.connect(MG); } else g.connect(MG); s.start(0, i * .7); HUM.push({ s, g, f, p }); }
  const l = off ? [] : G.f.filter(e => e.d < 42).sort((a, b) => a.d - b.d), c = camera.position, t = AC.currentTime; HUM.forEach((h, i) => { const e = l[i]; if (!e) { h.g.gain.setTargetAtTime(0, t, .15); return; } const y = e.p.y + (e.mine ? 0 : e.hy), dx = e.p.x - c.x, dz = e.p.z - c.z, d = Math.hypot(dx, dz, y - c.y), w = G.cam.yaw; h.g.gain.setTargetAtTime((e.st === 'wait' && e.mine ? .3 : .5) / (1 + (d / 7) ** 2) * clamp((42 - d) / 10, 0, 1), t, .1); h.f.frequency.setTargetAtTime(clamp(9000 - d * 190, 900, 9000), t, .1); h.s.playbackRate.setTargetAtTime(.92 + e.seed * .1 + Math.abs(e.v || 0) * .012 + clamp(e.vy || 0, -2, 8) * .02, t, .12); h.p?.pan.setTargetAtTime(clamp((dz * Math.sin(w) - dx * Math.cos(w)) / Math.max(d, 4), -1, 1) * .7, t, .1); });
}
