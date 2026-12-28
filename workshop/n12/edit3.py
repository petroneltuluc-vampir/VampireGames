# the hero in scrubs, the bag, the first minute, the Keeper's figure
import sys; sys.path.insert(0,sys.path[0]); from ed import Ed
e=Ed()
# ---- movements stay in memory (96 KB), so that figures can also be loaded later
e.r("first = !PBASE; if (first) PBASE = { J: J2, get }; const { J, get: get0 } = PBASE,",
    "first = !PBASE; if (first) { let end = 0; for (const s of 'mf') for (const k in J2.clips[s]) for (const q of ['q', 'p']) { const [o, l] = J2.clips[s][k][q]; end = Math.max(end, o + l * 2); } const mv = buf.slice(base, base + end); /* only the movements are kept, not the whole file */ PBASE = { J: { bones: J2.bones, parent: J2.parent, hip: J2.hip, clips: J2.clips }, get: (T, [o, l]) => new T(mv, o, l) }; } const { J, get: get0 } = PBASE,")
e.r(".catch(() => {}).then(() => { PBASE = null; VGStore.keep(",".catch(() => {}).then(() => { VGStore.keep(")
e.r("let PBASE = null; // the first file has the skeleton and the movements, the second one only bodies","let PBASE = null; // the first file has the skeleton and the movements, the others only bodies")
# ---- the third button for things that belong to a step
e.r("if (HO) return houseUse(); const c0 = clueHere(); if (c0) return c0;","if (HO) return houseUse(); const c0 = clueHere() || stepThing(); if (c0) return c0;")
e.r("const atAmb = (a, p) =>","const stepThing = () => { const u = G.story && NIGHTS[ST.n]?.steps[ST.s]?.use, m = G.me; if (!u || m.bat || S.robe) return null; const p = u.at(); return dist(p, m.p) < 2.4 && Math.abs(p.y - m.p.y) < 1.2 ? { u, k: 'thing', txt: u.txt, icon: ICO.hand } : null; }; // something that belongs to this part of the story\nconst atAmb = (a, p) =>")
e.r("use = null; clueGot(i); } }\n  else if (use) {","use = null; clueGot(i); } }\n  else if (use && use.k === 'thing') { if (!stepThing()) use = null; else if ((use.q = (use.t += dt) / use.u.T) >= 1) { const f = use.u.f; use = null; f(); } }\n  else if (use) {")
# ---- running a night
e.r("S.cure = S.weak = S.lag = S.end = 0; S.mk = S.cand = null; S.horde = [];","S.cure = S.weak = S.lag = S.end = S.robe = S.robeT = S.crown = S.hold = S.view = 0; S.al = []; S.mk = S.cand = null; S.horde = [];")
e.r("if (ST.n === 0) { const a = amb(PL.ix.wake)","if (ST.n === 0 && ST.s < 6) { const a = amb(PL.ix.wake)")
e.r("if (G.me.bite) G.me.bite = null; if (N.steps","if (G.me.bite) { G.me.bite.e.held = 0; G.me.bite = null; } if (N.steps")
e.r("function faceOf(el, who) { const kp = who === 'The Keeper'; el.style.background = kp ? `#1a0f18 url(vampire-keeper${COMIC ? '-comic' : ''}.webp) 0 0/100% 100% no-repeat` : ''; if (kp) {",
    "function faceOf(el, who) { const kp = who === 'The Keeper' ? 'keeper' : WHO[who] === 'me' && inScrubs() ? 'scrubs' : ''; el.style.background = kp ? `#1a0f18 url(vampire-${kp}${COMIC ? '-comic' : ''}.webp) 0 0/100% 100% no-repeat` : ''; if (kp) {")
