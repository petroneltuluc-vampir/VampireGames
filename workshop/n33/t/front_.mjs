/* Capture the flag on the road of a race, in the open worlds. (The canyon has its own shields, see canyon.js.)
   A shield of violet light runs right across the land, from one edge to the other, and divides it into two halves. Only where the road goes through it there is an opening: two in all.
   On both sides of an opening two wings stand beside the road and make a court: whoever wants through has to come in at its mouth and straight to the opening, where a guard can wait for them.
   Nothing in here draws or moves anything: it only knows where things are. */
export const HALF = 5.5, THICK = .9, TOP = 19, COURT = 12; // half the width of an opening; half the thickness of the shield; how high it is; half the width of a court

// course: one point per metre (X, Z) and the direction there (TX, TZ).
// F.gates: where the openings are, in metres along the course. F.deep: for each opening, how far its court reaches [against the course, along it]. F.bases: [orange, blue]
// F.line: the way of the shield: places, the number of an opening, places, the number of the other opening, places
export function makeFront({ X, Z, TX, TZ }, F) {
  const N = X.length, mod = s => ((s % N) + N) % N, lerp = (a, b, t) => a + (b - a) * t, step = (a, b, t) => { t = Math.max(0, Math.min(1, (t - a) / (b - a))); return t * t * (3 - 2 * t); };
  const dir = s => { const i = Math.floor(s), t = s - i, a = mod(i), b = mod(i + 1); return [lerp(TX[a], TX[b], t), lerp(TZ[a], TZ[b], t)]; };
  const point = (s, w = 0) => { const i = Math.floor(s), t = s - i, a = mod(i), b = mod(i + 1), [tx, tz] = dir(s); return [lerp(X[a], X[b], t) - tz * w, lerp(Z[a], Z[b], t) + tx * w]; }; // w metres beside the road
  const gates = F.gates.map((s, k) => { const [x, z] = point(s), [tx, tz] = dir(s); return { k, s, x, z, tx, tz, half: HALF, deep: F.deep[k] }; }), POST = HALF + THICK;
  const at = (g, q, w) => point(gates[g].s + q, w); // q metres along the road from an opening, w metres to the side
  // ---------------- the lines of the shield, seen from above. free: which end stands free, 0 the first one, 1 the last one, 2 both
  const lines = []; {
    let L = []; for (const e of F.line) {
      if (Array.isArray(e)) { L.push(...e); continue; } const last = L[L.length - 1], far = w => { const [x, z] = at(e, 0, w); return Math.hypot(x - last[0], z - last[1]); }, side = far(9) < far(-9) ? 1 : -1; // it leaves an opening at a right angle to the road
      L.push(at(e, 0, side * 30), at(e, 0, side * POST)); lines.push({ P: L, free: lines.length ? 2 : 1 }); L = [at(e, 0, -side * POST), at(e, 0, -side * 30)];
    } lines.push({ P: L, free: 0 });
  }
  const main = lines.map(l => l.P); // from edge to edge
  for (const G of gates) for (const w of [-COURT, COURT]) for (const e of [0, 1]) { const n = Math.ceil(G.deep[e] / 6), P = []; for (let i = n; i >= 0; i--) P.push(at(G.k, (e ? 1 : -1) * G.deep[e] * i / n, w)); lines.push({ P, free: 0, wing: G.k }); }
  const SEG = []; for (const { P } of lines) for (let i = 1; i < P.length; i++) { const [a, b] = P[i - 1], [c, d] = P[i], l = Math.hypot(c - a, d - b); SEG.push({ a, b, c, d, l, ux: (c - a) / l, uz: (d - b) / l, x0: Math.min(a, c), x1: Math.max(a, c), z0: Math.min(b, d), z1: Math.max(b, d) }); }
  // the pieces close to a place, on squares of 16 m
  const CELL = 16, NEAR = 14, grid = new Map(), key = (x, z) => Math.floor(x / CELL) * 1000 + Math.floor(z / CELL);
  for (const q of SEG) for (let a = Math.floor((q.x0 - NEAR) / CELL); a <= Math.floor((q.x1 + NEAR) / CELL); a++) for (let b = Math.floor((q.z0 - NEAR) / CELL); b <= Math.floor((q.z1 + NEAR) / CELL); b++) { const k = a * 1000 + b; let L = grid.get(k); if (!L) grid.set(k, L = []); L.push(q); }
  // how far it is to the shield (less than 0: inside it; 1e9: more than 14 m). OFF: which way leads away from it
  const OFF = { nx: 0, nz: 1 };
  function gap(x, z) {
    const L = grid.get(key(x, z)); if (!L) return 1e9; let n = 1e9;
    for (const q of L) { const X = x - q.a, Z = z - q.b, t = Math.max(0, Math.min(q.l, X * q.ux + Z * q.uz)), dx = X - q.ux * t, dz = Z - q.uz * t, d = Math.hypot(dx, dz); if (d < n) { n = d; if (d > 1e-6) { OFF.nx = dx / d; OFF.nz = dz / d; } else { OFF.nx = -q.uz; OFF.nz = q.ux; } } }
    return n > NEAR ? 1e9 : n - THICK;
  }
  // does the straight way from one place to another lead through the shield? How far along, 0 to 1, or -1
  function cross(x0, z0, x1, z1) {
    const dx = x1 - x0, dz = z1 - z0, a0 = Math.min(x0, x1), a1 = Math.max(x0, x1), b0 = Math.min(z0, z1), b1 = Math.max(z0, z1); let best = -1;
    for (const q of SEG) {
      if (q.x0 > a1 || q.x1 < a0 || q.z0 > b1 || q.z1 < b0) continue; const ex = q.c - q.a, ez = q.d - q.b, D = dx * ez - dz * ex; if (Math.abs(D) < 1e-9) continue;
      const X = q.a - x0, Z = q.b - z0, t = (X * ez - Z * ex) / D, u = (X * dz - Z * dx) / D; if (t >= 0 && t <= 1 && u >= -1e-7 && u <= 1 + 1e-7 && (best < 0 || t < best)) best = t;
    } return best;
  }
  // ---------------- whose half is it? The land to the left of the shield, closed far outside
  const RING = main.flat(), W = RING[0], E = RING[RING.length - 1]; RING.push([E[0] + 900, E[1]], [E[0] + 900, 2000], [W[0] - 900, 2000], [W[0] - 900, W[1]]);
  const upper = (x, z) => { let c = false; for (let i = 0, j = RING.length - 1; i < RING.length; j = i++) { const [a, b] = RING[i], [p, q] = RING[j]; if (b > z !== q > z && x < (p - a) * (z - b) / (q - b) + a) c = !c; } return c; }, blue = upper(...point(F.bases[1]));
  const home = (x, z) => upper(x, z) === blue ? 1 : 0; // 0: orange, 1: blue
  const into = (g, k) => home(...at(g, 4, 0)) === k ? 1 : -1; // which way along the course leads from an opening into the half of this team
  // in the court of an opening? [which opening, metres along the road from it, metres to the side]
  function court(x, z, more = 0) { // more: a few metres more, in front of its mouths
    for (const G of gates) {
      const A = -G.deep[0] - more, B = G.deep[1] + more; if (Math.hypot(x - G.x, z - G.z) > Math.max(-A, B) + COURT + 2) continue; let b = 1e9, q = 0; for (let d = A - 3; d <= B + 3; d++) { const [a, c] = at(G.k, d, 0), h = (a - x) ** 2 + (c - z) ** 2; if (h < b) { b = h; q = d; } }
      if (q < A || q > B) continue; const [a, c] = at(G.k, q, 0), [tx, tz] = dir(G.s + q), w = (z - c) * tx - (x - a) * tz; if (Math.abs(w) < COURT) return [G.k, q, w];
    } return null;
  }
  const kept = (x, z, r = 0) => gap(x, z) < r + 5 || !!court(x, z, 18); // no rock with the radius r may stand here
  // ---------------- for the picture. Each line as columns of two points: P: places, U: [metres from the free end, height, 0, height of the top], I: triangles
  function nets(groundH) {
    return lines.map(({ P, free, wing }) => {
      const V = [], U = [], I = [], S = []; let all = 0; for (let i = 1; i < P.length; i++) { const l = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]), n = Math.max(1, Math.ceil(l / 4)); for (let k = i > 1 ? 1 : 0; k <= n; k++) S.push([lerp(P[i - 1][0], P[i][0], k / n), lerp(P[i - 1][1], P[i][1], k / n), all + l * k / n]); all += l; }
      S.forEach(([x, z, s], i) => { const y = groundH(x, z), u = free === 2 ? Math.min(s, all - s) : free ? all - s : s; for (const h of [-.8, TOP]) { V.push(x, y + h, z); U.push(u, Math.max(0, h), 0, TOP); } if (i) { const v = i * 2; I.push(v, v + 1, v - 2, v + 1, v - 1, v - 2); } });
      return { P: V, U, I, wing };
    });
  }
  // the posts: at the openings, at the ends and corners of the courts, and one after the other along the shield. [x, z, kind]  0: beside an opening, 1: end of a wing, 2: corner of a court, 3: along the shield
  const posts = []; {
    for (const G of gates) for (const w of [-1, 1]) { posts.push([...at(G.k, 0, w * POST), 0]); for (const e of [-G.deep[0], G.deep[1]]) posts.push([...at(G.k, e, w * COURT), 1]); posts.push([...at(G.k, 0, w * COURT), 2]); }
    main.forEach((P, k) => { const L = [0]; for (let i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); const all = L[L.length - 1], skip = COURT - POST, a = k ? skip : 0, b = k === main.length - 1 ? all : all - skip, n = Math.round((b - a) / 42);
      for (let j = 1; j < n; j++) { const s = a + (b - a) * j / n; let i = 1; while (L[i] < s) i++; const t = (s - L[i - 1]) / (L[i] - L[i - 1]); posts.push([lerp(P[i - 1][0], P[i][0], t), lerp(P[i - 1][1], P[i][1], t), 3]); } });
  }
  return { gates, bases: F.bases, main, lines, posts, point, at, gap, OFF, cross, home, into, court, kept, nets, top: TOP, half: HALF, wide: COURT };
}

