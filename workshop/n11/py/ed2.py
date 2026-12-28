import re, sys
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad'; F='/home/user/wizard-repo/vampire.html'; s=open(F,encoding='utf8').read(); J=lambda n: open(f'{S}/n11/js/{n}.js',encoding='utf8').read().rstrip('\n')+'\n'
def rep(a,b,n=1):
    global s; c=s.count(a)
    if c!=n: sys.exit(f'{c}x instead of {n}x: {a[:110]!r}')
    s=s.replace(a,b)
def cut(a,b,new,inc=False): # from the start of a up to the start (or the end) of b
    global s; i=s.index(a); assert s.count(a)==1,(s.count(a),a[:90]); j=s.index(b,i+len(a)); j+=len(b) if inc else 0; s=s[:i]+new+s[j:]
# ---- data and saved games
rep("const MAXUP = 3, UPS = {", J('clues')+"const MAXUP = 3, UPS = {")
rep(", HN = 7 /* the night in the house */, fresh = () => ({ ver: 3,", ", fresh = () => ({ ver: 4,")
rep("if (q && q.up && q.ver !== 3) { /* the night in the house is new", "if (q && q.up && !(q.ver > 2)) { /* the night in the house is new")
rep(" ST.ver = 3; } if (!ST.t || !Array.isArray(ST.t.c)) ST.t = freshT(); }", " } if (!ST.t || !Array.isArray(ST.t.c)) ST.t = freshT(); if (q && q.up && !(q.ver > 3)) clues4(); ST.ver = 4; }")
rep("const freshT = () =>", """function clues4() { // version 4: twice as many clues, one after the other. Every old one counts for two, and whoever has finished a night has all of its clues
  const two = i => [2 * i, 2 * i + 1], c = []; CLUES.forEach((l, n) => { if (n < ST.max && n !== HN) l.forEach((_, i) => c.push(n * 100 + i)); }); for (const i of ST.c || []) if (Math.floor(i / 10) === HN) c.push(...two(i % 10).map(k => HN * 100 + k));
  for (const [t, n] of [[ST.t, ST.n], [ST.t8, HN + 1]]) if (t && Array.isArray(t.c)) t.c = (n === HN ? t.c.flatMap(two) : [...Array(2 * t.c.length).keys()]).filter(i => i < (CLUES[n] || []).length); if (CLUES[ST.n]) c.push(...ST.t.c.map(i => ST.n * 100 + i)); ST.c = [...new Set(c)];
}
const freshT = () =>""")
rep("const NEED = n => n === HN ? { b: 14, q: 14, v: 20, c: 3 } : (n > HN && n--, { e: 1000 + n * 500, v: n < 3 ? [5, 7, 10][n] : 8 + n, z: n < 3 ? 50 + n * 15 : 64 + n * 8, h: n < 3 ? 50 + n * 15 : 72 + n * 4, c: 3 + n }),",
    "const NEED = n => { const c = (CLUES[n] || []).length; if (n === HN) return { b: 14, q: 14, v: 20, c }; if (n > HN) n--; return { e: 1000 + n * 500, v: n < 3 ? [5, 7, 10][n] : 8 + n, z: n < 3 ? 50 + n * 15 : 64 + n * 8, h: n < 3 ? 50 + n * 15 : 72 + n * 4, c }; },")
cut("const CLUES = [\n  [['A hospital bracelet'", "const doneT = k =>", "")
cut("function tasksStep(dt) {", "function taskDone(k)", J('chain'))
rep("const clueSpots = () => PL?.clues[ST.n] || [];\n", J('log'))
rep("clueList($('kClues'), ST.t.c.map(i => CLUES[ST.n][i])); if (!ST.t.c.length) $('kClues').textContent = ST.n === HN ? 'None yet. Look for a small yellow light.' : 'None yet. Follow the yellow arrow at the top left.';",
    "clueList($('kClues'), items().filter(q => q.n === ST.n && ST.t.c.includes(q.i)).map(q => [q.t, q.x.join(' ')])); if (!ST.t.c.length) $('kClues').textContent = ST.n === HN ? 'None yet. Look for a small yellow light.' : 'None yet. Follow the yellow arrow at the top left.';")
