// ================================================================ the open worlds: pulse lasers, energy and shields
// Every bike has energy (100) and a shield (0 to 100). A laser bolt takes 10, first from the shield, then from the energy.
// With no energy left the bike blows up and starts again at its home base. Things to collect give 25 or 50 shield.
// Whoever flies the shooting bike decides whether a bolt hit; whoever flies the bike that was hit counts its energy.
const LASER = { dmg: 10, gap: .24, speed: 150, range: 130, cone: .94, life: 1.05 }, FULL = 100;
const GUN = { hold: new Set(), tap: false, bolts: [], sparks: [], flashes: [], out: [], hitT: 0 };
const BOLT_COLORS = ['#3dffb0', '#ff4a5e', '#ffc23d', '#58a8ff', '#d06bff', '#ff8a3a'];
const boltColor = r => new THREE.Color(CTF ? TEAMS[r.team].col : BOLT_COLORS[r.slot % BOLT_COLORS.length]);
const HOME = GIANT ? (() => { // the open world's home base: a shining circle where everyone starts
  const i = START_I + 12, h = { x: PATH_X[i], z: PATH_Z[i], col: '#7dffd8' }, y = groundH(h.x, h.z);
  const lit = (o, map) => new THREE.MeshBasicMaterial({ color: h.col, map, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
  const flat = (r0, r1, m) => { // follows the ground
    const g = new THREE.RingGeometry(r0, r1, 72, r1 - r0 > 3 ? 8 : 1).rotateX(-Math.PI / 2), p = g.attributes.position; for (let k = 0; k < p.count; k++) p.setY(k, groundH(h.x + p.getX(k), h.z + p.getZ(k)) - y + .3); const o = new THREE.Mesh(g, m); o.position.set(h.x, y, h.z); o.renderOrder = 2; scene.add(o); };
  flat(13.2, 14, lit(.9)); flat(10.6, 10.9, lit(.6)); flat(0, 13.2, lit(.1));
  const c = new THREE.CylinderGeometry(1, 1, 1, 48, 1, true).translate(0, .5, 0), m = h.beam = beamMat(h.col), b = new THREE.Mesh(c, m); m.uniforms.a.value = .5; b.scale.set(1.4, 90, 1.4); b.position.set(h.x, y, h.z); b.renderOrder = 6; scene.add(b); return h;
})() : null;
function homePose(r) {
  if (CTF) return spawnPose(r);
  const g = gridSlot(r.slot), i = clamp(g.i, 0, NP - 1), x = PATH_X[i] - PATH_TZ[i] * g.lat, z = PATH_Z[i] + PATH_TX[i] * g.lat; return { x, z, yaw: Math.atan2(PATH_TX[i], PATH_TZ[i]), y: groundH(x, z) + 2.1 };
}
function goHome(r) {
  const o = r.me ? S : r; Object.assign(o, homePose(r), { v: 14, bank: 0, hp: FULL, sh: 0, dead: false, ra: null, turn: 0, invuln: 3 });
  if (r.me) { S.state = 'fly'; S.aimT = 0; snapCamera(); showMsg('Back at your base', 'Full energy', 1.5); } else { r.crash = false; r.goalT = 0; r.want = r.prey = null; r.burst = 0; }
}
const canHit = r => { const o = r.me ? S : r; return !r.gone && !o.dead && !(o.invuln > 0) && (r.me ? S.state === 'fly' : !r.crash && r.fin == null); };
const clearLine = (x, z, X, Z) => { const d = Math.hypot(X - x, Z - z), n = Math.ceil(d / 3); for (let i = 1; i < n; i++) if (collide(x + (X - x) * i / n, z + (Z - z) * i / n, 0) < 0) return false; return true; };
function laserTarget(r, now = S.t) { // the bike the guns turn to: in front, close enough, nothing in between. Looked up ten times a second
  if (r.tgT != null && Math.abs(now - r.tgT) < .1) return r.tg && canHit(r.tg) ? r.tg : null; r.tgT = now;
  const p = posOf(r), fx = Math.sin(p.yaw), fz = Math.cos(p.yaw), L = [];
  for (const o of RACE.list) {
    if (o === r || !canHit(o) || (CTF && o.team === r.team)) continue;
    const q = posOf(o), dx = q.x - p.x, dz = q.z - p.z, d = Math.hypot(dx, dz); if (d > LASER.range || d < 1) continue;
    const c = (dx * fx + dz * fz) / d; if (c > LASER.cone) L.push([d * (1 + (1 - c) * 8), o, q]);
  }
  L.sort((a, b) => a[0] - b[0]); r.tg = null; for (const [, o, q] of L) if (clearLine(p.x, p.z, q.x, q.z)) { r.tg = o; break; }
  return r.tg;
}
function shoot(r, spread = .008) {
  const o = r.me ? S : r, p = posOf(r), t = laserTarget(r), fx = Math.sin(p.yaw), fz = Math.cos(p.yaw), v = LASER.speed + p.v; o.gunT = LASER.gap; o.gunSide = -(o.gunSide || 1);
  if (r.me && S.invuln > 0) S.invuln = 0; // whoever shoots is no longer protected
  const x = p.x + fx * 2.1 - fz * .4 * o.gunSide, z = p.z + fz * 2.1 + fx * .4 * o.gunSide; let yaw = p.yaw;
  if (t) { const q = posOf(t); let X = q.x, Z = q.z; for (let k = 0; k < 2; k++) { const s = Math.hypot(X - x, Z - z) / v; X = q.x + Math.sin(q.yaw) * q.v * s; Z = q.z + Math.cos(q.yaw) * q.v * s; } yaw += clamp(wrapA(Math.atan2(X - x, Z - z) - yaw), -.42, .42); } // aim where it will be
  yaw += (Math.random() - .5) * 2 * spread; const d = [r.id, t ? t.id : null, x, z, p.y, yaw, v]; addBolt(d); if (NET.role && NET.mq && GUN.out.length < 40) GUN.out.push(d.map(n => typeof n === 'number' ? Math.round(n * 100) / 100 : n));
}
function addBolt([by, target, x, z, y, yaw, v]) {
  const r = racerById(by); if (!r || GUN.bolts.length >= 90) return; r.col ||= boltColor(r);
  GUN.bolts.push({ by, target, x, z, y, yaw, v, life: LASER.life, col: r.col, own: ownBike(r) }); flash(x, y, z, r.col, 1.5, .09);
  const d = Math.hypot(x - S.x, z - S.z); if (r.me) sfx.laser(1); else if (d < 100) sfx.laser(.45 * (1 - d / 100));
}
function heardBolts(L, from) { if (Array.isArray(L)) for (const d of L.slice(0, 20)) if (Array.isArray(d) && d.slice(2, 7).every(n => typeof n === 'number' && isFinite(n))) { const r = racerById(d[0]); if (r && !ownBike(r)) { d[6] = clamp(d[6], 20, 300); addBolt(d); } } }
function sparks(x, y, z, col, n, v = 13) {
  for (let i = 0; i < n && GUN.sparks.length < 160; i++) GUN.sparks.push({ x, y, z, vx: (Math.random() - .5) * 2 * v, vy: (Math.random() - .2) * v, vz: (Math.random() - .5) * 2 * v, life: .3 + Math.random() * .45, col });
}
function flash(x, y, z, col, size, life) { if (GUN.flashes.length < 24) GUN.flashes.push({ x, y, z, col, size, life, t: 0 }); }
const WHITE = new THREE.Color('#ffffff'), FIRE = new THREE.Color('#ffb040');
function boltHit(r, by) { // decided on the shooter's device
  if (racerById(by)?.me) { GUN.hitT = .22; sfx.hitmark(); }
  if (ownBike(r)) damage(r, by); else if (NET.role) netSend({ t: 'hit', id: NET.id, raceId: RACE.id, v: r.id, by });
}
function damage(r, by) {
  if (!canHit(r)) return; const o = r.me ? S : r, had = o.sh, a = Math.min(o.sh, LASER.dmg); o.sh -= a; o.hp = Math.max(0, o.hp - (LASER.dmg - a)); o.hurtT = .25;
  if (r.me) { S.shake = Math.max(S.shake || 0, .35); navigator.vibrate?.(60); $('hurt').className = a ? 's' : 'e'; S.hurtHud = .22; if (had > 0 && o.sh <= 0) sfx.shield(false); else sfx.zap(a > 0); }
  if (o.hp <= 0) { down(r, by); if (NET.role) netSend({ t: 'down', id: NET.id, raceId: RACE.id, v: r.id, by }); }
}
function down(r, by) { // no energy left
  const o = r.me ? S : r, p = posOf(r), h = racerById(by), d = Math.hypot(p.x - S.x, p.z - S.z); o.dead = true; o.sh = 0; o.hp = 0;
  sparks(p.x, p.y + .4, p.z, FIRE, 26, 20); sparks(p.x, p.y + .4, p.z, h ? (h.col ||= boltColor(h)) : WHITE, 14, 15); flash(p.x, p.y + .6, p.z, FIRE, 13, .55); flash(p.x, p.y + .6, p.z, WHITE, 6, .25);
  if (d < 140) sfx.boom(1 - d / 160);
  if (h && ownBike(h)) (h.me ? S : h).hits++; // everyone counts for their own bikes and tells the others
  if (r.me) { S.state = 'crash'; S.crashT = 2.4; S.deaths++; S.shake = 1.2; showMsg(h ? h.name + ' shot you down' : 'Shot down', 'You start again at your base', 2.2); navigator.vibrate?.(300); }
  else { r.crash = true; r.crashT = 2.4; if (h?.me) showMsg('You shot down ' + r.name + '!', GIANT ? '+' + DOWN_POINTS + ' points' : '', 1.6); }
}
function lasersStep(dt) {
  GUN.hitT = Math.max(0, GUN.hitT - dt);
  for (const r of RACE.list) {
    if (r.gone) continue; const o = r.me ? S : r; o.hurtT = Math.max(0, (o.hurtT || 0) - dt); if (!ownBike(r)) continue; o.gunT = Math.max(0, (o.gunT || 0) - dt);
    if (r.me) { if ((GUN.hold.size || GUN.tap) && S.state === 'fly' && o.gunT <= 0) { shoot(r); GUN.tap = false; } continue; }
    if (r.crash || r.fin != null || !RACE.started || S.state === 'done') { r.burst = 0; continue; }
    if (r.burst > 0) { if (r.gunT <= 0) { r.burst--; shoot(r, .13 - .09 * r.skill); } continue; } // computer players shoot in short bursts
    if ((r.useT = (r.useT ?? 4) - dt) > 0) continue; r.useT = .25; const t = laserTarget(r); if (!t) continue; const q = posOf(t);
    if (Math.hypot(q.x - r.x, q.z - r.z) < 100) { r.burst = 2 + Math.floor(Math.random() * 3); r.useT = rnd2(1.6, 3.4) - r.skill; }
  }
  for (let i = GUN.bolts.length - 1; i >= 0; i--) {
    const b = GUN.bolts[i], n = Math.max(1, Math.ceil(b.v * dt / 2.5)), h = dt / n, t = b.target != null && racerById(b.target); b.life -= dt; let gone = b.life <= 0;
    for (let k = 0; k < n && !gone; k++) {
      if (t && !b.own) { const q = posOf(t), a = wrapA(Math.atan2(q.x - b.x, q.z - b.z) - b.yaw); if (Math.abs(a) < 1) b.yaw += clamp(a, -1.5 * h, 1.5 * h); } // on other devices it is only a picture: lead it to where the bike is seen here
      const ox = b.x, oz = b.z; b.x += Math.sin(b.yaw) * b.v * h; b.z += Math.cos(b.yaw) * b.v * h;
      const g = groundH(b.x, b.z), q = t && posOf(t), want = q && Math.hypot(q.x - b.x, q.z - b.z) < 60 ? q.y + .3 : g + 1.9; b.y = Math.max(g + .7, b.y + (want - b.y) * (1 - Math.exp(-h * 9)));
      if (collide(b.x, b.z, 0) < 0) { sparks(b.x, b.y, b.z, b.col, 5, 8); flash(b.x, b.y, b.z, b.col, 1.8, .14); gone = true; break; }
      for (const r of RACE.list) {
        if (r.id === b.by || r.gone || (r.me ? S : r).dead || (r.me && !['fly', 'crash'].includes(S.state)) || (CTF && racerById(b.by)?.team === r.team)) continue;
        const p = posOf(r); if (segDist(ox, oz, b.x, b.z, p.x, p.z) > 1.8) continue;
        const sh = (r.me ? S : r).sh > 0; sparks(p.x, p.y + .4, p.z, sh ? SHIELD_COL : b.col, 7, 10); flash(b.x, b.y, b.z, sh ? SHIELD_COL : b.col, 3, .16); gone = true; if (b.own && canHit(r)) boltHit(r, b.by); break;
      }
    }
    if (gone) GUN.bolts.splice(i, 1);
  }
  for (let i = GUN.sparks.length - 1; i >= 0; i--) { const s = GUN.sparks[i]; s.vy -= 16 * dt; s.x += s.vx * dt; s.y += s.vy * dt; s.z += s.vz * dt; if ((s.life -= dt) <= 0) GUN.sparks.splice(i, 1); }
  for (let i = GUN.flashes.length - 1; i >= 0; i--) if ((GUN.flashes[i].t += dt) > GUN.flashes[i].life) GUN.flashes.splice(i, 1);
}
const SHIELD_COL = new THREE.Color('#4fb0ff');
const GUN_MESH = OPEN ? (() => {
  const inst = (g, m, n, order) => { const o = new THREE.InstancedMesh(g, m, n); o.setColorAt(0, WHITE); o.count = 0; o.frustumCulled = false; o.renderOrder = order; scene.add(o); return o; };
  const mat = op => new THREE.MeshBasicMaterial({ transparent: true, opacity: op, depthWrite: false, toneMapped: false, fog: false }), rod = r => new THREE.CapsuleGeometry(r, 1, 3, 8).rotateX(Math.PI / 2);
  return { glow: inst(rod(.42), mat(.22), 90, 6), body: inst(rod(.17), mat(.85), 90, 7), core: inst(rod(.07), mat(1), 90, 8), spark: inst(new THREE.BoxGeometry(.13, .13, .13), mat(1), 160, 7),
    flash: Array.from({ length: 24 }, () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: itemGlowTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); s.visible = false; s.renderOrder = 8; scene.add(s); return s; }) };
})() : null;
const gM = new THREE.Matrix4(), gQ = new THREE.Quaternion(), gE = new THREE.Euler(), gP = new THREE.Vector3(), gS = new THREE.Vector3();
function lasersDraw() {
  const { glow, body, core, spark, flash: F } = GUN_MESH;
  GUN.bolts.forEach((b, i) => {
    const w = Math.max(1, Math.hypot(b.x - camera.position.x, b.z - camera.position.z) * .022); gP.set(b.x, b.y, b.z); gQ.setFromEuler(gE.set(0, b.yaw, 0)); gM.compose(gP, gQ, gS.set(w, w, 2.4));
    for (const m of [glow, body, core]) m.setMatrixAt(i, gM); glow.setColorAt(i, b.col); body.setColorAt(i, b.col); core.setColorAt(i, WHITE);
  });
  for (const m of [glow, body, core]) { m.count = GUN.bolts.length; m.instanceMatrix.needsUpdate = m.instanceColor.needsUpdate = true; }
  GUN.sparks.forEach((s, i) => { const k = Math.min(1, s.life * 4); gP.set(s.x, s.y, s.z); gQ.setFromEuler(gE.set(s.life * 9, s.life * 7, 0)); gM.compose(gP, gQ, gS.set(k, k, k * 1.8)); spark.setMatrixAt(i, gM); spark.setColorAt(i, s.col); });
  spark.count = GUN.sparks.length; spark.instanceMatrix.needsUpdate = spark.instanceColor.needsUpdate = true;
  F.forEach((s, i) => { const f = GUN.flashes[i]; s.visible = !!f; if (!f) return; const k = f.t / f.life, z = f.size * (.5 + .6 * k); s.position.set(f.x, f.y, f.z); s.scale.set(z, z, 1); s.material.color.copy(f.col); s.material.opacity = 1 - k; });
}
// my own energy and shield
function barsHud(dt) {
  const hp = Math.round(S.hp), sh = Math.round(S.sh), k = hp + '/' + sh;
  if (GUN.hud !== k) {
    GUN.hud = k; const [e, s] = $('bars').children; e.lastElementChild.textContent = 'Energy ' + hp + '%'; s.lastElementChild.textContent = sh ? 'Shield ' + sh + '%' : 'No shield';
    e.firstElementChild.style.width = hp + '%'; s.firstElementChild.style.width = sh + '%'; e.classList.toggle('low', hp <= 30);
  }
  if (S.hurtHud > 0 && (S.hurtHud -= dt) <= 0) $('hurt').className = '';
  const n = S.hits + ' shot down'; if ($('tItems').textContent !== n) $('tItems').textContent = n;
}
// the shield: a bubble around the bike
const bubbleMat = OPEN && new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uT: GT },
  vertexShader: 'varying vec3 vN; varying vec3 vP; varying vec3 vO; void main(){ vO = position; vN = normalize(normalMatrix*normal); vec4 p = modelViewMatrix*vec4(position, 1.); vP = p.xyz; gl_Position = projectionMatrix*p; }',
  fragmentShader: 'varying vec3 vN; varying vec3 vP; varying vec3 vO; uniform float uT; void main(){ float f = pow(1. - abs(dot(normalize(vN), normalize(vP))), 2.2), a = atan(vO.x, vO.z), w = pow(.5 + .5*sin(a*3. + vO.y*5. - uT*2.5), 8.); gl_FragColor = vec4(vec3(.12, .42, 1.)*(f*1.1 + w*.16 + .035), 1.); }' });
const bubbleGeo = OPEN && new THREE.SphereGeometry(1, 28, 18);
function shieldsDraw() {
  for (const f of FLAGS) f.mesh.visible = !(f.at === 'held' && racerById(f.by)?.me && camK < .8); // my own flag must not fill the picture when the camera is close
  for (const r of RACE.list) {
    const o = r.me ? S : r, on = o.sh > 0 && !r.gone && !o.dead;
    if (on && !o.bubble) { o.bubble = new THREE.Mesh(bubbleGeo, bubbleMat); o.bubble.renderOrder = 7; scene.add(o.bubble); }
    if (o.bubble) { o.bubble.visible = on; if (on) { const p = posOf(r), k = 1 + (o.hurtT || 0) * .5; o.bubble.position.set(p.x, p.y + .5, p.z); o.bubble.rotation.y = p.yaw; o.bubble.scale.set(1.75 * k, 1.45 * k, 2.7 * k); } }
    if (!r.me && r.label?.userData.bars) r.label.userData.bars(Math.round(o.hp), Math.round(o.sh));
  }
}
