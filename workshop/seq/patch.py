import subprocess,re
R='/home/user/vampiregames'
s=subprocess.check_output(['git','-C',R,'show','3400575:flight.html']).decode()
rd=lambda f:open(f).read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:110])
    s=s.replace(a,b)
rep("const APP_VERSION = '18'","const APP_VERSION = '23'")
rep("const DESERT = TRACK === 'desert', OPEN = TRACK === 'open', SHROOM = TRACK === 'mushroom' || OPEN; // neither: the forest. OPEN: the mushroom world without a road",
"// CTF: the sequoia forest with two flags. GIANT: the mushroom world without a road. OPEN: either of them, a wide world without gates\nconst DESERT = TRACK === 'desert', CTF = TRACK === 'forest', GIANT = TRACK === 'open', OPEN = GIANT || CTF, SHROOM = TRACK === 'mushroom' || GIANT;")
rep("{ forest: 'Forest', desert","{ forest: 'Sequoia forest', desert")
rep("(OPEN ? '' : ' track')","(CTF ? ', capture the flag' : OPEN ? '' : ' track')")
# light and mist
rep("SHROOM ? '#0f5c80' : DESERT ? '#7d8fa8' : '#a9bfae'","SHROOM ? '#0f5c80' : DESERT ? '#7d8fa8' : '#5f8468'")
rep("const FOG_DENSITY = OPEN ? 0.0056 : SHROOM ? 0.0088 : DESERT ? 0.0058 : 0.0105;","const FOG_DENSITY = CTF ? 0.0058 : OPEN ? 0.0056 : SHROOM ? 0.0088 : 0.0058, SEED_DENS = { value: FOG_DENSITY };")
rep(": new THREE.Vector3(-0.45, 0.78, 0.43).normalize();",": CTF ? new THREE.Vector3(-0.5, 0.62, 0.5).normalize() : new THREE.Vector3(-0.45, 0.78, 0.43).normalize();")
rep("new THREE.HemisphereLight('#cfe3ff', '#3b4a26', 1.25)","new THREE.HemisphereLight('#b9dcc4', '#3a4a1c', 1.35)")
rep("DESERT ? '#ffd39c' : '#fff0d2', SHROOM ? 1.15 : DESERT ? 3.0 : 2.6","DESERT ? '#ffd39c' : '#ffdca0', SHROOM ? 1.15 : DESERT ? 3.0 : 3.1")
a=s.index("  const dayFrag = '"); b=s.index("\n",a)
s=s[:a]+s[b+1:]
k=s.index("  // the mushroom world: teal mist")
s=s[:k]+rd('sky.js').replace("'uniform float uQ;\\n' + nightFragHead","'uniform float uQ;\\n' + nightFrag.slice(0, nightFrag.indexOf('void main'))")+s[k:]
rep("DESERT ? '#050a1d' : '#5d8fc9'","DESERT ? '#050a1d' : '#d8e8a0'")
# world
rep("const WORLD_R = 430, GIANTS = OPEN ?","const WORLD_R = CTF ? 370 : 430, GIANTS = GIANT ?")
rep("const PONDS = OPEN ?","const PONDS = GIANT ?"); rep("const CRYSTALS = OPEN ?","const CRYSTALS = GIANT ?")
rep("const RINGS = OPEN ? [[-110, -110], [60, 90], [-160, 310], [220, -310], [340, -60], [-370, -40]] : [];","const RINGS = GIANT ? [[-110, -110], [60, 90], [-160, 310], [220, -310], [340, -60], [-370, -40]] : CTF ? [[0, 0]] : [];")
rep("function loopR(th) {",rd('world.js')+"function loopR(th) {")
rep("if (OPEN) { const q = loopR(t2);","if (GIANT) { const q = loopR(t2);")
rep(": 300 + 62 * Math.sin(3 * th + 0.4) + 22 * Math.sin(8 * th + 1.3) + 6 * Math.sin(13 * th + 2);",": 205 + 55 * Math.sin(3 * th + 0.4) + 16 * Math.sin(8 * th + 1.3); // the forest: only for the flight behind the menu")
rep("for (const g of GIANTS) { g.y = openH(g.x, g.z); FLATS.push([g.x, g.z, 34, g.y]); }","for (const g of GIANTS) { g.y = openH(g.x, g.z); FLATS.push([g.x, g.z, 34, g.y]); }\nif (CTF) { for (const T of TEAMS) FLATS.push([T.x, T.z, 25, openH(T.x, T.z)]); FLATS.push([0, 0, 42, openH(0, 0)]); for (const [x, z] of LOGS) FLATS.push([x, z, 29, openH(x, z)]); }")
rep("  return 17 * fbm(x / 210 + 3,","  if (CTF) return 20 * fbm(x / 190 + 7, z / 190, 3) - 10 + 2 * vnoise(x / 26, z / 26) + .8 * vnoise(x / 8.5, z / 8.5) + Math.min(75, rim * rim * .018 + rim * .12);\n  return 17 * fbm(x / 210 + 3,")
rep("smooth(clamp((Math.sqrt(q) / fr - 1) / .7, 0, 1))); }\n    return h;","smooth(clamp((Math.sqrt(q) / fr - 1) / .7, 0, 1))); }\n    return CTF ? h + valleyH(x, z) : h;")
rep("  if (OPEN) { cMoss.set('#37a890');","  if (CTF) { cMoss.set('#5c9a22'); cNeedle.set('#5a7a1e'); cDark.set('#2f6420'); }\n  else if (OPEN) { cMoss.set('#37a890');")
rep("if (SHROOM) glowing(m, 'ground');","if (SHROOM) glowing(m, 'ground'); if (CTF) mossy(m, { ground: true });")
rep("      if (OPEN) { // each part of the world has its own colour","      if (GIANT) { // each part of the world has its own colour")
# trees
rep("// each part: [geometry, material, which colour (1 = foliage tint",rd('trees.js')+"\n// each part: [geometry, material, which colour (1 = foliage tint")
a=s.index("const TYPES = SHROOM ?"); b=s.index("\n};\n",a)+4
s=s[:a]+"const TYPES = SHROOM ? shroomTypes() : DESERT ? desertTypes() : sequoiaTypes();\n"+s[b:]
rep("if (SHROOM) {\n  // giants on both sides",rd('place.js').rstrip()+" if (SHROOM) {\n  // giants on both sides")
# the old forest's placement goes
a=s.index("} else {\n  for (const t in TYPES) TYPES[t].store = makeStore();\n  const SP = 6.3"); b=s.index("const fernStore = makeStore()",a)
s=s[:a]+"}\n"+s[b:]
rep("FLORA = SHROOM ? shroomFlora().map((geo, k) => ({ geo, k, store: makeStore() })) : [];","FLORA = (SHROOM ? shroomFlora() : CTF ? [seedGeo(3, 1)] : []).map((geo, k) => ({ geo, k, store: makeStore() }));")
rep("if (vnoise(x / 26 + 3, z / 26) < .42 || inPond(x, z)) continue; }","if (vnoise(x / 26 + 3, z / 26) < .42 || inPond(x, z) || (CTF && (TEAMS.some(T => Math.hypot(x - T.x, z - T.z) < 12) || solid(x, z, .3) < 0))) continue; }")
rep("    if (R() < (DESERT ? .45 : .06)) {","    if (R() < (DESERT ? .45 : .06) && !(CTF && collide(x, z, .5) < 0)) {")
rep("    const y = groundH(x, z);\n    if (DESERT && R() < .7) continue;","    const y = groundH(x, z) + (CTF ? Math.max(0, rootTop(x, z) - valleyH(x, z) - .35) : 0); // ferns also grow on the roots\n    if (DESERT && R() < .7) continue;")
rep("const s = SHROOM ? rnd(1, 2.9) : rnd(.7, 1.6);","const s = SHROOM ? rnd(1, 2.9) : CTF ? rnd(1.1, 2.7) : rnd(.7, 1.6);")
rep("  finishStore(fernStore); finishStore(rockStore);\n","""  finishStore(fernStore); finishStore(rockStore);
  if (CTF) for (let k = 0; k < tries * .05; k++) { // seeds that have come down and go on glowing in the moss
    const [x, z] = inWorld(), s = rnd(.45, .95); if (collide(x, z, .4) < 0) continue;
    q.setFromEuler(new THREE.Euler(rnd(-.35, .35), R() * 6, rnd(-.35, .35))); m4.compose(V3(x, groundH(x, z) + .12 * s, z), q, V3(s, s, s)); storeAdd(FLORA[0].store, m4, new THREE.Color(pick(SEED_COLS)).multiplyScalar(.8), one, x, groundH(x, z), z, s);
  }
""")
rep("const rockPool = makePool([[rockGeo, new THREE.MeshLambertMaterial(","const rockPool = makePool([[rockGeo, CTF ? mossy(new THREE.MeshLambertMaterial({ map: texRock, color: '#8d8a80' }), { up: 1.4, low: .8, reach: .6, start: .35 }) : new THREE.MeshLambertMaterial(")
rep("{ own: true, sway: F.k !== 1 }","{ own: true, sway: SHROOM && F.k !== 1 }")
rep("foliageMat(texFern, '#0a1406')","foliageMat(texFern, '#1d3a10')")
rep(": new THREE.Color().setHSL(rnd(.2, .3), rnd(.25, .5), rnd(.7, .9)), one, x, y + .5, z, s);",": new THREE.Color().setHSL(rnd(.22, .33), rnd(.4, .7), rnd(.8, .95)).multiplyScalar(2.1), one, x, y + .5, z, s);")
rep("const LOD_FULL = OPEN ?","const LOD_FULL = CTF ? { near: 135, far: 360, fern: 85, rock: 130 } : OPEN ?")
rep("  GQ.value = level > 2 ? 1 : 0;","  SEED_DENS.value = scene.fog.density; if (SEEDS) SEEDS.show([420, 340, 260, 170, 90][level]);\n  GQ.value = level > 2 ? 1 : 0;")
rep("opacity: SHROOM ? .12 : .16,","opacity: SHROOM ? .12 : .2,")
rep("const n = 90, im = new THREE.InstancedMesh(geo, mat, n);","const n = CTF ? 170 : 90, im = new THREE.InstancedMesh(geo, mat, n);")
rep("const L = rnd(22, 40), W = rnd(2, 6);","const L = CTF ? rnd(45, 85) : rnd(22, 40), W = CTF ? rnd(4, 13) : rnd(2, 6);")
rep("if (OPEN) {\n  const looks = [","if (GIANT) {\n  const looks = [")
# beams shared by the giants and the bases
a=s.index("    const beam = new THREE.ShaderMaterial("); b=s.index("    const bm = new THREE.Mesh(beamGeo, beam)",a)
body=s[a:b].strip()[len("const beam = "):].replace("new THREE.Color(g.col)","new THREE.Color(col)")
s=s[:a]+"    const beam = beamMat(g.col);\n"+s[b:]
rep("// ---------------------------------------------------------------- the open world: giants, ponds, crystals\n","const beamMat = col => "+body+"\n"+rd('bases.js')+"// ---------------------------------------------------------------- the open world: giants, ponds, crystals\n")
rep("DESERT ? '#ffd9a8' : '#fff3d0'","DESERT ? '#ffd9a8' : '#efffb0'")
rep("if (!SHROOM || !(renderer","if (!(SHROOM || CTF) || !(renderer")
# rules
rep("const NO_END = 99;","const NO_END = 99, CTFLAPS = n => n === NO_END || n === 1e6 ? 'no end' : n === 1 ? 'the first flag wins' : 'first to ' + n + ' flags';")
rep("const lapText = n => n ===","const lapText = n => CTF ? CTFLAPS(n) : n ===")
rep("const g = gridSlot(RACE.mySlot || 0); placeAt(g.i, 0, g.lat); S.fin = null;","const g = gridSlot(RACE.mySlot || 0); placeAt(g.i, 0, g.lat); S.fin = null; if (CTF && meR()) Object.assign(S, spawnPose(meR()), { aimT: 0 });")
rep("if (edgeStep(S, dt) && S.msgT <= 0) showMsg('The edge of the valley', 'You are turned around', .6);","if (edgeStep(S, dt) && S.msgT <= 0) showMsg('The edge of the ' + (CTF ? 'forest' : 'valley'), 'You are turned around', .6);\n  if (CTF) return;")
rep("  sfx.finish();\n  const pts = pointsOf({ me: true })","  sfx.finish(); if (CTF) { if (NET.role !== 'guest') { CT.over = true; ctfSend(); } ctfFinish(); setTimeout(() => { if (S.state === 'done') showDone(); }, 1500); return; }\n  const pts = pointsOf({ me: true })")
rep("// the big arrow: straight to the next giant",rd('nav.js')+rd('ctf.js')+"// the big arrow: straight to the next giant")
rep("  for (const r of RACE.list) { if (r.me || r.gone) continue; const [a, b, out]","  if (CTF) ctfRadar(g, edge, now);\n  for (const r of RACE.list) { if (r.me || r.gone) continue; const [a, b, out]")
rep("S.v = (base + clamp(target - base, -22 * dt, 14 * dt)) * S.fx;","S.v = (base + clamp(target * (CTF ? heavy(flagOf(meR()?.id)) : 1) - base, -22 * dt, 14 * dt)) * S.fx;")
rep("b.v = (base + clamp(target - base, -22 * dt, 14 * dt)) * b.fx;","b.v = (base + clamp(target * (CTF ? heavy(flagOf(b.id)) : 1) - base, -22 * dt, 14 * dt)) * b.fx;")
rep("  camera.lookAt(camLook); scatterUpdate();","  camera.lookAt(camLook); scatterUpdate(); if (SEEDS) { SEEDS.cam.copy(camera.position); for (const t of TREES) t.mesh.visible = Math.hypot(t.x - camera.position.x, t.z - camera.position.z) < LOD.far + 40; }")
rep("    if (OPEN) {\n      $('tBest')","    if (CTF) { ctfHud(now); return; }\n    if (OPEN) {\n      $('tBest')")
# menu
rep("const LAPKEY = OPEN ?","const LAPKEY = CTF ? 'flags' : OPEN ?")
rep("  for (const e of document.querySelectorAll('.rule')) e.innerHTML = '","  for (const e of document.querySelectorAll('.rule')) e.innerHTML = CTF ? '<b>Fly through the flag of the other team, then carry it to your own base.</b> The flag falls down when its carrier is hit by a seed or crashes. Touch a carrier with your bike, or fly over your fallen flag, and it goes back home.' : '")
rep("$('hud').classList.add('open');\n","$('hud').classList.add('open');\n  if (CTF) { for (const id of ['lapSeg', 'lLaps']) $(id).previousElementSibling.textContent = 'Flags to win'; for (const b of document.querySelectorAll('.more')) b.classList.remove('hide'); $('bRoom').textContent = 'Play with others (create or join a room)'; $('roomEntry').querySelector('h1').textContent = 'Play with others'; $('lStart').textContent = 'Start the game'; }\n")
rep("$('mBest').innerHTML = OPEN ?","$('mBest').innerHTML = CTF ? (w => w.n ? 'Rounds won: <b>' + w.w + ' of ' + w.n + '</b>' : '')(store.get('ctf', { n: 0, w: 0 })) : OPEN ?")
rep("const times = store.get('times' + TKEY, []);\n  const tb","const times = CTF ? [] : store.get('times' + TKEY, []);\n  const tb")
rep("  if (OPEN) $('mDesc').textContent = ","  if (CTF) $('mDesc').textContent = 'Capture the flag between giant sequoias. Two teams, two flags, a wide mossy forest where glowing seeds spin down from the trees.';\n  if (GIANT) $('mDesc').textContent = ")
rep('<button data-t="forest">Forest</button>','<button data-t="forest">Sequoia forest</button>')
rep('<button data-t="open">Open world</button>','<button data-t="open">Open mushroom world</button>')
rep('<button data-b="3">3</button></div>','<button data-b="3">3</button><button data-b="4" class="hide more">4</button><button data-b="5" class="hide more">5</button></div>',2)
rep('<div class="row" id="lLapsRow">','''<div class="row hide" id="lSideRow"><span class="small">Teams</span>
      <div class="seg" id="lSide"><button data-v="mix">Mixed</button><button data-v="one">Friends against computer</button></div>
    </div>
    <div class="row" id="lLapsRow">''')
