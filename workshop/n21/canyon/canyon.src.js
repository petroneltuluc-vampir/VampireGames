// The canyon of "Canyon Run": where its course runs, how high its floor is, where the walls stand and what shape they have.
// No graphics library in here: the workshop works out the light with the same file. All lengths in metres.
const TAU = Math.PI * 2, clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, smooth = t => (t = clamp(t, 0, 1), t * t * (3 - 2 * t));
const hash = (i, j) => { let h = Math.imul(i, 374761393) + Math.imul(j, 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
const noise = (x, y) => { const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b); return lerp(lerp(hash(i, j), hash(i + 1, j), u), lerp(hash(i, j + 1), hash(i + 1, j + 1), u), v); };
const rng = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const SUN = (v => { const l = Math.hypot(...v); return v.map(a => a / l); })([-.36, 1, -.42]);

// How far the rock stands out, for a piece of wall 64 m long and 48 m high that repeats: -6.0 to 3.9 m. It belongs to the picture wall.webp.
const RW = 128, RH = 96, REL = Uint8Array.from(atob('@RELIEF@'), c => c.charCodeAt(0));
export function relief(u, v) {
  const x = u * 2 - .5, y = v * 2 - .5, i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, i0 = (i % RW + RW) % RW, i1 = (i0 + 1) % RW, j0 = (j % RH + RH) % RH * RW, j1 = ((j + 1) % RH + RH) % RH * RW;
  return lerp(lerp(REL[j0 + i0], REL[j0 + i1], a), lerp(REL[j1 + i0], REL[j1 + i1], a), b) / 255 * 9.9 - 6;
}

// A sheet is a net of n columns and m rows. P: places, T: where it lies on the repeating picture (metres), C: tint, kind: 'rock' or 'road'.
// at: which piece of the canyon each column belongs to; box: [x, y, width, height] on the light picture, lx, ly: 0..1 within it.
export const ATLAS = [4096, 512], PIECE = 48;
function sheet(n, m, kind, f, o = {}) {
  const S = { n, m, kind, P: new Float32Array(n * m * 3), T: new Float32Array(n * m * 2), C: new Uint8Array(n * m * 3), L: new Float32Array(n * m * 2), at: new Float32Array(n), ...o };
  for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const k = i * m + j, q = f(i, j); S.P.set(q.p, k * 3); S.T.set(q.t, k * 2); const c = q.c || [1, 1, 1]; for (let e = 0; e < 3; e++) S.C[k * 3 + e] = clamp(Math.round(c[e] * 170), 0, 255); S.L[k * 2] = q.l ? q.l[0] : i / (n - 1); S.L[k * 2 + 1] = q.l ? q.l[1] : j / (m - 1); if (!j) S.at[i] = q.at ?? o.where ?? 0; }
  return S;
}
// the colour of the layers changes with the height, the same all through the canyon: this ties the walls together
function tint(y, u, foot, seed = 0) {
  const w = y + 2.6 * (noise(u / 38 + seed * 9, seed) - .5) * 2, b = noise(w / 7.5, 41), c = noise(w / 2.6 + 9, 57), k = lerp(1, 1.24, b) * lerp(.95, 1.05, c), red = smooth((noise(w / 11 + 5, 83) - .5) * 4), d = lerp(.7, 1, smooth(foot / 3.4)) * lerp(.95, 1.05, noise(u / 13, y / 9 + seed * 5));
  return [k * d * lerp(.97, 1.03, red), k * d * lerp(1.01, .92, red), k * d * lerp(1.12, .86, red)];
}

// a rock tower that stands free, some with a broad cap. back: where the picture of the rock meets itself
function tower(cx, cz, r, h, y0, q, back) {
  const n = 19, m = 15, cap = q % 3 !== 1, round = TAU * r * .9;
  return sheet(n, m, 'rock', (i, j) => { const f = i / (n - 1), a = back + f * TAU, u = q * 13 + f * round, t = j / (m - 1), seam = smooth(Math.min(f, 1 - f) * 7), T = Math.min(1, t / .9), y = y0 + (h + 1.4) * T + (t > .9 ? (t - .9) * 6 : 0);
    let k = 1.16 - .34 * T + .2 * (1 - T) ** 5 - .2 * Math.exp(-(((T - .62) / .12) ** 2)) * (cap ? 1 : .3) + (cap ? .3 * smooth((T - .7) / .08) : 0) + .22 * (noise(Math.cos(a) * 1.3 + q * 5, Math.sin(a) * 1.3 + T * 3) - .5); k *= t > .9 ? Math.sqrt(Math.max(0, 1 - ((t - .9) / .1) ** 2)) * .98 : 1; const R = Math.max(0, r * k + relief(u, y + q * 7) * .17 * seam * (t > .9 ? 0 : 1)); return { p: [cx + Math.cos(a) * R, y, cz + Math.sin(a) * R], t: [u, y + q * 7], c: tint(y, u, y - y0 - 1.4) }; }, { name: 'tower' });
}

// ================================================================ the race
export const LOOP = 2970, LIPS = [345, 1447, 1775, 2703];
const BENDS = [[72, 139.03, .95416], [139.03, 225.71, -.66245], [225.71, 300, 1.03622], [459, 522, -.71225], [522, 585, -.80923], [596, 676, .50606], [636, 716, .50606], [676, 756, .50606], [716, 796, .50606], [826, 922.07, 1.07411], [922.07, 1013.28, -1.2595], [1013.28, 1078.22, .73615], [1078.22, 1168.44, -1.05127], [1168.44, 1251.07, .91327], [1251.07, 1310.56, .77889], [1310.56, 1402, .69705], [1556, 1714, -.66203], [1894, 1990, .88102], [1994, 2086.06, .96551], [2086.06, 2158.83, -.79211], [2158.83, 2243.94, 1.12441], [2243.94, 2318, 1.03155], [2342, 2422, -.45722], [2382, 2462, -.45722], [2422, 2502, -.45722], [2462, 2542, -.45722], [2560, 2654, .91924], [2826, 2950, .92509]]; // from, to, how far around
// height of the floor: where, how high, how steep. The same place twice: a cliff
const HEIGHT = [[0, 0, 0], [58, 0, 0], [112, -3.2, -.02], [165, -2, .06], [235, 4.2, .1], [300, 9.4, .06], [322, 10.8, .1], [345, 14, .165], [345, 2.6, -.04], [378, 1, -.05], [430, -1.6, -.04], [456, -2.776, -.0471], [500, -4.6, -.02], [545, -3.2, .08], [600, 2.2, .09], [650, 4.8, .02], [705, 3.6, -.06], [765, -.6, -.06], [826, -2.776, -.0471], [856, -4, -.03], [910, -3.6, .06], [980, 2, .06], [1018, 3, -.02], [1074, -2.4, -.05], [1122, -1.4, .07], [1165, 1.4, 0], [1212, -4.6, -.14], [1255, -8.4, -.03], [1298, -8.2, .05], [1338, -4, .15], [1386, 4.4, .16], [1416, 8, .1], [1447, 12.6, .165], [1447, -5, 0], [1456, -5, .3], [1459, -3.6, .8], [1473, 9.6, .8], [1477, 11.2, .1], [1510, 11.4, -.03], [1556, 8.4, -.05], [1714, 6.6, -.08], [1731, 6.9, .1], [1752, 10.1, .17], [1775, 14.4, .17], [1775, 2.6, -.05], [1812, .8, -.05], [1866, -.6, 0], [1910, 2, .09], [1960, 6.4, .06], [1994, 6.6, -.08], [2040, .4, -.17], [2082, -4, -.03], [2120, -2.6, .09], [2170, 3.4, .13], [2222, 9, .07], [2270, 10.4, .02], [2318, 11.6, .06], [2350, 12.8, .01], [2405, 10, -.08], [2465, 5.6, -.05], [2515, 5.4, .05], [2560, 8.4, .05], [2610, 10.2, .03], [2658, 11.6, .06], [2680, 13.8, .12], [2703, 17.4, .17], [2703, 3.8, -.05], [2738, 2, -.05], [2800, .4, -.02], [2890, .2, 0], [2970, 0, 0]];
const WIDTH = [[0, 25, 24], [40, 21, 21], [64, 12.8, 12.8], [100, 12, 12.6], [139, 12.6, 11.8], [180, 12, 13], [226, 12.6, 12], [262, 13, 12], [300, 13.5, 13], [345, 13.2, 13.2], [352, 15, 15], [378, 27, 26], [420, 29, 27], [452, 24, 26], [484, 11.5, 12], [512, 9.4, 9.6], [540, 9.2, 9.4], [566, 11, 11], [600, 12.3, 12.3], [800, 12.3, 12.3], [860, 15.5, 15], [922, 13.5, 14], [970, 13, 13], [1013, 14.5, 14], [1046, 13, 13], [1078, 14, 14.5], [1125, 13.5, 13.5], [1168, 13, 13], [1210, 12.5, 13], [1250, 12.4, 12.4], [1282, 12.6, 12.4], [1315, 13.5, 13.5], [1355, 14.5, 14], [1402, 14, 14], [1447, 13.6, 13.6], [1474, 16, 16], [1510, 19, 18], [1556, 18, 19], [1610, 21, 20], [1670, 20, 21], [1714, 15, 15], [1740, 13.4, 13.4], [1775, 13.8, 13.8], [1783, 17, 17], [1810, 29, 27], [1842, 31, 29], [1872, 26, 25], [1898, 15, 14.5], [1930, 13, 13], [1965, 13.5, 13.5], [1994, 13.5, 13.5], [2040, 12.6, 12.6], [2086, 12, 12], [2122, 12.6, 12.6], [2158, 12, 12.6], [2200, 13.5, 13], [2244, 14, 14], [2280, 13.5, 14], [2310, 12.8, 12.8], [2350, 12.3, 12.3], [2535, 12.3, 12.3], [2580, 14.5, 14.5], [2620, 15, 14.5], [2658, 13.6, 13.6], [2703, 14, 14], [2712, 17, 17], [2742, 28, 27], [2790, 31, 28], [2840, 27, 31], [2890, 29, 27], [2935, 26, 28], [2970, 25, 24]]; // where, how far the left and the right wall are
const CAVE = [1252, 1316];
// Two forks: an island of rock stands in the bend. The wide way leads around it, the narrow way behind it is shorter. s: where the narrow way leaves, is furthest away, comes back and meets the wide one; g: on which side it runs
const FORKS = [{ s: [560, 655, 737, 832], g: 1 }, { s: [2306, 2401, 2483, 2578], g: -1 }], AWAY = 34.5, SLIM = 6.6, ROAD = 12; // metres: how far away, half the width of the narrow way, and of the wide way on this side
const side = (F, s) => AWAY * smooth((s - F.s[0]) / (F.s[1] - F.s[0])) * smooth((F.s[3] - s) / (F.s[3] - F.s[2]));
for (const F of FORKS) { const there = s => side(F, s) - SLIM > ROAD; F.a = F.s[0]; while (!there(F.a)) F.a += .05; F.b = F.s[3]; while (!there(F.b)) F.b -= .05; } // where the island begins and ends
const ARCHES = [{ s: 66, d: 10, h: 15.5, th: 5.2, e: 13 }, { s: 528, d: 7, h: 15.5, th: 4.6, e: 11 }, { s: 696, d: 12, h: 21, th: 6, e: 15 }, { s: 982, d: 8, h: 14, th: 4, e: 12 }, { s: 1132, d: 13, h: 17, th: 6.5, e: 15 }, { s: 1576, d: 11, h: 18.5, th: 5.5, e: 15 }, { s: 1688, d: 8, h: 16, th: 4.2, e: 13 }, { s: 1950, d: 12, h: 17, th: 6, e: 14 }, { s: 2128, d: 9, h: 14.5, th: 5, e: 14 }, { s: 2442, d: 9, h: 21, th: 5, e: 13 }, { s: 2856, d: 14, h: 23, th: 7.5, e: 17 }]; // where, how deep, height of the opening, thickness in the middle and at the ends
const GATES = [152, 233, 455, 545, 846, 932, 1091, 1178, 1326, 1551, 1716, 1892, 1985, 2096, 2254, 2594, 2673, 2830, 2942]; // not where somebody lands after a jump
const TOWERS = [[372, -19.5, 4.4, 25], [402, 20.5, 5.2, 34], [440, -20, 4, 21], [1520, 14, 2.4, 13], [1632, -16.5, 3.1, 17], [2756, 20.5, 4.8, 28], [2790, -22, 5.6, 36], [2828, 23, 4, 20], [2898, -20.5, 4.6, 27], [2934, 21, 5.2, 33], [14, -19, 3.8, 19], [1806, 21, 4.6, 27], [1836, -22.5, 5.4, 35], [1866, 19, 3.8, 21]]; // where, how far to the side, radius, height

