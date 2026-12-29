# 1.131: nobody gets stuck any more. (1) things that stand too close to the rock are one smooth wall with it, (2) two contacts at once turn a vehicle to the open side, (3) whoever does not get away from a place is set free
import sys
F='/home/user/vampiregames/flight.html'; C='/home/user/vampiregames/racing/canyon.js'
s=open(F).read(); c=open(C).read()
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
# ---- the race canyon: of an island, a cliff and the wall, the nearest one counts, not always the island
c=sub(c,"""    const g = r - finGap(s, w); if (g > 0) { const a = FIN.s, b = FIN.w; PUSH.nx = a * tx - b * tz; PUSH.nz = a * tz + b * tx; PUSH.k = g; return PUSH; }
    const e = w < 0 ? 0 : 1, sg = e ? 1 : -1, k = Math.abs(w) - wallAt(s, e, y) + r; if (k <= 0) return null;""",
"""    const e = w < 0 ? 0 : 1, sg = e ? 1 : -1, k = Math.abs(w) - wallAt(s, e, y) + r, g = r - finGap(s, w); if (g > 0 && g >= k) { const a = FIN.s, b = FIN.w; PUSH.nx = a * tx - b * tz; PUSH.nz = a * tz + b * tx; PUSH.k = g; return PUSH; }
    if (k <= 0) return null;""")
