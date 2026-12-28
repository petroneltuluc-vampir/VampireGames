# wishes 1 to 3: helpers with ten rounds, Claw takes energy, Claw turns to the attacker, walk / run / jump
from patch import rep, css, body

# ---------- helpers: a battery lasts ten bags or ten attacks ----------
rep("const BAG = 20, BAGS = 10,", "const ROUNDS = 10; /* a battery lasts for ten bags of blood or for ten attacks */ const BAG = 20, BAGS = 10,")
rep("wild('r', 40, 80); wild('f', 45, 85);\n}", "wild('r', 40, 80); wild('f', 45, 85); wild('r', 30, 70);\n}")
rep("{ mine: 0, hp: 8, off: 0, hy: 2.5, tilt: 0, roll: 0, vx: 0, vy: 0, vz: 0, sc: 1, st: 'wait', led: [...WILD], hack: 0, d: dist(p, G.me.p) }", "{ mine: 0, left: 0, low: 0, hp: 8, off: 0, hy: 2.5, tilt: 0, roll: 0, vx: 0, vy: 0, vz: 0, sc: 1, st: 'wait', led: [...WILD], hack: 0, d: dist(p, G.me.p) }")
rep("for (const e of l) if (!e.mine && !e.odd && Math.abs(e.p.y - m.p.y) < 6)", "for (const e of l) if (!e.mine && !e.odd && !e.low && Math.abs(e.p.y - m.p.y) < 6)")
rep("  e.mine = 1; e.his = e.hack = 0; e.hp = dogHp();", "  e.mine = 1; e.left = ROUNDS; e.his = e.hack = e.low = 0; e.hp = dogHp();")
rep("n > 1 ? n + ' dogs guard you now.' : 'It walks around you and keeps zombies and vampires off your back.', 2.6)", "(n > 1 ? n + ' dogs guard you now. ' : '') + 'It stops ' + ROUNDS + ' attacks. Then it has to charge.', 2.8)")
rep("'It fetches blood bags from the nearest ambulance. ' + BAG + ' energy each.', 2.8)", "'It brings you ' + ROUNDS + ' blood bags, ' + BAG + ' energy each. Then it has to charge.', 3)")
rep("/* ---------- the whole system, once per step ---------- */\nfunction robots(dt) {", """/* ---------- the battery: ten rounds, then the helper leaves you and goes to charge ---------- */
function used(e) {
  if (!e.mine) return; if (--e.left > 0) { if (e.left === 3) sfx.low(e); return; } const dog = e.k === 'r', who = dog && G.story && e.named ? dogName(ST.dog) : dog ? 'Your dog' : 'Your drone';
  Object.assign(e, { mine: 0, low: 1, named: 0, guard: null, foe: null, keep: 0, hack: 0, hy: 0, st: 'low', t: 0, off: 0 }); if (use && use.e === e) use = null; sfx.low(e); setTimeout(() => sfx.low(e), 420); say(who + ' has an empty battery', 'It leaves to charge. Hack another one.', 2.8);
}
function leave(e, dt, m) {
  e.t += dt; if (e.k === 'r') { const w = wayTo(e, true); step(e, w ? w[0] : e.p.x - m.p.x, w ? w[1] : e.p.z - m.p.z, 5.2, dt, 6); return; }
  if (e.tx == null) { const a = Math.atan2(e.p.x - m.p.x, e.p.z - m.p.z) + rand(-.6, .6); e.tx = clamp(e.p.x + Math.sin(a) * 110, 8 - EDGE, EDGE - 8); e.tz = clamp(e.p.z + Math.cos(a) * 110, 8 - EDGE, EDGE - 8); } flyTo(e, dt, e.tx, 19, e.tz, 11);
}
/* ---------- the whole system, once per step ---------- */
function robots(dt) {""")
rep("if (!e.mine && !e.keep && e.d > 135) l.splice(i, 1); const c = e.odd ? VIOLET : e.mine ? MINE : e.his ? [1, .02, .03] : WILD,", "if (!e.mine && !e.keep && (e.d > 135 || e.low && (e.d > 80 || e.t > 25))) l.splice(i, 1); const bl = Math.sin(U.t.value * 9) > 0, c = e.odd ? VIOLET : e.low ? bl ? [.7, .02, .01] : [.04, .01, .01] : e.mine ? e.left < 4 && bl ? [1, .3, .02] : MINE : e.his ? [1, .02, .03] : WILD,")
rep("if (G.r.length - crew(G.r) < 3) wild('r', 45, 100); if (G.f.length - crew(G.f) < 2) wild('f', 45, 100); }", "const fresh = l => l.filter(e => !e.mine && !e.low && !e.odd).length; if (fresh(G.r) < 4) wild('r', 40, 95); if (fresh(G.f) < 3) wild('f', 40, 95); }")
rep("G.f.forEach(e => e.odd ? 0 : e.mine ? drone(e, dt, m) :", "G.f.forEach(e => e.odd ? 0 : e.mine ? drone(e, dt, m) : e.low ? leave(e, dt, m) :")
rep("if (!e.mine && !e.odd && e.d < 13 && !G.told['m' + e.k]", "if (!e.mine && !e.odd && !e.low && e.d < 13 && !G.told['m' + e.k]")
rep("if (!e.mine) { if (e.his) hisDog(e, dt, m); else if (e.hack)", "if (!e.mine) { if (e.his) hisDog(e, dt, m); else if (e.low) leave(e, dt, m); else if (e.hack)")
rep("else { if (o.boss) bossPain(o, 4); sfx.snarl(o); } }", "else { if (o.boss) bossPain(o, 4); sfx.snarl(o); } if (!(o.sav > G.t)) { o.sav = G.t + 6; used(e); if (!e.mine) break; } } // one attack stopped")
rep("pop('+' + BAG, 'Your drone brought blood'); e.st = 'wait'; e.t = .25; }", "pop('+' + BAG, e.left > 1 ? 'Your drone brought blood. ' + (e.left - 1) + ' to go' : 'Your drone brought blood'); e.st = 'wait'; e.t = .25; used(e); }")
rep("e.mine = 1; e.named = 1; e.hp = dogHp(); e.led = [...MINE];", "e.mine = 1; e.left = ROUNDS; e.named = 1; e.hp = dogHp(); e.led = [...MINE];")
rep("{ mine: 1, hp: 8, off: 0, hy: 2.5, tilt: 0,", "{ mine: 1, left: ROUNDS, hp: 8, off: 0, hy: 2.5, tilt: 0,")
rep("for (const q of hisDogs()) { q.his = 0; q.mine = 1; q.hp = dogHp(); }", "for (const q of hisDogs()) { q.his = 0; q.mine = 1; q.left = ROUNDS; q.hp = dogHp(); }")
rep("g.fillStyle = e.mine ? '#38e8ff' : '#ffa83a'; g.beginPath(); if (l === G.r)", "g.fillStyle = e.mine ? '#38e8ff' : e.low ? '#7a6a74' : '#ffa83a'; g.beginPath(); if (l === G.r)")
a = "  const n = crew(G.r), f = G.f.filter(e => e.mine), s = n + '|'"; i = body().index(a); j = body().index("\n}", i)
rep(body()[i:j], """  const R = G.r.filter(e => e.mine), f = G.f.filter(e => e.mine), dry = f.length && f.every(e => e.st === 'wait' && !(e.t > 0)), s = [...R, ...f].map(e => e.k + e.left + (e.off > 0 ? 'x' : '')).join() + dry; if (s === hudRobots.k) return; hudRobots.k = s;
  const chip = (e, d) => `<b class="${e.left < 4 ? 'lo' : ''}${e.off > 0 ? ' off' : ''}"><svg viewBox="0 0 24 20"><path d="${d}"/></svg>${e.left}<em style="width:${e.left * 10}%"></em></b>`;
  $('crew').innerHTML = R.map(e => chip(e, 'M3 9H16L18 4L20 6L23 8V10H20L18 13V19H16V14H7V19H5V13L2 6Z')).join('') + f.map(e => chip(e, 'M1 5H10V7H1ZM14 5H23V7H14ZM5 7H7V9H17V7H19V11H15L16 16H14L13 12H11L10 16H8L9 11H5Z')).join('') + (dry ? '<i>no blood nearby</i>' : '');""")
