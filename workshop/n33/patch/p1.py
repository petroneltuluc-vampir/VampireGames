# the land of the desert flag game: the race's map with the shield between two halves (only the world, not the rules)
import re
p='/home/user/vampiregames/flight.html'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:120]); s = s.replace(a, b)
rep("CTF = MODE === 'flag'; // CTF: capture the flag, a wide world without a course", "CTF = MODE === 'flag'; // CTF: capture the flag")
rep("""  RING = CANYON && CTF; // capture the flag on the loop of the race: two bases on opposite sides of it, and half way between them, on both ways around, a shield of light with one opening. For now in the canyon only
""", """  RING = CANYON && CTF, // capture the flag on the loop of the race: two bases on opposite sides of it, and half way between them, on both ways around, a shield of light with one opening
  LAND = WORLD === 'desert' && CTF, // the same on open land, with the road of the race: one shield runs from edge to edge, with two openings (racing/front.js). For now in the Alien desert only
  SPLIT = RING || LAND, // both: two halves, and two entrances between them
  OPEN = CTF && !SPLIT; // the older kind: a wide world with three paths from base to base, and no course
""")
rep("const RINGS = !CTF ? [] : VALLEY", "const RINGS = !OPEN ? [] : VALLEY")
rep("CUTS = CTF && !RING ? [] : CY ?", "CUTS = OPEN ? [] : CY ?")
rep("const CUT_W = 4.6, CUTS", "const FRONT = LAND ? (await import('./racing/front.js')).makeFront(LAID, COURSE.flag) : null; // the shield between the two halves\nconst CUT_W = 4.6, CUTS")
rep("""// Capture the flag on the loop: from everywhere two ways lead to everywhere, along the course (1) or against it (-1)
if (RING) TEAMS.forEach((T, k) => { T.s = CY.bases[k];""", """// Capture the flag on the loop: from everywhere two ways lead to everywhere, along the course (1) or against it (-1)
if (SPLIT) TEAMS.forEach((T, k) => { T.s = (FRONT || CY).bases[k];""")
rep("const trailDist = (x, z) => CTF && !RING ? laneDist(x, z) : pathDist(x, z);", "const trailDist = (x, z) => OPEN ? laneDist(x, z) : pathDist(x, z);")
# gates of the race: nothing of them is drawn, but the rocks keep clear of the same places as in the race
rep("function nearGate(idx) { if (CTF) return false; for (const g of GATES) if", "const GATE_AT = LAND ? COURSE.gates.map(i => ({ i })) : GATES; // with a flag there are no gates, but the rocks stand where they stand in the race\nfunction nearGate(idx) { if (CTF && !LAND) return false; for (const g of GATE_AT) if")
rep("else if (CTF) {\n  const flip = f =>", "else if (OPEN) {\n  const flip = f =>")
rep("const e = GATES.find(g => g.i > a).i, L = Math.round", "const e = GATE_AT.find(g => g.i > a).i, L = Math.round")
rep("h.idx = CTF && !RING ? 0 : Math.round(s); }", "h.idx = OPEN ? 0 : Math.round(s); }")
rep("for (const k of RING ? [2, 3] : CTF ? DUST ?", "for (const k of RING ? [2, 3] : OPEN ? DUST ?")
# a deck is no longer the only thing on the ground that stops: the shield does, too
rep("let n = CANYON ? CY.free(x, z) : MEGA ? statueGap(x, z) : 1e9; for (const q of segsAt(x, z) || []) { if (q.disc ||", "let n = CANYON ? CY.free(x, z) : MEGA ? statueGap(x, z) : LAND ? FRONT.gap(x, z) : 1e9; for (const q of segsAt(x, z) || []) { if (q.disc ||")
# rocks: as in the race; with a flag also far away from the road
a = s.index("  const SP = 8.5, m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), Y = V3(0, 1, 0), names = Object.keys(TYPES);\n  for (let gx = DF_MIN + 8; gx < -DF_MIN - 8; gx += SP) for (let gz = DF_MIN + 8; gz < -DF_MIN - 8; gz += SP) {\n    if (gz === DF_MIN + 8) await pause();\n    const x = gx + (R() - .5) * SP * .8")
b = s.index("  for (const t in TYPES) { await pause(); const T = TYPES[t]; finishStore(T.store); T.nearPool = makePool(T.near, 900);", a); c = s[a:b]
def r2(x, y):
    global c
    assert c.count(x) == 1, (c.count(x), x[:100]); c = c.replace(x, y)
