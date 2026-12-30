# the rules of the flag game on open land with two halves (no computer players yet)
p='/home/user/vampiregames/flight.html'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
rep("const FRONT = LAND ? (await import('./racing/front.js')).makeFront(LAID, COURSE.flag) : null; // the shield between the two halves", "const FRONTS = LAND ? await import('./racing/front.js') : null, FRONT = LAND ? FRONTS.makeFront(LAID, COURSE.flag) : null; // the shield between the two halves")
# --- moving: the shield leads along, nobody gets through
rep("  if (CANYON) { const k = rockStep(o, dt); if (k > 0) return k; }\n", "  if (CANYON) { const k = rockStep(o, dt); if (k > 0) return k; }\n  if (LAND) { const k = frontStep(o, dt); if (k > 0) return k; }\n")
rep("""  if (h.shield) { if (into > .1 && !(o.t - o.zapT < .3)) { o.zapT = o.t; sparks(o.x - nx * 1.3, o.y + .3, o.z - nz * 1.3, SHIELD_COLOR, 9, 9); if (o === S) sfx.zap(true); } } // the shield between the halves is no crash: it leads to its opening
""", """  if (h.shield) shieldZap(o, nx, nz, into); // the shield between the halves is no crash: it leads to its opening
""")
rep("""function rockStep(o, dt) { // rock leads a vehicle along""", """function shieldZap(o, nx, nz, into) { if (into > .1 && !(o.t - o.zapT < .3)) { o.zapT = o.t; sparks(o.x - nx * 1.3, o.y + .3, o.z - nz * 1.3, SHIELD_COLOR, 9, 9); if (o === S) sfx.zap(true); } }
function frontStep(o, dt) { // the same shield on open land. o.lx, o.lz: where the vehicle was after the last step. It is always on that side of the shield still
  if (Math.abs(o.x - o.lx) + Math.abs(o.z - o.lz) < 14 && FRONT.cross(o.lx, o.lz, o.x, o.z) >= 0) { o.x = o.lx; o.z = o.lz; }
  const g = FRONT.gap(o.x, o.z), { nx, nz } = FRONT.OFF; let k = 0; if (g < 1.1) { shieldZap(o, nx, nz, -(Math.sin(o.yaw) * nx + Math.cos(o.yaw) * nz)); k = slide(o, nx, nz, Math.min(1.1 - g, 3), dt); } o.lx = o.x; o.lz = o.z; return k;
}
function rockStep(o, dt) { // rock leads a vehicle along""")
# --- after a crash, and lost flags: never on the other side of the shield
rep("""  const x0 = o.x, z0 = o.z, y0 = o.yaw, ok = (x, z, a) => { for (let d = 0; d <= 40; d += 4)""", """  const x0 = o.x, z0 = o.z, y0 = o.yaw, ok = (x, z, a) => { if (LAND && FRONT.cross(x0, z0, x, z) >= 0) return false; for (let d = 0; d <= 40; d += 4)""")
rep("""  o.x = x0 - Math.sin(y0) * 10; o.z = z0 - Math.cos(y0) * 10; o.yaw = y0 + Math.PI; o.v = 14; landed(o, topY(o.x, o.z) + 2.1);
}""", """  if (LAND) { // the closest place with room around it, and the way out of there that is free the furthest
    [o.x, o.z] = NAV.place(x0, z0); let far = -1; for (let t = 0; t < 16; t++) { const a = y0 + Math.PI + t * .3927; let d = 0; while (d < 40 && collide(o.x + Math.sin(a) * d, o.z + Math.cos(a) * d, .75) > .3) d += 4; if (d > far) { far = d; o.yaw = a; } } o.v = 14; o.bank = 0; landed(o, groundH(o.x, o.z) + 2.1); return;
  }
  o.x = x0 - Math.sin(y0) * 10; o.z = z0 - Math.cos(y0) * 10; o.yaw = y0 + Math.PI; o.v = 14; landed(o, topY(o.x, o.z) + 2.1);
}""")
rep("""function flagDrop(f, x, z, who) {
""", """function flagDrop(f, x, z, who) {
  if (LAND) for (let k = 0; k < 420; k++) { const d = Math.sqrt(k) * 1.25, X = x + Math.cos(k * 2.4) * d, Z = z + Math.sin(k * 2.4) * d; if (Math.hypot(X, Z) < WORLD_R - 8 && collide(X, Z, 2.6) > 0 && FRONT.cross(x, z, X, Z) < 0) { x = X; z = Z; break; } } // on the ground, not between rocks, and not at the shield
""")
# --- the ways
rep("const NAV = CTF && !RING ? (() => {", "const NAV = LAND ? FRONTS.makeWays(FRONT, (x, z) => collide(x, z, 0), WORLD_R) : OPEN ? (() => {")
rep("""// towers and boulders of the canyon that stand so close""", """// Open land with two halves: where a place is. home: whose half it is in; g: how far it is from there to each entrance, in metres over the land
const GATE_WAYS = LAND ? FRONT.gates.map(G => NAV.field(NAV.near(G.x, G.z))) : null, spot = (x, z) => { const k = NAV.near(x, z); return { x, z, home: FRONT.home(x, z), g: GATE_WAYS.map(f => f[k] * NAV.C / 5) }; };
// towers and boulders of the canyon that stand so close""")
rep("""  if (RING) return ringSpawn(r);
""", """  if (SPLIT) return ringSpawn(r);
""")
rep("""function ringSpawn(r) {
  const T = TEAMS[r.team], a = RACE.started && r.me && ctfAim(), e = a ?""", """function ringSpawn(r) {
  const T = TEAMS[r.team], a = RACE.started && r.me && ctfAim(), e = LAND ? landTurn(r, T, a) : a ?""")
