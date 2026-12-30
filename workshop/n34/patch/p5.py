R='/home/user/vampiregames/'
f=R+'flight.html'; t=open(f).read()
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(c,a[:140]); t=t.replace(a,b)
rep("if (!q) return; k *= .4; }","if (!q) return; k *= .55; }")
# the direction to the target for the others: a version from before the ray shows balls there
rep("[x, y, z] = beamGun(r, p); beamOn(r, null, e); if (NET.role && NET.mq && GUN.out.length < 40) GUN.out.push([r.id, t ? t.id : null, x, z, y, p.yaw + e, v].map(","[x, y, z] = beamGun(r, p), q = t && posOf(t); beamOn(r, null, e); if (NET.role && NET.mq && GUN.out.length < 40) GUN.out.push([r.id, t ? t.id : null, x, z, y, p.yaw + e + (q ? clamp(wrapA(Math.atan2(q.x - x, q.z - z) - p.yaw), -.42, .42) : 0), v].map(")
open(f,'w').write(t)
