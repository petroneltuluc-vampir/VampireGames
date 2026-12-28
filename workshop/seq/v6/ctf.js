// ================================================================ the forest: capture the flag
// Fly through the flag of the other team to take it and carry it to your own base. Whoever carries a flag loses it when hit
// by a seed, when crashing, or when somebody of the other team catches up and touches the bike. One device decides
// (the only player's, or the host's) and tells the others.
const CT = { score: [0, 0], ev: 0, last: null, st: {}, over: false, sendT: 0, saved: false };
const flagOf = id => FLAGS.find(f => f.at === 'held' && f.by === id) || null; // the flag this racer carries
const meR = () => RACE.list.find(r => r.me), myTeam = () => meR()?.team ?? 0;
const heavy = f => f ? .97 : 1; // a flag slows its carrier down a little
const teamWord = k => TEAMS[k].name.toLowerCase();
// Friends are shared out one by one, or all fly on one side; computer players fill the smaller team.
function shareTeams(list, side) {
  const n = [0, 0]; let k = 0;
  for (const r of list) if (!r.bot) { r.team = side === 'one' ? 0 : k++ % 2; n[r.team]++; }
  for (const r of list) if (r.bot) { r.team = n[1] < n[0] ? 1 : n[0] < n[1] ? 0 : k++ % 2; n[r.team]++; }
  return list;
}
function spawnPose(r) { // in front of the own flag, three side by side, looking into the forest
  const T = TEAMS[r.team], d = r.team ? -1 : 1, row = Math.floor(r.nth / 3), x = T.x + d * (11.5 - row * 6), z = T.z + [0, -3.6, 3.6][r.nth % 3]; return { x, z, yaw: d > 0 ? Math.PI / 2 : -Math.PI / 2, y: groundH(x, z) + 2.1 };
}
function ctfReset() { CT.score = [0, 0]; CT.ev = 0; CT.last = null; CT.st = {}; CT.over = false; CT.saved = false; for (const f of FLAGS) flagHome(f); }
function flagHome(f) { const T = TEAMS[f.k]; f.at = 'home'; f.by = null; f.x = T.x; f.z = T.z; f.t = 0; f.lockT = 0; }
function flagDrop(f, x, z, who) { const d = Math.hypot(x, z), q = d > WORLD_R - 8 ? (WORLD_R - 8) / d : 1; f.at = 'drop'; f.by = null; f.x = x * q; f.z = z * q; f.t = 25; f.lock = who; f.lockT = 2; }
const canAct = r => !r.gone && (r.me ? S.state === 'fly' : !r.crash && RACE.started);
const stat = id => (CT.st[id] ||= [0, 0]); // [flags captured, flags brought back]
function ctfSay(type, k, id) { CT.last = [++CT.ev, type, k, id]; ctfEvent(type, k, id); ctfSend(); }
function ctfSend() { CT.sendT = 1; if (NET.role === 'host') netSend({ t: 'f', id: NET.id, raceId: RACE.id, f: FLAGS.map(f => [f.at, f.by, Math.round(f.x * 10) / 10, Math.round(f.z * 10) / 10]), sc: CT.score, st: CT.st, e: CT.last, o: CT.over ? 1 : 0 }); }
function ctfHeard(m) { // a guest hears how things stand
  if (!Array.isArray(m.f) || !Array.isArray(m.sc)) return;
  m.f.forEach((d, k) => { const f = FLAGS[k]; if (!f || !Array.isArray(d)) return; f.at = ['home', 'held', 'drop'].includes(d[0]) ? d[0] : 'home'; f.by = d[1]; f.x = +d[2] || 0; f.z = +d[3] || 0; });
  CT.score = [m.sc[0] | 0, m.sc[1] | 0]; if (m.st && typeof m.st === 'object') CT.st = m.st;
  if (m.e && m.e[0] > CT.ev) { CT.ev = m.e[0]; if (TEAMS[m.e[2]]) ctfEvent(m.e[1], m.e[2], m.e[3]); }
  if (m.o && !CT.over) { CT.over = true; if (['fly', 'crash', 'count', 'paused'].includes(S.state)) finish(); } // the end comes together with the last score
}
function ctfHit(r) { const f = CTF && simulateBots() && flagOf(r.id); if (f && f.safe <= 0) { const p = posOf(r); flagDrop(f, p.x, p.z, r.id); ctfSay('drop', f.k, r.id); } }
function ctfStep(dt) {
  if (!simulateBots() || CT.over || !RACE.started || S.state === 'done') return;
  for (const f of FLAGS) {
    f.lockT = Math.max(0, f.lockT - dt);
    if (f.at === 'held') {
      const h = racerById(f.by); if (!h || h.gone) { if (h) flagDrop(f, f.x, f.z, null); else flagHome(f); ctfSay('back', f.k, null); continue; }
      const p = posOf(h), B = TEAMS[h.team]; f.x = p.x; f.z = p.z; f.safe -= dt; // the first seconds nobody can take it away
      if (h.me ? S.state === 'crash' : h.crash) { flagDrop(f, p.x, p.z, h.id); ctfSay('drop', f.k, h.id); continue; }
      if (Math.hypot(p.x - B.x, p.z - B.z) < 9) {
        CT.score[h.team]++; stat(h.id)[0]++; flagHome(f); const won = CT.score[h.team] >= LAPS; if (won) CT.over = true; ctfSay('cap', f.k, h.id);
        if (won) { finish(); return; } continue;
      }
      if (f.safe <= 0) for (const r of RACE.list) if (r.team === f.k && canAct(r)) { const q = posOf(r); if (Math.hypot(q.x - p.x, q.z - p.z) < 3.1) { stat(r.id)[1]++; flagHome(f); ctfSay('tag', f.k, r.id); break; } }
      continue;
    }
    for (const r of RACE.list) {
      if (!canAct(r) || (f.lockT > 0 && f.lock === r.id) || (r.team === f.k && f.at === 'home')) continue;
      const p = posOf(r); if (segDist(r.cx ?? p.x, r.cz ?? p.z, p.x, p.z, f.x, f.z) > 5.2) continue;
      if (r.team === f.k) { stat(r.id)[1]++; flagHome(f); ctfSay('ret', f.k, r.id); } else { f.at = 'held'; f.by = r.id; f.safe = 5; ctfSay('take', f.k, r.id); }
      break;
    }
    if (f.at === 'drop' && (f.t -= dt) <= 0) { flagHome(f); ctfSay('back', f.k, null); }
  }
  for (const r of RACE.list) { const p = posOf(r); r.cx = p.x; r.cz = p.z; }
  if ((CT.sendT -= dt) <= 0) ctfSend();
}
function ctfEvent(type, k, id) { // k: whose flag it is about, id: who did it
  const r = racerById(id), me = !!r?.me, mine = k === myTeam(), who = me ? 'You' : r ? r.name : '', c = teamWord(k), score = CT.score[myTeam()] + ' : ' + CT.score[1 - myTeam()];
  if (type === 'take') { if (mine) { sfx.miss(); showMsg('Your flag was taken!', 'Catch ' + who + ', or hit them with a seed', 2); navigator.vibrate?.(120); } else { sfx.gate(); if (me) showMsg('You have the ' + c + ' flag!', 'Fly back to your base', 2); else showMsg(who + ' has the ' + c + ' flag', 'Keep the others away', 1.8); } }
  else if (type === 'cap') { if (mine) { sfx.miss(); showMsg(who + ' got your flag home', score, 2.2); } else { sfx.lap(); showMsg((me ? 'You' : who) + ' captured the ' + c + ' flag!', score, 2.2); } }
  else if (type === 'drop') { if (mine) { sfx.pick(1); showMsg(who + ' lost your flag', 'Fly over it to bring it back', 1.8); } else { sfx.thud(); showMsg(me ? 'You lost the flag!' : who + ' lost the flag', 'Pick it up before they do', 1.8); } }
  else if (type === 'tag' || type === 'ret') { if (mine) { sfx.gate(); showMsg(me ? 'You saved your flag!' : who + ' saved your flag', 'It is back at your base', 1.8); } else { sfx.miss(); showMsg('They have their flag back', type === 'tag' ? who + ' caught the carrier' : '', 1.6); } }
  else if (type === 'back') showMsg('The ' + c + ' flag is back at its base', '', 1.2);
}
function ctfDraw(now) {
  const my = myTeam();
  for (const f of FLAGS) {
    f.beam.uniforms.a.value = .12 + .8 * clamp((Math.hypot(TEAMS[f.k].x - S.x, TEAMS[f.k].z - S.z) - 15) / 90, 0, 1); // the beam shows the way from afar
    const h = f.at === 'held' ? racerById(f.by) : null, g = f.mesh, T = TEAMS[f.k]; let sy = 7.5;
    if (h) {
      const p = posOf(h), yaw = p.yaw; g.position.set(p.x - Math.sin(yaw) * 1.5, p.y - .3, p.z - Math.cos(yaw) * 1.5); g.rotation.set(0, yaw + Math.PI / 2, 0); g.scale.setScalar(.62); f.wind.value = 1.7; sy = 4.6; // the cloth flies backwards
    } else { const y = groundH(f.x, f.z); g.position.set(f.x, y, f.z); g.rotation.set(f.at === 'drop' ? .22 : 0, f.k ? 2.6 : .5, 0); g.scale.setScalar(1.15); f.wind.value = 1; }
    const d = Math.hypot(g.position.x - camera.position.x, g.position.z - camera.position.z), z = Math.max(1.4, d * .045); g.visible = S.state !== 'menu' || d < 120;
    f.sign.visible = S.state !== 'menu' && !(h && h.me) && d > 24; f.sign.position.set(g.position.x, g.position.y + sy + z * .3, g.position.z); f.sign.scale.set(z, z, 1); f.sign.material.opacity = f.at === 'home' ? .85 : .7 + .3 * Math.sin(now / 130);
  }
}
// what to do now, and where: [x, z, text, colour]
function ctfAim() {
  const me = meR(), my = myTeam(), mine = FLAGS[my], other = FLAGS[1 - my], h = mine.at === 'held' && racerById(mine.by), m = other.at === 'held' && racerById(other.by), C = TEAMS[my].col, O = TEAMS[1 - my].col;
  if (me && flagOf(me.id)) return [TEAMS[my].x, TEAMS[my].z, 'Bring it to your base', C];
  if (h) { const p = posOf(h); return [p.x, p.z, 'Catch ' + h.name, C]; }
  if (mine.at === 'drop') return [mine.x, mine.z, 'Save your flag', C];
  if (m) { const p = posOf(m); return [p.x, p.z, 'Protect ' + m.name, O]; }
  return [other.x, other.z, other.at === 'drop' ? 'Pick up the ' + teamWord(1 - my) + ' flag' : 'Take the ' + teamWord(1 - my) + ' flag', O];
}
function ctfHud(now) {
  const my = myTeam(), sc = `<b style="color:${TEAMS[my].col}">${TEAMS[my].name} ${CT.score[my]}</b> : <b style="color:${TEAMS[1 - my].col}">${CT.score[1 - my]} ${TEAMS[1 - my].name}</b>`; if (CT.html !== sc) $('tBest').innerHTML = CT.html = sc;
  $('tLap').textContent = ENDLESS ? '' : LAPS === 1 ? 'The first flag wins' : 'First to ' + LAPS; $('tPlace').textContent = 'You fly for ' + TEAMS[my].name; $('tGates').textContent = ''; drawRadar(now);
  const [x, z, t, c] = ctfAim(), d = Math.hypot(x - S.x, z - S.z), s = t + ' · ' + Math.round(d / 10) * 10 + ' m';
  if (now > (S.aimT || 0) || now < S.aimT - 500) { S.aimT = now + 160; S.way = NAV.to(S.x, S.z, x, z, 66); } const [wx, wz] = S.way; // the arrow shows the way through the valleys
  $('arrow').style.transform = 'rotate(' + (-(Math.atan2(wx - S.x, wz - S.z) - S.yaw) * 180 / Math.PI).toFixed(1) + 'deg)'; $('arrow').firstElementChild.setAttribute('fill', c);
  if ($('aim').textContent !== s) { $('aim').textContent = s; $('aim').style.color = c; }
}
function ctfRadar(g, edge, now) {
  TEAMS.forEach((T, k) => { const [a, b] = edge(T.x, T.z); g.strokeStyle = T.col; g.lineWidth = 3; g.beginPath(); g.arc(a, b, 9, 0, 7); g.stroke(); });
  FLAGS.forEach(f => { const [a, b] = edge(f.x, f.z), z = f.at === 'home' ? 1 : 1.25 + .2 * Math.sin(now / 130); g.fillStyle = TEAMS[f.k].col; g.strokeStyle = '#fff'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(a - 3 * z, b + 9 * z); g.lineTo(a - 3 * z, b - 9 * z); g.lineTo(a + 10 * z, b - 4 * z); g.lineTo(a - 3 * z, b + z); g.fill(); g.stroke(); });
}
// Computer players: some go for the flag, some stay near their own; everybody chases a thief.
function ctfGoal(b, dt) {
  const T = TEAMS[b.team], d1 = b.team ? -1 : 1, E = TEAMS[1 - b.team], mine = FLAGS[b.team], other = FLAGS[1 - b.team], have = b.have ? b.have[0] + b.have[1] : 0;
  if ((b.goalT = (b.goalT || 0) - dt) <= 0) {
    const mates = RACE.list.filter(r => r.team === b.team && !r.gone); b.role = mates.length > 1 && b.nth % 2 === 1 && Math.random() < .55 ? 'guard' : Math.random() < .88 ? 'raid' : 'guard';
    b.goalT = rnd2(14, 26); b.laneZ = [-170, -75, 75, 170][Math.random() * 4 | 0]; b.spot = Math.random() * 6.3;
  }
  // far away: by one of several ways; close by: straight to it
  const via = (x, z) => Math.abs(x - b.x) > 330 && Math.abs(b.z - b.laneZ) > 40 ? [x > b.x ? -90 : 90, b.laneZ] : [x, z];
  const turn = (x, z) => { // a point inside the turning circle would only be circled around: fly on, then turn back
    const dx = x - b.x, dz = z - b.z, d = Math.hypot(dx, dz), off = Math.abs(wrapA(Math.atan2(dx, dz) - b.yaw)); if ((b.onT = (b.onT || 0) - dt) > 0) return [b.x + Math.sin(b.yaw) * 60, b.z + Math.cos(b.yaw) * 60];
    if (d < 45 && Math.sin(Math.min(off, 1.57)) * 2 * 15 > d + 4) b.onT = 1.1; return [x, z];
  };
  const lead = r => { const p = posOf(r), d = Math.hypot(p.x - b.x, p.z - b.z), t = Math.min(2.2, d / 60); return [p.x + Math.sin(p.yaw) * p.v * t, p.z + Math.cos(p.yaw) * p.v * t]; };
  if (flagOf(b.id)) return via(T.x, T.z);
  const near = (x, z) => RACE.list.filter(r => r.team === b.team && r !== b && !r.gone && !flagOf(r.id)).every(r => { const p = posOf(r); return Math.hypot(p.x - x, p.z - z) > Math.hypot(b.x - x, b.z - z); });
  const thief = mine.at === 'held' && racerById(mine.by);
  if (thief) { const p = posOf(thief); if (b.role === 'guard' ? Math.hypot(p.x - b.x, p.z - b.z) < 260 : near(p.x, p.z)) return lead(thief); }
  if (mine.at === 'drop' && near(mine.x, mine.z)) return turn(mine.x, mine.z);
  if (other.at === 'drop' && (b.role === 'raid' || near(other.x, other.z))) return turn(other.x, other.z);
  // on the way: pick up seeds that lie ahead
  if (b.want && (b.want.wait > 0 || Math.hypot(b.want.x - b.x, b.want.z - b.z) < 7)) b.want = null;
  if ((b.lookT = (b.lookT || 0) - dt) <= 0) { b.lookT = 1.4; const w = have < 4 ? nextSpore(b, b.role === 'guard' && have < 2 ? .5 : .88) : null; b.want = w && Math.hypot(w.x - b.x, w.z - b.z) < 60 ? w : null; }
  if (b.want && !(b.role === 'raid' && Math.hypot(other.x - b.x, other.z - b.z) < 90)) return [b.want.x, b.want.z];
  const carrier = other.at === 'held' && racerById(other.by); if (b.role === 'raid' && carrier) { const q = RACE.list.filter(r => r.team !== b.team && !r.gone).sort((p, r) => Math.hypot(posOf(p).x - posOf(carrier).x, posOf(p).z - posOf(carrier).z) - Math.hypot(posOf(r).x - posOf(carrier).x, posOf(r).z - posOf(carrier).z))[0]; if (q) return lead(q); }
  if (b.role === 'raid') return Math.hypot(E.x - b.x, E.z - b.z) < 110 ? turn(other.x, other.z) : via(other.x, other.z);
  // guard: wide circles around the own base
  const gx = T.x + d1 * 25, a = Math.atan2(b.x - gx, b.z - T.z) + .75, q = 62; return Math.hypot(b.x - gx, b.z - T.z) > 150 ? via(T.x, T.z) : [gx + Math.sin(a) * q, T.z + Math.cos(a) * q];
}
function ctfFinish() {
  const my = myTeam(), a = CT.score[my], b = CT.score[1 - my], foes = RACE.list.some(r => r.team !== my), n = stat(meR()?.id || 'me'); S.rec = false;
  if (!CT.saved && foes && !ENDLESS && Math.max(a, b) >= LAPS) { CT.saved = true; const w = store.get('ctf', { n: 0, w: 0 }); w.n++; if (a > b) w.w++; store.set('ctf', w); }
  CT.title = a > b ? 'Your team wins!' : a < b ? TEAMS[1 - my].name + ' wins' : 'A draw'; $('dTitle').textContent = CT.title; $('dTime').textContent = a + ' : ' + b;
  const bits = ['You captured ' + n[0] + (n[0] === 1 ? ' flag' : ' flags') + ' and saved yours ' + (n[1] === 1 ? 'once' : n[1] + ' times'), S.hits + (S.hits === 1 ? ' hit' : ' hits'), 'time ' + fmt(S.t)]; if (S.crashes) bits.push(S.crashes + (S.crashes === 1 ? ' crash' : ' crashes'));
  $('dInfo').textContent = bits.join(' · ') + '.';
}
function ctfResults(tb) {
  const list = RACE.list.filter(r => !r.gone).sort((p, q) => CT.score[q.team] - CT.score[p.team] || p.team - q.team || stat(q.id)[0] - stat(p.id)[0]);
  for (const r of list) {
    const tr = document.createElement('tr'), s = stat(r.id), h = (r.me ? S : r).hits | 0; if (r.me) tr.className = 'me';
    tr.innerHTML = `<td style="color:${TEAMS[r.team].col}">●</td><td></td><td class="small" style="text-align:right">${s[0]} captured, ${s[1]} saved, ${h} hit${h === 1 ? '' : 's'}</td>`;
    tr.children[1].textContent = r.me ? (NET.role ? NET.name + ' (you)' : 'You') : r.name + (r.bot ? ' (computer)' : ''); tb.append(tr);
  }
}