rep("""const ringTurn = (s0, s1, o, was)""", """function landTurn(r, T, a) { // which way along the road, on open land? To where the arrow leads, to the own entrance, or at the start one to the left and one to the right
  const E = TEAMS[1 - r.team], G = FRONT.gates[a || r.me ? landGate(spot(T.x, T.z), a ? spot(a[0], a[1]) : spot(E.x, E.z)) : RACE.started && r.role === 'guard' ? r.pass : r.nth % 2], [x, z] = a && FRONT.home(a[0], a[1]) === r.team ? NAV.to(T.x, T.z, a[0], a[1], 60) : NAV.to(T.x, T.z, G.x, G.z, 60);
  return (x - T.x) * PATH_TX[T.s] + (z - T.z) * PATH_TZ[T.s] < 0 ? -1 : 1;
}
const landGate = (a, b, was) => { const c = g => a.g[g] + b.g[g] - (was === g ? 60 : 0); return c(0) <= c(1) ? 0 : 1; }; // through which entrance is it shorter from one half to the other?
const ringTurn = (s0, s1, o, was)""")
# --- arrow and map
rep("S.way = RING ? ringArrow(x, z, air) : NAV.to(S.x, S.z, x, z, 66); } const [wx, wz] = S.way, d = RING ? Math.max(air, S.way[2]) : air,", "S.way = RING ? ringArrow(x, z, air) : LAND ? landArrow(x, z) : NAV.to(S.x, S.z, x, z, 66); } const [wx, wz] = S.way, d = SPLIT ? Math.max(air, S.way[2]) : air,")
rep("""// Computer players: some go for the flag, some stay near their own; everybody chases a thief.
function ctfGoal""", """// on open land: around the rocks, and into the other half through the entrance that is closer
function landArrow(x, z) {
  const a = spot(S.x, S.z), b = spot(x, z); if (a.home === b.home) { S.aimG = null; return NAV.to(S.x, S.z, x, z, 66); }
  const g = S.aimG = landGate(a, b, S.aimG), [X, Z] = FRONT.at(g, 14 * FRONT.into(g, b.home), 0), [p, q] = NAV.to(S.x, S.z, X, Z, 66); return [p, q, a.g[g] + b.g[g]];
}
// Computer players: some go for the flag, some stay near their own; everybody chases a thief.
function ctfGoal""")
rep("""// The loop as a whole, seen from above: each half in the colour of its team, the two shields violet with their opening. at: a place on this map
const MAP = RING ? (() => {
  $('radar').width = $('radar').height = 400; $('radar').classList.add('loop'); const span""", """// The loop as a whole, seen from above: each half in the colour of its team, the two shields violet with their opening. at: a place on this map
const MAP = LAND ? (() => { // the whole land: its halves, the road, and the shield from edge to edge with its two openings
  $('radar').width = $('radar').height = 400; $('radar').classList.add('loop'); const k = 95 / WORLD_R, at = (x, z) => [100 + x * k, 100 + z * k], c = document.createElement('canvas'); c.width = c.height = 400; const g = c.getContext('2d'); g.scale(2, 2); g.lineJoin = 'round'; g.fillStyle = 'rgba(6,14,34,.62)'; g.beginPath(); g.arc(100, 100, 99, 0, 7); g.fill();
  const path = (P, w, col) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); for (const [x, z] of P) g.lineTo(...at(x, z)); g.stroke(); }, L = FRONT.main, all = L.flat(), G = FRONT.gates; g.save(); g.beginPath(); g.arc(100, 100, 95, 0, 7); g.clip();
  for (const m of [0, 1]) { g.fillStyle = TEAMS[FRONT.home(0, m ? 330 : -330)].col; g.globalAlpha = .26; g.beginPath(); for (const [x, z] of [...all, [420, m ? 420 : -420], [-420, m ? 420 : -420]]) g.lineTo(...at(x, z)); g.fill(); } g.globalAlpha = 1;
  for (const [w, dark] of [[8.5, true], [5.5, false]]) { for (const [a, b] of [[G[0].s, G[1].s], [G[1].s, G[0].s + LOOP]]) { const P = []; for (let s = a; s <= b; s += 4) P.push(FRONT.point(s)); P.push(FRONT.point(b)); path(P, w, dark ? 'rgba(0,0,0,.4)' : TEAMS[FRONT.home(...FRONT.point((a + b) / 2))].col); } for (const C of CUTS) path(C.P.filter((_, i) => i % 4 === 0), w * .55, dark ? 'rgba(0,0,0,.4)' : TEAMS[FRONT.home(...C.P[C.n >> 1])].col); }
  const cut = (P, from) => { const Q = from ? [...P] : [...P].reverse(); let l = 0; while (Q.length > 1) { const [a, b] = Q[0], [c, d] = Q[1], n = Math.hypot(c - a, d - b); if (l + n > 13) { const t = (13 - l) / n; Q[0] = [a + (c - a) * t, b + (d - b) * t]; break; } l += n; Q.shift(); } return from ? Q : Q.reverse(); }, M = [cut(L[0], false), cut(cut(L[1], true), false), cut(L[2], true)]; // on the map the openings are a little wider
  for (const [w, col] of [[7, 'rgba(20,4,48,.9)'], [4.2, '#c79bff']]) for (const P of M) path(P, w, col); g.restore(); return { c, at };
})() : RING ? (() => {
  $('radar').width = $('radar').height = 400; $('radar').classList.add('loop'); const span""")