/* The ways over the land: a map of squares of 6 m, and from it the shortest way to any place. free(x, z): how much room there is around a place, the shield included; R: how large the land is.
   The same as in the other open worlds, but nobody is led through the shield, and it also knows how long a way is. */
export function makeWays(front, free, R) {
  const N = 128, C = 6, O = -N * C / 2 + C / 2, cost = new Uint8Array(N * N), way = new Uint8Array(N * N), STEP = [[1, 0, 5], [-1, 0, 5], [0, 1, 5], [0, -1, 5], [1, 1, 7], [1, -1, 7], [-1, 1, 7], [-1, -1, 7]], lim = v => v < 0 ? 0 : v > N - 1 ? N - 1 : v;
  const X = k => O + (k / N | 0) * C, Z = k => O + (k % N) * C, cell = (x, z) => lim(Math.round((x - O) / C)) * N + lim(Math.round((z - O) / C));
  for (let k = 0; k < N * N; k++) { const x = X(k), z = Z(k), g = Math.hypot(x, z) > R - 4 ? 0 : free(x, z); cost[k] = g < 1.7 ? 0 : g < 4 ? 3 : g < 6 ? 2 : 1; }
  for (let k = 0; k < N * N; k++) { // way: one bit for every step that leads on from a square
    if (!cost[k]) continue; const a = k / N | 0, b = k % N, x = X(k), z = Z(k), near = front.gap(x, z) < 9;
    STEP.forEach(([i, j], n) => { const p = a + i, q = b + j; if (p < 0 || q < 0 || p >= N || q >= N || !cost[p * N + q] || i && j && (!cost[a * N + q] || !cost[p * N + b]) || near && front.cross(x, z, X(p * N + q), Z(p * N + q)) >= 0) return; way[k] |= 1 << n; });
  }
  // the closest square that is free, and on this side of the shield
  function near(x, z) {
    const k = cell(x, z), a = k / N | 0, b = k % N, ok = m => way[m] && front.cross(x, z, X(m), Z(m)) < 0; if (ok(k)) return k;
    for (let r = 1; r < 9; r++) { let best = -1, bd = 1e9; for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) { if (Math.max(Math.abs(i), Math.abs(j)) !== r) continue; const p = a + i, q = b + j; if (p < 0 || q < 0 || p >= N || q >= N) continue; const m = p * N + q, d = (X(m) - x) ** 2 + (Z(m) - z) ** 2; if (d < bd && ok(m)) { bd = d; best = m; } } if (best >= 0) return best; }
    return k;
  }
  const kept = new Map();
  function field(goal) { // how far every square is from the goal
    let f = kept.get(goal); if (f) { kept.delete(goal); kept.set(goal, f); return f; }
    f = new Int32Array(N * N).fill(1e9); const Q = Array.from({ length: 32 }, () => []); f[goal] = 0; Q[0].push(goal);
    for (let d = 0, idle = 0; idle < 32; d++) { const q = Q[d & 31]; if (!q.length) { idle++; continue; } idle = 0; Q[d & 31] = []; for (const k of q) { if (f[k] !== d) continue; const w = way[k]; for (let n = 0; n < 8; n++) if (w >> n & 1) { const m = k + STEP[n][0] * N + STEP[n][1], e = d + STEP[n][2] * (1 + cost[m]) / 2 | 0; if (e < f[m]) { f[m] = e; Q[e & 31].push(m); } } } }
    kept.set(goal, f); if (kept.size > 24) kept.delete(kept.keys().next().value); return f;
  }
  const clear = (x, z, U, V) => { const n = Math.ceil(Math.hypot(U - x, V - z) / 3); for (let i = 1; i <= n; i++) if (free(x + (U - x) * i / n, z + (V - z) * i / n) < 1.5) return false; return true; };
  // the furthest place on the way to (U, V) that can be reached in a straight line, and how long the whole way is in metres
  function to(x, z, U, V, far = 60) {
    const D = Math.hypot(U - x, V - z); if (D < far * 1.4 && clear(x, z, U, V)) return [U, V, D];
    const f = field(D > 130 ? near(Math.round(U / 18) * 18, Math.round(V / 18) * 18) : near(U, V)); let k = near(x, z), out = null; if (f[k] > 1e8) return [U, V, D]; const all = Math.max(D, f[k] * C / 5); // somebody far away who moves: not a new map for every metre
    for (let i = 0; i < far / C; i++) { let best = k; for (let n = 0; n < 8; n++) if (way[k] >> n & 1) { const m = k + STEP[n][0] * N + STEP[n][1]; if (f[m] < f[best]) best = m; } if (best === k) break; k = best; if (out && !clear(x, z, X(k), Z(k))) break; out = [X(k), Z(k), all]; }
    return out || [U, V, all];
  }
  const far = (x, z, U, V) => { const f = field(near(U, V))[near(x, z)]; return f > 1e8 ? 1e4 : Math.max(f * C / 5, Math.hypot(U - x, V - z)); }; // how long the way is, in metres
  const place = (x, z) => { const k = near(x, z); return [X(k), Z(k)]; }; // the closest one with room around it, on this side of the shield
  return { to, far, place, field, cell, near, clear, cost, way, N, O, C };
}
