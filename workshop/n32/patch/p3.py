# flight.html: capture the flag on the loop of the race (canyon): bases, shields, arrow, map, items, computer players
F = '/home/user/vampiregames/flight.html'; t = open(F, encoding='utf-8').read(); n0 = len(t)
def one(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:120]); t = t.replace(a, b)

# ---------------------------------------------------------------- names, course, fog
one("  VALLEY = SHROOM && CTF; // the mushroom world without a road, with ponds, crystals and two giants\n",
    "  VALLEY = SHROOM && CTF, // the mushroom world without a road, with ponds, crystals and two giants\n  RING = CANYON && CTF; // capture the flag on the loop of the race: two bases on opposite sides of it, and half way between them, on both ways around, a shield of light with one opening. For now in the canyon only\n")
one("FOG_DENSITY = CANYON ? (CTF ? 0.0056 : 0.0068) :", "FOG_DENSITY = CANYON ? 0.0068 :")
one("(await import('./racing/canyon.js'))[CTF ? 'makeFlag' : 'makeRace']() : null;", "(await import('./racing/canyon.js')).makeRace(CTF) : null;")
one("LAID = CY && !CTF ? CY : layCourse(COURSE)", "LAID = CY || layCourse(COURSE)")
one("CUTS = CTF ? [] : CY ? CY.cuts :", "CUTS = CTF && !RING ? [] : CY ? CY.cuts :")
one("const NP = PATH_X.length;\n", """const NP = PATH_X.length;
if (RING) TEAMS.forEach((T, k) => { T.s = CY.bases[k]; T.x = PATH_X[T.s]; T.z = PATH_Z[T.s]; });
""")
one("const trailDist = (x, z) => CTF ? laneDist(x, z)", "const trailDist = (x, z) => CTF && !RING ? laneDist(x, z)")

# ---------------------------------------------------------------- floor, rock
one("const g = CY?.flag ? CY.floorAt(x, z, y) : groundH(x, z); return deckFloor", "const g = groundH(x, z); return deckFloor")
one("o.y = Math.max(o.y, F + (CTF ? 1 : 2)); o.fy = F;", "o.y = Math.max(o.y, F + 2); o.fy = F;")
one("""if (!h) return 0; const { nx, nz, k } = h;
  if (-(Math.sin(o.yaw) * nx + Math.cos(o.yaw) * nz) > .84 && o.v > 25 && !(o.invuln > 0) && !(CTF && o.air) && !cornered(o)) o.ram = true; // who falls from a table mountain against the wall behind the canyon only slides down
""", """if (!h) return 0; const { nx, nz, k } = h, into = -(Math.sin(o.yaw) * nx + Math.cos(o.yaw) * nz);
  if (h.shield) { if (into > .1 && !(o.t - o.zapT < .3)) { o.zapT = o.t; sparks(o.x - nx * 1.3, o.y + .3, o.z - nz * 1.3, SHIELD_COLOR, 9, 9); if (o === S) sfx.zap(true); } } // the shield between the halves is no crash: it leads to its opening
  else if (into > .84 && o.v > 25 && !(o.invuln > 0) && !cornered(o)) o.ram = true;
""")
one("""  if (CTF) { for (const [x, z, y] of CY.high) HIGH.push([() => [x, z], 0, y - groundH(x, z)]); for (const P of CY.roads) for (const Q of [P, [...P].reverse()]) { const f = lineOf(Q); ROUTES.push({ f, a: 36, b: f.len - 36, jump: f.len - 36 }); } }
  else { const f = s => CY.point(s, 0); f.len = NP; for (const [s, y] of CY.high) HIGH.push([f, s, y - groundH(...f(s))]); }
""", """  const f = s => CY.point(s, 0); f.len = NP; for (const [s, y] of CY.high) HIGH.push([f, s, y - groundH(...f(s))]);
""")
one("h.idx = CTF ? 0 : Math.round(s); }", "h.idx = CTF && !RING ? 0 : Math.round(s); }")
one("for (const k of CTF ? CANYON ? [0, 5, 6, 9] : DUST ?", "for (const k of RING ? [2, 3] : CTF ? DUST ?")
one("CANYON ? { near: 62, far: CTF ? 370 : 270, fern: 95, rock: 95 }", "CANYON ? { near: 62, far: 270, fern: 95, rock: 95 }")

