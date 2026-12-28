def ed(f,reps):
    x='html' if f=='head' else 'js'; s=open(f'{f}_v6.{x}').read()
    for r in reps:
        a,b=r[:2]; n=s.count(a); assert n==(r[2] if len(r)>2 else 1),(f,n,a[:90]); s=s.replace(a,b)
    open(f'{f}.{x}','w').write(s)
ed('a_core',[("const APP_VERSION = '5'","const APP_VERSION = '15'"),("scene.add(new THREE.HemisphereLight('#8f95d6', '#5a3a4c', 1.75));","const HEMI = new THREE.HemisphereLight('#8f95d6', '#5a3a4c', 1.75); scene.add(HEMI);"),("const U = {","const U = { dawn: { value: 0 },")])
ed('c_people',[("mT: { value: MOON_T } }","mT: { value: MOON_T }, dn: U.dawn }"),("uniform sampler2D mT;\n  float h(vec2","uniform sampler2D mT; uniform float dn;\n  float h(vec2"),("smoothstep(.012, -.05, v.y)); gl_FragColor","smoothstep(.012, -.05, v.y)); if (dn > 0.) { float e = max(-dot(normalize(v.xz + 1e-4), normalize(M.xz)), 0.); vec3 k2 = mix(vec3(.95,.5,.26), vec3(.22,.38,.66), smoothstep(-.02, .55, v.y)); k2 += vec3(1.,.55,.22)*pow(e, 5.)*exp(-y*5.)*1.1; vec3 sd = normalize(vec3(-M.x, .13, -M.z)); float sm = dot(v, sd); k2 += vec3(1.,.8,.5)*(smoothstep(.9985, .9992, sm)*6. + pow(max(sm, 0.), 220.)*1.4); k2 = mix(k2, vec3(1.05,.72,.55), k*.55); c = mix(c, k2, dn); } else c = mix(c, c*vec3(2.2,.5,.55) + vec3(.09,.0,.012), -dn); gl_FragColor")])
ed('b_city',[("if (!g.ruin && !tw && R() < .05) { const x = x0 + 1.5, z = z0 + 1.5;","if (!g.ruin && !tw && R() < .05) { const x = x0 + 1.5, z = z0 + 1.5; ONROOF.push({ x, z });"),("FIRES = [], GLOWS = [], COLL","FIRES = [], GLOWS = [], ONROOF = [], COLL")])
ed('d_game',[
("(E >= FLY_START + 5 || m.bat","(E >= 5 || m.bat"),("!m.bat && E < FLY_START + 5)","!m.bat && E < 5)"),
("FLY_START = 5, FLY_COST = 6","FLY_START = 2.5, FLY_COST = 3"),
("if (G.energy < FLY_START + 5) { say('Too hungry to fly', 'You need 10 energy.', 1.6)","if (G.energy < 5) { say('Too hungry to fly', 'You need 5 energy.', 1.6)"),
("const h = hAt(m.p.x + dx / l2 * s, m.p.z + dz / l2 * s); if (h && h + 2.4 > aim","const h = topAt(m.p.x + dx / l2 * s, m.p.z + dz / l2 * s); if (h && h + 2.4 > aim"),
("function land(fast) {","const topAt = (x, z) => { let h = hAt(x, z) || 0; for (const o of near(x, z)) if (o.h > 6 && o.h > h && (o.r ? (x - o.x) ** 2 + (z - o.z) ** 2 < (o.r + .8) ** 2 : x > o.x0 - .8 && x < o.x1 + .8 && z > o.z0 - .8 && z < o.z1 + .8)) h = o.h; return h; }; /* houses, and also the church */ function land(fast) {"),
("r = weak > strong + 1 ? 1 : strong > weak ? 0 : Math.random() < .45 ? 1 : 0;","many = G.story && doneT('v') < NEED(ST.n).v ? 2 : 0, r = weak > strong + 1 + many ? 1 : strong > weak - many ? 0 : Math.random() < .45 ? 1 : 0;"),
("if (--e.hp <= 0) { die(G.z, e); G.stats.z++; sfx.zdie(e); } else sfx.zhurt(e);","if (--e.hp <= 0) { sfx.zdie(e); zdown(e); } else sfx.zhurt(e);"),
("  if (any) { G.shake = .16; sfx.claw(); }","  if (S.big && G.story && bigHit()) any = 1; if (any) { G.shake = .16; sfx.claw(); }"),
("const h = nearest(G.h, e.p, 13, h => !h.held && !h.roof); if (h) { chase(e, h.p, P.zs * .72, dt, true); if (dist(h.p, e.p) < 1.1) {","const h = e.nose && S.doc ? S.doc : nearest(G.h, e.p, 13, h => !h.held && !h.roof && !h.well); if (h) { h === S.doc && dist(h.p, e.p) > 1.1 && !sees(e.p.x, e.p.z, h.p.x, h.p.z) ? toDoc(e, h, P.zs * .72, dt) : chase(e, h.p, P.zs * .72, dt, true); if (h.npc) { if (dist(h.p, e.p) < 1.35) docHit(e, h, dt); } else if (dist(h.p, e.p) < 1.1) {"),
("const h = nearest(G.h, e.p, 18, h => !h.held && !h.roof);","const h = nearest(G.h, e.p, 18, h => !h.held && !h.roof && !h.npc);"),
("if (e.roof) { roofHuman(e, dt, m); continue; }","if (e.roof) { roofHuman(e, dt, m); continue; } if (e.npc) { escort(e, dt, m); continue; }"),
("if (e.k === 'v' && e.e >= Math.floor(G.energy)) continue; const d = dist(e.p, m.p); if (d >","if (e.npc || e.k === 'v' && e.e >= Math.floor(G.energy)) continue; const d = dist(e.p, m.p); if (d >"),
("if (m.bite) n *= .4;","if (use && use.k === 'blood' && G.story) use = null; if (m.bite) n *= .4; n *= [1, .84, .7, .55][upg('l')];"),
("if (v.e >= E0 && !v.held)","if (v.e >= E0 && !v.held && !v.boss)"),
("e.stun = .55; e.cd = Math.max(e.cd, .7);","e.stun = .55; e.cd = Math.max(e.cd, .7); if (e.boss) bossPain(e, 5);"),
("G.energy - FLY_COST * dt","G.energy - flyCost() * dt"),
("'Flying burns ' + FLY_COST + ' energy","'Flying burns ' + +flyCost().toFixed(1) + ' energy"),
("gain(e.e, e.p.x,","gain(Math.round(e.e), e.p.x,"),("pop('+' + e.e, 'Vampire destroyed')","if (e.boss) bossDead(e); pop('+' + Math.round(e.e), 'Vampire destroyed')"),
("if (G.v[i].d > 42) {","if (G.v[i].d > 42 && !G.v[i].keep) {"),
("if (l[i].d > 135 ||","if (l[i].keep && l[i].d < 900) continue; else if (l[i].d > 135 ||"),
("  for (const e of [...G.v]) {\n    if (e.held)","  for (const e of [...G.v]) {\n    if (e.boss) { boss(e, dt, m, E, up); near2 = Math.min(near2, e.d); continue; }\n    if (e.held)"),
("zMax = Math.round((P.z + Math.min(12, G.t / 45)) * f);","sn = G.story && NIGHTS[ST.n], quiet = sn && !sn.steps[ST.s]?.live, zMax = quiet ? 0 : Math.round((P.z + Math.min(12, G.t / 45)) * f * (sn ? sn.z : 1));"),
("if (gr < 11) spawn('h', 30, 85);","if (gr < 11 && !quiet) spawn('h', 30, 85);"),("if (G.v.length < 7) spawn","if (G.v.length < (sn ? quiet ? 0 : sn.steps[ST.s]?.v ?? sn.v : 7)) spawn"),
("  robots(dt); voices(dt);","  robots(dt); if (G.story) storyStep(dt); voices(dt);"),
("showRobots(dt);","showRobots(dt); showStory();"),
("drawTag(t, e.e, e.e < E);","drawTag(t, Math.round(e.e), e.e < E);"),
("for (const l of [G.r, G.f]) for (const e of l) { if (!e.mine && e.d > 90)","if (G.story) storyMap(g, m); for (const l of [G.r, G.f]) for (const e of l) { if (e.odd || !e.mine && e.d > 90)"),
("if (r > G.rank) {","if (r > G.rank && !G.story) {"),("G.rank = r; $('rank').textContent = RANKS[r][1];","G.rank = r; if (!G.story) $('rank').textContent = RANKS[r][1];"),
("const showOnly = id => { for (const s of ['menu', 'pause', 'over'])","const showOnly = id => { for (const s of ['menu', 'pause', 'over', 'tale', 'hide', 'tasks'])"),
("Object.assign(G, { t: 0,","$('hud').classList.remove('story'); Object.assign(G, { story: null, t: 0,"),
("function over(why) { if (G.mode !== 'play') return;","function over(why) { if (G.mode !== 'play') return; if (G.story && why === 'end') { hideout(); return; }"),
("nw = top > b; if","nw = !G.story && top > b; if"),
("$('oWhy').textContent = (why === 'end' ? '' : why + ' ') + (nw ?","$('bAgain').textContent = G.story ? 'Try again from here' : 'Hunt again'; $('oWhy').textContent = (why === 'end' ? '' : why + ' ') + (G.story ? 'Your progress is saved.' : nw ?"),
("$('pInfo').textContent = `Energy","$('pInfo').textContent = (G.story ? 'Goal: ' + NIGHTS[ST.n].steps[ST.s].goal + '. ' : '') + `Energy"),
("$('bStart').onclick = $('bAgain').onclick = start;","$('bStart').onclick = () => start(); $('bAgain').onclick = () => G.story ? storyGo() : start();"),
("$('bMenu').onclick = () => { G.mode = 'menu'; for (const e of G.v) dropTag(e); G.v = []; G.z = []; G.h = []; G.r = []; G.f = []; for (const a of AMB) dropTag(a); G.dead = []; showOnly('menu'); };","$('bMenu').onclick = () => { if (G.story) return hideout(); G.mode = 'menu'; clearAll(); showOnly('menu'); storyMenu(); };"),
("else if (G.mode === 'pause' && e.code === 'KeyP') resume();","else if (G.mode === 'pause' && ['KeyP', 'KeyT', 'Tab'].includes(e.code)) { e.preventDefault(); resume(); }"),("if (e.code === 'KeyE') IN.use = 1;","if (e.code === 'KeyE') IN.use = 1; if (e.code === 'KeyT' || e.code === 'Tab') { e.preventDefault(); if (G.story) tasksOpen(); }"),("<b>E</b>: hack a robot, take a blood bag. ","<b>E</b>: hack a robot, take a blood bag. <b>T</b>: task list in the story. "),
("if (gr < 11 && !quiet) spawn('h', 30, 85);","const hung = sn && !quiet && doneT('h') < NEED(ST.n).h; if (gr < (hung ? 12 + Math.round((8 + 2 * Math.max(0, ST.n - 2)) * f) : 11) && !quiet) spawn('h', hung ? 24 : 30, hung ? 58 : 85), hung && ST.n > 2 && G.h.length && group(G.h.at(-1));"),
("if (isTouch) { stick.classList.remove('hide'); }","if (isTouch) { stick.classList.remove('hide'); try { screen.orientation?.lock?.('any')?.catch?.(() => {}); } catch {} }"),
("$('load').textContent = 'Start the hunt'; $('bStart').disabled = false;","storyMenu();"),
("window.__VAMP = { G,","window.__VAMP = { S, get ST() { return ST; }, set ST(v) { ST = v; }, NIGHTS, places: () => PL, storyGo, storyOpen, hideout, field, ahead, steps2, RQ, NEED, openT, tasksOpen, G,"),
])
ed('e_robots',[
("DOGS = 4, DRONES = 2","DOGS = 2, DRONES = 2"),
("if (--o.hp <= 0) { die(G.z, o); G.stats.z++; sfx.zdie(o); }","if (--o.hp <= 0) { sfx.zdie(o); zdown(o); }"),
("if (e.d < 130) { const y = e.p.y + (e.mine ? 0 : e.hy); draw(","if (e.d < 130) { const y = e.p.y + (e.mine ? 0 : e.hy); if (Math.hypot(e.p.x - camera.position.x, y - camera.position.y, e.p.z - camera.position.z) < 1.9) continue; draw("),
("function drone(e, dt, m) {\n  let tx, ty, tz, near = 1;","function drone(e, dt, m) {\n  let tx, ty, tz;"),
("  const dx = tx - e.p.x, dz = tz - e.p.z, d = Math.hypot(dx, dz), ux = dx / (d || 1), uz = dz / (d || 1); let need","  const d = flyTo(e, dt, tx, ty, tz, e.st === 'wait' ? 15 : 12.5);\n@@  const dx = tx - e.p.x, dz = tz - e.p.z, d = Math.hypot(dx, dz), ux = dx / (d || 1), uz = dz / (d || 1); let need"),
("  const top = e.st === 'wait' ? 15 : 12.5, sp =","  const sp ="),
("  const want = e.v > 1.2 ? Math.atan2(e.vx, e.vz) : e.st === 'wait' ? m.yaw : e.yaw;","  const want = e.v > 1.2 ? Math.atan2(e.vx, e.vz) : e.st === 'wait' ? G.me.yaw : e.yaw;"),
("e.tilt = lerp(e.tilt, clamp(e.v * .045, 0, .5), 1 - Math.exp(-dt * 5));\n","e.tilt = lerp(e.tilt, clamp(e.v * .045, 0, .5), 1 - Math.exp(-dt * 5)); return d;\n##"),
("for (const e of l) if (!e.mine && Math.abs","for (const e of l) if (!e.mine && !e.odd && Math.abs"),
("? HACKT : 1.6","? hackT() : 1.6"),
("e.mine = 1; e.hack = 0; e.hp = 8;","e.mine = 1; e.hack = 0; e.hp = dogHp(); if (G.story) { if (e.k === 'r' && crew(G.r) === 1) e.named = 1; recording(); }"),
("if (e.off <= 0) { e.hp = 8;","if (e.off <= 0) { e.hp = dogHp();"),
("say('A dog broke down',","say((G.story && e.named ? ST.dog : 'A dog') + ' broke down',"),
("if (!e.mine && e.d > 135) l.splice(i, 1); const c = e.mine ? MINE : WILD","if (!e.mine && !e.keep && e.d > 135) l.splice(i, 1); const c = e.odd ? VIOLET : e.mine ? MINE : WILD"),
("G.f.forEach(e => e.mine ?","G.f.forEach(e => e.odd ? 0 : e.mine ?"),
("if (!e.mine && e.d < 13 && !G.told","if (!e.mine && !e.odd && e.d < 13 && !G.told"),
("} else sfx.snarl(o); }","} else { if (o.boss) bossPain(o, 4); sfx.snarl(o); } }"),
("  const ox = e.p.x, oz = e.p.z, h = e.roof;","  if (e.npc) { step(e, 0, 0, 0, dt); e.yaw += wrapA(Math.atan2(m.p.x - e.p.x, m.p.z - e.p.z) - e.yaw) * (1 - Math.exp(-dt * 3)); e.p.y = e.roof; return; } const ox = e.p.x, oz = e.p.z, h = e.roof;"),
("</svg>${n}</b>` : '')","</svg>${n}</b>` + (G.story && G.r.some(e => e.named) ? `<i>${dogName(ST.dog)}</i>` : '') : '')"),
])
s=open('e_robots.js').read(); i=s.index('@@'); j=s.index('##'); body=s[i+2:j]; s=s[:i]+s[j+2:]
k=s.index('/* ---------- the drones: blood by air'); s=s[:k]+"function flyTo(e, dt, tx, ty, tz, top) { // over the houses to a point; returns how far it still is\n"+body.rstrip()+"\n}\n"+s[k:]; open('e_robots.js','w').write(s)
ed('head',[('but it burns energy fast.','but it burns energy.'),
('<button class="go" id="bStart" disabled><span id="load">Building the city…</span></button>','<div class="twin"><button class="go" id="bStory" disabled><span id="load">Building the city…</span></button><button class="go alt" id="bStart" disabled>Free hunt</button></div>'),
('<div id="crew"></div></div>','<div id="crew"></div><div id="goal" aria-live="polite"></div><div id="clueG" class="hide"><svg id="clueA" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2L20 20L12 15.5L4 20Z"/></svg><b id="clueT"></b></div></div>'),
('  <div id="msg" aria-live="polite"></div>','  <div id="msg" aria-live="polite"></div>\n  <button id="bTasks" aria-label="Task list"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6L6 8L9 4M4 13L6 15L9 11M13 6H21M13 13H21M5 20H21"/></svg><span id="tkN"></span></button>\n  <div id="radio" aria-live="polite"><b id="rWho"></b><span id="rTxt"></span></div>'),
('<div class="screen hide" id="err">','''<div class="screen hide" id="tale"><div class="card"><div class="kick" id="tKick"></div><h1 id="tTitle"></h1><div id="tText"></div><div id="tBtns"></div></div></div>
<div class="screen hide" id="tasks"><div class="card wide"><div class="kick" id="kNight"></div><h1>Task list</h1><p class="ask">Now: <b id="kGoal"></b></p><button class="go" id="kBack">Keep hunting</button><div class="cols2"><div id="kRows"></div><div><p id="kLeft"></p><h2>Clues of this night</h2><ol id="kClues" class="clues"></ol></div></div></div></div>
<div class="screen hide" id="hide"><div class="card wide"><div class="kick">The Last Dawn</div><h1 id="hTitle">Hideout</h1><p id="hAsk" class="ask"></p>
  <p id="hEnd" class="hide">You reached the end of the first three nights. The story continues in a later update.</p>
  <button class="go" id="hGo"></button><div id="hAgain"></div>
  <div class="cols2"><div><h2>Blood store: <span id="hBlood">0</span></h2><div id="hUps"></div></div>
  <div><div id="hDogRow"><h2>Your dog</h2><input id="hDog" maxlength="12" autocomplete="off" spellcheck="false" aria-label="Name of your dog"></div>
  <h2 id="hClueN"></h2><ol id="hClues" class="clues"></ol><h2 id="hRecN"></h2><ol id="hRec"></ol></div></div>
  <div class="foot"><button class="lnk" id="hBack">‹ Menu</button><button class="lnk" id="hNew"></button></div></div></div>
<div class="screen hide" id="err">'''),
("  #stick { position:absolute;","""  #goal { max-width:min(230px,52vw); margin-top:8px; font-size:.84rem; line-height:1.25; text-shadow:0 1px 5px #000,0 0 3px #000; } #goal:empty { display:none; } #goal b { display:block; border-left:3px solid #ff3a55; padding-left:8px; } #goal i { display:block; font-style:normal; font-weight:700; color:#ffb3bc; padding-left:11px; font-variant-numeric:tabular-nums; } .hud:not(.story) #goal,.hud:not(.story) #radio { display:none; }
  #radio { position:absolute; left:calc(12px + var(--sl)); right:calc(12px + var(--sr)); bottom:calc(238px + var(--sb)); max-width:440px; margin:0 auto; padding:9px 14px 10px; border-radius:14px; background:rgba(12,8,14,.84); border:1px solid rgba(255,255,255,.18); font-size:.95rem; line-height:1.35; opacity:0; transition:opacity .25s; pointer-events:none; } #radio.on { opacity:1; pointer-events:auto; } #radio b { display:block; font-size:.76rem; color:#ff9aa3; margin-bottom:1px; }
  @media (min-aspect-ratio:1/1) { #radio { left:calc(200px + var(--sl)); right:calc(236px + var(--sr)); bottom:calc(12px + var(--sb)); } }
  @media (max-aspect-ratio:1/1) { .story #radio { right:calc(122px + var(--sr)); } }
  @media (min-aspect-ratio:1/1) and (max-height:560px) { .twin { display:grid; grid-template-columns:1.5fr 1fr; gap:10px; } .twin .go { margin:8px 0; } }
  #bTasks { position:absolute; right:calc(18px + var(--sr) + min(118px,29vh)); top:calc(60px + var(--st)); width:42px; height:50px; padding:0; border-radius:16px; border:0; background:rgba(20,12,18,.6); color:#ffd040; pointer-events:auto; } #bTasks svg { width:22px; height:22px; display:block; margin:0 auto; } #bTasks span { font:700 .74rem "Figtree",sans-serif; } .hud:not(.story) #bTasks { display:none; }
  .task { display:flex; gap:11px; align-items:center; padding:9px 0; border-bottom:1px solid rgba(255,255,255,.1); } .task svg { width:28px; height:28px; flex:none; fill:none; stroke:rgba(255,255,255,.55); stroke-width:2; } .task path { display:none; stroke:#10260f; stroke-width:3; stroke-linecap:round; stroke-linejoin:round; } .task.ok rect { fill:#7dea8f; stroke:#7dea8f; } .task.ok path { display:block; } .task div { flex:1; } .task b { font-size:.98rem; } .task span { float:right; font-weight:700; font-variant-numeric:tabular-nums; font-size:.92rem; } .task em { display:block; clear:both; height:7px; margin-top:6px; border-radius:4px; background:rgba(255,255,255,.14); overflow:hidden; } .task em i { display:block; height:100%; background:#ff3a55; } .task.ok em i { background:#7dea8f; }
  @media (min-aspect-ratio:1/1) and (max-height:560px) { .task { padding:4px 0; } .task em { margin-top:3px; height:5px; } .task svg { width:22px; height:22px; } #tasks .card { padding-top:12px; padding-bottom:10px; } #tasks h1 { display:none; } #tasks .go { margin:6px 0; min-height:0; padding:9px; } #tasks .ask { margin:.2em 0; } }
  .clues { margin:.3em 0; padding-left:1.3em; font-size:.92rem; line-height:1.45; } .clues li { margin:.45em 0; } .clues b { color:#ffd040; } #hAgain { display:flex; gap:14px; flex-wrap:wrap; }
  #clueG { display:flex; align-items:center; gap:7px; margin-top:7px; font-size:.84rem; color:#ffd040; text-shadow:0 1px 5px #000,0 0 3px #000; max-width:min(230px,52vw); } #clueG.hide,.hud:not(.story) #clueG { display:none; } #clueA { width:24px; height:24px; flex:none; fill:#ffd040; filter:drop-shadow(0 1px 3px #000); }\n  .cine > *:not(#radio) { display:none !important; }
  .kick { font-size:.84rem; font-weight:700; color:#ff9aa3; margin-bottom:4px; } #tText p { font-size:1.06rem; line-height:1.5; margin:.8em 0; } .ask { font-size:1.06rem; }
  h2 { margin:16px 0 6px; font:700 1rem "Figtree",sans-serif; } .up { display:flex; align-items:center; gap:10px; padding:7px 0; border-bottom:1px solid rgba(255,255,255,.1); } .up div { flex:1; } .up b { display:block; font-size:.95rem; } .up span { font-size:.84rem; opacity:.85; } .up button { border:0; border-radius:11px; padding:10px 12px; min-width:92px; font:700 .88rem "Figtree",sans-serif; background:#d81f3a; color:#fff; } .up button:disabled { background:rgba(255,255,255,.12); color:rgba(255,255,255,.6); }
  #hDog { -webkit-user-select:text; user-select:text; touch-action:auto; width:100%; box-sizing:border-box; padding:11px 13px; border-radius:11px; border:1px solid rgba(255,255,255,.25); background:rgba(0,0,0,.35); color:var(--ink); font:600 1rem "Figtree",sans-serif; } #hRec { margin:.3em 0; padding-left:1.4em; font-size:.92rem; line-height:1.45; } #hRec li { margin:.35em 0; } .lnk { border:0; background:none; color:#ff9aa3; padding:10px 0; font:600 .9rem "Figtree",sans-serif; } #hide .foot { margin-top:14px; opacity:1; }
  @media (min-width:700px) { #hide .card,#tasks .card { max-width:820px; } .cols2 { display:grid; grid-template-columns:1fr 1fr; gap:0 28px; } }
  #stick { position:absolute;"""),
("  <p>You survived the zombie apocalypse. The city did not. Hunt through its ruins and collect as much energy as you can.</p>","  <p>You survived the zombie apocalypse. The city did not.</p>\n  <p><b>Story:</b> you wake up without a memory. Find out who you are, night by night. Your progress is saved. <b>Free hunt:</b> collect as much energy as you can.</p>"),
])
