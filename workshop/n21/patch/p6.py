# the shield wall: a new thing to collect; the blue button on the left puts it across the road behind the vehicle
import sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:170]); sys.exit(1)
    s=s.replace(a,b)
# ---- the button
rep(" #bNut { left:max(14px,env(safe-area-inset-left)); border-color:#5fe6ff; }\n"," #bNut { left:max(14px,env(safe-area-inset-left)); }\n")
rep(".it.gun.hot { background:rgba(255,255,255,.28); transform:scale(.95); }\n",""".it.gun.hot { background:rgba(255,255,255,.28); transform:scale(.95); }
  .it.wall { border:3px solid #8cc4ff; background:rgba(20,98,240,.82); box-shadow:0 0 18px rgba(47,125,255,.75); -webkit-user-select:none; user-select:none; } .it.wall svg { width:44px; height:44px; pointer-events:none; } .it.wall b { min-width:30px; height:30px; line-height:30px; border-radius:15px; font-size:1.1rem; color:#0d47c4; pointer-events:none; } .it.wall.none { opacity:.5; box-shadow:none; } .it.wall.got { animation:got .55s; } @keyframes got { 35% { transform:scale(1.28); } }
""")
rep('<button class="it" id="bNut"><span></span><b>0</b></button>','<button class="it" id="bNut"><span></span><b id="nWall">0</b></button>')
rep("""{ // both buttons fire the lasers, for either thumb
  for (const id of ['bCone', 'bNut']) { const b = $(id); b.classList.add('gun');""","""{ // the red button on the right fires the lasers, the blue one on the left puts up a shield wall
  const w = $('bNut'); w.classList.add('wall', 'none'); w.setAttribute('aria-label', 'Shield wall'); w.firstElementChild.innerHTML = '<svg viewBox="0 0 40 40" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round"><path d="M6 11h28v18H6z" fill="#fff" fill-opacity=".3" stroke="none"/><path d="M6 17h28M6 23h28M15.5 11v6M24.500 17v6M15.500 23v6M27 11v6M12 17v6M26 23v6" stroke-width="1.700"/><path d="M5 7.500v25M35 7.500v25" stroke-width="4"/></svg>';
  w.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); useWall(); });
  for (const id of ['bCone']) { const b = $(id); b.classList.add('gun');""")
rep("GUN.hold[on ? 'add' : 'delete'](k); for (const id of ['bCone', 'bNut']) $(id).classList.toggle('hot', GUN.hold.size > 0); };","GUN.hold[on ? 'add' : 'delete'](k); $('bCone').classList.toggle('hot', GUN.hold.size > 0); };")
rep("for (const id of ['bCone', 'bNut']) $(id).addEventListener('pointerdown', e => {","$('bCone').addEventListener('pointerdown', e => {")
rep("""// PC: the mouse buttons, Space and E fire the lasers
$('c').addEventListener('pointerdown', e => { if (e.pointerType === 'touch') return; holdGun(e.pointerId, true); });
""","""// PC: the left mouse button, Space and E fire the lasers; the right mouse button and Q put up a shield wall
$('c').addEventListener('pointerdown', e => { if (e.pointerType === 'touch' || e.button === 2) return; holdGun(e.pointerId, true); });
$('c').addEventListener('mousedown', e => { if (e.button === 2) useWall(); });
""")
rep("  if (e.code === 'Space' || e.code === 'KeyE') { e.preventDefault(); holdGun('key', true); }\n","  if (e.code === 'Space' || e.code === 'KeyE') { e.preventDefault(); holdGun('key', true); } else if (e.code === 'KeyQ') useWall();\n")
rep("  put('tItems', S.hits + ' shot down');\n","  put('tItems', S.hits + ' shot down'); if (WALL.hud !== S.walls) { WALL.hud = S.walls; $('nWall').textContent = S.walls || 0; $('bNut').classList.toggle('none', !S.walls); }\n")
# ---- sounds
rep("  empty() { tone(150,","""  wall(on, k) { // it rises and hums; it breaks like glass
    if (!AU.ctx || k <= .02) return; if (on) { [110, 165, 220, 330, 495].forEach((f, i) => tone(f, .7 - i * .06, i < 2 ? 'triangle' : 'sine', .2 * k, i * .045)); noiseBurst(.45, 300, 2600, .34 * k, .7); }
    else { [2093, 1760, 2637, 1397, 1175, 3136].forEach((f, i) => tone(f, .3 + .05 * i, 'triangle', .1 * k, i * .035)); noiseBurst(.5, 6200, 1500, .6 * k, .5); }
  },
  empty() { tone(150,""")
