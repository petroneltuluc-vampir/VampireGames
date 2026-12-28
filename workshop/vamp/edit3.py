import re,json
def rd(p): return open(p).read()
def one(s,a,b,c=1):
    assert s.count(a)==c,(a[:70],s.count(a)); return s.replace(a,b)
s=rd('a_core_v2.js')
s=one(s,"APP_VERSION = '2'","APP_VERSION = '3'")
s=one(s,"const CELL = 256, GRID = 8, atlas = document.createElement('canvas'); atlas.width = atlas.height = CELL * GRID;","""const CELL = level < 1 ? 512 : level < 2 ? 384 : 256, GRID = 8, atlas = document.createElement('canvas'), auxC = document.createElement('canvas'); atlas.width = atlas.height = CELL * GRID; auxC.width = auxC.height = CELL * GRID / 2;""")
s=one(s,"toneMappingExposure = 1.2;","toneMappingExposure = 1.34;")
s=one(s,"CELLS = {}; let cellN = 0;","CELLS = {}, OVER = {}; let cellN = 0;")
a=s.index("function cell(name, draw) {"); b=s.index("const rgb = ")
s=s[:a]+"""function cell(name, draw) {
  const i = cellN++, g = G2; CELLS[name] = i;
  g.save(); g.scale(CELL / 256, CELL / 256); g.beginPath(); g.rect(i % GRID * 256, Math.floor(i / GRID) * 256, 256, 256); g.clip(); g.translate(i % GRID * 256, Math.floor(i / GRID) * 256); draw(g, 256); g.restore();
}
const photo = (name, over) => { CELLS[name] = cellN++; OVER[name] = over; }; // comes from vampire-city.bin; "over" paints on top
"""+s[b:]
# procedural walls are replaced by the rendered ones
a=s.index("function wallBase(g, st) {"); b=s.index("function graffiti(g, y)"); s=s[:a]+"for (let i = 0; i < 4; i++) for (const k of ['dark', 'dark2', 'broken', 'lit', 'board', 'wall']) photo('w' + i + k);\n"+s[b:]
a=s.index("for (const [id, sign, bc] of"); b=s.index("cell('white'"); s=s[:a]+"for (const k of ['shop', 'shopB', 'shopC', 'shopD', 'shoplit', 'door', 'glass', 'glasslit', 'glassbroken', 'asphalt', 'asphalt2', 'walk', 'grass', 'cobble', 'roof', 'dirt', 'stone', 'wood']) photo(k);\nphoto('shutter'); photo('shutterC'); photo('shutterB', g => { g.globalAlpha = .82; graffiti(g, 150); });\n"+s[b:]
for n in ('wood','stone','dirt'):
    m=re.search(r"^cell\('"+n+r"',.*\n",s,re.M); s=s[:m.start()]+s[m.end():]
