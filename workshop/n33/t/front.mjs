// checks the shield of the desert without a browser: lines, halves, openings, ways
import fs from 'fs'; const R = '/home/user/vampiregames/racing/';
fs.copyFileSync(R + 'courses.js', '/tmp/claude-0/s/419743353919/scratchpad/n33/t/courses.mjs'); fs.copyFileSync(R + 'front.js', '/tmp/claude-0/s/419743353919/scratchpad/n33/t/front_.mjs');
const { COURSES, layCourse } = await import('./courses.mjs?' + Date.now()), { makeFront, makeWays } = await import('./front_.mjs?' + Date.now());
const C = COURSES.desert, L = layCourse(C), F = makeFront(L, C.flag);
console.log('gates', F.gates.map(g => [g.s, g.x.toFixed(1), g.z.toFixed(1), g.tx.toFixed(2), g.tz.toFixed(2)].join(' ')), 'posts', F.posts.length, 'lines', F.lines.length);
console.log('bases at home:', F.home(...F.point(C.flag.bases[0])), F.home(...F.point(C.flag.bases[1])), 'into', [0, 1].map(g => [0, 1].map(k => F.into(g, k))));
// the road crosses the shield only at the openings
let was = F.home(...F.point(0)), n = []; for (let s = 0; s <= C.n; s++) { const h = F.home(...F.point(s)); if (h !== was) n.push(s); was = h; } console.log('the road changes sides at', n);
for (let s = 0; s < C.n; s++) { const a = F.point(s), b = F.point(s + 1); if (F.cross(...a, ...b) >= 0) console.log('road meets the shield at', s); }
const land = JSON.parse(fs.readFileSync('/tmp/claude-0/s/419743353919/scratchpad/n33/out/race.json')); console.log(Object.keys(land), land.rocks?.length);
export { F, L, C, land, makeWays };
const rocks = (land.rocks || land.coll).filter(r => F.gap(r[0], r[1]) > r[2] + 5 && !F.court(r[0], r[1]));
const cell = new Map(); for (const r of rocks) { const k = Math.floor(r[0] / 8) + ',' + Math.floor(r[1] / 8); (cell.get(k) || cell.set(k, []).get(k)).push(r); }
const free = (x, z) => { let n = F.gap(x, z); const a = Math.floor(x / 8), b = Math.floor(z / 8); for (let i = a - 1; i <= a + 1; i++) for (let j = b - 1; j <= b + 1; j++) for (const r of cell.get(i + ',' + j) || []) n = Math.min(n, Math.hypot(r[0] - x, r[1] - z) - r[2]); return n; };
let t = performance.now(); const W = makeWays(F, free, 370); console.log('ways map', (performance.now() - t).toFixed(0), 'ms');
t = performance.now(); const g0 = W.cell(F.gates[0].x, F.gates[0].z); console.log('gate cells free', F.gates.map(g => W.cost[W.cell(g.x, g.z)])); const f = W.field(W.near(...F.point(C.flag.bases[0]))); console.log('one field', (performance.now() - t).toFixed(1), 'ms');
// flood fill of both halves with the openings closed: do they touch?
const N = W.N, seen = new Int8Array(N * N).fill(-1); const STEP = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]], X = k => W.O + (k / N | 0) * W.C, Z = k => W.O + (k % N) * W.C;
const shut = (a, b) => F.gates.some(g => { const da = (X(a) - g.x) * g.tx + (Z(a) - g.z) * g.tz, db = (X(b) - g.x) * g.tx + (Z(b) - g.z) * g.tz; return Math.hypot(X(a) - g.x, Z(a) - g.z) < 14 && da * db <= 0; });
for (const k0 of [0, 1]) { const st = [W.near(...F.point(C.flag.bases[k0]))]; seen[st[0]] = k0; let c = 0, bad = 0; while (st.length) { const k = st.pop(); c++; if (F.home(X(k), Z(k)) !== k0) bad++; for (let n = 0; n < 8; n++) if (W.way[k] >> n & 1) { const m = k + STEP[n][0] * N + STEP[n][1]; if (seen[m] >= 0 || shut(k, m)) continue; seen[m] = k0; st.push(m); } } console.log('half', k0, 'squares reached', c, 'on the wrong side', bad); }
let lost = 0, all = 0; for (let k = 0; k < N * N; k++) if (W.cost[k]) { all++; if (f[k] > 1e8) lost++; } console.log('free squares', all, 'without a way to the base', lost);
const P = F.point, G = F.gates; console.log('lengths: orange-right', W.far(...P(1000), G[0].x, G[0].z) | 0, 'orange-left', W.far(...P(1000), G[1].x, G[1].z) | 0, 'blue-right', W.far(...P(2380), G[0].x, G[0].z) | 0, 'blue-left', W.far(...P(2380), G[1].x, G[1].z) | 0, 'base-base', W.far(...P(1000), ...P(2380)) | 0, 'gate-gate', W.far(G[0].x, G[0].z, G[1].x, G[1].z) | 0);