# ---------------------------------------------------------------- the bases: their pillars stand along the road
one("const a = (s + .5) / 6 * Math.PI * 2, x = T.x + Math.cos(a) * 18,", "const a = (s + .5) / 6 * Math.PI * 2 + (RING ? Math.atan2(PATH_TZ[T.s], PATH_TX[T.s]) : 0), x = T.x + Math.cos(a) * 18,")
one("""// ---------------------------------------------------------------- the open world: giants, ponds, crystals
if (VALLEY) {""", """// ---------------------------------------------------------------- the shields between the two halves of the loop: violet light from the rock to the two posts of the opening
const SHIELD_COLOR = new THREE.Color('#a86bff'), SHIELDS = RING ? (() => {
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: GT, uFar: { value: 270 } },
    vertexShader: 'attribute vec4 at; varying vec4 vA; varying float vD; void main(){ vA = at; vec4 p = modelViewMatrix*vec4(position, 1.); vD = -p.z; gl_Position = projectionMatrix*p; }',
    fragmentShader: `varying vec4 vA; varying float vD; uniform float uT, uFar;
    void main(){ float u = vA.x/1.7, c = floor(u), f = abs(fract(u) - .5), w = fwidth(u), line = (1. - smoothstep(.02, .07 + w, f))*clamp(1.3 - w*2.6, 0., 1.), h = vA.y;
      float flow = pow(.5 + .5*sin(h*.9 - uT*4.5 + c*2.4), 4.), wave = pow(.5 + .5*sin(h*.55 - uT*1.7 + sin(vA.x*.5 + uT*.7)*1.2), 9.), foot = 1. - smoothstep(.1, .6, h), rim = 1. - smoothstep(.1, 1.1, vA.x), crest = 1. - smoothstep(.08, .5, vA.w - h);
      float a = min(.92, .27 + line*(.14 + .5*flow) + wave*.18 + foot*.5 + rim*.42 + crest*.4)*mix(.3, 1., smoothstep(.5, 5., vD))*(1. - smoothstep(uFar*.6, uFar*.97, vD));
      gl_FragColor = vec4(mix(vec3(.34, .05, .95), vec3(.9, .76, 1.), clamp(line*flow*.8 + rim*.7 + foot*.6 + wave*.4 + crest*.6, 0., 1.)), a); }` });
  const nets = CY.shieldNets(), list = CY.passes.map((p, k) => {
    const G = new THREE.Group(), P = [], A = [], I = []; for (const q of nets) if (q.pass === k) { const o = P.length / 3; for (const v of q.P) P.push(v); for (const v of q.U) A.push(v); for (const v of q.I) I.push(v + o); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('at', new THREE.Float32BufferAttribute(A, 4)); g.setIndex(I); const m = new THREE.Mesh(g, mat); m.renderOrder = 5; G.add(m);
    const light = (col, o) => new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }), glow = new THREE.MeshPhongMaterial({ color: '#b48aff', vertexColors: true, flatShading: true, shininess: 70, emissive: '#7a3cff', emissiveIntensity: .45 });
    for (const e of [-1, 1]) { // a post of stacked rock with a crown of crystals on each side of the opening, and a line of light up from it
      const [x, z] = CY.point(p.s, e * (p.half + .75)), y = groundH(x, z), [stone, crown] = GATE_ROCK[(k + (e > 0 ? 1 : 0)) % 3], a = new THREE.Mesh(stone, LOOK.pillarMat), b = new THREE.Mesh(crown, glow), l = new THREE.Mesh(new THREE.CylinderGeometry(.13, .2, CY.shieldTop - 5.6, 8, 1, true), light('#cdb0ff', .85));
      a.position.set(x, y - .3, z); a.rotation.y = k * 2 + e; b.position.set(x, y + 5.4, z); b.scale.setScalar(1.8); l.position.set(x, y + 5.6 + (CY.shieldTop - 5.6) / 2, z); a.castShadow = b.castShadow = a.receiveShadow = true; l.renderOrder = 6; G.add(a, b, l);
    }
    for (const e of [-1, 1]) { // on the ground of the opening a line in the colour of the team whose half begins there
      const T = TEAMS[ringHome(p.s + e * 5)], V = [], J = []; for (let i = 0; i <= 14; i++) for (const d of [.55, 1.15]) { const s = p.s + e * d, w = lerp(-p.half, p.half, i / 14), [x, z] = CY.point(s, w); V.push(x, groundH(x, z) + .12, z); if (i && d > 1) { const v = i * 2; J.push(v, v + 1, v - 2, v + 1, v - 1, v - 2); } }
      const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.Float32BufferAttribute(V, 3)); h.setIndex(J); const q = new THREE.Mesh(h, light(T.col, .95)); q.renderOrder = 4; G.add(q);
    }
    scene.add(G); return { G, x: p.x, z: p.z };
  });
  return { draw() { mat.uniforms.uFar.value = LOD.far; for (const q of list) q.G.visible = Math.hypot(q.x - camera.position.x, q.z - camera.position.z) < LOD.far; } };
})() : null;
// ---------------------------------------------------------------- the open world: giants, ponds, crystals
if (VALLEY) {""")

