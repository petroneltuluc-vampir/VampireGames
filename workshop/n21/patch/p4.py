import sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:110]); sys.exit(1)
    s=s.replace(a,b)
# decks and gates far away in the mist are not drawn
rep("buildDecks();\n\nlet TREE_COUNT = 0;","""const MIST = []; // things that nobody sees from far away in the mist: [object, x, z, radius]
const inMist = m => { const g = m.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); const { center: c, radius: r } = g.boundingSphere; MIST.push([m, c.x, c.z, r]); };
{ const n = scene.children.length; buildDecks(); scene.children.slice(n).forEach(inMist); }
function mistDraw() { const { x, z } = camera.position, far = LOD.far * 1.3; for (const [m, a, b, r] of MIST) m.visible = Math.hypot(a - x, b - z) - r < far; }

let TREE_COUNT = 0;""")
# gates: both posts in one piece
rep("""  } else for (const sd of [-1, 1]) {
    const post = new THREE.Mesh(new THREE.CylinderGeometry(.28, .38, 7.5, 14), gateMatPost);
    post.position.set(sd * (GATE_HALF + .4), 3.6, 0); post.castShadow = true; g.add(post, inked(post));
    const strip = new THREE.Mesh(new THREE.BoxGeometry(.22, 6.4, .7), gateMatGlow); strip.position.set(sd * (GATE_HALF + .4), 3.7, 0); g.add(strip); glow.push(strip);
    collAdd(x + (-tz) * 0 + Math.cos(g.rotation.y) * sd * (GATE_HALF + .4), z - Math.sin(g.rotation.y) * sd * (GATE_HALF + .4), .45);
  }
""","""  } else {
    const [posts, strips] = GATE_PARTS, post = new THREE.Mesh(posts, gateMatPost), strip = new THREE.Mesh(strips, gateMatGlow); post.castShadow = true; g.add(post, inked(post), strip); glow.push(strip);
    for (const sd of [-1, 1]) collAdd(x + Math.cos(g.rotation.y) * sd * (GATE_HALF + .4), z - Math.sin(g.rotation.y) * sd * (GATE_HALF + .4), .45);
  }
""")
rep("""    arch = new THREE.Mesh(new THREE.TorusGeometry(GATE_HALF + .4, .32, 8, 40, Math.PI), gateMatGlow);
    arch.position.y = 7.2 - (GATE_HALF + .4) * 0 ; arch.scale.y = .45; arch.position.y = 7.3;
""","""    arch = new THREE.Mesh(CROSSBEAM, gateMatGlow); arch.scale.y = CANYON ? .34 : .45; arch.position.y = CANYON ? 6.5 : 7.3;
""")
rep("CROSSBEAM = CANYON ? new THREE.TorusGeometry(GATE_HALF + 1.1, .17, 6, 48, Math.PI) : null;","CROSSBEAM = CANYON ? new THREE.TorusGeometry(GATE_HALF + 1.1, .17, 6, 48, Math.PI) : new THREE.TorusGeometry(GATE_HALF + .4, .32, 8, 40, Math.PI);\nconst GATE_PARTS = CANYON ? null : [() => new THREE.CylinderGeometry(.28, .38, 7.5, 14).translate(0, 3.6, 0), () => new THREE.BoxGeometry(.22, 6.4, .7).translate(0, 3.7, 0)].map(f => mergeGeos([-1, 1].map(k => f().translate(k * (GATE_HALF + .4), 0, 0)))); // both posts, both strips of light")
rep("  if (CANYON) { if (finish) arch.position.y = 6.6; else { arch.geometry.dispose(); arch.geometry = CROSSBEAM; arch.scale.y = .34; arch.position.y = 6.5; } }\n  return { g,","  if (CANYON && finish) arch.position.y = 6.6; MIST.push([g, x, z, 9]);\n  return { g,")
rep("  aimCam(); scatterUpdate(); if (DUST) shipsDraw();","  aimCam(); scatterUpdate(); mistDraw(); if (DUST) shipsDraw();")
# mushrooms: a little fewer far from the road; the forest: more trees for the longer road
rep("    else { small = R() < .42; prob = small ? .5 : .5; }","    else { small = R() < .42; prob = d > 60 ? .4 : .5; }")
rep("TREES.length < (CTF ? 420 : 760)","TREES.length < (CTF ? 420 : 840)")
open(F,'w',encoding='utf-8').write(s); print('ok')
