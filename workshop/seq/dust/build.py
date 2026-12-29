import re
s=open('base.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
rd=lambda f:open(f).read().rstrip('\n')
rep("['desert', 'mushroom', 'open'].includes(t)","['desert', 'dust', 'mushroom', 'open'].includes(t)")
rep("const DESERT = TRACK === 'desert',","const DUST = TRACK === 'dust', DESERT = TRACK === 'desert' || DUST, // the ship graveyard is a desert of its own\n  ")
rep("desert: 'Alien desert', ","desert: 'Alien desert', dust: 'Ship graveyard', ")
rep('<button data-t="desert">Alien desert</button>','<button data-t="desert">Alien desert</button><button data-t="dust">Ship graveyard</button>')
rep("SHROOM ? '#1c78a4' : DESERT ? '#e6a88c'","SHROOM ? '#1c78a4' : DUST ? '#dcc096' : DESERT ? '#e6a88c'")
rep(": SHROOM ? 0.0088 : 0.0058,",": SHROOM ? 0.0088 : DUST ? 0.0031 : 0.0058,")
rep("OPEN ? 1100 : DESERT ? 380 : 320)","OPEN || DUST ? 1100 : DESERT ? 380 : 320)")
rep("const SUN_DIR = DESERT ?","const SUN_DIR = DUST ? new THREE.Vector3(-0.62, 0.62, 0.34).normalize() : DESERT ?")
rep("DESERT ? new THREE.HemisphereLight('#a9a8f0', '#c98a78', 1.75)","DUST ? new THREE.HemisphereLight('#b9cbdc', '#b0936a', 1.65) : DESERT ? new THREE.HemisphereLight('#a9a8f0', '#c98a78', 1.75)")
rep("SHROOM ? '#b8e4ff' : DESERT ? '#ffe2b0' : '#fff2cc'","SHROOM ? '#b8e4ff' : DUST ? '#fff0cc' : DESERT ? '#ffe2b0' : '#fff2cc'")
rep("const w = CTF ? 95 : 60;","const w = CTF ? 95 : DUST ? 75 : 60;")
rep("  // the mushroom world: teal mist, a few stars","  const wreckFrag = 'uniform float uT; uniform float uQ;\\n' + nightFrag.slice(0, nightFrag.indexOf('void main')) + `\n"+rd('sky.glsl')+"`;\n  // the mushroom world: teal mist, a few stars")
rep("SHROOM ? '#1d1560' : DESERT ? '#2b2f78'","SHROOM ? '#1d1560' : DUST ? '#54808e' : DESERT ? '#2b2f78'")
rep("fragmentShader: SHROOM ? glowFrag : DESERT ?","fragmentShader: SHROOM ? glowFrag : DUST ? wreckFrag : DESERT ?")
rep(": DESERT ? inkMat(.0036, '#3a1a30')",": DUST ? inkMat(.0028, '#1f2430') : DESERT ? inkMat(.0036, '#3a1a30')")
rep("if (DESERT) {\n  R = mulberry(808);","if (DESERT && !DUST) {\n  R = mulberry(808);")
rep("const PATH_X = [], PATH_Z = [],",rd('course.js')+"\nconst CITY_AZ = .12;\n"+rd('city.js')+"\nconst PATH_X = [], PATH_Z = [],")
rep("const raw = [], M = 6000, extra = 0.12;\n  for (let k = 0; k <= M; k++) {","const raw = [], M = 6000, extra = 0.12;\n  if (DUST) { const L = dustCourse(), n = L.length; for (let k = 0; k <= n * 1.14; k++) raw.push([...L[k % n], k / n * Math.PI * 2]); }\n  else for (let k = 0; k <= M; k++) {")
rep("  const d = trailDist(x, z);\n  if (DESERT) {","""  if (DUST) { // long dunes; level under each ship, and sand that has piled up along the hulls
    let h = 13 * fbm(x / 200, z / 200, 2) - 6.5 + 1.5 * Math.sin((x * .8 + z * .5) / 21 + 3 * vnoise(x / 70, z / 70)) * vnoise(x / 90 + 7, z / 90);
    for (const s of SHIPS) { const [u, w] = shipLocal(s, x, z), a = Math.abs(u) - s.h, b = Math.abs(w) - s.hw, q = Math.max(a / 34, b / 26); if (q > 1) continue; s.y0 ??= 13 * fbm(s.x / 200, s.z / 200, 2) - 6.5; h = lerp(s.y0, h, smooth(clamp(q, 0, 1))); if (!s.open && a < 0 && b > s.tw - s.hw + 3) h += 5.5 * Math.exp(-(((b + 1) / 5) ** 2)) * (.45 + .9 * vnoise(u / 17, w > 0 ? 3 : 9)) * Math.min(1, -a / 8); }
    return h;
  }
  const d = trailDist(x, z);
  if (DESERT) {""")
rep("OPEN ? 1200 : DESERT ? 1120 : 900, T = OPEN ? 13","OPEN ? 1200 : DUST ? 1323 : DESERT ? 1120 : 900, T = OPEN || DUST ? 13")
rep("""    scene.add(mesh); GROUND_TILES.push(mesh);
  }
}""","""    scene.add(mesh); GROUND_TILES.push(mesh);
  }
  if (DUST) { // below the dunes and far outside: plain sand up to the horizon
    const g = new THREE.CircleGeometry(1500, 48); g.rotateX(-Math.PI / 2); g.translate(0, -9, 0); g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(g.attributes.position.count * 3).fill(.4).map((v, i) => i % 3 ? v : 0), 3)); scene.add(new THREE.Mesh(g, m));
  }
}""")
rep("diffuseColor.rgb = c; }`);\n  };\n  mat.customProgramCacheKey = () => 'sandy';","""diffuseColor.rgb = c; }`);
    if (DUST) for (const [a, b] of [['vec3(.72, .37, .2)', 'vec3(.56, .43, .29)'], ['vec3(.86, .5, .27)', 'vec3(.7, .55, .37)'], ['vec3(.97, .66, .38)', 'vec3(.82, .68, .47)'], ['vec3(.62, .28, .17)', 'vec3(.43, .33, .25)'], ['vec3(.7, .34, .2)', 'vec3(.5, .39, .29)']]) sh.fragmentShader = sh.fragmentShader.replace(a, b); // pale dust
  };
  mat.customProgramCacheKey = () => 'sandy';""")
rep("const TYPES = SHROOM ? shroomTypes() :",rd('ships.js')+"\nconst TYPES = SHROOM ? shroomTypes() : DUST ? dustTypes() :")
rep("if (!OPEN) for (let i = 140; i < LOOP - 60; i += 150) GATES.push","""if (DUST) for (const s of SHIPS) for (const k of [-1, 1]) { const o = k * (s.h + (s.name === 'battleship' && k < 0 ? 34 : 9)), x = s.x + s.tx * o, z = s.z + s.tz * o; let best = 0, bd = 1e9; for (let i = 0; i < LOOP; i++) { const d = Math.hypot(PATH_X[i] - x, PATH_Z[i] - z); if (d < bd) { bd = d; best = i; } } GATES.push({ i: best, passed: false, missed: false }); } // one gate in front of every ship and one behind it
else if (!OPEN) for (let i = 140; i < LOOP - 60; i += 150) GATES.push""")
rep("} else if (DESERT) {\n  // pinnacles",rd('place.js')+"\n} else if (DESERT) {\n  // pinnacles")
rep("if (trailDist(x, z) < HALF_W - 1) continue;","if (trailDist(x, z) < HALF_W - 1 || (DUST && inShip(x, z, 1))) continue;")
rep("DESERT ? new THREE.Color().setHSL(rnd(.07, .1), rnd(.3, .5), rnd(.6, .8))","DUST ? new THREE.Color().setHSL(rnd(.08, .12), rnd(.05, .2), rnd(.5, .75)) : DESERT ? new THREE.Color().setHSL(rnd(.07, .1), rnd(.3, .5), rnd(.6, .8))")
rep("map: DESERT ? texRock : null","map: DESERT && !DUST ? texRock : null")
rep("DESERT ? foliageMat(texShrub, '#3a4a34')","DUST ? foliageMat(texShrub, '#3a3226') : DESERT ? foliageMat(texShrub, '#3a4a34')")
rep("DESERT ? new THREE.Color().setHSL(rnd(.1, .2), rnd(.1, .3), rnd(.7, .9))","DUST ? new THREE.Color().setRGB(rnd(1.5, 2), rnd(.8, .95), rnd(.75, 1)) : DESERT ? new THREE.Color().setHSL(rnd(.1, .2), rnd(.1, .3), rnd(.7, .9))")
rep("color: DESERT ? '#e8a880'","color: DUST ? '#c8b496' : DESERT ? '#e8a880'")
rep(": DESERT ? { near: 90, far: 260, fern: 70, rock: 120 }",": DUST ? { near: 85, far: 430, fern: 60, rock: 110 } : DESERT ? { near: 90, far: 260, fern: 70, rock: 120 }")
rep("  camera.position.copy(camPos); if (camHigh || camK < .995) camClear(dt);","  camera.position.copy(camPos); if (camHigh || camK < .995) camClear(dt); if (DUST) shipCam(camera.position);")
rep("  aimCam(); scatterUpdate();","  aimCam(); scatterUpdate(); if (DUST) shipsDraw();")
rep("  hitTrees(dt);\n}\nfunction hitTrees(dt) {","""  if (DUST) { const k = hullStep(S, dt); if (k > .12 && !S.scrape) { S.scrape = .5; sfx.thud(); S.shake = Math.max(S.shake || 0, Math.min(.8, k)); } S.scrape = Math.max(0, (S.scrape || 0) - dt); if (k < 0) S.ram = true; }
  hitTrees(dt);
}
function hitTrees(dt) {""")
rep("  if (S.invuln > 0) S.invuln -= dt;\n  else {\n    const gap = collide(S.x, S.z, 0.75);","  if (S.invuln > 0) S.invuln -= dt;\n  else {\n    const gap = S.ram ? -1 : collide(S.x, S.z, 0.75); S.ram = false;")
rep("  if (b.invuln > 0) b.invuln -= dt;\n  else if (collide(b.x, b.z, .75) < 0) { b.crash = true; b.slowT = b.boostT = 0; b.fx = 1; b.crashT = 1.3; b.crashes++; b.pen += 2; }","  const ram = DUST && hullStep(b, dt) < 0;\n  if (b.invuln > 0) b.invuln -= dt;\n  else if (ram || collide(b.x, b.z, .75) < 0) { b.crash = true; b.slowT = b.boostT = 0; b.fx = 1; b.crashT = 1.3; b.crashes++; b.pen += 2; }")
m=re.search(r"\n  if \(DESERT\) \$\('mDesc'\)[^\n]*",s); s=s[:m.end()]+"\n  if (DUST) $('mDesc').textContent = 'A dead world of dust. After a battle in orbit, five giant ships have crashed outside a ruined city. Fly from wreck to wreck, and right through them.';"+s[m.end():]
rep("(SHROOM ? 'mushrooms' : DESERT ? 'rocks' : 'trees')","(SHROOM ? 'mushrooms' : DUST ? 'wrecks' : DESERT ? 'rocks' : 'trees')")
rep("color: SHROOM ? '#ffffff' : DESERT ? '#ffd9a8'","color: SHROOM ? '#ffffff' : DUST ? '#fff0d0' : DESERT ? '#ffd9a8'")
v=re.search(r"APP_VERSION = '28'",s); s=s.replace(v.group(0),"APP_VERSION = '29'")
rep("window.__FLIGHT = {","window.__FLIGHT = { SHIPS, HULLS, WRECKS, hullStep,")
# no name may be declared twice
names=re.findall(r"^(?:const|let|function|class) (\w+)",s,re.M); d={n for n in names if names.count(n)>1}; print('twice:',d)
open('/home/user/vampiregames/flight.html','w').write(s)