s=s.replace("store.get('bots', 0)","myBots()").replace("store.set('bots', ","store.set(BOTKEY, ")
rep("const myLaps = ","const BOTKEY = CTF ? 'bots-flag' : 'bots', myBots = () => store.get(BOTKEY, CTF ? 3 : 0);\nconst myLaps = ")
rep("  beginRace({ raceId: Date.now(), laps: myLaps(), racers }, 'me');","  if (CTF) shareTeams(racers, 'mix');\n  beginRace({ raceId: Date.now(), laps: myLaps(), racers }, 'me');")
rep("  const g = new THREE.IcosahedronGeometry(1, 1); const p = g.attributes.position; R = mulberry(77);\n  for (let i = 0; i < p.count; i++) { const s = .75 + R() * .45;","  const g = CTF ? new THREE.SphereGeometry(1, 16, 11) : new THREE.IcosahedronGeometry(1, 1); const p = g.attributes.position; R = mulberry(77);\n  for (let i = 0; i < p.count; i++) { const s = CTF ? .7 + .6 * vnoise(p.getX(i) * 1.4 + p.getY(i) + 5, p.getZ(i) * 1.4 - p.getY(i) * .8 + 9) : .75 + R() * .45;")
rep("if (SHROOM) { $('bCone').style","if (SHROOM || CTF) { $('bCone').style")
rep("function collAdd(x, z, r) { const k","function collAdd(x, z, r) { if (r > 6) { for (let a = Math.floor((x - r) / 8) - 1; a <= Math.floor((x + r) / 8) + 1; a++) for (let b = Math.floor((z - r) / 8) - 1; b <= Math.floor((z + r) / 8) + 1; b++) { const k = a + ',' + b; let L = COLL.get(k); if (!L) COLL.set(k, L = []); L.push([x, z, r]); } return; } const k")
rep("function collide(x, z, rad) {","function collide(x, z, rad) { // free space around a place: trees and stones, and in the forest the high roots\n  let g = solid(x, z, rad); if (CTF) rootsAt(x, z, (d, r, h) => { if (h > ROOT_PASS) g = Math.min(g, d - r * .94 - rad); }); return g;\n}\nfunction solid(x, z, rad) {")
rep("const gap = collide(S.x, S.z, 0.75);","const gap = solid(S.x, S.z, 0.75);")
rep("else if (collide(b.x, b.z, .75) < 0) { b.crash = true; b.slowT = b.boostT = 0; b.fx = 1; b.crashT = 1.3; b.crashes++; }\n    return;","else if (solid(b.x, b.z, .75) < 0) { b.crash = true; b.slowT = b.boostT = 0; b.fx = 1; b.crashT = 1.3; b.crashes++; }\n    return;")
rep("  if (OPEN) { openStep(dt); if (S.state === 'fly') hitTrees(dt); return; }","  if (CTF) { const k = rootSlide(S, dt); if (k > .45 && !S.scrape) { S.scrape = .5; sfx.thud(); S.shake = Math.max(S.shake || 0, k * .5); } S.scrape = Math.max(0, (S.scrape || 0) - dt); }\n  if (OPEN) { openStep(dt); if (S.state === 'fly') hitTrees(dt); return; }")
rep("    edgeStep(b, dt);\n","    if (CTF) rootSlide(b, dt); edgeStep(b, dt);\n")
rep("  camera.position.copy(camPos);\n","  camera.position.copy(camPos); if (CTF) camClear(dt);\n")
rep("const tmpV = new THREE.Vector3(), tmpL",'''let camK = 1;
function camClear(dt) { // a root or a trunk between the camera and the bike: the camera comes closer
  const c = camera.position, y0 = S.y + 1.1; let k = 1; for (let i = 1; i <= 12; i++) { const t = i / 12, x = lerp(S.x, c.x, t), z = lerp(S.z, c.z, t), y = lerp(y0, c.y, t); if (Math.abs(S.x) < 50 && Math.abs(S.z) < 50 && MUM_LEGS.some(l => (l[0] - x) ** 2 + (l[1] - y) ** 2 + (l[2] - z) ** 2 < l[3] * l[3])) { k = Math.max(.2, t - .16); break; }
    if (solid(x, z, .5) < 0 || groundH(x, z) + rootTop(x, z) - valleyH(x, z) * .8 + .5 > y && rootTop(x, z) > 0) { k = Math.max(.48, t - .1); break; } }
  camK = k < camK ? lerp(camK, k, 1 - Math.exp(-dt * 25)) : lerp(camK, k, 1 - Math.exp(-dt * 3)); if (camK > .995) return; c.x = lerp(S.x, c.x, camK); c.z = lerp(S.z, c.z, camK); c.y = Math.max(lerp(y0, c.y, camK) + (1 - camK) * .9, groundH(c.x, c.z) + .9);
}
const tmpV = new THREE.Vector3(), tmpL''')
rep("    S.t += dt; const i = Math.floor((S.t * 9)","    if (CTF) menuFlight(dt); else {\n    S.t += dt; const i = Math.floor((S.t * 9)")
rep("placeAt(i, 9); S.v = 9;\n","placeAt(i, 9); S.v = 9; }\n")
rep("let last = performance.now();\nconst MAX_STEP",'''function menuFlight(dt) { // behind the menu: a slow tour through the valleys
  const M = menuFlight, W = [[-180, 40], [-20, 90], [150, 40], [190, -120], [20, -150], [-170, -140]]; if (!M.on) { M.on = true; M.k = 0; Object.assign(S, { x: -225, z: 10, yaw: 1.5 }); snapCamera(); }
  const g = W[M.k % 6]; if (Math.hypot(S.x - g[0], S.z - g[1]) < 24 || (M.t = (M.t || 0) + dt) > 30) { M.k++; M.t = 0; } if ((M.w = (M.w || 0) - dt) <= 0) { M.w = .4; M.p = NAV.to(S.x, S.z, g[0], g[1], 36); }
  S.t += dt; S.v = 12; const a = wrapA(Math.atan2(M.p[0] - S.x, M.p[1] - S.z) - S.yaw); S.yaw += clamp(a, -.6 * dt, .6 * dt); S.x += Math.sin(S.yaw) * S.v * dt; S.z += Math.cos(S.yaw) * S.v * dt; rootSlide(S, dt);
}
let last = performance.now();
const MAX_STEP''')
rep("function toMenu() {","function toMenu() { menuFlight.on = false;")
# racers
rep("  b.wob += dt;\n","  if (CTF) { [ang, danger] = freeWay(b, ang, dt); steer = clamp(-ang * 2.6, -1, 1); avoid = 0; }\n  b.wob += dt;\n")
rep("function racersStep(dt, now) {",'''// Thick trunks: feel out several directions, ten times a second, and take the free one closest to where the bike wants to go.
const WAYS = [0, .16, -.16, .34, -.34, .56, -.56, .85, -.85, 1.2, -1.2];
function wayTo(b, [x, z], dt) { if ((b.navT = (b.navT || 0) - dt) <= 0 || Math.hypot(x - b.gx, z - b.gz) > 30) { b.navT = .28 + Math.random() * .1; b.gx = x; b.gz = z; b.wp = NAV.to(b.x, b.z, x, z, 48); } return b.wp; }
function freeWay(b, ang, dt) {
  if ((b.feelT = (b.feelT || 0) - dt) <= 0) {
    b.feelT = .1; let bs = -1e9; const far = clamp(b.v * 1.45, 34, 66);
    const feel = o => { let c = 0; const y = b.yaw + o, sx = Math.sin(y), sz = Math.cos(y); for (let d = 3; d <= far; d += 3.5) { if (collide(b.x + sx * d, b.z + sz * d, 1.7) < 0) break; c = d; } const s = c * 1.6 - Math.abs(wrapA(o - ang)) * 20 - Math.abs(o - (b.way || 0)) * 3; if (s > bs) { bs = s; b.way = o; b.free = c / far; } };
    if (Math.abs(ang) < 1.3) feel(ang); for (const o of WAYS) feel(o);
  }
  return [b.way, clamp((.95 - b.free) * 1.9, 0, 1)];
}
function racersStep(dt, now) {''')
rep("const BOT_NAMES = ['Comet', 'Nova', 'Bolt'], BOT_SKILL = [.62, .78, .9];","const BOT_NAMES = ['Comet', 'Nova', 'Bolt', 'Flash', 'Echo'], BOT_SKILL = [.62, .78, .9, .7, .84];")
rep("  RACE.on = true; RACE.id = go.raceId; RACE.started = false;","  RACE.on = true; RACE.id = go.raceId; RACE.started = false; const count = [0, 0]; if (CTF && go.racers.some(x => x.team !== 0 && x.team !== 1)) shareTeams(go.racers, 'mix');")
rep("    if (me) { RACE.mySlot = k; RACE.list.push(r); return; }","    if (CTF) { r.team = x.team; r.nth = count[r.team]++; r.color = [TEAMS[r.team].col, ['#f4f4f0', '#23272b', '#e8c46a', '#7f8c98', '#5fe6c8', '#d8492c'][r.nth % 6]]; }\n    if (me) { RACE.mySlot = k; RACE.list.push(r); return; }")
rep("    r.dx = r.x; r.dz = r.z; r.dy = r.y; r.dyaw = r.yaw; r.dbank = 0;","    if (CTF) Object.assign(r, spawnPose(r));\n    r.dx = r.x; r.dz = r.z; r.dy = r.y; r.dyaw = r.yaw; r.dbank = 0;")
rep("  setupItems(go.raceId);\n  const mine = RACE.list.find(r => r.me); if (mine) { const c = COLORS[mine.slot % COLORS.length]; setMyColors(c[0], c[1]); }","  if (CTF) ctfReset(); setupItems(go.raceId);\n  const mine = RACE.list.find(r => r.me); if (mine) setMyColors(mine.color[0], mine.color[1]);")
rep("if (OPEN) [tx, tz] = botGoal(b, dt);","if (OPEN) [tx, tz] = CTF ? wayTo(b, ctfGoal(b, dt), dt) : botGoal(b, dt);")
rep("    if (roundGiant(b) &&","    if (GIANT && roundGiant(b) &&")
rep("  itemsStep(dt);\n  if (!RACE.started &&","  itemsStep(dt); if (CTF) ctfStep(dt);\n  if (!RACE.started &&")
rep("  itemsDraw(dt, now); // after the bikes","  if (CTF) ctfDraw(now);\n  itemsDraw(dt, now); // after the bikes")
rep("  if (RACE.list.length < 2) return;\n","  if (RACE.list.length < 2) return; if (CTF) { ctfResults(tb); return; }\n")
rep("  if (RACE.list.length > 1) $('dTitle').textContent = placeText","  if (CTF) $('dTitle').textContent = CT.title; else if (RACE.list.length > 1) $('dTitle').textContent = placeText")
rep("'The host starts the next race.'","CTF ? 'The host starts the next game.' : 'The host starts the next race.'")
rep("'Race menu'; $('pInfo').textContent = 'The race goes on while this is open.'","CTF ? 'Menu' : 'Race menu'; $('pInfo').textContent = 'The ' + (CTF ? 'game' : 'race') + ' goes on while this is open.'")
# things to collect
rep("DESERT ? ['tumbleweed', 'crystal'] : ['pine cone', 'nut']","DESERT ? ['tumbleweed', 'crystal'] : ['purple seed', 'green seed', 'blue seed']")
rep("const ITEM_COLORS = SHROOM ? ['#ffb02e', '#4a9dff'] :","const ITEM_COLORS = CTF ? ['#b765ff', '#3dff9a', '#3a94ff'] : SHROOM ? ['#ffb02e', '#4a9dff'] :")
rep("// Forest: pine cones and nuts. Alien desert","// Forest: purple and green seeds. Alien desert")
a=s.index("  if (!DESERT) {\n    const cone = [["); b=s.index("  const weed = [];",a)
s=s[:a]+"  if (CTF) { const g = seedGeo(0, 1); return [g, g, g]; }\n"+s[b:]
rep("const itemMat = k => SHROOM ?","const itemMat = k => CTF ? seedMat(ITEM_COLORS[k]) : SHROOM ?")
rep("  '<svg viewBox=\"0 0 40 40\"><path d=\"M20 3c8 6 12","  @@")
a=s.index("] : [\n  @@"); b=s.index("];\n",a)+3
s=s[:a]+"] : ITEM_COLORS.map(c => `<svg viewBox=\"0 0 40 40\">${[0, 120, 240].map(a => `<g transform=\"rotate(${a} 20 20)\"><path d=\"M20 20C15 13 15 5 21 1.5 28 5 27 14 20 20z\" fill=\"${c}\"/><path d=\"M20 20C20 13 20 7 21.5 3\" stroke=\"#fff\" stroke-width=\"1.3\" opacity=\".7\" fill=\"none\"/></g>`).join('')}<circle cx=\"20\" cy=\"20\" r=\"3.6\" fill=\"#fff\"/></svg>`);\n"+s[b:]
rep("const ITEM_MAT = [itemMat(0), itemMat(1)];","const ITEM_MAT = CTF ? [0, 1, 2].map(itemMat) : [itemMat(0), itemMat(1)];")
rep("  it.kind = rg() < .5 ? 0 : 1;\n  if (OPEN) for (let a = 0; a < 12; a++)","  it.kind = rg() < .5 ? 0 : 1; if (CTF && rg() < .2) it.kind = 2;\n  if (OPEN) for (let a = 0; a < (CTF ? 40 : 12); a++)")
rep("|| have[0] + have[1] >= ITEM_MAX) continue;\n","|| (it.kind === 2 ? p.shield : have[0] + have[1] >= ITEM_MAX)) continue;\n")
rep("if (!r.me && have[it.kind] >= 5) continue;","if (!r.me && it.kind < 2 && have[it.kind] >= 5) continue;")
rep("      have[it.kind]++; const n = it.n;","      if (it.kind === 2) p.shield = 1; else have[it.kind]++; const n = it.n;")
rep("      if (r.me) { sfx.pick(it.kind); showItems(true); }","      if (r.me) { if (it.kind === 2) { sfx.shield(true); showMsg('Shield!', 'It stops one hit', 1); } else sfx.pick(it.kind); showItems(true); }")
rep("      hitRacer(r, h.kind, h.by, true); gone = true;","      if (!(CTF && shieldStops(r, h.by))) hitRacer(r, h.kind, h.by, true); gone = true;")
rep("ITEMS.have = [0, 0]; ITEMS.cool = 0; S.slowT","ITEMS.have = [0, 0]; ITEMS.cool = 0; S.shield = 0; if (S.bubble) S.bubble.visible = false; S.slowT")
rep("if (r.halo) scene.remove(r.halo); }","if (r.halo) scene.remove(r.halo); if (r.bubble) scene.remove(r.bubble); }")
rep("function itemsDraw(dt, now) {",rd('shield.js')+"function itemsDraw(dt, now) {\n  if (CTF) shieldsDraw();")
rep("(n >= ITEM_MAX ? ', full' : '');","(n >= ITEM_MAX ? ', full' : '') + (S.shield ? ' + shield' : '');")
rep("  boost() { [392","  shield(on) { (on ? [440, 660, 990] : [990, 700, 520]).forEach((f, i) => tone(f, .35, 'sine', .15, i * .06)); if (!on) noiseBurst(.25, 2600, 700, .7, .25); },\n  boost() { [392")
rep("S.fin, S.hits] }, 0);","S.fin, S.hits, S.shield ? 1 : 0] }, 0);")
rep("r.crash ? 1 : 0, r.fin, r.hits || 0]; });","r.crash ? 1 : 0, r.fin, r.hits || 0, r.shield ? 1 : 0]; });")
rep("r.hits = d[10] | 0; if (d[9]","r.hits = d[10] | 0; if (CTF) r.shield = d[11] ? 1 : 0; if (d[9]")
rep("    $(id).append(li, l2);","    $(id).append(li, l2);\n    if (CTF) { const a = document.createElement('li'), c = document.createElement('li'); a.innerHTML = 'A <b>blue seed</b> puts a shield around your bike. It stops one hit.'; c.innerHTML = 'Fly in the <b>valleys between the roots</b>. High roots lead your bike along them. You can hop over their low ends. Only trunks and stones make you crash.'; $(id).append(a, c); }")
rep("if (o === r || o.gone ||","if (o === r || o.gone || (CTF && o.team === r.team) ||")
rep("      if (r.id === h.by || r.gone) continue;\n","      if (r.id === h.by || r.gone || (CTF && racerById(h.by)?.team === r.team)) continue;\n")
rep("    let gone = h.life <= 0;","    let gone = h.life <= 0; if (CTF && collide(h.x, h.z, 0) < 0) { burst(h.kind, h.x, h.y, h.z); gone = true; } // a trunk is in the way")
rep("  if (tell && NET.role) netSend({ t: 'hit',","  if (CTF && !own) ctfHit(r);\n  if (tell && NET.role) netSend({ t: 'hit',")
rep("OPEN ? '+1 point' : kind ?","GIANT ? '+1 point' : kind ?")
rep("`Collect <b>${s(slow)}</b> and <b>${s(fast)}</b> on the road,","`Collect <b>${s(slow)}</b> and <b>${s(fast)}</b> ${CTF ? 'between the trees' : OPEN ? 'in the valley' : 'on the road'},")
rep("aimRing.visible = !!tg;","aimRing.visible = !!tg;")
# computer players in the forest throw less often, or no flag would ever get home
rep("r.useT = rnd2(2.5, 6) - r.skill * 1.5; }","r.useT = CTF ? rnd2(9, 17) - r.skill * 4 : rnd2(2.5, 6) - r.skill * 1.5; }")
rep("  if (OPEN && RACE.on && ['fly', 'crash', 'count', 'paused'].includes(S.state)) { finish(); return; }","  if (CTF && NET.role) return; // the host tells how it ended, see ctfHeard\n  if (OPEN && RACE.on && ['fly', 'crash', 'count', 'paused'].includes(S.state)) { finish(); return; }")
rep("const gfx = store.get('gfx', 'auto');","if (store.get('gfxV') !== 3) { store.del('gfxLevel'); store.set('gfxV', 3); } // the levels are new: measure again\nconst gfx = store.get('gfx', 'auto');")
i=s.index("const LEVELS = ["); j=s.index("];",i)+2
s=s[:i]+"""const LEVELS = [ // the resolution goes down last and least: a sharp picture matters more than far-away leaves
  { scale: 1,   px: 3.2e6, shadow: 1, near: 1,   far: 1,   small: 1,   fog: 1 },
  { scale: .9,  px: 2.4e6, shadow: 2, near: .7,  far: .9,  small: .75, fog: 1.08 },
  { scale: .8,  px: 1.8e6, shadow: 0, near: .55, far: .8,  small: .6,  fog: 1.3 },
  { scale: .7,  px: 1.4e6, shadow: 0, near: .3,  far: .65, small: .4,  fog: 1.6 },
  { scale: .6,  px: 9e5,   shadow: 0, near: .12, far: .5,  small: .2,  fog: 2.1 }
];
if (CTF) [[1, 1, 1, 1], [.8, .95, .8, 1.05], [.65, .9, .65, 1.15], [.5, .82, .45, 1.3], [.35, .72, .25, 1.5]].forEach(([near, far, small, fog], i) => Object.assign(LEVELS[i], { near, far, small, fog })); // few, big trees"""+s[j:]
rep("antialias: level < 2,","antialias: !NO_GPU,")
rep("  const pr = Math.min(Math.min(window.devicePixelRatio || 1, isTouch ? 1.5 : 2) * L.scale, Math.sqrt(L.px / Math.max(1, w * h)));","  const dpr = window.devicePixelRatio || 1, pr = Math.min(Math.max(Math.min(1, dpr), Math.min(dpr, isTouch ? 2.5 : 2) * L.scale), Math.sqrt((NO_GPU && level === 4 ? 2.6e5 : L.px) / Math.max(1, w * h)));")
rep("samples: level === 0 ? 4 : 2","samples: 4")
rep("  if (fps < 48 && !(","  if (fps < (level > 2 ? 36 : level > 1 ? 42 : 48) && !(")
rep("t.anisotropy = Math.min(4, renderer","t.anisotropy = Math.min(8, renderer")
rep("const foliageMat = (map, emiss) => new THREE.MeshLambertMaterial({ map, alphaTest: 0.5, side: THREE.DoubleSide, vertexColors: true, emissive: new THREE.Color(emiss), emissiveIntensity: 1 });","""// Leaves are pictures with holes. Their edges are smoothed by the graphics card (alpha to coverage), they keep their thickness far away and get no dark rim.
const foliageMat = (map, emiss) => { const m = new THREE.MeshLambertMaterial({ map, alphaTest: 0.5, side: THREE.DoubleSide, vertexColors: true, emissive: new THREE.Color(emiss), emissiveIntensity: 1, alphaToCoverage: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor }); softEdges(m); return m; };
function softEdges(m) {
  m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <alphatest_fragment>', `{ vec2 px = fwidth(vMapUv)*vec2(textureSize(map, 0)); float mip = max(0., log2(max(px.x, px.y))), a = diffuseColor.a; diffuseColor.rgb /= clamp(a, .55, 1.); a *= 1. + min(mip, 5.)*.22; diffuseColor.a = clamp((a - alphaTest)/max(fwidth(a), .002) + .5, 0., 1.); if (diffuseColor.a < .15) discard; }`); };
  m.customProgramCacheKey = () => 'softEdges';
}""")
i=s.index("function makeBike("); j=s.index("  // glow under the bike\n",i)
s=s[:i]+rd('bike.js')+s[j:]
rep("f.position.set(sd * .42, -.05, -2.0);","f.position.set(sd * .5, -.04, -2.02);")
rep("const texFern = canvasTex(256, 256, (g, w, h) => {\n","const texFern = canvasTex(512, 512, (g, w, h) => {\n  g.scale(2, 2); w = h = 256;\n")
rep("g.drawImage(texFern.image, 0, 0);","g.drawImage(texFern.image, 0, 0, w, h);")
rep("sun.castShadow = true;\n","sun.castShadow = true;\nTHREE.ShaderChunk.shadowmap_pars_fragment = THREE.ShaderChunk.shadowmap_pars_fragment.replace('return shadow;', 'vec2 rimQ = abs(shadowCoord.xy - .5)*2.; return mix(' + (CTF ? 'smoothstep(.36, .64, shadow)' : 'shadow') + ', 1., smoothstep(.7, .98, max(rimQ.x, rimQ.y)));'); // shadows fade out softly where the shadow map ends\n")
rep("SC.left = -60; SC.right = 60; SC.top = 60; SC.bottom = -60; SC.near = 1; SC.far = 260;","{ const w = CTF ? 95 : 60; SC.left = SC.bottom = -w; SC.right = SC.top = w; } SC.near = 1; SC.far = CTF ? 340 : 260;")
rep("if (OPEN) { [x, z] = inWorld(); if (vnoise(x / 26 + 3, z / 26) < .42 ||","if (OPEN) { [x, z] = inWorld(); if (vnoise(x / 26 + 3, z / 26) < (CTF ? .62 : .42) || (CTF && R() < .55) ||")
rep("+ 2 * vnoise(x / 26, z / 26) + .8 * vnoise(x / 8.5, z / 8.5)","+ 2 * vnoise(x / 40, z / 40)")
rep("segs = OPEN ? (DETAILED ? 32 : 22)","segs = CTF ? (DETAILED ? 42 : 30) : OPEN ? (DETAILED ? 32 : 22)")
i=s.index("function camTarget("); j=s.index("function snapCamera",i)
s=s[:i]+"""function camTarget(out, look) {
  const fx = Math.sin(S.yaw), fz = Math.cos(S.yaw), far = CTF ? smooth(clamp((logDist(S.x, S.z, 16) - 5) / 9, 0, 1)) : 0; // in the forest far behind and high up, so the trees look as big as they are; low inside a hollow trunk
  const back = lerp(7.2, 14.5, far), up = lerp(2.6, 7.6, far); out.set(S.x - fx * back, S.y + up, S.z - fz * back);
  const gh = groundH(out.x, out.z) + 1.2; if (out.y < gh) out.y = gh;
  look.set(S.x + fx * lerp(8, 16, far), S.y + lerp(1, 4.2, far), S.z + fz * lerp(8, 16, far));
}
"""+s[j:]
assert s.count("camera.lookAt(camLook);")==2
s=s.replace("camera.lookAt(camLook);","aimCam();").replace("function snapCamera() {","function aimCam() { camera.lookAt(camLook.x, camLook.y - (CTF ? (1 - camK) * 9 : 0), camLook.z); } // close to the bike it looks further down\nfunction snapCamera() {",1)
rep("const FOG = new THREE.Color(SHROOM ? '#0f5c80' : DESERT ? '#7d8fa8' : '#5f8468');","const FOG = new THREE.Color(SHROOM ? '#0f5c80' : DESERT ? '#7d8fa8' : '#93cdb9');")
rep("DESERT ? '#050a1d' : '#d8e8a0'","DESERT ? '#050a1d' : '#f0f7c4'")
rep("new THREE.HemisphereLight('#b9dcc4', '#3a4a1c', 1.35);\n","new THREE.HemisphereLight('#c4e6f0', '#6a9a86', 1.75);\n")
rep("DESERT ? '#ffd39c' : '#ffdca0', SHROOM ? 1.15 : DESERT ? 3.0 : 3.1);","DESERT ? '#ffd39c' : '#fff0c4', SHROOM ? 1.15 : DESERT ? 3.0 : 2.5);")
rep("renderer.toneMapping = THREE.ACESFilmicToneMapping;","renderer.toneMapping = CTF ? THREE.LinearToneMapping : THREE.ACESFilmicToneMapping; // plain, bright colours in the forest")
rep("// ---------------------------------------------------------------- canvas textures\n",rd('toon.js')+"// ---------------------------------------------------------------- canvas textures\n")
rep("c *= 1. - dot(q, q)*.55;","c *= 1. - dot(q, q)*' + (CTF ? '.2' : '.55') + ';")
rep("  g.scale(2, 2); w = h = 256;\n  g.lineCap = 'round';\n","""  g.scale(2, 2); w = h = 256;
  g.lineCap = 'round';
  if (CTF) { // drawn with few, broad leaves in two greens
    for (let f = 0; f < 6; f++) { const side = (f - 2.5) / 2.5; let x = w / 2, y = h - 2, a = -Math.PI / 2 + side * .95; const L = 205 * (.78 + R() * .22), n = 11;
      for (let i = 0; i < n; i++) { const t = i / n, nx = x + Math.cos(a) * L / n, ny = y + Math.sin(a) * L / n, l = 27 * Math.sin(Math.PI * Math.min(1, t * .95 + .14)); g.strokeStyle = '#2f7048'; g.lineWidth = 4 * (1 - t) + 1; g.beginPath(); g.moveTo(x, y); g.lineTo(nx, ny); g.stroke();
        for (const s of [-1, 1]) { const b = a + s * .95; g.fillStyle = s > 0 ? '#5da24a' : '#92c653'; g.beginPath(); g.ellipse(nx + Math.cos(b) * l * .5, ny + Math.sin(b) * l * .5, l * .56, l * .2 + 1, b, 0, 7); g.fill(); } x = nx; y = ny; a += side * .1; } }
    return;
  }
""")
exec(rd('anime2.py'))
exec(rd('cam.py'))
exec(rd('inklv.py'))
# rooms
rep("bots: NET.bots, laps: NET.laps, phase","bots: NET.bots, laps: NET.laps, side: NET.side, phase")
rep("NET.laps = myLaps();\n","NET.laps = myLaps(); NET.side = store.get('side', 'mix');\n")
rep("  if (t === 's' && msg.raceId === RACE.id) applyState","  if (t === 'f' && CTF && NET.role === 'guest' && msg.raceId === RACE.id && RACE.on) ctfHeard(msg);\n  if (t === 's' && msg.raceId === RACE.id) applyState")
rep("  NET.raceId = Date.now(); NET.phase = 'race';\n","  NET.raceId = Date.now(); NET.phase = 'race'; if (CTF) shareTeams(racers, NET.side);\n")
rep("  players.forEach((p, k) => {\n    const li","  const shared = CTF ? shareTeams([...players.map(() => ({})), ...Array.from({ length: bots }, () => ({ bot: true }))], host ? NET.side : info?.side) : null, dotCol = k => CTF ? TEAMS[shared[k].team].col : COLORS[k % COLORS.length][0]; // CTF: the colour of the team\n  players.forEach((p, k) => {\n    const li")
rep("dot.style.background = COLORS[k % COLORS.length][0];","dot.style.background = dotCol(k);")
rep("dot.style.background = COLORS[(players.length + i) % COLORS.length][0];","dot.style.background = dotCol(players.length + i);")
rep("  for (const b of $('lLaps').children) b.classList","  $('lSideRow').classList.toggle('hide', !host || !CTF); for (const b of $('lSide').children) b.classList.toggle('on', b.dataset.v === NET.side);\n  for (const b of $('lLaps').children) b.classList")
rep("$('lLeave').onclick = leaveRoom;","$('lSide').addEventListener('click', e => { const v = e.target.dataset && e.target.dataset.v; if (!v || NET.role !== 'host') return; NET.side = v; store.set('side', v); publishRoom(); renderLobby(); });\n$('lLeave').onclick = leaveRoom;")
rep("'A race is on right now. You will be in the next one.' : 'Waiting for the host to start the race…'","(CTF ? 'A game is on right now. You will be in the next one.' : 'A race is on right now. You will be in the next one.') : 'Waiting for the host to start the ' + (CTF ? 'game…' : 'race…')")
rep("'the host starts the race'","'the host starts the ' + (CTF ? 'game' : 'race')")
rep("window.__FLIGHT = {","window.__FLIGHT = { NAV, TREES, ROOTS, rootTop, solid, rootSlide, CT, FLAGS, TEAMS, SEEDS, LOGS, flagOf, shareTeams, ctfStep, camera, scene, renderer, step, botStep, start,")
rep("visuals, render:","visuals, render:")
open(R+'/flight.html','w').write(s)
