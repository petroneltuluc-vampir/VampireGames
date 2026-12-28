# builds the frugal flight.html out of version 1.109 (racing 1.104); every place must be found exactly once
import os, sys
S = os.environ['S']; s = open(S + '/eco/old/flight.html', encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit(f'found {c} times instead of {n}: {a[:120]!r}')
    s = s.replace(a, b)

# ---- 1. the sky comes last: it is only worked out where nothing stands in front of it
rep("""const skyScene = new THREE.Scene(); // sky dome, planet and moons: drawn first, then the world on top
skyScene.background = FOG;
""", """// Sky dome, planet and moons lie behind everything (at the far end of the depth) and come after all solid things: so they are only worked
// out where they can be seen. SKY_AT puts a material there.
const SKY_Z = 'gl_Position.z = gl_Position.w*0.99999;', skyMat = (m, more) => { m.depthWrite = false; m.fog = false; m.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\\n' + SKY_Z); more?.(sh); }; const id = 'sky' + (more ? ++skyMat.n : 0); m.customProgramCacheKey = () => id; return m; }; skyMat.n = 0;
""")
rep("const sky = new THREE.Mesh(g, m); sky.frustumCulled = false; sky.renderOrder = -1;\n  skyScene.add(sky);", "const sky = new THREE.Mesh(g, m); sky.frustumCulled = false; sky.renderOrder = 900;\n  scene.add(sky);")
rep("// ---------------------------------------------------------------- alien sky: a ringed planet and two moons\nconst SKY_OBJECTS = new THREE.Group();",
    "// ---------------------------------------------------------------- alien sky: a ringed planet and two moons\nconst SKY_OBJECTS = new THREE.Group(); scene.add(SKY_OBJECTS);\n// their own sunlight: a warm sun and a violet glow, in the flat steps of celStep\nconst skyLit = (map, glow) => skyMat(new THREE.MeshBasicMaterial({ map }), sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\\nvarying vec3 vSN;').replace('#include <begin_vertex>', '#include <begin_vertex>\\nvSN = mat3(modelMatrix)*normal;'); const c = (h, k) => { const q = new THREE.Color(h); return `vec3(${[q.r, q.g, q.b].map(v => (v * k).toFixed(5))})`; };\n  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\\nvarying vec3 vSN;\\nfloat celStep(float d){ float w = max(fwidth(d), .004); return smoothstep(.14 - w, .14 + w, d)*.74 + smoothstep(.66 - w, .66 + w, d)*.26; }').replace('#include <opaque_fragment>', `outgoingLight = diffuseColor.rgb*RECIPROCAL_PI*(${c('#ffe2b8', 2.6)}*celStep(dot(normalize(vSN), vec3(${SUN_DIR.toArray().map(v => v.toFixed(5))}))) + ${c('#a0a0e8', 1.1)}) + ${c(glow, 1)};\\n#include <opaque_fragment>`); });")
rep("new THREE.MeshLambertMaterial({ map: planetTex, fog: false, emissive: new THREE.Color('#2a2a6a') }));\n  ball.rotation.z = .35; planet.add(ball);", "skyLit(planetTex, '#2a2a6a'));\n  ball.rotation.z = .35; ball.renderOrder = 902; planet.add(ball);")
rep("const ring = new THREE.Mesh(new THREE.RingGeometry(80, 137, 128, 1), new THREE.MeshBasicMaterial({ map: ringTex, transparent: true, side: THREE.DoubleSide, fog: false, depthWrite: false, toneMapped: false, opacity: .95 }));",
    "const PC = new THREE.Vector3(.36, .15, -.92).normalize().multiplyScalar(230); // the far half of the ring is hidden behind the planet\n  const ring = new THREE.Mesh(new THREE.RingGeometry(80, 137, 128, 1), skyMat(new THREE.MeshBasicMaterial({ map: ringTex, transparent: true, side: THREE.DoubleSide, toneMapped: false, opacity: .95 }), sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\\nvarying vec3 vSP;').replace('#include <begin_vertex>', '#include <begin_vertex>\\nvSP = (modelMatrix*vec4(position, 1.)).xyz - cameraPosition;');\n    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\\nvarying vec3 vSP;').replace('#include <map_fragment>', `{ vec3 b = vec3(${PC.toArray().map(v => v.toFixed(4))}); float l = length(vSP), q = dot(vSP/l, b), h = q*q - dot(b, b) + 3600.; if (h > 0. && q - sqrt(h) < l) discard; }\\n#include <map_fragment>`); })); ring.renderOrder = -900;")
rep("planet.position.copy(new THREE.Vector3(.36, .15, -.92).normalize().multiplyScalar(230));", "planet.position.copy(PC);")
rep("new THREE.MeshLambertMaterial({ map: moonTex, fog: false, emissive: new THREE.Color('#2a3440') }));\n", "skyLit(moonTex, '#2a3440')); mo.renderOrder = 901;\n")
rep("""  skyScene.add(SKY_OBJECTS);
  const skySun = new THREE.DirectionalLight('#ffe2b8', 2.6); skySun.position.copy(SUN_DIR); skyScene.add(skySun, new THREE.AmbientLight('#a0a0e8', 1.1));
""", "")
rep("const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide, fog: false })); m.frustumCulled = false; CITY.add(m);", "const m = new THREE.Mesh(g, skyMat(new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide }))); m.renderOrder = 902; m.frustumCulled = false; CITY.add(m); // built from the farthest row to the nearest, so later things cover earlier ones")
rep("new THREE.MeshBasicMaterial({ map: st, transparent: true, opacity: .6, fog: false, depthWrite: false, side: THREE.DoubleSide }));", "skyMat(new THREE.MeshBasicMaterial({ map: st, transparent: true, opacity: .6, side: THREE.DoubleSide }))); p.renderOrder = -900;")
rep("SKY_OBJECTS.add(CITY); skyScene.add(SKY_OBJECTS);", "SKY_OBJECTS.add(CITY);")
rep("const world = () => { renderer.clear(); renderer.render(skyScene, camera); renderer.clearDepth(); renderer.render(scene, camera); };", "const world = () => { renderer.clear(); renderer.render(scene, camera); };")

# ---- 2. shadows: four looks instead of sixteen, the same picture
i = s.index("THREE.ShaderChunk.shadowmap_pars_fragment = THREE.ShaderChunk.shadowmap_pars_fragment.replace('return shadow;'"); j = s.index("\n", i)
s = s[:i] + s[j+1:]
rep("scene.add(sun, sun.target);\n", """scene.add(sun, sun.target);
/* Shadows. The graphics chip itself compares and mixes the points of the shadow picture, so four looks give what sixteen gave before.
   Nothing is looked up where a surface turns its back to the sun. */
{ const C = THREE.ShaderChunk, z = new THREE.DepthTexture(2048, 2048); z.compareFunction = THREE.LessEqualCompare; z.minFilter = z.magFilter = THREE.LinearFilter; z.clone = () => z; for (const k of ['lambert', 'phong']) THREE.ShaderLib[k].uniforms.uShade = { value: z };
  C.shadowmap_pars_fragment = `#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
  uniform highp sampler2DShadow uShade; varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
  struct DirectionalLightShadow { float shadowBias; float shadowNormalBias; float shadowRadius; vec2 shadowMapSize; };
  uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
  float sunAt(vec3 q, vec2 n){ vec2 e = abs(q.xy - .5)*2.; float rim = max(e.x, e.y); if (rim > .98 || q.z > 1.) return 1.; // shadows fade out softly where the shadow map ends
    vec2 p = q.xy*n + .5, f = fract(p), k = p - f, a = (2. - f)/3., b = (1. + f)/3., s = (k - 1.5 + 1./(2. - f))/n, t = (k + .5 + f/(1. + f))/n;
    float v = a.y*(a.x*textureLod(uShade, vec3(s, q.z), 0.) + b.x*textureLod(uShade, vec3(t.x, s.y, q.z), 0.)) + b.y*(a.x*textureLod(uShade, vec3(s.x, t.y, q.z), 0.) + b.x*textureLod(uShade, vec3(t, q.z), 0.));
    return mix(smoothstep(.36, .64, v), 1., smoothstep(.7, .98, rim)); }
#endif`;
  const old = 'directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;';
  if (!C.lights_fragment_begin.includes(old)) throw new Error('shadow code'); C.lights_fragment_begin = C.lights_fragment_begin.replace(old, 'if (receiveShadow && dot(geometryNormal, directLight.direction) > 0.) directLight.color *= sunAt(vDirectionalShadowCoord[ i ].xyz + vec3(0., 0., directionalLightShadow.shadowBias), directionalLightShadow.shadowMapSize);');
  const m = sun.shadow.map = new THREE.WebGLRenderTarget(2048, 2048, { depthTexture: z }), gl = renderer.getContext(); SC.updateProjectionMatrix(); renderer.setRenderTarget(m); // only the depth is kept: no colour is written, and its memory is given back
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, null, 0); gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); renderer.clear(); renderer.setRenderTarget(null); gl.deleteTexture(renderer.properties.get(m.texture).__webglTexture); renderer.resetState(); }
""")
# ---- 3. the loop rests when nothing is to be seen or nothing moves; screen, sound and sensors are only on while somebody plays
rep("const NO_END = 99, CTFLAPS =", """/* When nothing moves, nothing is worked out: the loop sleeps in the menus and in the pause. Every change of S.state wakes it.
   PLAY: the states in which somebody is flying. Only then the tilt sensor runs and the screen is kept on. */
let asleep = false, shown = 0, restS = 0, drawn = 0; // pictures and seconds since it woke up, pictures since the start
const PLAY = ['count', 'fly', 'crash'], playing = () => PLAY.includes(S.state);
{ let v = S.state; Object.defineProperty(S, 'state', { enumerable: true, get: () => v, set: n => { v = n; wake(); } }); }
function wake() { restS = shown = 0; const on = playing(); sense(on); screenOn(on || !!NET.role); hush(on); if (asleep) { asleep = false; last = performance.now() - 17; requestAnimationFrame(frame); } }
let scrLock = null, scrWant = false, scrT = 0; // a race is steered by tilting: without a touch the phone would switch its screen off. In a room the screen stays on too (a sleeping phone would leave it), but not for hours
async function screenOn(on) {
  clearTimeout(scrT); if (on && !playing()) scrT = setTimeout(() => { if (!playing()) screenOn(false); }, 600000);
  if (on !== scrWant) { scrWant = on; try { window.VGApp?.screen?.(on); } catch {} } else if (!on || scrLock) return;
  if (!on) { scrLock?.release().catch(() => {}); scrLock = null; return; } if (!navigator.wakeLock || document.hidden) return;
  try { const l = await navigator.wakeLock.request('screen'); if (!scrWant || scrLock) { l.release(); return; } scrLock = l; l.addEventListener('release', () => { if (scrLock === l) scrLock = null; }); } catch {}
}
const NO_END = 99, CTFLAPS =""")
rep("""window.addEventListener('deviceorientation', e => {
  if (e.beta == null || e.gamma == null) return;
  IN.up = upFromOrientation(e.beta, e.gamma); IN.tiltOK = true; IN.lastTilt = performance.now();
  if (IN.mode === 'touch' && isTouch && !IN.noTilt) IN.mode = 'tilt';
});
""", """const tilted = e => {
  if (e.beta == null || e.gamma == null) return;
  IN.up = upFromOrientation(e.beta, e.gamma); IN.tiltOK = true; IN.lastTilt = performance.now();
  if (IN.mode === 'touch' && isTouch && !IN.noTilt) IN.mode = 'tilt';
};
let sensing = false; function sense(on) { if (!isTouch || on === sensing) return; sensing = on; if (on) addEventListener('deviceorientation', tilted); else { removeEventListener('deviceorientation', tilted); IN.up = IN.neutral = null; } } // after a pause, the way the phone is held then counts as straight
""")
rep("async function prepareControls() {\n  if (isTouch && IN.mode !== 'mouse') {\n    const ok = await askMotion();", "async function prepareControls() {\n  if (isTouch && IN.mode !== 'mouse') {\n    const ok = await askMotion(); sense(true); setTimeout(() => sense(playing()), 6000);")
rep("$('tiltDot').firstElementChild.style.left = (50 + clamp(r / full, -1, 1) * 50) + '%';", "tiltMark(clamp(r / full, -1, 1));")
rep("$('tiltDot').firstElementChild.style.left = (50 + st * 50) + '%';", "tiltMark(st);")
rep("function readInput(dt) {\n", "const tiltMark = k => { const x = Math.round(k * 60); if (tiltMark.x !== x) $('tiltDot').firstElementChild.style.transform = `translateX(${tiltMark.x = x}px)`; };\nfunction readInput(dt) {\n")
# sound
rep("function audioInit() {\n  if (AU.ctx || !AU.on) return;", """// The sound system keeps a part of the phone awake even when all is quiet: outside a race it sleeps soon after the last tone.
function hush(tone) {
  clearTimeout(AU.nap); const C = AU.ctx; if (!C) return; if (!AU.on || document.hidden) { C.suspend?.(); return; }
  if (tone && C.state !== 'running') C.resume?.(); if (!playing()) AU.nap = setTimeout(() => { if (!playing()) C.suspend?.(); }, 2500);
}
function audioInit() {
  if (AU.ctx || !AU.on) return;""")
rep("function audioUpdate(v, active) {\n  if (!AU.ctx) return;", "function audioUpdate(v, active) {\n  if (!AU.ctx || AU.ctx.state !== 'running') return;")
rep("  s.connect(bp); bp.connect(g); g.connect(AU.master); s.start(t, Math.random()); s.stop(t + dur + .05);\n", "  s.connect(bp); bp.connect(g); g.connect(AU.master); s.start(t, Math.random()); s.stop(t + dur + .05); if (!playing()) hush(true);\n")
rep("  o.connect(g); g.connect(AU.master); o.start(t); o.stop(t + dur + .05);\n}", "  o.connect(g); g.connect(AU.master); o.start(t); o.stop(t + dur + .05); if (!playing()) hush(true);\n}")
rep("if (AU.ctx) AU.master.gain.value = AU.on ? .7 : 0;", "if (AU.ctx) AU.master.gain.value = AU.on ? .7 : 0; hush();")
rep("audioInit(); if (AU.ctx && AU.ctx.state === 'suspended') AU.ctx.resume();", "audioInit(); hush(true);")
# the loop
i = s.index("let menuT = 0, drawn = 0; // seconds in the menu, pictures so far"); j = s.index("// frame-rate watch\n", i)
s = s[:i] + """let menuT = 0; // seconds in the menu
const shut = id => $(id).classList.contains('hide'), MEASURE = !COOL && gfx !== 'high' && store.get('gfxLevel') == null; // the first time here: how fast is this phone? Measured behind the menu
const allIn = () => CTF || RACE.list.every(r => r.me || r.gone || r.fin != null); // everybody has arrived
// Is this picture good enough to stay? The menu and the vehicle selection cover it. Behind the room screens and the results the world glides on for a while and comes to a rest.
const RESTS = 7, enough = () => S.state === 'menu' ? shut('menu') && shut('garage') ? restS > RESTS : drawn > 3 && !(MEASURE && menuT < 9) : S.state === 'paused' ? shown > 0 && !NET.role : S.state === 'done' && restS > RESTS && allIn();
function frame(now) {
  const held = window.__FLIGHT?.hold; if (!held && enough()) { asleep = true; if (MEASURE && menuT) store.set('gfxLevel', level); return; }
  const quiet = S.state === 'done' && restS > RESTS; // the results stand, only the others are still on their way: no pictures, ten steps a second
  if (quiet) setTimeout(() => frame(performance.now()), 100); else requestAnimationFrame(frame);
  if (now - last < (COOL ? 30 : 9.5)) return; // never more than about 60 pictures a second on a quick screen (90 on one with 90)
  const real = (now - last) / 1000; last = now; if (held || real <= 0) return;
  const menu = S.state === 'menu', glide = (menu || S.state === 'done') && !(menu && !shut('menu')); if (glide) restS += Math.min(real, .5); if (menu) menuT += Math.min(real, .5);
  const dt = Math.min(real, .25) * (glide && !quiet && !NET.role ? clamp((RESTS - restS) / 2, .001, 1) : 1);
  if (menu) {
    // slow fly-by behind the menu
    if (CTF) menuFlight(dt); else {
    S.t += dt; const i = Math.floor((S.t * 9) % (LOOP - 20)); placeAt(i, 9); S.v = 9; }
    hover(dt, 9);
  } else {
    const n = Math.ceil(dt / MAX_STEP), h = dt / n;
    for (let k = 0; k < n; k++) {
      if (S.state !== 'paused' || NET.role) { step(h); if (RACE.on) racersStep(h, now); }
    }
  }
  if (quiet) return;
  drawn++; shown++;
  visuals(dt, now);
  racersDraw(dt, now);
  audioUpdate(S.v, playing());
  renderAll();
  if (playing() || menu && MEASURE) watchSpeed(real);
}
addEventListener('click', () => { if (S.state === 'menu') wake(); }); // another screen may be open now
""" + s[j:]
rep("addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); setResolution(); });", "addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); setResolution(); wake(); });")
rep("if (document.hidden && !NET.role && (S.state === 'fly' || S.state === 'count')) togglePause(); });", "if (document.hidden && !NET.role && (S.state === 'fly' || S.state === 'count')) togglePause(); if (document.hidden) hush(); else wake(); });")
rep("$(back).classList.remove('hide'); if (!then) setMyVehicle(ME); then?.();", "$(back).classList.remove('hide'); if (!then) { setMyVehicle(ME); drawn = 1; wake(); } then?.(); // a few pictures behind the menu, so the new vehicle is ready when the race begins")
rep("  $('roomEntry').classList.remove('hide');\n", "  $('roomEntry').classList.remove('hide'); wake();\n")
rep("  $('lobby').classList.remove('hide'); $('lErr').textContent = ''; renderLobby();", "  $('lobby').classList.remove('hide'); wake(); $('lErr').textContent = ''; renderLobby();")
# automatic quality
rep("const FPS = { t: 0, n: 0,", "const FPS = { late: 0, all: [], t: 0, n: 0,")
rep("  if (document.hidden || real > 1) { FPS.t = FPS.n = 0; FPS.skip = 1; return; }     // tab was away", "  if (document.hidden || real > 1) { FPS.t = FPS.n = 0; FPS.skip = 1; return; }     // tab was away")
rep("  FPS.t += real; FPS.n++;\n", "  FPS.t += real; FPS.all[FPS.n++] = real;\n")
rep("  const fps = FPS.now = FPS.n / FPS.t; FPS.t = FPS.n = 0;\n", """  const T = FPS.all.slice(0, FPS.n).sort((a, b) => a - b), beat = T[FPS.n >> 2], miss = T.filter(t => t > beat * 1.5).length / FPS.n;
  const fps = FPS.now = FPS.n / FPS.t; FPS.t = FPS.n = 0;
  // every tenth picture too late, four times running: the chip works at its limit, which is where a phone gets hot. One step simpler, and it has room again. (A screen that is slower by itself misses nothing.)
  FPS.late = miss > .1 && fps < 56 ? FPS.late + 1 : 0;
""")
rep("  FPS.before = 0;\n  if (fps < (level > 2 ? 36 : level > 1 ? 42 : 48)", "  FPS.before = 0;\n  if (FPS.late > 3 && level < 3 && !FPS.locked) { FPS.late = 0; FPS.floor = level + 1; go(level + 1); return; }\n  if (fps < (level > 2 ? 36 : level > 1 ? 42 : 48)")
rep("} else if (fps > 57 && level > Math.max(FPS.floor, gfx === 'low' ? 2 : 0)) {", "} else if (fps > 57 && level > Math.max(FPS.floor, gfx === 'low' ? 2 : BEST)) {")
rep("level = Math.min(LEVELS.length - 1, Math.max(0, level | 0));\n", "const BEST = isTouch && gfx === 'auto' ? 1 : 0; // on the small screen of a phone the last step can hardly be seen, but it costs warmth: only with \"High\"\nlevel = Math.min(LEVELS.length - 1, Math.max(BEST, level | 0));\n")

# ---- 4. the display is only written where something has changed
rep("function visuals(dt, now) {\n", "const PUT = {}, put = (id, t) => { if (PUT[id] !== t) $(id).textContent = PUT[id] = t; };\nfunction visuals(dt, now) {\n")
rep("    $('tTime').textContent = fmt(S.t + S.penalty);\n    $('tSpeed').textContent = Math.round(S.v * 3.6);\n    $('tLap').textContent = LAPS > 1 ? 'Lap ' + (lapOf(S.idx) + 1) + ' of ' + LAPS : '';\n    $('tGates').textContent = 'Gate '", "    if (now - (PUT.at || 0) > 48 || now < PUT.at) { PUT.at = now; put('tTime', fmt(S.t + S.penalty)); put('tSpeed', '' + Math.round(S.v * 3.6)); } // the numbers of the clock: 20 times a second\n    if (!CTF) put('tLap', LAPS > 1 ? 'Lap ' + (lapOf(S.idx) + 1) + ' of ' + LAPS : '');\n    if (!CTF) put('tGates', 'Gate '")
rep("(S.crashes ? ' · ' + S.crashes + ' crash' + (S.crashes > 1 ? 'es' : '') : '');\n    $('tPlace').textContent = RACE.on && RACE.list.length > 1 ? placeText(myPlace(), RACE.list.length) : '';", "(S.crashes ? ' · ' + S.crashes + ' crash' + (S.crashes > 1 ? 'es' : '') : ''));\n    if (!CTF) put('tPlace', RACE.on && RACE.list.length > 1 ? placeText(myPlace(), RACE.list.length) : '');")
rep("    $('prog').firstElementChild.style.width = (clamp(S.idx / FINISH_I, 0, 1) * 100).toFixed(1) + '%';", "    { const w = (clamp(S.idx / FINISH_I, 0, 1) * 100).toFixed(1); if (PUT.prog !== w) $('prog').firstElementChild.style.width = (PUT.prog = w) + '%'; }")
rep("    $('arrow').style.transform = 'rotate(' + (-ang * 180 / Math.PI) + 'deg)';\n", "    turnArrow(-ang);\n")
rep("// ---------------------------------------------------------------- loop, FPS watch\n", "function turnArrow(a) { const g = Math.round(a * 180 / Math.PI); if (PUT.arrow !== g) $('arrow').style.transform = 'rotate(' + (PUT.arrow = g) + 'deg)'; }\n// ---------------------------------------------------------------- loop, FPS watch\n")
rep("  $('tLap').textContent = ENDLESS ? '' : LAPS === 1 ? 'The first flag wins' : 'First to ' + LAPS; $('tPlace').textContent = 'You fly for ' + TEAMS[my].name; $('tGates').textContent = ''; drawRadar(now);", "  put('tLap', ENDLESS ? '' : LAPS === 1 ? 'The first flag wins' : 'First to ' + LAPS); put('tPlace', 'You fly for ' + TEAMS[my].name); put('tGates', ''); if (now - (PUT.radar || 0) > 60 || now < PUT.radar) { PUT.radar = now; drawRadar(now); }")
rep("$('arrow').style.transform = 'rotate(' + (-(Math.atan2(wx - S.x, wz - S.z) - S.yaw) * 180 / Math.PI).toFixed(1) + 'deg)'; $('arrow').firstElementChild.setAttribute('fill', c);\n  if ($('aim').textContent !== s) { $('aim').textContent = s; $('aim').style.color = c; }", "turnArrow(-(Math.atan2(wx - S.x, wz - S.z) - S.yaw)); if (PUT.col !== c) { PUT.col = c; $('arrow').firstElementChild.setAttribute('fill', c); $('aim').style.color = c; }\n  put('aim', s);")
rep("const n = S.hits + ' shot down'; if ($('tItems').textContent !== n) $('tItems').textContent = n;", "put('tItems', S.hits + ' shot down');")

# ---- 5. clocks run only while they are needed
rep("setInterval(() => { if (RACE.on && !$('done').classList.contains('hide')) renderResults(); }, 700);", "let resT = 0; function resultsClock() { clearInterval(resT); resT = setInterval(() => { if (!RACE.on || $('done').classList.contains('hide')) return clearInterval(resT); renderResults(); if (allIn() && !NET.role) clearInterval(resT); }, 700); }")
rep("  if (CTF) $('dTitle').textContent = CT.title; else if (RACE.list.length > 1)", "  resultsClock(); if (CTF) $('dTitle').textContent = CT.title; else if (RACE.list.length > 1)")
rep("""// a few times a second: where am I (and, on the host, where are the computer players)
setInterval(() => {
  if (!NET.role || !RACE.on || !NET.mq) return;
  if (S.state === 'fly' || S.state === 'crash' || S.state === 'done' || S.state === 'count') {""", """// a few times a second: where am I (and, on the host, where are the computer players). Who has arrived says it once a second.
let netT = [], netN = 0; function netClocks(on) { netT.forEach(clearInterval); netT = on ? [setInterval(tellPlace, 125), setInterval(keepAlive, 4000)] : []; }
function tellPlace() {
  if (!NET.role || !RACE.on || !NET.mq) return; netN++;
  if (S.state === 'fly' || S.state === 'crash' || S.state === 'done' && (restS < 4 || netN % 8 === 0) || S.state === 'count') {""")
rep("""  if (NET.role === 'host') {
    const bots = RACE.list.filter(r => r.bot).map(r =>""", """  if (NET.role === 'host' && (!(S.state === 'done' && restS > 4 && allIn()) || netN % 8 === 0)) {
    const bots = RACE.list.filter(r => r.bot).map(r =>""")
rep("""}, 125);
// keep-alive, and noticing when someone (or the host) is gone
setInterval(() => {
""", """}
// keep-alive, and noticing when someone (or the host) is gone
function keepAlive() {
""")
rep("""    if (changed) publishRoom();
  }
}, 4000);
""", """    if (changed) publishRoom();
  }
}
""")
rep("  NET.role = role; NET.room = room; NET.id = NET.id || rid(12);", "  netClocks(true); NET.role = role; NET.room = room; NET.id = NET.id || rid(12);")
rep("  NET.mq = null; NET.role = null; NET.info = null; NET.checking = false;\n", "  NET.mq = null; NET.role = null; NET.info = null; NET.checking = false; netClocks(false);\n")

# ---- 5b. the world stands still: its things are not placed anew for every picture
rep("let bike = FLEET.make(ME); scene.add(bike);\n", """/* The world stands still: where its things are is worked out once, here, and not anew for every picture. Only the things in "moves" do move. */
{ const moves = new Set([sun, sun.target, scene.userData.sky, SKY_OBJECTS, ...FLAGS.flatMap(f => [f.mesh, f.sign])]), still = o => { o.updateMatrix(); o.matrixAutoUpdate = false; };
  scene.matrixAutoUpdate = false; for (const o of [...scene.children, ...SKY_OBJECTS.children]) if (!moves.has(o)) o.traverse(still); }
let bike = FLEET.make(ME); scene.add(bike);
""")

# ---- the files on the phone: store.js
rep('<script src="app.js" data-apk="VampireRacing"></script>', '<script src="store.js"></script>\n<script src="app.js" data-apk="VampireRacing"></script>')
rep("if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {\n  navigator.serviceWorker.register('sw.js').catch(() => {});\n}\n", "VGStore.keep('racing');\n")
import re; s, n = re.subn(r"APP_VERSION = '(\d+)'", lambda m: f"APP_VERSION = '{int(m[1]) + 1}'", s); assert n == 1
open(S + '/eco/new/flight.html', 'w', encoding='utf-8').write(s); print('ok', len(s))
