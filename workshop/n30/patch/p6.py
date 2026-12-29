# in a corner a vehicle keeps turning to one side: the one its driver steers to, or the shorter one
F='/home/user/vampiregames/flight.html'; s=open(F).read()
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
s=sub(s,"along(o, nx, nz, 7 * dt, .15); o.v = Math.max(9","along(o, nx, nz, dt, 7, .15); o.v = Math.max(9")
s=sub(s,"along(o, nx, nz, 4.2 * dt, .1, gap < 1.05);","along(o, nx, nz, dt, 4.2, .1, gap < 1.05);")
a=s.index("// What a vehicle touches turns it along itself."); b=s.index("const cornered = o =>",a)
s=s[:a]+"""// What a vehicle touches turns it along itself. Two things at the same moment are a corner: each of them alone would turn it towards the other one, for ever. There it turns to the open side.
// o.ax, o.az, o.at: the last thing it touched (the way that leads off it) and when; o.bx, o.bz, o.bt: the one before; o.corner: when it was last between two; o.cside: which way round it turns there
function along(o, nx, nz, dt, rate, out, touch = true) {
  const now = o.t, fresh = t => Math.abs(now - t) < .15, other = (x, z) => x * nx + z * nz < .75;
  if (touch) { if (fresh(o.at) && other(o.ax, o.az)) { o.bx = o.ax; o.bz = o.az; o.bt = o.at; } o.ax = nx; o.az = nz; o.at = now; }
  if (touch && fresh(o.bt) && other(o.bx, o.bz)) {
    let mx = nx + o.bx, mz = nz + o.bz; if (Math.hypot(mx, mz) < .3) { const room = k => collide(o.x - nz * k, o.z + nx * k, 0), k = room(5) > room(-5) ? 1 : -1; mx = -nz * k; mz = nx * k; } // between two parallel walls: to where there is more room
    const a = wrapA0(Math.atan2(mx, mz) - o.yaw), st = o === S ? IN.steer : o.steer || 0; if (!cornered(o)) o.cside = Math.abs(st) > .3 ? -Math.sign(st) : a < 0 ? -1 : 1; // it keeps to one side: the one its driver steers to, or the shorter one
    o.corner = now; o.yaw += Math.abs(a) > 2 ? o.cside * 7 * dt : clamp(a, -7 * dt, 7 * dt); return;
  }
  const s = Math.sin(o.yaw) * -nz + Math.cos(o.yaw) * nx >= 0 ? 1 : -1; o.yaw += clamp(wrapA0(Math.atan2(-nz * s + nx * out, nx * s + nz * out) - o.yaw), -rate * dt, rate * dt);
}
"""+s[b:]
open(F,'w').write(s); print('ok')
