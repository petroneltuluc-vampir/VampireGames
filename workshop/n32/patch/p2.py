# racing/canyon.js: capture the flag on the course of the race. The old labyrinth goes away
import re
F = '/home/user/vampiregames/racing/canyon.js'; t = open(F, encoding='utf-8').read()
def one(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:100]); t = t.replace(a, b)

# ---- the old labyrinth: everything from its headline on
i = t.index("// ================================================================ capture the flag\n"); t = t[:i]

# ---- the tables
one("export const LOOP = 2970, LIPS = [345, 1447, 1775, 2703];", "export const LOOP = 2970; const CLIFFS = [345, 1447, 1775, 2703];")
one("const HEIGHT = [[0, 0, 0],", "const RACE_HEIGHT = [[0, 0, 0],")
one("const ARCHES = [{ s: 66,", "const RACE_ARCHES = [{ s: 66,")
one("const GATES = [152, 233,", "const RACE_GATES = [152, 233,")
one("\nexport function makeRace() {\n", """
// ================================================================ capture the flag on the same course
/* Two bases on opposite sides of the loop. Half way between them, on both ways around, stands a shield of light from rock to rock with one opening: these two openings are the only ways to the other side.
   Everybody drives both ways here, so there is a slope where the race has a cliff. PASS: where the shields stand; half: half the width of the opening; lean: how far a shield runs along the road for every metre to the side,
   on both sides of the opening, so that it leads whoever misses the opening back to it. BASES: where the flags stand */
const slopes = (P, list) => { P = P.slice(); for (const [a, b, ...q] of list) { const i = P.findIndex(p => p[0] >= a), j = P.findLastIndex(p => p[0] <= b); P.splice(i, j - i + 1, ...q); } return P; }; // [from, to, the new points in between]
const FLAG_HEIGHT = slopes(RACE_HEIGHT, [
  [300, 456, [300, 9.3, .05], [326, 10.7, .05], [340, 10.9, -.03], [352, 9.2, -.2], [378, 3.2, -.23], [394, .2, -.13], [406, -.7, -.03], [436, -1.1, -.02], [456, -2.2, -.065]],
  [1416, 1510, [1416, 8, .09], [1447, 10.2, .05], [1478, 11.2, .02], [1510, 11.4, -.03]],
  [1714, 1866, [1714, 6.6, -.02], [1740, 8.4, .1], [1760, 10.6, .08], [1772, 10.9, -.04], [1784, 9.2, -.2], [1810, 3.2, -.23], [1826, .2, -.13], [1838, -.6, -.03], [1866, -.7, 0]],
  [2610, 2800, [2610, 10.2, .03], [2640, 11, .02], [2672, 11.9, .04], [2696, 12.6, 0], [2708, 11.7, -.17], [2742, 4, -.23], [2758, 1.5, -.1], [2776, .8, -.02], [2800, .4, -.02]]]);
const PASS = [{ s: 1132, half: 5.5, lean: 1 }, { s: 2621, half: 5.5, lean: 1 }], BASES = [421, 1851], TOP = 19; // TOP: how high the shields are

export function makeRace(flag = false) {
  // the same course for both; only these differ
  const LIPS = flag ? [] : CLIFFS, HEIGHT = flag ? FLAG_HEIGHT : RACE_HEIGHT, ARCHES = flag ? [...RACE_ARCHES, { s: 2621, d: 13, h: 17, th: 6.5, e: 15 }] : RACE_ARCHES, GATES = flag ? [] : RACE_GATES, HUMPS = [[1566, 138, 2.75, 1.35], ...(flag ? [] : [[2562, 90, 2, 1.1]])];
  const clearOf = (s, m) => flag && (PASS.some(p => Math.abs(p.s - s) < 26 + m) || BASES.some(b => Math.abs(b - s) < 31 + m)); // here nothing stands in the way
""")
one("for (const [a, l, n, up] of [[1566, 138, 2.75, 1.35], [2562, 90, 2, 1.1]]) for", "for (const [a, l, n, up] of HUMPS) for")

# ---- the floor net: no crack in the flag world
one("} else if (s > 1444 && s < 1480) F.push([s, 0], [Math.min(s + .75, LOOP), 0]);", "} else if (!flag && s > 1444 && s < 1480) F.push([s, 0], [Math.min(s + .75, LOOP), 0]);")

# ---- crystals: the same places in both worlds
one("thick = round(s, 44, 61 + e); if (LIPS.some(c => s > c - 6 && s < c + 3) || !dark && thick < .52) continue;", "thick = round(s, 44, 61 + e); if (CLIFFS.some(c => s > c - 6 && s < c + 3) || !dark && thick < .52) continue;")
one("    for (let k = 0; k < 9; k++) { const w = lerp(-11, 11, (k + R() * .6) / 8.6);", "    if (!flag) for (let k = 0; k < 9; k++) { const w = lerp(-11, 11, (k + R() * .6) / 8.6);")
one("} // at the bottom of the crack\n    return L;\n", "} // at the bottom of the crack\n    return flag ? L.filter(q => q.y > height(q.s) + 6 || !PASS.some(p => Math.abs(p.s - q.s) < 11)) : L;\n")

