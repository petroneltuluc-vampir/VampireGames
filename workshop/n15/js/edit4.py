import re
p='canyon.src.js'; t=open(p).read()
old="  return { X, Z, TX, TZ, K, loc, point, height, floor, wide, wallAt, roof, solid, sheets, crystals, look, along, inBasin, vault, caveH, towers:"
assert t.count(old)==1
new='''  // ---------------- for whoever drives here
  const ground = (x, z) => { loc(x, z); return LOC.far ? 45 : floor(LOC.s, LOC.w); };
  const PUSH = { nx: 0, nz: 0, k: 0 };
  function wall(x, z, y, r) { // rock in the way of something that is 2 r wide, at the height y: which way it leads out, and how far
    const { s, w, far } = loc(x, z); if (far) return null; const i = Math.round(s) % LOOP, tx = TX[i], tz = TZ[i];
    for (const c of LIPS) if (s < c && s > c - 9 && y < floor(s, w) - .6) { PUSH.nx = tx; PUSH.nz = tz; PUSH.k = c - s + r; return PUSH; } // from below against a cliff
    const e = w < 0 ? 0 : 1, sg = e ? 1 : -1, k = Math.abs(w) - wallAt(s, e, y) + r; if (k <= 0) return null;
    const d = clamp((wallAt(s + 2.5, e, y) - wallAt(s - 2.5, e, y)) / 5 / Math.max(.4, 1 - K[i] * w), -1.2, 1.2), l = Math.hypot(1, d);
    PUSH.nx = (d * tx + sg * tz) / l; PUSH.nz = (d * tz - sg * tx) / l; PUSH.k = k / l; return PUSH;
  }
  function keep(p, m) { // the camera stays m metres away from the walls and from the roof
    const { s, w, far } = loc(p.x, p.z); if (far) return; const k = Math.abs(w) - Math.max(2, wallAt(s, w < 0 ? 0 : 1, p.y) - m); if (k > 0) { const i = Math.round(s) % LOOP, sg = w < 0 ? -1 : 1; p.x += sg * TZ[i] * k; p.z -= sg * TX[i] * k; }
  }
  const nearLip = (s, a, b) => LIPS.some(c => { const d = ((s - c + LOOP * 1.5) % LOOP) - LOOP / 2; return d > a && d < b; }); // from a to b metres after a cliff
  // loose stones: thick at the foot of the walls, a few beside the road. [x, z, size, 0..1 for the tint, s, w]
  function stones() {
    const R = rng(90210), L = [];
    for (let s = 0; s < LOOP; s += .3) { const e = R() < .5 ? 0 : 1, W = wide(s, e), pile = round(s, 13, 81 + e), t = R(); if (R() > .25 + 1.1 * pile * pile) continue; const w = W + .6 - (W - 5.6) * t ** 2.1, z = .1 + .5 * R() ** 3 + (t < .3 ? .5 * R() ** 3 : 0); if (nearLip(s, -3, 1)) continue; const p = point(s, e ? w : -w); L.push([p[0], p[1], z, R(), s, e ? w : -w]); }
    return L;
  }
  // boulders to drive around, singly and in pairs. [x, z, radius, turn, s, w]
  function boulders() {
    const R = rng(5150), L = [];
    for (let s = 96; s < LOOP - 30; s += 13 + R() * 17) {
      const e = R() < .5 ? 0 : 1, W = wide(s, e), wideHere = W > 17, r = wideHere ? 1.3 + R() * 1.9 : .8 + R() * .75, w = wideHere ? lerp(5, W - 4, R()) : lerp(5.4, W - 2.2, R()); if (GATES.some(g => Math.abs(s - g) < 17) || nearLip(s, -34, 8) || s > CAVE[0] - 12 && s < CAVE[1] + 6 || s > 1190 && s < 1340 && w < 8 || ARCHES.some(a => Math.abs(a.s - s) < 9)) continue;
      const p = point(s, e ? w : -w); if (TOWERS.some(([q, v, tr]) => Math.abs(q - s) < tr + r + 4 && Math.abs(v - (e ? w : -w)) < tr + r + 4)) continue; L.push([p[0], p[1], r, R() * 6.28, s, e ? w : -w]);
      if (R() < .4) { const a = s + r + 1.2, v = (e ? 1 : -1) * Math.min(W - 1.4, w + r * .8), k = r * (.4 + R() * .25), o = point(a, v); L.push([o[0], o[1], k, R() * 6.28, a, v]); }
    }
    return L;
  }
  // dry bushes. [x, z, size, s, w]
  function shrubs() { const R = rng(3303), L = []; for (let s = 4; s < LOOP; s += 1.7 + R() * 5) { const e = R() < .5 ? 0 : 1, W = wide(s, e); if (round(s, 23, 91 + e) < .42 || nearLip(s, -4, 2) || s > CAVE[0] && s < CAVE[1]) continue; const w = W - .3 - (W - 8.4) * R() ** 1.8, v = e ? w : -w, p = point(s, v); L.push([p[0], p[1], .7 + R() * .9, s, v]); } return L; }
  const high = LIPS.map((c, k) => { const d = [27, 15, 29][k], t = d / 38; return [c + d, height(c - .5) + .165 * 38 * t - 6.25 * t * t + 1.6]; }); // where something to collect hangs in the air: s, height
  return { ground, wall, keep, stones, boulders, shrubs, high, gates: GATES, nearLip, X, Z, TX, TZ, K, loc, point, height, floor, wide, wallAt, roof, solid, sheets, crystals, look, along, inBasin, vault, caveH, towers:'''
t=t.replace(old,new)
old="const TOWERS = [["
assert t.count(old)==1
t=t.replace(old,"const GATES = [130, 262, 480, 582, 690, 836, 990, 1160, 1352, 1452, 1552, 1650, 1840, 1935]; // not where somebody lands after a jump\n"+old)
open(p,'w').write(t)
