F='/home/user/vampiregames/flight.html'; t=open(F,encoding='utf-8').read()
def one(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
i=t.index("// Whoever floats on the spot has a steadier hand"); j=t.index("const canHit = r => {",i)
t=t[:i]+"""// Whoever floats on the spot has a steadier hand and shoots faster. And at an entrance of the own half the crystals of the violet shield feed the guards: while they float there and are not hit, their energy fills up again.
// So a guard is worth more than somebody who races past. Every vehicle looks after its own energy; the others see the light flow
const GUARD = { gap: .66, near: 32, calm: 1.5, fill: 4, every: .5, col: new THREE.Color('#c08cff') }, gunGap = o => LASER.gap * (RING && floating(o) ? GUARD.gap : 1);
function guardStep(r, o, dt) {
  o.calm = o.hurtT > 0 ? 0 : (o.calm || 0) + dt; o.fed = o.hp < FULL && o.hp > 0 && o.calm > GUARD.calm && floating(o) && ringHome(o.idx) === r.team && CY.passes.some(P => Math.abs(ringOff(o.idx, P.s)) < GUARD.near);
  if (!o.fed) o.fedT = 0; else if ((o.fedT += dt) >= GUARD.every) { o.fedT -= GUARD.every; o.hp = Math.min(FULL, o.hp + GUARD.fill); feedLight(r); }
}
function feedLight(r) { // from the crystals on the closest post to the vehicle
  const p = posOf(r); if (Math.hypot(p.x - S.x, p.z - S.z) > 120) return; let best = null, bd = 1e9; for (const P of CY.passes) for (const e of [-1, 1]) { const [x, z] = CY.point(P.s, e * (P.half + .75)), d = Math.hypot(x - p.x, z - p.z); if (d < bd) { bd = d; best = [x, z]; } }
  const [x, z] = best, y = groundH(x, z) + 6.8; for (let i = 0; i < 8 && GUN.sparks.length < 160; i++) { const t = .32 + i * .06; GUN.sparks.push({ x, y, z, vx: (p.x - x) / t, vy: (p.y + .5 - y) / t + 8 * t, vz: (p.z - z) / t, life: t, col: GUARD.col }); }
}
"""+t[j:]
# my own energy bar shines violet while it fills up
one("k = hp + '/' + sh;\n  if (GUN.hud !== k) {","k = hp + '/' + sh + (S.fed ? '+' : '');\n  if (GUN.hud !== k) {")
one("e.classList.toggle('low', hp <= 30);","e.classList.toggle('low', hp <= 30); e.classList.toggle('fed', !!S.fed);")
one("#bars .low i { background:#f0423a; }","#bars .low i { background:#f0423a; } #bars .fed i { background:#a56bff; }")
# others see it too
one("if (d[11] + d[12] < r.sh + r.hp) r.hurtT = .25;","if (d[11] + d[12] < r.sh + r.hp) r.hurtT = .25; if (RING && d[12] > r.hp && r.hp > 0 && d[12] - r.hp < 12) feedLight(r);")
open(F,'w',encoding='utf-8').write(t)
