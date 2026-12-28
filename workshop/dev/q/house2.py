# the house, part 2: obstacles, sight, ways, moving, camera, floor plan
from patch import rep
rep("function floorAt(x, z, y) { // the highest thing to stand on, not far above y\n", "function floorAt(x, z, y) { // the highest thing to stand on, not far above y\n  if (HO) return 0;\n")
rep("function pushOut(p, r) { // moves p (x, z, y) out of walls and things; true if it touched something\n", "function pushOut(p, r) { // moves p (x, z, y) out of walls and things; true if it touched something\n  if (HO) return HO.push(p, r);\n")
rep("function blocked(x, z) { if (Math.abs(x)", "function blocked(x, z) { if (HO) return !HO.free(x, z); if (Math.abs(x)")
rep("function sees(ax, az, bx, bz, y = 0) { const H", "function sees(ax, az, bx, bz, y = 0) { if (HO) return HO.sees(ax, az, bx, bz); const H")
rep("inChurch = p => Math.abs(p.x) < CH.w", "inChurch = p => !HO && Math.abs(p.x) < CH.w"); rep("inPorch = p => Math.abs(p.x) < 1.75", "inPorch = p => !HO && Math.abs(p.x) < 1.75")
rep("e.hit = pushOut(e.p, .36);", "e.hit = pushOut(e.p, HO ? .27 : .36);"); rep("if (!e.bat) pushOut(e.p, .36);", "if (!e.bat) pushOut(e.p, HO ? .29 : .36);")
rep("W.see = c => {", "houseGrid(W); W.see = c => {")
rep("/* small flames with their glow, and the light of the moon that falls through the windows */", r"""/* walls and furniture as obstacles; two grids: fine points (12.5 cm) for the view and the camera, coarse ones (25 cm) for finding the way */
const HX = -20, HZ = -11, FW = 320, FH = 176, PW = 160, PH = 88, DIR8 = [[1, 0, 5], [-1, 0, 5], [0, 1, 5], [0, -1, 5], [1, 1, 7], [1, -1, 7], [-1, 1, 7], [-1, -1, 7]];
function houseGrid(W) {
  const J = W.J, L = [...J.walls.map(([x0, z0, x1, z1]) => ({ x0, z0, x1, z1, h: 9, wall: 1 })), ...J.solid.map(s => s[0] ? { x0: s[1], z0: s[2], x1: s[3], z1: s[4], h: s[5] } : { x: s[1], z: s[2], r: s[3], h: s[4] })], cells = new Map(), key = (x, z) => Math.floor(x) * 100 + Math.floor(z), span = d => { const [, , ax, at, p0, p1, w] = d, a = Math.min(p0, p1), b = Math.max(p0, p1); return ax === 'x' ? [a, at - w / 2, b, at + w / 2] : [at - w / 2, a, at + w / 2, b]; };
  W.gates = J.doors.filter(d => d[10]).map(d => { const [x0, z0, x1, z1] = span(d), g = { x0, z0, x1, z1, h: 9, gate: d[10], shut: true, bars: d[10] === 1, d, u: 0 }; if (d[2] === 'x') { g.x0 = (x0 + x1) / 2 - .06; g.x1 = g.x0 + .12; } else { g.z0 = (z0 + z1) / 2 - .06; g.z1 = g.z0 + .12; } L.push(g); return g; });
  for (const o of L) { const x0 = o.r ? o.x - o.r : o.x0, x1 = o.r ? o.x + o.r : o.x1, z0 = o.r ? o.z - o.r : o.z0, z1 = o.r ? o.z + o.r : o.z1; for (let i = Math.floor(x0 - .8); i <= Math.floor(x1 + .8); i++) for (let j = Math.floor(z0 - .8); j <= Math.floor(z1 + .8); j++) { const k = key(i, j); if (!cells.has(k)) cells.set(k, []); cells.get(k).push(o); } }
  const near = (x, z) => cells.get(key(x, z)) || [], live = o => !o.gate || o.shut, off = (o, x, z) => o.r ? Math.hypot(x - o.x, z - o.z) - o.r : Math.hypot(x - clamp(x, o.x0, o.x1), z - clamp(z, o.z0, o.z1)); // how far a point is from a thing
  W.push = (p, r) => { let hit = false; for (let n = 0; n < 2; n++) for (const o of near(p.x, p.z)) { if (!live(o)) continue;
    if (o.r) { const dx = p.x - o.x, dz = p.z - o.z, d = Math.hypot(dx, dz), m = o.r + r; if (d < m) { hit = true; const k = (m - d) / (d || 1); p.x += (dx || .01) * k; p.z += dz * k; } continue; }
    const cx = clamp(p.x, o.x0, o.x1), cz = clamp(p.z, o.z0, o.z1), dx = p.x - cx, dz = p.z - cz, d = Math.hypot(dx, dz); if (d >= r) continue; hit = true; if (d > 1e-5) { p.x += dx / d * (r - d); p.z += dz / d * (r - d); } else { const a = [p.x - o.x0, o.x1 - p.x, p.z - o.z0, o.z1 - p.z], k = a.indexOf(Math.min(...a)); if (k === 0) p.x = o.x0 - r; else if (k === 1) p.x = o.x1 + r; else if (k === 2) p.z = o.z0 - r; else p.z = o.z1 + r; } } return hit; };
  const top = new Float32Array(FW * FH), roof = new Float32Array(FW * FH), cam = new Uint8Array(FW * FH), veil = new Uint8Array(FW * FH), walk = new Uint8Array(PW * PH), at = (x, z) => { const i = Math.floor((x - HX) * 8), j = Math.floor((z - HZ) * 8); return i < 0 || j < 0 || i >= FW || j >= FH ? -1 : j * FW + i; };
  const paint = (x0, z0, x1, z1, f) => { for (let j = Math.max(0, Math.round((z0 - HZ) * 8)); j < Math.min(FH, Math.round((z1 - HZ) * 8)); j++) for (let i = Math.max(0, Math.round((x0 - HX) * 8)); i < Math.min(FW, Math.round((x1 - HX) * 8)); i++) f(j * FW + i); };
  for (const r of J.rooms) paint(r.x0, r.z0, r.x1, r.z1, k => { roof[k] = r.h; }); for (const d of J.doors) { const [x0, z0, x1, z1] = span(d); paint(x0 - .07, z0 - .07, x1 + .07, z1 + .07, k => { roof[k] = roof[k] ? Math.min(roof[k], d[7]) : d[7]; }); }
  for (const c of J.items.cloth || []) for (const [x0, z0, x1, z1] of c) paint(x0, z0 - .06, x1, z1 + .07, k => { veil[k] = 1; });
  W.build = () => { top.fill(0); cam.fill(0); for (const o of L) { if (!live(o)) continue; const x0 = o.r ? o.x - o.r : o.x0, x1 = o.r ? o.x + o.r : o.x1, z0 = o.r ? o.z - o.r : o.z0, z1 = o.r ? o.z + o.r : o.z1, h = o.bars ? .5 : o.h; if (o.wall || o.gate && !o.bars) paint(x0 - .17, z0 - .17, x1 + .17, z1 + .17, k => { cam[k] = 1; }); paint(x0, z0, x1, z1, k => { top[k] = Math.max(top[k], h); }); }
    for (let j = 0; j < PH; j++) for (let i = 0; i < PW; i++) { const x = HX + (i + .5) / 4, z = HZ + (j + .5) / 4, k = at(x, z); let f = roof[k] > 0 ? 1 : 0; if (f) for (const o of near(x, z)) if (live(o) && off(o, x, z) < .28) { f = 0; break; } walk[j * PW + i] = f; } }; W.build();
  W.open = n => { for (const g of W.gates) if (g.gate === n && g.shut) { g.shut = false; } W.build(); };
  const cell = (x, z) => { const i = Math.floor((x - HX) * 4), j = Math.floor((z - HZ) * 4); return i < 0 || j < 0 || i >= PW || j >= PH ? -1 : j * PW + i; }, cx = k => HX + (k % PW + .5) / 4, cz = k => HZ + (Math.floor(k / PW) + .5) / 4;
  W.free = (x, z) => { const k = cell(x, z); return k >= 0 && walk[k] === 1; };
  const nearFree = (x, z, R = 8) => { const c = cell(x, z); if (c >= 0 && walk[c]) return c; let b = -1, bd = 1e9; const i0 = Math.floor((x - HX) * 4), j0 = Math.floor((z - HZ) * 4); for (let j = Math.max(0, j0 - R); j <= Math.min(PH - 1, j0 + R); j++) for (let i = Math.max(0, i0 - R); i <= Math.min(PW - 1, i0 + R); i++) { const k = j * PW + i; if (!walk[k]) continue; const d = Math.hypot(cx(k) - x, cz(k) - z); if (d < bd) { bd = d; b = k; } } return b; };
  W.spot = (x, z) => { const k = nearFree(x, z); return k < 0 ? null : { x: cx(k), y: 0, z: cz(k) }; };
  W.field = (x, z) => { // how far it is from every place to this one (in steps of 5 cm), round all corners
    const D = new Uint16Array(PW * PH).fill(65535), c = nearFree(x, z); if (c < 0) return D; const B = [[], [], [], [], [], [], [], []]; let n = 1; D[c] = 0; B[0].push(c);
    for (let d = 0; n > 0; d++) { const q = B[d & 7]; while (q.length) { const k = q.pop(); n--; if (D[k] !== d) continue; const i = k % PW, j = (k / PW) | 0; for (const [a, b, w] of DIR8) { const u = i + a, v = j + b; if (u < 0 || v < 0 || u >= PW || v >= PH) continue; const t = v * PW + u; if (!walk[t] || D[t] <= d + w || a && b && (!walk[j * PW + u] || !walk[v * PW + i])) continue; D[t] = d + w; B[d + w & 7].push(t); n++; } } } D.to = { x: cx(c), z: cz(c) }; return D; };
  W.clear = (ax, az, bx, bz) => { const d = Math.hypot(bx - ax, bz - az), n = Math.ceil(d / .11); for (let i = 1; i <= n; i++) { const s = i / n; if (s * d < .3 && n > 3) continue; const k = cell(lerp(ax, bx, s), lerp(az, bz, s)); if (k < 0 || !walk[k]) return false; } return true; };
  W.far = (p, D) => { const k = nearFree(p.x, p.z); return k < 0 || D[k] > 65000 ? 999 : D[k] / 20; };
  W.way = (p, D) => { let k = nearFree(p.x, p.z); if (k < 0 || D[k] > 65000) return null; let b = k; for (let s = 0; s < 16 && D[k]; s++) { const i = k % PW, j = (k / PW) | 0; let n = k; for (const [a, c] of DIR8) { const u = i + a, v = j + c, t = v * PW + u; if (u < 0 || v < 0 || u >= PW || v >= PH || !walk[t] || a && c && (!walk[j * PW + u] || !walk[v * PW + i])) continue; if (D[t] < D[n]) n = t; } if (n === k) break; k = n; if (W.clear(p.x, p.z, cx(k), cz(k))) b = k; else if (s > 2) break; } return [cx(b) - p.x, cz(b) - p.z]; };
  W.sees = (ax, az, bx, bz) => { const d = Math.hypot(bx - ax, bz - az), n = Math.ceil(d / .11); for (let i = 1; i < n; i++) { const k = at(lerp(ax, bx, i / n), lerp(az, bz, i / n)); if (k < 0 || !roof[k] || top[k] > 1.45 || veil[k]) return false; } return true; };
  W.solid = (x, y, z) => { const k = at(x, z); return k < 0 || cam[k] || !roof[k] || y > roof[k] - .16 || top[k] > .8 && y < top[k] + .14; };
  W.lum = (x, z) => { const i = clamp(Math.floor((x + 20) * 4), 0, 159), j = clamp(Math.floor((z + 20) * 4), 0, 159), q = W.lm.image.data, k = (j * 160 + i) * 4; return ((q[k] / 255) ** 2 * .3 + (q[k + 1] / 255) ** 2 * .5 + (q[k + 2] / 255) ** 2 * .2) * 2.6; };
  // the floor plan for the small map: 12 points per metre
  const M = W.map = document.createElement('canvas'), k = 12, X = x => (x - HX) * k, Z = z => (z - HZ) * k; M.width = 480; M.height = 264; const g = M.getContext('2d'); g.fillStyle = '#6b4a5c'; for (const r of J.rooms) g.fillRect(X(r.x0), Z(r.z0), (r.x1 - r.x0) * k, (r.z1 - r.z0) * k); for (const d of J.doors) { const [x0, z0, x1, z1] = span(d); g.fillRect(X(x0) - 1, Z(z0) - 1, (x1 - x0) * k + 2, (z1 - z0) * k + 2); }
  g.fillStyle = '#4a3242'; for (const o of L) if (!o.wall && !o.gate) { g.beginPath(); o.r ? g.arc(X(o.x), Z(o.z), o.r * k, 0, TAU) : g.rect(X(o.x0), Z(o.z0), (o.x1 - o.x0) * k, (o.z1 - o.z0) * k); g.fill(); }
}
/* the camera stays inside: it stops before walls, tall furniture, ceilings and the beams above the doors */
function houseCam(dt) {
  const W = HO, c = G.cam, m = G.me, tall = innerWidth < innerHeight, want = (m.bite ? 2.1 : 2.75) * (tall ? 1.18 : 1), cy = Math.cos(c.yaw), sy = Math.sin(c.yaw), side = .24; c.y = 0;
  const ray = (p, far) => { const cp = Math.cos(p), s = Math.sin(p); for (let q = .12; q <= far + .2; q += .07) if (W.solid(m.p.x - sy * cp * q, 1.56 + s * q, m.p.z - cy * cp * q)) return Math.max(.3, q - .22); return far; };
  if (c.idle > .5 && (c.tight = (c.tight || 0) - dt) <= 0) { // a wall right behind him: the view swings gently to the side with more room
    c.tight = .1; c.swing = 0; const see = a => { let q = .3; for (; q < 1.9; q += .1) if (W.solid(m.p.x - Math.sin(a) * q, 1.75, m.p.z - Math.cos(a) * q)) break; return q; }, d0 = see(c.yaw); if (d0 < 1.25) { const l = Math.max(see(c.yaw + .5), see(c.yaw + .95)), r = Math.max(see(c.yaw - .5), see(c.yaw - .95)); if (Math.max(l, r) > d0 + .35) c.swing = l > r ? 1 : -1; } }
  if (c.idle > .5 && c.swing) c.yaw += c.swing * dt * 1.15;
  let p = clamp(c.pitch + .02, -.3, 1.05), d = ray(p, want); if (d < 1.75) { let bs = d; for (const up of [.3, .55, .8, 1, 1.2]) { const t = Math.min(1.28, p + up), e = ray(t, want), s = Math.min(e, 1.75) - up * .35; if (s > bs) { bs = s; d = e; c.lift2 = t - p; } } if (bs === d) c.lift2 = 0; } else c.lift2 = 0; // no room behind him: look from above
  c.lift = lerp(c.lift || 0, c.lift2, 1 - Math.exp(-dt * 7)); p += c.lift; d = ray(p, want); c.d = d < c.d ? lerp(c.d, d, 1 - Math.exp(-dt * 24)) : lerp(c.d, d, 1 - Math.exp(-dt * 3.2)); if (c.d > d + .12) c.d = d + .12;
  const cp = Math.cos(p), x = m.p.x - sy * cp * c.d, z = m.p.z - cy * cp * c.d, y = Math.max(.3, 1.56 + Math.sin(p) * c.d), s = -side * Math.min(1, c.d / 2.4); camera.position.set(x, y, z); if (G.shake > 0) { G.shake -= dt; camera.position.x += rand(-.05, .05) * G.shake * 4; camera.position.y += rand(-.05, .05) * G.shake * 4; }
  camera.lookAt(m.p.x + cy * s, 1.56 - .12 * Math.min(1, c.d / 2), m.p.z - sy * s); const fov = tall ? 80 : 68; if (Math.abs(camera.fov - fov) > .05) { camera.fov = lerp(camera.fov, fov, 1 - Math.exp(-dt * 6)); camera.updateProjectionMatrix(); }
}
/* small flames with their glow, and the light of the moon that falls through the windows */""")
rep("(1 - Math.exp(-dt * 1.5 * Math.min(1, m.v / 6)))", "(1 - Math.exp(-dt * (HO ? 1.9 * Math.min(1, m.v / 2.2) : 1.5 * Math.min(1, m.v / 6))))")
rep("  const tall = innerWidth < innerHeight, want = (m.bat ? 7.6", "  if (HO) { houseCam(dt); return; }\n  const tall = innerWidth < innerHeight, want = (m.bat ? 7.6")
# ---- the player
rep("m.bat ? land() : takeOff(); }", "if (HO) say('Too narrow to fly', 'In here you have to walk.', 1.4); else m.bat ? land() : takeOff(); }")
rep("if (fast && mag > .5 && m.v > 4 && !m.air", "if (!HO && fast && mag > .5 && m.v > 4 && !m.air")
rep("step2(m, dx, dz, mag * (fast ? SPEED : WALKING), dt, 12);", "step2(m, dx, dz, mag * (HO ? fast ? 5.6 : 2.35 : fast ? SPEED : WALKING), dt, 12);")
# ---- drawing people
rep("if ((e.d || 0) > 120 || e.gone) continue; if (e.wing)", "if ((e.d || 0) > 120 || e.gone || HO && !HO.near(e.p)) continue; if (e.wing)")
rep("if (!e.wall) blob(e.p.x, e.leap", "if (!e.wall && !e.rest) blob(e.p.x, e.leap")
rep("  for (const b of flock) {", "  if (!HO) for (const b of flock) {")
rep("function drawMap() { const g", "function drawMap() { if (HO) { houseMap(); return; } const g")
rep("W.at = (x, z) => { const i", "W.near = p => { const i = W.at(p.x, p.z); return i < 0 || J.vis[W.room].includes(i); }; W.at = (x, z) => { const i")

# a bite over the furniture: in the leap the hero bends over a bed or a table, afterwards he stands where he was
rep("if (!e.bat) pushOut(e.p, HO ? .29 : .36);", "if (!e.bat && !(HO && (e.lunge || e.bite))) pushOut(e.p, HO ? .29 : .36);")
rep("if (q) { m.lunge = { e: q, t: .55 };", "if (q) { if (HO) m.from = HO.free(m.p.x, m.p.z) ? { x: m.p.x, z: m.p.z } : HO.spot(m.p.x, m.p.z); m.lunge = { e: q, t: .55 };")
rep("  else if (m.hop) { hopping(m, dt); return; }\n", "  else if (HO && m.from) { const b = m.from; if (HO.free(m.p.x, m.p.z)) m.from = null; else { const k = 1 - Math.exp(-15 * dt); m.p.x = lerp(m.p.x, b.x, k); m.p.z = lerp(m.p.z, b.z, k); m.vx = m.vz = m.v = 0; if (dist(b, m.p) < .05) { m.p.x = b.x; m.p.z = b.z; m.from = null; } } }\n  else if (m.hop) { hopping(m, dt); return; }\n")
