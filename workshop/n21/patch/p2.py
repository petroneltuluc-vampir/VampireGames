import sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:110]); sys.exit(1)
    s=s.replace(a,b)
rep("for (const g of GATES) if (idx > g.i - 16 && idx < g.i + 24) return true;","for (const g of GATES) if (idx > g.i - 26 && idx < g.i + 24) return true;")
# a place on the way: on the course, or the same share of a shortcut
rep("  WAY.off = Math.sqrt(bd); return best;\n}\n","""  WAY.off = Math.sqrt(bd); return best;
}
// the middle of the way at this metre of the course: [x, z, direction]. C: a shortcut, if somebody takes it
function wayAt(i, C) {
  i = clamp(i, 0, NP - 1); const l = i % LOOP; if (!C || l <= C.a || l >= C.b) return [PATH_X[i], PATH_Z[i], PATH_TX[i], PATH_TZ[i]];
  const j = clamp(Math.round((l - C.a) * C.n / (C.b - C.a)), 1, C.n - 1), a = C.P[j - 1], b = C.P[j + 1], q = Math.hypot(b[0] - a[0], b[1] - a[1]); return [...C.P[j], (b[0] - a[0]) / q, (b[1] - a[1]) / q];
}
""")
rep("function placeAt(i, speed, lat = 0) {\n  i = clamp(i, 0, NP - 1);\n  S.x = PATH_X[i] - PATH_TZ[i] * lat; S.z = PATH_Z[i] + PATH_TX[i] * lat; S.yaw = Math.atan2(PATH_TX[i], PATH_TZ[i]); S.v = speed; S.idx = i; S.bank = 0;","function placeAt(i, speed, lat = 0, C = null) {\n  i = clamp(i, 0, NP - 1); const [x, z, tx, tz] = wayAt(i, C);\n  S.x = x - tz * lat; S.z = z + tx * lat; S.yaw = Math.atan2(tx, tz); S.v = speed; S.idx = i; S.bank = 0;")
rep("placeAt(Math.max(0, S.idx - 12), 14); S.state = 'fly';","placeAt(Math.max(0, S.idx - 12), 14, 0, S.cut); S.state = 'fly';")
rep("  S.idx = nearestIdx(S.x, S.z, S.idx);\n","  S.idx = nearestIdx(S.x, S.z, S.idx); S.cut = WAY.cut;\n")
# computer players
rep("if (b.crashT <= 0) { const i = Math.max(0, b.idx - 12); b.x = PATH_X[i]; b.z = PATH_Z[i]; b.yaw = Math.atan2(PATH_TX[i], PATH_TZ[i]); b.idx = i; b.v = 14;","if (b.crashT <= 0) { const i = Math.max(0, b.idx - 12), [x, z, tx, tz] = wayAt(i, b.cut); b.x = x; b.z = z; b.yaw = Math.atan2(tx, tz); b.idx = i; b.v = 14;")
rep("""  const look = Math.min(b.idx + 12 + Math.round(b.v * .45), NP - 1);
  let tx = PATH_X[look] - PATH_TZ[look] * b.lane, tz = PATH_Z[look] + PATH_TX[look] * b.lane;
""","""  if (!CTF) cutChoice(b); const [px, pz, dx, dz] = wayAt(b.idx + 12 + Math.round(b.v * .45), b.cut), lane = b.lane * (b.cut ? .5 : 1); let tx = px - dz * lane, tz = pz + dx * lane;
""")
rep("  let avoid = 0, danger = 0; const see = CTF ? 40 : 28;\n","  let avoid = 0, danger = 0; const see = CTF ? 40 : 28, arc = CTF ? 0 : b.steer * .75 / Math.max(b.v, 14); // arc: in a bend it does not fly straight on\n")
rep("const lr = dx * -fz + dz * fx, clear = rr + (CTF ? 2.1 : 1.5);   // lr > 0: the obstacle is on the right","const lr = dx * -fz + dz * fx - arc * f * f, clear = rr + (CTF ? 2.1 : 1.5);   // lr > 0: the obstacle is on the right")
rep("  if (Math.hypot(b.x - PATH_X[b.idx], b.z - PATH_Z[b.idx]) > 75) { const i","  if (off > 75) { const i")
rep("const prev = b.idx; b.idx = nearestIdx(b.x, b.z, b.idx);\n","const prev = b.idx; b.idx = nearestIdx(b.x, b.z, b.idx); const off = WAY.off;\n")
rep("const simulateBots = () => !NET.role || NET.role === 'host';\n","""const simulateBots = () => !NET.role || NET.role === 'host';
function cutChoice(b) { // does a computer player take the next shortcut?
  const l = b.idx % LOOP; if (b.cut) { if (l > b.cut.b || l < b.cut.a - 80) b.cut = null; return; }
  for (const C of CUTS) { const key = b.idx - l + C.a; if (l < C.a - 70 || l > C.a - 15 || b.cutKey === key) continue; b.cutKey = key; if (Math.random() < .2 + .25 * b.skill) b.cut = C; }
}
""")
open(F,'w',encoding='utf-8').write(s); print('ok')
