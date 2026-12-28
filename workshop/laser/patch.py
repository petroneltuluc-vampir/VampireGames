import re,sys
P='/home/user/wizard-repo/flight.html'; s=open(P).read(); G=open('guns.js').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: print('COUNT',c,'for',a[:110]); sys.exit(1)
    s=s.replace(a,b)
def cut(a,b,new):  # replace from a up to (not incl.) b
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
R("APP_VERSION = '31'","APP_VERSION = '32'")
# css + html
R("  #fxBar.on { opacity:1; }","""  .it.gun { border-width:3px; background:rgba(20,26,24,.5); -webkit-user-select:none; user-select:none; } .it.gun b { display:none; } .it.gun svg { width:46px; height:46px; pointer-events:none; } .it.gun.hot { background:rgba(255,255,255,.28); transform:scale(.95); }
  #bars { position:absolute; left:50%; bottom:max(26px,calc(env(safe-area-inset-bottom) + 16px)); width:min(230px,34vw); transform:translateX(-50%); }
  #bars div { position:relative; height:17px; margin-top:4px; border-radius:9px; overflow:hidden; background:rgba(8,12,18,.62); box-shadow:0 0 0 1.5px rgba(255,255,255,.3); }
  #bars i { position:absolute; left:0; top:0; bottom:0; width:0; background:#35c26a; transition:width .15s; } #bars div + div i { background:#2f8cff; } #bars .low i { background:#f0423a; }
  #bars b { position:relative; display:block; text-align:center; font-size:.74rem; line-height:17px; text-shadow:0 1px 2px #000,0 0 3px #000; }
  #hurt { position:absolute; inset:0; opacity:0; transition:opacity .3s; box-shadow:inset 0 0 90px 24px #ff2a1a; } #hurt.e { opacity:.75; transition:none; } #hurt.s { opacity:.6; transition:none; box-shadow:inset 0 0 90px 20px #2f8cff; }
  #fxBar.on { opacity:1; }""")
R('<div class="hud hide" id="hud">\n','<div class="hud hide" id="hud">\n  <div id="hurt"></div>\n')
R('  <div id="fxBar"><span></span><i></i></div>\n','  <div id="fxBar"><span></span><i></i></div>\n  <div id="bars" class="hide"><div><i></i><b></b></div><div><i></i><b></b></div></div>\n')
# guns on the bikes
R("  plate('paint', [[-.5, 0], [.25, 0], [-.35, .42]","""  if (OPEN) for (const s of [-1, 1]) { // the pulse lasers
    put('metal', new THREE.BoxGeometry(.2, .05, .3), s * .32, -.03, 1.12); put('dark', new THREE.CylinderGeometry(.062, .085, .72, 14), s * .42, -.03, 1.2, Math.PI / 2); put('metal', new THREE.CylinderGeometry(.034, .034, .56, 12), s * .42, -.03, 1.8, Math.PI / 2);
    for (const z of [1.62, 1.78]) put('light', new THREE.TorusGeometry(.05, .014, 6, 16), s * .42, -.03, z); put('dark', new THREE.CylinderGeometry(.052, .046, .12, 14, 1, true), s * .42, -.03, 2.1, Math.PI / 2);
  }
  plate('paint', [[-.5, 0], [.25, 0], [-.35, .42]""")
