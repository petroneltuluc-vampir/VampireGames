# open land: a better driver (bends it can really drive, brakes early enough), and ramps that lie ahead
p='/home/user/vampiregames/flight.html'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
rep("""// ================================================================ the computer players where there are two halves
// How they see the world.""", """// On open land with two halves they look along the bends that they can really drive, not along straight lines, and they brake early enough. Returns where to steer; b.most: how fast it may be
const TURNS = [0, .22, -.22, .5, -.5, .85, -.85, 1.3, -1.3, 2, -2, 2.9, -2.9];
function bendWay(b, x, z, dt) {
  if ((b.feelT = (b.feelT || 0) - dt) <= 0) {
    b.feelT = .1; const v = Math.max(b.v, 13), D = Math.hypot(x - b.x, z - b.z), want = wrapA(Math.atan2(x - b.x, z - b.z) - b.yaw), far = clamp(v * 1.3, 26, 52), turn = 3 * 1.85 * (1.15 - .3 * v / MAXV) / v, need = Math.min(far, v * v / 44 + 5); let bs = -1e9; // need: how much room it takes to stop
    const feel = o => {
      let X = b.x, Z = b.z, y = b.yaw, left = o, c = 0, e = D; for (let d = 3; d <= far; d += 3) { if (d > v * .12) { const q = clamp(left, -turn, turn); y += q; left -= q; } const x0 = X, z0 = Z; X += Math.sin(y) * 3; Z += Math.cos(y) * 3; if (collide(X, Z, 1.6) < 0 || WALLS.length && WALLS.some(w => crossWall(w, x0, z0, X, Z, b.y, 1.8) >= 0 && sees(b, w, d))) break; c = d; e = Math.hypot(x - X, z - Z); if (e < 4) { c = far; break; } }
      const s = D - e + c * .6 - Math.max(0, need - c) * 4 - Math.abs(o - (b.way || 0)) * 3; if (s > bs) { bs = s; b.way = o; b.free = c; }
    }; feel(want); for (const o of TURNS) feel(o); const a = Math.abs(want);
    b.most = Math.max(9, Math.min(b.free < far ? Math.sqrt(44 * Math.max(2, b.free - 3)) : 99, a > .35 ? .92 * D / Math.sin(Math.min(a, 1.57)) : 99));
  }
  return b.way;
}
// ================================================================ the computer players where there are two halves
// How they see the world.""")
rep("  if ((b.highT = (b.highT ?? 2) - dt) > 0 || b.air) return null; b.highT = .4;\n  const d = Math.hypot(gx - b.x, gz - b.z); if (d < 150) return null;\n", """  if ((b.highT = (b.highT ?? 2) - dt) > 0 || b.air) return null; b.highT = .4;
  const d = Math.hypot(gx - b.x, gz - b.z); if (d < (LAND ? 120 : 150)) return null;
  if (LAND) { // a ramp of the road that begins ahead: every second time they take it, if it is no long way around
    for (const r of ROUTES) { const [x, z] = r.f(r.a), [tx, tz] = dirOf(r.f, r.a), dx = x - b.x, dz = z - b.z, a = dx * tx + dz * tz, e = r.f(r.b); if (a < 10 || a > 70 || Math.abs(dz * tx - dx * tz) > a * .5 + 3 || Math.sin(b.yaw) * tx + Math.cos(b.yaw) * tz < .5 || Math.hypot(e[0] - gx, e[1] - gz) + r.b - r.a + a > d + 90) continue; if (Math.random() < .5) { b.highT = 7; return null; } b.route = { r, f: r.f, s: r.a - Math.round(a) }; return r.f(b.route.s + 8); }
    return null;
  }
""")
rep("Math.hypot(e[0] - gx, e[1] - gz) + r.b - r.a > d + (LAND ? 70 : 25)) continue;", "Math.hypot(e[0] - gx, e[1] - gz) + r.b - r.a > d + 25) continue;")
rep("  const w = highWay(b, [X, Z], dt); if (w) { [RG.x, RG.z] = w; RG.high = true; return RG; } if (landPick", "  const w = highWay(b, [X, Z], dt); if (w) { [RG.x, RG.z] = w; RG.high = b.route.s > b.route.r.a - 26; return RG; } if (landPick")
rep("  else if (g.near) { if (!slow && !g.high) [ang, danger] = freeWay(b, ang, dt);", "  else if (g.near) { if (!slow && !g.high) { if (LAND) ang = bendWay(b, g.x, g.z, dt); else [ang, danger] = freeWay(b, ang, dt); }")
rep("if (g.high) v = Math.max(v, 33); }", "if (g.high) v = Math.max(v, 33); else if (LAND && !slow) v = Math.min(v, b.most); }")
rep("window.__FLIGHT = { LAND,", "window.__FLIGHT = { bendWay, landTo, highWay, RG, LAND,")
open(p,'w').write(s)