export function makeRace() {
  const X = new Float64Array(LOOP), Z = new Float64Array(LOOP), TX = new Float64Array(LOOP), TZ = new Float64Array(LOOP), K = new Float64Array(LOOP);
  { const head = s => { let h = 0; for (const [a, b, q] of BENDS) { const t = clamp((s - a) / (b - a), 0, 1); h += q * (t - Math.sin(TAU * t) / TAU); } return h; }; let x = 0, z = 0; const n = LOOP;
    for (let i = 0; i < n; i++) { const h = head(i); X[i] = x; Z[i] = z; TX[i] = Math.cos(h); TZ[i] = Math.sin(h); K[i] = head(i + .5) - head(i - .5); for (let k = 0; k < 4; k++) { const g = head(i + (k + .5) / 4); x += Math.cos(g) / 4; z += Math.sin(g) / 4; } }
    for (let i = 0; i < n; i++) { X[i] += -31 - x * i / n; Z[i] += -425 - z * i / n; } } // the loop closes to the last centimetre
  const W1 = s => ((s % LOOP) + LOOP) % LOOP;
  const spline = (P, k, soft) => { const n = LOOP, A = new Float32Array(n), B = new Float32Array(n); for (let q = 1; q < P.length; q++) { const [a, ...p] = P[q - 1], [b, ...r] = P[q]; if (a === b) continue; const L = b - a, f = t => soft ? lerp(p[k], r[k], smooth(t)) : (2 * t ** 3 - 3 * t * t + 1) * p[0] + (t ** 3 - 2 * t * t + t) * L * p[1] + (3 * t * t - 2 * t ** 3) * r[0] + (t ** 3 - t * t) * L * r[1]; for (let i = a; i < b; i++) { A[i] = f((i - a) / L); B[i] = f((i + 1 - a) / L); } } return [A, B]; };
  const [HA, HB] = spline(HEIGHT, 0), WT = [spline(WIDTH, 0, true)[0], spline(WIDTH, 1, true)[0]];
  for (const [a, l, n, up] of [[1566, 138, 2.75, 1.35], [2562, 90, 2, 1.1]]) for (let i = a - 10; i < a + l + 10; i++) { const f = s => { const t = (s - a) / l; return t <= 0 || t >= 1 ? 0 : up * smooth(t * 6) * smooth((1 - t) * 6) * Math.sin(t * TAU * n); }; HA[i] += f(i); HB[i] += f(i + 1); } // three humps, and two
  // the walls follow the floor in one smooth line, also where the floor falls off a cliff
  const HW = new Float32Array(LOOP); { const M = new Float32Array(LOOP), r = 9; for (let i = 0; i < LOOP; i++) { let m = -99; for (let k = -7; k <= 7; k++) m = Math.max(m, HA[(i + k + LOOP) % LOOP]); M[i] = m; } for (let i = 0; i < LOOP; i++) { let a = 0, b = 0; for (let k = -r * 2; k <= r * 2; k++) { const w = Math.exp(-k * k / (r * r)); a += w * M[(i + k + LOOP) % LOOP]; b += w; } HW[i] = Math.max(a / b, HA[i]); } }
  const round = (s, len, k) => { const n = Math.max(3, Math.round(LOOP / len)), x = W1(s) / LOOP * n, i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i % n, k), hash((i + 1) % n, k), u); }; // noise that fits together at the start
  for (const e of [0, 1]) for (let i = 0; i < LOOP; i++) WT[e][i] += (round(i, 27, 3 + e) - .5) * 2.4 * smooth(Math.min(Math.abs(i - CAVE[0]), Math.abs(i - CAVE[1]), 30) / 30);
  for (const F of FORKS) for (let i = F.s[0]; i < F.s[3]; i++) { const A = WT[F.g > 0 ? 1 : 0], b = side(F, i) + SLIM, d = A[i] - b; A[i] = (A[i] + b + Math.sqrt(d * d + 6)) / 2; } // in a fork the wall makes room for the narrow way
  const at = (A, s) => { s = W1(s); const i = s | 0; return lerp(A[i], A[(i + 1) % LOOP], s - i); }, height = s => { s = W1(s); const i = s | 0; return lerp(HA[i], HB[i], s - i); }, wide = (s, e) => at(WT[e], s);
  const point = (s, w) => { s = W1(s); const i = s | 0, j = (i + 1) % LOOP, t = s - i; let tx = lerp(TX[i], TX[j], t), tz = lerp(TZ[i], TZ[j], t); const l = Math.hypot(tx, tz); tx /= l; tz /= l; return [lerp(X[i], X[j], t) - tz * w, lerp(Z[i], Z[j], t) + tx * w]; };
  // where is (x, z)? s: along the course, w: to the side (more than 0: to the right)
  const G = 8, GO = -560, GN = 141, near = new Int16Array(GN * GN).fill(-1); { const D = new Float32Array(GN * GN).fill(1e9), r = 11; for (let i = 0; i < LOOP; i += 3) { const a = Math.round((X[i] - GO) / G), b = Math.round((Z[i] - GO) / G); for (let p = Math.max(0, a - r); p <= Math.min(GN - 1, a + r); p++) for (let q = Math.max(0, b - r); q <= Math.min(GN - 1, b + r); q++) { const d = Math.hypot(GO + p * G - X[i], GO + q * G - Z[i]), k = p * GN + q; if (d < D[k]) { D[k] = d; near[k] = i; } } } }
  const LOC = { s: 0, w: 0, far: false };
  function loc(x, z) {
    let i = near[clamp(Math.round((x - GO) / G), 0, GN - 1) * GN + clamp(Math.round((z - GO) / G), 0, GN - 1)]; LOC.far = i < 0; if (i < 0) i = 0; let a = 0, w = 0;
    for (let k = 0; k < 7; k++) { const dx = x - X[i], dz = z - Z[i]; a = dx * TX[i] + dz * TZ[i]; w = -dx * TZ[i] + dz * TX[i]; const q = clamp(a / Math.max(.35, 1 - K[i] * w), -9, 9), n = Math.abs(q) < .501 ? 0 : Math.round(q); if (!n) break; i = (i + n + LOOP) % LOOP; }
    LOC.s = W1(i + clamp(a / Math.max(.35, 1 - K[i] * w), -.9, .9)); LOC.w = w; return LOC;
  }
  // the floor: a little lower on the inside of the bends, and it rises towards the walls
  const floor = (s, w) => { s = W1(s); const i = s | 0, e = w < 0 ? 0 : 1, q = Math.abs(w), m = q - at(WT[e], s) + 7; return lerp(HA[i], HB[i], s - i) - clamp(K[i] * 3.4, -.085, .085) * w + (m > 0 ? Math.min(m, 9) ** 2 * .034 : 0) + (noise(s / 6, w / 5) - .5) * .5 * smooth((q - 6) / 5); };
  // ---------------- the islands of rock in the forks. How far (s, w) is from them (less than 0: inside), and in FIN: which way leads out, along the course and to the side
  const bow = (F, s) => { const x = Math.min(s - F.a, F.b - s); return x <= 0 ? 0 : 1.2 * Math.exp(-x / 9) * Math.sqrt(Math.min(1, x / 1.5)); }; // both ends are a little rounder
  const edge = (F, s, far) => far ? side(F, s) - SLIM + bow(F, s) : ROAD - bow(F, s), FIN = { s: 0, w: 0 };
  function finGap(s, w) {
    for (const F of FORKS) {
      if (s < F.a - 25 || s > F.b + 25) continue; const v = w * F.g, m = Math.max(.35, 1 - K[s | 0] * w);
      if (s <= F.a || s >= F.b) { const a = (s <= F.a ? s - F.a : s - F.b) * m, b = v - ROAD, l = Math.hypot(a, b) || 1; FIN.s = a / l; FIN.w = b / l * F.g; return l; }
      const p = edge(F, s, 0), q = edge(F, s, 1), far = v > (p + q) / 2, d = clamp((edge(F, s + .5, far) - edge(F, s - .5, far)) / m, -2.4, 2.4), l = Math.hypot(1, d); FIN.s = (far ? -d : d) / l; FIN.w = (far ? 1 : -1) / l * F.g; return (far ? v - q : p - v) / l;
    } return 99;
  }
  const fork = s => FORKS.some(F => s > F.s[0] - 8 && s < F.s[3] + 8);
  // ---------------- the walls. U: how far along the wall each metre of the course is; it closes on a whole number of pictures
  const U = [0, 1].map(e => { const u = new Float64Array(LOOP + 1); for (let i = 0; i < LOOP; i++) { const a = point(i, (e ? 1 : -1) * WT[e][i]), b = point(i + 1, (e ? 1 : -1) * WT[e][(i + 1) % LOOP]); u[i + 1] = u[i] + Math.max(.4, Math.hypot(a[0] - b[0], a[1] - b[1])); } const k = Math.round(u[LOOP] / 64) * 64 / u[LOOP]; for (let i = 0; i <= LOOP; i++) u[i] *= k; return u; });
  const along = (s, e) => { s = W1(s); const i = s | 0; return (e ? 17 : 0) + (e ? -1 : 1) * lerp(U[e][i], U[e][i + 1], s - i); }, lift = e => e ? 21 : 0; // the right wall shows another part of the picture, and mirrored
  const inBasin = s => { s = W1(s); return smooth((s - 356) / 20) * smooth((478 - s) / 24) + smooth((s - 1786) / 20) * smooth((1916 - s) / 24) + smooth((s - 2716) / 26) + smooth((44 - s) / 22) + .5 * smooth((s - 1490) / 30) * smooth((1715 - s) / 30); };
  const room = (s, e) => { const k = at(K, s) * (e ? 1 : -1); return k > .004 ? .74 / k - 3 : 99; }; // on the inside of a bend the wall cannot lean back far
  const look = (s, e) => { // the outline of a wall at this place: ledge, top, how far it leans
    const b = clamp(inBasin(s), 0, 1), H = at(HW, s), W = wide(s, e), n = round(s, 58, 21 + e), m = round(s, 34, 31 + e), t = round(s, 90, 41 + e), top = 47 + 15 * (t - .5) * 2 + 5 * (m - .5) + 7 * (1 - b), led = H + 9 + 8 * n + 3 * b;
    return { H, W, led, top: Math.max(top, H + 33), step: Math.min(1.1 + (b * 9 + 5) * smooth((m - .36) * 2.6), Math.max(.8, room(s, e) - W - 7)), lean: lerp(-.045, .1, b) + (round(s, 47, 51 + e) - .5) * .12 };
  };
  const press = (y, H) => lerp(.3, 1, smooth((y - H - 1.5) / 9));
  const ROWS = [9, 3, 15, 4], NR = 32;
  function column(s, e, du) { // [to the side, height, height on the picture, light row, along the picture]; du: a shift of the picture for every row
    const q = look(s, e), R = [], u0 = along(s, e), y0 = Math.min(height(s), height(s - 3), height(s + 3)) - 2.6, lim = room(s, e);
    const add = (o, y, k = 1, l) => { const u = u0 + (du ? (e ? -1 : 1) * du[R.length] : 0), v = y + (o - q.W) * .7 + lift(e), d = du ? relief(u, v) * press(y, q.H) * k : 0; R.push([Math.min(o - d, Math.max(lim, q.W + 2)), y, v, l, u]); };
    for (let j = 0; j < ROWS[0]; j++) { const t = j / ROWS[0], y = lerp(y0, q.led, t); add(q.W + (y - q.H) * q.lean * .5, y, 1, t * .36); }
    for (let j = 0; j < ROWS[1]; j++) { const t = j / ROWS[1]; add(q.W + (q.led - q.H) * q.lean * .5 + q.step * t, q.led + 1.1 * Math.sin(t * 1.57), .8, .36 + t * .08); }
    for (let j = 0; j <= ROWS[2]; j++) { const t = j / ROWS[2], y = lerp(q.led + 1.2, q.top, t); add(q.W + (q.led - q.H) * q.lean * .5 + q.step + (y - q.led) * q.lean, y, 1, .44 + t * .48); }
    const o = q.W + (q.led - q.H) * q.lean * .5 + q.step + (q.top - q.led) * q.lean; for (let j = 1; j <= ROWS[3]; j++) { const t = j / ROWS[3]; add(o + t * t * 13, q.top + 2.4 * Math.sin(t * 1.9), 1 - t, .92 + t * .08); }
    return R;
  }
  const COLS = []; for (let s = 0; s < LOOP; s += 1.5) COLS.push(s);
  const shifts = e => { // how much longer the way along each row is than along the foot of the wall; only the quick changes count
    const n = COLS.length, sg = e ? 1 : -1, B = COLS.map(s => column(s, e)), P = B.map((c, i) => c.map(r => point(COLS[i], sg * r[0]))), D = new Float32Array(n * NR), E = new Float64Array(n), r = 13;
    for (let j = 0; j < NR; j++) { let a = 0; for (let i = 0; i < n; i++) { E[i] = a; const k = (i + 1) % n, h = Math.hypot(P[k][j][0] - P[i][j][0], P[k][j][1] - P[i][j][1]), u = U[e][k ? COLS[k] | 0 : LOOP] - U[e][COLS[i] | 0] || 1.5; a += Math.min(h, 14) - Math.abs(u); }
      const lin = a / n; for (let i = 0; i < n; i++) E[i] -= lin * i; let m = 0; for (let k = -r; k <= r; k++) m += E[(k + n) % n]; for (let i = 0; i < n; i++) { const c = B[i][j]; D[i * NR + j] = (E[i] - m / (2 * r + 1)) * smooth((c[1] - at(HW, COLS[i]) - 5) / 7); m += E[(i + r + 1) % n] - E[(i - r + n) % n]; } }
    return D;
  };
  // how much room there is up to the wall for something at the height y; W2.e: which side
  const wallAt = (s, e, y) => { const H = at(HW, s), W = wide(s, e); return W - Math.max(0, relief(along(s, e), y + lift(e))) * press(y, H); };
  // ---------------- roofs: natural arches and the cave
  const vault = (s, w, h) => { const W = wide(s, w < 0 ? 0 : 1) + 1.5; return height(s) + h * (.42 + .58 * Math.sqrt(Math.max(0, 1 - (w / W) ** 2))); };
  const caveH = s => 13.4 + 2.6 * noise(s / 9, 5) + 5 * smooth((890 - s) / 14) + 5 * smooth((s - 937) / 14);
  function roof(x, z, y) { // the underside of the rock overhead, or 1e9
    const { s, w } = loc(x, z); if (LOC.far) return 1e9;
    if (s > CAVE[0] - 2 && s < CAVE[1] + 2) return vault(s, w, caveH(s)) - .8;
    for (const a of ARCHES) if (Math.abs(s - a.s) < a.d / 2 + 1) { const r = vault(a.s, w, a.h); return y < r + 1 ? r - .5 : 1e9; }
    return 1e9;
  }
  // is there rock?
  function solid(x, z, y) {
    const { s, w } = loc(x, z); if (LOC.far) return true; if (y < floor(s, w) - .2) return true; if (Math.abs(w) > wallAt(s, w < 0 ? 0 : 1, y) || finGap(s, w) < 0) return true;
    if (s > CAVE[0] && s < CAVE[1]) return y > vault(s, w, caveH(s)); for (const a of ARCHES) if (Math.abs(s - a.s) < a.d / 2) { const r = vault(a.s, w, a.h); return y > r && y < r + a.th; } return false;
  }
  // ---------------- the nets of all surfaces
  function sheets() {
    const L = [], cols = [...COLS, LOOP];
    for (const e of [0, 1]) { const D = shifts(e), C = cols.map((s, i) => column(s, e, D.subarray((i % COLS.length) * NR, (i % COLS.length + 1) * NR))), sg = e ? 1 : -1; L.push(sheet(cols.length, NR, 'rock', (i, j) => { const s = cols[i], [o, y, v, l, a] = C[i][j], [x, z] = point(s, sg * o), u = i === cols.length - 1 ? a + (e ? -1 : 1) * U[e][LOOP] : a; return { p: [x, y, z], t: [u, v], c: tint(y, u, y - height(s)), l: [s / LOOP, l], at: Math.min(s, LOOP - .1) }; }, { name: 'wall' + e, flip: e === 0, box: [0, 2 + e * 132, 4096, 126] })); }
    // the floor; at a cliff its net has two columns at the same place, with nothing in between
    const F = [], M = 17; for (let s = 0; s <= LOOP; s += 1.5) { const c = LIPS.find(c => c > s - 1.5 && c <= s); if (c != null) { F.push([c - 1e-4, 0], [c, 1]); if (s - c > .3) F.push([s, 0]); } else if (s > 1444 && s < 1480) F.push([s, 0], [Math.min(s + .75, LOOP), 0]); else F.push([s, 0]); }
    F.sort((a, b) => a[0] - b[0]); const line = [-1, -.86, -.72, -.58, -.45, -.33, -.22, -.11, 0, .11, .22, .33, .45, .58, .72, .86, 1];
    L.push(sheet(F.length, M, 'road', (i, j) => { const s = F[i][0], e = line[j] < 0 ? 0 : 1, w = line[j] * (wide(s, e) + 1.8), [x, z] = point(s, w), k = lerp(.86, 1.04, noise(s / 19, w / 11 + 7)) * lerp(1, .84, smooth((Math.abs(w) - wide(s, e) + 3.4) / 4)); return { p: [x, floor(s, w), z], t: [s, w], c: [k, k * .985, k * .96], l: [s / LOOP, line[j] / 2 + .5], at: Math.min(s, LOOP - .1) }; }, { name: 'floor', box: [0, 268, 4096, 64], skip: F.map(q => q[1]) }));
    // the small ones share the last rows of the light picture
    let bx = 2, by = 336, bh = 0; const box = (w, h) => { w = Math.ceil(w); h = Math.ceil(h); if (bx + w + 2 > ATLAS[0]) { bx = 2; by += bh + 3; bh = 0; } const b = [bx, by, w, h]; bx += w + 3; bh = Math.max(bh, h); if (by + h > ATLAS[1]) throw new Error('light picture is full'); return b; };
    // the faces of the cliffs
    for (const s of LIPS) { const hi = d => floor(s - 1e-3, d), lo = d => floor(s + 1.2, d) - 1.6, n = 19, m = 9; L.push(sheet(n, m, 'rock', (i, j) => { const w = lerp(-wide(s, 0) - 2, wide(s, 1) + 2, i / (n - 1)), t = j / (m - 1), y = lerp(lo(w), hi(w), t), d = t === 1 ? 0 : (relief(w + s, y) * .28 + .7) * Math.min(1, (1 - t) * 4) + .05, [x, z] = point(s + d, w); return { p: [x, y, z], t: [w + s, y], c: tint(y, w, y - lo(w)) }; }, { name: 'cliff', where: s + 1, box: box(64, 28) })); }
    // arches: round in cross-section, thick where they meet the walls
    for (const a of ARCHES) { const n = 25, m = 21, W0 = wide(a.s, 0) + 7, W1_ = wide(a.s, 1) + 7, seed = a.s * .37; L.push(sheet(n, m, 'rock', (i, j) => {
      const t = i / (n - 1), w = lerp(-W0, W1_, t), q = Math.min(1, Math.abs(w) / (w < 0 ? W0 : W1_)), lo = vault(a.s, w, a.h) + 1.1 * (noise(w / 5 + seed, 3) - .5), th = lerp(a.th, a.e, q ** 2.2) + 1.4 * (noise(w / 6 + seed, 8) - .5), d = a.d * lerp(.42, .72, q ** 2) * (1 + .22 * (noise(w / 7, seed) - .5)), f = (j / (m - 1)) * TAU + Math.PI / 2, cs = Math.cos(f), sn = Math.sin(f), pw = (v, k) => Math.sign(v) * Math.abs(v) ** k;
      const o = -pw(cs, .62) * d, y = lo + th / 2 + pw(sn, .7) * th / 2, v = y * Math.abs(cs) ** .5 + o * .8 * (1 - Math.abs(cs) ** .5) * -Math.sign(sn) + (1 - Math.abs(cs) ** .5) * lo, u = w + seed * 3 + o * .35, k = relief(u, y + 11) * .2, [x, z] = point(a.s + o * (1 + k * .16) + (noise(w / 9, seed + 4) - .5) * 3, w); return { p: [x, y + k * sn * .8, z], t: [u, y + 11 + o * .6 * Math.abs(sn)], c: tint(y, u, 9) }; }, { name: 'arch', where: a.s, flip: true, box: box(96, 56) })); }
    // the islands of rock in the forks: around once, and up to a narrow top
    FORKS.forEach((F, q) => { const O = [], N = 1600, seed = 23 + q * 71, far = F.g > 0 ? 1 : 0; for (let k = 0; k <= N; k++) { const back = k > N / 2, x = back ? 2 - 2 * k / N : 2 * k / N, s = lerp(F.a, F.b, (1 - Math.cos(x * Math.PI)) * .12 + x * .76); O.push([s, F.g * edge(F, s, back ? 1 - far : far), back ? -1 : 1]); }
      const A = [0]; for (let k = 1; k <= N; k++) { const p = point(O[k - 1][0], O[k - 1][1]), r = point(O[k][0], O[k][1]); A.push(A[k - 1] + Math.hypot(p[0] - r[0], p[1] - r[1])); } const len = A[N], n = Math.round(len / 1.6) + 1, m = 25, E = []; for (let i = 0, k = 0; i < n; i++) { const a = len * i / (n - 1); while (k < N && A[k + 1] <= a + 1e-6) k++; E.push([k, a]); }
      L.push(sheet(n, m, 'rock', (i, j) => { const [k, a] = E[i], [s, w, g] = O[i === n - 1 ? 0 : k], mid = F.g * (edge(F, s, 0) + edge(F, s, 1)) / 2, half = Math.abs(w - mid), H = at(HW, s), t = j / (m - 1), up = Math.min(1, t / .86), end = t > .86 ? (t - .86) / .14 : 0, top = H + 37 + 5 * noise(s / 21 + seed, 3), led = H + 11 + 5 * noise(s / 17, seed), y0 = height(s) - 2.6, y = lerp(y0, top, up) + 2.6 * Math.sin(end * 1.57), u = a + seed, v = y + 11;
        const seam = smooth(Math.min(a, len - a) / 7), thick = smooth(half / 5), r = relief(u, v) * press(y, H) * .6 * seam * thick * (1 - end) + 1.1 * (1 - up) ** 5 - (1.2 * smooth((y - led) / 1.6) + 1.2 * up) * thick, o = Math.max(half * .6, half + r * smooth(half / 1.4)) * (end ? .06 + .94 * Math.sqrt(Math.max(0, 1 - end * end)) : 1), tip = Math.min(s - F.a, F.b - s), [x, z] = point(s + (s < (F.a + F.b) / 2 ? 1 : -1) * Math.exp(-tip / 5) * (1.6 * up + 2.2 * smooth((y - led) / 1.6) - 1.2 * (1 - up) ** 5), mid + g * o);
        return { p: [x, y, z], t: [u, v], c: tint(y, u, y - y0 - 2.6), at: s }; }, { name: 'tower', flip: true, box: box(430, 58) })); });
    // the cave: down the front, along the roof, up at the back
    { const [s0, s1] = CAVE, n = 21, up = 8, mid = 33, m = up * 2 + mid; L.push(sheet(m, n, 'rock', (i, j) => { const front = i < up, back = i >= up + mid, t = front ? i / up : back ? (i - up - mid + 1) / up : (i - up) / (mid - 1), s = front ? s0 : back ? s1 : lerp(s0, s1, t), e = j / (n - 1), w = lerp(-wide(s, 0) - 6, wide(s, 1) + 6, e), r = vault(s, w, caveH(s)), top = 58;
      let y = r, o = 0, v; if (front) { y = lerp(top, r + .6, t ** .8); o = -1.6 + (y - r) * .035; v = y; } else if (back) { y = lerp(r + .6, top, t ** 1.25); o = 1.6 - (y - r) * .035; v = y; } else v = r + (s - s0) * (t < .5 ? 1 : 1) * .9; const u = w + 40, d = relief(u, v + 5); if (front) o -= d * .5; else if (back) o += d * .5; else y -= d * .22 + (noise(s / 3.1, w / 2.9) > .74 ? 1.1 : 0) * smooth((16 - Math.abs(w)) / 6);
      const [x, z] = point(s + o, w); return { p: [x, y, z], t: [u, v + 5], c: tint(y, u, 9), l: [front ? t * .13 : back ? .87 + t * .13 : .13 + t * .74, e], at: clamp(s, s0, s1) }; }, { name: 'cave', box: box(330, 60), flip: true })); }
    // rock towers that stand free, some with a broad cap
    TOWERS.forEach(([s, w, r, h], q) => { const [cx, cz] = point(s, w), S = tower(cx, cz, r, h, floor(s, w) - 1.4, q, Math.atan2(...(p => [p[1] - cz, p[0] - cx])(point(s, w * 1.3)))); S.at.fill(s); S.box = box(56, 56); L.push(S); });
    for (const q of L) { const [a, b, w, h] = q.box, [aw, ah] = ATLAS, whole = w === aw; for (let k = 0; k < q.n * q.m; k++) { q.L[k * 2] = whole ? q.L[k * 2] : (a + .5 + q.L[k * 2] * (w - 1)) / aw; q.L[k * 2 + 1] = (b + .5 + q.L[k * 2 + 1] * (h - 1)) / ah; } }
    return L;
  }
  // ---------------- crystals grow at the foot of the walls, on the ledges and thick in the cave. [x, y, z, size, turn, tilt, violet 0 or blue 1]
  function crystals() {
    const R = rng(4711), L = [], blue = s => round(s, 70, 77) > .5 ? 1 : 0;
    const add = (s, w, y, size, lean) => { const [x, z] = point(s, w), [a, b] = point(s, w - Math.sign(w)); L.push({ x, y, z, size, yaw: Math.atan2(a - x, b - z), tilt: lean, hue: R() < .16 ? 1 - blue(s) : blue(s), s, w }); };
    for (let s = 6; s < LOOP; s += 5 + R() * 9) { const e = R() < .5 ? 0 : 1, sg = e ? 1 : -1, dark = s > CAVE[0] - 6 && s < CAVE[1] + 6, thick = round(s, 44, 61 + e); if (LIPS.some(c => s > c - 6 && s < c + 3) || !dark && thick < .52) continue;
      for (let k = 0, n = dark ? 2 : 1 + (R() * 2.4 | 0); k < n; k++) { const q = s + (R() - .5) * 7, W = wallAt(q, e, height(q) + 1.5); add(q, sg * (W + .25), floor(q, sg * W) - .35, (dark ? 1.7 : 1.25) * (.65 + R() * 1.1) * (1 + .5 * clamp(inBasin(s), 0, 1)), .32 + R() * .3); } }
    for (let s = 3; s < LOOP; s += 7 + R() * 12) for (const e of [0, 1]) { const q = look(s, e); if (q.step < 4 || R() < .35 || s > CAVE[0] - 8 && s < CAVE[1] + 8) continue; add(s, (e ? 1 : -1) * (q.W + (q.led - q.H) * q.lean * .5 + q.step * (.25 + R() * .3)), q.led + .5, 1.6 + R() * 2.2, .1 + R() * .3); } // on the ledges
    for (let s = CAVE[0] + 4; s < CAVE[1] - 3; s += 3.4 + R() * 3) { const w = (R() - .5) * 15; L.push({ ...(p => ({ x: p[0], z: p[1] }))(point(s, w)), y: vault(s, w, caveH(s)) + .5, size: .9 + R() * 1.1, yaw: R() * 6, tilt: Math.PI - .25 * R(), hue: R() < .5 ? 0 : 1, s, w }); } // and from the roof
    for (const F of FORKS) for (let k = 0; k < 34; k++) { // around the islands in the forks: they show the fork from far away
      const tip = k < 16, s = tip ? k < 10 ? F.a - .3 + R() * 5 : F.b + .3 - R() * 5 : lerp(F.a + 6, F.b - 6, R()), far = R() < .5 ? 0 : 1, w = F.g * edge(F, clamp(s, F.a + .05, F.b - .05), far); finGap(clamp(s, F.a + .1, F.b - .1), w + F.g * (far ? .1 : -.1)); const o = .1 + R() * .5, a = s + FIN.s * o, b = w + FIN.w * o, p = point(a, b), q = point(a + FIN.s, b + FIN.w);
      L.push({ x: p[0], y: floor(a, b) - .35, z: p[1], size: (tip ? 1.7 : 1.1) * (.7 + R() * .9), yaw: Math.atan2(q[0] - p[0], q[1] - p[1]), tilt: .3 + R() * .35, hue: R() < .12 ? 0 : 1, s: a, w: b }); }
    for (let k = 0; k < 9; k++) { const w = lerp(-11, 11, (k + R() * .6) / 8.6); add(1450.5 + R() * 4, w, floor(1451, w) - .3, 1.5 + R() * 1.4, R() * .3); } // at the bottom of the crack
    return L;
  }
  // ---------------- for whoever drives here
  const ground = (x, z) => { loc(x, z); return LOC.far ? 45 : floor(LOC.s, LOC.w); };
  const PUSH = { nx: 0, nz: 0, k: 0 };
  function wall(x, z, y, r) { // rock in the way of something that is 2 r wide, at the height y: which way it leads out, and how far
    const { s, w, far } = loc(x, z); if (far) return null; const i = Math.round(s) % LOOP, tx = TX[i], tz = TZ[i];
    for (const c of LIPS) if (s < c && s > c - 9 && y < floor(s, w) - .6) { PUSH.nx = tx; PUSH.nz = tz; PUSH.k = c - s + r; return PUSH; } // from below against a cliff
    const g = r - finGap(s, w); if (g > 0) { const a = FIN.s, b = FIN.w; PUSH.nx = a * tx - b * tz; PUSH.nz = a * tz + b * tx; PUSH.k = g; return PUSH; }
    const e = w < 0 ? 0 : 1, sg = e ? 1 : -1, k = Math.abs(w) - wallAt(s, e, y) + r; if (k <= 0) return null;
    const d = clamp((wallAt(s + 2.5, e, y) - wallAt(s - 2.5, e, y)) / 5 / Math.max(.4, 1 - K[i] * w), -1.2, 1.2), l = Math.hypot(1, d);
    PUSH.nx = (d * tx + sg * tz) / l; PUSH.nz = (d * tz - sg * tx) / l; PUSH.k = k / l; return PUSH;
  }
  function keep(p, m) { // the camera stays m metres away from the walls and from the roof
    const { s, w, far } = loc(p.x, p.z); if (far) return; const k = Math.abs(w) - Math.max(2, wallAt(s, w < 0 ? 0 : 1, p.y) - m); if (k > 0) { const i = Math.round(s) % LOOP, sg = w < 0 ? -1 : 1; p.x += sg * TZ[i] * k; p.z -= sg * TX[i] * k; }
    const g = m + .4 - finGap(s, w); if (g > 0) { const i = Math.round(s) % LOOP; p.x += (FIN.s * TX[i] - FIN.w * TZ[i]) * g; p.z += (FIN.s * TZ[i] + FIN.w * TX[i]) * g; }
  }
  const nearLip = (s, a, b) => LIPS.some(c => { const d = ((s - c + LOOP * 1.5) % LOOP) - LOOP / 2; return d > a && d < b; }); // from a to b metres after a cliff
  // loose stones: thick at the foot of the walls, a few beside the road. [x, z, size, 0..1 for the tint, s, w]
  function stones() {
    const R = rng(90210), L = [];
    for (let s = 0; s < LOOP; s += .11) { const e = R() < .5 ? 0 : 1, W = wide(s, e), pile = round(s, 13, 81 + e), t = R(); if (R() > .12 + 1.1 * pile * pile) continue; const w = W + .4 - (W - 5.4) * t ** (3.2 - 1.6 * pile), z = .1 + .42 * R() ** 2.3 + (t < .4 ? .62 * R() ** 3.4 : 0); if (nearLip(s, -3, 1) || finGap(s, e ? w : -w) < .2) continue; const p = point(s, e ? w : -w); L.push([p[0], p[1], z, R(), s, e ? w : -w]); }
    for (const F of FORKS) for (let s = F.a; s < F.b; s += .13) { const far = R() < .5 ? 0 : 1, pile = round(s, 11, 93 + far); if (R() > .1 + 1.2 * pile * pile) continue; const t = R(), w = F.g * (edge(F, s, far) + (far ? 1 : -1) * (2.6 * t * t - .2)), z = .1 + .38 * R() ** 2.2 + (t < .4 ? .5 * R() ** 3 : 0), p = point(s, w); L.push([p[0], p[1], z, R(), s, w]); } // and at the foot of the islands
    return L;
  }
  // boulders to drive around, singly and in pairs. [x, z, radius, turn, s, w]
  function boulders() {
    const R = rng(5150), L = [];
    for (let s = 96; s < LOOP - 30; s += 13 + R() * 17) {
      const e = R() < .5 ? 0 : 1, W = wide(s, e), wideHere = W > 17, r = wideHere ? 1.3 + R() * 1.9 : .8 + R() * .75, w = wideHere ? lerp(5, W - 4, R()) : lerp(5.4, W - 2.2, R()); if (GATES.some(g => Math.abs(s - g) < 17) || nearLip(s, -34, 8) || s > CAVE[0] - 12 && s < CAVE[1] + 6 || s > 1560 && s < 1710 && w < 8 || s > 2556 && s < 2658 && w < 8 || W < 11 || fork(s) && (e === 1) === (FORKS.find(F => s < F.s[3] + 8).g > 0) || ARCHES.some(a => Math.abs(a.s - s) < 9)) continue;
      const p = point(s, e ? w : -w); if (TOWERS.some(([q, v, tr]) => Math.abs(q - s) < tr + r + 4 && Math.abs(v - (e ? w : -w)) < tr + r + 4)) continue; L.push([p[0], p[1], r, R() * 6.28, s, e ? w : -w]);
      if (R() < .4) { const a = s + r + 1.2, v = (e ? 1 : -1) * Math.min(W - 1.4, w + r * .8), k = r * (.4 + R() * .25), o = point(a, v); L.push([o[0], o[1], k, R() * 6.28, a, v]); }
    }
    return L;
  }
  // dry bushes. [x, z, size, s, w]
  function shrubs() { const R = rng(3303), L = []; for (let s = 4; s < LOOP; s += 1.7 + R() * 5) { const e = R() < .5 ? 0 : 1, W = wide(s, e); if (round(s, 23, 91 + e) < .42 || nearLip(s, -4, 2) || s > CAVE[0] && s < CAVE[1]) continue; const w = W - .3 - (W - 8.4) * R() ** 1.8, v = e ? w : -w, p = point(s, v); if (finGap(s, v) < .8 || w < W - 1.6 && fork(s) && (e === 1) === (FORKS.find(F => s < F.s[3] + 8).g > 0)) continue; L.push([p[0], p[1], .7 + R() * .9, s, v]); } return L; }
  const cuts = FORKS.map(F => { const [a, , , d] = F.s, P = [], raw = []; for (let s = a; s <= d; s += .25) raw.push(point(s, F.g * side(F, s))); const A = [0]; for (let k = 1; k < raw.length; k++) A.push(A[k - 1] + Math.hypot(raw[k][0] - raw[k - 1][0], raw[k][1] - raw[k - 1][1])); const n = Math.round(A[A.length - 1]); for (let i = 0, k = 0; i <= n; i++) { const q = A[A.length - 1] * i / n; while (k < raw.length - 2 && A[k + 1] < q) k++; const t = (q - A[k]) / (A[k + 1] - A[k]); P.push([lerp(raw[k][0], raw[k + 1][0], t), lerp(raw[k][1], raw[k + 1][1], t)]); } return { a, b: d, P, n }; });
  const high = LIPS.map((c, k) => { const d = [27, 15, 27, 29][k], t = d / 38; return [c + d, height(c - .5) + .165 * 38 * t - 6.25 * t * t + 1.6]; }); // where something to collect hangs in the air: s, height
  // where the ground at (x, z) lies on the light picture, 0..1; which piece a point of a net belongs to; whether a piece can be seen from here
  const lightUV = (x, z) => { const { s, w } = loc(x, z), W = wide(s, w < 0 ? 0 : 1) + 1.8; return [s / LOOP, (268.5 + clamp(w / W / 2 + .5, 0, 1) * 63) / ATLAS[1]]; };
  const pieceOf = (q, v) => q.at[v / q.m | 0] / PIECE | 0, pieceNear = (at, cam, far) => Math.abs(((loc(cam.x, cam.z).s - (at + .5) * PIECE + LOOP * 1.5) % LOOP) - LOOP / 2) < far + PIECE / 2;
  const free = (x, z) => { const { s, w, far } = loc(x, z); return far ? -9 : Math.min(finGap(s, w), wallAt(s, w < 0 ? 0 : 1, floor(s, w) + 2) - Math.abs(w)); }; // how far it is to the next wall
  return { free, cuts, forks: FORKS, side, finGap, lightMax: .8, lightUV, pieceOf, pieceNear, ground, wall, keep, stones, boulders, shrubs, high, gates: GATES, nearLip, X, Z, TX, TZ, K, loc, point, height, floor, wide, wallAt, roof, solid, sheets, crystals, look, along, inBasin, vault, caveH, towers: TOWERS.map(([s, w, r, h]) => { const [x, z] = point(s, w); return { x, z, r, h, s, w }; }), arches: ARCHES, cave: CAVE, lips: LIPS };
}