s=one(s,"const atlasTex = new THREE.CanvasTexture(atlas); atlasTex.colorSpace = THREE.SRGBColorSpace; atlasTex.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());","""const atlasTex = new THREE.CanvasTexture(atlas), auxTex = new THREE.CanvasTexture(auxC), carTex = new THREE.Texture(); atlasTex.colorSpace = carTex.colorSpace = THREE.SRGBColorSpace; atlasTex.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy()); auxTex.anisotropy = 2; carTex.anisotropy = 4; carTex.flipY = false;
/* vampire-city.bin: walls, windows and shops rendered in 3D for this game from photographed materials (ambientCG, CC0),
   a second picture with the relief and the glass of every wall, and the cars (gazebo_models, CC BY 3.0, changed). */
const picture = async (buf, [o, l], small) => { const f = new Blob([new Uint8Array(buf, o, l)], { type: 'image/webp' }), q = { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }; return createImageBitmap(f, small ? { ...q, resizeWidth: small[0], resizeHeight: small[1], resizeQuality: 'medium' } : q).catch(() => createImageBitmap(f)); };
async function loadCity() {
  const res = await fetch('vampire-city.bin'); if (!res.ok) throw new Error('city ' + res.status); const buf = await res.arrayBuffer(), n = new DataView(buf).getUint32(0, true), J = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), base = 4 + n, at = ([o, l]) => [base + o, l];
  const [A, X, K] = await Promise.all([picture(buf, at(J.t_atlas)), picture(buf, at(J.t_aux)), picture(buf, at(J.t_cars), level > 1 ? [1280, 1024] : 0)]), H = CELL / 2, x = auxC.getContext('2d'), as = A.width / 8, xs = X.width / 8;
  x.fillStyle = 'rgb(128,128,255)'; x.fillRect(0, 0, auxC.width, auxC.width); G2.imageSmoothingQuality = x.imageSmoothingQuality = 'high';
  J.cells.forEach((k, i) => { const c = CELLS[k]; if (c === undefined) return; const a = i % 8, b = Math.floor(i / 8), u = c % GRID, v = Math.floor(c / GRID); G2.drawImage(A, a * as, b * as, as, as, u * CELL, v * CELL, CELL, CELL); x.drawImage(X, a * xs, b * xs, xs, xs, u * H, v * H, H, H); if (OVER[k]) { G2.save(); G2.scale(CELL / 256, CELL / 256); G2.beginPath(); G2.rect(u * 256, v * 256, 256, 256); G2.clip(); G2.translate(u * 256, v * 256); OVER[k](G2); G2.restore(); } });
  atlasTex.needsUpdate = auxTex.needsUpdate = true; carTex.image = K; carTex.needsUpdate = true; A.close(); X.close(); buildCars(J.cars, (T, [o, l]) => new T(buf, base + o, l));
}""")
# shaders
s=one(s,"vec3 lampAt(vec2 p){ vec4 a = lmAt(p); return a.rgb*2.6 + vec3(1.,.42,.12)*a.a*2.8*uFire; }`;","""vec3 lampAt(vec2 p){ vec4 a = lmAt(p); return a.rgb*2.6 + vec3(1.,.42,.12)*a.a*2.8*uFire; }
float h21(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x+p.y)*p.x*37.); } float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }
// what a shiny surface shows: the night sky, black roofs, and the lamps down in the street
vec3 around(vec3 p, vec3 Q){ float sky = smoothstep(.12, .3, Q.y + (vn(vec2(atan(Q.x, Q.z)*9., 1.)) - .5)*.16); vec3 c = mix(vec3(.018,.014,.022), mix(vec3(.42,.17,.2), vec3(.1,.08,.17), smoothstep(.1, .75, Q.y)), sky);
  c += vec3(1.,.5,.4)*pow(max(dot(Q, MOON), 0.), 90.)*2.2; float low = 1. - smoothstep(-.1, .35, Q.y); if (low > 0.) { float d = clamp((p.y + .4)/max(-Q.y, .16), 2., 9.); c += lampAt(p.xz + Q.xz*d)*low*.3; } return c; }`;""")
s=one(s,"const GL_LM = `uniform sampler2D uLm;","const GL_LM = `#define MOON vec3(${MOON_DIR.x.toFixed(3)},${MOON_DIR.y.toFixed(3)},${MOON_DIR.z.toFixed(3)})\nuniform sampler2D uLm;")
a=s.index("'\\nvarying float vE;\\nfloat h21("); b=s.index("' : ''));",a); s=s[:a]+"'\\nvarying float vE; uniform sampler2D uAx;"+s[b:]
s=one(s,"  m.onBeforeCompile = sh => {\n    cityShader(sh, true);","  m.onBeforeCompile = sh => {\n    cityShader(sh, true); sh.uniforms.uAx = { value: auxTex };")
s=one(s,"    sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `\n      { vec3 L = lampAt(vWP.xz + vWN.xz*.9);","""    sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
      vec3 ax = texture2D(uAx, vMapUv).rgb, nW = normalize(vWN); bool wallN = abs(nW.y) < .7; float gloss = smoothstep(.3, .46, ax.b)*(1. - smoothstep(.58, .72, ax.b)), shine = smoothstep(.6, .9, ax.b);
      if (uWet > .5) { vec3 T = wallN ? normalize(cross(vec3(0.,1.,0.), nW)) : vec3(1.,0.,0.); vec3 Bt = cross(nW, T); vec2 q = (ax.rg - .502)*2.; nW = normalize(T*q.x*1.15 + Bt*q.y*1.15 + nW*sqrt(max(1. - dot(q, q), .1)));
        if (wallN) { float w = vn(vec2(vWP.x + vWP.z, vWP.y*.7)*.31); diffuseColor.rgb *= mix(.66, 1.16, w); } }`).replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\\n if (uWet > .5 && gl_FrontFacing) normal = normalize((viewMatrix*vec4(nW, 0.)).xyz);').replace('#include <opaque_fragment>', `
      { vec3 L = lampAt(vWP.xz + vWN.xz*.9); if (wallN) L *= 1. + nW.y*(vWP.y < 5.2 ? .75 : -.75);""")
