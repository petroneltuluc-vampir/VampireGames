# the computer players of the split worlds: the same tasks on the loop of the canyon and on open land
p='/home/user/vampiregames/flight.html'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
rep("  if (RING) { ringDrive(b, dt); return; }\n", "  if (SPLIT) { ringDrive(b, dt); return; }\n")
rep("""// ================================================================ the computer players on the loop
// Twice a second""", """// ================================================================ the computer players where there are two halves
// How they see the world. A spot is where somebody is: on the loop the metre of the course, on open land what spot() tells
const whereIs = (x, z) => RING ? CY.loc(x, z).s : spot(x, z), here = b => RING ? b.idx : b.here ||= spot(b.x, b.z), sideOf = p => RING ? ringHome(p) : p.home, BASES = SPLIT ? TEAMS.map(T => RING ? T.s : spot(T.x, T.z)) : null; // here: right now; BASES: the spots of the two flags
const apart = (p, q) => RING ? Math.abs(ringOff(p, q)) : p.home === q.home ? Math.hypot(p.x - q.x, p.z - q.z) * 1.1 : Math.min(p.g[0] + q.g[0], p.g[1] + q.g[1]), toGate = (p, g) => RING ? Math.abs(ringOff(p, CY.passes[g].s)) : p.g[g]; // metres between two spots; metres to an entrance
// a place inside the half of a team, q metres behind the shield and w metres beside the middle of the entrance. On open land w counts towards the side from which one sees more of the enemies who are coming
const LOOKS = LAND ? FRONT.gates.map(G => TEAMS.map((_, k) => { const E = TEAMS[1 - k]; return (E.z - G.z) * G.tx - (E.x - G.x) * G.tz > 0 ? -1 : 1; })) : null, atPost = (k, g, q, w) => RING ? CY.point(ringMod(CY.passes[g].s + ringIn(k, g) * q), w * CY.passes[g].look) : FRONT.at(g, FRONT.into(g, k) * q, w * LOOKS[g][k]);
// Twice a second""")
rep("at: whoever floats slides to this place without turning away\n", "at: whoever floats slides to this place without turning away. high: on a way over a mountain\n")
rep("RG = { x: 0, z: 0, v: null, near: false, at: null }", "RG = { x: 0, z: 0, v: null, near: false, at: null, high: false }")
rep("RP.t = .5; const L = RACE.list.filter(r => !r.gone), gate = g => CY.passes[g].s;\n  for (const r of L) { const p = posOf(r); r.rs = CY.loc(p.x, p.z).s; } for (const f of FLAGS) f.rs = CY.loc(f.x, f.z).s; // where on the loop everybody is\n", "RP.t = .5; const L = RACE.list.filter(r => !r.gone);\n  for (const r of L) { const p = posOf(r); r.rs = whereIs(p.x, p.z); } for (const f of FLAGS) f.rs = whereIs(f.x, f.z); // where everybody is\n")
rep("posOf(r).v < 12 && ringHome(r.rs) === k && Math.abs(ringOff(r.rs, gate(g))) < 90))", "posOf(r).v < 12 && sideOf(r.rs) === k && toGate(r.rs, g) < 90))")
rep("bots.length), goal = TEAMS[1 - k].s;", "bots.length), goal = BASES[1 - k];")
rep("(flagOf(b.id) ? 9 : 0) - Math.abs(ringOff(b.rs, goal)) / 1000 + (b.role === 'raid' ? .5 : 0) + (ringHome(b.rs) !== k ? .6 : 0)", "(flagOf(b.id) ? 9 : 0) - apart(b.rs, goal) / 1000 + (b.role === 'raid' ? .5 : 0) + (sideOf(b.rs) !== k ? .6 : 0)")
rep("half = s => ringOff(TEAMS[k].s, s), far = (s, g) => Math.abs(half(s) - half(gate(g))), danger = g => Math.max(-2000, ...foes.map(f => -(ringHome(f.rs) === k ? far(f.rs, g) : Math.abs(ringOff(f.rs, gate(g))))))", "half = s => ringOff(TEAMS[k].s, s), far = (s, g) => RING ? Math.abs(half(s) - half(CY.passes[g].s)) : s.g[g], danger = g => Math.max(-2000, ...foes.map(f => -(sideOf(f.rs) === k ? far(f.rs, g) : toGate(f.rs, g))))")
rep("if (r.bot && r.role === 'guard') { const e = ringIn(r.team, r.pass), P = CY.passes[r.pass], s = ringMod(P.s + e * (r.second ? 19 : 12)), [x, z] = CY.point(s, (r.second ? 7 : 5.5) * P.look); Object.assign(r, { x, z, y: groundH(x, z) + 2, yaw: Math.atan2(P.x - x, P.z - z), idx: Math.round(s) % LOOP, hov: true, useT: rnd2(1, 2) });", "if (r.bot && r.role === 'guard') { const q = r.second ? 19 : 12, P = (FRONT?.gates || CY.passes)[r.pass], [x, z] = atPost(r.team, r.pass, q, r.second ? 7 : 5.5); Object.assign(r, { x, z, y: groundH(x, z) + 2, yaw: Math.atan2(P.x - x, P.z - z), idx: RING ? Math.round(ringMod(P.s + ringIn(r.team, r.pass) * q)) % LOOP : 0, here: null, hov: true, useT: rnd2(1, 2) });")
rep("const ringGap = (b, r) => Math.abs(ringOff(b.idx, r.rs ?? b.idx));", "const ringGap = (b, r) => apart(here(b), r.rs ?? here(b)), NEARBY = RING ? 1 : .6; // open land is smaller than the loop: distances that decide are shorter there")
rep("!flagOf(r.id) && Math.abs(ringOff(r.idx, s)) < Math.abs(ringOff(b.idx, s)));", "!flagOf(r.id) && apart(here(r), s) < apart(here(b), s));")
rep("  if (!b.role || b.rs == null) { b.dir ||= ringWith(b, 1) < 0 ? -1 : 1; return ringRun(b, dt); }\n", "  if (!b.role || b.rs == null) { if (LAND) return landTo(b, E.x, E.z, BASES[1 - k], dt); b.dir ||= ringWith(b, 1) < 0 ? -1 : 1; return ringRun(b, dt); }\n")
rep("  if (flagOf(b.id)) return ringTo(b, T.x, T.z, T.s, dt); // home with it", "  if (flagOf(b.id)) return ringTo(b, T.x, T.z, BASES[k], dt); // home with it")
rep("inside = ringHome(thief.rs ?? T.s) === k; if (b.role === 'guard' ? d < 60 : d < 450 || ringFirst(b, thief.rs ?? T.s)) return ringHunt(b, thief, dt);", "inside = sideOf(thief.rs ?? BASES[k]) === k; if (b.role === 'guard' ? d < 60 : d < 450 * NEARBY || ringFirst(b, thief.rs ?? BASES[k])) return ringHunt(b, thief, dt);")
rep("  if (mine.at === 'drop' && ringFirst(b, mine.rs ?? T.s)) return ringTo(b, mine.x, mine.z, mine.rs ?? T.s, dt);\n  if (other.at === 'drop' && (b.role === 'raid' || ringGap(b, other) < 400 && ringFirst(b, other.rs ?? E.s))) return ringTo(b, other.x, other.z, other.rs ?? E.s, dt);", "  if (mine.at === 'drop' && ringFirst(b, mine.rs ?? BASES[k])) return ringTo(b, mine.x, mine.z, mine.rs ?? BASES[k], dt);\n  if (other.at === 'drop' && (b.role === 'raid' || ringGap(b, other) < 400 * NEARBY && ringFirst(b, other.rs ?? BASES[1 - k]))) return ringTo(b, other.x, other.z, other.rs ?? BASES[1 - k], dt);")
rep("    const P = CY.passes[b.pass], e = ringIn(k, b.pass); let foe = null, fd = 100, calm = true;", "    const P = (FRONT?.gates || CY.passes)[b.pass], within = p => RING ? ringFar(P.s, p, ringIn(k, b.pass)) : p.g[b.pass]; let foe = null, fd = 100, calm = true;")
rep("const d = ringGap(b, r); if (Math.abs(ringOff(r.rs, P.s)) < 340) calm = false; if (ringHome(r.rs) === k && ringFar(P.s, r.rs, e) < 130 && d < fd) { fd = d; foe = r; } }", "const d = ringGap(b, r); if (toGate(r.rs, b.pass) < 340 * NEARBY) calm = false; if (sideOf(r.rs) === k && within(r.rs) < 130 && d < fd) { fd = d; foe = r; } }")
rep("if (it.kind < 2 && !it.high && it.wait <= 0 && ringHome(it.idx) === k) { const d = Math.abs(ringOff(P.s, it.idx)); if (d < bd) { bd = d; b.want = it; } } }\n      if (b.want) return ringTo(b, b.want.x, b.want.z, b.want.idx % LOOP, dt);", "if (it.kind < 2 && !it.high && it.wait <= 0 && (RING ? ringHome(it.idx) : FRONT.home(it.x, it.z)) === k) { const d = RING ? Math.abs(ringOff(P.s, it.idx)) : Math.hypot(P.x - it.x, P.z - it.z); if (d < bd) { bd = d; b.want = it; } } }\n      if (b.want) return ringTo(b, b.want.x, b.want.z, RING ? b.want.idx % LOOP : BASES[k], dt);")
rep("const d = Math.abs(ringOff(r.rs, mate.rs)); if (d < fd) { fd = d; foe = r; } } if (foe && ringGap(b, foe) < 260) return ringHunt(b, foe, dt);\n", "const d = apart(r.rs, mate.rs); if (d < fd) { fd = d; foe = r; } } if (foe && ringGap(b, foe) < 260) return ringHunt(b, foe, dt);\n    if (LAND) { if (ringGap(b, mate) > 150) return ringTo(b, posOf(mate).x, posOf(mate).z, mate.rs, dt); ringTo(b, T.x, T.z, BASES[k], dt); if (apart(here(b), BASES[k]) < apart(mate.rs, BASES[k]) - 40) RG.v = 24; return RG; } // in front of them on their way home\n")
rep("  // to the other flag. When somebody guards", "  if (LAND) return landRaid(b, other, dt);\n  // to the other flag. When somebody guards")
rep("function ringTo(b, x, z, s, dt) { // to a place: along the loop, and straight to it as soon as nothing is in between\n", "function ringTo(b, x, z, s, dt) { // to a place: along the loop, and straight to it as soon as nothing is in between\n  if (LAND) return landTo(b, x, z, s, dt);\n")
rep("""function ringHunt(b, r, dt) { // after somebody""", """// ---------------- on open land
function landTo(b, x, z, s, dt) { // to a place: around the rocks, through an entrance if it lies in the other half, and over a mountain if there is one on the way
  let X = x, Z = z; RG.near = true; RG.v = null;
  if (here(b).home !== s.home) { if ((b.viaT = (b.viaT || 0) - dt) <= 0 || b.via == null) { b.viaT = 1; b.via = landVia(b, s); } [X, Z] = FRONT.at(b.via, FRONT.into(b.via, s.home) * 16, 0); } else b.via = null;
  const w = highWay(b, [X, Z], dt); if (w) { [RG.x, RG.z] = w; RG.high = true; return RG; } [RG.x, RG.z] = wayTo(b, [X, Z], dt); return RG;
}
function landVia(b, s) { // which entrance? The shorter way. Enemies at an entrance, an own shield wall in it and a change of mind count like a detour
  const has = !!flagOf(b.id), c = FRONT.gates.map((G, g) => { let c = here(b).g[g] + s.g[g] - (b.via === g ? 90 : 0) + (has ? 0 : (b.whim || 0) * (g ? .5 : -.5));
    for (const r of RACE.list) if (r.team !== b.team && r.rs != null && upAndAbout(r) && toGate(r.rs, g) < 80) c += has ? 220 : 130;
    for (const w of WALLS) if (w.shut && (w.by === b.id || racerById(w.by)?.team === b.team) && Math.hypot(w.x - G.x, w.z - G.z) < 30) c += 1800; return c; }); return c[0] <= c[1] ? 0 : 1;
}
// where an attack on an entrance begins: on the road in front of it, as far away as the road is free. [entrance][team]: how many metres
const LANE = LAND ? FRONT.gates.map(G => [0, 1].map(k => { const e = FRONT.into(G.k, k); let q = G.deep[e > 0 ? 1 : 0] + 6; for (; q < 74; q += 4) { const [x, z] = FRONT.at(G.k, e * (q + 4), 0); if (collide(x, z, 3.4) < 0) break; } return q; })) : null;
function landRaid(b, f, dt) { // to the other flag. First to the place from which one sees straight through the entrance. When somebody guards it, some stop and shoot, some race through
  const k = b.team; landTo(b, f.x, f.z, f.rs ?? BASES[1 - k], dt); if (b.via == null) { b.tact = null; return RG; }
  const g = b.via, G = FRONT.gates[g], e = FRONT.into(g, k), q = ((b.x - G.x) * G.tx + (b.z - G.z) * G.tz) * e, w = (b.z - G.z) * G.tx - (b.x - G.x) * G.tz, far = LANE[g][k]; // q: metres in front of the entrance, w: beside its middle
  if (!(q > -2 && q < far + 14 && Math.abs(w) < 6 + q * .16)) { b.tact = null; if (!RG.high) [RG.x, RG.z] = wayTo(b, FRONT.at(g, e * far, 0), dt); return RG; }
  if (q < 14 || !RACE.list.some(r => r.team !== k && r.rs != null && upAndAbout(r) && sideOf(r.rs) !== k && toGate(r.rs, g) < 48)) return RG;
  if (!b.tact) { b.tact = Math.random() < .4 ? 'rush' : 'duel'; b.duelT = rnd2(4, 9); b.duelS = null; }
  if (b.tact === 'duel' && b.hp > 30 && (b.eye || q < Math.min(48, far)) && (b.duelT -= dt) > 0) { const o = b.eye ? posOf(b.eye) : G; b.dodgeT = Math.max(0, (b.dodgeT || 0) - dt); if (floating(b) && b.hurtT > 0 && b.dodgeT <= 0) { b.side = -(b.side || 1); b.duelS ??= [b.x, b.z]; b.dodgeT = rnd2(1, 2.2); } RG.x = o.x; RG.z = o.z; RG.v = 0; if (b.duelS) RG.at = [b.duelS[0] - G.tz * b.side * 3.5, b.duelS[1] + G.tx * b.side * 3.5]; } return RG;
}
function ringHunt(b, r, dt) { // after somebody""")
rep("  if (b.eye === r && d < 100 || d < 14) { let X = p.x, Z = p.z;", "  if (b.eye === r && d < 100 || d < 14 && !(LAND && FRONT.cross(b.x, b.z, p.x, p.z) >= 0)) { let X = p.x, Z = p.z;")
rep("const p = posOf(r), d = Math.hypot(p.x - b.x, p.z - b.z), off = ringOff(b.idx, r.rs ?? b.idx);\n", "const p = posOf(r), d = Math.hypot(p.x - b.x, p.z - b.z), off = RING && ringOff(b.idx, r.rs ?? b.idx);\n")
rep("  if (Math.abs(off) > 12 || !b.dir) b.dir = off < 0 ? -1 : 1; return ringRun(b, dt);\n}", "  if (LAND) return landTo(b, p.x, p.z, r.rs ?? here(b), dt); if (Math.abs(off) > 12 || !b.dir) b.dir = off < 0 ? -1 : 1; return ringRun(b, dt);\n}")
rep("  const P = CY.passes[b.pass], e = ringIn(b.team, b.pass); b.dodgeT = Math.max(0, (b.dodgeT || 0) - dt); if (!back && b.hurtT > 0", "  const k = b.team, g = b.pass; b.dodgeT = Math.max(0, (b.dodgeT || 0) - dt); if (!back && b.hurtT > 0")
rep("const [q, w] = back ? [9, 0] : (b.second ? [[19, 7], [15, 1.5], [22, -6]] : [[12, 5.5], [9, -.5], [15, -6]])[b.post || 0], s = ringMod(P.s + e * q), [x, z] = CY.point(s, w * P.look), d = Math.hypot(x - b.x, z - b.z);", "const [q, w] = back ? [9, 0] : (b.second ? [[19, 7], [15, 1.5], LAND ? [5, 9] : [22, -6]] : [[12, 5.5], [9, -.5], LAND ? [4, -8.8] : [15, -6]])[b.post || 0], [x, z] = atPost(k, g, q, w), d = Math.hypot(x - b.x, z - b.z);")
rep("  if (d > (floating(b) ? 14 : 3.5)) { ringTo(b, x, z, s, dt); if (RG.near)", "  if (d > (floating(b) ? 14 : 3.5)) { ringTo(b, x, z, RING ? ringMod(CY.passes[g].s + ringIn(k, g) * q) : BASES[k], dt); if (RG.near && !RG.high)")
rep("else [RG.x, RG.z] = CY.point(ringMod(P.s + (back ? 70 : -45) * e), 0);", "else [RG.x, RG.z] = atPost(k, g, back ? 70 : -45, 0);")
rep("  ringAt(b); b.inCut = WAY.cut; RG.at = null; const g = ringGoal(b, dt),", "  if (LAND) b.here = spot(b.x, b.z); else { ringAt(b); b.inCut = WAY.cut; } RG.at = null; RG.high = false; const g = ringGoal(b, dt),")
rep("  else if (g.near) { if (!slow) [ang, danger] = freeWay(b, ang, dt);", "  else if (g.near) { if (!slow && !g.high) [ang, danger] = freeWay(b, ang, dt);")
rep("if (a > .8) v = Math.min(v, lerp(26, 8, clamp((a - .8) / .9, 0, 1))); } // the canyon is narrow: turn around slowly", "if (a > .8) v = Math.min(v, lerp(26, RING ? 8 : 15, clamp((a - .8) / .9, 0, 1))); if (g.high) v = Math.max(v, 33); } // the canyon is narrow: turn around slowly")
rep("(1 - Math.exp(-dt * 7)); brush(b, dt);\n  b.slowT", "(1 - Math.exp(-dt * 7)); brush(b, dt); if (LAND) edgeStep(b, dt);\n  b.slowT")
rep("if (CTF) ctfStep(dt); if (RING && simulateBots()) ringPlan(dt);", "if (CTF) ctfStep(dt); if (SPLIT && simulateBots()) ringPlan(dt);")
rep("setupItems(go.raceId); if (RING && simulateBots()) ringStart();", "setupItems(go.raceId); if (SPLIT && simulateBots()) ringStart();")
rep("if (RING) r.tact = r.cut = r.dir = null; }", "if (SPLIT) r.tact = r.cut = r.dir = r.via = r.here = null; }")
# the ramps of the road as ways for the computer players
rep("clearway(f, a + L, a + 200); }\n    else if (kind === 'top')", "clearway(f, a + L, a + 200); if (LAND) ROUTES.push({ f, a, b: a + L + 100, jump: a + L }); }\n    else if (kind === 'top')")
rep("HIGH.push([f, a + 60, 15]); clearway(f, a + 120, a + 165); if (SHROOM)", "HIGH.push([f, a + 60, 15]); clearway(f, a + 120, a + 165); if (LAND) ROUTES.push({ f, a, b: a + 120, jump: a + 48 }); if (SHROOM)")
# for tests
rep("window.__FLIGHT = { clearLine,", "window.__FLIGHT = { LAND, SPLIT, OPEN, FRONT, NAV, spot, landArrow, LANE, atPost, BASES, whereIs, atGate, CROWNS, clearLine,")
open(p,'w').write(s)
