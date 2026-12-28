# builds the frugal vampire.html out of version 1.109; every place must be found exactly once
import os, sys
S = os.environ['S']; s = open(S + '/eco/old/vampire.html', encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit(f'found {c} times instead of {n}: {a[:120]!r}')
    s = s.replace(a, b)

# ---- 1. the sky comes last: it is only worked out where no house stands in front of it
rep("side: THREE.BackSide, depthWrite: false, depthTest: false, uniforms: { t: U.t, M:", "side: THREE.BackSide, depthWrite: false, uniforms: { t: U.t, M:")
rep("gl_Position = projectionMatrix*vec4(mat3(viewMatrix)*position, 1.); }', fragmentShader: `varying vec3 d; uniform float t;", "gl_Position = projectionMatrix*vec4(mat3(viewMatrix)*position, 1.); gl_Position.z = gl_Position.w*.99999; }', fragmentShader: `varying vec3 d; uniform float t;")
rep("m.frustumCulled = false; skyScene.add(m); }", "m.frustumCulled = false; m.renderOrder = 900; SKY = m; scene.add(m); } // behind everything, so it is drawn after all solid things and before the glowing ones")
rep("scene = new THREE.Scene(), skyScene = new THREE.Scene();", "scene = new THREE.Scene(); let SKY = null;")
rep("renderer.clear(); renderer.render(skyScene, camera); renderer.render(scene, camera); };", "renderer.clear(); renderer.render(scene, camera); };")
rep("const keep = new Set([HEMI, moon, moon.target, W.group]);", "const keep = new Set([HEMI, moon, moon.target, W.group, SKY]);")

# ---- 2. moon shadows: four looks instead of sixteen, the same picture
i = s.index("  // moon shadows: the same sixteen looks as before, weighed so that the edge has no teeth\n"); j = s.index("\n}\n", i); s = s[:i].rstrip('\n') + s[j:]
rep("scene.add(moon, moon.target);", """scene.add(moon, moon.target);
/* Moon shadows. The graphics chip itself compares and mixes the points of the shadow picture, so four looks give what sixteen gave before.
   Nothing is looked up where a surface turns its back to the moon, nor indoors, where the moon does not shine. */
{ const C = THREE.ShaderChunk, z = new THREE.DepthTexture(2048, 2048); z.compareFunction = THREE.LessEqualCompare; z.minFilter = z.magFilter = THREE.LinearFilter; z.clone = () => z; THREE.ShaderLib.lambert.uniforms.uShade = { value: z };
  C.shadowmap_pars_fragment = `#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
  uniform highp sampler2DShadow uShade; varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
  struct DirectionalLightShadow { float shadowBias; float shadowNormalBias; float shadowRadius; vec2 shadowMapSize; };
  uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
  float moonAt(vec3 q, vec2 n){
    if (max(abs(q.x - .5), abs(q.y - .5)) > .5 || q.z > 1.) return 1.; vec2 p = q.xy*n + .5, f = fract(p), k = p - f;
    ${COMIC ? 'vec2 g = 1. - f, w1 = (4. - 6.*f*f + 3.*f*f*f)/6., w3 = f*f*f/6., a = g*g*g/6. + w1, b = 1. - a, s = (k - 1.5 + w1/a)/n, t = (k + .5 + w3/b)/n; // weighed so that the edge has no teeth' : 'vec2 a = (2. - f)/3., b = (1. + f)/3., s = (k - 1.5 + 1./(2. - f))/n, t = (k + .5 + f/(1. + f))/n;'}
    return a.y*(a.x*textureLod(uShade, vec3(s, q.z), 0.) + b.x*textureLod(uShade, vec3(t.x, s.y, q.z), 0.)) + b.y*(a.x*textureLod(uShade, vec3(s.x, t.y, q.z), 0.) + b.x*textureLod(uShade, vec3(t, q.z), 0.)); }
#endif`;
  const old = 'directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;';
  if (!C.lights_fragment_begin.includes(old)) throw new Error('shadow code'); C.lights_fragment_begin = C.lights_fragment_begin.replace(old, 'if (receiveShadow && directLight.color.r > 0. && dot(geometryNormal, directLight.direction) > 0.) directLight.color *= moonAt(vDirectionalShadowCoord[ i ].xyz + vec3(0., 0., directionalLightShadow.shadowBias), directionalLightShadow.shadowMapSize);');
  const m = moon.shadow.map = new THREE.WebGLRenderTarget(2048, 2048, { depthTexture: z }), gl = renderer.getContext(); moon.shadow.camera.updateProjectionMatrix(); renderer.setRenderTarget(m); // only the depth is kept: no colour is written, and its memory is given back
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, null, 0); gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); renderer.clear(); renderer.setRenderTarget(null); gl.deleteTexture(renderer.properties.get(m.texture).__webglTexture); renderer.resetState(); }""")

# ---- 3. people: only who can be seen is drawn, and only shadows that can be seen
rep("const d = o.near ? 0 : Math.hypot(e.p.x - camera.position.x, e.p.z - camera.position.z), K = P.lod[d < (level > 2 ? 7 : 12.5) ? 0 : 1]; if (K.n >= K.max) return; const s = P.sex, z = e.k === 'z', v = Math.min(e.run * 6, 9), T = U.t.value + e.seed * 20, i = K.n++ * 4, [A, F, Gx, Tt] = K.a; let a, b, m;",
    "const s = P.sex, z = e.k === 'z', v = Math.min(e.run * 6, 9), T = U.t.value + e.seed * 20; let a, b, m;")
i = s.index("  A.array[i] = e.p.x; A.array[i + 1] = e.p.y; A.array[i + 2] = e.p.z; A.array[i + 3] = e.yaw; F.array[i] = a;"); j = s.index("\n}\n", i)
s = s[:i] + """  const w4 = CROWD[crowdN] ||= { P: null, near: 0, v: new Float32Array(16) }, V = w4.v, c = e.tint || WHITE; crowdN++; w4.P = P; w4.near = !!o.near; V[0] = e.p.x; V[1] = e.p.y; V[2] = e.p.z; V[3] = e.yaw; V[4] = a; V[5] = b; V[6] = m; V[7] = ac || a; V[8] = full > .004 ? 2 + Math.min(1, full) : e.aw < .02 ? 0 : e.aw; V[9] = e.flash; V[10] = e.sc; V[11] = e.fall > 0 ? 0 : clamp(e.run + (o.air || 0), 0, 1.5); V[12] = c[0]; V[13] = c[1]; V[14] = c[2]; V[15] = e.fall > 0 ? e.seed : e.tilt ?? e.seed;""" + s[j:]
i = s.index("const peopleReset = () => {"); j = s.index("\n", i)
s = s[:i] + """/* Everybody of this picture waits in CROWD. When the camera stands, crowd() sorts them: near or far copy for those in the picture, and a
   light copy for the shadow of those whose shadow falls into the picture. */
const CROWD = [], VIEW = new THREE.Frustum(), VIEWM = new THREE.Matrix4(), BALL = new THREE.Sphere(); let crowdN = 0;
const peopleReset = () => { crowdN = 0; }, lineUp = (K, v) => { if (K.n >= K.max) return; const i = K.n++ * 4; for (let q = 0; q < 4; q++) { const A = K.a[q].array; A[i] = v[q * 4]; A[i + 1] = v[q * 4 + 1]; A[i + 2] = v[q * 4 + 2]; A[i + 3] = v[q * 4 + 3]; } };
function crowd() {
  const c = camera.position, o = moon.target.position, D = MOON_DIR, near = level > 2 ? 7 : 12.5, fl = Math.hypot(D.x, D.z), rx = D.z / fl, rz = -D.x / fl, ux = D.y * rz, uy = D.z * rx - D.x * rz, uz = -D.y * rx, dark = moon.castShadow && !HO, C = BALL.center;
  camera.updateMatrixWorld(); VIEW.setFromProjectionMatrix(VIEWM.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse)); for (const k in PEOPLE) { const P = PEOPLE[k]; P.lod[0].n = P.lod[1].n = P.dark.n = 0; }
  for (let i = 0; i < crowdN; i++) { const { P, near: me, v } = CROWD[i], x = v[0], y = v[1], z = v[2], k = v[10]; C.set(x, y + .95 * k, z); BALL.radius = 2.4 * k; if (VIEW.intersectsSphere(BALL)) lineUp(P.lod[me || Math.hypot(x - c.x, z - c.z) < near ? 0 : 1], v);
    if (!dark) continue; const dx = x - o.x, dz = z - o.z; if (Math.abs(dx * rx + dz * rz) > 48 || Math.abs(dx * ux + y * uy + dz * uz) > 49) continue; // outside the shadow picture
    const l = (Math.max(y, 0) + 1.9 * k) / D.y / 2; C.set(x - D.x * l, y + 1.9 * k - D.y * l, z - D.z * l); BALL.radius = l + 1.4 * k; if (VIEW.intersectsSphere(BALL)) lineUp(P.dark, v); } // the way of the shadow from the head down to the street
  for (const k in PEOPLE) { const P = PEOPLE[k]; for (const l of [P.lod[0], P.lod[1], P.dark]) { l.g.instanceCount = l.n; l.m.visible = l.n > 0; if (l.n) for (const a of l.a) a.needsUpdate = true; } }
}""" + s[j:]
rep("drawDone(); peopleDone(); blobs.instanceCount", "drawDone(); blobs.instanceCount")
rep("max = id === 'me' ? 1 : /^vamp/.test(id) ? 18 : /^(hum|zom)/.test(id) ? 14 : 2; PEOPLE[id] = { sex: s, lod: [P.i0, P.i1].map(ix => { const g = new THREE.InstancedBufferGeometry();", "max = id === 'me' ? 1 : /^vamp/.test(id) ? 18 : /^(hum|zom)/.test(id) ? 14 : 2, body = (ix, dark) => { const g = new THREE.InstancedBufferGeometry();")
rep("g.setIndex(new THREE.BufferAttribute(Uint16Array.from(get(Uint16Array, ix)), 1)); const a = ['iP', 'iF', 'iG', 'iT'].map(", "g.setIndex(ix); const a = ['iP', 'iF', 'iG', 'iT'].map(")
rep("const m = new THREE.Mesh(g, mat); m.customDepthMaterial = mat.userData.d; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.visible = false; scene.add(m); return { g, m, a, max, n: 0 }; }) };",
    "const m = new THREE.Mesh(g, dark ? NOBODY : mat), L = { g, m, a, max, n: 0 }; if (dark) { m.customDepthMaterial = mat.userData.d; m.castShadow = true; m.onBeforeRender = () => { g.instanceCount = 0; }; m.onAfterRender = () => { g.instanceCount = L.n; }; } else m.receiveShadow = true; m.frustumCulled = false; m.visible = false; scene.add(m); return L; }, ix = [P.i0, P.i1].map(x => new THREE.BufferAttribute(Uint16Array.from(get(Uint16Array, x)), 1)); PEOPLE[id] = { sex: s, lod: ix.map(x => body(x)), dark: body(ix[1], true) };")
rep("let PBASE = null; // the first file", "const NOBODY = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }); // for things that only throw a shadow\nlet PBASE = null; // the first file")
rep("if (L.shadow && fN % L.shadow === 0) renderer.shadowMap.needsUpdate = true; }\n", "if (L.shadow && fN % L.shadow === 0) renderer.shadowMap.needsUpdate = true; } crowd();\n")
# ---- 4. surfaces: the noise comes out of a small prepared picture, and is only looked up where it is needed
rep("float h21(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x+p.y)*p.x*37.); } float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }",
    "float h21(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x+p.y)*p.x*37.); } float vn(vec2 p){ vec2 i = floor(p), f = p - i; return textureLod(uDice, (i + f*f*(3. - 2.*f) + .5)/256., 0.).r; }")
rep("uniform sampler2D uLm, uLd; uniform float uHalf,", "uniform sampler2D uLm, uLd, uDice; uniform float uHalf,")
rep("const LM = 1024;\n", """const LM = 1024;
const DICE = (() => { const n = 256, d = new Uint8Array(n * n), F = Math.fround, fr = x => x - Math.floor(x), A = F(.1031), B = F(.1130), C = F(33.33); // the dice of h21 (with the short numbers of a graphics chip), thrown once: looking them up costs a fraction of throwing them for every point
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { let x = fr(F((i < 128 ? i : i - n) * A)), y = fr(F((j < 128 ? j : j - n) * B)); const q = F(F(x * F(y + C)) + F(y * F(x + C))); x = F(x + q); y = F(y + q); d[j * n + i] = Math.round(fr(F(F(F(x + y) * x) * 37)) * 255); }
  const t = new THREE.DataTexture(d, n, n, THREE.RedFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return { value: t }; })();
""")
rep("Object.assign(sh.uniforms, { uLm: U.lm, uHalf: U.half,", "Object.assign(sh.uniforms, { uDice: DICE, uLm: U.lm, uHalf: U.half,")
rep("float sky = smoothstep(.12, .3, Q.y + (vn(vec2(atan(Q.x, Q.z)*9., 1.)) - .5)*.16);", "float sky = Q.y > .04 && Q.y < .38 ? smoothstep(.12, .3, Q.y + (vn(vec2(atan(Q.x, Q.z)*9., 1.)) - .5)*.16) : step(.2, Q.y);")
rep("vec3 g = normalize(mix(nW, N0 + (vec3(vn(vWP.xy*.9), vn(vWP.yz*.9 + 7.), vn(vWP.zx*.9 + 3.)) - .5)*.07, glassW)), Q = reflect(V, g); float fr = mix(.035, .07, glassW) + .85*pow(1. - max(dot(-V, g), 0.), 4.);",
    "vec3 g = nW; if (glassW > 0.) g = normalize(mix(nW, N0 + (vec3(vn(vWP.xy*.9), vn(vWP.yz*.9 + 7.), vn(vWP.zx*.9 + 3.)) - .5)*.07, glassW)); vec3 Q = reflect(V, g); float fr = 1. - max(dot(-V, g), 0.); fr *= fr; fr = mix(.035, .07, glassW) + .85*fr*fr;")
rep("float fr = .06 + .8*pow(1. - max(-V.y, 0.), 4.);", "float fr = 1. - max(-V.y, 0.); fr *= fr; fr = .06 + .8*fr*fr;")
# the sky: its clouds are made of the same dice
rep("uniform sampler2D mT; uniform float dn;", "uniform sampler2D mT, uDice; uniform float dn;")
rep("return fract((p.x+p.y)*p.x*37.); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); } float fb(", "return fract((p.x+p.y)*p.x*37.); } float n(vec2 p){ vec2 i = floor(p), f = p - i; return textureLod(uDice, (i + f*f*(3. - 2.*f) + .5)/256., 0.).r; } float fb(")
rep("mT: { value: MOON_T }, dn: U.dawn }", "mT: { value: MOON_T }, uDice: DICE, dn: U.dawn }")
rep("float k = smoothstep(.42, .78, fb(w))*smoothstep(.0, .2, v.y)${COMIC ? '*0.' : ''};", "float k = ${COMIC ? '0.' : 'smoothstep(.42, .78, fb(w))*smoothstep(.0, .2, v.y)'};")
# ---- 5. the loop rests when nothing moves, and the sound system goes to sleep
rep("const G = { mode: 'load', diff:", """/* What the game does right now. Every change wakes the loop (see frame): behind a card, in the pause and in the menus the picture stands,
   and then nothing is worked out at all. */
let MODE = 'load', asleep = false, still = 0, overS = 0;
const G = { get mode() { return MODE; }, set mode(v) { MODE = v; wake(); }, diff:""")
i = s.index("function frame(now) { requestAnimationFrame(frame);"); j = s.index("\n", i)
s = s[:i] + """// is this picture good enough to stay? menu and film cover it, behind a card it stands, and at the end only until everything lies still
const enough = () => MODE === 'menu' ? fN > 4 : MODE === 'cine' || MODE === 'pause' && still > 0 || MODE === 'talk' && still > 8 || MODE === 'over' && overS > 8;
function frame(now) {
  const held = window.__VAMP?.hold; if (!held && enough()) { asleep = true; lull(20); if (MODE === 'over') $('msg').classList.remove('on'); return; } requestAnimationFrame(frame); if (now - last < (COOL ? 30 : 9.5)) return; // never more than about 60 pictures a second on a quick screen (90 on one with 90)
  const real = (now - last) / 1000; last = now; if (held) return; overS = MODE === 'over' ? overS + real : 0; const dt = MODE === 'pause' ? 0 : Math.min(real, .1) * (overS > 6 ? Math.max(0, 8 - overS) / 2 : 1), n = Math.ceil(dt / .034); still++; /* after the end the night slows down and stands still */ for (let i = 0; i < n; i++) update(dt / n); show(dt); particles(dt); cameraStep(dt); render(); watch(real);
}
/* While somebody hunts or a film runs the screen stays on; behind menus, cards and in the pause the phone may switch it off as usual. */
let scrLock = null, scrWant = false;
async function screenOn(on) {
  if (on !== scrWant) { scrWant = on; try { window.VGApp?.screen?.(on); } catch {} } else if (!on || scrLock) return;
  if (!on) { scrLock?.release().catch(() => {}); scrLock = null; return; } if (!navigator.wakeLock || document.hidden) return;
  try { const l = await navigator.wakeLock.request('screen'); if (!scrWant || scrLock) { l.release(); return; } scrLock = l; l.addEventListener('release', () => { if (scrLock === l) scrLock = null; }); } catch {}
}
function wake() { still = 0; screenOn(MODE === 'play' || MODE === 'film' || MODE === 'cine'); unlull(); if (asleep) { asleep = false; last = performance.now() - 17; requestAnimationFrame(frame); } }""" + s[j:]
rep("ashU.value = renderer.domElement.height; } addEventListener('resize', resize);", "ashU.value = renderer.domElement.height; wake(); } addEventListener('resize', resize);")
# sound
rep("function audioInit() { if (AC || !soundOn) { AC?.resume?.(); return; }", """/* The sound system keeps a part of the phone awake, also when all is quiet. It sleeps at once when the page is covered, and softly after
   20 seconds on a screen without movement; the next touch wakes it. */
let hushT = 0; const lull = s => { clearTimeout(hushT); hushT = setTimeout(() => { if (AC?.state !== 'running' || !asleep || MODE === 'cine') return; const g = MG.gain, t = AC.currentTime; g.cancelScheduledValues(t); g.setValueAtTime(.75, t); g.linearRampToValueAtTime(.0001, t + 1.5); hushT = setTimeout(() => AC.suspend(), 1700); }, s * 1000); };
const unlull = () => { clearTimeout(hushT); if (!AC || !soundOn || document.hidden || MODE === 'pause') return; const g = MG.gain, t = AC.currentTime; g.cancelScheduledValues(t); g.setValueAtTime(Math.max(g.value, .0001), t); g.linearRampToValueAtTime(.75, t + .2); AC.resume?.(); };
for (const n of ['pointerdown', 'keydown']) addEventListener(n, () => { if (asleep) { unlull(); lull(20); } }, true);
document.addEventListener('visibilitychange', () => { if (document.hidden) { clearTimeout(hushT); AC?.suspend?.(); } else { wake(); if (asleep) lull(20); } });
function audioInit() { if (AC || !soundOn) { unlull(); return; }""")
rep("if (AC && soundOn) { AC.resume?.(); q = await", "if (AC && soundOn) { unlull(); q = await")
rep("if (soundOn) { audioInit(); AC?.resume?.(); } else AC?.suspend?.(); });", "if (soundOn) { audioInit(); if (asleep) lull(20); } else AC?.suspend?.(); });")

# ---- 6. automatic quality: a chip that only just manages is a chip at full heat
i = s.index("let wT = 0, wN = 0, calm = 0, lift = 0, warm = 0; function watch(real) {"); j = s.index("\n", i)
s = s[:i] + """let wT = 0, wN = 0, calm = 0, lift = 0, warm = 0, late = 0; const RT = [];
function watch(real) {
  if (gfx === 'high' && !COOL || G.mode !== 'play' || real > .5) return; warm += real; if (warm < 2.5) return; wT += real; RT[wN++] = real; if (wT < 1.6) return; const f = wN / wT, T = RT.slice(0, wN).sort((a, b) => a - b), beat = T[wN >> 2], miss = T.filter(t => t > beat * 1.5).length / wN; wT = wN = 0;
  const to = l => { level = l; applyLevel(); store.set(COOL ? 'coolLevel' : 'gfxLevel', l); warm = 1; }; if (COOL) { if (f < 25 && level < 4) to(level + 1); return; }
  // every tenth picture comes too late, three times running: the chip works at its limit, which is where a phone gets hot. One step simpler, and it has room again. (A screen that is slower by itself misses nothing.)
  late = miss > .1 && f < 56 ? late + 1 : 0;
  if (f < 44 && !(f > 28.5 && f < 31 && level >= 3) && level < 4 || late > 2 && level < 3) { calm = -8 - lift * 14; to(Math.min(level + (f < 24 && level < 3 ? 2 : 1), 4)); late = 0; }
  else if (f > 57 && gfx !== 'low' && level > (isTouch ? 1 : 0) && ++calm > 9) { calm = 0; lift++; to(level - 1); }
}""" + s[j:]

# ---- 7. things that never move are not placed anew for every picture
rep("scene.fog = new THREE.FogExp2(FOG, .0118);", "scene.fog = new THREE.FogExp2(FOG, .0118); scene.matrixAutoUpdate = false; const fixed = m => { m.matrixAutoUpdate = false; return m; }; // fixed: never moves, so its place is not worked out again for every picture")
rep("const g = new THREE.Group(), u = g.userData = { x, z, q: [], key: 0 }, M = B.build(x, z)", "const g = fixed(new THREE.Group()), u = g.userData = { x, z, q: [], key: 0 }, M = B.build(x, z)")
rep("const m = new THREE.Mesh(g, dark ? NOBODY : mat), L = { g, m, a, max, n: 0 };", "const m = fixed(new THREE.Mesh(g, dark ? NOBODY : mat)), L = { g, m, a, max, n: 0 };")
rep("g.instanceCount = 0; const m = new THREE.Mesh(g, mat); m.frustumCulled = false; m.visible = false; scene.add(m); return { g, m, a, max, n: 0 }; };", "g.instanceCount = 0; const m = fixed(new THREE.Mesh(g, mat)); m.frustumCulled = false; m.visible = false; scene.add(m); return { g, m, a, max, n: 0 }; };")
rep("function kind(name, body, max) { const g = body.build(max), m = new THREE.Mesh(g, matBody);", "function kind(name, body, max) { const g = body.build(max), m = fixed(new THREE.Mesh(g, matBody));")

# ---- 8. the files on the phone: store.js
rep('<script src="app.js" data-apk="HungryVampire"></script>', '<script src="store.js"></script>\n<script src="app.js" data-apk="HungryVampire"></script>')
rep("if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js').catch(() => {});\n", "")
rep(".catch(() => {}).then(() => { PBASE = null; });", ".catch(() => {}).then(() => { PBASE = null; VGStore.keep('hungry', COMIC ? 'hungry-comic' : 'hungry-real'); });")
rep("""seg('segY', COMIC ? 'comic' : 'real', v => { store.set('style', v); location.reload(); });""", """seg('segY', COMIC ? 'comic' : 'real', async v => {
  // without the internet a style can only be chosen when its files are on this phone
  if (!navigator.onLine && !window.VGApp && window.caches && !await caches.match(`vampire-city-${v}.bin`)) { $('styTxt').hidden = false; $('styTxt').textContent = `The ${v === 'comic' ? 'comic' : 'realistic'} style is not on this phone yet. It needs the internet once.`; for (const b of $('segY').children) { const on = (b.dataset.v === 'comic') === COMIC; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); } return; }
  store.set('style', v); location.reload();
});""")
rep("""<button data-v="comic">Comic</button></div></div>\n""", """<button data-v="comic">Comic</button></div></div>\n  <p id="styTxt" role="status" style="margin:0;font-size:.85em;opacity:.75" hidden></p>\n""")
import re; s, n = re.subn(r"APP_VERSION = '(\d+)'", lambda m: f"APP_VERSION = '{int(m[1]) + 1}'", s); assert n == 1
open(S + '/eco/new/vampire.html', 'w', encoding='utf-8').write(s); print('ok', len(s))
