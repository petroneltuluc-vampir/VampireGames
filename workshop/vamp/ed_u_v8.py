s=open('f_story_v7.js').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("v: [5, 7, 10][n] ?? 10 + n, z: 50 + n * 15, h: 50 + n * 15, c: 3 + n })","v: n < 3 ? [5, 7, 10][n] : 8 + n, z: n < 3 ? 50 + n * 15 : 64 + n * 8, h: n < 3 ? 50 + n * 15 : 72 + n * 4, c: 3 + n })")
r("  const used = [], clues = [[home, 1], [route[1].p, 2], [lair[0].p, 2]].map(([o, roofs], n) => CLUES[n].map((_, i) => {","  const more = places2({ home, lair, route, nurse, near0 }); let used = []; const clues = [[home, 1], [route[1].p, 2], [lair[0].p, 2], [more.door, 2], [home, 3], [more.sisP, 3], [route[2].p, 3], [more.base, 4]].map(([o, roofs], n) => (n > 2 && (used = [more.door, more.top, ...more.ants]), CLUES[n]).map((_, i) => {")
r("(i * 29 + t * 7) % 62","(i * 29 + t * 7) % (n > 2 ? 90 : 62)")
r("return PL = { clues,","return PL = { ...more, clues,")
r("S.won = S.chosen = 0; S.guards = S.dr = null;","S.won = S.chosen = 0; S.guards = S.dr = S.doc = S.big = S.sis = null; S.cure = S.weak = S.lag = S.end = 0; S.healed = undefined; setDawn(0); $('hud').classList.remove('cine');")
r("S.told = 0; lastGoal = '';","S.told = S.chosen = 0; lastGoal = '';")
r("function oddDrone(i) {","function oddDrone(i) { S.cr = 5.6;")
r("  if (e.held) { e.run *= .8; return; } if (e.stun > 0) { step(e, 0, 0, 0, dt); return; }\n","  if (e.held) { e.run *= .8; return; } if (e.stun > 0) { step(e, 0, 0, 0, dt); return; }\n") if 0 else None
r("function boss(e, dt, m, E, up) {","function boss(e, dt, m, E, up) {\n  if (e.sis) return sister(e, dt, m, E, up);")
r("const bossPain = (e, n) => { e.e","const bossPain = (e, n) => { if (!e.sis) e.e")
r("  else if (ST.n === 1 && ST.s === 3) {","  else if (N.steps[ST.s].from) { const a = N.steps[ST.s].from(), w = ahead(a, field(PL.home.x, PL.home.z), ST.n === 3 ? 0 : 14) || a; p = { x: w.x, y: 0, z: w.z }; pushOut(p, .5); yaw = Math.atan2(a.x - p.x, a.z - p.z); }\n  else if (ST.n === 1 && ST.s === 3) {")
r("q = ST.n === 1 ? amb(PL.ix.route[0]).p : amb(PL.ix.lair[0]).p;","q = ST.n > 2 ? N.steps[ST.s].at?.() || clueSpots()[0] : ST.n === 1 ? amb(PL.ix.route[0]).p : amb(PL.ix.lair[0]).p;")
r("if (ST.n === 1 && ST.s >= 5) ST.s = 4;","if (ST.n === 1 && ST.s >= 5) ST.s = 4; if (ST.n === 3 && ST.s === 3) ST.s = 2; if (ST.n === 5 && ST.s === 3) ST.s = 2; if (ST.n === 7 && ST.s > 3) ST.s = 3;")
r("ST.n === 1 && ST.s) { G.f.push(","ST.n === 1 && ST.s || ST.n > 2) for (let i = 0; i < (ST.n === 7 && ST.ilka !== 'bitten' ? 2 : 1); i++) { G.f.push(")
r("title: N.ask, text: [...val(N.out), `You store","title: val(N.ask), text: [...val(N.out), `You store")
r("ST.n = ST.max; ST.t = freshT();","ST.n = first === 7 ? 8 : ST.max; ST.ants = null; ST.t = freshT();")
r("k: 'End of night ' + (first + 1)","k: first === 7 ? 'The end' : 'End of night ' + (first + 1)")
r("cBeams = [0, 1, 2, 3, 4].map(","cBeams = [...Array(10).keys()].map("); r("kind('clue', clueBody(), 5);","kind('clue', clueBody(), 10);")
r("  const s = NIGHTS[ST.n]?.steps[ST.s], p = s && G.mode","  show2(); const s = NIGHTS[ST.n]?.steps[ST.s], p = s && G.mode")
r("S.boss && p === S.boss.p ? p.y + 3 : p.y || 0","S.boss && p === S.boss.p || S.big && p === S.big.p ? p.y + 3 : p.y || 0")
r("cone.scale.y = Math.max(.5, e.p.y - g - .1);","cone.scale.set(S.cr / 5.6, Math.max(.5, e.p.y - g - .1), S.cr / 5.6); ringG.scale.set(S.cr / 5.6, 1, S.cr / 5.6);")
r("g.fillStyle = S.odd ? '#c070ff' : '#ff3a55';","g.fillStyle = S.odd && p === S.odd.p ? '#c070ff' : '#ff3a55';")
r("ST.n ? NIGHTS[Math.min(ST.n, NIGHTS.length) - 1].ask :","ST.n ? val(NIGHTS[Math.min(ST.n, NIGHTS.length) - 1].ask) :")
r("end ? 'Play night 3 again' :","end ? '' :")
r("$('hEnd').classList.toggle('hide', !end);","$('hEnd').classList.toggle('hide', !end); if (end) $('hEnd').textContent = 'You finished the story. Endings found: ' + (ST.ends || []).length + ' of 2 (' + (ST.ends || []).map(q => ENDS[q]).join(', ') + ').';")
r("ST.t = freshT(); keep(); nightCard(); }; return b; }));","ST.t = freshT(); ST.ants = null; keep(); nightCard(); }; return b; })); if (ST.ends && ST.ends.length && !ST.s) { const b = document.createElement('button'); b.className = 'go alt'; b.textContent = 'Go back to the last decision'; b.onclick = () => { ST.n = 7; ST.s = 3; ST.e = 200; const N = NEED(7); ST.t = { ...N, c: [...Array(N.c).keys()] }; keep(); storyGo(); }; $('hAgain').prepend(b); }")
r("if (ST.n >= NIGHTS.length) { ST.n = 2;","if (ST.n >= NIGHTS.length) { ST.n = 7;")
r("G.dead = []; G.story = null; S.odd = S.boss = null;","G.dead = []; G.story = null; S.odd = S.boss = S.big = S.sis = S.doc = null; S.cure = 0; setDawn(0); $('hud').classList.remove('cine');")
r("ilka: '', e: 0 });","ilka: '', mira: '', ends: [], e: 0 });")
open('f_story.js','w').write(s)
e=open('edit6_v7.py').read()
def q(a,b,n=1):
    global e; assert e.count(a)==n,(e.count(a),a[:90]); e=e.replace(a,b)
