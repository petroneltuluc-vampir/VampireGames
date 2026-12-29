# one simple rule instead of the corners: whoever touches things without a break keeps turning the same way round
F='/home/user/vampiregames/flight.html'; s=open(F).read()
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
a=s.index("// What a vehicle touches turns it along itself."); b=s.index("// a hollow ship or trunk, or the pass through a mountain",a)
s=s[:a]+"""// What a vehicle touches turns it along itself. As long as it touches things without a break and still points at them, it keeps turning the same way round: in a corner, or between two things that stand close together,
// one of them would turn it to the left and the other one to the right, and it would never get out. o.at: the last touch, o.cside: which way round, o.corner: when it last had to keep to that
function along(o, nx, nz, dt, rate, out, touch = true) {
  const fx = Math.sin(o.yaw), fz = Math.cos(o.yaw), into = -(fx * nx + fz * nz), s = fx * -nz + fz * nx >= 0 ? 1 : -1, busy = Math.abs(o.t - o.at) < .15; let a = wrapA0(Math.atan2(-nz * s + nx * out, nx * s + nz * out) - o.yaw);
  if (busy && into > .3 && a * o.cside < 0) { if (!touch) return; o.corner = o.t; rate = 7; a = o.cside * 3; }
  else if (!busy && into > .9) { const st = o === S ? IN.steer : o.steer || 0; if (Math.abs(st) > .3) a = -Math.sign(st) * 3; } // head-on: to the side its driver steers to
  if (touch) { o.at = o.t; o.cside = a < 0 ? -1 : 1; }
  o.yaw += clamp(a, -rate * dt, rate * dt);
}
const cornered = o => Math.abs(o.t - o.corner) < .3;
"""+s[b:]
s=sub(s,"o.v * dt * 1.3 + .1), dt, false);","o.v * dt * 1.3 + .1), dt);")
s=sub(s,"const slide = (o, nx, nz, k, dt, touch = true) => {","const slide = (o, nx, nz, k, dt) => {")
s=sub(s,"along(o, nx, nz, dt, 7, .15, touch); o.v","along(o, nx, nz, dt, 7, .15); o.v")
open(F,'w').write(s); print('ok')