s=one(s,"*.8))*vE*2.6;","*.8))*vE*2.6*shine;\n        if (gloss > .02 && uWet > .5) { vec3 V = normalize(vWP - cameraPosition), g = normalize(vWN + (vec3(vn(vWP.xy*.9), vn(vWP.yz*.9 + 7.), vn(vWP.zx*.9 + 3.)) - .5)*.07), Q = reflect(V, g); float fr = .1 + .85*pow(1. - max(dot(-V, g), 0.), 4.); outgoingLight = mix(outgoingLight, around(vWP, Q)*1.5, fr*gloss); }")
# puddles: old noise functions now live in GL_LM; ground keeps its own flat normal for reflections
m=re.search(r"^cell\('ivy',.*\n",s,re.M); s=s[:m.start()]+"cell('ivy', clear(g => { const c = ['#1f2f1b', '#2a3d22', '#18240f', '#34472a', '#3f4a28', '#4a3a22']; for (let k = 0; k < 9; k++) { let x = 128 + rnd(-100, 100), y = 0; const n = rnd(9, 44); for (let i = 0; i < n; i++) { x += rnd(-9, 9); y += rnd(3, 8); const w = 26 * (1 - i / n) + 5; for (let q = 0; q < 7; q++) { g.fillStyle = pick(c); leaf(g, clamp(x + rnd(-w, w), 6, 250), Math.min(250, y + rnd(-6, 6)), rnd(3, 6.5), rnd(0, TAU)); } } } }));\n"+s[m.end():]
m=re.search(r"^cell\('blood',.*\n",s,re.M); s=s[:m.start()]+"cell('blood', clear(g => { g.fillStyle = '#2a0709'; for (let i = 0; i < 70; i++) { const a = rnd(0, TAU), d = Math.pow(R(), 1.2) * 112; g.beginPath(); g.ellipse(128 + Math.cos(a) * d, 128 + Math.sin(a) * d * .8, rnd(3, 34) * Math.pow(1 - d / 125, 1.3) + 1.5, rnd(3, 24) * Math.pow(1 - d / 125, 1.3) + 1.5, a, 0, TAU); g.fill(); } }));\n"+s[m.end():]
open('a_core.js','w').write(s)