# ---- where they can be collected
rep("h.at = [x, up ? groundH(x, z) + up : topY(x, z) + 1.6, z]; h.idx = CTF ? 0 : Math.round(s); }\n","""h.at = [x, up ? groundH(x, z) + up : topY(x, z) + 1.6, z]; h.idx = CTF ? 0 : Math.round(s); }
{ // the shield walls: one on every shortcut, and at some of the high places a wall takes the place of the shield
  const air = [...HIGH.keys()].filter(k => HIGH[k][2]);
  for (const k of CTF ? CANYON ? [0, 5, 6, 9] : DUST ? [0, 2, 4, 5] : [0, 3, 6, 7, 8] : DUST ? [air[0], air[2]] : air.filter((k, i) => i % 2)) HIGH[k].wall = true;
  for (const C of CUTS) { const [x, z] = C.P[C.n >> 1]; HIGH.push({ at: [x, topY(x, z) + 1.6, z], idx: C.a + Math.round((C.b - C.a) / 2), wall: true, cut: C }); }
}
""")
rep("[it.x, it.y, it.z] = it.high.at; it.kind = 1; it.idx = it.high.idx; it.lat = 0; it.mesh ||= scene.add(it.mesh = itemMesh(1)) && it.mesh;","[it.x, it.y, it.z] = it.high.at; it.kind = it.high.wall ? 2 : 1; it.idx = it.high.idx; it.lat = 0; it.mesh ||= scene.add(it.mesh = itemMesh(it.kind)) && it.mesh;")
rep("function itemMesh(kind, glow = 3) {","function itemMesh(kind, glow = kind === 2 ? 6 : 3) {")
rep("  g.userData.m = m; return g;\n}\nconst ownBike","  if (kind === 2) { const p = new THREE.Mesh(WALL_GEO, WALL_SMALL); p.scale.set(1.9, 1.24, 1); p.position.y = -.62; m.add(p); const b = new THREE.Sprite(WALL_MARK); b.scale.set(1.5, 17, 1); b.position.y = 7.5; g.add(b); }\n  g.userData.m = m; return g;\n}\nconst ownBike")
rep("function takeItem(it, n) { it.n = Math.max(it.n, n) + 1; it.wait = 14; it.mesh.visible = false; }","function takeItem(it, n) { it.n = Math.max(it.n, n) + 1; it.wait = it.kind === 2 ? 45 : 14; it.mesh.visible = false; }")
rep("""      if (p.sh >= FULL) break;
      if (it.wait > 0 || Math.abs(it.x - p.x) > 14""","""      if (it.wait > 0 || (it.kind === 2 ? p.walls >= WALL.hold : p.sh >= FULL) || Math.abs(it.x - p.x) > 14""")