rep("radarT = now; if (RING) { drawMap(now); return; }", "radarT = now; if (MAP) { drawMap(now); return; }")
rep("    if (CTF && !RING) menuFlight(dt); else {", "    if (OPEN) menuFlight(dt); else {")
# --- hovering
rep("""// For now in the canyon only. o.hov: this vehicle hovers, or is about to
const HOVERS = CANYON,""", """// For now in the canyon and in the Alien desert. o.hov: this vehicle hovers, or is about to
const HOVERS = CANYON || WORLD === 'desert',""")
# --- things to collect
rep("ITEM_GAP = RING ? 105 : 52; // on the loop there are fewer: with a full shield all the time nobody would have to fear an entrance", "ITEM_GAP = SPLIT ? 105 : 52, LAND_ITEMS = 30; // with two halves there are fewer on the road: with a full shield all the time nobody would have to fear an entrance. On open land some lie beside it as well")
rep("  if (CTF && !RING) for (let a = 0; a < 40; a++) { // spread evenly", """  if (it.land != null) for (let a = 0; a < 40; a++) { // open land with a road: away from the road, the bases and the entrances
    const ang = it.land * 2.39996 + 1, d = Math.sqrt((it.land + .5) / LAND_ITEMS) * (WORLD_R - 20); it.x = Math.cos(ang) * d + (rg() - .5) * (40 + a * 4); it.z = Math.sin(ang) * d + (rg() - .5) * (40 + a * 4); it.idx = 0; it.lat = 0;
    if (Math.hypot(it.x, it.z) < WORLD_R - 12 && trailDist(it.x, it.z) > 14 && collide(it.x, it.z, 2.2) > 0 && !nearBase(it.x, it.z, 34) && FRONT.gates.every(G => Math.hypot(G.x - it.x, G.z - it.z) > 55)) break;
  }
  else if (OPEN) for (let a = 0; a < 40; a++) { // spread evenly""")