css("#crew { display:flex; align-items:center; gap:9px;", "#crew { display:flex; flex-wrap:wrap; align-items:center; gap:4px 11px;")
css("#crew i { font-style:normal; font-weight:600; }", "#crew i { font-style:normal; font-weight:600; } #crew b { position:relative; padding-bottom:4px; font-variant-numeric:tabular-nums; } #crew em { position:absolute; left:0; bottom:0; height:2.5px; border-radius:2px; background:currentColor; } #crew .lo { color:#ffb03a; } #crew .lo svg { fill:#ffb03a; } #crew .off { opacity:.5; }")
rep("beep: e => play('beep', .55, e),", "beep: e => play('beep', .55, e), low: e => { const v = vol(e.d); tone(880, 860, .11, 'square', .07 * v, 0, 2400); tone(660, 640, .11, 'square', .07 * v, .15, 2400); tone(440, 420, .2, 'square', .08 * v, .3, 2400); },")

# ---------- Claw: takes energy from every vampire, and turns to whoever attacks ----------
rep("function strike() {\n", """/* a claw takes energy from a vampire; as soon as he has less than you, he can be bitten */
function clawVamp(e, dx, dz) {
  const E = Math.floor(G.energy), was = e.e; e.tagP = 1; for (let i = 0; i < 3; i++) sparks(e.p.x, e.p.y + rand(1, 1.6), e.p.z, '#ff2a40', 4, 0); sfx.snarl(e);
  if (e.lord) { if (e.st === 'weak' || e.wing) return; if (e.lord === dracula && S.cand && S.cand.some(q => q > 0)) { if (!S.toldC) { S.toldC = 1; say('The candles protect him', 'Put them out first.', 2.2); } return; } if (e.st === 'lead' || e.st === 'walk') { e.cut = Math.min(1, (e.cut || 0) + .085); if (e.cut >= 1) { e.cut = 0; e.st = 'weak'; e.t = 9; e.wind = 0; sfx.vdie(e); say('You clawed him down', 'Bite him, quickly!', 2.2); } } }
  else if (e.sis) e.cut = Math.min(1.2, (e.cut || 0) + .15);
  else { const n = Math.max(6, Math.round(E * .11 + e.e * .07)) * (e.boss ? .6 : 1); e.e = Math.max(5, Math.round(e.e - n)); e.cut = 1; if (e.e < E && !e.boss) e.e = Math.min(e.e, Math.round(30 + 4.5 * Math.sqrt(E))); } // he has bled a lot: a bite must not double everything
  if (e.lord || e.e < E) { if (was >= E && e.e < E) { e.stun = 1.15; e.wind = 0; e.kx *= .4; e.kz *= .4; tone(520, 260, .35, 'sine', .16, 0, 2400); if (!e.boss) say('Now he is weaker than you', 'Bite him!', 1.8); } return; }
  // a stronger one fights back: after some claws he shakes them off and strikes
  e.stun = .34; e.kx = dx * 6; e.kz = dz * 6; if (G.t - (e.clT ?? -9) > 2.6) e.clN = 0; e.clT = G.t; if (++e.clN >= { easy: 4, normal: 3, hard: 3 }[G.diff]) { e.clN = 0; e.rage = 1.1; e.stun = 0; e.kx = dx * 8; e.kz = dz * 8; e.cd = 0; e.mem = 6; sfx.hiss(e); } else e.cd = Math.max(e.cd, .5);
}
function attacker() { // who is after me: first the one who hit me last, then whoever is about to strike, then the nearest
  const m = G.me; let b = null, bs = 1e9; for (const e of [...G.z, ...G.v, ...hisDogs(), ...(S.big && G.story && S.big.locks > 0 ? [S.big] : [])]) { if (e.held || e.gone || e.wing) continue; const d = dist(e.p, m.p); if (d > (e === S.big ? 4.4 : 3.5) || Math.abs(e.p.y - m.p.y) > 1.8) continue; const s = d - (e === m.by && G.t - m.byT < 2.2 ? 3 : 0) - (e.wind > 0 ? 1.6 : 0) - (e.mem > 0 || e.his ? .8 : 0); if (s < bs) { bs = s; b = e; } } return b;
}
function turnTo(p) { // body at once, and the view follows when he stands outside of it
  const m = G.me, c = G.cam; m.aim = { p, t: .3 }; if (isTouch && c.idle > .3 && Math.abs(wrapA(Math.atan2(p.x - m.p.x, p.z - m.p.z) - c.yaw)) > .8) c.turn = { p, t: .7 };
}
function strike() {
""")
rep("m.cd = .42; m.act = 1; slashT = 1; slashS = -slashS; sfx.swish(); let any = 0; const f = forward(m);", "m.cd = .42; m.act = 1; slashT = 1; slashS = -slashS; sfx.swish(); let any = 0, f = forward(m); { const a = attacker(); if (a) { const d = dist(a.p, m.p) || .01; f = [(a.p.x - m.p.x) / d, (a.p.z - m.p.z) / d]; turnTo(a.p); } }")
rep("e.cd = Math.max(e.cd, .7); if (e.boss) bossPain(e, 5); if (e.k === 'z')", "e.cd = Math.max(e.cd, .7); if (e.boss) bossPain(e, 0); if (e.k === 'v') clawVamp(e, dx, dz); if (e.k === 'z')")
rep("for (const v of G.v) if (v.e >= E0 && !v.held && !v.boss && !v.keep)", "for (const v of G.v) if (v.e >= E0 && !v.held && !v.boss && !v.keep && !v.cut)")
rep("G.life -= n; m.flash = 1; m.calm = 0;", "G.life -= n; m.flash = 1; m.calm = 0; if (from) { m.by = from; m.byT = G.t; }")
# the vampires: one who was clawed shakes it off and rushes at you
rep("if (e.stun > 0) { step(e, 0, 0, 0, dt); continue; } const weak = e.e < E, dy", "if (e.rage > 0) { e.rage -= dt; e.stun = 0; } if (e.stun > 0) { step(e, 0, 0, 0, dt); continue; } const weak = e.e < E, dy")
rep("if (e.wind <= 0) { e.act = 1; e.cd = 1; hurt(22, 'A stronger vampire took your energy.', e); }", "if (e.wind <= 0) { e.act = 1; e.cd = 1; e.rage = 0; hurt(22, 'A stronger vampire took your energy.', e); }")
rep("else { e.wind = 0; chase(e, m.p, 7.05, dt, e.see); } } }", "else { e.wind = 0; chase(e, m.p, e.rage > 0 ? 9.5 : 7.05, dt, e.see); } } }")
# the Lords and the sisters
rep("const T = weak ? Math.max(5, Math.min(E - 3, E * .55)) : E * 1.6 + 60;", "e.cut = Math.max(0, (e.cut || 0) - dt * .01); const T = weak ? Math.max(5, Math.min(E - 3, E * .55)) : lerp(E * 1.6 + 60, E + 4, e.cut);")
rep("const i = S.sis.indexOf(e), strong = S.turn === i; e.r += ((strong ? 1.6 : .6) - e.r) * (1 - Math.exp(-dt * 5)); e.e = Math.max(strong ? 60 : 20, E * e.r);", "const i = S.sis.indexOf(e); e.cut = Math.max(0, (e.cut || 0) - dt * .05); e.r += ((S.turn === i ? 1.6 : .6) - Math.min(e.cut, S.turn === i ? .85 : .3) - e.r) * (1 - Math.exp(-dt * 5)); const strong = S.turn === i && e.r >= 1; e.e = Math.max(strong ? 60 : 20, E * e.r);")
rep("if (e && S.turn !== 1 && S.swapT > 1.1 && e.d < 1.9", "if (e && (S.turn !== 1 && S.swapT > 1.1 || e.r < 1 && e.cut > 0) && e.d < 1.9")
# the number above the head jumps when he is hit
rep("drawTag(t, Math.round(e.e), e.e < E); const s = clamp(d * .085, .75, 4.2) * (innerWidth < innerHeight ? 1.25 : 1);", "drawTag(t, Math.round(e.e), e.e < E); e.tagP = Math.max(0, (e.tagP || 0) - dt * 4); const s = clamp(d * .085, .75, 4.2) * (innerWidth < innerHeight ? 1.25 : 1) * (1 + .4 * (e.tagP || 0));")