# ---------------------------------------------------------------- helpers for the loop, behind wayAt
one("""// ---------------- the open world
const timesText =""", """// ---------------- capture the flag on the loop: from everywhere two ways lead to everywhere, along the course (1) or against it (-1)
const ringMod = s => ((s % LOOP) + LOOP) % LOOP, ringOff = (a, b) => ringMod(b - a + LOOP / 2) - LOOP / 2, ringFar = (a, b, e) => ringMod((b - a) * e); // metres from a to b: the shorter way, with the direction as its sign; in this direction
function ringHome(s) { s = ringMod(s); return s > CY.passes[0].s && s < CY.passes[1].s ? 1 : 0; } // whose half of the loop this is
function ringAt(o) { const i = nearestIdx(o.x, o.z, Math.round(CY.loc(o.x, o.z).s) + LOOP); return o.idx = i % LOOP; } // which metre of the course a vehicle is at. WAY: more about the place
const ringWith = (o, e) => (Math.sin(o.yaw) * PATH_TX[o.idx] + Math.cos(o.yaw) * PATH_TZ[o.idx]) * e; // does it look that way? 1: exactly, -1: exactly the other way
const openWay = (x, z, X, Z, m = 1.6) => { const n = Math.ceil(Math.hypot(X - x, Z - z) / 3); for (let i = 1; i <= n; i++) if (collide(x + (X - x) * i / n, z + (Z - z) * i / n, m) < 0) return false; return true; };
function ringBack(o) { // after a crash: on the road again, a little further back, and never on the other side of a shield
  const s = ringAt(o), C = WAY.cut, e = Math.sin(o.yaw) * WAY.tx + Math.cos(o.yaw) * WAY.tz < 0 ? -1 : 1; let best = [s, -9];
  for (const d of [12, 8, 16, 4, 22, 0, 30]) { const i = ringMod(s - e * d); if (ringHome(i) !== ringHome(s)) continue; const [x, z] = wayAt(i + LOOP, C), g = collide(x, z, 1.5); if (g > best[1]) best = [i, g]; if (g > .5) break; }
  const [x, z, tx, tz] = wayAt(best[0] + LOOP, C); o.x = x; o.z = z; o.yaw = Math.atan2(tx * e, tz * e); o.v = 14; o.idx = best[0]; landed(o, groundH(x, z) + 2.1); o.bank = 0;
}
// ---------------- the open world
const timesText =""")
one("function edgeStep(o, dt) { // the slopes around the valley turn everyone back\n", "function edgeStep(o, dt) { // the slopes around the valley turn everyone back\n  if (RING) return false;\n")
one("function putBack(o) { // after a crash: a free place close by, with a free way ahead\n", "function putBack(o) { // after a crash: a free place close by, with a free way ahead\n  if (RING) { ringBack(o); return; }\n")
one("  if (CY?.flag) { const q = CY.loc(x0, z0), k = Math.max(0, 5 - q.d); o.x = x0 + q.nx * k; o.z = z0 + q.nz * k; o.yaw = Math.atan2(-q.nz, q.nx); o.v = 10; landed(o, groundH(o.x, o.z) + 2.1); return; }\n", "")
one("const NAV = CTF ? (() => {", "const NAV = CTF && !RING ? (() => {")

# ---------------------------------------------------------------- where everybody starts, where a lost flag lies
one("  const T = TEAMS[r.team], d = r.team ? -1 : 1, row = Math.floor(r.nth / 3), x = T.x + d", """  if (RING) return ringSpawn(r);
  const T = TEAMS[r.team], d = r.team ? -1 : 1, row = Math.floor(r.nth / 3), x = T.x + d""")