# ---- which things stand so close to the rock that nobody fits through
s=sub(s,"""  for (const t of CY.towers) collAdd(t.x, t.z, t.r, t.h);
""","""  for (const t of CY.towers) collAdd(t.x, t.z, t.r, t.h);
  for (const L of COLL.values()) for (const c of L) if (CY.free(c[0], c[1]) - c[2] < 3.5) NOOKS.push(c);
""")
s=sub(s,"""const COLL = new Map(); // collision grid, 8 m cells
""","""const COLL = new Map(); // collision grid, 8 m cells
const NOOKS = []; // towers and boulders of the canyon that stand so close to the rock that nobody fits through between them
""")
# ---- corners
old=s[s.index("const slide = (o, nx, nz, k, dt) =>"):]; old=old[:old.index("\n")]
new="""const slide = (o, nx, nz, k, dt) => { const fx = Math.sin(o.yaw), fz = Math.cos(o.yaw), into = -(fx * nx + fz * nz); o.x += nx * k; o.z += nz * k; if (into <= 0) return 0; along(o, nx, nz, 7 * dt, .15); o.v = Math.max(9, o.v * Math.exp(-dt * 3 * into)); return into; };
// What a vehicle touches turns it along itself. Two things at the same moment are a corner: each of them alone would turn it towards the other one, for ever. There it turns to the open side.
// o.ax, o.az, o.at: the last thing it touched (the way that leads off it) and when; o.bx, o.bz, o.bt: the one before; o.corner: when it was last between two
function along(o, nx, nz, most, out) {
  const now = o.t, a = Math.abs(now - o.at) < .15, b = Math.abs(now - o.bt) < .15, like = (x, z) => x * nx + z * nz > .8; let want;
  if (a && !like(o.ax, o.az)) { o.bx = o.ax; o.bz = o.az; o.bt = o.at; } else if (!a) o.bt = b ? o.bt : null;
  o.ax = nx; o.az = nz; o.at = now;
  if (o.bt != null && Math.abs(now - o.bt) < .15 && !like(o.bx, o.bz)) {
    let mx = nx + o.bx, mz = nz + o.bz; if (Math.hypot(mx, mz) < .3) { const room = k => collide(o.x - nz * k, o.z + nx * k, 0), k = room(5) > room(-5) ? 1 : -1; mx = -nz * k; mz = nx * k; } // between two parallel walls: to where there is more room
    want = Math.atan2(mx, mz); o.corner = now;
  } else { const s = Math.sin(o.yaw) * -nz + Math.cos(o.yaw) * nx >= 0 ? 1 : -1; want = Math.atan2(-nz * s + nx * out, nx * s + nz * out); }
  o.yaw += clamp(wrapA0(want - o.yaw), -most, most);
}
const cornered = o => Math.abs(o.t - o.corner) < .3;"""
s=sub(s,old,new)
# ---- the rock of the canyon
s=sub(s,"""function rockStep(o, dt) { // rock leads a vehicle along; only straight into it, and fast, it is a crash
  const h = CY.wall(o.x, o.z, o.y, 1.5); if (!h) return 0; const { nx, nz, k } = h;
  if (-(Math.sin(o.yaw) * nx + Math.cos(o.yaw) * nz) > .84 && o.v > 25 && !(o.invuln > 0) && !(CTF && o.air)) o.ram = true; // who falls from a table mountain against the wall behind the canyon only slides down
""","""function rockStep(o, dt) { // rock leads a vehicle along; only straight into it, and fast, it is a crash
  nookStep(o, dt); const h = CY.wall(o.x, o.z, o.y, 1.5); if (!h) return 0; const { nx, nz, k } = h;
  if (-(Math.sin(o.yaw) * nx + Math.cos(o.yaw) * nz) > .84 && o.v > 25 && !(o.invuln > 0) && !(CTF && o.air) && !cornered(o)) o.ram = true; // who falls from a table mountain against the wall behind the canyon only slides down
""")
s=sub(s,"""function deckStep(o, dt) {
""","""// A tower or a boulder close to the rock: the two count as one, with a wide round hollow between them, so that everybody is led around and nobody into the gap. o.nook: the thing that leads just now
const HOLLOW = 8;
function nookStep(o, dt) {
  o.nook = null; let t = null, gap = HOLLOW + 1.05; for (const c of NOOKS) { if (c[4] < o.y - 1.6) continue; const d = Math.hypot(c[0] - o.x, c[1] - o.z) - c[2]; if (d < gap) { gap = d; t = c; } } if (!t) return;
  const h = CY.wall(o.x, o.z, o.y, 1.5 + HOLLOW); if (!h) return; const a = HOLLOW - h.k, b = gap - 1.05, f = .5 + .5 * (b - a) / HOLLOW; if (f <= 0 || f >= 1) return; // a, b: how far it still is to the rock and to the thing
  const deep = HOLLOW * f * (1 - f) - a * f - b * (1 - f); if (deep <= 0) return; const l = Math.hypot(o.x - t[0], o.z - t[1]) || 1; let mx = h.nx * f + (o.x - t[0]) / l * (1 - f), mz = h.nz * f + (o.z - t[1]) / l * (1 - f), m = Math.hypot(mx, mz);
  if (m < .2) { const s = (o.x - t[0]) * -h.nz + (o.z - t[1]) * h.nx >= 0 ? 1 : -1; mx = -h.nz * s; mz = h.nx * s; m = 1; } // in the middle of the gap: along the rock, away from the thing
  o.nook = t; slide(o, mx / m, mz / m, Math.min(deep / Math.max(m, .3), o.v * dt * 1.3 + .1), dt);
}
function deckStep(o, dt) {
""")
s=sub(s,"""k = side; }
    o.x += nx * k; o.z += nz * k; const into = -(fx * nx + fz * nz); if (into <= 0) return 0; const s = fx * -nz + fz * nx >= 0 ? 1 : -1, want = Math.atan2(-nz * s + nx * .15, nx * s + nz * .15); o.yaw += clamp(wrapA(want - o.yaw), -7 * dt, 7 * dt); o.v = Math.max(9, o.v * Math.exp(-dt * 3 * into)); return into;
  }""","""k = side; }
    return slide(o, nx, nz, k, dt);
  }""")
# ---- trunks, boulders, towers
s=sub(s,"into = -(fx * nx + fz * nz); if (into > .86) return 0; // straight at it\n  if (into > 0) { const s = fx * -nz + fz * nx >= 0 ? 1 : -1, want = Math.atan2(-nz * s + nx * .1, nx * s + nz * .1); o.yaw += clamp(wrapA(want - o.yaw), -4.2 * dt, 4.2 * dt); }",
"into = -(fx * nx + fz * nz); if (into > .86 && !cornered(o)) return 0; // straight at it\n  if (into > 0 && !(CANYON && o.nook === t)) along(o, nx, nz, 4.2 * dt, .1);")
open(F,'w').write(s); open(C,'w').write(c); print('ok')