# sounds
R("  empty() { tone(150","""  laser(k) { // a pulse: a tone that falls very fast
    if (!AU.ctx || k <= .02) return; const C = AU.ctx, t = C.currentTime, g = C.createGain(); g.gain.setValueAtTime(.16 * k, t); g.gain.exponentialRampToValueAtTime(.0001, t + .16); g.connect(AU.master);
    for (const [type, f, a] of [['sawtooth', 1500, .5], ['sine', 2300, .7]]) { const o = C.createOscillator(), h = C.createGain(); o.type = type; h.gain.value = a; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f * .13, t + .14); o.connect(h); h.connect(g); o.start(t); o.stop(t + .18); }
  },
  hitmark() { tone(1650, .06, 'triangle', .2); },
  zap(soft) { noiseBurst(.16, soft ? 2400 : 1300, soft ? 900 : 260, soft ? .4 : .7, .9); tone(soft ? 520 : 130, .16, soft ? 'sine' : 'square', soft ? .16 : .12); },
  boom(k) { noiseBurst(.8, 900, 60, 1.1 * k, .5); tone(60, .7, 'sine', .5 * k); tone(41, 1, 'triangle', .4 * k); },
  empty() { tone(150""")
# state
R("S.hits = 0; S.ra = null; S.turn = 0;\n","S.hits = 0; S.ra = null; S.turn = 0; S.deaths = 0; S.hp = 100; S.sh = 0; S.dead = false; S.gunT = 0; S.hurtHud = 0; $('hurt').className = '';\n")
R("if (OPEN) { TKEY = KEY + '-' + LAPS + 'laps';","if (OPEN) { TKEY = KEY + '-' + LAPS + 'laps-laser';")
R("const LAP_POINTS = 3; // a hit gives 1 point, a whole lap 3","const LAP_POINTS = 3, DOWN_POINTS = 3; // for a whole lap, and for shooting somebody down (o.hits counts those)")
R("return (o.hits || 0) + LAP_POINTS","return DOWN_POINTS * (o.hits || 0) + LAP_POINTS")
R("const bits = [S.hits + (S.hits === 1 ? ' hit' : ' hits'), lapText(n)","const bits = [S.hits + ' shot down', 'shot down yourself ' + timesText(S.deaths), lapText(n)")
R("const ptText = n =>","const timesText = n => n === 1 ? 'once' : n + ' times';\nconst ptText = n =>")
R("(n[1] === 1 ? 'once' : n[1] + ' times'), S.hits + (S.hits === 1 ? ' hit' : ' hits'),","timesText(n[1]), S.hits + ' shot down', 'shot down yourself ' + timesText(S.deaths),")
R("${s[1]} saved, ${h} hit${h === 1 ? '' : 's'}</td>","${s[1]} saved, ${h} shot down</td>")
R("${o.hits | 0} hit${(o.hits | 0) === 1 ? '' : 's'}, ${lapText","${o.hits | 0} shot down, ${lapText")
R("<td class=\"small\">${+r.h} hit${r.h === 1 ? '' : 's'}</td>","<td class=\"small\">${+r.h} shot down</td>")
R("      if (OPEN) { putBack(S);","      if (S.dead) { goHome(meR()); return; }\n      if (OPEN) { putBack(S);")
R("bike.visible = !(S.invuln > 0 &&","bike.visible = !S.dead && !(S.invuln > 0 &&")
R("if (OPEN) { if (b.crashT <= 0) { putBack(b);","if (OPEN) { if (b.crashT <= 0 && b.dead) goHome(b); else if (b.crashT <= 0) { putBack(b);")
# flags
R("Whoever carries a flag loses it when hit\n// by a seed, when crashing,","Whoever carries a flag loses it when shot\n// down, when crashing,")
i=s.index("function ctfHit(r)"); s=s[:i]+s[s.index("\n",i)+1:]
R("or hit them with a seed","or shoot them down")
R("when its carrier is hit by a seed or crashes","when its carrier is shot down or crashes")
R("<b>Hit somebody with a spore: 1 point. A lap around both giants: 3 points.</b>","<b>Shoot somebody down: 3 points. A lap around both giants: 3 points.</b>")
R("Collect spores, shoot the others, and fly","Shoot the others with your pulse lasers, collect shields, and fly")
R("Two teams, two flags, three wide paths,","Two teams with pulse lasers, two flags, three wide paths,")
# hud
R("    if (CTF) { ctfHud(now); return; }","    if (OPEN) barsHud(dt);\n    if (CTF) { ctfHud(now); return; }")
R("  GIANTS.forEach((G, k) => { const [a, b] = edge(","  if (HOME) { const [a, b] = edge(HOME.x, HOME.z); g.strokeStyle = HOME.col; g.fillStyle = HOME.col; g.lineWidth = 3; g.beginPath(); g.arc(a, b, 8, 0, 7); g.stroke(); g.beginPath(); g.arc(a, b, 3, 0, 7); g.fill(); }\n  GIANTS.forEach((G, k) => { const [a, b] = edge(")
# label with bars
R("""  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const sp = new""","""  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; let old = '';
  const sp = new""")
