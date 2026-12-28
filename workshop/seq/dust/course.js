// ---------------- the ship graveyard: five wrecks, each on a straight piece of the course that leads right through it
// a: direction seen from the middle of the world, d: how far away, b: turned a little, h: half its length, tw: half width of the way through, hw: half width of the hull, top: height of the way through
const SHIPS = DUST ? [
  { name: 'carrier', a: .66, d: 305, b: .1, h: 86, tw: 12, hw: 35, top: 13.4 },
  { name: 'ring cruiser', a: 1.93, d: 285, b: -.16, h: 66, tw: 11.6, hw: 21.5, top: 14 },
  { name: 'freighter', a: 3.14, d: 310, b: .14, h: 76, tw: 13, hw: 34, top: 15, open: true },
  { name: 'leviathan', a: 4.36, d: 290, b: -.1, h: 62, tw: 11.4, hw: 23, top: 14 },
  { name: 'battleship', a: 5.6, d: 300, b: .06, h: 92, tw: 12, hw: 37, top: 13.4, gap: 13 }] : [];
for (const s of SHIPS) { s.x = Math.cos(s.a) * s.d; s.z = Math.sin(s.a) * s.d; s.tx = -Math.sin(s.a + s.b); s.tz = Math.cos(s.a + s.b); }
const HULLS = []; // closed walls: [ship, from, to] along the way
for (const s of SHIPS) if (s.gap) HULLS.push([s, -s.h, -s.gap], [s, s.gap, s.h]); else if (!s.open) HULLS.push([s, -s.h, s.h]);
const shipLocal = (s, x, z) => { const dx = x - s.x, dz = z - s.z; return [dx * s.tx + dz * s.tz, -dx * s.tz + dz * s.tx]; }; // along, across
const inShip = (x, z, m = 0) => SHIPS.some(s => { const [u, w] = shipLocal(s, x, z); return Math.abs(u) < s.h + m && Math.abs(w) < s.hw + m; });
function dustCourse() { // straight through the ships, soft bends in between
  const P = [], n = SHIPS.length, OUT = 20, SW = [15, -13, 16, -15, 12];
  SHIPS.forEach((s, k) => {
    const e = SHIPS[(k + 1) % n], L = s.h + OUT, M = e.h + OUT, x0 = s.x + s.tx * L, z0 = s.z + s.tz * L, x1 = e.x - e.tx * M, z1 = e.z - e.tz * M, q = Math.hypot(x1 - x0, z1 - z0);
    for (let i = -L; i < L; i += .5) P.push([s.x + s.tx * i, s.z + s.tz * i]);
    const N = Math.ceil(q * 2.2); for (let i = 0; i < N; i++) { const t = i / N, a = 2 * t ** 3 - 3 * t * t + 1, b = t ** 3 - 2 * t * t + t, c = 3 * t * t - 2 * t ** 3, d = t ** 3 - t * t, w = SW[k] * Math.sin(t * Math.PI * 2) * Math.sin(t * Math.PI) ** 2 * 1.4, nx = -(z1 - z0) / q, nz = (x1 - x0) / q; P.push([a * x0 + b * q * s.tx + c * x1 + d * q * e.tx + nx * w, a * z0 + b * q * s.tz + c * z1 + d * q * e.tz + nz * w]); }
  });
  let at = 0, best = 1e9; P.forEach((p, i) => { const d = Math.abs(Math.atan2(p[1], p[0])) + (p[0] < 0 ? 9 : 0); if (d < best) { best = d; at = i; } }); // the start: on open sand, with the first ship ahead
  return P.slice(at).concat(P.slice(0, at));
}