r2("  for (let gx = DF_MIN + 8;", "  for (const wild of LAND ? [false, true] : [OPEN]) { if (wild && LAND) R = mulberry(4343); // wild: land without a road. Around the road of a race they stand as in the race, further away as in an open world\n  for (let gx = DF_MIN + 8;")
r2("if (CTF ? Math.hypot(x, z) > WORLD_R + 70 || nearBase(x, z, 40) || Math.hypot(x, z) < 26 || d < HALF_W + 3 : d > 120) continue;", "if (wild ? Math.hypot(x, z) > WORLD_R + 70 || nearBase(x, z, 40) || Math.hypot(x, z) < 26 || d < (LAND ? 120 : HALF_W + 3) : d > 120) continue;")
r2("if (CTF) prob = Math.hypot(x, z) > WORLD_R + 12", "if (wild) prob = Math.hypot(x, z) > WORLD_R + 12")
r2("if (R() < (CTF ? .3 : .05) && d > HALF_W + 6)", "if (R() < (wild ? .3 : .05) && d > HALF_W + 6)")
r2("    storeAdd(T.store, m4, tint, tint, x, y + h * .5, z, h * .6);", "    if (LAND && (nearBase(x, z, 30) || FRONT.kept(x, z, T.rad * h * w))) continue; // room for the bases, and at the shield\n    storeAdd(T.store, m4, tint, tint, x, y + h * .5, z, h * .6);")
assert c.rstrip().endswith("TREE_COUNT++;\n  }"); c = c.rstrip() + " }\n  if (LAND) TYPES.post = frontPosts();\n"
s = s[:a] + c + s[b:]
rep("    if (CTF || FOREST) { [x, z] = inWorld(); if (vnoise(x / 26 + 3, z / 26)", "    if (OPEN || FOREST || LAND && k & 1) { [x, z] = inWorld(); if (vnoise(x / 26 + 3, z / 26)")
rep("(RING ? Math.atan2(PATH_TZ[T.s], PATH_TX[T.s]) : 0), x = T.x + Math.cos(a) * 18", "(SPLIT ? Math.atan2(PATH_TZ[T.s], PATH_TX[T.s]) : 0), x = T.x + Math.cos(a) * 18")
# the picture of the shield
rep("""// ---------------------------------------------------------------- the shields between the two halves of the loop: violet light from the rock to the two posts of the opening
const SHIELD_COLOR = new THREE.Color('#a86bff'), SHIELDS = RING ? (() => {""", """// ---------------------------------------------------------------- the shields between the two halves: violet light. On the loop from the rock to the two posts of the opening, on open land from post to post right across the world
// the posts on open land: a stone with a crown of crystals. In the pools of the rocks, so only those in view are drawn
function frontPosts() {
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), one = V3(1, 1, 1), stone = (a, b) => pinnacleGeo(77, a, b).scale(6.4, 6.6, 6.4), crown = n => {
    const P = []; for (let k = 0; k < n; k++) { const h = k ? 1.15 + .5 * (k * 7 % 5) / 5 : 2.6, w = k ? .23 : .36, a = k * 1.2566, lean = k ? .75 : 0, col = ['#ffffff', '#cbb0ff', '#9d74ff'][k % 3]; for (const g of [new THREE.CylinderGeometry(w, w * .75, h, 6).translate(0, h / 2, 0), new THREE.ConeGeometry(w, w * 2, 6).translate(0, h + w, 0)]) P.push([g.applyMatrix4(M.compose(V3(0, 5.7, 0), Q.setFromEuler(E.set(lean, a, 0, 'YXZ')), one)), col]); } return mergeParts(P); };
  const rock = new THREE.MeshLambertMaterial({ map: texRock, vertexColors: true }), glow = new THREE.MeshPhongMaterial({ color: '#b48aff', vertexColors: true, flatShading: true, shininess: 70, emissive: '#7a3cff', emissiveIntensity: .5 }), T = { rad: .2, store: makeStore() }, c = new THREE.Color(1, 1, 1);
  const parts = (a, b, n, sh) => { const g = stone(a, b); return [[g, rock, 1, sh], [g, INK, 1, false], [crown(n), glow, 1, sh]]; }; T.near = parts(14, 11, 6, true); T.far = parts(7, 6, 4, false);
  FRONT.posts.forEach(([x, z, kind], i) => { const s = [1.25, 1.05, .95, 1][kind], y = groundH(x, z) - .4; storeAdd(T.store, M.compose(V3(x, y, z), Q.setFromEuler(E.set(0, i * 2.4, 0)), V3(s, s, s)), c, c, x, y + 4, z, 6); }); return T;
}
const SHIELD_COLOR = new THREE.Color('#a86bff'), SHIELDS = SPLIT ? (() => {""")
rep("""  const nets = CY.shieldNets(), list = CY.passes.map((p, k) => {""", """  const light = (col, o) => new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }), foot = (G, k) => { // on the ground of an opening a line in the colour of the team whose half begins there
    const p = (FRONT ? FRONT.gates : CY.passes)[k], at = FRONT || CY; for (const e of [-1, 1]) {
      const T = TEAMS[FRONT ? FRONT.home(...FRONT.at(k, e * 5, 0)) : ringHome(p.s + e * 5)], V = [], J = []; for (let i = 0; i <= 14; i++) for (const d of [.5, 1.5]) { const s = p.s + e * d, w = lerp(-p.half, p.half, i / 14), [x, z] = at.point(s, w); V.push(x, groundH(x, z) + .12, z); if (i && d > 1) { const v = i * 2; J.push(v, v + 1, v - 2, v + 1, v - 1, v - 2); } }
      const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.Float32BufferAttribute(V, 3)); h.setIndex(J); const q = new THREE.Mesh(h, new THREE.MeshBasicMaterial({ color: T.col, transparent: true, opacity: .85, depthWrite: false, side: THREE.DoubleSide, toneMapped: false })); q.renderOrder = 2; G.add(q);
    }
  };
  if (FRONT) { // each line of the shield is one piece; the wings of a court belong together
    const add = L => { const P = [], A = [], I = []; for (const q of L) { const o = P.length / 3; for (const v of q.P) P.push(v); for (const v of q.U) A.push(v); for (const v of q.I) I.push(v + o); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('at', new THREE.Float32BufferAttribute(A, 4)); g.setIndex(I); const m = new THREE.Mesh(g, mat); m.renderOrder = 5; scene.add(m); return m; };
    const nets = FRONT.nets(groundH), list = []; for (const q of nets) if (q.wing == null) add([q]);
    FRONT.gates.forEach((p, k) => { const G = new THREE.Group(); G.add(add(nets.filter(q => q.wing === k))); foot(G, k); for (const w of [-1, 1]) { const [x, z] = FRONT.at(k, 0, w * (p.half + .9)), l = new THREE.Mesh(new THREE.CylinderGeometry(.13, .2, FRONT.top - 7, 8, 1, true), light('#cdb0ff', .85)); l.position.set(x, groundH(x, z) + 7 + (FRONT.top - 7) / 2, z); l.renderOrder = 6; G.add(l); } scene.add(G); list.push({ G, x: p.x, z: p.z }); });
    return { draw() { mat.uniforms.uFar.value = LOD.far; for (const q of list) q.G.visible = Math.hypot(q.x - camera.position.x, q.z - camera.position.z) < LOD.far + 30; } };
  }
  const nets = CY.shieldNets(), list = CY.passes.map((p, k) => {""")
rep("""    const light = (col, o) => new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }), glow = new THREE.MeshPhongMaterial({ color: '#b48aff', vertexColors: true, flatShading: true, shininess: 70, emissive: '#7a3cff', emissiveIntensity: .45 });
""", """    const glow = new THREE.MeshPhongMaterial({ color: '#b48aff', vertexColors: true, flatShading: true, shininess: 70, emissive: '#7a3cff', emissiveIntensity: .45 });
""")
a = s.index("    for (const e of [-1, 1]) { // on the ground of the opening a line in the colour of the team whose half begins there"); b = s.index("    scene.add(G); return { G, x: p.x, z: p.z };\n  });", a); s = s[:a] + "    foot(G, k);\n" + s[b:]
open(p,'w').write(s)
