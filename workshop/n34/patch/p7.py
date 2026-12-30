# every kind of shot is made ready during the countdown, so that the first one does not stop the picture for a moment
R='/home/user/vampiregames/'
f=R+'flight.html'; t=open(f).read()
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(c,a[:140]); t=t.replace(a,b)
rep("for (const r of RACE.list) r.beam = null; GUN.tap = false; lasersDraw();","for (const r of RACE.list) r.beam = null; GUN.tap = false; GUN.warm = 4; lasersDraw();")
rep("end() { o.count = n; o.visible = n > 0;","end(warm) { o.count = n; o.visible = n > 0 || warm;")
rep("  RAY.end();\n","  const warm = GUN.warm > 0; if (warm) GUN.warm--; RAY.end(warm); // warm: at the beginning everything is drawn once with nothing in it; so the graphics chip is ready for the first shot\n")
rep("m.count = s.n * (m.userData.per || 1); m.visible = s.n > 0;","m.count = s.n * (m.userData.per || 1); m.visible = s.n > 0 || warm;")
rep("{ const f = GUN.flashes[i]; s.visible = !!f; if (!f) return;","{ const f = GUN.flashes[i]; s.visible = !!f; if (!f) { if (warm && !i) { s.visible = true; s.material.opacity = 0; } return; }")
open(f,'w').write(t)