one("function ctfReset() {", """// On the loop two ways lead away from the base: at the start every second one looks the other way. Later a computer player looks to where its task is, and you look to where the arrow leads
function ringSpawn(r) {
  const T = TEAMS[r.team], a = RACE.started && r.me && ctfAim(), e = a ? ringTurn(T.s, CY.loc(a[0], a[1]).s) : RACE.started && r.role === 'guard' ? -ringIn(r.team, r.pass) : (r.nth % 2 ? -1 : 1) * (r.team ? -1 : 1);
  const row = Math.floor(r.nth / 6), i = ringMod(T.s + e * (13 - row * 7.5)), w = [0, 0, -3.8, -3.8, 3.8, 3.8][r.nth % 6], x = PATH_X[i] - PATH_TZ[i] * w, z = PATH_Z[i] + PATH_TX[i] * w; return { x, z, yaw: Math.atan2(PATH_TX[i] * e, PATH_TZ[i] * e), y: groundH(x, z) + 2.1, idx: i };
}
const ringTurn = (s0, s1, o, was) => { const c = e => ringFar(s0, s1, e) + (o && ringWith(o, e) < -.2 ? 150 : 0) - (was === e ? 60 : 0); return c(1) <= c(-1) ? 1 : -1; }; // which way round is shorter. o: a vehicle that would have to turn around for one of them
const ringIn = (k, g) => Math.sign(ringOff(CY.passes[g].s, TEAMS[k].s)); // which way leads from an entrance to the base of this team
function ctfReset() {""")
one("""function flagDrop(f, x, z, who) { if (CY?.flag) { const q = CY.loc(x, z), k = Math.max(0, 3.5 - q.d); x += q.nx * k; z += q.nz * k; } // a flag that is lost on a table mountain falls down into the canyon
  const d = Math.hypot(x, z), q = d > WORLD_R - 8 ? (WORLD_R - 8) / d : 1;""", """function flagDrop(f, x, z, who) {
  if (RING) { const a = x, b = z, [X, Z] = wayAt(nearestIdx(x, z, Math.round(CY.loc(x, z).s) + LOOP), WAY.cut); for (let k = 1; k <= 10 && collide(x, z, 2.6) < 0; k++) { x = lerp(a, X, k / 10); z = lerp(b, Z, k / 10); } } // not at the foot of the rock, where nobody gets to it
  const d = Math.hypot(x, z), q = !RING && d > WORLD_R - 8 ? (WORLD_R - 8) / d : 1;""")

# ---------------------------------------------------------------- the arrow
one("""  const [x, z, t, c] = ctfAim(), d = Math.hypot(x - S.x, z - S.z), s = t + ' · ' + Math.round(d / 10) * 10 + ' m';
  if (now > (S.aimT || 0) || now < S.aimT - 500) { S.aimT = now + 160; S.way = onTable(S) ? [x, z] : NAV.to(S.x, S.z, x, z, 66); } const [wx, wz] = S.way; // the arrow shows the way around the trees
""", """  const [x, z, t, c] = ctfAim(), air = Math.hypot(x - S.x, z - S.z);
  if (now > (S.aimT || 0) || now < S.aimT - 500) { S.aimT = now + 160; S.way = RING ? ringArrow(x, z, air) : NAV.to(S.x, S.z, x, z, 66); } const [wx, wz] = S.way, d = RING ? Math.max(air, S.way[2]) : air, s = t + ' · ' + Math.round(d / 10) * 10 + ' m'; // the arrow shows the way around the trees
""")
one("""const onTable = o => CY?.flag && CY.loc(o.x, o.z).d < 0; // up on the table mountains of the canyon there is nothing in the way
""", """// on the loop: to a place on the road a little ahead, or straight to the goal when it is close. [x, z, metres still to go]
function ringArrow(x, z, air) {
  const s = CY.loc(x, z).s; if (air < 85 && Math.abs(ringOff(S.idx, s)) < 85 && openWay(S.x, S.z, x, z)) return [x, z, air];
  const e = S.aimE = ringTurn(S.idx, s, S, S.aimE), [a, b] = wayAt(ringMod(S.idx + e * 38) + LOOP, S.cut); return [a, b, ringFar(S.idx, s, e)];
}
""")