# ---------- walking, running, jumping ----------
rep("const SPEED = 7.4, FLY_START", "const SPEED = 7.4, WALKING = 3.1, FLY_START")
rep("const IN = { x: 0, y: 0, hit: 0, fly: 0, keys: {}, hold: 0 };", "const IN = { x: 0, y: 0, hit: 0, fly: 0, run: 0, keys: {}, hold: 0 }, running = () => !!IN.run !== !!(IN.keys.ShiftLeft || IN.keys.ShiftRight); // Shift turns it round for as long as it is held")
rep("function player(dt) {\n", """/* ---------- jumping: in run mode from roof to roof, and over cars and barricades ---------- */
const topOf = (x, z, y) => { let h = Math.max(groundAt(x, z), hAt(x, z)); for (const o of near(x, z)) if (o.h > h && !(o.u && y < o.u) && (o.r ? (x - o.x) ** 2 + (z - o.z) ** 2 < (o.r + .3) ** 2 : x > o.x0 - .3 && x < o.x1 + .3 && z > o.z0 - .3 && z < o.z1 + .3)) h = o.h; return h; };
function jumpTo(m, ux, uz) { // where a jump in this direction lands; null: nothing to jump over
  const y = m.p.y, T = s => topOf(m.p.x + ux * s, m.p.z + uz * s, y), h1 = Math.max(T(.7), T(1)), land = (s, h) => { const p = { x: m.p.x + ux * s, y: h, z: m.p.z + uz * s }; pushOut(p, .4); return Math.abs(topOf(p.x, p.z, h) - h) < .3 && Math.abs(floorAt(p.x, p.z, h + .1) - h) < .3 ? p : null; };
  if (h1 > y + .5) { // something in the way
    if (h1 > y + 3.3) return null; let top = h1; for (let s = 1.3; s < 7.5; s += .3) { const h = T(s); if (h > y + 3.3) break; top = Math.max(top, h); if (h < y + .5 && T(s + .5) < y + .5) { const p = land(s + .75, Math.max(h, hAt(m.p.x + ux * (s + .75), m.p.z + uz * (s + .75)), groundAt(m.p.x + ux * (s + .75), m.p.z + uz * (s + .75)))); if (p) return { p, top }; } }
    for (let s = 1.1; s < 2.4; s += .4) { const h = T(s); if (Math.abs(h - h1) < .2) { const p = land(s + .5, h); if (p) return { p, top: h }; } } return null; } // too long to jump over: up onto it
  if (y > 3 && hAt(m.p.x, m.p.z) > 3 && h1 < y - 1.2) for (let s = 1.2; s < 19; s += .4) { const h = hAt(m.p.x + ux * s, m.p.z + uz * s), q = T(s); if (q > y + 3) return null; if (h < 3 || h > y + (s < 8 ? 2.8 : .6) || h < y - 13) continue; const p = land(s + .9, h); if (p) return { p, top: Math.max(y, h) }; }
  return null;
}
function jump(m, J) {
  const L = Math.hypot(J.p.x - m.p.x, J.p.z - m.p.z), dh = J.p.y - m.p.y; m.hop = { a: { ...m.p }, b: J.p, t: 0, T: clamp(L / 13 + Math.max(0, dh) * .05 + .12, .42, 1.45), hi: Math.max(J.top - Math.max(m.p.y, J.p.y) + .55, .5 + L * .1) }; m.pose = 'jump'; m.pph = 0; m.want = Math.atan2(J.p.x - m.p.x, J.p.z - m.p.z); m.vy = 0; G.stats.jumps = (G.stats.jumps || 0) + 1; sfx.swish(); play('flap', .35, null, .8); for (let i = 0; i < 4; i++) puff(m.p.x + rand(-.3, .3), m.p.y + .1, m.p.z + rand(-.3, .3), { s0: .3, s1: 1, a: .35, life: .45, c: [.3, .25, .28] });
}
function hopping(m, dt) {
  const J = m.hop, k = Math.min(1, (J.t += dt) / J.T); m.p.x = lerp(J.a.x, J.b.x, k); m.p.z = lerp(J.a.z, J.b.z, k); m.p.y = lerp(J.a.y, J.b.y, k * k * .6 + k * .4) + J.hi * 4 * k * (1 - k); m.yaw += wrapA(m.want - m.yaw) * (1 - Math.exp(-dt * 16)); m.pph = k; m.run = 1; m.air = 1; if (k < 1) return;
  const s = Math.sin(m.want), c = Math.cos(m.want); m.hop = null; m.pose = null; m.pph = undefined; m.fade = .22; m.fadeC = 'land'; m.vx = s * SPEED; m.vz = c * SPEED; m.kx = m.kz = 0; m.air = 0; m.vy = 0; m.p.y = J.b.y; m.jcd = .12; sfx.step(0, 1.4); if (J.a.y - J.b.y > 4) { sfx.thud(); G.shake = .1; } for (let i = 0; i < 5; i++) puff(m.p.x + rand(-.4, .4), m.p.y + .1, m.p.z + rand(-.4, .4), { s0: .3, s1: 1.1, a: .4, life: .5, c: [.3, .25, .28] });
}
function player(dt) {
""")
rep("if (IN.fly) { IN.fly = 0; m.bat ? land() : takeOff(); }", "if (IN.fly) { IN.fly = 0; if (m.hop && G.energy >= 5) { m.hop = null; m.pose = null; m.pph = undefined; } m.bat ? land() : takeOff(); } m.jcd = (m.jcd || 0) - dt;")
rep("if (IN.hit > 0) { IN.hit -= dt; if (m.cd <= 0 && !m.bite && !m.lunge)", "if (IN.hit > 0) { IN.hit -= dt; if (m.cd <= 0 && !m.bite && !m.lunge && !m.hop)")
rep("  else step2(m, dx, dz, mag * SPEED, dt, 12);\n", """  else if (m.hop) { hopping(m, dt); return; }
  else {
    const fast = running(), l2 = Math.hypot(dx, dz) || 1; if (fast && mag > .5 && m.v > 4 && !m.air && m.jcd <= 0 && !inChurch(m.p) && !inPorch(m.p)) { m.jcd = .05; if (Math.cos(m.yaw - Math.atan2(dx, dz)) > .7) { const J = jumpTo(m, dx / l2, dz / l2); if (J) { jump(m, J); if (!G.told.jump) { G.told.jump = 1; say('You can jump', 'In run mode you jump from roof to roof and over cars and barricades.', 2.6); } return; } } }
    step2(m, dx, dz, mag * (fast ? SPEED : WALKING), dt, 12);
    if (m.aim) { const a = m.aim; m.yaw += wrapA(Math.atan2(a.p.x - m.p.x, a.p.z - m.p.z) - m.yaw) * (1 - Math.exp(-34 * dt)); if ((a.t -= dt) <= 0) m.aim = null; }
  }
""")
rep("m.fall = 1; m.dieT = G.overT;", "m.fall = 1; m.dieT = G.overT; m.pose = m.hop = null;")
rep("c.idle += dt; if (isTouch || !locked)", "c.idle += dt; if (c.turn) { const q = c.turn; c.yaw += wrapA(Math.atan2(q.p.x - m.p.x, q.p.z - m.p.z) - c.yaw) * (1 - Math.exp(-7 * dt)); if ((q.t -= dt) <= 0 || c.idle < .1) c.turn = null; } if (isTouch || !locked)")
rep("const POSES = { climb: 48, dash: 48, gather: 16, leap: 24, perch: 24, coil: 2, land: 2, kneel: 24 }", "const POSES = { climb: 48, dash: 48, gather: 16, leap: 24, perch: 24, coil: 2, land: 2, kneel: 24, jump: 24 }")
rep("loop: !/leap|coil|land/.test(k) }", "loop: !/leap|coil|land|jump/.test(k) }")
rep("['climb', 'dash', 'gather', 'leap'].some(k =>", "['climb', 'dash', 'gather', 'leap', 'jump'].some(k =>")
rep("  if (k === 'perch') return {", """  if (k === 'jump') { const a = soft(p / .26), b = soft((p - .6) / .4), l = s > 0 ? 1 : 0; // one knee up, arms out like wings, then the feet forward to land
    return { UpperArm: [s * lerp(.4, .95, a) - s * .35 * b, lerp(-.75, .16, a) - .55 * b, lerp(l ? -.6 : .6, -.42, a) + .35 * b], Forearm: [s * lerp(.1, .8, a) - s * .5 * b, lerp(-.3, .3, a) - .45 * b, lerp(.6, -.05, a) + .5 * b], Thigh: l ? [s * .12, lerp(-.5, -.3, a) - .45 * b, lerp(.85, .95, a) - .4 * b] : [s * .16, lerp(-.95, -.66, a) - .1 * b, lerp(-.3, -.75, a) + 1.1 * b], Calf: l ? [s * .05, -.95, lerp(-.4, -.15, a) + .15 * b] : [s * .05, lerp(-.9, -.4, a) - .45 * b, lerp(-.4, -.92, a) + .7 * b], Spine: [0, 1, lerp(.22, .3, a) + .12 * b], Neck: [0, .95, -.08], nod: .12, claw: 1 }; }
  if (k === 'perch') return {""")