rep("      p.sh = Math.min(FULL, p.sh + ITEM_SHIELD[it.kind]); const n = it.n; takeItem(it, n);\n","      if (it.kind === 2) { p.walls = (p.walls || 0) + 1; r.wallT = rnd2(.6, 2.5); } else p.sh = Math.min(FULL, p.sh + ITEM_SHIELD[it.kind]); const n = it.n; takeItem(it, n);\n")
rep("      if (r.me) { sfx.shield(true); }\n","      if (r.me) { if (it.kind === 2) { sfx.wall(true, .7); blip($('bNut'), 'got'); } else sfx.shield(true); }\n")
rep("  S.sh = 0; GUN.bolts.length","  for (const w of WALLS) scene.remove(w.mesh); WALLS.length = 0; WALL.gone.clear(); S.walls = 0; S.wx = null;\n  S.sh = 0; GUN.bolts.length")
# ---- messages
rep("  const r = racerById(msg.v); if (r && msg.t === 'hit' && ownBike(r))","""  if (msg.t === 'wall') { const w = msg.w; if (Array.isArray(w) && w.length === 9 && w.slice(2).every(num)) addWall(w); return; }
  if (msg.t === 'burst') { WALL.gone.add(msg.w); const w = WALLS.find(w => w.id === msg.w), r = racerById(msg.v); if (w) burstWall(w, r && posOf(r)); return; }
  const r = racerById(msg.v); if (r && msg.t === 'hit' && ownBike(r))""")