# ---------------------------------------------------------------- the map
i = t.index("const PLAN = CY?.flag ? (() => {"); j = t.index("function drawRadar(now) {"); t = t[:i] + """// The loop as a whole, seen from above: each half in the colour of its team, the two shields violet with their opening. at: a place on this map
const MAP = RING ? (() => {
  $('radar').width = $('radar').height = 400; $('radar').classList.add('loop'); const span = A => { let a = 1e9, b = -1e9; for (let i = 0; i < LOOP; i++) { a = Math.min(a, A[i]); b = Math.max(b, A[i]); } return [(a + b) / 2, b - a]; }, [X, dx] = span(PATH_X), [Z, dz] = span(PATH_Z), k = 168 / Math.max(dx, dz), at = (x, z) => [100 + (x - X) * k, 100 + (z - Z) * k];
  const c = document.createElement('canvas'); c.width = c.height = 400; const g = c.getContext('2d'); g.scale(2, 2); g.lineCap = 'butt'; g.lineJoin = 'round'; g.fillStyle = 'rgba(6,14,34,.62)'; g.beginPath(); g.roundRect(1, 1, 198, 198, 26); g.fill();
  const line = (a, b, w, col, C) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); for (let s = a; s <= b; s += 4) { const [x, z] = wayAt(ringMod(s) + LOOP, C); g.lineTo(...at(x, z)); } g.stroke(); }, [p, q] = CY.passes.map(p => p.s), HALVES = [[q, p + LOOP], [p, q]];
  for (const [w, o] of [[12, 'rgba(0,0,0,.45)'], [8.5, null]]) { HALVES.forEach(([a, b], n) => line(a, b, w, o || TEAMS[n].col)); for (const C of CUTS) line(C.a, C.b, w * .55, o || TEAMS[ringHome((C.a + C.b) / 2)].col, C); }
  g.lineCap = 'round'; for (const p of CY.passes) for (const e of [-1, 1]) { const [x, y] = at(p.x, p.z), nx = -PATH_TZ[p.s] * e, ny = PATH_TX[p.s] * e; g.beginPath(); g.moveTo(x + nx * 3.4, y + ny * 3.4); g.lineTo(x + nx * 10.5, y + ny * 10.5); g.strokeStyle = 'rgba(20,4,48,.9)'; g.lineWidth = 6.5; g.stroke(); g.strokeStyle = '#c79bff'; g.lineWidth = 4; g.stroke(); }
  return { c, at };
})() : null;
function drawMap(now) {
  const g = radarC, at = MAP.at, dot = (a, b, r, col) => { g.fillStyle = col; g.strokeStyle = '#fff'; g.lineWidth = 1.8; g.beginPath(); g.arc(a, b, r, 0, 7); g.fill(); g.stroke(); }; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, 400, 400); g.drawImage(MAP.c, 0, 0); g.scale(2, 2);
  g.fillStyle = '#4f9bff'; for (const it of ITEMS.list) if (it.kind === 2 && it.wait <= 0) { const [a, b] = at(it.x, it.z); g.fillRect(a - 4, b - 2.5, 8, 5); }
  g.strokeStyle = '#7db8ff'; g.lineWidth = 4; for (const w of WALLS) { const [a, b] = at(w.x, w.z); g.beginPath(); g.moveTo(a - w.tz * 7, b + w.tx * 7); g.lineTo(a + w.tz * 7, b - w.tx * 7); g.stroke(); }
  ctfRadar(g, at, now);
  for (const r of RACE.list) if (!r.me && !r.gone) { const p = posOf(r), [a, b] = at(p.x, p.z); dot(a, b, 5.2, r.color[0]); }
  const [a, b] = at(S.x, S.z); g.save(); g.translate(a, b); g.rotate(Math.PI - S.yaw); g.fillStyle = '#fff'; g.strokeStyle = '#0b1420'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, -12); g.lineTo(8, 9); g.lineTo(0, 4.5); g.lineTo(-8, 9); g.closePath(); g.stroke(); g.fill(); g.restore();
}
""" + t[j:]
one("function drawRadar(now) {\n  if (now - radarT < 45) return; radarT = now;\n", "function drawRadar(now) {\n  if (now - radarT < 45) return; radarT = now; if (RING) { drawMap(now); return; }\n")
one("  if (CANYON) { const k = RAD / RANGE; g.save(); g.transform(-cs * k, -sn * k, sn * k, -cs * k, 0, 0); g.translate(-S.x, -S.z); g.drawImage(PLAN.c, -PLAN.FX, -PLAN.FZ, PLAN.FX * 2, PLAN.FZ * 2); g.restore(); }\n  else { g.strokeStyle = 'rgba(255,214,190,.5)';", "  { g.strokeStyle = 'rgba(255,214,190,.5)';")
one("  if (!CANYON) { const [a, b] = at(0, 0); g.strokeStyle", "  { const [a, b] = at(0, 0); g.strokeStyle")
one("  @media (orientation:portrait) { #radar { left:max(10px", "  #radar.loop { width:min(136px,37vh); height:min(136px,37vh); }\n  @media (orientation:portrait) { #radar { left:max(10px")