# who walks is heard less
rep("let near2 = 1e9, hunters = 0;", "let near2 = 1e9, hunters = 0; const loud = m.bat || m.v > 4.2 ? 1 : m.v > .5 ? .62 : .5, hear = e => e.mem > 0 ? 1 : loud; // who walks is noticed later")
rep("if (!up && (e.d < 24 && e.see || e.d < 7)) { if (e.mem <= 0) { sfx.growl(e);", "if (!up && (e.d < 24 * hear(e) && e.see || e.d < 7 * hear(e))) { if (e.mem <= 0) { sfx.growl(e);")
rep("if (!up && (e.d < 16 && e.see || e.d < 6)) { if (e.mem <= 0) sfx.scream(e);", "if (!up && (e.d < 16 * hear(e) && e.see || e.d < 6 * hear(e))) { if (e.mem <= 0) sfx.scream(e);")
rep("if (!up && (e.d < (weak ? 19 : 28) && e.see || e.d < 7)) { if (e.mem <= 0) sfx.hiss(e);", "if (!up && (e.d < (weak ? 19 : 28) * hear(e) && e.see || e.d < 7 * hear(e))) { if (e.mem <= 0) sfx.hiss(e);")
# the button above the Claw button; Hack and Take stand next to it now
css("#bUse { --q:0%; right:calc(30px + var(--sr)); bottom:calc(140px + var(--sb));", "#bRun { right:calc(32px + var(--sr)); bottom:calc(136px + var(--sb)); width:74px; height:74px; font-size:.8rem; background:rgba(22,74,58,.8); } #bRun svg { width:34px; height:34px; } #bRun.on { background:rgba(34,176,112,.96); border-color:#b8ffd9; box-shadow:0 0 22px rgba(60,240,150,.75); }\n  #bUse { --q:0%; right:calc(122px + var(--sr)); bottom:calc(110px + var(--sb));")
rep("""  <button class="act hide" id="bUse">""", """  <button class="act" id="bRun" aria-pressed="false"><svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="25.5" cy="6.5" r="3.4" fill="currentColor" stroke="none"/><path d="M12 14L19 12L24 15L20 23L26 27L25 35M20 23L16 29L8 30M24 15L28 19L33 18M3 13H8M2 20H9M4 26H7"/></svg><span>Run</span></button>
  <button class="act hide" id="bUse">""")
