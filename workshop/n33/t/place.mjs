// place.mjs : tries places for the openings and bases without a browser. Lengths of the ways over the land for many pairs of bases
import fs from 'fs'; const R = '/home/user/vampiregames/racing/', T = '/tmp/claude-0/s/419743353919/scratchpad/n33/';
fs.copyFileSync(R + 'courses.js', T + 't/courses.mjs'); fs.copyFileSync(R + 'front.js', T + 't/front_.mjs');
const { COURSES, layCourse } = await import('./courses.mjs?' + Date.now()), { makeFront, makeWays } = await import('./front_.mjs?' + Date.now());
const C = COURSES.desert, L = layCourse(C), land = JSON.parse(fs.readFileSync(T + 'out/race.json')), road = JSON.parse(fs.readFileSync(T + 'out/road.json'));
export function check(flag, basesA, basesB) {
  const F = makeFront(L, flag); console.log('gates', F.gates.map(g => [g.s, g.x.toFixed(0), g.z.toFixed(0), 'dir', g.tx.toFixed(2), g.tz.toFixed(2)].join(' ')).join(' | '), 'into', JSON.stringify([0, 1].map(g => [0, 1].map(k => F.into(g, k)))));
  let was = F.home(...F.point(0)), n = []; for (let s = 0; s <= C.n; s++) { const h = F.home(...F.point(s)); if (h !== was) n.push(s); was = h; } console.log('the road changes sides at', n.join(' ')); const bad = []; for (let s = 0; s < C.n; s++) if (F.cross(...F.point(s), ...F.point(s + 1)) >= 0) bad.push(s); console.log('the road meets the shield at', bad.join(' ') || 'nowhere');
  let near = 1e9, at = 0; for (let s = 0; s < C.n; s++) { const g = F.gates.some(G => Math.abs(((s - G.s) % C.n + C.n * 1.5) % C.n - C.n / 2) < 60); if (g) continue; const [x, z] = F.point(s); for (const P of F.main) for (let i = 1; i < P.length; i++) { const [a, b] = P[i - 1], [c, d] = P[i], l = Math.hypot(c - a, d - b), t = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / l / l)), e = Math.hypot(a + (c - a) * t - x, b + (d - b) * t - z); if (e < near) { near = e; at = s; } } } console.log('the shield is at least', near.toFixed(0), 'm away from the road elsewhere, at', at);
  // the mountains stand in the way as well: 9 m on both sides of the road where it is higher than 4 m
  const high = []; road.P.forEach(([x, z, t, g], s) => { if (t - g > .5 && s % 3 === 0) high.push([x, z, 9]); });
  const rocks = [...(land.rocks || land.coll).filter(r => F.gap(r[0], r[1]) > r[2] + 5 && !F.court(r[0], r[1])), ...high], cell = new Map(); for (const r of rocks) { const k = Math.floor(r[0] / 8) + ',' + Math.floor(r[1] / 8); (cell.get(k) || cell.set(k, []).get(k)).push(r); }
  const free = (x, z) => { let n = F.gap(x, z); const a = Math.floor(x / 8), b = Math.floor(z / 8); for (let i = a - 2; i <= a + 2; i++) for (let j = b - 2; j <= b + 2; j++) for (const r of cell.get(i + ',' + j) || []) n = Math.min(n, Math.hypot(r[0] - x, r[1] - z) - r[2]); return n; };
  const W = makeWays(F, free, 370), G = F.gates.map(g => W.field(W.near(g.x, g.z))), len = (g, s) => Math.round(G[g][W.near(...F.point(s))] * 6 / 5);
  let area = [0, 0]; for (let k = 0; k < W.N * W.N; k++) if (W.cost[k]) area[F.home(W.O + (k / W.N | 0) * 6, W.O + (k % W.N) * 6)]++; console.log('free land orange', area[0], 'blue', area[1]);
  for (const a of basesA) for (const b of basesB) { const r = [len(0, a), len(0, b)], l = [len(1, a), len(1, b)]; console.log(`bases ${a} (${F.point(a).map(Math.round)}) ${b} (${F.point(b).map(Math.round)}): over the right ${r.join('+')} = ${r[0] + r[1]}, over the left ${l.join('+')} = ${l[0] + l[1]}, difference ${Math.abs(r[0] + r[1] - l[0] - l[1])}`); } return F;
}
const Q = JSON.parse(process.argv[2]); check(Q.flag, Q.A, Q.B);