# ---------------------------------------------------------------- my own steps
one("  if (CTF) { edgeStep(S, dt); if (S.state === 'fly') hitTrees(dt); return; }\n", "  if (RING) { ringAt(S); S.cut = WAY.cut; }\n  if (CTF) { edgeStep(S, dt); if (S.state === 'fly') hitTrees(dt); return; }\n")
one("out.set(S.x - fx * back, S.y + up, S.z - fz * back); if (CY?.flag) CY.keep(out, 1.5, S);\n", "out.set(S.x - fx * back, S.y + up, S.z - fz * back);\n")
one("    if (CTF) menuFlight(dt); else {\n", "    if (CTF && !RING) menuFlight(dt); else {\n")

# ---------------------------------------------------------------- things to collect
one("""const SPOTS = CY?.flag ? [...NAV.cost.keys()].filter(k => NAV.cost[k] === 1).map(k => [NAV.O + Math.floor(k / NAV.N) * NAV.C, NAV.O + k % NAV.N * NAV.C]) : null; // the wide places of the canyon
""", "")
one("""  if (CY?.flag && it.k < OPEN_ITEMS) for (let a = 0; a < 40; a++) { const q = SPOTS[Math.floor((it.k + rg()) / OPEN_ITEMS * SPOTS.length)]; it.x = q[0] + (rg() - .5) * 6; it.z = q[1] + (rg() - .5) * 6; it.idx = it.lat = 0; if (collide(it.x, it.z, 2.2) > 0) break; }
  else if (CTF) for""", """  if (CTF && !RING) for""")
one("    if (collide(it.x, it.z, 1.9, topY(it.x, it.z) + 2) > 0 && liftAt(it.x, it.z) < .3 && !(CANYON && CY.nearLip(it.idx, -6, 66))) break;\n", "    if (RING ? collide(it.x, it.z, 2) > 0 && !TEAMS.some(T => Math.abs(ringOff(T.s, it.idx)) < 22) : collide(it.x, it.z, 1.9, topY(it.x, it.z) + 2) > 0 && liftAt(it.x, it.z) < .3 && !(CANYON && CY.nearLip(it.idx, -6, 66))) break;\n")
one("  if (CTF) for (let k = 0; k < OPEN_ITEMS + RINGS.length * 5; k++) {", "  if (CTF && !RING) for (let k = 0; k < OPEN_ITEMS + RINGS.length * 5; k++) {")
one("while (d < 17 && !CY.solid(x + a * d, z + b * d, y)) d += .5; return d; }", "while (d < 17 && !CY.solid(x + a * d, z + b * d, y) && !CY.shield(x + a * d, z + b * d, y)) d += .5; return d; }")
one("""    if (!CTF) { const i = nearestIdx(px, pz, o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, 30); }
    else { let best = 1e9; const yaw = o.yaw; for (let k = -3; k <= 3; k++) { const a = Math.sin(yaw + k * .26), b = Math.cos(yaw + k * .26), n = wide(-b, a) + wide(b, -a) + Math.abs(k) * .4; if (n < best) { best = n; tx = a; tz = b; } } }
""", """    { const i = nearestIdx(px, pz, RING ? Math.round(CY.loc(px, pz).s) + LOOP : o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, 30); }
""")
one("const wallAt = (x, z, y) => collide(x, z, 0, y) < 0 || deckIn(x, z, y) ||", "const wallAt = (x, z, y) => collide(x, z, 0, y) < 0 || deckIn(x, z, y) || RING && CY.shield(x, z, y) ||")
one("function wallsDraw() { // a new wall grows out of the ground\n", "function wallsDraw() { // a new wall grows out of the ground\n  SHIELDS?.draw();\n")
one("r.crash = false; r.goalT = 0; r.want = null; r.burst = 0; }\n}", "r.crash = false; r.goalT = 0; r.want = null; r.burst = 0; r.tact = r.cut = r.dir = null; }\n}")
one("r.burst = 2 + Math.floor(Math.random() * 3); r.useT = rnd2(1.6, 3.4) - r.skill; }", "r.burst = 2 + Math.floor(Math.random() * 3); r.useT = floating(r) ? rnd2(.9, 1.9) - r.skill * .5 : rnd2(1.6, 3.4) - r.skill; } // who floats on the spot aims better and shoots sooner again")

