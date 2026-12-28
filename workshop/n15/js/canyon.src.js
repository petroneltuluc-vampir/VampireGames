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

// ================================================================ the race
export const LOOP = 1980, LIPS = [345, 1077, 1713];
const BENDS = [[72, 139.03, .92888], [139.03, 225.71, -.55777], [225.71, 300, 1.00644], [456, 552.07, 1.25709], [552.07, 643.28, -1.26154], [643.28, 708.22, .84054], [708.22, 798.44, -.75349], [798.44, 881.07, 1.06795], [881.07, 940.56, .75633], [940.56, 1032, .86375], [1186, 1344, -.70432], [1344, 1436.06, 1.25538], [1436.06, 1508.83, -.96365], [1508.83, 1593.94, 1.17996], [1593.94, 1668, .7383], [1836, 1960, .62933]]; // from, to, how far around
// height of the floor: where, how high, how steep. The same place twice: a cliff
const HEIGHT = [[0, 0, 0], [58, 0, 0], [112, -3.2, -.02], [165, -2, .06], [235, 4.2, .1], [300, 9.4, .06], [322, 10.8, .1], [345, 14, .165], [345, 2.6, -.04], [378, 1, -.05], [430, -1.6, -.04], [486, -4, -.03], [540, -3.6, .06], [610, 2, .06], [648, 3, -.02], [704, -2.4, -.05], [752, -1.4, .07], [795, 1.4, 0], [842, -4.6, -.14], [885, -8.4, -.03], [928, -8.2, .05], [968, -4, .15], [1016, 4.4, .16], [1046, 8, .1], [1077, 12.6, .165], [1077, -5, 0], [1086, -5, .3], [1089, -3.6, .8], [1103, 9.6, .8], [1107, 11.2, .1], [1140, 11.4, -.03], [1186, 8.4, -.05], [1344, 6.6, -.08], [1390, .4, -.17], [1432, -4, -.03], [1470, -2.6, .09], [1520, 3.4, .13], [1572, 9, .07], [1620, 10.4, .02], [1668, 11.6, .06], [1690, 13.8, .12], [1713, 17.4, .17], [1713, 3.8, -.05], [1748, 2, -.05], [1810, .4, -.02], [1900, .2, 0], [1980, 0, 0]];
const WIDTH = [[0, 25, 24], [40, 21, 21], [64, 12.8, 12.8], [100, 12, 12.6], [139, 12.6, 11.8], [180, 12, 13], [226, 12.6, 12], [262, 13, 12], [300, 13.5, 13], [345, 13.2, 13.2], [352, 15, 15], [378, 27, 26], [420, 29, 27], [452, 24, 26], [490, 15.5, 15], [552, 13.5, 14], [600, 13, 13], [643, 14.5, 14], [676, 13, 13], [708, 14, 14.5], [755, 13.5, 13.5], [798, 13, 13], [840, 12.5, 13], [880, 12.4, 12.4], [912, 12.6, 12.4], [945, 13.5, 13.5], [985, 14.5, 14], [1032, 14, 14], [1077, 13.6, 13.6], [1104, 16, 16], [1140, 19, 18], [1186, 18, 19], [1240, 21, 20], [1300, 20, 21], [1344, 15, 15], [1390, 12.6, 12.6], [1436, 12, 12], [1472, 12.6, 12.6], [1508, 12, 12.6], [1550, 13.5, 13], [1594, 14, 14], [1630, 13.5, 14], [1668, 13.6, 13.6], [1713, 14, 14], [1722, 17, 17], [1752, 28, 27], [1800, 31, 28], [1850, 27, 31], [1900, 29, 27], [1945, 26, 28], [1980, 25, 24]]; // where, how far the left and the right wall are
const CAVE = [882, 946];
const ARCHES = [{ s: 66, d: 10, h: 15.5, th: 5.2, e: 13 }, { s: 612, d: 8, h: 14, th: 4, e: 12 }, { s: 762, d: 13, h: 17, th: 6.5, e: 15 }, { s: 1206, d: 11, h: 18.5, th: 5.5, e: 15 }, { s: 1318, d: 8, h: 16, th: 4.2, e: 13 }, { s: 1478, d: 9, h: 14.5, th: 5, e: 14 }, { s: 1866, d: 14, h: 23, th: 7.5, e: 17 }]; // where, how deep, height of the opening, thickness in the middle and at the ends
const GATES = [152, 233, 455, 562, 721, 808, 956, 1181, 1346, 1446, 1604, 1683, 1840, 1952]; // not where somebody lands after a jump
const TOWERS = [[372, -19.5, 4.4, 25], [402, 20.5, 5.2, 34], [440, -20, 4, 21], [1150, 14, 2.4, 13], [1262, -16.5, 3.1, 17], [1766, 20.5, 4.8, 28], [1800, -22, 5.6, 36], [1838, 23, 4, 20], [1908, -20.5, 4.6, 27], [1944, 21, 5.2, 33], [14, -19, 3.8, 19]]; // where, how far to the side, radius, height