// ================================================================ capture the flag
/* A labyrinth of rock: a hall for each base, one in the middle, three canyons between them (LANES, the same lines as in the other worlds) and
   gorges across. Between the canyons stand two chains of table mountains. Their ends slope down to the bases: these are the ramps.
   Above, vehicles jump from one mountain to the next, and two bridges of rock lead over the middle canyon. */
export const FLAG_ATLAS = [3072, 1024];
const FX = 336, FZ = 236, CELL = 4, FN = FX * 2 / CELL + 1, FM = FZ * 2 / CELL + 1, HIGH_N = 20, HIGH_S = 17.4;
const GORGES = [[0, 44, 0, 152, 11], [88, 12, 121, 122, 10.5], [-88, 12, -121, 122, 10.5], [47, -26, 66, -146, 10.5], [-47, -26, -66, -146, 10.5]]; // from, to, half width
const NEEDLES = [[3, 15, 5.4, 33], [-18, -11, 4.2, 22], [17, -13, 4.8, 27], [299, 27, 4.4, 27], [301, -25, 5, 34], [-299, 27, 5, 33], [-301, -25, 4.4, 26], [-24, 172, 3.6, 19], [30, -172, 3.8, 21]]; // rock towers: x, z, radius, height

export function makeFlag() {
  const laneF = x => Math.cos(clamp(x / 265, -1, 1) * Math.PI / 2), laneS = x => Math.PI / 530 * Math.sin(clamp(x / 265, -1, 1) * Math.PI / 2);
  const smin = (a, b, k) => { const h = clamp(.5 + .5 * (b - a) / k, 0, 1); return lerp(b, a, h) - k * h * (1 - h); };
  const seg = (x, z, ax, az, bx, bz) => { const dx = bx - ax, dz = bz - az, t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz), 0, 1); return Math.hypot(x - ax - dx * t, z - az - dz * t); };
  const lane = (x, z, A) => Math.abs(z - A * laneF(x)) / Math.hypot(1, A * laneS(x)), narrow = x => smooth((208 - Math.abs(x)) / 66);
  const gorge = (x, z) => Math.min(...GORGES.map(g => seg(x, z, ...g) - g[4]));
  // less than 0: open; more than 0: rock
  function shape(x, z) {
    const a = Math.abs(x), n = narrow(x); let d = Math.hypot(a - 265, z * .95) - 48; d = smin(d, Math.hypot(x * .92, z) - 47, 12);
    if (a < 266) d = smin(d, Math.min(lane(x, z, 0) - 12.4 - 4.6 * n, lane(x, z, 165) - 12.4 - 7 * n, lane(x, z, -165) - 12.4 - 7 * n), 9);
    d = smin(d, gorge(x, z), 6); const far = smooth((Math.abs(a - 216) - 6) / 14); // the foot of the ramps stays smooth
    return d + (2.6 * (noise(x / 27 + 4, z / 27) - .5) + 1.5 * (noise(x / 9 + 31, z / 9) - .5)) * 2 * lerp(.25, 1, far);
  }
  // ---------------- the lines where the rock begins
  const G = 3, NX = Math.round(FX * 2 / G) + 1, NZ = Math.round(FZ * 2 / G) + 1, V = new Float32Array(NX * NZ);
  for (let i = 0; i < NX; i++) for (let j = 0; j < NZ; j++) V[i * NZ + j] = i && j && i < NX - 1 && j < NZ - 1 ? shape(i * G - FX, j * G - FZ) || 1e-4 : 30;
  const LOOPS = []; {
    const next = new Map(), at = new Map(), key = (i, j, up) => (i * NZ + j) * 2 + up, cut = (i, j, up) => { const k = key(i, j, up); if (!at.has(k)) { const a = V[i * NZ + j], b = up ? V[i * NZ + j + 1] : V[(i + 1) * NZ + j], t = a / (a - b); at.set(k, [(i + (up ? 0 : t)) * G - FX, (j + (up ? t : 0)) * G - FZ]); } return k; }, join = (a, b) => { for (const [p, q] of [[a, b], [b, a]]) (next.get(p) || next.set(p, []).get(p)).push(q); };
    for (let i = 0; i < NX - 1; i++) for (let j = 0; j < NZ - 1; j++) {
      const a = V[i * NZ + j] < 0, b = V[(i + 1) * NZ + j] < 0, c = V[(i + 1) * NZ + j + 1] < 0, d = V[i * NZ + j + 1] < 0, E = []; if (a !== b) E.push(cut(i, j, 0)); if (b !== c) E.push(cut(i + 1, j, 1)); if (d !== c) E.push(cut(i, j + 1, 0)); if (a !== d) E.push(cut(i, j, 1));
      if (E.length === 2) join(E[0], E[1]); else if (E.length === 4) { const m = V[i * NZ + j] + V[(i + 1) * NZ + j] + V[(i + 1) * NZ + j + 1] + V[i * NZ + j + 1] < 0; m === a ? (join(E[0], E[1]), join(E[2], E[3])) : (join(E[0], E[3]), join(E[1], E[2])); }
    }
    const seen = new Set(); for (const k0 of next.keys()) { if (seen.has(k0)) continue; const P = []; let k = k0, p = -1; do { seen.add(k); P.push(at.get(k)); const [a, b] = next.get(k); const n = a !== p && !seen.has(a) ? a : b; p = k; k = n; } while (!seen.has(k)); LOOPS.push(P); }
  }
  const even = (P, step, n0) => { const L = [0], c = P.length; for (let i = 0; i < c; i++) L.push(L[i] + Math.hypot(P[(i + 1) % c][0] - P[i][0], P[(i + 1) % c][1] - P[i][1])); const n = n0 || Math.round(L[c] / step), o = []; for (let k = 0, i = 0; k < n; k++) { const s = k / n * L[c]; while (L[i + 1] < s) i++; const t = (s - L[i]) / (L[i + 1] - L[i] || 1), a = P[i], b = P[(i + 1) % c]; o.push([lerp(a[0], b[0], t), lerp(a[1], b[1], t)]); } o.len = L[c]; return o; };
  // the columns of all walls, one after the other. N: towards the open side, U: along the wall (it closes on a whole number of pictures)
  const STEP = 2.6, CX = [], CZ = [], CNX = [], CNZ = [], CU = [], NEXT = [], PREV = [], RING = [], rings = [];
  for (let P of LOOPS) {
    P = even(P, STEP); if (P.len < 60) continue; for (let k = 0; k < 3; k++) P = P.map((p, i) => { const a = P[(i + P.length - 1) % P.length], b = P[(i + 1) % P.length]; return [(a[0] + b[0]) / 4 + p[0] / 2, (a[1] + b[1]) / 4 + p[1] / 2]; }); P = even(P, STEP);
    const n = P.length, i0 = CX.length, a = P[0], b = P[1], l = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = (b[1] - a[1]) / l, nz = -(b[0] - a[0]) / l; if (shape(a[0] + nx * 3, a[1] + nz * 3) > shape(a[0] - nx * 3, a[1] - nz * 3)) P.reverse(); // the open side is always on the same hand
    const outer = Math.max(...P.map(p => p[0])) > 300, k = Math.max(1, Math.round(P.len / 64)) * 64 / P.len, len = P.len / n * k;
    for (let i = 0; i < n; i++) { const p = P[(i + n - 1) % n], q = P[(i + 1) % n], l = Math.hypot(q[0] - p[0], q[1] - p[1]); CX.push(P[i][0]); CZ.push(P[i][1]); CNX.push((q[1] - p[1]) / l); CNZ.push(-(q[0] - p[0]) / l); CU.push(i * len + rings.length * 23); NEXT.push(i0 + (i + 1) % n); PREV.push(i0 + (i + n - 1) % n); RING.push(rings.length); }
    rings.push({ i0, n, outer, len, side: outer ? 0 : P[0][1] > 0 ? 1 : -1 });
  }
  const NC = CX.length;
  // where is (x, z)? d: metres to the wall, less than 0 in the rock; u: along it; nx, nz: away from the rock; ring: which wall
  const near = new Int32Array(FN * FM).fill(-1); { let Q = []; for (let i = 0; i < NC; i++) { const a = Math.round((CX[i] + FX) / CELL), b = Math.round((CZ[i] + FZ) / CELL); for (let p = a - 1; p <= a + 1; p++) for (let q = b - 1; q <= b + 1; q++) { if (p < 0 || q < 0 || p >= FN || q >= FM) continue; const k = p * FM + q, d = (p * CELL - FX - CX[i]) ** 2 + (q * CELL - FZ - CZ[i]) ** 2, o = near[k]; if (o < 0 || d < (p * CELL - FX - CX[o]) ** 2 + (q * CELL - FZ - CZ[o]) ** 2) { if (o < 0) Q.push(k); near[k] = i; } } }
    while (Q.length) { const N = []; for (const k of Q) { const a = k / FM | 0, b = k % FM; for (const [i, j] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const p = a + i, q = b + j; if (p < 0 || q < 0 || p >= FN || q >= FM || near[p * FM + q] >= 0) continue; near[p * FM + q] = near[k]; N.push(p * FM + q); } } Q = N; } }
  const LOC = { d: 0, u: 0, nx: 0, nz: 0, i: 0, ring: 0 };
  function loc(x, z) {
    let i = near[clamp(Math.round((x + FX) / CELL), 0, FN - 1) * FM + clamp(Math.round((z + FZ) / CELL), 0, FM - 1)]; const D = k => (x - CX[k]) ** 2 + (z - CZ[k]) ** 2; let d = D(i);
    for (let k = 0; k < 40; k++) { const a = NEXT[i], b = PREV[i], p = D(a), q = D(b); if (p < d) { i = a; d = p; } else if (q < d) { i = b; d = q; } else break; }
    const part = (a, b) => { const dx = CX[b] - CX[a], dz = CZ[b] - CZ[a], t = clamp(((x - CX[a]) * dx + (z - CZ[a]) * dz) / (dx * dx + dz * dz), 0, 1); return [Math.hypot(x - CX[a] - dx * t, z - CZ[a] - dz * t), t, a, b]; }, p = part(i, NEXT[i]), q = part(PREV[i], i), [e, t, a, b] = p[0] <= q[0] ? p : q;
    let nx = lerp(CNX[a], CNX[b], t), nz = lerp(CNZ[a], CNZ[b], t); const l = Math.hypot(nx, nz) || 1; nx /= l; nz /= l; LOC.nx = nx; LOC.nz = nz; LOC.i = t < .5 ? a : b; LOC.u = CU[a] + t * rings[RING[a]].len; LOC.ring = RING[a]; LOC.d = ((x - lerp(CX[a], CX[b], t)) * nx + (z - lerp(CZ[a], CZ[b], t)) * nz) < 0 ? -e : e; return LOC;
  }
  // ---------------- heights: the sand below, and the tables above, both as a net of 4 m squares
  const calm = (x, z) => smooth((Math.hypot(Math.abs(x) - 265, z) - 34) / 26) * smooth((Math.hypot(x, z) - 26) / 30);
  const sand = (x, z) => { const c = calm(x, z), a = Math.exp(-((lane(x, z, 165) / 17) ** 4)) * smooth((142 - Math.abs(x)) / 20), b = Math.exp(-((lane(x, z, -165) / 19) ** 4)); // hills in the outer canyons
    return c * (3.4 * (noise(x / 62 + 9, z / 62 + 3) - .5) + .7 * (noise(x / 13, z / 13 + 40) - .5)) + a * 1.75 * Math.cos(x / 7.8) + b * 5.4 * Math.max(0, 1 - Math.sqrt((x / 52) ** 2 + .012) + .1); };
  const climb = t => { t = clamp(t, 0, 1); return (t < .1 ? 5 * t * t : t < .72 ? t - .05 : .67 + (t - .72) - (t - .72) ** 2 / .56) / .81; }, rise = x => climb((218 - Math.abs(x)) / 90);
  const table = (x, z) => { const r = rise(x), g = gorge(x, z); return lerp(sand(x, z), (z > 0 ? HIGH_N : HIGH_S) + .5 * (noise(x / 21, z / 21 + 70) - .5), r) + 4.7 * r * clamp(1 - (g + .5) / 25, 0, 1) ** 1.25; }; // it rises towards the gorges: from there vehicles jump
  const LO = new Float32Array(FN * FM), HI = new Float32Array(FN * FM), DD = new Float32Array(FN * FM);
  for (let i = 0; i < FN; i++) for (let j = 0; j < FM; j++) { const x = i * CELL - FX, z = j * CELL - FZ, k = i * FM + j, { d, ring } = loc(x, z), t = table(x, z), s = sand(x, z), h = rings[ring].outer ? 40 : t - s; DD[k] = d; HI[k] = t; LO[k] = s + Math.min(Math.max(0, 7 - d), 9) ** 2 * .034 * smooth((h - .6) / 4); }
  const net = (A, x, z) => { const p = clamp((x + FX) / CELL, 0, FN - 1.001), q = clamp((z + FZ) / CELL, 0, FM - 1.001), i = p | 0, j = q | 0, a = p - i, b = q - j, k = i * FM + j; return a + b < 1 ? A[k] + (A[k + FM] - A[k]) * a + (A[k + 1] - A[k]) * b : A[k + FM + 1] + (A[k + 1] - A[k + FM + 1]) * (1 - a) + (A[k + FM] - A[k + FM + 1]) * (1 - b); };
  const low = (x, z) => net(LO, x, z), top = (x, z) => net(HI, x, z);
  // foot and top of the wall at each column
  const FOOT = new Float32Array(NC), TOP = new Float32Array(NC); for (let i = 0; i < NC; i++) { const x = CX[i], z = CZ[i], g = rings[RING[i]]; FOOT[i] = low(x + CNX[i] * 1.5, z + CNZ[i] * 1.5); TOP[i] = g.outer ? 47 + 13 * (noise(CU[i] / 74, 5) - .5) * 2 + 5 * (noise(CU[i] / 23, 8) - .5) : top(x, z); }
  // ---------------- bridges and arches of rock. From, to, height at both ends, half width, thickness in the middle and at the ends
  const SPANS = [[118, 25, 118, -25, 6.2, 3.4, 9], [-118, 25, -118, -25, 6.2, 3.4, 9], [-52, 127, -57, 190, 4.4, 3.6, 10], [40, -130, 46, -191, 4.6, 3.8, 10]].map(([ax, az, bx, bz, hw, th, te], k) => { const l = Math.hypot(bx - ax, bz - az); return { ax, az, tx: (bx - ax) / l, tz: (bz - az) / l, l, y0: top(ax, az), y1: k < 2 ? top(bx, bz) : top(ax, az) + 5, hw, th, te, k }; });
  const spanTop = (q, a) => lerp(q.y0, q.y1, clamp(a / q.l, 0, 1)) + .9 * Math.sin(clamp(a / q.l, 0, 1) * Math.PI), spanTh = (q, a) => lerp(q.th, q.te, Math.abs(clamp(a / q.l, 0, 1) * 2 - 1) ** 2.4);
  const on = (q, x, z, m = 0) => { const dx = x - q.ax, dz = z - q.az, a = dx * q.tx + dz * q.tz, w = -dx * q.tz + dz * q.tx; return a > 0 && a < q.l && Math.abs(w) < q.hw + m ? a : -1; };
  // ---------------- for whoever drives here
  const press = (y, H, T) => lerp(.3, 1, smooth((y - H - 1.5) / 9)) * lerp(.35, 1, smooth((T - y) / 3)) * clamp((T - H) / 7, 0, 1), lift = r => r * 9 % 48;
  const stick = (u, y, i) => relief(u, y + lift(RING[i])) * press(y, FOOT[i], TOP[i]); // how far the rock stands out here
  const ground = (x, z) => { const { d, ring } = loc(x, z); return d >= 0 ? low(x, z) : rings[ring].outer ? 45 : top(x, z); };
  function floorAt(x, z, y) { let g = ground(x, z); if (y < g - 1.2 && LOC.d < 0) g = low(x, z); // whoever is far below the top of a table is not on it
    for (const q of SPANS) { const a = on(q, x, z); if (a >= 0) { const t = spanTop(q, a); if (y > t - 1.6 && t > g) g = t; } } return g; }
  function roof(x, z, y) { for (const q of SPANS) { const a = on(q, x, z, 1); if (a >= 0) { const u = spanTop(q, a) - spanTh(q, a); if (y < u + 1) return u - .4; } } return 1e9; }
  const spanAt = (x, z, y) => SPANS.some(q => { const a = on(q, x, z); return a >= 0 && y > spanTop(q, a) - 1.6; });
  function solid(x, z, y) { const { d, u, i, ring } = loc(x, z); if (d < 0) { if (rings[ring].outer || y < top(x, z) - .2) return true; } else if (y < low(x, z) - .2 || y < TOP[i] && d < stick(u, y, i)) return true; for (const q of SPANS) { const a = on(q, x, z); if (a >= 0) { const t = spanTop(q, a); if (y < t - .2 && y > t - spanTh(q, a)) return true; } } return false; }
  const crest = (x, z, d, i, ring) => d < 0 && !rings[ring].outer ? top(x, z) : TOP[i], PUSH = { nx: 0, nz: 0, k: 0 }; // how high the rock is here: on a table the ground itself, beside it the edge
  function wall(x, z, y, r) { const { d, u, i, nx, nz, ring } = loc(x, z); if (d > 8 || d < -6 || crest(x, z, d, i, ring) < y - .4) return null; const k = r - d + Math.max(0, stick(u, y, i)); if (k <= 0) return null; PUSH.nx = nx; PUSH.nz = nz; PUSH.k = k; return PUSH; }
  // the camera stays in the open. from: the vehicle. The wall that stands between the two pushes the camera back, and up a little
  function keep(p, m, from) {
    if (from) for (let pass = 0; pass < 2; pass++) { let hit = false; for (let k = 1; k <= 9; k++) { const f = k / 9, x = lerp(from.x, p.x, f), y = lerp(from.y, p.y, f), z = lerp(from.z, p.z, f), { d, u, i, nx, nz, ring } = loc(x, z), b = m + Math.max(0, stick(u, y, i)); if (d >= b || crest(x, z, d, i, ring) < y - .8) continue; const out = b - d - ((p.x - x) * nx + (p.z - z) * nz); if (out > .01) { p.x += nx * out; p.z += nz * out; p.y += Math.min(2.5, out * .25); hit = true; } break; } if (!hit) break; }
    const { d, u, i, nx, nz, ring } = loc(p.x, p.z); if (d > 9 || d < -8 || crest(p.x, p.z, d, i, ring) < p.y - .8) return; const k = m - d + Math.max(0, stick(u, p.y, i)); if (k > 0) { p.x += nx * k; p.z += nz * k; }
  }
  const free = (x, z) => { const { d, u, i } = loc(x, z); return d < 0 ? d : d > 9 ? d : d - Math.max(0, stick(u, FOOT[i] + 2, i)) * clamp((TOP[i] - FOOT[i]) / 2, 0, 1); };
  const base = x => x > 0 ? 1 : 2; // blue crystals near the blue base, orange ones near the other
  const nearSpot = (x, z, m) => Math.hypot(Math.abs(x) - 265, z) < m || NEEDLES.some(t => Math.hypot(t[0] - x, t[1] - z) < t[2] + 4);
  function crystals() {
    const R = rng(8128), L = [], add = (x, z, y, size, yaw, tilt) => { const b = Math.abs(x) > 190 ? base(x) : 0; L.push({ x, y, z, size, yaw, tilt, hue: b && R() < .86 ? b : R() < .55 ? 0 : 1 }); };
    for (let i = 0; i < NC; i++) { const g = rings[RING[i]], h = TOP[i] - FOOT[i]; if (h < 3) continue; const b = Math.abs(CX[i]) > 214, thick = noise(CU[i] / 30 + RING[i] * 7, 3); if (R() > (b ? .2 : thick > .6 ? .26 : .015)) continue; const s = Math.max(0, stick(CU[i], FOOT[i] + 1.5, i)), x = CX[i] + CNX[i] * (s - .2), z = CZ[i] + CNZ[i] * (s - .2); add(x, z, low(x, z) - .35, (b ? 1.6 : 1.3) * (.7 + R() * 1.1), Math.atan2(CNX[i], CNZ[i]), .3 + R() * .3); }
    for (let i = 0; i < NC; i++) { const g = rings[RING[i]]; if (g.outer || TOP[i] - FOOT[i] < 12 || gorge(CX[i], CZ[i]) < 8 || R() > .075) continue; const k = 1.5 + R() * 2.5, x = CX[i] - CNX[i] * k, z = CZ[i] - CNZ[i] * k; add(x, z, top(x, z) - .3, 1 + R() * 1.4, R() * 6, .1 + R() * .3); } // on the rims of the tables
    for (const [x, z, r] of NEEDLES) for (let k = 0; k < 5; k++) { const a = R() * 6.28, p = x + Math.cos(a) * (r * 1.12), q = z + Math.sin(a) * (r * 1.12); add(p, q, low(p, q) - .3, 1 + R() * 1.4, Math.atan2(Math.cos(a), Math.sin(a)), .35 + R() * .3); }
    return L;
  }
  function stones() { // loose stones: thick at the foot of the walls
    const R = rng(90210), L = []; for (let k = 0; k < 11000; k++) { const i = R() * NC | 0, pile = noise(CU[i] / 13 + RING[i] * 5, 21), t = R(), up = !rings[RING[i]].outer && R() < .16; if (R() > .16 + 1.2 * pile * pile || TOP[i] - FOOT[i] < 2) continue; const o = up ? -(1 + R() * 16) : .4 + 13 * t ** (3 - 1.6 * pile), x = CX[i] + CNX[i] * o + (R() - .5) * 3, z = CZ[i] + CNZ[i] * o + (R() - .5) * 3, { d } = loc(x, z); if (up ? d > -.8 : d < .1) continue; L.push([x, z, .1 + .42 * R() ** 2.3 + (t < .4 ? .62 * R() ** 3.4 : 0), R()]); } return L;
  }
  function boulders() { const R = rng(5151), L = []; for (let k = 0; k < 900 && L.length < 74; k++) { const x = (R() * 2 - 1) * 300, z = (R() * 2 - 1) * 205, { d } = loc(x, z), r = 1 + R() * 1.9; if (d < r + .6 || nearSpot(x, z, 34) || Math.min(lane(x, z, 0), lane(x, z, 165), lane(x, z, -165)) < 6.5 + r || gorge(x, z) < 0 && (d < r + 6 || r > 1.7) || L.some(b => Math.hypot(b[0] - x, b[1] - z) < 13)) continue; L.push([x, z, r, R() * 6.28]); } return L; }
  function shrubs() { const R = rng(3304), L = []; for (let k = 0; k < 1500 && L.length < 380; k++) { const i = R() * NC | 0, up = !rings[RING[i]].outer && R() < .22, o = up ? -(2 + R() * 14) : .8 + 8 * R() ** 1.6; if (noise(CU[i] / 19 + RING[i] * 3, 33) < .4 || TOP[i] - FOOT[i] < 2) continue; const x = CX[i] + CNX[i] * o, z = CZ[i] + CNZ[i] * o, { d } = loc(x, z); if (up ? d > -1.4 : d < .5) continue; L.push([x, z, .7 + R() * .9]); } return L; }
  // ---------------- where things lie on the light picture. The sand below as seen from above, the tables on their own, then all walls
  const [AW, AH] = FLAG_ATLAS, PX = .5, BLOW = [0, 0, FX * 2 / PX, FZ * 2 / PX + 1], TABX = 222, TABZ = [6, 158], TW = TABX * 2 / PX, TH = (TABZ[1] - TABZ[0]) / PX, BTAB = [[BLOW[2] + 4, 0, TW, TH], [BLOW[2] + 4, TH + 4, TW, TH]];
  const uvLow = (x, z) => [((x + FX) / PX + .5) / AW, ((z + FZ) / PX + .5) / AH], uvTab = (x, z) => { const [a, b] = BTAB[z > 0 ? 0 : 1]; return [(a + (x + TABX) / PX + .5) / AW, (b + (Math.abs(z) - TABZ[0]) / PX + .5) / AH]; };
  const lightUV = (x, z) => { const { d, ring } = loc(x, z); return d < 0 && !rings[ring].outer ? uvTab(x, z) : uvLow(x, z); };
  // ---------------- the nets of all surfaces
  const sandTint = (x, z) => { const l = Math.min(lane(x, z, 0), lane(x, z, 165), lane(x, z, -165)), k = lerp(.84, 1.02, noise(x / 19, z / 11 + 7)) * lerp(1.07, .93, smooth((l - 4) / 6)), o = smooth((l - 4) / 7) * .5; return [k, k * lerp(.99, .95, o), k * lerp(.97, .87, o)]; };
  const tabTint = (x, z) => { const k = lerp(.8, .98, noise(x / 17 + 3, z / 13)), r = smooth(rise(x) * 3), a = sandTint(x, z); const e = noise(x / 8 + 50, z / 9) * noise(x / 31, z / 31 + 12); return [lerp(a[0], k * lerp(1, .86, e), r), lerp(a[1], k * lerp(.83, .66, e), r), lerp(a[2], k * lerp(.68, .5, e), r)]; }; // bare rock, browner than the sand below
  function sheets() {
    const L = [], X0 = BLOW[2] + 4, SHELF = [[X0 + TW + 4, 0, TH * 2 + 8], [X0, TH * 2 + 10, AH]].map(([x, y, y1]) => ({ x, x0: x, y, y1, h: 0 })); // two places on the light picture that are filled row by row
    const box = (w, h) => { w = Math.ceil(w); h = Math.ceil(h); for (const s of SHELF) { if (s.x0 + w + 2 > AW) continue; if (s.x + w + 2 > AW) { if (s.y + s.h + 3 + h > s.y1) continue; s.x = s.x0; s.y += s.h + 3; s.h = 0; } if (s.y + h > s.y1) continue; const b = [s.x, s.y, w, h]; s.x += w + 3; s.h = Math.max(s.h, h); return b; } throw new Error('light picture is full'); };
    const put = (S, [a, b, w, h]) => { for (let k = 0; k < S.n * S.m; k++) { S.L[k * 2] = (a + .5 + S.L[k * 2] * (w - 1)) / AW; S.L[k * 2 + 1] = (b + .5 + S.L[k * 2 + 1] * (h - 1)) / AH; } L.push(S); };
    const field = (name, A, use, uv, col) => { // a net of squares, only where it is needed
      const id = new Int32Array(FN * FM).fill(-1), P = [], T = [], U = [], C = [], I = [], v = (i, j) => { const k = i * FM + j; if (id[k] < 0) { const x = i * CELL - FX, z = j * CELL - FZ, c = col(x, z), l = uv(x, z); id[k] = P.length / 3; P.push(x, A[k], z); T.push(x, z); U.push(...l); C.push(...c.map(e => clamp(Math.round(e * 170), 0, 255))); } return id[k]; };
      for (let i = 0; i < FN - 1; i++) for (let j = 0; j < FM - 1; j++) if (use(i, j)) { const a = v(i, j), b = v(i + 1, j), c = v(i, j + 1), d = v(i + 1, j + 1); I.push(a, c, b, b, c, d); }
      L.push({ name, kind: 'road', group: name, n: P.length / 3, m: 1, P: new Float32Array(P), T: new Float32Array(T), L: new Float32Array(U), C: new Uint8Array(C), I });
    };
    const corners = (i, j) => { const k = i * FM + j; return [k, k + 1, k + FM, k + FM + 1]; };
    field('floor', LO, (i, j) => corners(i, j).some(k => DD[k] > -2.6), uvLow, sandTint);
    for (const s of [1, -1]) field(s > 0 ? 'tabN' : 'tabS', HI, (i, j) => { const z = j * CELL - FZ; return z * s > 0 && corners(i, j).every(k => DD[k] < -4.2 && !rings[RING[near[k]]].outer); }, uvTab, tabTint);
    rings.forEach((g, r) => {
      const parts = Math.ceil(g.n / 155), rows = g.outer ? 27 : 14;
      for (let p = 0; p < parts; p++) {
        const a = Math.round(p * g.n / parts), b = Math.round((p + 1) * g.n / parts), n = b - a + 1, cols = Array.from({ length: n }, (_, i) => g.i0 + (a + i) % g.n), uu = i => CU[g.i0 + a] + i * g.len, hmax = Math.max(...cols.map(c => TOP[c] - FOOT[c])) + 2.4;
        const place = (c, u, y, o) => { const d = stick(u, y, c); return [CX[c] - CNX[c] * (o - d), y, CZ[c] - CNZ[c] * (o - d)]; };
        const at = (i, j) => { const c = cols[i], u = uu(i), H = FOOT[c], T = TOP[c], t = j / (rows - 1), y = lerp(H - 2.2, T, t), led = g.outer ? H + 11 + 9 * noise(u / 40, 91) : 1e9, o = (y - H) * (g.outer ? .06 : .05) * smooth((y - H) / 3) + (g.outer ? 3.4 * noise(u / 33, 95) * smooth((y - led) / 2.4) : 0) * 1; return { c, u, y, T, H, p: place(c, u, y, o) }; };
        put(sheet(n, rows, 'rock', (i, j) => { const q = at(i, j); return { p: q.p, t: [q.u, q.y + lift(r)], c: tint(q.y, q.u, q.y - q.H, 0) }; }, { name: 'cliff', flip: false }), box((n - 1) * STEP / PX + 1, hmax / PX * (g.outer ? .8 : 1) + 1));
        if (!g.outer) { const IN = [0, 1.5, 5, 9, 14]; L.push(sheet(n, IN.length, 'road', (i, j) => { const c = cols[i]; let [x, y, z] = at(i, rows - 1).p; if (j) { x = CX[c] - CNX[c] * (IN[j] + 1); z = CZ[c] - CNZ[c] * (IN[j] + 1); y = top(x, z) + [0, .1, .08, .04, -.12][j]; } return { p: [x, y, z], t: [x, z], c: tabTint(x, z), l: uvTab(x, z) }; }, { name: 'rim', flip: false, group: g.side > 0 ? 'tabN' : 'tabS' })); }
      }
    });
    for (const q of SPANS) { const n = 27, m = 21, seed = q.k * 3.7 + 1; // flat above, round below. Where an end lies on a table, it goes down into the sand; the far ends of the two arches are in the outer wall
      const at = (i, j) => { const t = lerp(-.1, 1.1, i / (n - 1)), a = t * q.l, out = 1 - smooth(((q.k < 2 ? Math.min(a, q.l - a) : a) - 4) / 5), th = spanTh(q, a), y0 = spanTop(q, a), f = j / (m - 1) * TAU - Math.PI / 2, cs = Math.cos(f), sn = Math.sin(f), pw = (v, k) => Math.sign(v) * Math.abs(v) ** k, wide = q.hw * lerp(1, 1.5, Math.abs(t * 2 - 1) ** 3) * (1 + .12 * (noise(a / 6 + seed, 4) - .5)), u = a + seed * 7, bump = relief(u, y0 + (j < m - 1 ? j : 0) * 1.1) * .16;
        const o = pw(cs, .55) * (wide + (sn < .5 ? bump : 0)), x = q.ax + q.tx * a - q.tz * o, z = q.az + q.tz * a + q.tx * o, y1 = lerp(y0, Math.min(y0, top(x, z)) - 1.1, out), y = sn > 0 ? y1 - (1 - pw(sn, .3)) * th * .5 : y1 - th * .5 + pw(sn, .8) * th * .5 + (sn < -.3 ? bump * .5 : 0); return { p: [x, y, z], o, y, u }; };
      const V = Array.from({ length: n }, (_, i) => { const R = Array.from({ length: m }, (_, j) => at(i, j)), c = m >> 1, v = new Array(m).fill(0); for (let j = c + 1; j < m; j++) v[j] = v[j - 1] + Math.hypot(R[j].o - R[j - 1].o, R[j].y - R[j - 1].y); for (let j = c - 1; j >= 0; j--) v[j] = v[j + 1] + Math.hypot(R[j].o - R[j + 1].o, R[j].y - R[j + 1].y); return R.map((r, j) => [r.u + r.o * .4, 23 - v[j]]); }); // the picture of the rock runs down on both sides from the middle of the top
      put(sheet(n, m, 'rock', (i, j) => { const r = at(i, j); return { p: r.p, t: V[i][j], c: tint(r.y, r.u, 9) }; }, { name: 'arch', flip: true }), box(q.l * 1.2 / PX, 60)); }
    NEEDLES.forEach((t, q) => put(tower(t[0], t[1], t[2], t[3], low(t[0], t[1]) - 1.6, q, 0), box(56, 56)));
    return L;
  }
  const TILE = 84, pieceOf = (q, v) => ((q.P[v * 3] + FX) / TILE | 0) * 16 + ((q.P[v * 3 + 2] + FZ) / TILE | 0), pieceNear = (at, cam, far, s) => Math.hypot(s.center.x - cam.x, s.center.z - cam.z) - s.radius < far;
  // roads above the canyons, for computer players: a line of points; a: where the ramp begins, b: where it ends
  const ROADS = [[[252, 7], [219, 21], [196, 31], [168, 44], [138, 55], [104, 67], [52, 82], [0, 92]], [[252, -7], [219, -21], [196, -31], [168, -44], [138, -55], [100, -66], [56, -76], [0, -84]]].map(P => [...P, ...P.slice(0, -1).reverse().map(([x, z]) => [-x, z])]);
  const high = [[0, 92, 27.5], [104.5, 67, 27], [-104.5, 67, 27], [56, -76, 24.6], [-56, -76, 24.6], [118, 0, 22.6], [-118, 0, 22.6], [48, 84, 22.4], [-48, 84, 22.4], [0, -84, 19.6]]; // what hangs up there: x, z, height
  // the map for the radar: 1 open, 2 table, 0 cliff; one dot for 2 m
  const plan = () => { const w = FX, h = FZ, M = new Uint8Array(w * h); for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) { const { d, ring } = loc(i * 2 - FX + 1, j * 2 - FZ + 1); M[j * w + i] = d >= 0 ? 1 : rings[ring].outer ? 0 : 2; } return { w, h, M, FX, FZ }; };
  return { flag: true, groups: { floor: BLOW, tabN: BTAB[0], tabS: BTAB[1] }, free, lightMax: .8, lightUV, pieceOf, pieceNear, ground, floorAt, wall, keep, stones, boulders, shrubs, crystals, loc, roof, solid, spanAt, sheets, plan, roads: ROADS, high, orange: true, towers: NEEDLES.map(([x, z, r, h]) => ({ x, z, r, h })), rings, shape, low, top, sand, CX, CZ, CNX, CNZ, TOP, FOOT, SPANS };
}
