/* ---------- things on the street ---------- */
const place = (x, y, z, yaw = 0, sx = 1, sy = sx, sz = sx) => { const c = Math.cos(yaw), s = Math.sin(yaw); return [c * sx, 0, -s * sx, 0, sy, 0, s * sz, 0, c * sz, x, y, z]; }, HERE = [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0];
const PAINT = ['#7d1f1c', '#2f4f63', '#8a8578', '#46523e', '#9a7434', '#23262c', '#c9c5bb', '#b0aca4', '#5d6b74', '#1f3a52', '#6e1a2c'];
const LAMPS = { city: [.548, .632, 1.87], sedan: [.6, .742, 1.94], pickup: [.69, .898, 2.63], hearse: [.507, .712, 2.66], ambu: [.69, .865, 3.66], bus: [.68, .955, 6.18] }; // lamps: to the side, up, to the front
const CARS = { hatchback: { L: 4, W: 1.95, H: 1.5, l: .62 }, pickup: { L: 5.66, W: 2.2, H: 1.3, l: .82 }, ambulance: { L: 7.54, W: 2.5, H: 2.8, l: .95 }, bus: { L: 12.49, W: 2.6, H: 3.6, l: .8 } }, CARPARK = { hatchback: [], pickup: [], ambulance: [], bus: [] };
function car(B, x, z, yaw, o = {}) {
  const k = o.kind || carKind(), D = CARS[k], big = k === 'ambulance' || k === 'bus', burnt = R() < (big ? .14 : .2), y = groundAt(x, z), fx = Math.sin(yaw), fz = Math.cos(yaw), c = hex(big ? pick(['#d8d4ca', '#c9c5bb', '#b9b6ae']) : pick(PAINT), rnd(.8, 1.1));
  const own = [x, y, z, yaw, c[0], c[1], c[2], (burnt ? 10 : 0) + rnd(.05, .95)]; CARPARK[k].push(own);
  if (!burnt && R() < .11) for (const s of [-1, 1]) { const [la, lb, lc] = LAMPS[carModel(k, x, z)], lx = x + fx * lc + fz * s * la, lz = z + fz * lc - fx * s * la; CARLIT.add(own); glow(lx + fx * .05, y + lb, lz + fz * .05, 1.5, '#ffe2a0', .9); light(x + fx * (D.L / 2 + 5), z + fz * (D.L / 2 + 5), 8, '#ffe0a0', .55); }
  const n = Math.max(3, Math.round(D.L / 1.5)); for (let i = 0; i < n; i++) { const d = ((i + .5) / n - .5) * (D.L - .5); round(x + fx * d, z + fz * d, D.W / 2 + .08, D.H); }
}
const carKind = () => { const k = R(); return k < .6 ? 'hatchback' : k < .9 ? 'pickup' : 'ambulance'; };
//CARS
function lamp(B, x, z, ax, az, on) {
  const y = groundAt(x, z), e = v3(x + ax * 1.7, y + 5.95, z + az * 1.7), m = place(x, y, z, Math.atan2(ax, az)); B.done(); B.part('lamp', m);
  if (on) { const col = R() < .75 ? '#ffb45e' : '#8fe6dc'; B.part('lampglass', m, { col: hex(col), e: 1 }); light(e.x, e.z, 14, col, 1); glow(e.x, e.y - .15, e.z, 3.1, col, 1); B.cones.push([e, col]); } else B.part('lampglass', m, { col: [.16, .17, .19] });
  round(x, z, .16, 5);
}
function barrel(B, x, z) { const y = groundAt(x, z), m = place(x, y, z, rnd(0, 3)); B.done(); B.part('barrel', m, { col: hex(['#8a5a40', '#4a5f6a', '#6a6a3c'][hash(x, z) * 3 | 0]) }); B.part('coals', m, { col: hex('#ff8a2a'), e: 1 }); FIRES.push({ x, y: y + .85, z, s: 1 }); LIGHTS.push({ x, z, r: 11, fire: 1 }); glow(x, y + 1.5, z, 4.6, '#ff7a2a', .8); round(x, z, .36, 1); }
function bigFire(B, x, z) { const y = groundAt(x, z); B.done(); for (let i = 0; i < 6; i++) B.at(x + rnd(-.8, .8), y + .2, z + rnd(-.8, .8), rnd(0, 6), rnd(-.3, .3), rnd(-.3, .3)).part('log', HERE); B.done(); B.part('embers', place(x, y, z, 1), { col: hex('#ff7a2a'), e: .8 }); FIRES.push({ x, y, z, s: 1.9 }); LIGHTS.push({ x, z, r: 17, fire: 1.2 }); glow(x, y + 1.6, z, 8, '#ff7426', .8); round(x, z, .9, 1); }
/* A dead tree: the branches are laid out once; the far copy has few sides, the near one is round, with bark and twigs. */
function deadTree(B, x, z, h = rnd(5, 8)) {
  const y = groundAt(x, z), col = hex('#8a7a70', rnd(.7, 1)), L = []; B.done();
  const grow = (a, d, len, r, k, up) => { const b = a.clone().addScaledVector(d, len), me = L.push({ a, b, d, r, k, up }) - 1; if (!k) return; const n = k > 2 ? 3 : 2; for (let i = 0; i < n; i++) grow(b, d.clone().add(v3(rnd(-.85, .85), rnd(-.1, .5), rnd(-.85, .85))).normalize(), len * rnd(.58, .82), r * .62, k - 1, me); };
  grow(v3(x, y, z), v3(rnd(-.12, .12), 1, rnd(-.12, .12)).normalize(), h * .34, h * .04, 4, -1); round(x, z, h * .05, h);
  const seed = hash(x, z), own = near => { // one mesh out of all branches
    const M = { P: [], N: [], U: [], A: [], I: [] }, T = 1.2; let q = seed; const die = () => (q = (q * 16807.13 + .3171) % 1);
    const limb = (pts, dirs, rs, sides, v0) => { const b0 = M.P.length / 3; let u = Math.abs(dirs[0].y) > .9 ? v3(1, 0, 0) : v3(0, 1, 0), v = v0; const reps = Math.max(1, Math.round(rs[0] * TAU / T * 2)) / 2; pts.forEach((p, i) => { const d = dirs[i], w = u.clone().cross(d).normalize(); u = d.clone().cross(w).normalize(); if (i) v += p.distanceTo(pts[i - 1]) / T; for (let s = 0; s <= sides; s++) { const a = s / sides * TAU, n = w.clone().multiplyScalar(Math.cos(a)).addScaledVector(u, Math.sin(a)); M.P.push(p.x + n.x * rs[i], p.y + n.y * rs[i], p.z + n.z * rs[i]); M.N.push(n.x * 127, n.y * 127, n.z * 127); M.U.push(clamp(s / sides * reps * 8191, 0, 65535), clamp(v * 8191, 0, 65535)); M.A.push(p.y - y < .5 ? 150 + (p.y - y) * 200 : 250, 0); } if (i) for (let s = 0; s < sides; s++) { const a = b0 + (i - 1) * (sides + 1) + s, c = a + sides + 1; M.I.push(a, a + 1, c + 1, a, c + 1, c); } }); };
    for (const e of L) { const { a, b, d, r, k, up } = e, thin = r * (k ? .66 : .35), last = up < 0 ? d : L[up].d; if (!near) { limb([a, b], [d, d], [r, thin], k > 2 ? 5 : 3, 0); continue; } const len = a.distanceTo(b), d0 = last.clone().add(d).normalize(), side = v3(die() - .5, die() - .5, die() - .5).multiplyScalar(len * .16), m1 = a.clone().lerp(b, .36).add(side), m2 = a.clone().lerp(b, .72).addScaledVector(side, .5), d1 = m2.clone().sub(a).normalize(), d2 = b.clone().sub(m1).normalize(), pts = up < 0 ? [a.clone().addScaledVector(d, -.1), a.clone().addScaledVector(d, r * 1.6), m1, m2, b] : [a, m1, m2, b], dirs = up < 0 ? [d, d, d1, d2, d] : [d0, d1, d2, d], rs = up < 0 ? [r * 1.75, r * 1.08, r * .9, r * .78, thin] : [r * 1.04, r * .9, r * .78, thin]; if (k < 2) { pts.splice(-2, 1); dirs.splice(-2, 1); rs.splice(-2, 1); } limb(pts, dirs, rs, [3, 4, 5, 7, 9][k], die());
      if (k < 3) for (let i = 0; i < (k ? 1 : 3); i++) { const t = k ? .3 + die() * .5 : .35 + i * .3, o = a.clone().lerp(b, t), q1 = d.clone().add(v3(die() - .5, die() - .3, die() - .5).multiplyScalar(1.9)).normalize(), l = len * (.3 + die() * .4), e1 = o.clone().addScaledVector(q1, l * .5), e2 = e1.clone().addScaledVector(q1.clone().add(v3(die() - .5, die() - .2, die() - .5)).normalize(), l * .5); limb([o, e1, e2], [q1, q1, q1], [r * .34, r * .24, r * .05], 3, die()); } }
    return { nv: M.P.length / 3, ni: M.I.length, P: M.P, N: M.N, U: M.U, A: M.A, I: M.I }; };
  B.parts.push({ G: { l: LAYER('bark'), w: 0, h: 1, far: own(false), get near() { return own(true); } }, m: HERE, at: [x, z], o: { col } });
}
function bench(B, x, z, yaw) { B.done(); B.part('bench', place(x, groundAt(x, z), z, yaw)); round(x, z, .62, .5); }
function dumpster(B, x, z, yaw) { const y = groundAt(x, z); B.done(); B.part('dumpster', place(x, y, z, yaw), { col: hex(pick(['#4c8a6a', '#5a75a0', '#8a6a48'])) }); for (let i = 0; i < 3; i++) { const p = x + rnd(-1.7, 1.7), q = z + rnd(-1.7, 1.7); B.part(i ? 'bag' : 'bag2', place(p, groundAt(x, z), q, rnd(0, 6), .9 + hash(p, q) * .35), { col: hex(pick(['#1c1c22', '#24232a', '#2c3a34'])) }); } round(x, z, .95, 1.35); }
function barrier(B, x, z, yaw) { B.done(); B.part('barrier', place(x, groundAt(x, z), z, yaw)); const c = Math.cos(yaw), s = -Math.sin(yaw); for (const d of [-.85, 0, .85]) round(x + c * d, z + s * d, .38, .9); }
function rubble(B, x, z, r) { const y = groundAt(x, z); for (let i = 0; i < r * 7; i++) { const a = rnd(0, TAU), d = Math.pow(R(), .7) * r, s = rnd(.2, .85) * (1.3 - d / r * .7); B.at(x + Math.cos(a) * d, y + s * .25, z + Math.sin(a) * d, rnd(0, 6), rnd(-.5, .5), rnd(-.5, .5)).part({ stone: 'chunk0', dirt: 'chunk1', w0wall: 'chunk2' }[pick(['stone', 'dirt', 'w0wall'])], [s * 1.4, 0, 0, 0, s, 0, 0, 0, s, 0, 0, 0]); } B.done(); B.part('debris', place(x, y, z, hash(x, z) * 6, r * .55, 1, r * .55)); if (r > 1.2) round(x, z, r * .55, .9); }
function fenceLine(B, C, x0, z0, x1, z1, name, h) { const l = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(l / h)), y = KERB, yaw = Math.atan2(-(z1 - z0), x1 - x0), w = l / n; for (let i = 0; i < n; i++) { const a = i / n, b = (i + 1) / n; B.part(name, place(lerp(x0, x1, a), y, lerp(z0, z1, a), yaw, w / h, 1, 1)); C.quad(v3(lerp(x0, x1, a), y, lerp(z0, z1, a)), v3(lerp(x0, x1, b), y, lerp(z0, z1, b)), v3(lerp(x0, x1, b), y + h, lerp(z0, z1, b)), v3(lerp(x0, x1, a), y + h, lerp(z0, z1, a)), name); } B.part(name + 'end', place(x1, y, z1, yaw)); slab(x0 - .12, z0 - .12, x1 + .12, z1 + .12, h); }
function grave(B, x, z, yaw) { const y = KERB, k = R(), c = { col: hex('#ded6e2', rnd(.6, 1)) }, i = hash(x, z) * 3 | 0; B.at(x, y, z, yaw + rnd(-.15, .15), rnd(-.16, .1), rnd(-.12, .12)); B.part((k < .6 ? ['stoneA', 'stoneB', 'stoneC'] : k < .85 ? ['crossA', 'crossB', 'crossA'] : ['obelisk', 'angel', 'urn'])[i], HERE, c); B.done(); B.part('mound', place(x + Math.sin(yaw), y, z + Math.cos(yaw), yaw)); round(x, z, .36, 1); }