rep("    if (RING) for (const P of CY.passes) { const d = ringOff(P.s, it.idx);", "    if (SPLIT) for (const P of RING ? CY.passes : FRONT.gates) { const d = ringOff(P.s, it.idx);")
rep("liftAt(it.x, it.z) < .3 && !(CANYON && CY.nearLip(it.idx, -6, 66))) break;", "liftAt(it.x, it.z) < .3 && !(CANYON && CY.nearLip(it.idx, -6, 66)) && !nearBase(it.x, it.z, 22)) break;")
rep("  it.y = (CTF ? groundH(it.x, it.z) : topY(it.x, it.z)) + 1.5;", "  it.y = (OPEN || RING ? groundH(it.x, it.z) : topY(it.x, it.z)) + 1.5;")
rep("  if (CTF && !RING) for (let k = 0; k < OPEN_ITEMS + RINGS.length * 5; k++)", "  if (OPEN) for (let k = 0; k < OPEN_ITEMS + RINGS.length * 5; k++)")
rep("""  for (const high of HIGH) { const it = { k: ITEMS.list.length, n: 0, wait: 0, high };""", """  if (LAND) for (let land = 0; land < LAND_ITEMS; land++) { const it = { k: ITEMS.list.length, n: 0, wait: 0, land }; placeItem(it); ITEMS.list.push(it); }
  for (const high of HIGH) { const it = { k: ITEMS.list.length, n: 0, wait: 0, high };""")
