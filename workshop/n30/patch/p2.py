# corner rule only for real contacts (not for the soft turning before a trunk is reached), and the nooks are looked for when everything stands
F='/home/user/vampiregames/flight.html'; s=open(F).read()
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
s=sub(s,"""  for (const L of COLL.values()) for (const c of L) if (CY.free(c[0], c[1]) - c[2] < 3.5) NOOKS.push(c);
""","")
s=sub(s,"""const NOOKS = []; // towers and boulders of the canyon that stand so close to the rock that nobody fits through between them
""","")
s=sub(s,"""// Brushing against a tree does not hurt: the bike is led around it.""","""// towers and boulders of the canyon that stand so close to the rock that nobody fits through between them
const NOOKS = CANYON ? [...COLL.values()].flat().filter(c => CY.free(c[0], c[1]) - c[2] < 3.5) : [];
// Brushing against a tree does not hurt: the bike is led around it.""")
s=sub(s,"if (into > 0 && !(CANYON && o.nook === t)) along(o, nx, nz, 4.2 * dt, .1);","if (into > 0 && !(o.nook === t || gap >= 1.05 && cornered(o))) along(o, nx, nz, 4.2 * dt, .1, gap < 1.05);")
s=sub(s,"""function along(o, nx, nz, most, out) {
  const now = o.t, a = Math.abs(now - o.at) < .15, b = Math.abs(now - o.bt) < .15, like = (x, z) => x * nx + z * nz > .8; let want;
  if (a && !like(o.ax, o.az)) { o.bx = o.ax; o.bz = o.az; o.bt = o.at; } else if (!a) o.bt = b ? o.bt : null;
  o.ax = nx; o.az = nz; o.at = now;
  if (o.bt != null && Math.abs(now - o.bt) < .15 && !like(o.bx, o.bz)) {
""","""function along(o, nx, nz, most, out, touch = true) {
  const now = o.t, fresh = t => Math.abs(now - t) < .15, other = (x, z) => x * nx + z * nz < .8; let want;
  if (touch) { if (fresh(o.at) && other(o.ax, o.az)) { o.bx = o.ax; o.bz = o.az; o.bt = o.at; } o.ax = nx; o.az = nz; o.at = now; }
  if (touch && fresh(o.bt) && other(o.bx, o.bz)) {
""")
open(F,'w').write(s); print('ok')