R("  sp.scale.set(3.4, .85, 1); return sp;","""  sp.scale.set(3.4, .85, 1);
  if (OPEN) sp.userData.bars = (hp, sh) => { // energy (green, red when low) and shield (blue) under the name
    if (old === hp + '/' + sh) return; old = hp + '/' + sh; g.clearRect(0, 0, 256, 64); const W = 190, x = 33, bar = (y, v, col) => { g.fillStyle = 'rgba(8,12,18,.75)'; g.beginPath(); g.roundRect(x - 2, y - 2, W + 4, 11, 5); g.fill(); if (v > 0) { g.fillStyle = col; g.fillRect(x, y, W * v / 100, 7); } };
    g.fillStyle = 'rgba(10,16,12,.62)'; g.beginPath(); g.roundRect((256 - w) / 2, 1, w, 36, 18); g.fill(); g.fillStyle = color; g.beginPath(); g.arc((256 - w) / 2 + 18, 19, 7, 0, 7); g.fill(); g.fillStyle = '#fff'; g.font = 'bold 30px system-ui, sans-serif'; g.fillText(text, 136, 20, 200);
    bar(41, hp, hp <= 30 ? '#ff4a3a' : '#3fe07a'); if (sh) bar(53, sh, '#3f9dff'); t.needsUpdate = true;
  };
  return sp;""")