e.r("CH.door.u = 0; S.cure = 0; setDawn(0); $('hud').classList.remove('cine'); $('hud').classList.remove('story');","CH.door.u = 0; S.cure = S.view = 0; S.al = []; setDawn(0); $('dim').classList.remove('on'); $('hud').classList.remove('cine'); $('hud').classList.remove('story');")
e.r("$('hud').classList.remove('cine'); S.alarm = 0; RQ.length = 0;","$('dim').classList.remove('on'); $('hud').classList.remove('cine'); S.alarm = 0; RQ.length = 0;")
e.r("btns: [['Go', storyGo]] }); if (ST.n === HN) houseSoon(1); };","btns: [ST.n ? ['Go', storyGo] : ['Open your eyes', wakeUp]] }); if (ST.n === HN) houseSoon(1); };")
e.r("function storyOpen() { audioInit();","function storyOpen() { audioInit(); if (!ST.n) scrubLoad();")
# ---- figure
e.r("drawPerson('me', m, dt, { near: 1,","drawPerson(inScrubs() && PEOPLE.scrubs ? 'scrubs' : 'me', m, dt, { near: 1,")
e.r("want = (m.bat ? 7.6 : m.bite ? 3.5 : 4.6) * (tall ? 1.25 : 1)","want = (S.view || (m.bat ? 7.6 : m.bite ? 3.5 : 4.6)) * (tall ? 1.25 : 1)")
e.r("const dropTag = e =>","const inScrubs = () => !!G.story && ST.n === 0 && !(S.robeT > .3); // until he opens the bag he wears the clothes of the hospital\nconst dropTag = e =>")
# ---- the relog call goes to the place where all nights exist
e.r("if (ST.old) relog();\n","")
e.r("G.mode = 'menu'; storyMenu(); boardHash();","G.mode = 'menu'; if (ST.old) relog(); storyMenu(); boardHash();")
# ---- the first minute and the bag
e.r("/* ================= nights 4 to 9 and the two endings ================= */","""/* ---------- the first minute: he opens his eyes in the ambulance. One finished picture, two eyelids, some heartbeats ---------- */
let scrubP = null; const inStyle = n => `${n}${COMIC ? '-comic' : ''}.webp`, scrubLoad = () => { new Image().src = inStyle('vampire-wake'); new Image().src = inStyle('vampire-scrubs'); return scrubP ||= Promise.all([loadPeople(() => {}, 'vampire-scrubs.bin', 'vampire-scrubs-comic.bin'), loadMachines(`vampire-sack${COMIC ? '-comic' : ''}.bin`).catch(() => {})]).catch(e => { console.error(e); scrubP = null; }); };
let WK = null; function wakeUp() {
  audioInit(); const el = $('wake'), tx = $('wTxt'), T = [], at = (t, f) => T.push(setTimeout(f, t * 1000)), lids = (c, s) => { el.style.setProperty('--ls', s + 's'); el.classList.toggle('open', c === 1); el.classList.toggle('half', c === .5); }, says = t => { tx.textContent = t; tx.classList.toggle('on', !!t); }, beat = q => { for (const [d, f, v] of [[0, 62, .5], [.17, 48, .34]]) tone(f, f * .6, .16, 'sine', v * q, d, 240); }; let done = 0;
  G.mode = 'cine'; showOnly('wake'); el.className = ''; $('wPic').style.backgroundImage = `url(${inStyle('vampire-wake')})`; says('');
  const go = async () => { if (done) return; done = 1; WK = null; T.forEach(clearTimeout); says(''); lids(0, .28); await Promise.all([Promise.race([scrubLoad(), new Promise(r => setTimeout(r, 9000))]), new Promise(r => setTimeout(r, 320))]); storyGo(); el.classList.add('game'); el.classList.remove('hide'); wake(); setTimeout(() => lids(1, .9), 260); setTimeout(() => { el.className = 'hide'; }, 1300); };
  WK = { go }; for (let i = 0; i < 9; i++) at(.2 + i * .82, () => beat(1 - i * .08)); at(.7, () => lids(.5, .5)); at(1.45, () => lids(0, .22)); at(2, () => { lids(.5, .35); el.classList.add('sharp'); }); at(2.55, () => lids(0, .16)); at(2.85, () => lids(1, .7)); at(3.3, () => says('Where am I?')); at(5, () => el.classList.add('near')); at(5.5, () => says('A name, written by hand: Vlad. Is that me?')); at(8.6, go);
}
$('wake').addEventListener('click', () => WK?.go()); addEventListener('keydown', e => { if (WK && ['Space', 'Enter', 'Escape'].includes(e.code)) { e.preventDefault(); WK.go(); } });
/* ---------- the bag in the shelter: from now on he looks like Vlad ---------- */
const bagP = () => ({ x: CAMP.x + 1.15, y: CAMP.y, z: CAMP.z - .75 });
function bagOpen() { sfx.bag(); talk({ k: 'In the shelter', title: 'A bag with your name', pics: ['outfit'], text: ['A long black cape, high boots, and a breastplate with golden edges. The clothes are very old, and somebody has polished them yesterday.', 'You take off the blue scrubs of the hospital.'], btns: [['Put it on', () => { back(); S.robe = 1; S.robeT = 0; $('dim').classList.add('on'); }]] }); }
function bagTick(dt) { // dark for a moment, then he steps out of the door
  if (S.robe !== 1) return; const m = G.me, c = G.cam, was = S.robeT, q = S.robeT += dt, on = t => was < t && q >= t; m.safe = 9; IN.x = IN.y = IN.hit = IN.fly = IN.use = IN.run = 0; c.idle = 0; c.turn = null; if (q < .4) return;
  if (on(.4)) { m.p = { x: CAMP.x + .07, y: CAMP.y + .1, z: CAMP.z + .6 }; m.v = m.vx = m.vz = m.vy = m.kx = m.kz = 0; m.yaw = 0; m.act = 0; c.yaw = Math.PI - .16; c.pitch = -.05; c.y = m.p.y; S.view = c.d = 2.9; $('hud').classList.add('cine'); G.r = G.r.filter(e => e.mine); G.r.forEach((e, i) => { e.p = { x: CAMP.x - 1.5 - i, y: CAMP.y, z: CAMP.z + 4 }; e.v = 0; }); } if (on(.75)) { $('dim').classList.remove('on'); sfx.fly(); bell(.5); }
  if (on(1.1)) radio('You', 'It fits. How does somebody know my size?'); if (q > .8 && q < 2.55) IN.y = -.92; c.yaw += dt * .11; c.pitch += dt * .012; S.view = lerp(S.view, 3.7, 1 - Math.exp(-dt * .8)); if (q > 5.2) S.robe = 2;
}
/* ================= nights 4 to 9 and the two endings ================= */""")
# ---- the bag on the bed
e.r("  show2(); showLords(); const s = NIGHTS[ST.n]?.steps[ST.s],","  if (ST.n === 0 && KINDS.sack) draw(S.robeT > .3 ? 'sack2' : 'sack', CAMP.x + 1.15, CAMP.y + .425, CAMP.z - .92, -.35, 0, 0, 0, 0, 0, 0, 0, 1, WHITE, .95);\n  show2(); showLords(); const s = NIGHTS[ST.n]?.steps[ST.s],")
e.r("bat = id === 'bat', camp = id === 'camp';","bat = id === 'bat', camp = /^(camp|sack)/.test(id);")
e.r("max = { dog: 12, watch: 1, drone: 8, bat: 40, camp: 1 };","max = { dog: 12, watch: 1, drone: 8, bat: 40, camp: 1, sack: 1, sack2: 1 };")
# ---- elements
e.r("""<div id="cine" class="hide" role="dialog" aria-label="Film">""","""<div id="wake" class="hide" role="dialog" aria-label="You wake up"><div id="wPic"></div><i></i><i class="b"></i><p id="wTxt" aria-live="polite"></p><small>Tap to skip</small></div>
<div id="cine" class="hide" role="dialog" aria-label="Film">""")
e.r("""<div id="dark"></div><div id="hurt"></div>""","""<div id="dark"></div><div id="hurt"></div><div id="dim"></div>""")
e.r("  .cine > *:not(#radio) { display:none !important; }","""  .cine > *:not(#radio) { display:none !important; } #hud.cine { display:block; }
  #dim { position:absolute; inset:0; z-index:5; background:#000; opacity:0; pointer-events:none; transition:opacity .28s; } #dim.on { opacity:1; }
  #wake { position:fixed; inset:0; z-index:41; overflow:hidden; background:#000; --ls:.5s; } #wake.game { background:none; pointer-events:none; } #wake.game #wPic, #wake.game small { display:none; }
  #wPic { position:absolute; inset:-3%; background:#0a0508 50% 50%/cover no-repeat; filter:blur(16px) brightness(.6); transform:scale(1.05); transform-origin:50% 44%; transition:filter 1.5s, transform 3.4s cubic-bezier(.3,0,.3,1); } #wake.sharp #wPic { filter:none; } #wake.near #wPic { transform:scale(1.42); }
  #wake i { position:absolute; left:-30%; right:-30%; top:-2%; height:56%; background:#050203; border-radius:0 0 50% 50%/0 0 12% 12%; transform:none; transition:transform var(--ls) cubic-bezier(.5,0,.4,1); } #wake i.b { top:auto; bottom:-2%; border-radius:50% 50% 0 0/12% 12% 0 0; }
  #wake.half i { transform:translateY(-34%); } #wake.half i.b { transform:translateY(34%); } #wake.open i { transform:translateY(-104%); } #wake.open i.b { transform:translateY(104%); }
  #wTxt { position:absolute; left:16px; right:16px; bottom:calc(max(7%,22px) + var(--sb)); margin:0; text-align:center; font-size:1.2rem; font-weight:600; line-height:1.3; text-shadow:0 1px 5px #000,0 0 14px #000; opacity:0; transition:opacity .5s; } #wTxt.on { opacity:1; } #wake small { position:absolute; right:14px; top:calc(12px + var(--st, 0px)); opacity:.5; }""")
e.r("for (const s of ['menu', 'pause', 'over', 'tale', 'hide', 'tasks', 'board', 'log'])","for (const s of ['menu', 'pause', 'over', 'tale', 'hide', 'tasks', 'board', 'log', 'wake'])")
e.done()
