# open land: computer players pick up what lies on their way, and jump over the mountains now and then
p='/home/user/vampiregames/flight.html'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
rep("""  const w = highWay(b, [X, Z], dt); if (w) { [RG.x, RG.z] = w; RG.high = true; return RG; } [RG.x, RG.z] = wayTo(b, [X, Z], dt); return RG;
}
""", """  const w = highWay(b, [X, Z], dt); if (w) { [RG.x, RG.z] = w; RG.high = true; return RG; } if (landPick(b, X, Z, dt)) return RG; [RG.x, RG.z] = wayTo(b, [X, Z], dt); return RG;
}
function landPick(b, X, Z, dt) { // something to collect that lies almost on the way: a shield when one is needed, a blue wall when it has none
  if ((b.pickT = (b.pickT || 0) - dt) <= 0) {
    b.pickT = .3; b.pick = null; const D = Math.hypot(X - b.x, Z - b.z), fx = Math.sin(b.yaw), fz = Math.cos(b.yaw), sh = b.sh < 75, wall = !b.walls; let best = 1.12; // the way over there may be this much longer
    if (D > 45 && (sh || wall)) for (const it of ITEMS.list) { if (it.wait > 0 || it.high?.at[1] > groundH(it.x, it.z) + 5 || !(it.kind === 2 ? wall : sh)) continue; const dx = it.x - b.x, dz = it.z - b.z, d = Math.hypot(dx, dz); if (d < 6 || d > 85 || (dx * fx + dz * fz) / d < .6) continue; const k = (d + Math.hypot(X - it.x, Z - it.z)) / D; if (k < best + (it.kind === 2 ? .15 : 0) && FRONT.cross(b.x, b.z, it.x, it.z) < 0 && NAV.clear(b.x, b.z, it.x, it.z)) { best = k; b.pick = it; } }
  }
  const it = b.pick; if (!it || it.wait > 0) return false; const dx = it.x - b.x, dz = it.z - b.z; if (dx * Math.sin(b.yaw) + dz * Math.cos(b.yaw) < 1) { b.pick = null; return false; } RG.x = it.x; RG.z = it.z; return true;
}
""")
rep("Math.hypot(e[0] - gx, e[1] - gz) + r.b - r.a > d + 25) continue;", "Math.hypot(e[0] - gx, e[1] - gz) + r.b - r.a > d + (LAND ? 70 : 25)) continue;")
rep("if (SPLIT) r.tact = r.cut = r.dir = r.via = r.here = null; }", "if (SPLIT) r.tact = r.cut = r.dir = r.via = r.here = r.pick = null; }")
open(p,'w').write(s)
