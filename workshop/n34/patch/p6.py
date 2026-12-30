# after the button is let go, the rest of the cube's ray flies on freely, it does not turn with the vehicle any more
R='/home/user/vampiregames/'
f=R+'flight.html'; t=open(f).read()
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(c,a[:140]); t=t.replace(a,b)
rep("tail: 0, lit: false, pulses: [] }; if (!b.lit) { b.len = b.wait = 0; b.off = clamp(err, -.2, .2); } if (b.t <= 0) b.age = 0;",
    "tail: 0, lit: false, free: null, pulses: [] }; if (!b.lit) { b.len = b.wait = 0; b.off = clamp(err, -.2, .2); } if (b.t <= 0) b.age = 0;\n  if (b.free) { const p = posOf(r), [x, , z] = beamGun(r, p), m = (x - b.free[0]) * Math.sin(p.yaw) + (z - b.free[2]) * Math.cos(p.yaw); for (const q of b.pulses) q.a -= m; b.free = null; } // the pulses that still fly belong to the new ray")
rep("{ b.t = 0; b.lit = false; b.pulses.length = 0; return; }\n  if (b.t > 0) b.tail = 0; else if (!pulses || (b.tail += (b.pulses.length ? LASER.speed : BEAM.speed) * dt) > b.len) { b.lit = false; b.pulses.length = 0; return; } // when the button is let go, the rest of the ray with its last pulses still flies on\n  let [x, y, z] = beamGun(r, posOf(r)); const p = posOf(r), own = ownBike(r); if (wallStops(p.x, p.z, x, z, y)) { x = p.x; z = p.z; } // the nose is already through a shield wall: the ray is not\n",
    "{ b.t = 0; b.lit = false; b.free = null; b.pulses.length = 0; return; }\n  const p = posOf(r), own = ownBike(r); if (b.t > 0) b.tail = 0; else { if (pulses) b.free ||= [...beamGun(r, p), p.yaw, LASER.speed + (p.v || 0)]; if (!pulses || (b.tail += b.free[4] * dt) > b.len) { b.lit = false; b.free = null; b.pulses.length = 0; return; } } // when the button is let go, the rest of the ray with its last pulses flies on by itself\n  let [x, y, z, yaw = p.yaw, speed = LASER.speed] = b.free || beamGun(r, p); if (!b.free && wallStops(p.x, p.z, x, z, y)) { x = p.x; z = p.z; } // the nose is already through a shield wall: the ray is not\n")
rep("want += clamp(wrapA(Math.atan2(q.x - x, q.z - z) - p.yaw), -.42, .42); dy = clamp((q.y + .3 - y) / Math.max(4, d), -.5, .5); }","want += clamp(wrapA(Math.atan2(q.x - x, q.z - z) - yaw), -.42, .42); dy = clamp((q.y + .3 - y) / Math.max(4, d), -.5, .5); }")
rep("const fx = Math.sin(p.yaw + b.off), fz = Math.cos(p.yaw + b.off), max","const fx = Math.sin(yaw + b.off), fz = Math.cos(yaw + b.off), max")
rep("a = q.a; q.a += LASER.speed * dt; if (q.a < len) continue;","a = q.a; q.a += speed * dt; if (q.a < len) continue;")
rep("let x, y, z; if (V?.body) {","let x, y, z; if (b.free) [x, y, z] = b.free; else if (V?.body) {")
open(f,'w').write(t)