# ---------------------------------------------------------------- computer players
one("  const fx = Math.sin(b.yaw), fz = Math.cos(b.yaw);\n  // where to go: a point further along the trail", "  if (RING) { ringDrive(b, dt); return; }\n  const fx = Math.sin(b.yaw), fz = Math.cos(b.yaw);\n  // where to go: a point further along the trail")
one("""  let avoid = 0, danger = 0; const see = CTF ? 40 : 28, arc = CTF ? 0 : b.steer * .75 / Math.max(b.v, 14); // arc: in a bend it does not fly straight on
  const ax = b.x + fx * see * .43,""", """  let [avoid, danger] = dodge(b, CTF ? 40 : 28, CTF ? 0 : b.steer * .75 / Math.max(b.v, 14), CTF ? 2.1 : 1.5); // in a bend it does not fly straight on
  if (high) { avoid = 0; danger = 0; } else if (CTF) { [ang, danger] = freeWay(b, ang, dt); steer = clamp(-ang * 2.6, -1, 1); avoid = 0; }
@@CUT@@
  const ax = b.x + fx * see * .43,""")
i = t.index("@@CUT@@\n"); j = t.index("  if (high) { avoid = 0; danger = 0; } else if (CTF) {", i); body = t[i + len("@@CUT@@\n"):j]; t = t[:i] + t[t.index("  b.wob += dt;", j):]
assert body.count("(CTF ? 2.1 : 1.5)") == 1 and body.count("const dx = ox - b.x") == 1
one("function botStep(b, dt) {\n", "function dodge(b, see, arc, room) { // looks out for trees and rocks ahead. Returns how much to steer, and how dangerous it is. arc: how much the way ahead bends\n  let avoid = 0, danger = 0; const fx = Math.sin(b.yaw), fz = Math.cos(b.yaw);\n" + body.replace("(CTF ? 2.1 : 1.5)", "room") + "  return [avoid, danger];\n}\nfunction botStep(b, dt) {\n")
one("high = !!p || onTable(b); [tx, tz] = p ||", "high = !!p; [tx, tz] = p ||")
one("(b.y < topY(b.x, b.z) - 1 || CANYON && !b.air && !onTable(b));", "b.y < topY(b.x, b.z) - 1;")
one("s < r.a + 8 ? 6 : CANYON ? 16 : 9)", "s < r.a + 8 ? 6 : 9)")
one("b.laneZ = (CANYON ? [-142, -2, 2, 142] : [-170, -75, 75, 170])[Math.random() * 4 | 0];", "b.laneZ = [-170, -75, 75, 170][Math.random() * 4 | 0];")
one("const gx = T.x + d1 * (CANYON ? 8 : 25), a = Math.atan2(b.x - gx, b.z - T.z) + .75, q = CANYON ? 34 : 62; return", "const gx = T.x + d1 * 25, a = Math.atan2(b.x - gx, b.z - T.z) + .75, q = 62; return")
one("  itemsStep(dt); wallsStep(dt); lasersStep(dt); if (CTF) ctfStep(dt);\n", "  itemsStep(dt); wallsStep(dt); lasersStep(dt); if (CTF) ctfStep(dt); if (RING && simulateBots()) ringPlan(dt);\n")
one("function racersStep(dt, now) {\n", open('/tmp/claude-0/s/419743353919/scratchpad/n32/patch/ringbots.js', encoding='utf-8').read() + "function racersStep(dt, now) {\n")
one("window.__FLIGHT = { NOOKS,", "window.__FLIGHT = { RING, MAP, SHIELDS, RP, ringOff, ringFar, ringHome, ringAt, ringPlan, ringGoal, ringDrive, NOOKS,")
for w in ('CY?.flag', 'CY.flag', 'onTable', 'PLAN.', 'SPOTS'): assert w not in t, w
open(F, 'w', encoding='utf-8').write(t); print(n0, '->', len(t))