q("""ed('a_core',[("const APP_VERSION = '5'","const APP_VERSION = '7'")])""","""ed('a_core',[("const APP_VERSION = '5'","const APP_VERSION = '8'"),("scene.add(new THREE.HemisphereLight('#8f95d6', '#5a3a4c', 1.75));","const HEMI = new THREE.HemisphereLight('#8f95d6', '#5a3a4c', 1.75); scene.add(HEMI);"),("const U = {","const U = { dawn: { value: 0 },")])
ed('c_people',[("mT: { value: MOON_T } }","mT: { value: MOON_T }, dn: U.dawn }"),("uniform sampler2D mT;\\n  float h(vec2","uniform sampler2D mT; uniform float dn;\\n  float h(vec2"),("smoothstep(.012, -.05, v.y)); gl_FragColor","smoothstep(.012, -.05, v.y)); if (dn > 0.) { float e = max(-dot(normalize(v.xz + 1e-4), normalize(M.xz)), 0.); vec3 k2 = mix(vec3(.95,.5,.26), vec3(.22,.38,.66), smoothstep(-.02, .55, v.y)); k2 += vec3(1.,.55,.22)*pow(e, 5.)*exp(-y*5.)*1.1; vec3 sd = normalize(vec3(-M.x, .13, -M.z)); float sm = dot(v, sd); k2 += vec3(1.,.8,.5)*(smoothstep(.9985, .9992, sm)*6. + pow(max(sm, 0.), 220.)*1.4); k2 = mix(k2, vec3(1.05,.72,.55), k*.55); c = mix(c, k2, dn); } else c = mix(c, c*vec3(2.2,.5,.55) + vec3(.09,.0,.012), -dn); gl_FragColor")])""")
q("12 + Math.round(8 * f)","12 + Math.round((8 + 2 * Math.max(0, ST.n - 2)) * f)")
q("hung ? 58 : 85);","hung ? 58 : 85), hung && ST.n > 2 && G.h.length && group(G.h.at(-1));")
q("(\"$('load').textContent = 'Start the hunt'","(\"if (isTouch) { stick.classList.remove('hide'); }\",\"if (isTouch) { stick.classList.remove('hide'); try { screen.orientation?.lock?.('any')?.catch?.(() => {}); } catch {} }\"),\n(\"$('load').textContent = 'Start the hunt'")
q("if (e.boss) { S.won = 1; S.boss = null; }","if (e.boss) bossDead(e);")
i=e.index("ed('d_game',["); e=e[:i]+"""ed('d_game',[
("r = weak > strong + 1 ? 1 : strong > weak ? 0 : Math.random() < .45 ? 1 : 0;","many = G.story && doneT('v') < NEED(ST.n).v ? 2 : 0, r = weak > strong + 1 + many ? 1 : strong > weak - many ? 0 : Math.random() < .45 ? 1 : 0;"),
("if (--e.hp <= 0) { die(G.z, e); G.stats.z++; sfx.zdie(e); } else sfx.zhurt(e);","if (--e.hp <= 0) { sfx.zdie(e); zdown(e); } else sfx.zhurt(e);"),
("  if (any) { G.shake = .16; sfx.claw(); }","  if (S.big && G.story && bigHit()) any = 1; if (any) { G.shake = .16; sfx.claw(); }"),
("const h = nearest(G.h, e.p, 13, h => !h.held && !h.roof); if (h) { chase(e, h.p, P.zs * .72, dt, true); if (dist(h.p, e.p) < 1.1) {","const h = e.nose && S.doc ? S.doc : nearest(G.h, e.p, 13, h => !h.held && !h.roof && !h.well); if (h) { h === S.doc && dist(h.p, e.p) > 1.1 && !sees(e.p.x, e.p.z, h.p.x, h.p.z) ? toDoc(e, h, P.zs * .72, dt) : chase(e, h.p, P.zs * .72, dt, true); if (h.npc) { if (dist(h.p, e.p) < 1.35) docHit(e, h, dt); } else if (dist(h.p, e.p) < 1.1) {"),
("const h = nearest(G.h, e.p, 18, h => !h.held && !h.roof);","const h = nearest(G.h, e.p, 18, h => !h.held && !h.roof && !h.npc);"),
("if (e.roof) { roofHuman(e, dt, m); continue; }","if (e.roof) { roofHuman(e, dt, m); continue; } if (e.npc) { escort(e, dt, m); continue; }"),
"""+e[i+len("ed('d_game',[")+1:]
q("ed('e_robots',[","""ed('e_robots',[
("if (--o.hp <= 0) { die(G.z, o); G.stats.z++; sfx.zdie(o); }","if (--o.hp <= 0) { sfx.zdie(o); zdown(o); }"),""")
q('  .kick {','  .cine > *:not(#radio) { display:none !important; }\n  .kick {')
open('edit6.py','w').write(e)
g=open('g_nights.js').read(); g=g.replace(", ['Mira|', '']].filter(l => l[1]))","])").replace("[' Emil'","['Emil'"); 
if 'function toDoc' not in g: g=g.replace("function docHit(","function toDoc(z, e, sp, dt) { const w = ahead(z.p, field(e.p.x, e.p.z), 3); w ? step(z, w.x - z.p.x, w.z - z.p.z, sp, dt) : chase(z, e.p, sp, dt, true); }\nfunction docHit(",1)
open('g_nights.js','w').write(g)
j=open('join.sh').read()
if 'g_nights' not in j: open('join.sh','w').write(j.replace('f_story.js','f_story.js g_nights.js'))
