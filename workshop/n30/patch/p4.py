# the last guarantee, in every world: whoever does not get away from a place is set free
F='/home/user/vampiregames/flight.html'; s=open(F).read()
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
s=sub(s,"""// ================================================================ capture the flag
// Fly through the flag of the other team""","""// The last guarantee against getting stuck, in every world: even the slowest vehicle in its tightest turn is further away after a second. Whoever is not, is put on a free place close by.
// That is no crash: a flag stays, and there is no penalty. o.hx, o.hz: the place, o.hT: for how long
function held(o, dt) {
  if (!(Math.hypot(o.x - o.hx, o.z - o.hz) < 5)) { o.hx = o.x; o.hz = o.z; o.hT = 0; return false; }
  if ((o.hT += dt) < 1.3) return false; o.hT = 0; o.hx = NaN; o.freed = (o.freed || 0) + 1; return true;
}
// ================================================================ capture the flag
// Fly through the flag of the other team""")
s=sub(s,"""S.scrape = Math.max(0, (S.scrape || 0) - dt); }
  if (CTF) { edgeStep(S, dt);""","""S.scrape = Math.max(0, (S.scrape || 0) - dt); }
  if (held(S, dt)) { if (CTF) putBack(S); else placeAt(S.idx, 14, 0, S.cut); S.invuln = Math.max(S.invuln, 1.5); snapCamera(); }
  if (CTF) { edgeStep(S, dt);""")
s=sub(s,"""  if (CTF) {
    brush(b, dt); edgeStep(b, dt);
""","""  if (CTF) {
    brush(b, dt); edgeStep(b, dt); if (held(b, dt)) { putBack(b); b.invuln = 1.5; b.goalT = 0; }
""")
s=sub(s,"""  if (CANYON) brush(b, dt); const ram = DUST""","""  if (CANYON) brush(b, dt); if (held(b, dt)) { const [x, z, tx, tz] = wayAt(b.idx, b.cut); b.x = x; b.z = z; b.yaw = Math.atan2(tx, tz); b.v = 14; b.invuln = 1.5; landed(b, topY(x, z) + 2); }
  const ram = DUST""")
s=sub(s,"window.__FLIGHT = { setCam,","window.__FLIGHT = { NOOKS, held, setCam,")
open(F,'w').write(s); print('ok')