s=rd('b_city_v2.js')
a=s.index("const PAINT = ["); b=s.index("function lamp(B, x, z"); s=s[:a]+"""const PAINT = ['#7d1f1c', '#2f4f63', '#8a8578', '#46523e', '#9a7434', '#23262c', '#c9c5bb', '#b0aca4', '#5d6b74', '#1f3a52', '#6e1a2c'];
const CARS = { hatchback: { L: 4, W: 1.95, H: 1.5, l: .62 }, pickup: { L: 5.66, W: 2.2, H: 1.3, l: .82 }, ambulance: { L: 7.54, W: 2.5, H: 2.8, l: .95 }, bus: { L: 12.49, W: 2.6, H: 3.6, l: .8 } }, CARPARK = { hatchback: [], pickup: [], ambulance: [], bus: [] };
function car(B, x, z, yaw, o = {}) {
  const k = o.kind || carKind(), D = CARS[k], big = k === 'ambulance' || k === 'bus', burnt = R() < (big ? .14 : .2), y = groundAt(x, z), fx = Math.sin(yaw), fz = Math.cos(yaw), c = hex(big ? pick(['#d8d4ca', '#c9c5bb', '#b9b6ae']) : pick(PAINT), rnd(.8, 1.1));
  CARPARK[k].push([x, y, z, yaw, c[0], c[1], c[2], (burnt ? 10 : 0) + rnd(.05, .95)]);
  if (!burnt && R() < .11) for (const s of [-1, 1]) { const lx = x + fx * (D.L / 2 - .1) + fz * s * D.W * .37, lz = z + fz * (D.L / 2 - .1) - fx * s * D.W * .37; glow(lx + fx * .12, y + D.l, lz + fz * .12, 1.5, '#ffe2a0', .9); light(x + fx * (D.L / 2 + 5), z + fz * (D.L / 2 + 5), 8, '#ffe0a0', .55); }
  const n = Math.max(3, Math.round(D.L / 1.5)); for (let i = 0; i < n; i++) { const d = ((i + .5) / n - .5) * (D.L - .5); round(x + fx * d, z + fz * d, D.W / 2 + .08, D.H); }
}
const carKind = () => { const k = R(); return k < .6 ? 'hatchback' : k < .9 ? 'pickup' : 'ambulance'; };
// all cars of one kind are drawn in one go; far ones use a simpler body
const FLEET = [];
function buildCars(J, get) {
  const VS = `attribute vec4 iP, iT; varying vec4 vT; varying vec3 vO; void place(inout vec3 p, inout vec3 n){ vO = p; vT = iT; float s = fract(iT.a), k = iT.a > 9. ? 1. : 0.; p.y -= k*.12*smoothstep(.2, .5, p.y); p.y += (s - .5)*.03*p.x*step(.8, s); float c = cos(iP.w), q = sin(iP.w); p.xz = vec2(p.x*c + p.z*q, p.z*c - p.x*q); n.xz = vec2(n.x*c + n.z*q, n.z*c - n.x*q); p += iP.xyz; }`;
  const mat = new THREE.MeshLambertMaterial({ map: carTex, side: THREE.DoubleSide }), dep = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide });
  dep.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\\n' + VS).replace('#include <begin_vertex>', 'vec3 transformed = position, pN = vec3(0.,1.,0.); place(transformed, pN);'); }; dep.customProgramCacheKey = () => 'carsD';
  mat.onBeforeCompile = sh => { cityShader(sh, false);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\\n' + VS).replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normal, pP = position; place(pP, objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed = pP; vWP = pP; vWN = objectNormal;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\\nvarying vec4 vT; varying vec3 vO;').replace('#include <map_fragment>', `vec4 tx = texture2D(map, vMapUv); float paint = smoothstep(.8, .95, tx.a), glass = smoothstep(.5, .6, tx.a)*(1. - paint), burnt = vT.a > 9. ? 1. : 0., sd = fract(vT.a)*43.;
      float d1 = vn(vO.zy*vec2(1.3,1.7) + vO.x*.8 + sd), d2 = vn(vO.zy*7. + vO.x*5. + sd), low = 1. - smoothstep(.25, 1.1, vO.y), grime = clamp(low*.55 + (d1*.65 + d2*.35)*.62 - .1, 0., .85), d3 = vn(vO.zy*19. + vO.x*13. + sd), rust = smoothstep(.66, .8, d1*.42 + d2*.3 + d3*.28 + low*.16)*paint;
      vec3 c = tx.rgb*mix(vec3(1.), vT.rgb, paint); c = mix(c, vec3(.16,.13,.105)*(.5 + tx.g), grime*(.75 - glass*.25)); c = mix(c, mix(vec3(.17,.075,.035), vec3(.08,.04,.025), d3), rust*.85);
      c = mix(c, mix(vec3(.04,.034,.032), vec3(.12,.065,.042), smoothstep(.3, .85, d1*.4 + d2*.3 + d3*.3))*(.45 + tx.g*.8)*(1. - glass*.9), burnt); diffuseColor.rgb = c; float shinyC = (1. - burnt)*max(glass, paint*(1. - rust))*(1. - grime*.8);`)
      .replace('#include <opaque_fragment>', `{ vec3 N = normalize(vWN)*(gl_FrontFacing ? 1. : -1.), V = normalize(vWP - cameraPosition); vec3 L = lampAt(vWP.xz + N.xz*1.1); outgoingLight += diffuseColor.rgb*L*(.72 + .35*N.y); outgoingLight *= mix(.35, 1., smoothstep(0., .45, vO.y + max(N.y, 0.)));
        if (uWet > .5 && shinyC > .02) { vec3 Q = reflect(V, N); float fr = mix(.05, .14, glass) + .8*pow(1. - max(dot(-V, N), 0.), 4.); outgoingLight = mix(outgoingLight, around(vWP, Q)*1.5, clamp(fr*shinyC, 0., 1.)); } }
      #include <opaque_fragment>`); };
  mat.customProgramCacheKey = () => 'cars';
  for (const k in J) { const M = J[k], at = { position: [Float32Array.from(get(Int16Array, M.pos), v => v / 4000), 3], normal: [get(Int8Array, M.nor).slice(), 3, true], uv: [get(Uint16Array, M.uv).slice(), 2, true] }, A = {}; for (const a in at) A[a] = new THREE.BufferAttribute(...at[a]);
    FLEET.push({ list: CARPARK[k], r: CARS[k].L, lod: [M.i0, M.i1].map((ix, l) => { const max = l ? 170 : 40, g = new THREE.InstancedBufferGeometry(); for (const a in A) g.setAttribute(a, A[a]); g.setIndex(new THREE.BufferAttribute(get(Uint16Array, ix).slice(), 1)); const a = ['iP', 'iT'].map(n => { const q = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); q.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, q); return q; }); g.instanceCount = 0; const m = new THREE.Mesh(g, mat); m.customDepthMaterial = dep; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.visible = false; scene.add(m); return { g, m, a, max, n: 0 }; }) }); }
}
const camF = new THREE.Vector3();
function showCars(far) { // only what can be seen, or can throw a shadow into the picture
  const c = camera.position, near2 = (level > 2 ? 12 : 26) ** 2, far2 = Math.min(far, 160) ** 2; camera.getWorldDirection(camF);
  for (const F of FLEET) { for (const l of F.lod) l.n = 0; for (const e of F.list) { const dx = e[0] - c.x, dz = e[2] - c.z, d = dx * dx + dz * dz; if (d > far2 || (d > 900 && dx * camF.x + dz * camF.z < -F.r)) continue; let l = F.lod[d < near2 ? 0 : 1]; if (l.n >= l.max) l = F.lod[1]; if (l.n >= l.max) continue; const i = l.n++ * 4; for (let j = 0; j < 4; j++) { l.a[0].array[i + j] = e[j]; l.a[1].array[i + j] = e[4 + j]; } }
    for (const l of F.lod) { l.g.instanceCount = l.n; l.m.visible = l.n > 0; if (l.n) for (const a of l.a) a.needsUpdate = true; } }
}
"""+s[b:]
s=one(s,"for (let t = 13; t < P - 12; t += rnd(6.5, 15)) { if (R() < .38) continue; const o","for (let t = 12; t < P - 12;) { const kind = side < 2 && R() < .035 && t < P - 27 ? 'bus' : carKind(), half = CARS[kind].L / 2; t += half; if (t > P - 11 - half) break; const t0 = t; t += half + rnd(1.1, 9); if (R() < .36) continue; const o")
s=one(s,"wild = R() < .2, j","wild = kind === 'hatchback' && R() < .25, j")
m=re.search(r"pp = \[\[X \+ t, Z \+ o, 1\.57\].*?\]\]\[side\]",s); s=s[:m.start()]+re.sub(r"\+ t\b","+ t0",m.group(0))+s[m.end():]
s=one(s,"(R() < .5 ? Math.PI : 0)); }\n  for (let i = 0; i < 3; i++) { const t = rnd(12, 50)","(R() < .5 ? Math.PI : 0), { kind }); }\n  for (let i = 0; i < 3; i++) { const t = rnd(12, 50)")
s=one(s,"i * 3.7, Z + S - 5, rnd(-.12, .12) + (R() < .5 ? Math.PI : 0))","i * 3.7, Z + S - 5, rnd(-.07, .07) + (R() < .5 ? Math.PI : 0), { kind: R() < .7 ? 'hatchback' : 'pickup' })")
s=one(s,"Z + S - 15, 1.57 + rnd(-.3, .3))","Z + S - 15, 1.57 + rnd(-.1, .1), { kind: 'hatchback' })")
s=one(s,"g.shop) : R() < .25","(g.shop.startsWith('shutter') ? pick(['shutter', 'shutter', 'shutterC', 'shutterC', 'shutterB']) : g.shop === 'shoplit' || R() < .4 ? g.shop : pick(['shop', 'shopB', 'shopC', 'shopD', 'door']))) : R() < .25")
s=one(s,"? 'wall' : 'dark'); }","? 'wall' : k < .72 ? 'dark2' : 'dark'); }")
s=one(s,"(k < .05 ? 'lit' : k < .3 ? 'broken' : k < .5 ? 'board' : 'dark')","(k < .05 ? 'lit' : k < .3 ? 'broken' : k < .5 ? 'board' : k < .75 ? 'dark2' : 'dark')")
open('b_city.js','w').write(s)

