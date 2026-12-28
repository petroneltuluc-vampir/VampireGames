// ---------------- ways through the valleys of the forest: a map of 6 m squares, and from it the shortest way to any place
const NAV = CTF ? (() => {
  const N = 128, C = 6, O = -N * C / 2 + C / 2, cost = new Uint8Array(N * N), cell = (x, z) => clamp(Math.round((x - O) / C), 0, N - 1) * N + clamp(Math.round((z - O) / C), 0, N - 1);
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) { const x = O + a * C, z = O + b * C, g = collide(x, z, 0); cost[a * N + b] = Math.hypot(x, z) > WORLD_R - 4 || g < 1.7 ? 0 : g < 4 ? 3 : g < 6 ? 2 : 1; }
  const near = k => { if (cost[k]) return k; const a = k / N | 0, b = k % N; for (let r = 1; r < 9; r++) for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) { if (Math.max(Math.abs(i), Math.abs(j)) !== r) continue; const p = a + i, q = b + j; if (p >= 0 && q >= 0 && p < N && q < N && cost[p * N + q]) return p * N + q; } return k; };
  const kept = new Map(), STEP = [[1, 0, 5], [-1, 0, 5], [0, 1, 5], [0, -1, 5], [1, 1, 7], [1, -1, 7], [-1, 1, 7], [-1, -1, 7]];
  function field(goal) { // how far every square is from the goal
    let f = kept.get(goal); if (f) { kept.delete(goal); kept.set(goal, f); return f; }
    f = new Int32Array(N * N).fill(1e9); const Q = Array.from({ length: 32 }, () => []); f[goal] = 0; Q[0].push(goal);
    for (let d = 0, idle = 0; idle < 32; d++) { const q = Q[d & 31]; if (!q.length) { idle++; continue; } idle = 0; Q[d & 31] = []; for (const k of q) { if (f[k] !== d) continue; const a = k / N | 0, b = k % N; for (const [i, j, w] of STEP) { const p = a + i, r = b + j; if (p < 0 || r < 0 || p >= N || r >= N) continue; const m = p * N + r; if (!cost[m] || (i && j && (!cost[a * N + r] || !cost[p * N + b]))) continue; const e = d + w * (1 + cost[m]) / 2 | 0; if (e < f[m]) { f[m] = e; Q[e & 31].push(m); } } } }
    kept.set(goal, f); if (kept.size > 14) kept.delete(kept.keys().next().value); return f;
  }
  const clear = (x, z, X, Z) => { const d = Math.hypot(X - x, Z - z), n = Math.ceil(d / 3); for (let i = 1; i <= n; i++) if (collide(x + (X - x) * i / n, z + (Z - z) * i / n, 1.5) < 0) return false; return true; };
  // the furthest place on the way to (X, Z) that can be reached in a straight line
  function to(x, z, X, Z, far = 60) {
    if (Math.hypot(X - x, Z - z) < far * 1.4 && clear(x, z, X, Z)) return [X, Z];
    const f = field(near(cell(X, Z))); let k = near(cell(x, z)), out = null; if (f[k] > 1e8) return [X, Z];
    for (let i = 0; i < far / C; i++) { const a = k / N | 0, b = k % N; let best = k; for (const [p, q] of STEP) { const c = a + p, d = b + q; if (c >= 0 && d >= 0 && c < N && d < N && f[c * N + d] < f[best]) best = c * N + d; } if (best === k) break; k = best; const px = O + (k / N | 0) * C, pz = O + (k % N) * C; if (out && !clear(x, z, px, pz)) break; out = [px, pz]; }
    return out || [X, Z];
  }
  return { to, field, cell, near, cost, N, O, C };
})() : null;
// High roots do not hurt: the bike is led along them. o: my own state S, or a computer player
function rootSlide(o, dt) {
  let hard = 0;
  if (o.wedge > .35) { // stuck where two roots meet: turn to the open side and fly out
    if (o.out == null) { let best = -1; for (let k = 0; k < 16; k++) { const a = k / 16 * 6.2832; let d = 0; while (d < 40 && collide(o.x + Math.sin(a) * (d + 2), o.z + Math.cos(a) * (d + 2), .9) > 0) d += 2; if (d > best) { best = d; o.out = a; } } }
    const a = wrapA(o.out - o.yaw); o.yaw += clamp(a, -4.5 * dt, 4.5 * dt); o.v = Math.max(o.v, Math.abs(a) < .6 ? 14 : 3); o.wedge -= dt * .3; if (Math.abs(a) < .1) { o.wedge = 0; o.out = null; }
  } else o.out = null;
  for (let n = 0; n < 4; n++) { let bd = 0, nx, nz; rootsAt(o.x, o.z, (d, r, h, qx, qz) => { const in_ = r * .94 + 1 - d; if (h > ROOT_PASS && in_ > bd && d > .01) { bd = in_; nx = (o.x - qx) / d; nz = (o.z - qz) / d; } });
    if (!bd) break; o.x += nx * bd; o.z += nz * bd; const fx = Math.sin(o.yaw), fz = Math.cos(o.yaw), into = -(fx * nx + fz * nz); if (into <= 0 || o.wedge > .35) continue; hard = Math.max(hard, into);
    const s = fx * -nz + fz * nx >= 0 ? 1 : -1, want = Math.atan2(-nz * s + nx * .12, nx * s + nz * .12), a = wrapA(want - o.yaw); o.yaw += clamp(a, -6 * dt, 6 * dt); o.v *= Math.exp(-dt * 2.4 * into); }
  if (!(o.wedge > .35)) o.wedge = hard > .1 && o.v < 13 ? (o.wedge || 0) + dt : 0; return hard;
}