rep("btn('bUse', () => IN.use = 1);", "btn('bUse', () => IN.use = 1); btn('bRun', () => setRun(!IN.run));")
rep("const btn = (id, f) =>", "function setRun(v) { IN.run = v ? 1 : 0; $('bRun').classList.toggle('on', !!v); $('bRun').setAttribute('aria-pressed', !!v); if (v && !G.told.run) { G.told.run = 1; say('Run', 'You are fast now, but everybody hears you from far away.', 2.4); } }\nconst btn = (id, f) =>")
rep("G.mode = 'play'; IN.hit = IN.fly = IN.x = IN.y = 0; IN.keys = {}; showOnly(null); audioInit(); lock(); say('Hunt!',", "G.mode = 'play'; IN.hit = IN.fly = IN.x = IN.y = 0; IN.keys = {}; setRun(0); showOnly(null); audioInit(); lock(); say('Hunt!',")
rep("if (['KeyF', 'Enter', 'ShiftLeft', 'ShiftRight'].includes(e.code)) IN.hit = .25;", "if (['KeyF', 'Enter'].includes(e.code)) IN.hit = .25; if (e.code === 'KeyR') setRun(!IN.run);")
rep("function hud(dt) {\n", """function hud(dt) {
  { const r = running(); if (r !== hud.r) { hud.r = r; $('bRun').classList.toggle('on', r); } }
  // somebody gets away while you only walk: show the Run button, until it was used once
  if (!G.told.run && !IN.run && !G.me.bat && G.mode === 'play') { const f = G.t > (G.told.next || 0) && [...G.h, ...G.v].some(e => (e.mem > 0 || e.boss || e.sis || e.lord) && !e.roof && !e.npc && !e.held && e.d > 3.5 && e.d < 16 && (e.k === 'h' || e.e < G.energy)); G.told.away = f ? (G.told.away || 0) + dt : 0; if (G.told.away > 1.5) { G.told.away = 0; G.told.next = G.t + 40; say('They are faster than you', isTouch ? 'Switch on Run.' : 'Switch on Run with the R key.', 3); $('bRun').classList.remove('hint'); void $('bRun').offsetWidth; $('bRun').classList.add('hint'); } } else if (G.told.away) G.told.away = 0;
""")
css("  #bUse { --q:0%;", "  #bRun.hint { animation:runhint .7s ease-in-out 7 alternate; } @keyframes runhint { to { background:rgba(34,176,112,.96); box-shadow:0 0 26px 6px rgba(60,240,150,.8); } }\n  #bUse { --q:0%;")
rep("['Voice', 'Humans hide in the streets and on the roofs. Drink. Then you can fly.']", "['Voice', 'Walk, and they do not hear you. Run, and they cannot get away from you.'], ['Voice', 'Humans hide in the streets and on the roofs. Drink. Then you can fly.']")
# texts
rep("'Left thumb: run. Right thumb: look around. Buttons: <b>Bite</b> and <b>Fly</b>. <b>Hack</b> appears when a robot is near.'", "'Left thumb: walk. Right thumb: look around. <b>Run</b> switches running on and off. <b>Claw</b> turns into <b>Bite</b> when you can bite somebody. <b>Hack</b> appears when a robot is near.'")
rep("'<b>W A S D</b> or arrows: run. <b>Mouse</b>: look. <b>Click</b>: bite or claw. <b>Space</b>: fly and land.", "'<b>W A S D</b> or arrows: walk. <b>Shift</b>: run while you hold it. <b>R</b>: run on and off. <b>Mouse</b>: look. <b>Click</b>: bite or claw. <b>Space</b>: fly and land.")
rep("""<span class="r">Red</span>: stronger. Run!</li>""", """<span class="r">Red</span>: stronger. Every <b>Claw</b> takes some of it. As soon as the number turns green, you can bite.</li>
    <li><b>Claw</b> turns you to whoever attacks you.</li>
    <li>You walk quietly. In <b>Run</b> mode you are fast, but they hear you from far away. Run to the edge of a roof and you jump to the next house. Run at a car or a barricade and you jump over it.</li>""")
rep("They run behind you and hold back zombies and stronger vampires. Up to 4.</li>", "They run behind you and stop 10 attacks. Then the battery is empty and they leave to charge. Up to 2 at a time.</li>")
rep("They fly between the nearest ambulance and you, and bring <b>+20 energy</b> each time. Up to 2.</li>", "They bring you 10 blood bags from the ambulances, <b>+20 energy</b> each. Then they leave to charge. Up to 2 at a time.</li>")
rep("'His strength comes from the four candles! Put them out with your claws, two hits each.'", "'His strength comes from the four candles! Switch on Run and put them out with your claws, two hits each.'")
rep("'He dives at the red circle. Run out of it, then bite him while he is on the ground!'", "'He dives at the red circle. Switch on Run and get out of it, then bite him while he is on the ground!'")
