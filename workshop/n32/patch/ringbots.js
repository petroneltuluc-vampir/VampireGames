// ================================================================ the computer players on the loop
// Twice a second each team shares out its tasks: somebody attacks, the others guard the entrances. A person who floats at an entrance guards it as well; then a computer player attacks instead.
// push: now and then one more goes along to attack. RG: where a computer player wants to go, and how fast (null: as fast as it can; 0: it floats, and looks to x, z); near: straight to it, not along the road
const RP = { t: 0, push: [{ on: false, t: 45 }, { on: false, t: 65 }] }, RG = { x: 0, z: 0, v: null, near: false }, upAndAbout = r => !r.gone && !(r.me ? S.state === 'crash' : r.crash);
function ringPlan(dt) {
  if ((RP.t -= dt) > 0) return; RP.t = .5; const L = RACE.list.filter(r => !r.gone), gate = g => CY.passes[g].s;
  for (const r of L) { const p = posOf(r); r.rs = CY.loc(p.x, p.z).s; } for (const f of FLAGS) f.rs = CY.loc(f.x, f.z).s; // where on the loop everybody is
  for (const k of [0, 1]) {
    const team = L.filter(r => r.team === k), bots = team.filter(r => r.bot), foes = L.filter(r => r.team !== k && upAndAbout(r)), n = team.length, P = RP.push[k]; if (!bots.length) continue;
    if ((P.t -= .5) <= 0) { P.on = !P.on; P.t = n === 1 ? P.on ? rnd2(80, 120) : rnd2(15, 30) : P.on ? rnd2(40, 65) : rnd2(35, 70); }
    const kept = [0, 1].map(g => team.some(r => !r.bot && posOf(r).v < 12 && ringHome(r.rs) === k && Math.abs(ringOff(r.rs, gate(g))) < 90)), people = n - bots.length - kept.filter(Boolean).length; // people: how many of them are out to attack
    const raid = n === 1 ? +P.on : clamp((n > 3 ? 2 : 1) + P.on - people, people > 0 ? 0 : 1, bots.length), goal = TEAMS[1 - k].s;
    // whoever is closest to the other flag attacks; whoever is on the way already rather goes on
    const rank = b => (flagOf(b.id) ? 9 : 0) - Math.abs(ringOff(b.rs, goal)) / 1000 + (b.role === 'raid' ? .5 : 0) + (ringHome(b.rs) !== k ? .6 : 0) - (b.crash ? .4 : 0), A = bots.map(b => [rank(b), b]).sort((p, q) => q[0] - p[0]).map(q => q[1]);
    A.forEach((b, i) => { const role = i < raid ? 'raid' : 'guard'; if (b.role !== role) { b.role = role; b.whim = rnd2(-260, 260); b.tact = b.dir = null; } });
    // the guards share the entrances. Nobody goes where a person stands already; a single one goes where the enemies are closer
    const G = A.slice(raid), free = [0, 1].filter(g => !kept[g]), half = s => ringOff(TEAMS[k].s, s), far = (s, g) => Math.abs(half(s) - half(gate(g))), danger = g => Math.max(-2000, ...foes.map(f => -(ringHome(f.rs) === k ? far(f.rs, g) : Math.abs(ringOff(f.rs, gate(g)))))), hot = danger(0) === danger(1) ? null : danger(0) > danger(1) ? 0 : 1;
    if (free.length === 2 && G.length > 1) { const c = (b, g) => far(b.rs, g) - (b.pass === g ? 140 : 0), [p, q] = G, swap = c(p, 1) + c(q, 0) < c(p, 0) + c(q, 1); p.pass = swap ? 1 : 0; q.pass = swap ? 0 : 1; }
    G.forEach((b, i) => {
      if (free.length === 2 && i < 2 && G.length > 1) ; else if (free.length === 1 && !i) b.pass = free[0];
      else if (b.pass == null) b.pass = hot ?? (Math.random() < .5 ? 0 : 1); else if (danger(1 - b.pass) > danger(b.pass) + 260) b.pass = 1 - b.pass;
      b.second = G.some((o, j) => j < i && o.pass === b.pass);
    });
  }
}
const ringGap = (b, r) => Math.abs(ringOff(b.idx, r.rs ?? b.idx));
const ringFirst = (b, s) => !RACE.list.some(r => r !== b && r.bot && r.team === b.team && upAndAbout(r) && !flagOf(r.id) && Math.abs(ringOff(r.idx, s)) < Math.abs(ringOff(b.idx, s))); // no other computer player of the team is closer
function ringGoal(b, dt) {
  const k = b.team, T = TEAMS[k], E = TEAMS[1 - k], mine = FLAGS[k], other = FLAGS[1 - k], thief = mine.at === 'held' && racerById(mine.by), mate = other.at === 'held' && racerById(other.by);
  if (!b.role || b.rs == null) { b.dir ||= ringWith(b, 1) < 0 ? -1 : 1; return ringRun(b, dt); }
  if ((b.eyeT = (b.eyeT || 0) - dt) <= 0) { // five times a second it looks around: the closest enemy with nothing in between
    b.eyeT = .2; b.eye = null; let bd = 130; for (const r of RACE.list) { if (r.team === k || !canHit(r)) continue; const q = posOf(r), d = Math.hypot(q.x - b.x, q.z - b.z); if (d < bd && clearLine(b.x, b.z, q.x, q.z, b.y, q.y)) { bd = d; b.eye = r; } }
  }
  if (flagOf(b.id)) return ringTo(b, T.x, T.z, T.s, dt); // home with it
  if (thief) {
    const d = ringGap(b, thief); if (b.role === 'guard' && ringHome(thief.rs ?? T.s) === k && ringHome(b.idx) === k) return d < 60 ? ringHunt(b, thief, dt) : ringPost(b, true, dt); // the thief has to get out through one of the two entrances
    if (d < 450 || ringFirst(b, thief.rs ?? T.s)) return ringHunt(b, thief, dt);
  }
  if (mine.at === 'drop' && ringFirst(b, mine.rs ?? T.s)) return ringTo(b, mine.x, mine.z, mine.rs ?? T.s, dt);
  if (other.at === 'drop' && (b.role === 'raid' || ringGap(b, other) < 400 && ringFirst(b, other.rs ?? E.s))) return ringTo(b, other.x, other.z, other.rs ?? E.s, dt);
  if (b.role === 'guard') {
    const P = CY.passes[b.pass], e = ringIn(k, b.pass); let foe = null, fd = 175, calm = true;
    for (const r of RACE.list) { if (r.team === k || r.rs == null || !upAndAbout(r)) continue; const d = ringGap(b, r); if (Math.abs(ringOff(r.rs, P.s)) < 340) calm = false; if (ringHome(r.rs) === k && ringFar(P.s, r.rs, e) < 400 && d < fd) { fd = d; foe = r; } }
    if (foe) return ringHunt(b, foe, dt); // somebody has got in: after them, but not too far away from the entrance
    if (calm && b.hp + b.sh < 90) { // little energy left and nobody near: fetch a shield
      if (!b.want || b.want.wait > 0) { b.want = null; let bd = 170; for (const it of ITEMS.list) if (it.kind < 2 && !it.high && it.wait <= 0 && ringHome(it.idx) === k) { const d = Math.abs(ringOff(P.s, it.idx)); if (d < bd) { bd = d; b.want = it; } } }
      if (b.want) return ringTo(b, b.want.x, b.want.z, b.want.idx % LOOP, dt);
    }
    return ringPost(b, false, dt);
  }
  if (mate && mate !== b && mate.rs != null) { // one of us has the flag: along with them, and at whoever comes close to them
    let foe = null, fd = 100; for (const r of RACE.list) if (r.team !== k && r.rs != null && upAndAbout(r)) { const d = Math.abs(ringOff(r.rs, mate.rs)); if (d < fd) { fd = d; foe = r; } } if (foe && ringGap(b, foe) < 260) return ringHunt(b, foe, dt);
    const p = posOf(mate), i = Math.round(mate.rs) % LOOP, e = Math.sin(p.yaw) * PATH_TX[i] + Math.cos(p.yaw) * PATH_TZ[i] < 0 ? -1 : 1, ahead = ringOff(mate.rs, b.idx) * e;
    if (Math.abs(ahead) > 500) return ringTo(b, p.x, p.z, mate.rs, dt); b.dir = e; ringRun(b, dt); if (ahead > 70) RG.v = 24; return RG;
  }
  // to the other flag. When somebody guards the entrance, some stop in front of it first and shoot, some race through
  ringTo(b, other.x, other.z, other.rs ?? E.s, dt); if (RG.near || ringHome(b.idx) !== k) return RG;
  const P = CY.passes.find(p => ringFar(b.idx, p.s, b.dir) < 170); if (!P) { b.tact = null; return RG; } const q = ringFar(b.idx, P.s, b.dir); if (q > 108 || q < 34) return RG;
  if (!RACE.list.some(r => r.team !== k && r.rs != null && upAndAbout(r) && ringHome(r.rs) !== k && Math.abs(ringOff(r.rs, P.s)) < 48)) return RG;
  if (!b.tact) { b.tact = Math.random() < .4 ? 'rush' : 'duel'; b.duelT = rnd2(4, 9); }
  if (b.tact === 'duel' && (b.duelT -= dt) > 0 && b.hp > 30) { const o = b.eye ? posOf(b.eye) : P; RG.x = o.x; RG.z = o.z; RG.v = 0; } return RG;
}
function ringDir(b, s) { // which way round? The shorter one. Enemies at an entrance, an own shield wall across the road and having to turn around count like a detour
  const has = !!flagOf(b.id); let best = 1, bc = 1e9;
  for (const e of [1, -1]) {
    const d = ringFar(b.idx, s, e); let c = d + (ringWith(b, e) < -.2 ? 110 : 0) + (has ? 0 : (b.whim || 0) * e) - (b.dir === e ? 160 : 0);
    for (const P of CY.passes) if (ringFar(b.idx, P.s, e) < d) for (const r of RACE.list) if (r.team !== b.team && r.rs != null && upAndAbout(r) && Math.abs(ringOff(r.rs, P.s)) < 80) c += has ? 420 : 240;
    for (const w of WALLS) if (w.shut && (w.by === b.id || racerById(w.by)?.team === b.team) && ringFar(b.idx, w.rs ??= CY.loc(w.x, w.z).s, e) < d) c += 1800;
    if (c < bc) { bc = c; best = e; }
  } return best;
}
function ringTo(b, x, z, s, dt) { // to a place: along the loop, and straight to it as soon as nothing is in between
  const d = Math.hypot(x - b.x, z - b.z); if ((b.seeT = (b.seeT || 0) - dt) <= 0) { b.seeT = .15; b.open = d < 95 && Math.abs(ringOff(b.idx, s)) < 95 && openWay(b.x, b.z, x, z, 1.5); }
  if (b.open && d < 100) { RG.x = x; RG.z = z; RG.near = true; RG.v = null; return RG; }
  if ((b.dirT = (b.dirT || 0) - dt) <= 0 || !b.dir) { b.dirT = 1; b.dir = ringDir(b, s); } return ringRun(b, dt);
}
function ringHunt(b, r, dt) { // after somebody: to where they will be
  const p = posOf(r), d = Math.hypot(p.x - b.x, p.z - b.z), off = ringOff(b.idx, r.rs ?? b.idx);
  if (b.eye === r && d < 100 || d < 14) { let X = p.x, Z = p.z; for (let i = 0; i < 2; i++) { const t = Math.min(1.8, Math.hypot(X - b.x, Z - b.z) / 42); X = p.x + Math.sin(p.yaw) * p.v * t; Z = p.z + Math.cos(p.yaw) * p.v * t; } RG.x = X; RG.z = Z; RG.near = true; RG.v = null; return RG; }
  if (Math.abs(off) > 12 || !b.dir) b.dir = off < 0 ? -1 : 1; return ringRun(b, dt);
}
function ringPost(b, back, dt) { // at its entrance, on its own side of the shield: it floats a little beside the opening and looks through it. back: a thief is on the way out, then it floats in front of the opening and looks the other way
  const P = CY.passes[b.pass], e = ringIn(b.team, b.pass), side = b.post ||= Math.random() < .5 ? -1 : 1, s = ringMod(P.s + e * (back ? 9 : b.second ? 32 : 20)), [x, z] = CY.point(s, back ? 0 : side * 5.6), d = Math.hypot(x - b.x, z - b.z);
  b.dodgeT = Math.max(0, (b.dodgeT || 0) - dt); if (!back && b.hurtT > 0 && b.dodgeT <= 0) { b.post = -side; b.dodgeT = rnd2(2.2, 4.5); } // hit: over to the other side
  if (d > (floating(b) ? 7 : 3.5)) { ringTo(b, x, z, s, dt); if (RG.near) RG.v = Math.max(7, Math.sqrt(30 * Math.max(0, d - 2.5))); return RG; }
  if (b.eye) { const q = posOf(b.eye), t = Math.hypot(q.x - b.x, q.z - b.z) / LASER.speed; RG.x = q.x + Math.sin(q.yaw) * q.v * t; RG.z = q.z + Math.cos(q.yaw) * q.v * t; } else [RG.x, RG.z] = CY.point(ringMod(P.s + (back ? 70 : -45) * e), back ? 0 : -2 * side);
  RG.near = true; RG.v = 0; return RG;
}
function ringRun(b, dt) { // along the loop, in its own lane
  const e = b.dir ||= 1, s = b.idx; RG.near = false; RG.v = null;
  for (const C of CUTS) { // the narrow ways: it makes up its mind before one begins
    if (s > C.a + 20 && s < C.b - 20) { b.cut = b.inCut; break; } const q = ringFar(s, e > 0 ? C.a : C.b, e);
    if (q < 75) { if (b.cutKey !== C) { b.cutKey = C; b.cut = Math.random() < .2 + .25 * b.skill ? C : null; } break; } if (b.cutKey === C) b.cutKey = null; if (b.cut === C && (s < C.a - 5 || s > C.b + 5)) b.cut = null;
  }
  if ((b.laneT = (b.laneT || 0) - dt) <= 0) { b.lane = rnd2(-3, 3); b.laneT = rnd2(2, 5); }
  if (b.sh < 75 || !b.walls) for (const it of ITEMS.list) { if (it.wait > 0 || !(it.kind === 2 ? !b.walls && (!it.high.cut || it.high.cut === b.cut) : b.sh < 75) || Math.abs(it.lat) > 4.5) continue; const a = itemAhead(it, s) * e; if (a > 8 && a < 45) { b.lane = it.lat; b.laneT = 1; break; } } // the next item
  const [px, pz, dx, dz] = wayAt(ringMod(s + e * (12 + Math.round(b.v * .45))) + LOOP, b.cut), l = CY.passes.some(P => Math.abs(ringOff(s, P.s)) < 55) ? clamp(b.lane, -2.4, 2.4) : b.lane * (b.cut ? .5 : 1); RG.x = px - dz * l; RG.z = pz + dx * l;
  if (WALLS.length) { const w = wallAround(b); if (w) [RG.x, RG.z] = w; } return RG;
}
function ringDrive(b, dt) {
  ringAt(b); b.inCut = WAY.cut; const g = ringGoal(b, dt), still = g.v === 0, slow = still || g.v != null && g.v < 16, D = Math.hypot(g.x - b.x, g.z - b.z); let ang = wrapA(Math.atan2(g.x - b.x, g.z - b.z) - b.yaw), steer, danger = 0;
  if (still) steer = clamp(-ang * 3, -1, 1);
  else if (g.near) { if (!slow) [ang, danger] = freeWay(b, ang, dt); steer = clamp(-ang * 2.6, -1, 1); }
  else { const q = dodge(b, 28, b.steer * .75 / Math.max(b.v, 14), 1.5); danger = q[1]; steer = clamp(-ang * 2.4, -1, 1) + q[0]; }
  b.wob += dt; steer = clamp(steer + (still ? 0 : Math.sin(b.wob * 1.7) * .12 * (1 - b.skill)), -1, 1); b.steer += (steer - b.steer) * (1 - Math.exp(-dt * (5 + b.skill * 6)));
  const a = Math.abs(ang); let v = 0; if (!still) { v = Math.min(g.v ?? 99, lerp(BASEV - 4, MAXV, b.skill) * (1 - Math.min(.35, a * .45)) * (1 - danger * .3)); if (g.near && a > .35) v = Math.min(v, Math.max(8, .9 * D / Math.sin(Math.min(a, 1.57)))); if (a > .8) v = Math.min(v, lerp(26, 8, clamp((a - .8) / .9, 0, 1))); } // the canyon is narrow: turn around slowly
  b.hov = slow; b.v += clamp(v * heavy(flagOf(b.id)) - b.v, -22 * dt, 14 * dt); b.yaw -= b.steer * 1.85 * (1.15 - .3 * clamp(b.v / MAXV, 0, 1)) * dt * (b.air ? .7 : 1);
  b.x += Math.sin(b.yaw) * b.v * dt; b.z += Math.cos(b.yaw) * b.v * dt; deckStep(b, dt); fly(b, dt, floating(b) ? Math.sin(b.t * 1.7) * .2 : 0); b.bank += (b.steer * .55 * clamp(b.v / 22, .25, 1) - b.bank) * (1 - Math.exp(-dt * 7)); brush(b, dt);
  b.slowT = slow && !still ? (b.slowT || 0) + dt : 0; if (held(b, dt) || b.slowT > 9) { b.slowT = 0; putBack(b); b.invuln = 1.5; b.dir = null; }
  const ram = b.ram; b.ram = false; if (b.invuln > 0) b.invuln -= dt; else if (ram || collide(b.x, b.z, .75, b.y) < 0) { b.crash = true; b.crashT = 1.3; b.crashes++; }
}
