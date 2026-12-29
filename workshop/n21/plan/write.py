# courses.json -> racing/courses.js
import json
d=json.load(open('courses.json')); f=lambda v:str(int(v)) if float(v)==int(v) else str(v)
def arr(a): return '['+', '.join(f(x) if isinstance(x,(int,float)) else "'"+x+"'" if isinstance(x,str) else arr(x) for x in a)+']'
order=[('forest','forest'),('desert','desert'),('mushroom','mushroom'),('megalith','megaliths'),('dust','dust')]
s="""// The race courses. (The canyon has its own file.) A course is a closed line: corners joined by straight pieces, everything a little
// smoothed. The start lies where the bend of the first corner ends. All places on it are metres from there.
// n: its length. C: the corners [x, z, radius of the bend]. gates. ramps: [foot, 'jump' or 'pass' (a hill with a way through below it)].
// cuts: the shortcuts [from, to, how long they still follow the road]; between their ends there is no gate.
// giant: the place where a statue stands over the road. ships: [name, x, z, direction]; the last two are the same wrecks again, but one flies through them the other way round.
export const COURSES = {
"""
for k,(name,key) in enumerate(order):
    o=d[key]; s+=f"  {name}: {{ n: {o['n']},\n    C: {arr(o['C'])},\n    gates: {arr(o['gates'])},\n    ramps: {arr(o['ramps'])},\n    cuts: {arr(o['cuts'])}"
    if 'giant' in o: s+=f",\n    giant: {o['giant']}"
    if 'ships' in o: s+=f",\n    ships: {arr(o['ships'])}"
    s+=' }'+(',' if k<len(order)-1 else '')+'\n'
s+="""};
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
"""
open('/home/user/vampiregames/racing/courses.js','w').write(s)