/* ---------- a block of houses ---------- */
const LITP = .085, DIR = [[0, 1], [1, 0], [0, -1], [-1, 0]]; // +z, +x, -z, -x
const LOOKS = { // what stands on a wall: part, state of the glass (0 dark, 1 lit, 2 broken), curtains
  lit: (st, k) => [st, 1 + 4 * (k < .28 ? 0 : k < .5 ? 1 : k < .78 ? 2 : k < .9 ? 3 : 4)], dark: (st, k) => [st, 4 * (k < .5 ? 0 : k < .7 ? 1 : k < .9 ? 2 : 4)], dark2: (st, k) => [st, 4 * (k < .3 ? 1 : k < .6 ? 3 : k < .8 ? 4 : 2)], broken: (st, k) => [st, 2 + 4 * (k < .65 ? 0 : k < .85 ? 2 : 3)], board: (st, k) => [st, 0] };
function facade(B, m, name, st, y0, H, o) { // one bay: m = place of the lower left corner, H = its height; o: col, s0, s1, ml, mr (corners), r (own dice)
  const lift = (dy, k) => { const q = m.slice(); q[10] += dy; q[4] = k; return q; }, r = o.r, up = y0 > 1, kind = /^w\d(.*)$/.exec(name)?.[1], b = { ...o, rnd: r * 255 | 0 };
  if (kind && kind !== 'wall') { const [, state] = LOOKS[kind](st, r); B.part('win' + st, lift(0, H / 3.2), { ...b, state }); if (kind === 'board') B.part('boards' + (r * 3 | 0), lift(OPENY[st], 1), { col: o.col, s0: 1 }); return; }
  if (kind || name === 'door') { // plain wall; at the ground with a plinth. Every second one is turned round, so that the same stains do not repeat
    if (r * 16 % 1 < .5) b.state = 4;
    if (up) B.part('wall' + st, lift(0, H / 3.2), b); else { B.part(st === 0 || st === 3 || st === 5 ? 'plinthD' : 'plinthG', lift(0, 1), b); B.part('wall' + st, lift(.62, (H - .62) / 3.2), b); }
    if (name === 'door') { const n = o.yard ? 'door2' : st === 5 || st === 4 ? 'door1' : 'door0', w = PARTS[n]?.w || 1.9, q = lift(0, 1); q[9] += m[0] * (1.5 - w / 2); q[11] += m[2] * (1.5 - w / 2); B.part(n, q, { rnd: b.rnd, col: o.yard ? hex(['#ffffff', '#c8b0a0', '#b0b8d0'][r * 3 | 0]) : [1, 1, 1], s0: o.s0 }); } return; }
  if (/^glass/.test(name)) return B.part('tower', lift(0, H / 3.2), { ...b, state: name === 'glasslit' ? 1 + 4 * (r < .5 ? 0 : 4) : name === 'glassbroken' ? 2 : 4 * (r < .7 ? 0 : 4) });
  const shut = name.startsWith('shutter'); B.part(shut ? 'shutter' : name, lift(0, H / 3.66), { ...b, state: shut ? 0 : o.e ? 1 : r < .34 ? 2 : 0, col: shut ? hex({ shutter: '#d8dce8', shutterB: '#b8d4c4', shutterC: '#e0c8a8' }[name]) : o.col });
  if (name === 'shutterB' && B.C) { const y = m[10] + .5, z = .13, P = (a, h) => v3(m[9] + m[0] * a + m[6] * z, y + h, m[11] + m[2] * a + m[8] * z); B.C.quad(P(.35, 0), P(2.65, 0), P(2.65, 2.3), P(.35, 2.3), 'graf' + (r * 3 | 0), { s0: .8 }); }
}
const OPENY = [.84, .84, .84, .88, 1.16, 1.1];
// ivy: patches that overlap. P(t, y, z) = place on the wall (t: 0 to 1 = one bay), between y0 and y1; it hangs down from y1 or climbs up from y0
function ivy(C, P, y0, y1, down, dice, lo, hi) {
  const L = y1 - y0, n = Math.max(2, Math.round(L / 1.35)); let x = .5; const put = (t, y, w, h, i, name, r) => { t = clamp(t, lo + w / 6 - .12, hi - w / 6 + .12); const a = t - w / 6, b = t + w / 6, z = .08 + (i % 4) * .035; C.quad(P(a, y - h / 2, z), P(b, y - h / 2, z), P(b, y + h / 2, z), P(a, y + h / 2, z), name, { r, s0: .92 }); };
  for (let i = 0; i < n; i++) { const t = (i + .5) / n, y = down ? y1 - L * t : y0 + L * t, k = 1 - t * .45, w = (2.5 + dice(i) * .7) * k, m = dice(i + 40) < .5; x += (dice(i + 20) - .5) * .5; x = clamp(x, .1, .9); const r = dice(i + 60) < .5 ? (m ? [1, 0, 0, 1] : [0, 0, 1, 1]) : m ? [1, 1, 0, 0] : [0, 1, 1, 0]; put(x, y, w, w, i, 'ivyb', r); if (i < n * .55) put(x + (dice(i + 80) < .5 ? -.42 : .42), y + (dice(i + 90) - .5), w * .85, w * .85, i + 2, 'ivyb', r); }
  if (down) put(.5, y1 - .85, 2.9, 2, 1, 'ivy', dice(7) < .5 ? [0, 0, 1, 1] : [1, 0, 0, 1]);
}
function houses(B, C, I, J, kind) {
  const X = base(I) + LOT, Z = base(J) + LOT, H = new Float32Array(NC * NC), ID = new Int16Array(NC * NC).fill(-1), BL = [], mid = 1 - Math.hypot(I - 4, J - 4) / 6;
  const put = (x, z, w, d, o = {}) => { const id = BL.length, floors = o.floors ?? Math.round(rnd(2.6, 4.6) + mid * rnd(0, 4.4)), ruin = o.ruin ?? (kind === 'ruins' ? R() < .8 : R() < .13), st = o.st ?? Math.floor(R() * 6); BL.push({ id, x, z, w, d, floors, st, ruin, tint: hex('#ffffff', rnd(.78, 1.12)).map(v => v * rnd(.94, 1.06)), shop: pick(['shop', 'shopB', 'shopC', 'shopD', 'shutter', 'shutterB', 'shutterC', 'shoplit', 'shoplit']), lit: R() < .35 ? .02 : LITP * rnd(.6, 2.2) });
    for (let a = 0; a < w; a++) for (let b = 0; b < d; b++) { let f = floors; if (ruin) f = Math.max(R() < .1 ? 0 : 1, Math.round(floors * (.35 + .65 * Math.abs(Math.sin((a + x) * .7 + id) * Math.cos((b + z) * .6 + id * 2))) + rnd(-.6, .6))); const k = (z + b) * NC + x + a; H[k] = f ? 3.8 + (f - 1) * 3.2 : 0; ID[k] = id; } return BL[id]; };
  if (kind === 'tower') { put(3, 3, 9, 9, { floors: 3, st: 1, ruin: false }); const t = put(4, 4, 7, 7, { floors: 15 + Math.floor(R() * 5), st: 9, ruin: false }); t.tower = 1; for (const [a, b] of [[4, 4], [10, 4], [4, 10], [10, 10]]) { H[b * NC + a] -= 3.2 * Math.floor(rnd(2, 7)); } }
  else {
    let gaps = 0; const D = 5;
    const row = (from, to, set) => { let p = from; while (p < to) { let w = Math.min(to - p, 4 + Math.floor(R() * 3)); if (to - p - w < 3) w = to - p; set(p, w); p += w; if (p < to && (R() < .5 || !gaps)) { p += R() < .4 ? 2 : 1; gaps++; } } };
    row(0, NC, (p, w) => put(p, 0, w, D)); row(0, NC, (p, w) => put(p, NC - D, w, D));
    for (const x of [0, NC - D]) { const k = R(); if (k < .4) put(x, 5, D, 5); else if (k < .75) put(x, 5, D, 3); else put(x, 6, D, 4); }
  }
  for (let b = 0; b < NC; b++) for (let a = 0; a < NC; a++) HG[(J * NC + b) * NB * NC + I * NC + a] = H[b * NC + a];
  const get = (a, b) => a < 0 || b < 0 || a >= NC || b >= NC ? 0 : H[b * NC + a], idAt = (a, b) => a < 0 || b < 0 || a >= NC || b >= NC ? -2 : ID[b * NC + a], flats = new Map(), lay = (x0, z0, y, cell, o) => { const k = [z0, y, cell, o.col, o.s0].join(), f = flats.get(k), n = { x0, z0, x1: x0 + BAY, z1: z0 + BAY, y, cell, o }; if (f && Math.abs(f.x1 - x0) < .01 && f.x1 - f.x0 < 20) f.x1 = n.x1; else { flats.set(k, n); flats.set(k + flats.size, n); } };
  for (let b = 0; b < NC; b++) for (let a = 0; a < NC; a++) {
    const h = get(a, b), x0 = X + a * BAY, z0 = Z + b * BAY, x1 = x0 + BAY, z1 = z0 + BAY;
    if (!h) { const wall = DIR.some(([p, q]) => get(a + p, b + q) > 0); lay(x0, z0, KERB, kind === 'tower' ? 'walk0' : ID[b * NC + a] >= 0 ? 'dirt' : (a + b) % 5 ? 'cobble' : 'dirt', { s0: wall ? .72 : .9 }); continue; }
    const g = BL[ID[b * NC + a]], tw = g.tower; lay(x0, z0, h, 'roof', { col: g.tint, s0: .9 });
    DIR.forEach(([p, q], dir) => {
      const hn = get(a + p, b + q); if (hn >= h - .1) return;
      const same = idAt(a + p, b + q) === g.id, street = a + p < 0 || b + q < 0 || a + p >= NC || b + q >= NC, open = !hn;
      const A = [[x0, z1, x1, z1], [x1, z1, x1, z0], [x1, z0, x0, z0], [x0, z0, x0, z1]][dir], P = (t, y, o = 0) => v3(lerp(A[0], A[2], t) + p * o, y, lerp(A[1], A[3], t) + q * o);
      const F = Math.round((h - 3.8) / 3.2) + 1, M = (y, t = 0, o = 0) => { const v = P(t, y, o); return [q, 0, -p, 0, 1, 0, p, 0, q, v.x, y, v.z]; }, [pl, ql] = DIR[(dir + 3) % 4], [pr, qr] = DIR[(dir + 1) % 4], hl = get(a + pl, b + ql), hr = get(a + pr, b + qr), own = (n = 0) => hash(A[0] + dir * 7.3 + n * 3.7, A[1] + n, g.id);
      let n0 = ''; const pipe = !same && !tw && !g.ruin && idAt(a + pl, b + ql) !== g.id && hash(g.id, dir, I * 16 + J) < .5, pcol = hex(['#5f6a64', '#3c3d42', '#6f8f80'][hash(g.id, 3, J) * 3 | 0]);
      for (let f = 0; f < F; f++) {
        const y0 = f ? 3.8 + (f - 1) * 3.2 : KERB, y1 = 3.8 + f * 3.2; if (y1 <= hn + .1) continue;
        let n, e = 0;
        if (tw) n = f < 3 ? 'glass' : R() < .09 ? 'glasslit' : R() < .16 ? 'glassbroken' : 'glass';
        else if (same) n = 'w' + g.st + 'wall';
        else if (!f) n = kind === 'tower' ? (R() < .3 ? 'door' : 'glass') : street ? ((a + b) % 5 === 1 ? 'door' : (g.shop.startsWith('shutter') ? pick(['shutter', 'shutter', 'shutterC', 'shutterC', 'shutterB']) : g.shop === 'shoplit' || R() < .4 ? g.shop : pick(['shop', 'shopB', 'shopC', 'shopD', 'door']))) : R() < .25 ? 'door' : 'w' + g.st + 'wall';
        else { const k = R(); n = 'w' + g.st + (k < g.lit ? 'lit' : k < .24 ? 'broken' : k < .36 ? 'board' : k < (street ? .42 : .6) ? 'wall' : k < .72 ? 'dark2' : 'dark'); }
        if (n.endsWith('lit')) e = .9;
        if (n === 'shoplit') { if (R() < .55) n = ['shop', 'shopB', 'shopC', 'shopD'][g.id % 4], e = 0; else light((A[0] + A[2]) / 2 + p * 2, (A[1] + A[3]) / 2 + q * 2, 7, '#ffb060', .5); }
        const dark = same ? .62 : 1; facade(B, M(y0), n, tw ? 0 : g.st, y0, y1 - y0, { col: tw || /^(shop|door)/.test(n) ? g.tint.map(v => .35 + v * .65) : g.tint, e, s0: (f ? (f === 1 ? .9 : 1) : .74) * dark, s1: (f ? 1 : .95) * dark, ml: hl < y1 - .1 ? 1 : 0, mr: hr < y1 - .1 ? 1 : 0, r: own(f), yard: !street }); if (!f) n0 = n;
        if (pipe && (f || n.endsWith('wall'))) { const m = M(y0); m[4] = (y1 - y0) / 3.2; m[9] += m[0] * .15; m[11] += m[2] * .15; B.part('pipe', m, { col: pcol, s0: dark }); }
        if (!f && !street && !same && n.endsWith('wall')) { const k = own(11), m = M(y0), at = (x, y) => { m[9] += m[0] * x; m[11] += m[2] * x; m[10] += y; }; if (k < .12) { at(1.3 + own(12) * .8, 1.15); B.part('ebox', m, { rnd: 0 }); } else if (k < .24) { at(1 + own(12), 2.1); B.part('vent', m); } else if (k < .36) { const w = 1.15, y = y0 + 1.75, u = own(12) * .25 + .4; C.quad(P(u - w / 3, y - w, .05), P(u + w / 3, y - w, .05), P(u + w / 3, y + w, .05), P(u - w / 3, y + w, .05), 'graf' + (own(13) * 3 | 0), { s0: .8 }); } else if (k < .42) B.quad(P(.3, y0 + .9, .05), P(.66, y0 + .9, .05), P(.66, y0 + 1.98, .05), P(.3, y0 + 1.98, .05), 'posters', { r: QUAD(own(13) * 4 | 0) }); }
      }
      if (same || tw) return;
      { const o = { col: g.tint, ml: hl < h - .1 ? 1 : 0, mr: hr < h - .1 ? 1 : 0, rnd: own(9) * 255 | 0 }; if (!g.ruin) B.part('edge' + g.st, M(h - .36), o); else B.part('crumble' + (own(9) * 4 | 0), M(h - .02), { col: g.tint }); }
      const bot = Math.max(hn, 3.8);
      if (street && open) {
        if (R() < .16) { const c = hex(pick(['#a8383c', '#4a8270', '#c08a38', '#5563a0'])); B.part('awning', M(0), { col: c }); }
        else if (R() < .06 && h > 9) { { const s = P(.5, 0, 1); SIGNS.push([s.x, s.z]); } const n = pick(['nHotel', 'nBar', 'nBlood', 'nCinema', 'nOpen']), col = { nHotel: '#ff5a6e', nBar: '#4fe6d8', nBlood: '#ff3b4c', nCinema: '#ffc23d', nOpen: '#b98cff' }[n], y = 4.6, s = 1.9, c = P(.5, 0, .2), d = P(.5, 0, 1.9), i = ['nHotel', 'nBar', 'nBlood', 'nCinema', 'nOpen'].indexOf(n), j = own(5) < .5 ? { 0: 1, 1: 2, 4: 3 }[i] : undefined, sign = [j || i > 3 ? 'neon1' : 'neon0', { e: 1, r: QUAD(j ?? i % 4) }]; // some signs exist in two versions
          B.part('signbox', M(y, .5)); for (const w of [-.13, .13]) { const o = v3(q * w, 0, p * w), L = w * (q || -p) > 0 ? [d, c] : [c, d]; const a0 = L[0].clone().add(o), a1 = L[1].clone().add(o); let l = a0, r = a1; const nrm = a1.clone().sub(a0).cross(v3(0, 1, 0)); if (nrm.dot(o) < 0) { l = a1; r = a0; } B.quad(v3(l.x, y, l.z), v3(r.x, y, r.z), v3(r.x, y + s, r.z), v3(l.x, y + s, l.z), ...sign); }
          const m = P(.5, 0, 1.4); light(P(.5, 0, 2.6).x, P(.5, 0, 2.6).z, 10, col, .85); glow(m.x, y + .95, m.z, 4.4, col, .55); }
        else if (R() < .07 && n0 !== 'door' && n0 !== 'shutterB') { const shop = n0.startsWith('shop'), w = shop ? .17 : .23, z = shop ? .125 : .03, t = shop ? .5 : .4 + own(4) * .2, y = 1.05; B.quad(P(t - w, y, z), P(t + w, y, z), P(t + w, y + w * 6, z), P(t - w, y + w * 6, z), 'posters', { r: QUAD(own(3) * 4 | 0) }); }
      }
      const lo = hl < h - .1 ? 0 : -.35, hi = hr < h - .1 ? 1 : 1.35; if (h - bot > 5 && R() < .1) { const t = rnd(5, Math.min(h - bot, 13)); ivy(C, P, h - t, h + .3, true, own, lo, hi); }
      else if (open && R() < .1) { const y2 = rnd(3, 7), y3 = rnd(3, 7); ivy(C, P, KERB - .3, Math.max(y2, y3), false, own, lo, hi); }
      else if (h > 9 && R() < .07) { for (let y = 3.8, i = 0; y < h - 1; y += 3.2, i++) B.part(y + 4 < h ? 'escape' : 'escapeTop', i & 1 ? (m => { const v = P(1, y); return [-m[0], 0, -m[2], 0, 1, 0, m[6], 0, m[8], v.x, y, v.z]; })(M(y)) : M(y)); }
      else if (h > 6 && R() < .12) { const t = rnd(.3, .7), y = rnd(4.5, h - 1.5), c = P(t, 0, 0); B.part('acbox', [q, 0, -p, 0, 1, 0, p, 0, q, c.x - q * .43, y - .3, c.z + p * .43], { col: hex('#d8d8dc') }); }
    });
    if (!g.ruin && !tw && R() < .05) { const x = x0 + 1.5, z = z0 + 1.5; ONROOF.push({ x, z }); if (R() < .4) B.part('tank', place(x, h, z, hash(x, z) * 6)); else if (R() < .5) B.part('stairbox', place(x, h, z, (hash(x, z) * 4 | 0) * Math.PI / 2), { col: g.tint }); else B.part('cooler', place(x, h, z, (hash(x, z) * 4 | 0) * Math.PI / 2)); }
    else if (!g.ruin && !tw && a === g.x + 1 && hash(x0, z0, 5) < .4 && [0, 1, 2, 3].every(k => get(a + DIR[k][0], b + DIR[k][1]) >= h - .1)) { const m = place(x0 + 1.5, h, z0 + 1.5, (hash(x0, z0) * 2 | 0) * Math.PI / 2); if (hash(x0, z0, 6) < .7) B.part('chimney', m, { col: g.tint }); else { const on = hash(x0, z0, 7) < .5; B.part('skylight', m, { col: hex(on ? '#ffbe78' : '#1a2028'), e: on ? .42 : 0 }); } }
  }
  for (const f of new Set(flats.values())) B.flat(f.x0, f.z0, f.x1, f.z1, f.y, f.cell, f.o);
  // the yard and the alleys
  for (let k = 0; k < 9; k++) { const a = Math.floor(rnd(0, NC)), b = Math.floor(rnd(0, NC)); if (get(a, b)) continue; const x = X + (a + rnd(.35, .65)) * BAY, z = Z + (b + rnd(.35, .65)) * BAY, narrow = get(a - 1, b) && get(a + 1, b) || get(a, b - 1) && get(a, b + 1), k2 = R(); if (narrow) { if (k2 < .3) B.part(hash(x, z) < .5 ? 'crate' : 'boxes', place(x, KERB, z, hash(x, z) * 6)); } else if (k2 < .3) dumpster(B, x, z, pick([0, 1.57])); else if (k2 < .5) barrel(B, x, z); else if (k2 < .7) deadTree(B, x, z); else rubble(B, x, z, rnd(.8, 1.7)); C.flat(x - 1.6, z - 1.6, x + 1.6, z + 1.6, KERB + .02, 'litter'); }
}
const QUAD = i => [(i & 1) / 2, i & 2 ? 0 : .5, (i & 1) / 2 + .5, i & 2 ? .5 : 1]; // a quarter of a picture