s=rd('c_people_v2.js')
s=one(s,"ca.set(cape.c, N); }","ca.set(cape.c, N); } if (P.beard) growBeard(P.beard, N + (cape ? cape.p.length / 3 : 0), pos, nor, uv, bo, we, ca);")
s=one(s,"M = N + (cape ? cape.p.length / 3 : 0),","M = N + (cape ? cape.p.length / 3 : 0) + (P.beard ? P.beard.v.length * SHELLS : 0),")
s=one(s,"const I = Array.from(get(Uint16Array, ix));","const I = Array.from(get(Uint16Array, ix)); if (P.beard && ix === P.i0) for (let k = 0; k < SHELLS; k++) for (const t of P.beard.t) I.push(M - (SHELLS - k) * P.beard.v.length + t);")
s=one(s,"function makeCape(","""const SHELLS = 7;
function growBeard(B, at, pos, nor, uv, bo, we, ca) { // the same skin again, a little further out each time; every layer shows only the hairs that are long enough
  for (let k = 1; k <= SHELLS; k++) B.v.forEach((s, j) => { const d = at++, t = k / SHELLS, l = B.l[j] * t; for (let q = 0; q < 3; q++) { pos[d * 3 + q] = pos[s * 3 + q] + nor[s * 3 + q] * l * .8; nor[d * 3 + q] = nor[s * 3 + q]; bo[d * 3 + q] = bo[s * 3 + q]; we[d * 3 + q] = we[s * 3 + q]; } pos[d * 3 + 1] -= l * (.25 + t * .75); uv[d * 2] = uv[s * 2]; uv[d * 2 + 1] = uv[s * 2 + 1]; ca[d] = -t; });
}
function makeCape(""")
s=one(s,"else { vec4 tx = texture2D(map, vMapUv);","else { vec4 tx = texture2D(map, vMapUv); if (vCp < -.01) { float hair = tx.a > .985 || tx.a < .45 ? 0. : (1. - tx.a)*2.; if (hair < -vCp*.8) discard; tx.a = 1.; tx.rgb *= .5 - vCp*.75; }")
open('c_people.js','w').write(s)

s=rd('d_game_v2.js')
s=one(s,"  applyLevel(); resize(); const people","  applyLevel(); resize(); const town = loadCity(); town.catch(() => {}); const people")
s=one(s,"try { await people; }","try { await people; await town; }")
s=one(s,"for (const g of CHUNKS) g.visible","showCars(L.far); for (const g of CHUNKS) g.visible")
s=one(s,"drawPerson, PEOPLE, CLIP };","drawPerson, PEOPLE, CLIP, CARPARK };")
open('d_game.js','w').write(s)