# ---- the shields
one("  // ---------------- for whoever drives here\n", """  // ---------------- the shields across the canyon. How far (s, w) is from them (less than 0: inside), and in SHN: which way leads out. Seen from above, each half is a wedge that ends in a round post beside the opening
  const SHN = { s: 0, w: 0 }, POST = .7;
  function shieldGap(s, w) {
    if (flag) for (const P of PASS) {
      const a = s - P.s; if (Math.abs(a) > 40) continue; const m = Math.max(.35, 1 - K[s | 0] * w), x = a * m, sx = x < 0 ? -1 : 1, sg = w < 0 ? -1 : 1, q = Math.abs(w) - P.half - POST, c = 1 / Math.hypot(1, P.lean), n = P.lean * c;
      if (Math.abs(x) * n + q * c < 0) { const l = Math.hypot(x, q) || 1; SHN.s = x / l; SHN.w = q / l * sg; return l - POST; } // the post
      SHN.s = sx * c; SHN.w = -sg * n; return Math.abs(x) * c - q * n - POST;
    } return 99;
  }
  const shield = (x, z, y) => { if (!flag) return false; const { s, w, far } = loc(x, z); return !far && shieldGap(s, w) < 0 && y < floor(s, w) + TOP; }; // no shot gets through
  // the nets of the shields: for every side of every half a surface from the post to the rock. P: places, U: [metres from the post, height, how far it still is to the rock, height of the top]
  function shieldNets() {
    const L = []; PASS.forEach((p, k) => { for (const e of [-1, 1]) for (const f of [-1, 1]) {
      const c = 1 / Math.hypot(1, p.lean), n = 22, m = 9, W = wide(p.s + f * 8 * p.lean, e > 0 ? 1 : 0) + 3, P = [], U = [], I = [], len = (W - p.half - POST) / c;
      for (let i = 0; i < n; i++) { const a = len * i / (n - 1), q = p.half + POST + a * c, x = POST / c + a * p.lean * c - (i ? 0 : 0), w = e * q, s = p.s + f * x / Math.max(.35, 1 - K[Math.round(p.s)] * w), [X, Z] = point(s, w), g = floor(s, w); for (let j = 0; j < m; j++) { const h = -.4 + (TOP + .4) * j / (m - 1); P.push(X, g + h, Z); U.push(a, h, len - a, TOP); if (i && j) { const v = i * m + j; I.push(v, v - 1, v - m, v - 1, v - m - 1, v - m); } } }
      L.push({ pass: k, side: f, half: e, P, U, I });
    } }); return L;
  }
  // ---------------- for whoever drives here
""")
one("k = Math.abs(w) - wallAt(s, e, y) + r, g = r - finGap(s, w); let l0 = 0;", "k = Math.abs(w) - wallAt(s, e, y) + r, g = r - finGap(s, w), h = r - shieldGap(s, w); let l0 = 0;")
one("    if (g > 0 && g >= k) { const a = FIN.s, b = FIN.w;", "    if (h > 0 && h >= k) { const a = SHN.s, b = SHN.w; PUSH.nx = a * tx - b * tz; PUSH.nz = a * tz + b * tx; PUSH.k = h; PUSH.shield = true; return PUSH; } PUSH.shield = false;\n    if (g > 0 && g >= k) { const a = FIN.s, b = FIN.w;")
one("const PUSH = { nx: 0, nz: 0, k: 0 };", "const PUSH = { nx: 0, nz: 0, k: 0, shield: false };")

# ---- cliffs: where nothing stands in front of them, there is also nothing in the flag world
one("const nearLip = (s, a, b) => LIPS.some(c =>", "const nearLip = (s, a, b) => CLIFFS.some(c =>")
# ---- boulders, bushes: the same places; none in the openings and at the bases
one("s > 2556 && s < 2658 && w < 8 || W < 11 ||", "s > 2556 && s < 2658 && w < 8 || W < 11 ||")
i = t.index("  function boulders() {"); j = t.index("  // dry bushes."); B = t[i:j]
B = B.replace("if (GATES.some(g =>", "if (RACE_GATES.some(g =>").replace("|| ARCHES.some(a =>", "|| RACE_ARCHES.some(a =>"); assert B.count("    return L;\n") == 1
B = B.replace("    return L;\n", "    return L.filter(q => !clearOf(q[4], q[2]));\n"); t = t[:i] + B + t[j:]

# ---- things in the air, and what the game asks for
one("  const high = LIPS.map((c, k) => {", "  const high = flag ? [340, 1772, 1440, 2694].map(s => [s, height(s) + 4.4]) : LIPS.map((c, k) => {")
one("return far ? -9 : Math.min(finGap(s, w), wallAt(s, w < 0 ? 0 : 1, floor(s, w) + 2) - Math.abs(w)); };", "return far ? -9 : Math.min(finGap(s, w), shieldGap(s, w), wallAt(s, w < 0 ? 0 : 1, floor(s, w) + 2) - Math.abs(w)); };")
one("  return { free, cuts, forks: FORKS,", "  return { ring: flag, bases: flag ? BASES : [], passes: flag ? PASS.map(p => ({ ...p, x: X[p.s], z: Z[p.s] })) : [], shieldGap, shield, shieldNets, shieldTop: TOP, free, cuts, forks: FORKS,")
t = t.rstrip() + "\n"
open(F, 'w', encoding='utf-8').write(t); print(len(t), 'characters')
