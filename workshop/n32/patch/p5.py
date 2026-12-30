F='/home/user/vampiregames/flight.html'; t=open(F,encoding='utf-8').read()
def one(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
# whoever floats shoots faster
one("const canHit = r => {","""// Whoever floats on the spot has a steadier hand and shoots faster. And at an entrance of the own half the violet shield feeds its guards: while they float there and are not hit, their energy fills up again. So a guard is worth more than somebody who races past
const GUARD = { gap: .66, near: 32, calm: 1.5, fill: 8 }, gunGap = o => LASER.gap * (RING && floating(o) ? GUARD.gap : 1);
function guardStep(r, o, dt) { o.calm = o.hurtT > 0 ? 0 : (o.calm || 0) + dt; o.fed = o.hp < FULL && o.hp > 0 && o.calm > GUARD.calm && floating(o) && ringHome(o.idx) === r.team && CY.passes.some(P => Math.abs(ringOff(o.idx, P.s)) < GUARD.near); if (o.fed) o.hp = Math.min(FULL, o.hp + GUARD.fill * dt); }
const canHit = r => {""")
one("{ b.wait = LASER.gap; boltHit(hit, r.id); }","{ b.wait = gunGap(o); boltHit(hit, r.id); }")
one("o.gunT = LASER.gap; o.gunSide","o.gunT = gunGap(o); o.gunSide")
one("X = q.x + Math.sin(q.yaw) * q.v * s; Z = q.z + Math.cos(q.yaw) * q.v * s; } yaw += clamp(","X = q.x + (Math.sin(q.yaw) * q.v + (q.ux || 0)) * s; Z = q.z + (Math.cos(q.yaw) * q.v + (q.uz || 0)) * s; } yaw += clamp(")
one("if (!ownBike(r)) continue; o.gunT = Math.max(0, (o.gunT || 0) - dt);","if (!ownBike(r)) continue; o.gunT = Math.max(0, (o.gunT || 0) - dt); if (RING) guardStep(r, o, dt);")
open(F,'w',encoding='utf-8').write(t)
