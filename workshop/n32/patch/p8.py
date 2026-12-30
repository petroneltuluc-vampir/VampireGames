F='/home/user/vampiregames/flight.html'; t=open(F,encoding='utf-8').read()
def one(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
i=t.index("function feedLight(r, dt) {"); j=t.index("const canHit = r => {",i)
t=t[:i]+"""function feedLight(r, dt) { // a beam of light from the crystals on the closest post to the vehicle, which glows in time with it
  r.feed -= dt; if ((r.feedT = (r.feedT || 0) - dt) > 0) return; r.feedT = .5; r.feedAt = null; const p = posOf(r); if (Math.hypot(p.x - S.x, p.z - S.z) > 120) return;
  let bd = 60; for (const P of CY.passes) for (const e of [-1, 1]) { const [x, z] = CY.point(P.s, e * (P.half + .75)), d = Math.hypot(x - p.x, z - p.z); if (d < bd) { bd = d; r.feedAt = [x, groundH(x, z) + 6.9, z]; } }
  if (r.feedAt) { flash(p.x, p.y + .4, p.z, GUARD.col, 5, .5); flash(...r.feedAt, GUARD.col, 6, .5); }
}
"""+t[j:]
one("; if (s.big) gM.scale(gS.setScalar(s.big)); spark.setMatrixAt","; spark.setMatrixAt")
one("""...(order === 6 ? { blending: THREE.AdditiveBlending } : {}) }), 8); o.setColorAt""","""...(order === 6 ? { blending: THREE.AdditiveBlending } : {}) }), 12); o.setColorAt""")
one("b.len < .5 || nb >= 8) continue;","b.len < .5 || nb >= 12) continue;")
one("  for (const m of BEAM_MESH) { m.count = nb;","""  if (RING) for (const r of RACE.list) if (r.feed > 0 && r.feedAt && !r.gone && nb < 12) { // the light that feeds a guard
    const p = posOf(r), [x, y, z] = r.feedAt, X = p.x - x, Y = p.y + .3 - y, Z = p.z - z, h = Math.hypot(X, Z), q = Math.min(1, r.feed * 10) * (.8 + .3 * Math.sin(t * 12.57)); gP.set(x, y, z); gQ.setFromEuler(gE.set(-Math.atan2(Y, h), Math.atan2(X, Z), 0, 'YXZ')); BEAM_MESH.forEach((m, i) => { const w = q * [1.2, .32, .4][i]; gM.compose(gP, gQ, gS.set(w, w, Math.hypot(h, Y))); m.setMatrixAt(nb, gM); m.setColorAt(nb, i === 2 ? WHITE : GUARD.col); }); nb++;
  }
  for (const m of BEAM_MESH) { m.count = nb;""")
open(F,'w',encoding='utf-8').write(t)