R("bank: 0, v: 0, idx: i, gate: 0, hits: 0,","bank: 0, v: 0, idx: i, gate: 0, hits: 0, hp: 100, sh: 0, dead: false,")
R("r.mesh.visible = r.label.visible = !r.gone;\n    if (r.gone) continue;","r.mesh.visible = r.label.visible = !r.gone && !r.dead; if (r.invuln > 0 && OPEN && Math.floor(now / 90) % 2) r.mesh.visible = false;\n    if (r.gone) continue;")
R("  itemsStep(dt); if (CTF) ctfStep(dt);","  itemsStep(dt); if (OPEN) lasersStep(dt); if (CTF) ctfStep(dt);")
# computer players
R("other = FLAGS[1 - b.team], have = b.have ? b.have[0] + b.have[1] : 0;","other = FLAGS[1 - b.team];")
R("// on the way: pick up seeds that lie ahead","// on the way: pick up shields that lie ahead")
R("const w = have < 4 ? nextSpore(b, b.role === 'guard' && have < 2 ? .5 : .88) : null;","const w = b.sh < 60 ? nextSpore(b, b.role === 'guard' && b.sh < 30 ? .5 : .88) : null;")
R("// Computer players in the open world: collect spores, hunt somebody,","// Computer players in the open world: collect shields, hunt somebody,")
R("  const have = b.have ? b.have[0] + b.have[1] : 0, G = GIANTS","  const weak = b.hp + b.sh < 70, G = GIANTS")
R("else if (have < 3 && p < .8) {","else if (b.sh < 50 && p < (weak ? .85 : .4)) {")
R("else if (have && p < .72) {","else if (p < .72) {")
R("b.want = have < 6 ? nextSpore(b) : null;","b.want = b.sh < 75 ? nextSpore(b) : null;")
R("if (b.prey && have && !b.prey.gone)","if (b.prey && !b.prey.gone && !(b.prey.me ? S : b.prey).dead)")
# items
R("// Forest: purple and green seeds. Alien desert","// In the open worlds (forest: purple and green seeds, mushroom valley: orange and blue spores) they give shield, see below.\n// On the race tracks they are thrown. Alien desert")
R("const OPEN_ITEMS = 230,","const OPEN_ITEMS = 130, ITEM_SHIELD = [25, 50],")
R("['purple seed', 'green seed', 'blue seed']","['purple seed', 'green seed']")
R("['#b765ff', '#3dff9a', '#3a94ff']","['#b765ff', '#3dff9a']")
R("return [g, g, g]; }","return [g, g]; }")
R("const ITEM_MAT = CTF ? [0, 1, 2].map(itemMat) : [itemMat(0), itemMat(1)];","const ITEM_MAT = [itemMat(0), itemMat(1)];")
R("const posOf = r => r.me ? S : {","const posOf = r => r.me ? S : r.bot && simulateBots() ? r : {")
R("it.kind = rg() < .5 ? 0 : 1; if (CTF && rg() < .2) it.kind = 2;","it.kind = rg() < (OPEN ? .66 : .5) ? 0 : 1;")
R("ITEMS.cool = 0; S.shield = 0; if (S.bubble)","ITEMS.cool = 0; S.sh = 0; GUN.bolts.length = GUN.sparks.length = GUN.flashes.length = GUN.out.length = 0; GUN.tap = false; if (GUN_MESH) lasersDraw(); if (S.bubble)")
R("it.wait = 6; it.mesh.visible","it.wait = OPEN ? 14 : 6; it.mesh.visible")
i=s.index("  if (OPEN && by !== r.id) { const h = racerById(by);"); s=s[:i]+s[s.index("\n",i)+1:]
R("GIANT ? '+1 point' : kind ? 'Double","kind ? 'Double")
R("  if (CTF && !own) ctfHit(r);\n","")
R("o.gone || (CTF && o.team === r.team) || (o.me","o.gone || (o.me"); R("if (d > (OPEN ? 130 : 95) || d < 1)","if (d > 95 || d < 1)")
R("function fire(kind) {\n  if (S.state !== 'fly' || !RACE.on || ITEMS.cool > 0) return;","function fire(kind) {\n  if (S.state !== 'fly' || !RACE.on) return; if (OPEN) { GUN.tap = true; return; }\n  if (ITEMS.cool > 0) return;")
R("  else if (msg.t === 'shot') {","  else if (OPEN) { const r = racerById(msg.v); if (r && msg.t === 'hit' && ownBike(r)) damage(r, msg.by); else if (r && msg.t === 'down' && !ownBike(r)) down(r, msg.by); }\n  else if (msg.t === 'shot') {")
R("(it.kind === 2 ? p.shield : have[0] + have[1] >= ITEM_MAX)) continue;","(OPEN ? p.sh >= FULL : have[0] + have[1] >= ITEM_MAX)) continue;")
R("if (!r.me && it.kind < 2 && have[it.kind] >= 5)","if (!OPEN && !r.me && have[it.kind] >= 5)")
R("if (it.kind === 2) p.shield = 1; else have[it.kind]++;","if (OPEN) p.sh = Math.min(FULL, p.sh + ITEM_SHIELD[it.kind]); else have[it.kind]++;")
R("if (it.kind === 2) { sfx.shield(true); showMsg('Shield!', 'It stops one hit', 1); } else sfx.pick(it.kind); showItems(true); }","if (OPEN) { sfx.shield(true); showMsg('+' + ITEM_SHIELD[it.kind] + '% shield', '', .9); } else sfx.pick(it.kind); showItems(true); }")
R("    if (r.me) continue;\n    // computer players use what they have","    if (r.me || OPEN) continue;\n    // computer players use what they have")
cut("    if (OPEN) { // here they shoot whenever","    if (have[1] && Math.random() < .5 && targetFor(r))","")
R("let gone = h.life <= 0; if (CTF && collide(h.x, h.z, 0) < 0) { burst(h.kind, h.x, h.y, h.z); gone = true; } // a trunk is in the way","let gone = h.life <= 0;")
R("if (r.id === h.by || r.gone || (CTF && racerById(h.by)?.team === r.team)) continue;","if (r.id === h.by || r.gone) continue;")
R("if (!(CTF && shieldStops(r, h.by))) hitRacer(r, h.kind, h.by, true); gone = true;","hitRacer(r, h.kind, h.by, true); gone = true;")
cut("// a blue seed becomes a bubble around the bike","function itemsDraw(dt, now) {",G)
R("  if (CTF) shieldsDraw();\n","  if (OPEN) { shieldsDraw(); lasersDraw(); }\n")
R("S.state === 'fly' && ITEMS.have[0] + ITEMS.have[1] > 0 ? targetFor(me) : null;","S.state === 'fly' ? OPEN ? laserTarget(me) : ITEMS.have[0] + ITEMS.have[1] > 0 ? targetFor(me) : null : null;")
R("aimRing.material.rotation = now / 900; }","aimRing.material.rotation = now / 900; if (OPEN) { aimRing.material.color.set(GUN.hitT > 0 ? '#ff5a3a' : '#ffffff'); if (GUN.hitT > 0) aimRing.scale.multiplyScalar(1.18); } }")
R("// a ring around the vehicle that a throw would go for","// a ring around the vehicle that a throw, or the lasers, would go for")
R("  const [a, b] = ITEMS.have, n = a + b;","  if (OPEN) return; const [a, b] = ITEMS.have, n = a + b;")
R("' : '') + (S.shield ? ' + shield' : '');","' : '');") if "' : '') + (S.shield" in s else R(" + (S.shield ? ' + shield' : '');",";")
cut("$('bCone').setAttribute('aria-label'","function showItems(pop)","""$('bCone').setAttribute('aria-label', 'Throw ' + aItem(0)); $('bNut').setAttribute('aria-label', 'Throw ' + aItem(1));
if (OPEN) { // both buttons fire the lasers, for either thumb
  for (const id of ['bCone', 'bNut']) { const b = $(id); b.classList.add('gun'); b.style.borderColor = '#ff5a4a'; b.setAttribute('aria-label', 'Fire the lasers'); b.firstElementChild.innerHTML = '<svg viewBox="0 0 40 40" fill="none" stroke-linecap="round"><g stroke="#ff4a3a" stroke-width="7" opacity=".55"><path d="M13 27V7M27 33V13"/></g><g stroke="#fff" stroke-width="2.6"><path d="M13 27V7M27 33V13"/></g></svg>'; }
  $('bars').classList.remove('hide');
}
""")
cut("for (const [id, k] of [['bCone', 0], ['bNut', 1]]) $(id).addEventListener","addEventListener('contextmenu'","""const holdGun = (k, on) => { if (on && S.state === 'fly') GUN.tap = true; GUN.hold[on ? 'add' : 'delete'](k); for (const id of ['bCone', 'bNut']) $(id).classList.toggle('hot', GUN.hold.size > 0); }; // lasers fire as long as something is held down
for (const [id, k] of [['bCone', 0], ['bNut', 1]]) $(id).addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); if (OPEN) holdGun(e.pointerId, true); else fire(k); });
// PC: left mouse button or space throws, right mouse button or E throws the other kind. In the open worlds all of them fire the lasers
$('c').addEventListener('pointerdown', e => { if (e.pointerType === 'touch') return; if (OPEN) holdGun(e.pointerId, true); else if (e.button === 0) fire(0); else if (e.button === 2) fire(1); });
if (OPEN) {
  for (const t of ['pointerup', 'pointercancel']) addEventListener(t, e => { if (GUN.hold.has(e.pointerId)) holdGun(e.pointerId, false); }, true);
  const none = () => { GUN.hold.clear(); holdGun('', false); }; addEventListener('blur', none); document.addEventListener('visibilitychange', none);
  addEventListener('keyup', e => { if (e.code === 'Space' || e.code === 'KeyE') holdGun('key', false); });
}
""")
R("  if (e.code === 'Space') { e.preventDefault(); fire(0); }","  if (OPEN && (e.code === 'Space' || e.code === 'KeyE')) { e.preventDefault(); holdGun('key', true); return; }\n  if (e.code === 'Space') { e.preventDefault(); fire(0); }")
cut("    li.innerHTML = `Collect <b>${s(slow)}","  }\n}\n","""    if (OPEN) {
      const add = h => { const l = document.createElement('li'); l.innerHTML = h; $(id).append(l); };
      add(`Your bike has <b>pulse lasers</b>. Hold ${id === 'howTilt' ? 'a red button (left or right)' : 'the mouse button or Space'} to fire. They aim by themselves at the bike with the white ring.`);
      add(`Each hit takes <b>10% energy</b>. With no energy left, you start again at your home base${CTF ? '' : ' (the green circle)'} with full energy.`);
      add(`Collect <b>${s(slow)}</b> for <b>25% shield</b> and <b>${s(fast)}</b> for <b>50% shield</b>. Hits use up the shield first.`);
      if (CTF) add('Three <b>bright paths</b> lead from base to base. You can also fly anywhere between the trees. If you only brush a tree, your bike slides past it. You crash when you hit it head-on.');
      continue;
    }
    li.innerHTML = `Collect <b>${s(slow)}</b> and <b>${s(fast)}</b> on the road, up to ${ITEM_MAX} together.`;
    l2.innerHTML = `They fly at the vehicle with the white ring. Press ${a} to throw ${aItem(0)}: it is slowed to half speed for 3 seconds. Press ${b} to throw ${aItem(1)}: it shoots off at double speed for 3 seconds and may crash. With nobody in front, the ${fast} speeds up your own bike.`;
    $(id).append(li, l2);
""")
# net
R("(t === 'pick' || t === 'shot' || t === 'hit')","(t === 'pick' || t === 'shot' || t === 'hit' || t === 'down')")
R("if (t === 's' && msg.raceId === RACE.id) applyState(msg.id, msg.d);","if (t === 's' && msg.raceId === RACE.id) { applyState(msg.id, msg.d); if (OPEN && msg.q && RACE.on) heardBolts(msg.q); }")
R("if (CTF) r.shield = d[11] ? 1 : 0;","if (OPEN && d[12] != null) { if (r.sh > 0 && d[11] <= 0 && !r.dead && Math.hypot(r.x - S.x, r.z - S.z) < 60) sfx.shield(false); if (d[11] + d[12] < r.sh + r.hp) r.hurtT = .25; r.sh = clamp(+d[11] || 0, 0, 100); r.hp = clamp(+d[12] || 0, 0, 100); r.dead = d[8] === 2; r.invuln = d[13] ? 1 : 0; }")
R("S.state === 'crash' ? 1 : 0, S.fin, S.hits, S.shield ? 1 : 0] }, 0);","S.state === 'crash' ? S.dead ? 2 : 1 : 0, S.fin, S.hits, S.sh, S.hp, S.invuln > 0 ? 1 : 0], ...(GUN.out.length ? { q: GUN.out.splice(0, 20) } : {}) }, 0);")
R("r.crash ? 1 : 0, r.fin, r.hits || 0, r.shield ? 1 : 0];","r.crash ? r.dead ? 2 : 1 : 0, r.fin, r.hits || 0, r.sh, r.hp, r.invuln > 0 ? 1 : 0];")
R("window.__FLIGHT = { ","window.__FLIGHT = { GUN, LASER, HOME, damage, shoot, laserTarget, goHome, homePose, ")
open(P,'w').write(s)
