// the sequoia forest: two bases with a flag each, hollow fallen trunks to fly through [x, z, direction], and the mother tree in the middle
const TEAMS = [{ name: 'Orange', col: '#ff8a2a', x: -265, z: 0 }, { name: 'Blue', col: '#36a2ff', x: 265, z: 0 }], LOG_L = 46;
const LOGS = CTF ? [[-120, -95, 1.25], [125, 100, 1.4], [100, -190, .7], [-90, 200, 2.2]] : [];
const logDist = (x, z, more = 14) => { let d = 1e9; for (const [lx, lz, a] of LOGS) { const dx = x - lx, dz = z - lz, s = Math.sin(a), c = Math.cos(a), t = Math.max(0, Math.abs(dx * s + dz * c) - LOG_L / 2 - more); d = Math.min(d, Math.hypot(t, dx * c - dz * s)); } return d; }; // also keeps the way in and out free
// Few trees, each as thick as a tower. Their roots run out as high ridges and stop where the roots of the next tree
// come near, so winding valleys stay free between them. A root: points [x, z, half width, height] every 4 m.
const TREES = [], ROOTS = [], ROOT_CELL = 20, rootMap = new Map(), ROOT_PASS = 4; // lower than ROOT_PASS: bikes hop over
const trunkR = h => 9.6 * (1 - .5 * h / 240) + 4.4 * Math.exp(-h / 6) + 2 * Math.exp(-h / 22); // how thick a trunk is at height h (m)
if (CTF) {
  const rg = mulberry(2025), r = (a, b) => a + (b - a) * rg(), keep = (x, z, base, mum, log) => TEAMS.every(b => Math.hypot(x - b.x, z - b.z) > base) && Math.hypot(x, z) > mum && logDist(x, z) > log;
  for (let k = 0; k < 9000; k++) { const a = r(0, 6.2832), d = Math.sqrt(rg()) * (WORLD_R + 130), x = Math.cos(a) * d, z = Math.sin(a) * d; if (keep(x, z, 72, 96, 44) && TREES.every(t => Math.hypot(t.x - x, t.z - z) > 150)) TREES.push({ x, z, s: r(1.65, 2.1), roots: [] }); }
  const seen = new Map(), G = 16, tips = [], put = (x, z, t, o) => { const k = Math.floor(x / G) + ',' + Math.floor(z / G); let a = seen.get(k); if (!a) seen.set(k, a = []); a.push([x, z, t, o]); };
  const grow = (t, x, z, dir, len, fork) => { const o = { t, pts: [[x, z]], dir, len, fork, bend: r(-.05, .05), fam: fork ? null : {} }; tips.push(o); t.roots.push(o); return o; };
  TREES.forEach(t => { const n = 5, a0 = r(0, 6); for (let k = 0; k < n; k++) { const a = a0 + (k + r(-.2, .2)) / n * 6.2832, d = 8 * t.s; grow(t, t.x + Math.cos(a) * d, t.z + Math.sin(a) * d, a, r(75, 130), true); } });
  // first the great roots, one after the other, deep into the land of the next tree; then all the others fill the gaps
  for (const o of tips) if (rg() < .42) { o.great = true; o.len = r(110, 165); } const order = tips.filter(o => o.great).sort((a, b) => a.t.x * .37 % 1 - b.t.x * .37 % 1);
  for (const o of order) for (let k = 0; k < 44 && !o.done; k++) growOn(o);
  for (let step = 0; step < 34; step++) for (let i = 0, n = tips.length; i < n; i++) growOn(tips[i]);
  function growOn(o) {
    if (o.done) return; const [px, pz] = o.pts[o.pts.length - 1]; if (rg() < .3) o.bend = r(-.17, .17); o.dir += o.bend;
    const x = px + Math.cos(o.dir) * 4, z = pz + Math.sin(o.dir) * 4, L = o.pts.length * 4; let stop = L > o.len || !keep(x, z, 33, 48, 13);
    if (!stop) for (const t of TREES) if (t !== o.t && Math.hypot(t.x - x, t.z - z) < 15 * t.s + 40) stop = true;
    const cx = Math.floor(x / G), cz = Math.floor(z / G); if (!stop) for (let a = cx - 2; a <= cx + 2; a++) for (let b = cz - 2; b <= cz + 2; b++) for (const [qx, qz, qt, qo] of seen.get(a + ',' + b) || []) {
      const d = Math.hypot(qx - x, qz - z); if (qt !== o.t ? d < 45 : qo !== o && qo !== o.from && o.from !== qo && qo.from !== o && L > 40 && d < 34) stop = true; }
    if (stop) { const was = o.turned || 0; if (was < 5 && L < o.len && keep(x, z, 33, 48, 13)) { o.turned = was + 1; o.dir += (was % 2 ? -1 : 1) * (.35 + was * .3); return; } o.done = true; return; } o.turned = 0;
    o.pts.push([x, z]); put(x, z, o.t, o);
    if (o.fork && L > 30 && rg() < .09) { o.fork = false; const s = rg() < .5 ? 1 : -1, c = grow(o.t, x, z, o.dir + s * r(.55, .85), r(40, 80), rg() < .4); c.from = o; c.at = o.pts.length - 1; o.dir -= s * .2; }
  }
  for (const t of TREES) { const bad = new Set(); for (const o of t.roots) if (o.from && (bad.has(o.from) || o.from.pts.length - 1 - o.at < 4 || o.pts.length < 5)) bad.add(o); t.roots = t.roots.filter(o => !bad.has(o)); } // no branch from the very end of a root, no stumps
  for (const t of TREES) for (const o of t.roots) for (let n = 0; n < 9; n++) { // no sharp kinks; a branch keeps starting in its root
    const P = o.pts; if (o.from) { P[0] = o.from.pts[o.at].slice(0, 2); } for (let i = 1, q = P[0]; i < P.length - 1; i++) { const c = P[i], d = P[i + 1]; P[i] = [(q[0] + 2 * c[0] + d[0]) / 4, (q[1] + 2 * c[1] + d[1]) / 4]; q = c; }
  }
  for (const t of TREES) for (const o of t.roots) { // thick and high at the trunk, thin and low at the tip
    const n = o.pts.length; o.pts.forEach((p, i) => { const f = i / Math.max(1, n - 1), h0 = o.from ? o.from.pts[o.at][3] * .92 : 12 * t.s, r0 = o.from ? o.from.pts[o.at][2] * .85 : 5 * t.s; p[3] = (h0 - 1.3) * Math.pow(1 - f, o.from ? .7 : .85) + 1.3; p[2] = (r0 - 1.1) * Math.pow(1 - f, .8) + 1.1; });
    if (n > 1) ROOTS.push(o); for (let i = 1; i < n; i++) { const A = o.pts[i - 1], B = o.pts[i], m = Math.max(A[2], B[2]) + 23, seg = [A, B];
      for (let a = Math.floor((Math.min(A[0], B[0]) - m) / ROOT_CELL); a <= Math.floor((Math.max(A[0], B[0]) + m) / ROOT_CELL); a++) for (let b = Math.floor((Math.min(A[1], B[1]) - m) / ROOT_CELL); b <= Math.floor((Math.max(A[1], B[1]) + m) / ROOT_CELL); b++) { const k = a * 4096 + b; let L = rootMap.get(k); if (!L) rootMap.set(k, L = []); L.push(seg); } }
  }
}
// calls fn(distance to the middle line, half width, height, nearest x, nearest z) for every piece of root around here
function rootsAt(x, z, fn) {
  const L = rootMap.get(Math.floor(x / ROOT_CELL) * 4096 + Math.floor(z / ROOT_CELL)); if (L) for (const [A, B] of L) {
    const dx = B[0] - A[0], dz = B[1] - A[1], t = clamp(((x - A[0]) * dx + (z - A[1]) * dz) / (dx * dx + dz * dz), 0, 1), qx = A[0] + dx * t, qz = A[1] + dz * t; fn(Math.hypot(x - qx, z - qz), lerp(A[2], B[2], t), lerp(A[3], B[3], t), qx, qz);
  }
}
const skirtOf = h => Math.min(6, h * .42); // the ground climbs up to the roots, so a valley is round like a gutter
function valleyH(x, z) { let up = 0; rootsAt(x, z, (d, r, h) => { const k = clamp(1 - (d - r * .8) / 20, 0, 1); if (k > 0) up = Math.max(up, skirtOf(h) * k * k * (3 - 2 * k)); }); return up; }
function rootTop(x, z) { let up = 0; rootsAt(x, z, (d, r, h) => { if (d < r) up = Math.max(up, h * Math.pow(1 - Math.pow(d / r, 2.4), .7)); }); return up; }
const woodFree = (x, z) => TEAMS.every(b => Math.hypot(x - b.x, z - b.z) > 32) && Math.hypot(x, z) > 44 && logDist(x, z, 10) > 10;
const MUM_LEGS = []; // the roots of the mother tree as balls [x, y, z, r], for the camera