# ---- places
rep("let PL = null; function places() {", J('way')+"let PL = null; function places() {")
cut("  // the clues of each night: some lie in the street, some on a roof\n", "  campSet(home); return PL = {", "  const more = places2({ home, lair, route, nurse, near0 }); // the places of the clues are worked out when a night begins: clueWay\n")
rep("campSet(home); return PL = { ...more, clues, wake,", "campSet(home); return PL = { ...more, clues: {}, wake,")
rep("return !m.bat && !m.bite && m.p.y > p.y - .6 && m.p.y < p.y + 1.5 && dist(p, m.p) < r; }", "return !m.bat && !m.bite && m.p.y > p.y - .6 && m.p.y < p.y + (p === PL.home ? 3.2 : 1.5) && dist(p, m.p) < r; } /* at home also on top of the shelter */")
# ---- the start of a night: where the last clue was
rep("G.r = []; G.f = []; const N = NIGHTS[ST.n], m = G.me; let p, yaw = 0;\n", "G.r = []; G.f = []; const N = NIGHTS[ST.n], m = G.me, k = ST.t.c.length, here = k && N.steps[ST.s].live && !N.steps[ST.s].from && !(ST.n === 1 && ST.s > 1) && !(ST.n === 2 && ST.s > 2) && clueSpots()[k - 1]; let p, yaw = 0; crowdOut(); hinted = -1;\n  if (here) { const q = clueSpots()[k] || N.steps[ST.s].at?.() || PL.home; p = { ...here }; yaw = Math.atan2(q.x - p.x, q.z - p.z); } else\n")
rep("for (const l of val(s.on) || []) radio(...l); s.set?.(); }", "for (const l of val(s.on) || []) radio(...l); s.set?.(); if (HO) return; const t = val(TEXTS[ST.n + '.' + ST.s]); if (t) sms(t); clueHint(1); }")
rep("btns: [['To the hideout', hideout]] }); first ? tale() : cinema(tale);", "btns: [['To the hideout', hideout]], n: first }); first ? tale() : cinema(tale);")
# ---- radio
rep("function radioStep(dt) { if (radioT > 0) { radioT -= dt; if (radioT <= 0 && !RQ.length) $('radio').classList.remove('on'); } if (radioT <= 0 && RQ.length) { const [w, t] = RQ.shift(); $('rWho').textContent = w; faceOf($('rFace'), w);",
    "function radioStep(dt) { if (radioT > 0) { radioT -= dt; if (radioT <= 0 && !RQ.length) $('radio').classList.remove('on'); } if (radioT <= 0 && RQ.length) { const [w, t, k, ci] = RQ.shift(), sm = k === 's'; if (ci >= 0 && ST.t.c.includes(ci)) return; /* already found */ note(w, t, sm ? 's' : 'r'); $('radio').classList.toggle('sms', sm); $('rWho').textContent = w; if (sm) $('rWho').append(Object.assign(document.createElement('small'), { textContent: 'text message' })); faceOf($('rFace'), w); if (sm) { sfx.buzz(); if (!HO && navigator.vibrate) try { navigator.vibrate([90, 60, 90]); } catch {} }")
