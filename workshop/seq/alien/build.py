import re
s=open('base.html').read(); rd=lambda f:open(f).read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:120]); s=s.replace(a,b)
def cut(a,b,new):  # from the start of a up to (not including) b
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); i=s.index(a); j=s.index(b,i); old=s[i:j]; s=s[:i]+new+s[j:]; return old
rep("const APP_VERSION = '26'","const APP_VERSION = '27'")
rep("// CTF: the sequoia forest with two flags.","// CTF: the alien forest with two flags.")
rep("forest: 'Sequoia forest'","forest: 'Alien forest'"); rep('data-t="forest">Sequoia forest<','data-t="forest">Alien forest<')
# world
cut("// the sequoia forest: two bases with a flag each","const PATH_X" if False else "\n",""); 
i=s.index("const TEAMS = [{ name: 'Orange'"); j=s.index("const MUM_LEGS"); j=s.index("\n",j)+1; s=s[:i]+rd('world.js')+s[j:]
rep("    return CTF ? h + valleyH(x, z) : h;","    return h;")
rep("if (CTF) return 20 * fbm(x / 190 + 7, z / 190, 3) - 10 + 2 * vnoise(x / 40, z / 40)","if (CTF) return 15 * fbm(x / 210 + 7, z / 210, 2) - 7.5")
rep(" FLATS.push([0, 0, 42, openH(0, 0)]); for (const [x, z] of LOGS) FLATS.push([x, z, 29, openH(x, z)]); }"," FLATS.push([0, 0, 42, openH(0, 0)]); }")
rep("  if (CTF) { cMoss.set('#5c9a22'); cNeedle.set('#5a7a1e'); cDark.set('#2f6420'); }\n  else if (OPEN)","  if (OPEN)")
rep("map: CTF ? texGround : null, vertexColors: true }); if (DESERT)","vertexColors: true }); if (DESERT)"); rep("if (CTF) mossy(m, { ground: true });","if (CTF) alienGround(m);")
rep("  texGround.repeat.set(size / 5, size / 5);\n",""); cut("const texGround = canvasTex(","const texRay","")
rep("// a pool of coloured light on the ground (mushroom world)\n",rd('ground.js')+"// a pool of coloured light on the ground (mushroom world)\n")
# trees
old=cut("// ---------------------------------------------------------------- the sequoia forest: red giants","const TYPES = SHROOM","//TREES\n")
seed=old[old.index("function seedGeo("):old.index("// The seeds that come down from the crowns")].replace("const SEED_COLS = ['#2f8cff', '#2dff9a', '#a64dff'];\n","")
rep("//TREES\n",rd('trees.js').replace("//SEEDGEO\n",seed))
rep("DESERT ? desertTypes() : sequoiaTypes()","DESERT ? desertTypes() : alienTypes()")
# placing
i=s.index("if (CTF) {\n  for (const t in TYPES) TYPES[t].store"); j=s.index("} else if (SHROOM) {\n  // giants on both sides"); s=s[:i]+rd('place.js')+s[j:]
rep("CTF ? [seedGeo(3, 1)] : []).map","CTF ? alienFlora() : []).map")
rep("    const y = groundH(x, z) + (CTF ? Math.max(0, rootTop(x, z) - valleyH(x, z) - .35) : 0); // ferns also grow on the roots\n","    const y = groundH(x, z); if (CTF && (R() > .1 || laneDist(x, z) < LANE_W + 3)) continue; // smooth pebbles, no ferns\n")
rep("if (R() < (DESERT ? .45 : .06) && !(CTF && collide(x, z, .5) < 0)) {","if (R() < (CTF ? 1 : DESERT ? .45 : .06)) {")
rep("q, V3(s * rnd(1, 1.6), s, s));","q, V3(s * rnd(1, 1.6), CTF ? s * .85 : s, s));")
rep(": new THREE.Color().setScalar(rnd(.8, 1.1)), one, x, y, z, s * 1.6);",": new THREE.Color().setHSL(rnd(.7, .78), .45, rnd(.5, .66)), one, x, y, z, s * 1.6);")
i=s.index("  if (CTF) for (let k = 0; k < tries * .05; k++) { // seeds that have come down"); j=s.index("  const FCOL = ",i)
s=s[:i]+"""  if (CTF) for (let k = 0; k < 9000; k++) { // small plants grow in beds of one kind and one colour
    const [x, z] = inWorld(), bed = vnoise(x / 17 + 60, z / 17); if (bed < .55 || laneDist(x, z) < LANE_W + 2 || TEAMS.some(T => Math.hypot(x - T.x, z - T.z) < 20) || collide(x, z, .6) < 0) continue;
    const F = FLORA[Math.floor(clamp(vnoise(x / 30 + 9, z / 30) * 1.6 - .3, 0, .999) * 3)], s = rnd(.9, 2.1), y = groundH(x, z), cols = x < -90 ? ['#ffb04a', '#ff7a58', '#ffe07a'] : x > 90 ? ['#4ac8f0', '#7a94ff', '#5fe8d0'] : ['#ff7aa8', '#ffa8c8', '#ffd86a'];
    q.setFromAxisAngle(Y, R() * 6); m4.compose(V3(x, y - .04, z), q, V3(s, s * rnd(.85, 1.2), s)); storeAdd(F.store, m4, new THREE.Color(cols[Math.floor(clamp(vnoise(x / 13 + 70, z / 13) * 1.5 - .25, 0, .999) * 3)]).multiplyScalar(rnd(.9, 1.1)), one, x, y + s * .6, z, s * 1.4);
  }
"""+s[j:]
rep("const rockPool = makePool([[rockGeo, CTF ? mossy(new THREE.MeshLambertMaterial({ map: texRock, color: '#8d8a80' }), { up: 1.4, low: .8, reach: .6, start: .35 }) : new THREE","const rockPool = makePool([[rockGeo, CTF ? paint(new THREE.MeshLambertMaterial()) : new THREE")
rep("...(CTF ? [] : [[rockGeo, INK, 1, false]])]","[rockGeo, INK, 1, false]]")
rep("makePool([[F.geo, glowing(","makePool([[F.geo, CTF ? paint(new THREE.MeshLambertMaterial({ vertexColors: true }), .2) : glowing(")
rep("LOD_FULL = CTF ? { near: 135, far: 360, fern: 85, rock: 130 }","LOD_FULL = CTF ? { near: 90, far: 380, fern: 110, rock: 110 }")
rep(" if (SEEDS) SEEDS.show([420, 340, 260, 170, 90][level]);","")
rep("// sun rays between the trees\nif (!DESERT) {","// sun rays between the trees\nif (!DESERT && !CTF) {")
rep("const n = CTF ? 170 : 90, im","const n = 90, im"); rep("const L = CTF ? rnd(45, 85) : rnd(22, 40), W = CTF ? rnd(4, 13) : rnd(2, 6);","const L = rnd(22, 40), W = rnd(2, 6);")
# bases
rep("  // six standing stones covered in moss, with a line of light in the team's colour\n","  // six ivory pillars with a ball in the team's colour\n")
i=s.index("  const stone = mossy("); j=s.index("  // the flag: a pole, a cloth that waves"); s=s[:i]+"""  const A = new SurfaceBuilder(), B = new SurfaceBuilder(); tubeTo(A, 12, 6, t => [1.2 * Math.sin(t * 1.5), 7.6 * t], t => 1 - .45 * t + .5 * Math.pow(1 - t, 5), LILAC, IVORY); ballTo(B, 16, 1.2, 8.8, 0, 1.7, MID, PALE);
  const ga = bare(A), gb = bare(B), ma = paint(new THREE.MeshLambertMaterial({ vertexColors: true })), mb = paint(new THREE.MeshLambertMaterial({ vertexColors: true, color: T.col }), .4);
  for (let s = 0; s < 6; s++) {
    const a = (s + .5) / 6 * Math.PI * 2, x = T.x + Math.cos(a) * 18, z = T.z + Math.sin(a) * 18, g = new THREE.Group(), m = new THREE.Mesh(ga, ma), n = new THREE.Mesh(gb, mb);
    m.castShadow = n.castShadow = m.receiveShadow = true; g.add(m, n, inked(m), inked(n)); g.position.set(x, groundH(x, z) - .3, z); g.rotation.y = -a; g.scale.setScalar(.9 + rg() * .3); scene.add(g); collAdd(x, z, 1.05, 8);
  }
"""+s[j:]
# light, sky
rep("'#93cdb9')","'#c2efd8')"); rep("CTF ? 0.0058 : OPEN","CTF ? 0.0046 : OPEN")
rep("new THREE.HemisphereLight('#c4e6f0', '#6a9a86', 1.75)","new THREE.HemisphereLight('#eafff6', '#c6a8f0', 1.7)")
rep("'#fff0c4', SHROOM ? 1.5 : DESERT ? 2.5 : 2.5)","'#fff2cc', SHROOM ? 1.5 : DESERT ? 2.5 : 1.9)")
rep("DESERT ? '#2b2f78' : '#f0f7c4'","DESERT ? '#2b2f78' : '#2fb0c0'")
i=s.index("  // the forest behind the forest: rows of dim trunks"); j=s.index("  // the mushroom world: teal mist"); s=s[:i]+rd('sky.glsl')+s[j:]
rep("DESERT ? inkMat(.0036, '#3a1a30') : inkMat()","DESERT ? inkMat(.0036, '#3a1a30') : inkMat(.003, '#3c2468')")
rep("if (!(SHROOM || CTF) || !(renderer","if (!SHROOM || !(renderer")
# flying
i=s.index("// High roots do not hurt: the bike is led along them."); j=s.index("\n}\n",i)+3; s=s[:i]+rd('slide.js')+s[j:]
i=s.index("function collide(x, z, rad) {"); j=s.index("function solid(x, z, rad) {"); s=s[:i]+s[j:]
s=s.replace("function solid(x, z, rad) {","function collide(x, z, rad) { // free space around a place",1)
rep("\nconst MAXV = 46","""
function nearSolid(x, z) { // the nearest thing that can be hit, and how far away it is
  const cx = Math.floor(x / 8), cz = Math.floor(z / 8); let t = null, g = 1e9;
  for (let a = cx - 1; a <= cx + 1; a++) for (let b = cz - 1; b <= cz + 1; b++) for (const c of COLL.get(a + ',' + b) || []) { const d = Math.hypot(c[0] - x, c[1] - z) - c[2]; if (d < g) { g = d; t = c; } }
  return [t, g];
}
const MAXV = 46""")
s=re.sub(r"\bsolid\(","collide(",s); s=s.replace("rootTop, solid, rootSlide,","collide, brush, laneDist, nearSolid,").replace("NAV, TREES, ROOTS, collide","NAV, collide").replace("SEEDS, LOGS, ","")
s=re.sub(r"\brootSlide\(","brush(",s)
rep("S.v * dt; brush(S, dt);\n}","S.v * dt; brush(S, dt);\n}")
rep("// ---------------- ways through the valleys of the forest:","// ---------------- ways through the forest:"); rep("// the arrow shows the way through the valleys","// the arrow shows the way around the trees")
rep("a slow tour through the valleys","a slow tour through the forest"); rep("W = [[-180, 40], [-20, 90], [150, 40], [190, -120], [20, -150], [-170, -140]]","W = [[-150, 0], [0, 0], [170, 0], [190, -70], [0, -165], [-190, -70]]")
# camera
rep("store.get('cam', CTF ? 'high' : 'low') === 'high'; // until somebody chooses: high in the forest, low elsewhere","store.get('cam', 'low') === 'high';")
i=s.index("far = !camHigh ? 0 : CTF ?"); j=s.index("\n",i); s=s[:i]+"far = camHigh ? .85 : 0; // high: far behind and high up"+s[j:]
rep("// a root or a trunk between the camera and the bike","// a stone or a stem between the camera and the bike"); 
i=s.index("  const c = camera.position, y0 = S.y + 1.1; let k = 1;"); j=s.index("  camK = k < camK",i)
s=s[:i]+"""  const c = camera.position, y0 = S.y + 1.1; let k = 1; for (let i = 1; i <= 12 && camHigh; i++) { const t = i / 12; if (tallAt(lerp(S.x, c.x, t), lerp(y0, c.y, t), lerp(S.z, c.z, t))) { k = Math.max(.3, t - .1); break; } }
"""+s[j:]
rep("-dt * (CTF ? 25 : 11)","-dt * 11"); rep("if (CTF || camHigh || camK < .995) camClear(dt);","if (camHigh || camK < .995) camClear(dt);")
i=s.index(" if (SEEDS) { SEEDS.cam.copy"); j=s.index("\n",i); s=s[:i]+s[j:]
# radar: the paths
rep("  { const [a, b] = at(0, 0); g.strokeStyle = 'rgba(255,255,255,.45)';","  if (CTF) { g.strokeStyle = 'rgba(255,214,190,.5)'; g.lineWidth = 6; g.lineJoin = 'round'; for (const A of LANES) { g.beginPath(); for (let x = -265; x <= 265; x += 26.5) { const [a, b] = at(x, laneZ(A, x)); g.lineTo(a, b); } g.stroke(); } }\n  { const [a, b] = at(0, 0); g.strokeStyle = 'rgba(255,255,255,.45)';")
# words
rep("'Capture the flag between giant sequoias. Two teams, two flags, a wide mossy forest where glowing seeds spin down from the trees.'","'Capture the flag on a strange bright planet. Two teams, two flags, three wide paths, and trees made of balls, bowls and spirals.'")
rep("c.innerHTML = 'Fly in the <b>valleys between the roots</b>. High roots lead your bike along them. You can hop over their low ends. Only trunks and stones make you crash.'","c.innerHTML = 'Three <b>bright paths</b> lead from base to base. You can also fly anywhere between the trees. If you only brush a tree, your bike slides past it. You crash when you hit it head-on.'")
open('/home/user/vampiregames/flight.html','w').write(s); print(len(s))
for w in ['mossy','rootsAt','rootTop','valleyH','LOGS','SEEDS','logDist','MUM_LEGS','texRedBark','sequoia','Sequoia','TREES','woodFree','ROOT','trunkR','SEED_COLS','texGround','root']:
    for m in re.finditer(r'\b'+w,s): print(w,s.count('\n',0,m.start())+1,s[max(0,m.start()-30):m.start()+50].replace('\n','|'))
