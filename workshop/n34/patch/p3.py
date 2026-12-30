# the small pulses behind a big one also reach the end of the ray, they do not vanish with the big one
R='/home/user/vampiregames/'
f=R+'flight.html'; t=open(f).read()
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(c,a[:140]); t=t.replace(a,b)
rep("LASER, BEAM, BEAM_MESH, lasersStep","LASER, BEAM, RAY, lasersStep")
rep("const q = b.pulses[i], a = q.a; q.a += LASER.speed * dt; q.t += dt; if (q.a < len) continue; b.pulses.splice(i, 1); if (a > len + 4 || !hit && !wall) continue; // somebody crossed the ray behind this pulse, or it is lost in the distance\n",
    "const q = b.pulses[i], a = q.a; q.a += LASER.speed * dt; if (q.a < len) continue; if (q.a > len + LASER.speed * LASER.gap) b.pulses.splice(i, 1); if (q.done) continue; q.done = true; if (a > len + 4 || !hit && !wall) continue; // somebody crossed the ray behind this pulse, or it is lost in the distance\n")
rep("b.pulses.push({ a: 0, t: 0 });","b.pulses.push({ a: 0 });")
open(f,'w').write(t)
