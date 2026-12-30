F='/home/user/vampiregames/flight.html'; t=open(F,encoding='utf-8').read()
def one(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
i=t.index("  if (!o.fed) o.fedT = 0; else if"); j=t.index("const canHit = r => {",i)
t=t[:i]+"""  if (!o.fed) o.fedT = 0; else { r.feed = Math.max(r.feed || 0, .1); if ((o.fedT += dt) >= GUARD.every) { o.fedT -= GUARD.every; o.hp = Math.min(FULL, o.hp + GUARD.fill); } }
}
function feedLight(r, dt) { // a stream of light from the crystals on the closest post to the vehicle, which glows in time with it
  r.feed -= dt; if ((r.feedT = (r.feedT || 0) - dt) > 0) return; r.feedT = .07; const p = posOf(r); if (Math.hypot(p.x - S.x, p.z - S.z) > 120) return;
  let x = 0, z = 0, bd = 1e9; for (const P of CY.passes) if (Math.abs(ringOff(p.idx, P.s)) < 60) for (const e of [-1, 1]) { const q = CY.point(P.s, e * (P.half + .75)), d = Math.hypot(q[0] - p.x, q[1] - p.z); if (d < bd) { bd = d; [x, z] = q; } } if (bd > 60) return;
  const y = groundH(x, z) + 6.8, t = .6; if (GUN.sparks.length < 130) GUN.sparks.push({ x, y, z, vx: (p.x - x) / t, vy: (p.y + .4 - y) / t + 8 * t, vz: (p.z - z) / t, life: t, col: GUARD.col, big: 2.4 });
  if ((r.feedN = (r.feedN || 0) + 1) % 7 === 0) { flash(p.x, p.y + .4, p.z, GUARD.col, 5, .5); flash(x, y, z, GUARD.col, 5, .5); }
}
"""+t[j:]
one("gM.compose(gP, gQ, gS.set(k, k, k * 1.8)); spark.setMatrixAt(i, gM);","gM.compose(gP, gQ, gS.set(k, k, k * 1.8)); if (s.big) gM.scale(gS.setScalar(s.big)); spark.setMatrixAt(i, gM);")
one("d[12] - r.hp < 12) feedLight(r);","d[12] - r.hp < 12) r.feed = .7;")
one("if (RING) guardStep(r, o, dt);\n","\n")
one("o.hurtT = Math.max(0, (o.hurtT || 0) - dt); if (!ownBike(r)) continue;","o.hurtT = Math.max(0, (o.hurtT || 0) - dt); if (r.feed > 0) feedLight(r, dt); if (!ownBike(r)) continue;")
one("o.gunT = Math.max(0, (o.gunT || 0) - dt); \n","o.gunT = Math.max(0, (o.gunT || 0) - dt); if (RING) guardStep(r, o, dt);\n")
open(F,'w',encoding='utf-8').write(t)
