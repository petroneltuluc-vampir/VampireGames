// The race courses. (The canyon has its own file.) A course is a closed line: corners joined by straight pieces, everything a little
// smoothed. The start lies where the bend of the first corner ends. All places on it are metres from there.
// n: its length. C: the corners [x, z, radius of the bend]. gates. ramps: [foot, 'jump' or 'pass' (a hill with a way through below it)].
// cuts: the shortcuts [from, to, how long they still follow the road]; between their ends there is no gate.
// flag: capture the flag on this road. bases: where the two flags stand [orange, blue]; the rest is the shield between the two halves, see front.js
// giant: the place where a statue stands over the road. ships: [name, x, z, direction]; the last two are the same wrecks again, but one flies through them the other way round.
export const COURSES = {
  forest: { n: 2790,
    C: [[315, -185.3, 60], [315, 168.9, 80], [155.2, 296.7, 68], [45.7, 146.1, 56], [150.6, 18.3, 54], [18.3, -41.1, 58], [-63.9, 173.5, 60], [-54.8, 310.4, 62], [-228.3, 260.2, 70], [-178, 68.5, 58], [-315, 18.3, 70], [-305.9, -187.2, 80], [-137, -305.9, 70], [-95.9, -100.4, 58], [36.5, -137, 56], [68.5, -305.9, 66], [219.1, -308.6, 58], [189.9, -173.5, 42]],
    gates: [110, 292, 449, 606, 763, 920, 1094, 1308, 1486, 1664, 1804, 1892, 2114, 2274, 2419, 2564, 2738],
    ramps: [[124, 'jump'], [306, 'pass'], [934, 'jump'], [1678, 'jump'], [2288, 'pass']],
    cuts: [[1096, 1302, 0.32], [1894, 2108, 0.32], [2566, 2732, 0.2]] },
  desert: { n: 2760,
    C: [[300, -183.6, 58], [300, 197, 75], [165.7, 286.6, 58], [98.5, 53.7, 48], [4.5, 53.7, 48], [40.3, 300, 58], [-241.8, 255.2, 65], [-94, 80.6, 46], [-304.5, 0, 60], [-268.7, -228.4, 70], [-107.5, -300, 58], [-85.1, -53.7, 48], [13.4, -44.8, 48], [44.8, -300, 60], [183.6, -295.5, 55], [174.6, -161.2, 44]],
    gates: [112, 296, 480, 652, 824, 1038, 1252, 1332, 1528, 1668, 1781, 1908, 2051, 2194, 2361, 2528, 2710],
    ramps: [[126, 'jump'], [494, 'jump'], [1346, 'pass'], [1542, 'jump'], [1922, 'jump'], [2208, 'jump']],
    cuts: [[826, 1032, 0.32], [1048, 1246, 0.32], [2530, 2704, 0.2]],
    flag: { bases: [360, 1820], gates: [35, 1296], deep: [[36, 36], [36, 26]], line: [[[-405, 92], [-220, 96]], 1, [[-60, 56], [0, 12], [80, 0], [200, -40]], 0, [[405, -84]]] } },
  mushroom: { n: 3282,
    C: [[321.7, -139.9, 70], [321.7, 153.9, 75], [181.9, 312.4, 58], [149.2, 88.6, 50], [42, 51.3, 50], [35.4, 321.7, 54], [-74.6, 317.1, 55], [-67.1, 88.6, 50], [-172.5, 46.6, 52], [-200.5, 279.8, 62], [-317.1, 153.9, 70], [-326.4, -69.9, 75], [-219.2, -247.1, 62], [-121.2, -51.3, 52], [-20.5, -57.8, 50], [-57.8, -317.1, 58], [67.1, -326.4, 60], [88.6, -65.3, 51], [192.1, -56, 51], [177.2, -303.1, 56], [296.6, -270.4, 56]],
    gates: [110, 332, 546, 724, 880, 1036, 1178, 1320, 1462, 1604, 1744, 1844, 2050, 2226, 2398, 2570, 2720, 2870, 3017, 3165],
    ramps: [[124, 'jump'], [738, 'jump'], [1050, 'jump'], [1618, 'jump'], [2240, 'jump'], [2584, 'jump'], [2884, 'pass']],
    cuts: [[334, 540, 0.32], [1846, 2044, 0.32]] },
  megalith: { n: 2732,
    C: [[340, -170, 80], [340, 190, 90], [130, 335, 80], [90, 60, 65], [-90, 85, 70], [-110, 335, 80], [-340, 200, 90], [-340, -60, 75], [-130, -60, 60], [-290, -280, 80], [-70, -340, 80], [20, -90, 70], [185, -118, 64], [205, -330, 60]],
    gates: [124, 308, 473, 638, 860, 914, 1050, 1150, 1338, 1478, 1592, 1806, 1946, 2086, 2226, 2316, 2468, 2674],
    ramps: [[138, 'jump'], [322, 'jump'], [928, 'pass'], [1164, 'pass'], [1352, 'jump'], [2100, 'jump']],
    cuts: [[640, 854, 0.26], [1594, 1800, 0.32], [2470, 2668, 0.32]],
    giant: 2366 },
  dust: { n: 3072,
    C: [[374.3, -186.7, 73], [364.3, 229.8, 71], [244.9, 324.1, 86], [-51.2, 318.1, 57], [-7, 82.3, 57], [-336.2, 228.8, 58], [-413.5, 43.2, 57], [-354.3, -234.8, 63], [-245.9, -319.1, 74], [13, -473.7, 64], [16.1, -292, 80], [16.1, -111.4, 65], [91.3, 31.1, 59], [285, -354.3, 59]],
    gates: [133, 323, 406, 601, 743, 966, 1076, 1226, 1336, 1505, 1732, 1911, 2085, 2296, 2447, 2654, 2844, 2973],
    ramps: [[420, 'jump'], [1350, 'jump'], [1788, 'jump']],
    cuts: [[754, 960, 0.32], [2087, 2288, 0.32]],
    ships: [['carrier', 368.37, 60.45, 1.5948], ['leviathan', 115.06, 321.47, -3.12133], ['ring cruiser', -194.06, 165.55, 2.72289], ['battleship', -381.94, -104.98, -1.36098], ['freighter', -161.96, -369.23, -0.53832], ['leviathan', 16.1, -209.41, -1.5708], ['carrier', 188.28, -161.85, 2.03652]] }
};
COURSES.darkmega = COURSES.megalith;
const P2 = (u, v) => ({ x: u, z: v });
// n points on a closed line, all equally far apart
function even(P, n) {
  const m = P.length, L = [0]; for (let i = 0; i < m; i++) { const a = P[i], b = P[(i + 1) % m]; L.push(L[i] + Math.hypot(b.x - a.x, b.z - a.z)); }
  const out = [], all = L[m]; for (let k = 0, i = 0; k < n; k++) { const s = k * all / n; while (i < m - 1 && L[i + 1] <= s) i++; const a = P[i], b = P[(i + 1) % m], t = (s - L[i]) / (L[i + 1] - L[i] || 1); out.push(P2(a.x + (b.x - a.x) * t, a.z + (b.z - a.z) * t)); }
  out.all = all; return out;
}
// the course: one point per metre (X, Z) and the direction there (TX, TZ)
export function layCourse({ C, n }) {
  const m = C.length, arcs = C.map(([x, z, r], i) => { // each corner becomes a bend
    const a = C[(i + m - 1) % m], b = C[(i + 1) % m], l = Math.hypot(x - a[0], z - a[1]), k = Math.hypot(b[0] - x, b[1] - z), ux = (x - a[0]) / l, uz = (z - a[1]) / l, vx = (b[0] - x) / k, vz = (b[1] - z) / k;
    const turn = Math.atan2(ux * vz - uz * vx, ux * vx + uz * vz), side = turn < 0 ? -1 : 1, t = r * Math.tan(Math.abs(turn) / 2), nx = -uz * side, nz = ux * side, cx = x - ux * t + nx * r, cz = z - uz * t + nz * r, N = Math.max(2, Math.floor(Math.abs(turn) * r)), P = [];
    for (let j = 0; j <= N; j++) { const f = turn * j / N, c = Math.cos(f), s = Math.sin(f); P.push(P2(cx - r * (nx * c - nz * s), cz - r * (nx * s + nz * c))); } return P;
  });
  const raw = [arcs[0][arcs[0].length - 1], ...arcs.slice(1).flat(), ...arcs[0].slice(0, -1)], Q = even(raw, Math.round(even(raw, 2).all / .5)), M = Q.length, W = []; let sum = 0;
  for (let k = -57; k <= 57; k++) { const w = Math.exp(-((k * .5) ** 2) / 162); W.push(w); sum += w; }
  const soft = Q.map((_, i) => { let x = 0, z = 0; for (let k = -57; k <= 57; k++) { const q = Q[(i + k + M) % M], w = W[k + 57]; x += q.x * w; z += q.z * w; } return P2(x / sum, z / sum); }), L = even(soft, n);
  const T = L.map((_, i) => { const a = L[(i + n - 2) % n], b = L[(i + 2) % n], l = Math.hypot(b.x - a.x, b.z - a.z); return P2((b.x - a.x) / l, (b.z - a.z) / l); });
  return { X: L.map(p => p.x), Z: L.map(p => p.z), TX: T.map(p => p.x), TZ: T.map(p => p.z) };
}
// a shortcut: leaves the road in its direction and comes back into it. One point per metre [x, z]
export function layCut({ X, Z, TX, TZ }, [a, b, k]) {
  const h = Math.hypot(X[b] - X[a], Z[b] - Z[a]) * k, P = [[X[a], Z[a]], [X[a] + TX[a] * h, Z[a] + TZ[a] * h], [X[b] - TX[b] * h, Z[b] - TZ[b] * h], [X[b], Z[b]]];
  const at = t => [0, 1].map(e => (1 - t) ** 3 * P[0][e] + 3 * (1 - t) ** 2 * t * P[1][e] + 3 * (1 - t) * t * t * P[2][e] + t ** 3 * P[3][e]), F = [], L = [0]; for (let i = 0; i <= 200; i++) { F.push(at(i / 200)); if (i) L.push(L[i - 1] + Math.hypot(F[i][0] - F[i - 1][0], F[i][1] - F[i - 1][1])); }
  const n = Math.round(L[200]), out = []; for (let j = 0, i = 0; j <= n; j++) { const s = j * L[200] / n; while (i < 199 && L[i + 1] < s) i++; const t = (s - L[i]) / (L[i + 1] - L[i]); out.push([F[i][0] + (F[i + 1][0] - F[i][0]) * t, F[i][1] + (F[i + 1][1] - F[i][1]) * t]); } return out;
}