rep("if ((t === 'pick' || t === 'hit' || t === 'down') && msg.raceId","if (['pick', 'hit', 'down', 'wall', 'burst'].includes(t) && msg.raceId")
# ---- the wall
rep("// ================================================================ pulse lasers, energy and shields\n","""// ================================================================ shield walls
// A wall of blue light across the whole road. Whoever puts it up drives on, and it stays behind. The first one who runs into it blows up, with or without a shield, and the wall bursts.
// It also stops all shots. There are only a few to collect. The device of whoever runs into a wall decides, and tells the others.
const WALL = { high: 7, back: 5.5, safe: 1.5, most: 24, hold: 9, n: 0, gone: new Set() }, WALLS = [], WALL_BLUE = new THREE.Color('#3f8cff'), WALL_PALE = new THREE.Color('#c4e2ff');
const wallMat = (cells, rim) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: GT, uK: { value: cells }, uR: { value: rim }, uFar: { value: LOD.far } },
  vertexShader: 'varying vec2 vP; varying vec2 vS; varying float vD; void main(){ vS = vec2(length(modelMatrix[0].xyz), length(modelMatrix[1].xyz)); vP = position.xy * vS; vec4 p = modelViewMatrix*vec4(position, 1.); vD = -p.z; gl_Position = projectionMatrix*p; }',
  fragmentShader: `varying vec2 vP; varying vec2 vS; varying float vD; uniform float uT, uK, uR, uFar;
    float cell(vec2 p){ const vec2 r = vec2(1., 1.7320508), h = vec2(.5, .8660254); vec2 a = mod(p, r) - h, b = mod(p - h, r) - h, g = abs(dot(a, a) < dot(b, b) ? a : b); return .5 - max(dot(g, h), g.x); }
    void main(){ float e = cell(vP*uK), w = fwidth(e), line = (1. - smoothstep(.015, .045 + w*1.5, e))*clamp(1.2 - w*2.6, 0., 1.), side = min(vS.x*.5 - abs(vP.x), vS.y - vP.y), rim = 1. - smoothstep(uR*.35, uR, side);
      float band = pow(.5 + .5*sin(vP.y*1.3 - uT*3. + sin(vP.x*.35 + uT*.4)*1.2), 9.), a = min(.94, .3 + line*.4 + rim*.62 + band*.14);
      a *= mix(.3, 1., smoothstep(.5, 5., vD))*(1. - smoothstep(uFar*.55, uFar*.95, vD));
      gl_FragColor = vec4(mix(vec3(.03, .3, 1.), vec3(.66, .88, 1.), clamp(line*.5 + rim + band*.45, 0., 1.)), a); }` });
const WALL_GEO = new THREE.PlaneGeometry(1, 1).translate(0, .5, 0), WALL_BIG = wallMat(.62, .34), WALL_SMALL = wallMat(3.2, .09);
ITEM_GEO[2] = mergeParts([-1, 1].flatMap(e => [[new THREE.BoxGeometry(.2, 1.42, .2).translate(e * 1.02, 0, 0), '#e8f2ff'], [new THREE.BoxGeometry(.3, .16, .3).translate(e * 1.02, .75, 0), '#2f7dff'], [new THREE.BoxGeometry(.34, .16, .34).translate(e * 1.02, -.75, 0), '#2f7dff']]));
ITEM_MAT[2] = new THREE.MeshPhongMaterial({ vertexColors: true, flatShading: true, shininess: 60, emissive: '#123f9c' }); GLOW_MAT[2] = new THREE.SpriteMaterial({ map: itemGlowTex, color: '#2f7dff', transparent: true, opacity: .8, depthWrite: false, blending: THREE.AdditiveBlending });
const WALL_MARK = new THREE.SpriteMaterial({ map: itemGlowTex, color: '#4f9bff', transparent: true, opacity: .75, depthWrite: false, blending: THREE.AdditiveBlending }); // a pillar of light over it, to be seen from far away
// where a wall of this vehicle would stand: in the middle of the road, just behind it, and as wide as the road is there. shut: rock, wood or steel on both sides, nobody gets around it
function wallPlace(r) {
  const o = r.me ? S : r, fx = Math.sin(o.yaw), fz = Math.cos(o.yaw), px = o.x - fx * WALL.back, pz = o.z - fz * WALL.back, air = o.y - 2 - floorY(px, pz, o.y), q = deckFloor(px, pz, o.y);
  let x = px, z = pz, tx = fx, tz = fz, hw = HALF_W + .7, top = WALL.high, shut = false;
  const along = (X, Z, TX, TZ, H) => { const a = (px - X) * TX + (pz - Z) * TZ, w = (pz - Z) * TX - (px - X) * TZ, e = TX * fx + TZ * fz < 0 ? -1 : 1; if (Math.abs(w) > H + 1.5) return false; x = X + TX * a; z = Z + TZ * a; tx = TX * e; tz = TZ * e; hw = H; return true; }; // on this road?
  const ship = SHIPS.find(s => { const [u, w] = shipLocal(s, px, pz); return Math.abs(u) < s.h && Math.abs(w) < s.tw + 1; });
  if (q && !q.disc) { along(q.x, q.z, q.tx, q.tz, q.hw + .2); shut = true; if (q.ow) top = Math.min(top, q.roof - .4); }
  else if (ship) { along(ship.x, ship.z, ship.tx, ship.tz, ship.tw); top = Math.min(top, ship.top - .5); shut = !ship.open; }
  else if (CANYON) { // from rock to rock
    const room = (a, b, y) => { let d = 0; while (d < 17 && !CY.solid(x + a * d, z + b * d, y)) d += .5; return d; }, wide = (a, b) => { const g = floorY(x, z, o.y), d = Math.max(room(a, b, g + 1.2), room(a, b, g + 6)); return d < 17 ? d + .7 : HALF_W + 1; };
    if (!CTF) { const i = nearestIdx(px, pz, o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, 30); }
    else { let best = 1e9; const yaw = o.yaw; for (let k = -3; k <= 3; k++) { const a = Math.sin(yaw + k * .26), b = Math.cos(yaw + k * .26), n = wide(-b, a) + wide(b, -a) + Math.abs(k) * .4; if (n < best) { best = n; tx = a; tz = b; } } }
    const R = wide(-tz, tx), L = wide(tz, -tx); x += -tz * (R - L) / 2; z += tx * (R - L) / 2; hw = (R + L) / 2; shut = true;
  }
  else if (!CTF) { const i = nearestIdx(px, pz, o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, (WAY.cut ? CUT_W : HALF_W) + .7); }
  else for (const A of LANES) { const X = clamp(px, -264, 264), k = (laneZ(A, X + 1) - laneZ(A, X - 1)) / 2, l = Math.hypot(1, k); if (along(X, laneZ(A, X), 1 / l, k / l, LANE_W + .7)) break; }
  let lo = 1e9, hi = -1e9; for (let k = -2; k <= 2; k++) { const g = floorY(x - tz * hw * .42 * k, z + tx * hw * .42 * k, o.y); lo = Math.min(lo, g); hi = Math.max(hi, g); }
  return air > 9 ? { x, z, tx, tz, hw, y: o.y - 6.5, h: 10, shut } : { x, z, tx, tz, hw, y: lo - (q ? .1 : .5), h: Math.max(top, hi - lo + 5) + .5, shut }; // set high up in the air, it hangs there
}
function useWall() { const me = RACE.list.find(r => r.me); if (!RACE.on || !me || S.state !== 'fly') return; if (S.walls > 0) setWall(me); else sfx.empty(); }
function setWall(r) {
  const o = r.me ? S : r, p = wallPlace(r), f = n => Math.round(n * 100) / 100, d = [r.id + ':' + ++WALL.n, r.id, f(p.x), f(p.z), Math.round(Math.atan2(p.tx, p.tz) * 1e4) / 1e4, f(p.hw), f(p.y), f(p.h), +p.shut]; o.walls--;
  addWall(d); if (r.me) { navigator.vibrate?.(40); blip($('bNut'), 'got'); } if (NET.role) netSend({ t: 'wall', id: NET.id, raceId: RACE.id, w: d });
}
function addWall([id, by, x, z, yaw, hw, y, h, shut]) {
  if (WALL.gone.has(id) || WALLS.some(w => w.id === id)) return; if (WALLS.length >= WALL.most) scene.remove(WALLS.shift().mesh);
  const w = { id, by, x, z, tx: Math.sin(yaw), tz: Math.cos(yaw), hw: clamp(hw, 2, 20), y, h: clamp(h, 2, 40), shut: !!shut, t: 0, eyes: {}, mesh: new THREE.Mesh(WALL_GEO, WALL_BIG) }; w.mesh.position.set(x, y, z); w.mesh.rotation.y = yaw; w.mesh.renderOrder = 5; scene.add(w.mesh); WALLS.push(w); wallsDraw();
  sfx.wall(true, 1 - Math.hypot(x - S.x, z - S.z) / 130); return w;
}
function burstWall(w, p) {
  const k = WALLS.indexOf(w); if (k < 0) return; WALLS.splice(k, 1); scene.remove(w.mesh); const d = Math.hypot(w.x - S.x, w.z - S.z); sfx.wall(false, 1 - d / 150); if (d > 190) return;
  for (let i = 0; i < 22; i++) { const a = (i + Math.random()) / 11 - 1; sparks(w.x - w.tz * w.hw * a, w.y + .6 + Math.random() * (w.h - 1), w.z + w.tx * w.hw * a, i % 3 ? WALL_BLUE : WALL_PALE, 2, 11); }
  flash(p?.x ?? w.x, w.y + w.h * .45, p?.z ?? w.z, WALL_BLUE, 17, .45);
}
// does the way from one place to another lead through this wall? t: how far along, 0 to 1. m: how much wider and higher than the wall
function crossWall(w, x0, z0, x1, z1, y, m = 0) {
  const a = (x0 - w.x) * w.tx + (z0 - w.z) * w.tz, b = (x1 - w.x) * w.tx + (z1 - w.z) * w.tz; if (a * b > 0 || a === b || y < w.y - 1 || y > w.y + w.h + m) return -1;
  const t = a / (a - b), x = x0 + (x1 - x0) * t - w.x, z = z0 + (z1 - z0) * t - w.z; return Math.abs(z * w.tx - x * w.tz) < w.hw + m ? t : -1;
}
const wallStops = (x0, z0, x1, z1, y) => WALLS.length > 0 && WALLS.some(w => crossWall(w, x0, z0, x1, z1, y) >= 0); // no shot gets through
// Computer players see a wall in time, or they do not. Then they drive around it where there is room beside the road.
const sees = (b, w, d) => w.eyes[b.id] ??= !w.shut && w.by !== b.id && d > 16 && Math.random() < .25 + .5 * b.skill;
function wallAround(b) {
  let best = null, bd = 58; for (const w of WALLS) { const dx = w.x - b.x, dz = w.z - b.z, d = dx * Math.sin(b.yaw) + dz * Math.cos(b.yaw); if (d > -3 && d < bd && Math.abs(dx * w.tz - dz * w.tx) < 22 && sees(b, w, d)) { best = w; bd = d; } }
  if (!best) return null; const w = best; w.ways ||= [-1, 1].map(e => { const k = e * (w.hw + 2.8), x = w.x - w.tz * k, z = w.z + w.tx * k, g = floorY(x, z, w.y + 6); return collide(x, z, 1.5, g + 2) > 0 && Math.abs(g - w.y) < 5 ? [x + w.tx * 3, z + w.tz * 3] : null; });
  const e = (b.z - w.z) * w.tx - (b.x - w.x) * w.tz < 0 ? 0 : 1; return w.ways[e] || w.ways[1 - e];
}
function wallsStep(dt) {
  for (const w of WALLS) w.t += dt;
  for (const r of RACE.list) {
    if (r.gone || !ownBike(r)) continue; const o = r.me ? S : r, fx = Math.sin(o.yaw), fz = Math.cos(o.yaw), x = o.x + fx * 1.4, z = o.z + fz * 1.4, X = o.wx ?? x, Z = o.wz ?? z; o.wx = x; o.wz = z;
    if (WALLS.length && canHit(r) && Math.abs(X - x) + Math.abs(Z - z) < 14) {
      const w = WALLS.find(w => !(w.by === r.id && w.t < WALL.safe) && crossWall(w, X, Z, x, z, o.y, .8) >= 0);
      if (w) { const by = w.by === r.id ? null : w.by, to = { id: NET.id, raceId: RACE.id, v: r.id }; WALL.gone.add(w.id); burstWall(w, o); down(r, by); if (NET.role) { netSend({ t: 'burst', ...to, w: w.id }); netSend({ t: 'down', ...to, by }); } continue; }
    }
    if (r.me || !(r.walls > 0) || r.crash || r.fin != null || !RACE.started || (r.wallT -= dt) > 0) continue; r.wallT = .35; // a computer player with a wall: is somebody close behind?
    let foe = null, fd = 48; for (const q of RACE.list) { if (q === r || q.gone) continue; const p = posOf(q), dx = p.x - r.x, dz = p.z - r.z, d = -(dx * fx + dz * fz); if (d > 0 && d < fd && Math.abs(dx * fz - dz * fx) < 10) { fd = d; foe = q; } }
    if (foe && fd > 15 && canHit(foe) && !(CTF && foe.team === r.team) && Math.random() < .2 + .25 * r.skill) { setWall(r); r.wallT = rnd2(4, 9); }
  }
}
function wallsDraw() { for (const w of WALLS) { const d = Math.hypot(w.x - camera.position.x, w.z - camera.position.z); if (w.mesh.visible = d < LOD.far) { const k = Math.min(1, w.t / .24); w.mesh.scale.set(w.hw * 2, w.h * Math.max(.03, k * (2 - k)), 1); } } }
// ================================================================ pulse lasers, energy and shields
""")
rep("  itemsStep(dt); lasersStep(dt); if (CTF) ctfStep(dt);\n","  itemsStep(dt); wallsStep(dt); lasersStep(dt); if (CTF) ctfStep(dt);\n")
rep("  shieldsDraw(); lasersDraw();\n  const far2","  shieldsDraw(); lasersDraw(); wallsDraw();\n  const far2")
rep("(LOD.far, 170) ** 2;\n  for (const it of ITEMS.list) {\n    const v = it.mesh.visible = it.wait <= 0 && (it.x - camera.position.x) ** 2 + (it.z - camera.position.z) ** 2 < far2; if (!v) continue;","(LOD.far, 170) ** 2, more = Math.min(LOD.far, 260) ** 2;\n  for (const it of ITEMS.list) {\n    const v = it.mesh.visible = it.wait <= 0 && (it.x - camera.position.x) ** 2 + (it.z - camera.position.z) ** 2 < (it.kind === 2 ? more : far2); if (!v) continue;")
# ---- shots end at the wall
rep("const clearLine = (x, z, X, Z, y, Y) => { const d","const clearLine = (x, z, X, Z, y, Y) => { if (wallStops(x, z, X, Z, (y + Y) / 2)) return false; const d")
rep("      if (wallAt(b.x, b.z, b.y)) { sparks(","      if (wallAt(b.x, b.z, b.y) || wallStops(ox, oz, b.x, b.z, b.y)) { sparks(")
rep("  for (let a = 1.5; a < len; a += 2) { const X = x + fx * a,","  for (const w of WALLS) { const k = crossWall(w, x, z, x + fx * len, z + fz * len, y); if (k >= 0) { len *= k; hit = null; wall = true; } }\n  for (let a = 1.5; a < len; a += 2) { const X = x + fx * a,")
# ---- computer players
rep("  let high = false;\n  if (CTF) { const goal","  if (!CTF && WALLS.length) { const w = wallAround(b); if (w) [tx, tz] = w; }\n  let high = false;\n  if (CTF) { const goal")
rep("if (collide(b.x + sx * d, b.z + sz * d, 1.7) < 0) break; c = d; }","if (collide(b.x + sx * d, b.z + sz * d, 1.7) < 0 || WALLS.length && WALLS.some(w => crossWall(w, b.x + sx * (d - 3.5), b.z + sz * (d - 3.5), b.x + sx * d, b.z + sz * d, b.y, 1.8) >= 0 && sees(b, w, d))) break; c = d; }")
rep("  if (b.sh < 75) for (const it of ITEMS.list) if (it.wait <= 0 && Math.abs(it.lat) < 4.5","  if (b.sh < 75 || !b.walls) for (const it of ITEMS.list) if (it.wait <= 0 && (it.kind === 2 ? !b.walls && (!it.high.cut || it.high.cut === b.cut) : b.sh < 75) && Math.abs(it.lat) < 4.5")
# ---- the radar of the flag game
rep("  for (const r of RACE.list) { if (r.me || r.gone) continue; const [a, b, out] = edge(","""  g.strokeStyle = '#7db8ff'; g.lineWidth = 4; for (const w of WALLS) { const [a, b, o] = edge(w.x - w.tz * w.hw, w.z + w.tx * w.hw), [c, d, q] = edge(w.x + w.tz * w.hw, w.z - w.tx * w.hw); if (o || q) continue; g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); }
  g.fillStyle = '#4f9bff'; for (const it of ITEMS.list) if (it.kind === 2 && it.wait <= 0) { const [a, b, o] = at(it.x, it.z).concat(0); if (Math.hypot(a, b) < RAD - 6) g.fillRect(a - 5, b - 3, 10, 6); }
  for (const r of RACE.list) { if (r.me || r.gone) continue; const [a, b, out] = edge(""")
# ---- how to play
rep("Hold ${id === 'howTilt' ? 'a red button (left or right)' : 'the mouse button or Space'} to fire.","Hold ${id === 'howTilt' ? 'the red button on the right' : 'the left mouse button or Space'} to fire.")
rep("    if (CANYON && !CTF) add('The road goes","""    add(`<b>Shield walls</b> stand between two posts and shine <b>blue</b>. There are only a few: ${CTF ? 'at the high places' : 'on the shortcuts and in the air behind some jumps'}. ${id === 'howTilt' ? 'Tap the <b>blue button on the left</b>' : 'Press <b>Q</b> or the right mouse button'}, and a see-through blue wall stays behind you, as wide as the ${CTF ? 'path' : 'road'}. The first one who runs into it blows up, even with a full shield. That can also be ${CTF ? 'somebody of your own team, or you' : 'you, one lap later'}. The wall also stops shots.`);
    if (!CTF) add('Look for the <b>shortcuts</b>: narrow side ways that save a few seconds.');
    if (CANYON && !CTF) add('The road goes""")
open(F,'w',encoding='utf-8').write(s); print('ok')
