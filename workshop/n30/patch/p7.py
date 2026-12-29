# the hollow joins the rock with all things close to it, not only with the nearest one
F='/home/user/vampiregames/flight.html'; s=open(F).read()
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
a=s.index("// A tower or a boulder close to the rock: the two count as one"); b=s.index("function deckStep(o, dt) {",a)
s=s[:a]+"""// Towers and boulders close to the rock count as one with it, with wide round hollows between them, so that everybody is led around and nobody into the gap. o.nook: led by one just now
const HOLLOW = 8;
function nookStep(o, dt) {
  o.nook = false; let h = null, d = 0, nx = 0, nz = 0, one = false; // d: how far it still is to the joined surface; nx, nz: the way that leads off it; one: there is a hollow here
  for (const c of NOOKS) {
    if (c[4] < o.y - 1.6) continue; const x = o.x - c[0], z = o.z - c[1], l = Math.hypot(x, z) || 1, b = l - c[2] - 1.05; if (b > HOLLOW) continue;
    if (!h) { h = CY.wall(o.x, o.z, o.y, 1.5 + HOLLOW); if (!h) return; d = HOLLOW - h.k; nx = h.nx; nz = h.nz; }
    const f = clamp(.5 + .5 * (b - d) / HOLLOW, 0, 1); d = b + (d - b) * f - HOLLOW * f * (1 - f); nx = x / l * (1 - f) + nx * f; nz = z / l * (1 - f) + nz * f; if (f > 0 && f < 1) one = true;
  }
  if (!one || d >= 0) return; let m = Math.hypot(nx, nz);
  if (m < .2) { const t = nearSolid(o.x, o.z, o.y)[0], s = t && (o.x - t[0]) * -h.nz + (o.z - t[1]) * h.nx < 0 ? -1 : 1; nx = -h.nz * s; nz = h.nx * s; m = 1; } // in the middle of a gap: along the rock, away from the thing
  o.nook = true; slide(o, nx / m, nz / m, Math.min(-d / Math.max(m, .3), o.v * dt * 1.3 + .1), dt, false);
}
"""+s[b:]
s=sub(s,"const slide = (o, nx, nz, k, dt) => {","const slide = (o, nx, nz, k, dt, touch = true) => {")
s=sub(s,"along(o, nx, nz, dt, 7, .15); o.v = Math.max(9","along(o, nx, nz, dt, 7, .15, touch); o.v = Math.max(9")
s=sub(s,"filter(c => CY.free(c[0], c[1]) - c[2] < 3.5) : [];","filter(c => CY.free(c[0], c[1]) - c[2] < 3.5) : []; for (const c of NOOKS) c.nook = true;")
s=sub(s,"if (into > 0 && !(o.nook === t || gap >= 1.05 && cornered(o)))","if (into > 0 && !(o.nook && t.nook || gap >= 1.05 && cornered(o)))")
open(F,'w').write(s); print('ok')
