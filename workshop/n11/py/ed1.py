p='/home/user/wizard-repo/vampire.html'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("const APP_VERSION = '27';","const APP_VERSION = '28';")
# the shelter: a model of its own, with the light of the lantern in the fourth channel of its picture
r("side: id === 'bat' ? THREE.DoubleSide : THREE.FrontSide }), bat = id === 'bat';","side: id === 'bat' ? THREE.DoubleSide : THREE.FrontSide }), bat = id === 'bat', camp = id === 'camp'; // the shelter: the fourth channel is the light of its lantern")
r("vec4 tx = texture2D(map, vMapUv${COMIC ? ', 2.' : ''}); float lamp = smoothstep(.84, .95, tx.a), gloss = min(tx.a*1.25, 1.)*(1. - lamp);","vec4 tx = texture2D(map, vMapUv${COMIC && !camp ? ', 2.' : ''}); ${camp ? 'float lamp = 0., gloss = 0.;' : 'float lamp = smoothstep(.84, .95, tx.a), gloss = min(tx.a*1.25, 1.)*(1. - lamp);'}")
r("${COMIC ? 'outgoingLight *= 1.3;' : `outgoingLight += vec3(1.,.6,.5)*(pow(mh, 24.)*.10 + gloss*pow(mh, 60.)*1.1);","${camp ? 'outgoingLight += tx.rgb*vec3(1., .56, .22)*tx.a*tx.a*3.4*vLk;' : ''} ${COMIC || camp ? 'outgoingLight *= 1.3;' : `outgoingLight += vec3(1.,.6,.5)*(pow(mh, 24.)*.10 + gloss*pow(mh, 60.)*1.1);")
r("m.customProgramCacheKey = () => 'machine' + (bat ? 1 : 0); return m;","m.customProgramCacheKey = () => 'machine' + (bat ? 1 : camp ? 2 : 0); return m;")
r("async function loadMachines() {\n  const res = await fetch('vampire-machines.bin'); if (!res.ok) return;","async function loadMachines(file) {\n  const res = await fetch(file); if (!res.ok) return;")
r("max = { dog: 12, watch: 1, drone: 8, bat: 40 };","max = { dog: 12, watch: 1, drone: 8, bat: 40, camp: 1 };")
r("sz = level >= 3 ? 512 : 0,","sz = level < 3 ? 0 : id === 'camp' ? 1024 : 512,")
r("KINDS[id] = K[0]; KINDS[id + '~'] = K[1];","KINDS[id] = K[0]; KINDS[id + '~'] = K[1]; if (id === 'camp') K[0].fd = 30;")
r("loadMachines().catch(() => {});","loadMachines('vampire-machines.bin').catch(() => {}).then(() => loadMachines(`vampire-camp${COMIC ? '-comic' : ''}.bin`)).catch(() => {});")
r("let K = KINDS[name]; const far = KINDS[name + '~']; if (far && Math.hypot(x - camera.position.x, y - camera.position.y, z - camera.position.z) > scale * (level > 1 ? 6 : 11)) K = far;","let K = KINDS[name]; if (!K) return; const far = KINDS[name + '~']; if (far && Math.hypot(x - camera.position.x, y - camera.position.y, z - camera.position.z) > scale * (K.fd || (level > 1 ? 6 : 11))) K = far;")
a=s.index("/* the hideout: a tent, a mattress, a radio and the red lamp */\nfunction campBody()"); b=s.index("function clueBody()"); s=s[:a]+"""/* the shelter on the roof (vampire-camp.bin): tin, boards and canvas against the wall of the higher house, open to the south. Its walls are solid, the player can walk in */
const CAMP = { x: 0, y: 0, z: 0, on: 0 }; function campSet(h) {
  if (CAMP.on) return; CAMP.on = 1; const X = CAMP.x = h.x - .6, Z = CAMP.z = h.z - 2.75, y = CAMP.y = h.y, w = (x0, z0, x1, z1, H, u) => collAdd({ x0: X + x0, z0: Z + z0, x1: X + x1, z1: Z + z1, h: y + H, ...(u ? { u: y + u } : {}) }); CAMP.walls = [[-2.28, -1.5, -2.14, 1.5, 2.3], [2.14, -1.5, 2.28, 1.5, 2.3], [-2.2, -1.62, 2.2, -1.44, 2.1], [-2.2, 1.4, -.82, 1.52, 2.45], [.96, 1.4, 2.2, 1.52, 2.45]]; for (const q of CAMP.walls) w(...q);
  w(-2.2, -1.5, 2.2, 1.5, .1); w(.05, -1.42, 2.1, -.5, .42); w(-1.88, -1.28, -1.12, -.66, .95); w(-3.05, .85, -2.4, 1.4, .56); w(2.32, .72, 2.92, 1.32, .92); w(-2.4, -1.6, 2.4, 1.8, 2.5, 1.95); }
const campCam = (x, y, z) => { if (!CAMP.on) return false; x -= CAMP.x; y -= CAMP.y; z -= CAMP.z; return y > 0 && y < 2.9 && Math.abs(x) < 2.6 && z > -1.7 && z < 2.1 && (y > 2 && y < 2.62 || CAMP.walls.some(q => y < q[4] && x > q[0] - .2 && x < q[2] + .2 && z > q[1] - .2 && z < q[3] + .2)); };
"""+s[b:]
r("const h = PL.home; draw('camp', h.x, h.y, h.z, .4, 0, 0, 0, 0, 0, 0, 0, 1, [1, .04, .07]); blob(h.x - 1.4, h.y, h.z + 1, 3.4, .25);","if (dist(CAMP, camera.position) < 260) { draw('camp', CAMP.x, CAMP.y, CAMP.z, 0, 0, 0, 0, 0, 0, 0, 0, 1, [1, .04, .07], .94 + .05 * Math.sin(U.t.value * 9.1) + .04 * Math.sin(U.t.value * 23.7)); blob(CAMP.x, CAMP.y, CAMP.z + .3, 7.4, .5); }")
r("return PL = { ...more, clues, wake, home,","campSet(home); return PL = { ...more, clues, wake, home,")
r("p = { x: h.x + Math.sin(yaw + .9) * 2.6, y: h.y, z: h.z + Math.cos(yaw + .9) * 2.6 }; if","p = { x: h.x - 2, y: h.y, z: h.z + 4.4 }; if")
r("|| chCam(m.p, x, y, z) || Math.abs(x) > EDGE - .3","|| chCam(m.p, x, y, z) || campCam(x, y, z) || Math.abs(x) > EDGE - .3")
r("'On the roof you find a tent, a radio and a lamp that still burns. Somebody lived here and left in a hurry.'","'On the roof you find a shelter with a bed, a radio and a lamp that still burns. Somebody lived here and left in a hurry.'")
open(p,'w').write(s); print('ok')