export function makeRace() {
  const X = new Float64Array(LOOP), Z = new Float64Array(LOOP), TX = new Float64Array(LOOP), TZ = new Float64Array(LOOP), K = new Float64Array(LOOP);
  { const head = s => { let h = 0; for (const [a, b, q] of BENDS) { const t = clamp((s - a) / (b - a), 0, 1); h += q * (t - Math.sin(TAU * t) / TAU); } return h; }; let x = 0, z = 0; const n = LOOP;
    for (let i = 0; i < n; i++) { const h = head(i); X[i] = x; Z[i] = z; TX[i] = Math.cos(h); TZ[i] = Math.sin(h); K[i] = head(i + .5) - head(i - .5); for (let k = 0; k < 4; k++) { const g = head(i + (k + .5) / 4); x += Math.cos(g) / 4; z += Math.sin(g) / 4; } }
    for (let i = 0; i < n; i++) { X[i] += -7 - x * i / n; Z[i] += -300 - z * i / n; } } // the loop closes to the last centimetre
  const W1 = s => ((s % LOOP) + LOOP) % LOOP;
  const spline = (P, k, soft) => { const n = LOOP, A = new Float32Array(n), B = new Float32Array(n); for (let q = 1; q < P.length; q++) { const [a, ...p] = P[q - 1], [b, ...r] = P[q]; if (a === b) continue; const L = b - a, f = t => soft ? lerp(p[k], r[k], smooth(t)) : (2 * t ** 3 - 3 * t * t + 1) * p[0] + (t ** 3 - 2 * t * t + t) * L * p[1] + (3 * t * t - 2 * t ** 3) * r[0] + (t ** 3 - t * t) * L * r[1]; for (let i = a; i < b; i++) { A[i] = f((i - a) / L); B[i] = f((i + 1 - a) / L); } } return [A, B]; };
  const [HA, HB] = spline(HEIGHT, 0), WT = [spline(WIDTH, 0, true)[0], spline(WIDTH, 1, true)[0]];
  for (let i = 1186; i < 1344; i++) { const f = s => { const t = (s - 1196) / 138; return t <= 0 || t >= 1 ? 0 : 1.35 * smooth(t * 6) * smooth((1 - t) * 6) * Math.sin(t * TAU * 2.75); }; HA[i] += f(i); HB[i] += f(i + 1); } // three humps
  // the walls follow the floor in one smooth line, also where the floor falls off a cliff
  const HW = new Float32Array(LOOP); { const M = new Float32Array(LOOP), r = 9; for (let i = 0; i < LOOP; i++) { let m = -99; for (let k = -7; k <= 7; k++) m = Math.max(m, HA[(i + k + LOOP) % LOOP]); M[i] = m; } for (let i = 0; i < LOOP; i++) { let a = 0, b = 0; for (let k = -r * 2; k <= r * 2; k++) { const w = Math.exp(-k * k / (r * r)); a += w * M[(i + k + LOOP) % LOOP]; b += w; } HW[i] = Math.max(a / b, HA[i]); } }
  const round = (s, len, k) => { const n = Math.max(3, Math.round(LOOP / len)), x = W1(s) / LOOP * n, i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i % n, k), hash((i + 1) % n, k), u); }; // noise that fits together at the start
  for (const e of [0, 1]) for (let i = 0; i < LOOP; i++) WT[e][i] += (round(i, 27, 3 + e) - .5) * 2.4 * smooth(Math.min(Math.abs(i - 882), Math.abs(i - 946), 30) / 30);
  const at = (A, s) => { s = W1(s); const i = s | 0; return lerp(A[i], A[(i + 1) % LOOP], s - i); }, height = s => { s = W1(s); const i = s | 0; return lerp(HA[i], HB[i], s - i); }, wide = (s, e) => at(WT[e], s);
  const point = (s, w) => { s = W1(s); const i = s | 0, j = (i + 1) % LOOP, t = s - i; let tx = lerp(TX[i], TX[j], t), tz = lerp(TZ[i], TZ[j], t); const l = Math.hypot(tx, tz); tx /= l; tz /= l; return [lerp(X[i], X[j], t) - tz * w, lerp(Z[i], Z[j], t) + tx * w]; };
  // where is (x, z)? s: along the course, w: to the side (more than 0: to the right)
  const G = 8, GO = -480, GN = 121, near = new Int16Array(GN * GN).fill(-1); { const D = new Float32Array(GN * GN).fill(1e9), r = 11; for (let i = 0; i < LOOP; i += 3) { const a = Math.round((X[i] - GO) / G), b = Math.round((Z[i] - GO) / G); for (let p = Math.max(0, a - r); p <= Math.min(GN - 1, a + r); p++) for (let q = Math.max(0, b - r); q <= Math.min(GN - 1, b + r); q++) { const d = Math.hypot(GO + p * G - X[i], GO + q * G - Z[i]), k = p * GN + q; if (d < D[k]) { D[k] = d; near[k] = i; } } } }
  const LOC = { s: 0, w: 0, far: false };
  function loc(x, z) {
    let i = near[clamp(Math.round((x - GO) / G), 0, GN - 1) * GN + clamp(Math.round((z - GO) / G), 0, GN - 1)]; LOC.far = i < 0; if (i < 0) i = 0; let a = 0, w = 0;
    for (let k = 0; k < 7; k++) { const dx = x - X[i], dz = z - Z[i]; a = dx * TX[i] + dz * TZ[i]; w = -dx * TZ[i] + dz * TX[i]; const n = Math.round(clamp(a / Math.max(.35, 1 - K[i] * w), -9, 9)); if (!n) break; i = (i + n + LOOP) % LOOP; }
    LOC.s = W1(i + clamp(a / Math.max(.35, 1 - K[i] * w), -.9, .9)); LOC.w = w; return LOC;
  }
  // the floor: a little lower on the inside of the bends, and it rises towards the walls
  const floor = (s, w) => { s = W1(s); const i = s | 0, e = w < 0 ? 0 : 1, q = Math.abs(w), m = q - at(WT[e], s) + 7; return lerp(HA[i], HB[i], s - i) - clamp(K[i] * 3.4, -.085, .085) * w + (m > 0 ? Math.min(m, 9) ** 2 * .034 : 0) + (noise(s / 6, w / 5) - .5) * .5 * smooth((q - 6) / 5); };
  // ---------------- the walls. U: how far along the wall each metre of the course is; it closes on a whole number of pictures
  const U = [0, 1].map(e => { const u = new Float64Array(LOOP + 1); for (let i = 0; i < LOOP; i++) { const a = point(i, (e ? 1 : -1) * WT[e][i]), b = point(i + 1, (e ? 1 : -1) * WT[e][(i + 1) % LOOP]); u[i + 1] = u[i] + Math.max(.4, Math.hypot(a[0] - b[0], a[1] - b[1])); } const k = Math.round(u[LOOP] / 64) * 64 / u[LOOP]; for (let i = 0; i <= LOOP; i++) u[i] *= k; return u; });
  const along = (s, e) => { s = W1(s); const i = s | 0; return (e ? 17 : 0) + (e ? -1 : 1) * lerp(U[e][i], U[e][i + 1], s - i); }, lift = e => e ? 21 : 0; // the right wall shows another part of the picture, and mirrored
  const inBasin = s => { s = W1(s); return smooth((s - 356) / 20) * smooth((478 - s) / 24) + smooth((s - 1726) / 26) + smooth((44 - s) / 22) + .5 * smooth((s - 1120) / 30) * smooth((1345 - s) / 30); };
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
    const { s, w } = loc(x, z); if (LOC.far) return true; if (y < floor(s, w) - .2) return true; if (Math.abs(w) > wallAt(s, w < 0 ? 0 : 1, y)) return true;
    if (s > CAVE[0] && s < CAVE[1]) return y > vault(s, w, caveH(s)); for (const a of ARCHES) if (Math.abs(s - a.s) < a.d / 2) { const r = vault(a.s, w, a.h); return y > r && y < r + a.th; } return false;
  }
  // ---------------- the nets of all surfaces
  function sheets() {
    const L = [], cols = [...COLS, LOOP];
    for (const e of [0, 1]) { const D = shifts(e), C = cols.map((s, i) => column(s, e, D.subarray((i % COLS.length) * NR, (i % COLS.length + 1) * NR))), sg = e ? 1 : -1; L.push(sheet(cols.length, NR, 'rock', (i, j) => { const s = cols[i], [o, y, v, l, a] = C[i][j], [x, z] = point(s, sg * o), u = i === cols.length - 1 ? a + (e ? -1 : 1) * U[e][LOOP] : a; return { p: [x, y, z], t: [u, v], c: tint(y, u, y - height(s)), l: [s / LOOP, l], at: Math.min(s, LOOP - .1) }; }, { name: 'wall' + e, flip: e === 0, box: [0, 2 + e * 132, 4096, 126] })); }
    // the floor; at a cliff its net has two columns at the same place, with nothing in between
    const F = [], M = 17; for (let s = 0; s <= LOOP; s += 1.5) { const c = LIPS.find(c => c > s - 1.5 && c <= s); if (c != null) { F.push([c - 1e-4, 0], [c, 1]); if (s - c > .3) F.push([s, 0]); } else if (s > 1074 && s < 1110) F.push([s, 0], [Math.min(s + .75, LOOP), 0]); else F.push([s, 0]); }
    F.sort((a, b) => a[0] - b[0]); const line = [-1, -.86, -.72, -.58, -.45, -.33, -.22, -.11, 0, .11, .22, .33, .45, .58, .72, .86, 1];
    L.push(sheet(F.length, M, 'road', (i, j) => { const s = F[i][0], e = line[j] < 0 ? 0 : 1, w = line[j] * (wide(s, e) + 1.8), [x, z] = point(s, w), k = lerp(.86, 1.04, noise(s / 19, w / 11 + 7)) * lerp(1, .84, smooth((Math.abs(w) - wide(s, e) + 3.4) / 4)); return { p: [x, floor(s, w), z], t: [s, w], c: [k, k * .985, k * .96], l: [s / LOOP, line[j] / 2 + .5], at: Math.min(s, LOOP - .1) }; }, { name: 'floor', box: [0, 268, 4096, 64], skip: F.map(q => q[1]) }));
    // the small ones share the last rows of the light picture
    let bx = 2, by = 336, bh = 0; const box = (w, h) => { w = Math.ceil(w); h = Math.ceil(h); if (bx + w + 2 > ATLAS[0]) { bx = 2; by += bh + 3; bh = 0; } const b = [bx, by, w, h]; bx += w + 3; bh = Math.max(bh, h); if (by + h > ATLAS[1]) throw new Error('light picture is full'); return b; };
    // the faces of the cliffs
    for (const [s, k] of [[345, 1], [1077, 1], [1713, 1]]) { const hi = d => floor(s - 1e-3, d), lo = d => floor(s + 1.2, d) - 1.6, n = 19, m = 9; L.push(sheet(n, m, 'rock', (i, j) => { const w = lerp(-wide(s, 0) - 2, wide(s, 1) + 2, i / (n - 1)), t = j / (m - 1), y = lerp(lo(w), hi(w), t), d = t === 1 ? 0 : (relief(w + s, y) * .28 + .7) * Math.min(1, (1 - t) * 4) + .05, [x, z] = point(s + d, w); return { p: [x, y, z], t: [w + s, y], c: tint(y, w, y - lo(w)) }; }, { name: 'cliff', where: s + 1, box: box(64, 28) })); }
    // arches: round in cross-section, thick where they meet the walls
    for (const a of ARCHES) { const n = 25, m = 21, W0 = wide(a.s, 0) + 7, W1_ = wide(a.s, 1) + 7, seed = a.s * .37; L.push(sheet(n, m, 'rock', (i, j) => {
      const t = i / (n - 1), w = lerp(-W0, W1_, t), q = Math.min(1, Math.abs(w) / (w < 0 ? W0 : W1_)), lo = vault(a.s, w, a.h) + 1.1 * (noise(w / 5 + seed, 3) - .5), th = lerp(a.th, a.e, q ** 2.2) + 1.4 * (noise(w / 6 + seed, 8) - .5), d = a.d * lerp(.42, .72, q ** 2) * (1 + .22 * (noise(w / 7, seed) - .5)), f = (j / (m - 1)) * TAU + Math.PI / 2, cs = Math.cos(f), sn = Math.sin(f), pw = (v, k) => Math.sign(v) * Math.abs(v) ** k;
      const o = -pw(cs, .62) * d, y = lo + th / 2 + pw(sn, .7) * th / 2, v = y * Math.abs(cs) ** .5 + o * .8 * (1 - Math.abs(cs) ** .5) * -Math.sign(sn) + (1 - Math.abs(cs) ** .5) * lo, u = w + seed * 3 + o * .35, k = relief(u, y + 11) * .2, [x, z] = point(a.s + o * (1 + k * .16) + (noise(w / 9, seed + 4) - .5) * 3, w); return { p: [x, y + k * sn * .8, z], t: [u, y + 11 + o * .6 * Math.abs(sn)], c: tint(y, u, 9) }; }, { name: 'arch', where: a.s, flip: true, box: box(96, 56) })); }
    // the cave: down the front, along the roof, up at the back
    { const [s0, s1] = CAVE, n = 21, up = 8, mid = 33, m = up * 2 + mid; L.push(sheet(m, n, 'rock', (i, j) => { const front = i < up, back = i >= up + mid, t = front ? i / up : back ? (i - up - mid + 1) / up : (i - up) / (mid - 1), s = front ? s0 : back ? s1 : lerp(s0, s1, t), e = j / (n - 1), w = lerp(-wide(s, 0) - 6, wide(s, 1) + 6, e), r = vault(s, w, caveH(s)), top = 58;
      let y = r, o = 0, v; if (front) { y = lerp(top, r + .6, t ** .8); o = -1.6 + (y - r) * .035; v = y; } else if (back) { y = lerp(r + .6, top, t ** 1.25); o = 1.6 - (y - r) * .035; v = y; } else v = r + (s - s0) * (t < .5 ? 1 : 1) * .9; const u = w + 40, d = relief(u, v + 5); if (front) o -= d * .5; else if (back) o += d * .5; else y -= d * .22 + (noise(s / 3.1, w / 2.9) > .74 ? 1.1 : 0) * smooth((16 - Math.abs(w)) / 6);
      const [x, z] = point(s + o, w); return { p: [x, y, z], t: [u, v + 5], c: tint(y, u, 9), l: [front ? t * .13 : back ? .87 + t * .13 : .13 + t * .74, e], at: clamp(s, s0, s1) }; }, { name: 'cave', box: box(330, 60), flip: true })); }
    // rock towers that stand free, some with a broad cap
    TOWERS.forEach(([s, w, r, h], q) => { const [cx, cz] = point(s, w), n = 19, m = 15, y0 = floor(s, w) - 1.4, cap = q % 3 !== 1, round_ = TAU * r * .9, back = Math.atan2(...(p => [p[1] - cz, p[0] - cx])(point(s, w * 1.3))); L.push(sheet(n, m, 'rock', (i, j) => { const f = i / (n - 1), a = back + f * TAU, u = q * 13 + f * round_, t = j / (m - 1), seam = smooth(Math.min(f, 1 - f) * 7), T = Math.min(1, t / .9), y = y0 + (h + 1.4) * Math.min(1, T * (1 + .0)) * (t > .9 ? 1 : 1) + (t > .9 ? (t - .9) * 6 : 0);
      let k = 1.16 - .34 * T + .2 * (1 - T) ** 5 - .2 * Math.exp(-(((T - .62) / .12) ** 2)) * (cap ? 1 : .3) + (cap ? .3 * smooth((T - .7) / .08) : 0) + .22 * (noise(Math.cos(a) * 1.3 + q * 5, Math.sin(a) * 1.3 + T * 3) - .5); k *= t > .9 ? Math.sqrt(Math.max(0, 1 - ((t - .9) / .1) ** 2)) * .98 : 1; const R = Math.max(0, r * k + relief(u, y + q * 7) * .17 * seam * (t > .9 ? 0 : 1)); return { p: [cx + Math.cos(a) * R, y, cz + Math.sin(a) * R], t: [u, y + q * 7], c: tint(y, u, y - y0 - 1.4) }; }, { name: 'tower', where: s, box: box(56, 56) })); });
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
    for (let k = 0; k < 9; k++) { const w = lerp(-11, 11, (k + R() * .6) / 8.6); add(1080.5 + R() * 4, w, floor(1081, w) - .3, 1.5 + R() * 1.4, R() * .3); } // at the bottom of the crack
    return L;
  }
  // ---------------- for whoever drives here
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
    for (let s = 0; s < LOOP; s += .11) { const e = R() < .5 ? 0 : 1, W = wide(s, e), pile = round(s, 13, 81 + e), t = R(); if (R() > .12 + 1.1 * pile * pile) continue; const w = W + .4 - (W - 5.4) * t ** (3.2 - 1.6 * pile), z = .1 + .42 * R() ** 2.3 + (t < .4 ? .62 * R() ** 3.4 : 0); if (nearLip(s, -3, 1)) continue; const p = point(s, e ? w : -w); L.push([p[0], p[1], z, R(), s, e ? w : -w]); }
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
  // where the ground at (x, z) lies on the light picture, 0..1; which piece a point of a net belongs to; whether a piece can be seen from here
  const lightUV = (x, z) => { const { s, w } = loc(x, z), W = wide(s, w < 0 ? 0 : 1) + 1.8; return [s / LOOP, (268.5 + clamp(w / W / 2 + .5, 0, 1) * 63) / ATLAS[1]]; };
  const pieceOf = (q, v) => q.at[v / q.m | 0] / PIECE | 0, pieceNear = (at, cam, far) => Math.abs(((loc(cam.x, cam.z).s - (at + .5) * PIECE + LOOP * 1.5) % LOOP) - LOOP / 2) < far + PIECE / 2;
  const free = (x, z) => { const { s, w, far } = loc(x, z); return far ? -9 : wallAt(s, w < 0 ? 0 : 1, floor(s, w) + 2) - Math.abs(w); }; // how far it is to the next wall
  return { free, lightMax: .8, lightUV, pieceOf, pieceNear, ground, wall, keep, stones, boulders, shrubs, high, gates: GATES, nearLip, X, Z, TX, TZ, K, loc, point, height, floor, wide, wallAt, roof, solid, sheets, crystals, look, along, inBasin, vault, caveH, towers: TOWERS.map(([s, w, r, h]) => { const [x, z] = point(s, w); return { x, z, r, h, s, w }; }), arches: ARCHES, cave: CAVE, lips: LIPS };
}