# --- blue shield walls: across the road, or from wing to wing in a court, or right in an entrance
rep("""  else if (!CTF) { const i = nearestIdx(px, pz, o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, (WAY.cut ? CUT_W : HALF_W) + 1.4); }
""", """  else if (LAND && FRONT.court(px, pz)) { let [g, q] = FRONT.court(px, pz); const near = Math.abs(q) < 5; if (near) q = 0; const [X, Z] = FRONT.at(g, q, 0), [A, B] = FRONT.at(g, q + 1, 0), e = (A - X) * fx + (B - Z) * fz < 0 ? -1 : 1; x = X; z = Z; tx = (A - X) * e; tz = (B - Z) * e; hw = near ? FRONT.half + .5 : FRONT.wide - .6; shut = true; }
  else if (!CTF || LAND && trailDist(px, pz) < 14) { const i = nearestIdx(px, pz, LAND ? trailIndex(px, pz) + LOOP : o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, (WAY.cut ? CUT_W : HALF_W) + 1.4); }
  else if (LAND) ; // beside the road: right behind the vehicle
""")
# --- shots
rep("""const wallStops = (x0, z0, x1, z1, y) => WALLS.length > 0 && WALLS.some(w => crossWall(w, x0, z0, x1, z1, y) >= 0); // no shot gets through""", """const frontCross = (x0, z0, x1, z1, y) => { const t = FRONT.cross(x0, z0, x1, z1); return t >= 0 && y < groundH(x0 + (x1 - x0) * t, z0 + (z1 - z0) * t) + FRONT.top ? t : -1; }; // the violet shield on open land. How far along, 0 to 1, or -1
const wallStops = (x0, z0, x1, z1, y) => WALLS.length > 0 && WALLS.some(w => crossWall(w, x0, z0, x1, z1, y) >= 0) || LAND && frontCross(x0, z0, x1, z1, y) >= 0; // no shot gets through""")
rep("""  for (const w of WALLS) { const k = crossWall(w, x, z, x + fx * len, z + fz * len, y); if (k >= 0) { len *= k; hit = null; wall = true; } }
""", """  for (const w of WALLS) { const k = crossWall(w, x, z, x + fx * len, z + fz * len, y); if (k >= 0) { len *= k; hit = null; wall = true; } }
  if (LAND) { const k = frontCross(x, z, x + fx * len, z + fz * len, y); if (k >= 0) { len *= k; hit = null; wall = true; } }
""")
# --- guards: faster shots, and light from the crystals
rep("gunGap = o => LASER.gap * (RING && floating(o) ? GUARD.gap : 1);", "gunGap = o => LASER.gap * (SPLIT && floating(o) ? GUARD.gap : 1);\nconst atGate = (o, k) => RING ? ringHome(o.idx) === k && CY.passes.some(P => Math.abs(ringOff(o.idx, P.s)) < GUARD.near) : FRONT.home(o.x, o.z) === k && FRONT.gates.some(G => Math.hypot(G.x - o.x, G.z - o.z) < GUARD.near); // at an entrance, in the half of this team?\nconst CROWNS = RING ? CY.passes.flatMap(P => [-1, 1].map(e => { const [x, z] = CY.point(P.s, e * (P.half + .75)); return [x, groundH(x, z) + 6.9, z]; })) : LAND ? FRONT.gates.flatMap(G => [-1, 1].map(e => { const [x, z] = FRONT.at(G.k, 0, e * (G.half + .9)); return [x, groundH(x, z) + 9.2, z]; })) : []; // the crystals on the posts of the entrances")
rep("o.calm > GUARD.calm && floating(o) && ringHome(o.idx) === r.team && CY.passes.some(P => Math.abs(ringOff(o.idx, P.s)) < GUARD.near);", "o.calm > GUARD.calm && floating(o) && atGate(o, r.team);")
rep("let bd = 60; for (const P of CY.passes) for (const e of [-1, 1]) { const [x, z] = CY.point(P.s, e * (P.half + .75)), d = Math.hypot(x - p.x, z - p.z); if (d < bd) { bd = d; r.feedAt = [x, groundH(x, z) + 6.9, z]; } }", "let bd = 60; for (const C of CROWNS) { const d = Math.hypot(C[0] - p.x, C[2] - p.z); if (d < bd) { bd = d; r.feedAt = C; } }")
rep("o.gunT = Math.max(0, (o.gunT || 0) - dt); if (RING) guardStep(r, o, dt);", "o.gunT = Math.max(0, (o.gunT || 0) - dt); if (SPLIT) guardStep(r, o, dt);")
rep("  if (RING) for (const r of RACE.list) if (r.feed > 0 && r.feedAt && !r.gone && nb < 12) {", "  if (SPLIT) for (const r of RACE.list) if (r.feed > 0 && r.feedAt && !r.gone && nb < 12) {")
open(p,'w').write(s)
q='/home/user/vampiregames/racing/front.js'; s=open(q).read()
rep("    const D = Math.hypot(U - x, V - z); if (D < far * 1.4 && clear(x, z, U, V)) return [U, V];\n", "    const D = Math.hypot(U - x, V - z); if (D < far * 1.4 && clear(x, z, U, V)) return [U, V, D];\n")
rep("""  // the furthest place on the way to (U, V) that can be reached in a straight line
""", """  // the furthest place on the way to (U, V) that can be reached in a straight line, and how long the whole way is in metres
""")
rep("let k = near(x, z), out = null; if (f[k] > 1e8) return [U, V]; //", "let k = near(x, z), out = null; if (f[k] > 1e8) return [U, V, D]; const all = Math.max(D, f[k] * C / 5); //")
rep("out = [X(k), Z(k)]; }\n    return out || [U, V];", "out = [X(k), Z(k), all]; }\n    return out || [U, V, all];")
rep("  return { to, far, field,", "  const place = (x, z) => { const k = near(x, z); return [X(k), Z(k)]; }; // the closest one with room around it, on this side of the shield\n  return { to, far, place, field,")
open(q,'w').write(s)