rep("radioT = 2 + t.length * .052; if (w !== 'You' && w !== 'Label')", "radioT = 2 + t.length * .052; if (!sm && w !== 'You' && w !== 'Label')")
# ---- drawing
cut("function clueBody() {", "function showStory() {", "const cBeam = pillar(.5, .5, 75, '#ffc040');\n")
rep("function showStory() {\n  if (HO)", "function showStory() {\n  cBeam.visible = ITEM.s.visible = ITEM.r.visible = false; if (HO)")
rep("beam.visible = cone.visible = ringG.visible = false; for (const b of cBeams) b.visible = false; if (!on || !PL) return;", "beam.visible = cone.visible = ringG.visible = false; if (!on || !PL) return;")
cut("  clueSpots().forEach((p, i) => { if (ST.t.c.includes(i)) return; const d = dist(p, camera.position);", "  const e = S.odd; if (e && G.f.includes(e))", "  showClue();\n")
rep("function storyMap(g, m) { clueSpots().forEach((p, i) => { if (ST.t.c.includes(i)) return; const x =", "function storyMap(g, m) { { const p = clueSpots()[clueNow()]; if (p) { const x =")
rep("if (i === nearC) { const q = 1.35 + .15 * Math.sin(U.t.value * 5); g.scale(q, q); }", "{ const q = 1.35 + .15 * Math.sin(U.t.value * 5); g.scale(q, q); }")
rep("g.fillText('?', 0, .4); g.restore(); }); const s = NIGHTS", "g.fillText('?', 0, .4); g.restore(); } } const s = NIGHTS")
rep("ringG.visible = false; for (const b of cBeams) b.visible = false; showLords(); const c = camera.position", "ringG.visible = false; showLords(); const c = camera.position")
rep("let ci = 0; for (const q of HH.things) if (q.clue && !q.off && HO.near(q.p)) { const b = cBeams[ci++]; b.visible", "for (const q of HH.things) if (q.clue && !q.off && HO.near(q.p)) { const b = cBeam; b.visible")
# ---- cards
rep("$('tText').replaceChildren(...o.text.map(t => {", "$('tPics').replaceChildren(...(o.pics || []).flatMap((q, i) => i ? [Object.assign(document.createElement('b'), { textContent: '+' }), pic(q)] : [pic(q)])); $('tPics').classList.toggle('hide', !o.pics); if (o.pics) picLoad(); $('tText').replaceChildren(...o.text.map(t => {")
rep("function talk(o) { G.mode = 'talk';", "const says = (a, b) => a + (/[.!?\"]$/.test(a) ? ' ' : '. ') + b;\nfunction talk(o) { note(o.k, says(o.title, o.text.join(' ')), o.pics ? 'c' : 'k', o.pics?.at(-1), o.n); G.mode = 'talk';")
rep("function note(w, t, k = 'r', ic) { const n = G.story ? ST.n : -1, i =", "function note(w, t, k = 'r', ic, n = G.story ? ST.n : -1) { const i =")
rep("const nightCard = () => { const N = NIGHTS[ST.n]; card({", "const nightCard = () => { const N = NIGHTS[ST.n]; picLoad(); note('Night ' + (ST.n + 1), says(N.name, val(N.intro).join(' ')), 'k', undefined, ST.n); card({")
# ---- hideout
cut("  { const all = CLUES.flatMap((l, n) =>", "const old = !ST.s && ST.max > 0", "  { $('hClueN').textContent = `Clues (${ST.c.length} of ${CLUES.flat().length})`; $('hLog').onclick = () => logOpen(hideout); ")
rep("""<h2 id="hClueN"></h2><ol id="hClues" class="clues"></ol>""", """<h2 id="hClueN"></h2><button class="go alt" id="hLog">Messages and items</button>""")
rep("$('hNew').textContent = 'Really? Tap again. Everything is lost.'; return; } ST = fresh(); keep();", "$('hNew').textContent = 'Really? Tap again. Everything is lost.'; return; } ST = fresh(); LOG = []; logNew = 0; logMark(); store.set('log', LOG); keep();")
cut("CLUES.push(\n", "/* ---------- places for the later nights ---------- */", "")
cut("CLUES.splice(HN, 0, [['A wanted poster'", "const FLOORS = {", "")
# ---- the house: two on every storey, one after the other
cut("const clueRead = (i, then) => {", "/* another storey: a short text while its rooms are put together */", """const clueRead = (i, then) => clueCard(i, then || (() => { back(); houseClue(); }), then ? 'Take the plan' : 'Go on', then ? ['Something falls out from behind the frame: the photo of a child. The child wears your ring.'] : []);
const HCLUE = [[1, -11.6, 1.6, -3.35], [1, 9.62, 1.25, 3.75], [2, 12.6, .62, 9.5], [2], [3, -8.5, 1, -5.9]]; // which storey, and where
function houseClue() { const i = HCLUE.findIndex((q, i) => q[0] === HO.no && !ST.t.c.includes(i)); if (i < 0) return; const [, x, y, z] = HCLUE[i], d = inHouse('diary'), p = x == null ? { x: d.x, y: d.y + .1, z: d.z } : { x, y, z }; const q = thing({ k: 'read', txt: 'Read', icon: ICO.read, p, r: 1.4, T: .6, step: 0, clue: 1, go() { q.off = 1; clueRead(i); } }); sms(CLUES[HN][i][3], i); }
""")
rep("if (W.no === 1) clueThing(0, -11.6, 1.6, -3.35); if (W.no === 2) { const p = inHouse('diary'); clueThing(1, p.x, p.y + .1, p.z); }", "houseClue();")
rep("go: () => clueRead(2, () => { back(); S.chosen = 1; }) });", "go: () => clueRead(5, () => { back(); S.chosen = 1; }) });")
# ---- the use button
rep("function pickUse() { // what the third button would do right now\n  if (HO) return houseUse();\n", "function pickUse() { // what the third button would do right now\n  if (HO) return houseUse(); const c0 = clueHere(); if (c0) return c0;\n")
rep("const m = G.me; if (use) { const e = use.e; let ok = !m.bite && !m.lunge; if (use.k === 'hack')", "const m = G.me; if (!use && (S.clT = (S.clT || 0) - dt) <= 0) { const c = clueHere(); if (c) { use = { ...c, t: 0, q: 0 }; sfx.bag(); } } /* whoever stands in the yellow ring picks it up */\n  if (use && use.k === 'clue') { if (clueHere()?.i !== use.i) use = null; else if ((use.q = (use.t += dt) / CLUET) >= 1) { const i = use.i; use = null; clueGot(i); } }\n  else if (use) { const e = use.e; let ok = !m.bite && !m.lunge; if (use.k === 'hack')")
rep("(k === 'blood' ? 'Take' : 'Hack'); $('useIcon').setAttribute('d', t?.icon ? t.icon : k === 'blood'", "(k === 'blood' || k === 'clue' ? 'Take' : 'Hack'); b.classList.toggle('gold', k === 'clue'); $('useIcon').setAttribute('d', t?.icon ? t.icon : k === 'clue' ? ICO.hand : k === 'blood'")
rep("if (use && use.k === 'blood' && G.story) use = null;", "if (use && (use.k === 'blood' || use.k === 'clue') && G.story) { use = null; S.clT = .7; }")
# ---- fighting: zombies do more, the player less
rep("D = { easy: { z: 9, zs: 6.1, hp: 1, dmg: 8 }, normal: { z: 13, zs: 7.9, hp: 2, dmg: 11 }, hard: { z: 19, zs: 8.7, hp: 2, dmg: 15 } };", "D = { easy: { z: 9, zs: 6.1, hp: 2, dmg: 11, vd: 21 }, normal: { z: 13, zs: 7.9, hp: 3, dmg: 15, vd: 24 }, hard: { z: 19, zs: 8.7, hp: 3, dmg: 20, vd: 28 } }; // zombies: how many, how fast, how many claws they take, what one blow does; vd: a blow of a stronger vampire")
rep("hurt(22, 'A stronger vampire took your energy.', e);", "hurt(P.vd, 'A stronger vampire took your energy.', e);")
rep("const n = Math.max(6, Math.round(E * .11 + e.e * .07)) * (e.boss ? .6 : 1);", "const n = Math.max(5, Math.round(E * .083 + e.e * .053)) * (e.boss ? .6 : 1);")
rep("const e = Math.round(r ? E * rand(1.35, 2.1) + 10 : Math.max(8, Math.min(E * .8, rand(12, 26 + E * .3), rand(70, 130)))); G.v.push(mk({ e, tint:", "G.v.push(mk({ e: vampE(r), tint:")
rep("function spawn(k, a = 42, b = 92) {", "const vampE = r => { const E = G.energy; return Math.round(r % 2 ? E * rand(1.35, 2.1) + 10 : Math.max(8, Math.min(E * .8, rand(12, 26 + E * .3), rand(70, 130)))); };\nfunction spawn(k, a = 42, b = 92) {")
# ---- the world: who waits on a roof, who waits at a place
rep("  for (const e of [...G.z]) {\n    if (wallZombie(e, dt, up, P))", "  for (const e of [...G.z]) {\n    if (e.roof && roofFoe(e, dt, m, P, E)) { if (e.mem > 0) { hunters++; near2 = Math.min(near2, e.d); } continue; }\n    if (wallZombie(e, dt, up, P))")
rep("G.z.push(z); } }, 2500); } } else wander(e, 1.3, dt); }", "G.z.push(z); } }, 2500); } } else stay(e, 1.3, dt); }")
rep("    if (e.held) { e.run *= .8; continue; } if (e.rage > 0) { e.rage -= dt; e.stun = 0; } if (e.stun > 0)", "    if (e.held) { e.run *= .8; continue; } if (e.rage > 0) { e.rage -= dt; e.stun = 0; } if (e.roof && roofFoe(e, dt, m, P, E)) { if (e.mem > 0 && e.e >= E) { hunters++; near2 = Math.min(near2, e.d); } continue; } if (e.stun > 0)")
rep("else { const h = nearest(G.h, e.p, 18, h => !h.held && !h.roof && !h.npc); if (h)", "else { const h = e.post ? null : nearest(G.h, e.p, 18, h => !h.held && !h.roof && !h.npc); if (h)")
rep("else if (!loot(e, dt)) wander(e, 2.4, dt); }", "else if (e.post || !loot(e, dt)) stay(e, 2.4, dt); }")
s=s.replace(" if (!weak) G.hunters2 = 1;","").replace(", low = m.p.y < h - 1.7 || Math.abs(m.p.y - h) < 1.7 && !flat(m.p.x, m.p.z, h) && !m.bat;",";")
rep("if (CW.l.filter(e => e.mem > 0).length > 6 && once('many'))", "if (CW.l.filter(e => e.mem > 0 && G[e.k].includes(e)).length > 6 && once('many'))")
# ---- messages in the middle of the screen
rep("let msgT = 0; function say(a, b, t = 2) { const e = $('msg');", "let msgT = 0; function say(a, b, t = 2, quiet) { if (!quiet) note('', b ? says(a, b) : a, 't'); const e = $('msg');")
rep("const pop = (a, b) => say(a, b, 1.1);", "const pop = (a, b) => say(a, b, 1.1, 1);")
# ---- sounds
rep("hacked: e => play('hacked', .7, e || null), refill:", "hacked: e => play('hacked', .7, e || null), buzz: () => { const v = HO ? .4 : 1; for (const t of [0, .2]) { tone(172, 168, .13, 'square', .05 * v, t, 420); tone(344, 338, .13, 'sawtooth', .025 * v, t, 700); } tone(1175, 1175, .1, 'sine', .07 * v, .42); tone(1568, 1568, .16, 'sine', .07 * v, .52); }, mix: () => { noise(.05, 3200, 1800, .14, 3); noise(.05, 2400, 1500, .16, 3, .14); for (const [i, f] of [523, 659, 784, 1047].entries()) tone(f, f, .2, 'triangle', .09, .26 + i * .08); }, refill:")
# ---- screens and keys
rep("for (const s of ['menu', 'pause', 'over', 'tale', 'hide', 'tasks', 'board'])", "for (const s of ['menu', 'pause', 'over', 'tale', 'hide', 'tasks', 'board', 'log'])")
rep("if (G.story) tasksOpen(); }", "if (G.story) tasksOpen(); } if (e.code === 'KeyL') logOpen();")
rep("else if (G.mode === 'pause' && ['KeyP', 'KeyT', 'Tab'].includes(e.code))", "else if (G.mode === 'pause' && ['KeyP', 'KeyT', 'KeyL', 'Tab'].includes(e.code))")
rep("$('bTasks').onclick = tasksOpen; $('kBack').onclick = () => resume();", "$('bTasks').onclick = tasksOpen; $('kBack').onclick = () => resume(); $('bLog').addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); }); $('bLog').onclick = () => logOpen(); $('lBack').onclick = () => logBack?.();")
# ---- page
rep('<div class="screen hide" id="hide"><div class="card wide">', '''<div class="screen hide" id="log"><div class="card wide"><h1>Messages and items</h1><button class="go" id="lBack">Keep hunting</button><div class="lcols"><div><h2 id="lItN">Items</h2><div id="lItem" class="hide"></div><div id="lItems"></div></div><div><h2>Messages</h2><p id="lNone">No messages yet.</p><ol id="lMsgs"></ol></div></div></div></div>
<div class="screen hide" id="hide"><div class="card wide">''')
rep('</div></div><div id="tText"></div>', '</div></div><div id="tPics" class="hide"></div><div id="tText"></div>')
rep('  <button id="bTasks" aria-label="Task list">', '  <button id="bLog" aria-label="Messages and items"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4.5H20V16H11.5L7 20V16H4ZM8 8.5H16M8 12H13"/></svg><span id="logN" class="hide"></span></button>\n  <button id="bTasks" aria-label="Task list">')
rep("  .task { display:flex;", """  #bLog { position:absolute; right:calc(18px + var(--sr) + min(118px,29vh)); top:calc(118px + var(--st)); width:42px; height:42px; padding:0; border-radius:16px; border:0; background:rgba(20,12,18,.6); color:#8ff0b4; pointer-events:auto; } #bLog svg { width:24px; height:24px; display:block; margin:auto; } .hud:not(.story) #bLog { top:calc(60px + var(--st)); } #logN { position:absolute; right:-6px; top:-6px; min-width:20px; height:20px; padding:0 5px; box-sizing:border-box; border-radius:10px; background:#e8213c; color:#fff; font:700 .74rem/20px "Figtree",sans-serif; } #logN.hide { display:none; }
  .pic { display:block; flex:none; width:64px; height:64px; background:50% 50%/contain no-repeat; } .pic.hl { clip-path:polygon(0 0,56% 0,50% 9%,55% 19%,47% 30%,53% 41%,46% 52%,52% 63%,45% 74%,51% 86%,46% 100%,0 100%); translate:22% 0; } .pic.hr { clip-path:polygon(100% 0,56% 0,50% 9%,55% 19%,47% 30%,53% 41%,46% 52%,52% 63%,45% 74%,51% 86%,46% 100%,100% 100%); translate:-22% 0; } .pic.none { border-radius:14px; background:rgba(255,208,64,.16); } .pic.none::after { content:"?"; display:block; text-align:center; font:800 34px/64px "Bricolage Grotesque",system-ui,sans-serif; color:#ffd040; }
  #tPics { display:flex; align-items:center; justify-content:center; gap:14px; margin:12px 0 2px; } #tPics .pic { width:138px; height:138px; } #tPics .pic.none::after { line-height:138px; } #tPics b { font:800 2rem "Bricolage Grotesque",system-ui,sans-serif; color:#ffd040; } #tPics.hide { display:none; } #tPics .pic:has(~ .pic),#tPics .pic ~ .pic { width:112px; height:112px; }
  #lItems { display:grid; grid-template-columns:repeat(auto-fill,minmax(84px,1fr)); gap:8px; max-height:236px; overflow-y:auto; overscroll-behavior:contain; touch-action:pan-y; } #lItems button { display:block; padding:7px 4px 8px; border:1.5px solid transparent; border-radius:14px; background:rgba(255,255,255,.07); color:var(--ink); font:600 .74rem/1.2 "Figtree",sans-serif; } #lItems button.on { border-color:#ffd040; } #lItems .pic { margin:0 auto 5px; } #lItem { display:flex; gap:14px; align-items:center; margin:0 0 10px; padding:10px 14px 10px 10px; border-radius:16px; background:rgba(255,208,64,.13); } #lItem.hide { display:none; } #lItem .pic { width:104px; height:104px; } #lItem p { margin:.3em 0 0; font-size:.95rem; line-height:1.4; }
  #lMsgs { list-style:none; margin:0; padding:0; } #lMsgs li { display:flex; gap:11px; align-items:flex-start; padding:9px 0; border-bottom:1px solid rgba(255,255,255,.09); font-size:.95rem; line-height:1.4; } #lMsgs b { display:block; font-size:.8rem; color:#ff9aa3; } #lMsgs .face { width:44px; height:44px; margin:2px 0 0; border-radius:10px; } #lMsgs .face.hide { display:none; } #lMsgs .pic { width:44px; height:44px; margin-top:2px; } #lMsgs .pic.none::after { font-size:24px; line-height:44px; } #lMsgs .n { padding:14px 0 5px; font:800 1rem "Bricolage Grotesque",system-ui,sans-serif; } #lMsgs .ks b { color:#8ff0b4; } #lMsgs .ks > div { background:rgba(70,200,130,.15); border-radius:4px 14px 14px 14px; padding:6px 12px 8px; } #lMsgs .kc b { color:#ffd040; } #lMsgs .kt { padding:6px 0; font-size:.86rem; color:rgba(244,232,236,.62); } #lMsgs small,#rWho small { font-weight:500; font-size:.72rem; opacity:.75; } #rWho small { margin-left:8px; }
  #radio.sms { background:rgba(8,34,24,.93); border-color:rgba(120,240,170,.5); } #radio.sms b { color:#8ff0b4; } #bUse.gold { background:linear-gradient(0deg,rgba(255,190,30,.96) var(--q),rgba(122,84,8,.9) var(--q)); border-color:#ffe28a; box-shadow:0 0 20px rgba(255,200,60,.65); }
  @media (min-width:700px) { #log .card { max-width:900px; } .lcols { display:grid; grid-template-columns:1fr 1.25fr; gap:0 26px; } #lItems { max-height:none; overflow:visible; } }
  @media (max-height:560px) { #log h1 { display:none; } #log .card { padding-top:12px; } #log h2 { margin:.5em 0 .4em; } #log .go { margin:4px 0; padding:9px; min-height:0; } #tPics { margin:4px 0; } #tPics .pic,#tPics .pic:has(~ .pic),#tPics .pic ~ .pic { width:92px; height:92px; } }
  .task { display:flex;""")
rep("    <li><b>Robot dogs</b> (orange squares):", "    <li><b>Clues</b> (story): the yellow arrow shows the way to the next one. When you have found it, the next one appears in another part of the city. Stand in the yellow ring to take it. Many of them, zombies and vampires, wait there. Some things belong together: you keep the first and use it with the second.</li>\n    <li><b>Messages</b>: the button with the speech bubble shows everything that was said and all the things you carry. When your phone works, the nurse writes to you.</li>\n    <li><b>Robot dogs</b> (orange squares):")
open(F,'w',encoding='utf8').write(s); print('ok',len(s))
