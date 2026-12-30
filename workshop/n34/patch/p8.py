# the violet shield of the canyon: every line is checked against it, not only single points. Before, a fast shot could jump over it
R='/home/user/vampiregames/'
def edit(name, pairs):
    f=R+name; t=open(f).read()
    for a,b in pairs:
        c=t.count(a); assert c==1,(name,c,a[:140]); t=t.replace(a,b)
    open(f,'w').write(t)
edit('racing/canyon.js',[
("  // the nets of the shields: for every side of every half a surface",
"""  // Does the straight line from (x0, z0) to (x1, z1) at the height y lead through a shield? How far along, 0 to 1, or -1. It feels its way forward by the distance that is still free, so nothing is fast enough to jump over a shield
  function cross(x0, z0, x1, z1, y) {
    const dx = x1 - x0, dz = z1 - z0, l = Math.hypot(dx, dz); if (!flag || !l) return -1;
    if (!PASS.some(p => { const k = clamp(((X[p.s] - x0) * dx + (Z[p.s] - z0) * dz) / (l * l), 0, 1); return Math.hypot(x0 + dx * k - X[p.s], z0 + dz * k - Z[p.s]) < 45; })) return -1;
    for (let a = 0; a <= l;) { const { s, w, far } = loc(x0 + dx * a / l, z0 + dz * a / l), g = far ? 1 : shieldGap(s, w); if (g < .03 && y < floor(s, w) + TOP) return a / l; a += Math.max(.2, g * .85); }
    return -1;
  }
  // the nets of the shields: for every side of every half a surface"""),
("shieldGap, shield, shieldNets,","shieldGap, shield, cross, shieldNets,"),
])
edit('flight.html',[
("""const frontCross = (x0, z0, x1, z1, y) => { const t = FRONT.cross(x0, z0, x1, z1); return t >= 0 && y < groundH(x0 + (x1 - x0) * t, z0 + (z1 - z0) * t) + FRONT.top ? t : -1; }; // the violet shield on open land. How far along, 0 to 1, or -1""",
"""const frontCross = (x0, z0, x1, z1, y) => { if (RING) return CY.cross(x0, z0, x1, z1, y); const t = FRONT.cross(x0, z0, x1, z1); return t >= 0 && y < groundH(x0 + (x1 - x0) * t, z0 + (z1 - z0) * t) + FRONT.top ? t : -1; }; // the violet shield between the halves. How far along, 0 to 1, or -1"""),
("|| LAND && frontCross(x0, z0, x1, z1, y) >= 0; // no shot gets through","|| SPLIT && frontCross(x0, z0, x1, z1, y) >= 0; // no shot gets through"),
("  if (LAND) { const k = frontCross(x, z, x + fx * len, z + fz * len, y);","  if (SPLIT) { const k = frontCross(x, z, x + fx * len, z + fz * len, y);"),
])
