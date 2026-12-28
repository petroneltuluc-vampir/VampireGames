
/* ================= the city =================
   9 x 9 blocks. A block is 45 m wide, cut into 15 x 15 cells of 3 m; HG holds the height of the
   building on every cell (0 = open ground). Walls are drawn only where a cell is higher than its neighbour. */
const NB = 9, PITCH = 62, LOT = 8.5, BAY = 3, NC = 15, HALF = NB * PITCH / 2, EDGE = HALF + 5.5, KERB = .14;
const HG = new Float32Array((NB * NC) ** 2), LIGHTS = [], FIRES = [], GLOWS = [], COLL = new Map(), CHUNKS = [];
const SPECIAL = { '4,4': 'church', '2,6': 'park', '6,2': 'park', '7,6': 'fair', '1,2': 'gas', '5,7': 'tower', '3,1': 'tower', '6,5': 'tower', '2,4': 'ruins', '7,1': 'graves', '4,2': 'square', '1,7': 'gas', '0,4': 'tower' };
const base = i => -HALF + i * PITCH;
function hAt(x, z) { // height of the building at this point
  const i = Math.floor((x + HALF) / PITCH), j = Math.floor((z + HALF) / PITCH); if (i < 0 || j < 0 || i >= NB || j >= NB) return Math.abs(x) > EDGE || Math.abs(z) > EDGE ? 60 : 0;
  const a = Math.floor((x - base(i) - LOT) / BAY), b = Math.floor((z - base(j) - LOT) / BAY); return a < 0 || b < 0 || a >= NC || b >= NC ? 0 : HG[(j * NC + b) * NB * NC + i * NC + a];
}
function groundAt(x, z) { const u = ((x + HALF) % PITCH + PITCH) % PITCH, v = ((z + HALF) % PITCH + PITCH) % PITCH; return Math.abs(x) < HALF && Math.abs(z) < HALF && u > 5.5 && v > 5.5 && u < PITCH - 5.5 && v < PITCH - 5.5 ? KERB : 0; }
function collAdd(o) { const r = o.r || 0, x0 = o.r ? o.x - r : o.x0, x1 = o.r ? o.x + r : o.x1, z0 = o.r ? o.z - r : o.z0, z1 = o.r ? o.z + r : o.z1; for (let a = Math.floor(x0 / 8); a <= Math.floor(x1 / 8); a++) for (let b = Math.floor(z0 / 8); b <= Math.floor(z1 / 8); b++) { const k = a * 1000 + b; let l = COLL.get(k); if (!l) COLL.set(k, l = []); l.push(o); } }
const round = (x, z, r, h) => collAdd({ x, z, r, h }), slab = (x0, z0, x1, z1, h) => collAdd({ x0: Math.min(x0, x1), x1: Math.max(x0, x1), z0: Math.min(z0, z1), z1: Math.max(z0, z1), h });
const near = (x, z) => COLL.get(Math.floor(x / 8) * 1000 + Math.floor(z / 8)) || [];
const light = (x, z, r, col, k = 1) => { const c = new THREE.Color(col); LIGHTS.push({ x, z, r, c: [c.r * k, c.g * k, c.b * k] }); };
const glow = (x, y, z, s, col, k = 1) => GLOWS.push({ x, y, z, s, c: new THREE.Color(col), k });

/* ---------- things on the street ---------- */
const PAINT = ['#7d1f1c', '#2f4f63', '#8a8578', '#46523e', '#9a7434', '#23262c', '#c9c5bb', '#b0aca4', '#5d6b74', '#1f3a52', '#6e1a2c'];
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
  dep.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + VS).replace('#include <begin_vertex>', 'vec3 transformed = position, pN = vec3(0.,1.,0.); place(transformed, pN);'); }; dep.customProgramCacheKey = () => 'carsD';
  mat.onBeforeCompile = sh => { cityShader(sh, false);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + VS).replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normal, pP = position; place(pP, objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed = pP; vWP = pP; vWN = objectNormal;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vT; varying vec3 vO;').replace('#include <map_fragment>', `vec4 tx = texture2D(map, vMapUv); float paint = smoothstep(.8, .95, tx.a), glass = smoothstep(.5, .6, tx.a)*(1. - paint), burnt = vT.a > 9. ? 1. : 0., sd = fract(vT.a)*43.;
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
function lamp(B, x, z, ax, az, on) {
  const y = groundAt(x, z), c = { col: hex('#33343d') }, H = 5.6; B.done();
  B.box(x, y + .25, z, .36, .5, .36, 'white', c, .7); B.tube(v3(x, y, z), v3(x, y + H, z), .09, .06, 5, 'white', c);
  const e = v3(x + ax * 1.7, y + H + .35, z + az * 1.7); B.tube(v3(x, y + H, z), e, .055, .045, 4, 'white', c); B.box(e.x, e.y - .02, e.z, .34 + Math.abs(ax) * .4, .14, .34 + Math.abs(az) * .4, 'white', c);
  if (on) { const col = R() < .75 ? '#ffb45e' : '#8fe6dc'; B.quad(v3(e.x - .28, e.y - .11, e.z - .28), v3(e.x + .28, e.y - .11, e.z - .28), v3(e.x + .28, e.y - .11, e.z + .28), v3(e.x - .28, e.y - .11, e.z + .28), 'white', { e: 1, col: hex(col) }); light(e.x, e.z, 14, col, 1); glow(e.x, e.y - .15, e.z, 3.1, col, 1); B.cones.push([e, col]); }
  round(x, z, .16, 5);
}
function barrel(B, x, z) { const y = groundAt(x, z); B.at(x, y, z, rnd(0, 3)); B.tube(v3(0, 0, 0), v3(0, .95, 0), .32, .32, 9, 'rust', { col: hex('#8a5a40'), s0: .6 }); B.quad(v3(-.24, .84, .24), v3(.24, .84, .24), v3(.24, .84, -.24), v3(-.24, .84, -.24), 'white', { e: 1, col: hex('#ff8a2a') }); B.done(); FIRES.push({ x, y: y + .85, z, s: 1 }); LIGHTS.push({ x, z, r: 11, fire: 1 }); glow(x, y + 1.5, z, 4.6, '#ff7a2a', .8); round(x, z, .36, 1); }
function bigFire(B, x, z) { const y = groundAt(x, z); B.done(); for (let i = 0; i < 6; i++) B.at(x + rnd(-.8, .8), y + .2, z + rnd(-.8, .8), rnd(0, 6), rnd(-.3, .3), rnd(-.3, .3)).box(0, 0, 0, 1.4, .16, .2, 'wood', { col: hex('#4a3a30') }); B.done(); FIRES.push({ x, y, z, s: 1.9 }); LIGHTS.push({ x, z, r: 17, fire: 1.2 }); glow(x, y + 1.6, z, 8, '#ff7426', .8); round(x, z, .9, 1); }
function deadTree(B, x, z, h = rnd(5, 8)) {
  const y = groundAt(x, z), col = { col: hex('#4a3a34', rnd(.7, 1)) }; B.done();
  const grow = (a, d, len, r, k) => { const b = a.clone().addScaledVector(d, len); B.tube(a, b, r, r * .66, k > 2 ? 6 : k > 1 ? 4 : 3, 'wood', { ...col, s0: k === 4 ? .5 : 1, s1: 1 }); if (!k) return; const n = k > 2 ? 3 : 2; for (let i = 0; i < n; i++) grow(b, d.clone().add(v3(rnd(-.85, .85), rnd(-.1, .5), rnd(-.85, .85))).normalize(), len * rnd(.58, .82), r * .62, k - 1); };
  grow(v3(x, y, z), v3(rnd(-.12, .12), 1, rnd(-.12, .12)).normalize(), h * .34, h * .04, 4); round(x, z, h * .05, h);
}
function bench(B, x, z, yaw) { B.at(x, groundAt(x, z), z, yaw); for (let i = 0; i < 3; i++) B.box(0, .46, -.16 + i * .17, 1.8, .05, .13, 'wood'); for (let i = 0; i < 2; i++) B.box(0, .7 + i * .2, -.3, 1.8, .14, .05, 'wood'); for (const s of [-.75, .75]) B.box(s, .23, 0, .08, .46, .5, 'white', { col: hex('#2a2a30') }); B.done(); round(x, z, .62, .5); }
function dumpster(B, x, z, yaw) { B.at(x, groundAt(x, z), z, yaw); B.box(0, .7, 0, 2, 1.15, 1.1, 'rust', { col: hex(pick(['#3c6a52', '#44597a', '#6a5238'])), s0: .6, s1: 1 }, 1.08); B.box(0, 1.34, -.1, 2.15, .1, 1.1, 'white', { col: hex('#22242a') }); for (let i = 0; i < 3; i++) B.at(x + rnd(-1.7, 1.7), groundAt(x, z), z + rnd(-1.7, 1.7), rnd(0, 6)).box(0, .22, 0, .55, .46, .5, 'white', { col: hex(pick(['#16161b', '#1d1c22', '#26302b'])), s0: .6 }, .6); B.done(); round(x, z, .95, 1.35); }
function barrier(B, x, z, yaw) { B.at(x, groundAt(x, z), z, yaw); B.box(0, .18, 0, 2.6, .36, .62, 'stone', { s0: .6, s1: .9 }, .8); B.box(0, .6, 0, 2.5, .56, .3, 'stone', { col: hex('#d8c8bc') }, .85); B.done(); const c = Math.cos(yaw), s = -Math.sin(yaw); for (const d of [-.85, 0, .85]) round(x + c * d, z + s * d, .38, .9); }
function rubble(B, x, z, r) { const y = groundAt(x, z); for (let i = 0; i < r * 7; i++) { const a = rnd(0, TAU), d = Math.pow(R(), .7) * r, s = rnd(.2, .85) * (1.3 - d / r * .7); B.at(x + Math.cos(a) * d, y + s * .25, z + Math.sin(a) * d, rnd(0, 6), rnd(-.5, .5), rnd(-.5, .5)).box(0, 0, 0, s * 1.4, s, s, pick(['stone', 'dirt', 'w0wall']), { s0: .6, s1: 1 }, .8); } B.done(); if (r > 1.2) round(x, z, r * .55, .9); }
function fenceLine(B, C, x0, z0, x1, z1, name, h) { const l = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(l / h)), y = KERB; for (let i = 0; i < n; i++) { const a = i / n, b = (i + 1) / n; C.quad(v3(lerp(x0, x1, a), y, lerp(z0, z1, a)), v3(lerp(x0, x1, b), y, lerp(z0, z1, b)), v3(lerp(x0, x1, b), y + h, lerp(z0, z1, b)), v3(lerp(x0, x1, a), y + h, lerp(z0, z1, a)), name); } slab(x0 - .12, z0 - .12, x1 + .12, z1 + .12, h); }
function grave(B, x, z, yaw) { const y = KERB, k = R(), c = { col: hex('#b9b2bd', rnd(.6, 1)), s0: .6, s1: 1 }; B.at(x, y, z, yaw + rnd(-.15, .15), rnd(-.16, .1), rnd(-.12, .12)); if (k < .6) { B.box(0, .45, 0, .74, .9, .16, 'stone', c); B.tube(v3(0, .9, -.08), v3(0, .9, .08), .37, .37, 10, 'stone', { ...c, cap: 1 }); } else if (k < .85) { B.box(0, .7, 0, .17, 1.4, .15, 'stone', c); B.box(0, 1, 0, .8, .17, .15, 'stone', c); } else { B.box(0, .3, 0, .9, .6, .9, 'stone', c); B.box(0, 1.2, 0, .5, 1.3, .5, 'stone', c, .35); } B.at(x + Math.sin(yaw) * 1, y + .06, z + Math.cos(yaw) * 1, yaw).box(0, 0, 0, .9, .14, 1.7, 'dirt'); B.done(); round(x, z, .36, 1); }

/* ---------- a block of houses ---------- */
const LITP = .085;
function houses(B, C, I, J, kind) {
  const X = base(I) + LOT, Z = base(J) + LOT, H = new Float32Array(NC * NC), ID = new Int16Array(NC * NC).fill(-1), BL = [], mid = 1 - Math.hypot(I - 4, J - 4) / 6;
  const put = (x, z, w, d, o = {}) => { const id = BL.length, floors = o.floors ?? Math.round(rnd(2.6, 4.6) + mid * rnd(0, 4.4)), ruin = o.ruin ?? (kind === 'ruins' ? R() < .8 : R() < .13), st = o.st ?? Math.floor(R() * 4); BL.push({ id, x, z, w, d, floors, st, ruin, tint: hex('#ffffff', rnd(.78, 1.12)).map(v => v * rnd(.94, 1.06)), shop: pick(['shop', 'shopB', 'shopC', 'shopD', 'shutter', 'shutterB', 'shutterC', 'shoplit', 'shoplit']), lit: R() < .35 ? .02 : LITP * rnd(.6, 2.2) });
    for (let a = 0; a < w; a++) for (let b = 0; b < d; b++) { let f = floors; if (ruin) f = Math.max(R() < .1 ? 0 : 1, Math.round(floors * (.35 + .65 * Math.abs(Math.sin((a + x) * .7 + id) * Math.cos((b + z) * .6 + id * 2))) + rnd(-.6, .6))); const k = (z + b) * NC + x + a; H[k] = f ? 3.8 + (f - 1) * 3.2 : 0; ID[k] = id; } return BL[id]; };
  if (kind === 'tower') { put(3, 3, 9, 9, { floors: 3, st: 2, ruin: false }); const t = put(4, 4, 7, 7, { floors: 15 + Math.floor(R() * 5), st: 9, ruin: false }); t.tower = 1; for (const [a, b] of [[4, 4], [10, 4], [4, 10], [10, 10]]) { H[b * NC + a] -= 3.2 * Math.floor(rnd(2, 7)); } }
  else {
    let gaps = 0; const D = 5;
    const row = (from, to, set) => { let p = from; while (p < to) { let w = Math.min(to - p, 4 + Math.floor(R() * 3)); if (to - p - w < 3) w = to - p; set(p, w); p += w; if (p < to && (R() < .5 || !gaps)) { p += R() < .4 ? 2 : 1; gaps++; } } };
    row(0, NC, (p, w) => put(p, 0, w, D)); row(0, NC, (p, w) => put(p, NC - D, w, D));
    for (const x of [0, NC - D]) { const k = R(); if (k < .4) put(x, 5, D, 5); else if (k < .75) put(x, 5, D, 3); else put(x, 6, D, 4); }
  }
  for (let b = 0; b < NC; b++) for (let a = 0; a < NC; a++) HG[(J * NC + b) * NB * NC + I * NC + a] = H[b * NC + a];
  const get = (a, b) => a < 0 || b < 0 || a >= NC || b >= NC ? 0 : H[b * NC + a], idAt = (a, b) => a < 0 || b < 0 || a >= NC || b >= NC ? -2 : ID[b * NC + a];
  const DIR = [[0, 1], [1, 0], [0, -1], [-1, 0]]; // +z, +x, -z, -x
  for (let b = 0; b < NC; b++) for (let a = 0; a < NC; a++) {
    const h = get(a, b), x0 = X + a * BAY, z0 = Z + b * BAY, x1 = x0 + BAY, z1 = z0 + BAY;
    if (!h) { const wall = DIR.some(([p, q]) => get(a + p, b + q) > 0); B.flat(x0, z0, x1, z1, KERB, kind === 'tower' ? 'walk' : ID[b * NC + a] >= 0 ? 'dirt' : (a + b) % 5 ? 'cobble' : 'dirt', { s0: wall ? .62 : .85 }); continue; }
    const g = BL[ID[b * NC + a]], tw = g.tower; B.flat(x0, z0, x1, z1, h, 'roof', { col: g.tint, s0: .9 });
    DIR.forEach(([p, q], dir) => {
      const hn = get(a + p, b + q); if (hn >= h - .1) return;
      const same = idAt(a + p, b + q) === g.id, street = a + p < 0 || b + q < 0 || a + p >= NC || b + q >= NC, open = !hn;
      const A = [[x0, z1, x1, z1], [x1, z1, x1, z0], [x1, z0, x0, z0], [x0, z0, x0, z1]][dir], P = (t, y, o = 0) => v3(lerp(A[0], A[2], t) + p * o, y, lerp(A[1], A[3], t) + q * o);
      const F = Math.round((h - 3.8) / 3.2) + 1;
      for (let f = 0; f < F; f++) {
        const y0 = f ? 3.8 + (f - 1) * 3.2 : KERB, y1 = 3.8 + f * 3.2; if (y1 <= hn + .1) continue;
        let n, e = 0;
        if (tw) n = f < 3 ? 'glass' : R() < .09 ? 'glasslit' : R() < .16 ? 'glassbroken' : 'glass';
        else if (same) n = 'w' + g.st + 'wall';
        else if (!f) n = kind === 'tower' ? (R() < .3 ? 'door' : 'glass') : street ? ((a + b) % 5 === 1 ? 'door' : (g.shop.startsWith('shutter') ? pick(['shutter', 'shutter', 'shutterC', 'shutterC', 'shutterB']) : g.shop === 'shoplit' || R() < .4 ? g.shop : pick(['shop', 'shopB', 'shopC', 'shopD', 'door']))) : R() < .25 ? 'door' : 'w' + g.st + 'wall';
        else { const k = R(); n = 'w' + g.st + (k < g.lit ? 'lit' : k < .24 ? 'broken' : k < .36 ? 'board' : k < (street ? .42 : .6) ? 'wall' : k < .72 ? 'dark2' : 'dark'); }
        if (n.endsWith('lit')) e = .9;
        if (n === 'shoplit') { if (R() < .55) n = ['shop', 'shopB', 'shopC', 'shopD'][g.id % 4], e = 0; else light((A[0] + A[2]) / 2 + p * 2, (A[1] + A[3]) / 2 + q * 2, 7, '#ffb060', .5); }
        const dark = same ? .55 : 1; B.quad(P(0, y0), P(1, y0), P(1, y1), P(0, y1), n, { col: g.tint, e, s0: (f ? (f === 1 ? .84 : 1) : .55) * dark, s1: (f ? 1 : .84) * dark });
      }
      if (same || tw) return;
      { const cx = (A[0] + A[2]) / 2 + p * .1, cz = (A[1] + A[3]) / 2 + q * .1; if (!g.ruin) B.box(cx, h + .14, cz, p ? .5 : BAY + .02, .55, q ? .5 : BAY + .02, 'stone', { col: g.tint, s0: .75, s1: 1.05 }); }
      const bot = Math.max(hn, 3.8);
      if (street && open) {
        if (R() < .16) { const c = hex(pick(['#8a2f33', '#3c6a5c', '#a5752e', '#46507a'])); B.quad(P(0, 2.7, 1.3), P(1, 2.7, 1.3), P(1, 3.5, .05), P(0, 3.5, .05), 'wood', { col: c.map(v => v * 2.2), s0: .8 }); }
        else if (R() < .06 && h > 9) { const n = pick(['nHotel', 'nBar', 'nBlood', 'nCinema', 'nOpen']), col = { nHotel: '#ff5a6e', nBar: '#4fe6d8', nBlood: '#ff3b4c', nCinema: '#ffc23d', nOpen: '#b98cff' }[n], y = 4.6, s = 1.9, c = P(.5, 0, .2), d = P(.5, 0, 1.9);
          for (const w of [-.1, .1]) { const o = v3(q * w, 0, p * w), L = w * (q || -p) > 0 ? [d, c] : [c, d]; const a0 = L[0].clone().add(o), a1 = L[1].clone().add(o); let l = a0, r = a1; const nrm = a1.clone().sub(a0).cross(v3(0, 1, 0)); if (nrm.dot(o) < 0) { l = a1; r = a0; } B.quad(v3(l.x, y, l.z), v3(r.x, y, r.z), v3(r.x, y + s, r.z), v3(l.x, y + s, l.z), n, { e: 1 }); }
          const m = P(.5, 0, 1.4); light(P(.5, 0, 2.6).x, P(.5, 0, 2.6).z, 10, col, .85); glow(m.x, y + .95, m.z, 4.4, col, .55); }
        else if (R() < .07) B.quad(P(.2, .9, .04), P(.8, .9, .04), P(.8, 2.9, .04), P(.2, 2.9, .04), 'poster');
      }
      if (h - bot > 5 && R() < .1) { const t = rnd(5, Math.min(h - bot, 13)); C.quad(P(-.2, h - t, .07), P(1.2, h - t, .07), P(1.2, h + .3, .07), P(-.2, h + .3, .07), 'ivy', { r: [0, 0, 1, 1] }); }
      else if (open && R() < .1) C.quad(P(-.3, KERB, .08), P(1.3, KERB, .08), P(1.3, rnd(3, 7), .08), P(-.3, rnd(3, 7), .08), 'ivy', { r: [0, 1, 1, 0] });
      else if (h > 9 && R() < .07) for (let y = 3.8; y < h - 1; y += 3.2) { const c = P(.5, 0, .55); B.box(c.x, y, c.z, p ? 1.1 : 2.7, .08, q ? 1.1 : 2.7, 'white', { col: hex('#24212a'), under: 1 }); C.quad(P(.05, y, 1.1), P(.95, y, 1.1), P(.95, y + 1, 1.1), P(.05, y + 1, 1.1), 'rail'); const s0 = P(.12, y, .7), s1 = P(.88, y + 3.2, .7); if (y + 4 < h) B.tube(s0, s1, .09, .09, 4, 'white', { col: hex('#24212a') }); }
      else if (h > 6 && R() < .12) { const c = P(rnd(.3, .7), rnd(4.5, h - 1.5), .3); B.box(c.x, c.y, c.z, .8, .55, .8, 'rust', { col: hex('#a7a8ad') }); }
    });
    if (!g.ruin && !tw && R() < .05) { const x = x0 + 1.5, z = z0 + 1.5; if (R() < .4) { for (const [p, q] of [[-.8, -.8], [.8, -.8], [-.8, .8], [.8, .8]]) B.tube(v3(x + p, h, z + q), v3(x + p, h + 1.7, z + q), .07, .07, 3, 'white', { col: hex('#2b2730') }); B.tube(v3(x, h + 1.6, z), v3(x, h + 3.7, z), 1.2, 1.2, 9, 'wood', { s0: .7 }); B.tube(v3(x, h + 3.7, z), v3(x, h + 4.6, z), 1.3, .05, 9, 'rust', { col: hex('#5b4a44') }); } else if (R() < .5) B.box(x, h + 1, z, 1, 2, .8, 'w0wall', { s0: .8 }); else { B.box(x, h + .6, z, 1.7, 1.2, 1.4, 'rust', { col: hex('#8d9098') }); B.tube(v3(x + 1.2, h, z), v3(x + 1.2, h + 4.5, z), .04, .02, 3, 'white', { col: hex('#222') }); } }
  }
  // the yard and the alleys
  for (let k = 0; k < 9; k++) { const a = Math.floor(rnd(0, NC)), b = Math.floor(rnd(0, NC)); if (get(a, b)) continue; const x = X + (a + rnd(.35, .65)) * BAY, z = Z + (b + rnd(.35, .65)) * BAY, narrow = get(a - 1, b) && get(a + 1, b) || get(a, b - 1) && get(a, b + 1), k2 = R(); if (narrow) { if (k2 < .3) B.at(x, KERB, z).box(0, .2, 0, .6, .4, .5, 'wood').done(); } else if (k2 < .3) dumpster(B, x, z, pick([0, 1.57])); else if (k2 < .5) barrel(B, x, z); else if (k2 < .7) deadTree(B, x, z); else rubble(B, x, z, rnd(.8, 1.7)); C.flat(x - 1.6, z - 1.6, x + 1.6, z + 1.6, KERB + .02, 'litter'); }
}
function stairsTomb(B, x, z) { B.at(x, KERB, z); B.box(0, 1.5, 0, 3.4, 3, 4, 'stone', { s0: .55, s1: 1 }); B.box(0, 3.2, 0, 4, .4, 4.6, 'stone'); B.box(0, 3.9, 0, 3.6, 1, 4.2, 'stone', {}, .1); B.quad(v3(-.7, 0, 2.02), v3(.7, 0, 2.02), v3(.7, 2.2, 2.02), v3(-.7, 2.2, 2.02), 'white', { col: hex('#08060a') }); for (const s of [-1.2, 1.2]) B.tube(v3(s, 0, 2.2), v3(s, 3, 2.2), .2, .16, 7, 'stone'); B.done(); slab(x - 1.8, z - 2.2, x + 1.8, z + 2.3, 4); }
function specials(B, C, I, J, kind) {
  const X = base(I) + LOT, Z = base(J) + LOT, S = NC * BAY, cx = X + S / 2, cz = Z + S / 2, fl = (x0, z0, x1, z1, n, y = KERB, o) => { const u = Math.ceil((x1 - x0) / 4), v = Math.ceil((z1 - z0) / 4); for (let a = 0; a < u; a++) for (let b = 0; b < v; b++) B.flat(lerp(x0, x1, a / u), lerp(z0, z1, b / v), lerp(x0, x1, (a + 1) / u), lerp(z0, z1, (b + 1) / v), y, n, o || { s0: rnd(.8, 1) }); };
  const weeds = n => { for (let i = 0; i < n; i++) { const x = X + rnd(1, S - 1), z = Z + rnd(1, S - 1), a = rnd(0, 3), c = Math.cos(a) * .8, s = Math.sin(a) * .8, h = rnd(.5, 1.1); C.quad(v3(x - c, KERB, z - s), v3(x + c, KERB, z + s), v3(x + c, KERB + h, z + s), v3(x - c, KERB + h, z - s), 'weeds', { s0: .6, s1: 1.1 }); } };
  const graves = (x0, z0, x1, z1, st = 3.3) => { for (let x = x0; x < x1; x += st) for (let z = z0; z < z1; z += st + .6) if (R() < .78) grave(B, x + rnd(-.3, .3), z + rnd(-.3, .3), 0); };
  if (kind === 'church') {
    fl(X, Z, X + S, Z + S, 'grass'); fl(cx - 2.5, cz + 15, cx + 2.5, Z + S, 'cobble', KERB + .02); weeds(90);
    const w = 7, z0 = cz - 17, z1 = cz + 8, H = 12, st = { s0: .6, s1: 1 }; // nave
    for (let k = 0; k < 6; k++) { const a = lerp(z0, z1, k / 6), b = lerp(z0, z1, (k + 1) / 6); for (const s of [-1, 1]) { const P = (z, y) => v3(cx + s * w, y, z), [p, q] = s > 0 ? [b, a] : [a, b]; B.quad(P(p, 0), P(q, 0), P(q, 3), P(p, 3), 'stone', st); B.quad(P(p, 3), P(q, 3), P(q, 8.6), P(p, 8.6), 'stained', { e: k % 3 === 1 ? .8 : .28 }); B.quad(P(p, 8.6), P(q, 8.6), P(q, H), P(p, H), 'stone'); B.box(cx + s * (w + .5), 4.6, a, 1.2, 9.2, .8, 'stone', st, .7); if (k % 3 === 1) light(cx + s * (w + 3), (a + b) / 2, 9, '#c06cff', .55);
      const R0 = v3(cx + s * (w + .5), H - .3, a), R1 = v3(cx + s * (w + .5), H - .3, b), T0 = v3(cx, H + 7, a), T1 = v3(cx, H + 7, b); if (k === 4 && s > 0) continue; s > 0 ? B.quad(R1, R0, T0, T1, 'roof', { col: hex('#9a90a8') }) : B.quad(R0, R1, T1, T0, 'roof', { col: hex('#9a90a8') }); } }
    for (const [z, s] of [[z0, -1], [z1, 1]]) { for (let i = 0; i < 4; i++) for (let y = 0; y < 3; y++) { const a = cx + s * lerp(-w, w, i / 4), b = cx + s * lerp(-w, w, (i + 1) / 4); B.quad(v3(a, y * 4, z), v3(b, y * 4, z), v3(b, y * 4 + 4, z), v3(a, y * 4 + 4, z), 'stone', { s0: y ? 1 : .6 }); } B.quad(v3(cx - s * w, H, z), v3(cx + s * w, H, z), v3(cx, H + 7, z), v3(cx, H + 7, z), 'stone'); }
    const T = 3.6, tz = z1 + T; for (let y = 0; y < 6; y++) B.box(cx, y * 4 + 2, tz, T * 2, 4, T * 2, 'stone', { s0: y ? .95 : .55, s1: 1 }); B.box(cx, 24.2, tz, T * 2 + .8, .6, T * 2 + .8, 'stone'); B.box(cx, 32.5, tz, T * 2, 16, T * 2, 'roof', { col: hex('#8a7fa0') }, .02);
    B.box(cx, 41.4, tz, .16, 2.4, .16, 'white', { col: hex('#c8a85a') }); B.box(cx, 41.7, tz, 1.1, .16, .16, 'white', { col: hex('#c8a85a') });
    B.quad(v3(cx - 1.5, KERB, tz + T + .03), v3(cx + 1.5, KERB, tz + T + .03), v3(cx + 1.5, 4.4, tz + T + .03), v3(cx - 1.5, 4.4, tz + T + .03), 'door'); B.quad(v3(cx - 1.6, 7, tz + T + .03), v3(cx + 1.6, 7, tz + T + .03), v3(cx + 1.6, 12.6, tz + T + .03), v3(cx - 1.6, 12.6, tz + T + .03), 'stained', { e: 1 }); light(cx, tz + T + 4, 13, '#ff9a5a', .8); glow(cx, 9.8, tz + T + .5, 5, '#ff8a5a', .4);
    for (const s of [-1, 1]) B.quad(v3(cx + s * (T + .03), 16.4, tz + s * 1.5), v3(cx + s * (T + .03), 16.4, tz - s * 1.5), v3(cx + s * (T + .03), 21.6, tz - s * 1.5), v3(cx + s * (T + .03), 21.6, tz + s * 1.5), 'white', { col: hex('#0b080e') });
    slab(cx - w - .6, z0, cx + w + .6, z1, H + 2); slab(cx - T, z1, cx + T, tz + T, 26);
    graves(X + 3, Z + 4, cx - 10, Z + S - 3); graves(cx + 11, Z + 4, X + S - 2, Z + S - 3); for (const [x, z] of [[X + 9, Z + S - 5], [X + S - 6, Z + 5], [X + 5, Z + 8], [X + S - 9, Z + S - 12]]) deadTree(B, x, z, 9);
    fenceLine(B, C, X, Z + S, cx - 3, Z + S, 'fence', 2.2); fenceLine(B, C, cx + 3, Z + S, X + S, Z + S, 'fence', 2.2); fenceLine(B, C, X, Z, X, Z + S - 8, 'fence', 2.2); fenceLine(B, C, X + S, Z + 8, X + S, Z + S, 'fence', 2.2);
  } else if (kind === 'graves') {
    fl(X, Z, X + S, Z + S, 'grass'); fl(cx - 1.6, Z, cx + 1.6, Z + S, 'cobble', KERB + .02); weeds(110); graves(X + 3, Z + 3, cx - 3, Z + S - 9); graves(cx + 4, Z + 3, X + S - 2, Z + S - 9); stairsTomb(B, X + 8, Z + S - 5); stairsTomb(B, X + S - 9, Z + S - 5); for (let i = 0; i < 6; i++) deadTree(B, X + rnd(3, S - 3), Z + rnd(3, S - 3), rnd(6, 10)); barrel(B, cx + 3, cz);
    for (const x of [X, X + S]) { fenceLine(B, C, x, Z, x, cz - 4, 'fence', 2.2); fenceLine(B, C, x, cz + 4, x, Z + S, 'fence', 2.2); } for (const z of [Z, Z + S]) { fenceLine(B, C, X, z, cx - 3, z, 'fence', 2.2); fenceLine(B, C, cx + 3, z, X + S, z, 'fence', 2.2); }
  } else if (kind === 'park') {
    fl(X, Z, X + S, Z + S, 'grass'); fl(cx - 1.8, Z, cx + 1.8, Z + S, 'walk', KERB + .02); fl(X, cz - 1.8, X + S, cz + 1.8, 'walk', KERB + .025); weeds(170); for (let i = 0; i < 17; i++) { const x = X + rnd(2, S - 2), z = Z + rnd(2, S - 2); if (Math.abs(x - cx) > 3 && Math.abs(z - cz) > 3) deadTree(B, x, z, rnd(6, 11)); }
    B.tube(v3(cx, KERB, cz), v3(cx, .8, cz), 4, 4.2, 14, 'stone', { s0: .6 }); for (let k = 0; k < 14; k += 1) { const a = k / 14 * TAU, b = (k + 1) / 14 * TAU, P = (t, r, y) => v3(cx + Math.cos(t) * r, y, cz + Math.sin(t) * r); B.quad(P(b, 4.2, .8), P(a, 4.2, .8), P(a, 3.6, .8), P(b, 3.6, .8), 'stone'); B.quad(P(b, 3.6, .55), P(a, 3.6, .55), v3(cx, .55, cz), v3(cx, .55, cz), 'white', { col: hex('#2a0c12') }); } B.tube(v3(cx, .5, cz), v3(cx, 2.4, cz), .6, .35, 8, 'stone'); B.tube(v3(cx, 2.4, cz), v3(cx, 2.8, cz), .4, 1.6, 10, 'stone'); round(cx, cz, 4.2, .8);
    for (const [x, z, a] of [[cx + 7, cz + 2.8, Math.PI], [cx - 8, cz - 2.8, 0], [cx + 2.8, cz - 9, -1.57], [cx - 2.8, cz + 10, 1.57]]) bench(B, x, z, a); for (const [x, z] of [[cx + 6, cz - 6], [cx - 6, cz + 6]]) lamp(B, x, z, 0, 1, R() < .8); bigFire(B, X + 9, Z + 9);
  } else if (kind === 'square') {
    fl(X, Z, X + S, Z + S, 'cobble'); weeds(40); B.box(cx, 1, cz, 5, 2, 5, 'stone', { s0: .6 }); B.box(cx, 3, cz, 3, 2.4, 3, 'stone', {}, .9); B.at(cx, 4.2, cz, .6); // the monument: a bat on a column
    B.tube(v3(0, 0, 0), v3(0, 7, 0), .7, .5, 9, 'stone'); const br = { col: hex('#5d8a78') }; B.box(0, 8, 0, .8, 1.4, .7, 'white', br, .7); B.box(0, 9, .1, .66, .6, .66, 'white', br); for (const s of [-1, 1]) { B.box(s * .22, 9.5, .1, .16, .5, .12, 'white', br, .1); for (const [a, b, c, d] of [[.3, 8.4, 2.6, 9.6], [2.6, 9.6, 4.6, 8.8]]) { const p = [v3(s * a, b - 1.5, 0), v3(s * c, d - 1.6, -.4), v3(s * c, d, -.4), v3(s * a, b, 0)]; B.quad(...p, 'white', br); B.quad(p[1], p[0], p[3], p[2], 'white', br); } } B.done(); slab(cx - 2.6, cz - 2.6, cx + 2.6, cz + 2.6, 2);
    for (let i = 0; i < 5; i++) barrier(B, X + rnd(4, S - 4), Z + rnd(3, 14), rnd(0, 3)); for (let i = 0; i < 4; i++) car(B, X + rnd(5, S - 5), Z + S - rnd(4, 14), rnd(0, 6)); for (const [x, z] of [[cx - 10, cz], [cx + 10, cz], [cx, cz - 11], [cx, cz + 11]]) lamp(B, x, z, x < cx ? 1 : x > cx ? -1 : 0, z < cz ? 1 : z > cz ? -1 : 0, true); bigFire(B, cx - 13, cz + 12); for (let i = 0; i < 6; i++) bench(B, X + 4 + i * 7, Z + 2, 0);
  } else if (kind === 'gas') {
    fl(X, Z, X + S, Z + S, 'asphalt'); B.box(cx, 5.2, cz - 6, 17, .8, 10, 'rust', { col: hex('#c05a4a'), under: 1 }); B.box(cx, 5.2, cz - 6, 17.1, .3, 10.1, 'white', { e: .55, col: hex('#ffd9a0') }); for (const x of [-6, 6]) for (const z of [-9.5, -2.5]) { B.box(cx + x, 2.5, cz + z, .4, 4.8, .4, 'white', { col: hex('#888') }); round(cx + x, cz + z, .3, 5); } for (const x of [-3, 3]) { B.box(cx + x, .9, cz - 6, .9, 1.6, .6, 'rust', { col: hex('#a53a36') }); round(cx + x, cz - 6, .6, 1.7); } light(cx, cz - 6, 16, '#ffd9a0', 1); glow(cx, 4.4, cz - 6, 6, '#ffd9a0', .3);
    const h = put3(B, X + 6, Z, 33, 7, 4.4); slab(...h, 4.4); for (let i = 0; i < 11; i++) if (R() < .72) car(B, X + 4 + i * 3.7, Z + S - 5, rnd(-.07, .07) + (R() < .5 ? Math.PI : 0), { kind: R() < .7 ? 'hatchback' : 'pickup' }); for (let i = 0; i < 6; i++) if (R() < .6) car(B, X + 5 + i * 6, Z + S - 15, 1.57 + rnd(-.1, .1), { kind: 'hatchback' }); for (let i = 0; i < 4; i++) dumpster(B, X + 2.5, Z + 12 + i * 5, 1.57); fenceLine(B, C, X, Z + 3, X, Z + S, 'mesh', 3); fenceLine(B, C, X + S, Z + 3, X + S, Z + S - 9, 'mesh', 3); barrel(B, X + S - 4, Z + 12);
  } else if (kind === 'fair') { // a dead funfair with a big wheel
    fl(X, Z, X + S, Z + S, 'dirt'); weeds(80); const wy = 19, wr = 16.5, steel = { col: hex('#a89aa8') }, K = 20, wx = cx, wz = Z + 12;
    for (const s of [-1.3, 1.3]) { for (let k = 0; k < K; k++) { const a = k / K * TAU, b = (k + 1) / K * TAU, P = (t, r) => v3(wx + Math.cos(t) * r, wy + Math.sin(t) * r, wz + s); B.tube(P(a, wr), P(b, wr), .13, .13, 4, 'rust', steel); if (k % 2 === 0) B.tube(v3(wx, wy, wz + s), P(a, wr), .07, .07, 3, 'rust', steel); } for (const q of [-9, 9]) B.tube(v3(wx + q, 0, wz + s * 2), v3(wx, wy, wz + s), .35, .28, 6, 'rust', { col: hex('#7d6f86') }); } B.tube(v3(wx, wy, wz - 1.7), v3(wx, wy, wz + 1.7), .9, .9, 10, 'rust', { cap: 1 });
    for (let k = 0; k < K; k += 2) { if (k === 6) continue; const a = k / K * TAU, x = wx + Math.cos(a) * wr, y = wy + Math.sin(a) * wr - 1.5; B.box(x, y, wz, 1.7, 1.3, 1.9, 'rust', { col: hex(['#c0413a', '#d29a3a', '#3f8a8a', '#7a55a5'][k / 2 % 4]), under: 1 }); B.box(x, y + 1.7, wz, 1.9, .16, 2, 'white', { col: hex('#ddd') }); for (const s of [-.75, .75]) B.tube(v3(x + s, y + .6, wz), v3(x + s, y + 1.7, wz), .05, .05, 3, 'white', { col: hex('#444') }); if (R() < .5) { const c = pick(['#ff5a6e', '#ffc23d', '#4fe6d8']); B.box(wx + Math.cos(a) * wr, wy + Math.sin(a) * wr, wz + 1.5, .4, .4, .2, 'white', { e: 1, col: hex(c) }); glow(wx + Math.cos(a) * wr, wy + Math.sin(a) * wr, wz + 1.7, 2.4, c, .8); } } for (const q of [-9, 9]) round(wx + q, wz, 1.4, 6);
    for (const [x, z, c] of [[X + 8, Z + 32, '#c0413a'], [X + 21, Z + 36, '#d29a3a'], [X + 36, Z + 31, '#3f8a8a']]) { B.tube(v3(x, KERB, z), v3(x, 3, z), 3.4, 3.4, 10, 'wood', { col: hex(c).map(v => v * 2), s0: .6 }); for (let k = 0; k < 10; k++) { const a = k / 10 * TAU, b = (k + 1) / 10 * TAU, P = (t, r, y) => v3(x + Math.cos(t) * r, y, z + Math.sin(t) * r); B.quad(P(b, 4.1, 2.8), P(a, 4.1, 2.8), v3(x, 5.8, z), v3(x, 5.8, z), 'white', { col: k & 1 ? hex(c) : hex('#d8cfc4') }); } round(x, z, 3.5, 3); } bigFire(B, cx + 2, Z + 26); light(cx, wz + 6, 15, '#ff5a7a', .5); for (let i = 0; i < 3; i++) lamp(B, X + 6 + i * 16, Z + S - 3, 0, -1, R() < .7);
  }
}
function put3(B, x0, z0, w, d, h) { const x1 = x0 + w, z1 = z0 + d, n = Math.round(w / 3), F = (a, b, c, e, k, N) => { for (let i = 0; i < N; i++) { const p = i / N, q = (i + 1) / N; B.quad(v3(lerp(a, c, p), KERB, lerp(b, e, p)), v3(lerp(a, c, q), KERB, lerp(b, e, q)), v3(lerp(a, c, q), h, lerp(b, e, q)), v3(lerp(a, c, p), h, lerp(b, e, p)), k(i), { s0: .6, s1: 1, e: k(i) === 'shoplit' ? .8 : 0 }); } }; F(x0, z1, x1, z1, i => i % 3 === 0 ? 'shoplit' : i % 4 === 1 ? 'door' : 'shop', n); F(x1, z0, x0, z0, () => 'w2wall', n); F(x1, z1, x1, z0, () => 'w2wall', 2); F(x0, z0, x0, z1, () => 'w2wall', 2); B.flat(x0, z0, x1, z1, h, 'roof'); light(x0 + w / 2, z1 + 3, 12, '#ffb060', .7); return [x0, z0, x1, z1]; }

function buildBlock(I, J) {
  const B = new Builder(), C = new Builder(), X = base(I), Z = base(J), P = PITCH, k = SPECIAL[I + ',' + J] || 'city'; B.cones = [];
  // roads: half a street on every side
  const strip = (x0, z0, x1, z1, nx, nz) => { for (let a = 0; a < nx; a++) for (let b = 0; b < nz; b++) B.flat(lerp(x0, x1, a / nx), lerp(z0, z1, b / nz), lerp(x0, x1, (a + 1) / nx), lerp(z0, z1, (b + 1) / nz), 0, R() < .16 ? 'asphalt2' : 'asphalt', { s0: rnd(.82, 1), r: R() < .5 ? [0, 0, 1, 1] : [1, 1, 0, 0] }); };
  strip(X, Z, X + P, Z + 5.5, 11, 1); strip(X, Z + P - 5.5, X + P, Z + P, 11, 1); strip(X, Z + 5.5, X + 5.5, Z + P - 5.5, 1, 9); strip(X + P - 5.5, Z + 5.5, X + P, Z + P - 5.5, 1, 9);
  const paint = { col: hex('#d8cfa8'), s0: .72 }, y = .014; for (let t = 11; t < P - 10; t += 4.6) if (R() < .86) { B.flat(X - .08, Z + t, X + .08, Z + t + 2.4, y, 'white', paint); if (R() < .86) B.flat(X + t, Z - .08, X + t + 2.4, Z + .08, y, 'white', paint); }
  for (let q = 0; q < 5; q++) { const o = .7 + q * 1; if (R() < .85) B.flat(X + o, Z + 6, X + o + .5, Z + 8.4, y, 'white', paint); if (R() < .85) B.flat(X + 6, Z + o, X + 8.4, Z + o + .5, y, 'white', paint); if (R() < .85) B.flat(X + P - o - .5, Z + P - 8.4, X + P - o, Z + P - 6, y, 'white', paint); if (R() < .85) B.flat(X + P - 8.4, Z + P - o - .5, X + P - 6, Z + P - o, y, 'white', paint); }
  const a0 = 5.5, a1 = P - 5.5, w = LOT; for (let t = 0; t < 17; t++) { const p = a0 + t * 3, q = p + 3; for (const [x0, z0, x1, z1] of [[p, a0, q, w], [p, a1 - 3, q, a1]]) B.flat(X + x0, Z + z0, X + x1, Z + z1, KERB, 'walk', { s0: rnd(.8, 1) }); if (t && t < 16) for (const [x0, z0, x1, z1] of [[a0, p, w, q], [a1 - 3, p, a1, q]]) B.flat(X + x0, Z + z0, X + x1, Z + z1, KERB, 'walk', { s0: rnd(.8, 1) }); }
  { const K = (x0, z0, x1, z1) => { for (let t = 0; t < 6; t++) B.quad(v3(X + lerp(x0, x1, t / 6), 0, Z + lerp(z0, z1, t / 6)), v3(X + lerp(x0, x1, (t + 1) / 6), 0, Z + lerp(z0, z1, (t + 1) / 6)), v3(X + lerp(x0, x1, (t + 1) / 6), KERB, Z + lerp(z0, z1, (t + 1) / 6)), v3(X + lerp(x0, x1, t / 6), KERB, Z + lerp(z0, z1, t / 6)), 'white', { col: hex('#8d8a86') }); }; K(a0, a1, a1, a1); K(a1, a1, a1, a0); K(a1, a0, a0, a0); K(a0, a0, a0, a1); }
  if (k === 'city' || k === 'ruins' || k === 'tower') houses(B, C, I, J, k); else specials(B, C, I, J, k);
  // along the pavement
  for (const s of [0, 1]) for (const t of [15, 31, 47]) { if (t === 31 && R() < .35) continue; const on = R() < .58; lamp(B, X + t, Z + (s ? P - 6.1 : 6.1), 0, s ? 1 : -1, on); if (R() < .85) lamp(B, X + (s ? P - 6.1 : 6.1), Z + t, s ? 1 : -1, 0, R() < .58); }
  for (let side = 0; side < 4; side++) for (let t = 12; t < P - 12;) { const kind = side < 2 && R() < .035 && t < P - 27 ? 'bus' : carKind(), half = CARS[kind].L / 2; t += half; if (t > P - 11 - half) break; const t0 = t; t += half + rnd(1.1, 9); if (R() < .36) continue; const o = 3.9 + rnd(-.5, .3), wild = kind === 'hatchback' && R() < .25, j = wild ? rnd(-1, 1) : rnd(-.09, .09), pp = [[X + t0, Z + o, 1.57], [X + t0, Z + P - o, 1.57], [X + o, Z + t0, 0], [X + P - o, Z + t0, 0]][side]; car(B, pp[0], pp[1], pp[2] + j + (R() < .5 ? Math.PI : 0), { kind }); }
  for (let i = 0; i < 3; i++) { const t = rnd(12, 50), s = R() < .5, x = X + (s ? t : pick([7, P - 7])), z = Z + (s ? pick([7, P - 7]) : t), q = R(); if (q < .3) { B.at(x, KERB, z).box(0, .45, 0, .5, .9, .5, 'rust', { col: hex('#4a6a5a') }); B.done(); round(x, z, .35, .9); } else if (q < .55) barrel(B, x, z); else if (q < .8) dumpster(B, x, z, s ? 0 : 1.57); }
  if (R() < .3) for (let i = 0; i < 3; i++) barrier(B, X + 1.6 + i * 2.9 - 4, Z + 11 + rnd(-.3, .3), rnd(-.15, .15)); if (R() < .3) rubble(B, X + rnd(12, 50), Z + rnd(-1, 1.5), rnd(1.5, 2.3));
  for (let i = 0; i < 26; i++) { const s = R() < .5, t = rnd(3, P - 3), o = rnd(0, 8), x = X + (s ? t : R() < .5 ? o : P - o), z = Z + (s ? (R() < .5 ? o : P - o) : t), q = rnd(1, 2), a = rnd(0, 3), c = Math.cos(a) * q, n = Math.sin(a) * q, gy = Math.max(groundAt(x - q, z - q), groundAt(x + q, z + q), groundAt(x, z)) + .022 + i * .0006; C.quad(v3(x - c + n, gy, z + n + c), v3(x + c + n, gy, z - n + c), v3(x + c - n, gy, z - n - c), v3(x - c - n, gy, z + n - c), R() < .2 ? 'blood' : 'litter', { s0: .8 }); }
  for (let i = 0; i < 22; i++) { const s = R() < .5, t = rnd(7, P - 7), o = pick([5.4, 8.6]), x = X + (s ? t : R() < .5 ? o : P - o), z = Z + (s ? (R() < .5 ? o : P - o) : t), a = rnd(0, 3), c = Math.cos(a) * .4, n = Math.sin(a) * .4, h = rnd(.3, .75); C.quad(v3(x - c, 0, z - n), v3(x + c, 0, z + n), v3(x + c, h, z + n), v3(x - c, h, z - n), 'weeds', { s0: .5 }); }
  const g = new THREE.Group(), m = new THREE.Mesh(B.build(), matCity), c = new THREE.Mesh(C.build(), matCut); m.castShadow = m.receiveShadow = true; c.receiveShadow = true; g.add(m, c);
  if (B.cones.length) g.add(coneMesh(B.cones));
  g.userData = { x: X + P / 2, z: Z + P / 2 }; for (const o of g.children) { o.matrixAutoUpdate = false; } scene.add(g); CHUNKS.push(g);
}
// soft light falling from the street lamps
const matCone = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: {}, vertexShader: 'attribute vec4 aC; varying vec4 vC; varying float vF; void main(){ vC = aC; vec4 p = modelViewMatrix*vec4(position,1.); vec3 n = normalize(normalMatrix*normal); vF = pow(abs(dot(n, normalize(p.xyz))), 1.6)*exp(-pow(length(p.xyz)*.014, 2.)); gl_Position = projectionMatrix*p; }', fragmentShader: 'varying vec4 vC; varying float vF; void main(){ gl_FragColor = vec4(vC.rgb*vC.a*vC.a*vF*.34, 1.); }' });
function coneMesh(list) {
  const p = [], n = [], c = [], ix = []; for (const [e, col] of list) { const q = new THREE.Color(col), S = 14, b = p.length / 3, h = e.y - .1; for (let k = 0; k <= S; k++) { const a = k / S * TAU, x = Math.cos(a), z = Math.sin(a); p.push(e.x + x * .2, h, e.z + z * .2, e.x + x * 2.7, .2, e.z + z * 2.7); n.push(x, .4, z, x, .4, z); c.push(q.r, q.g, q.b, 1, q.r, q.g, q.b, 0); if (k < S) ix.push(b + k * 2, b + k * 2 + 1, b + k * 2 + 2, b + k * 2 + 2, b + k * 2 + 1, b + k * 2 + 3); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('aC', new THREE.Float32BufferAttribute(c, 4)); g.setIndex(ix); g.computeBoundingSphere(); const m = new THREE.Mesh(g, matCone); m.renderOrder = 5; return m;
}
function buildEdge() { // the last street, and the houses that close the city off
  for (let s = 0; s < 4; s++) {
    const B = new Builder(), T = (t, o, y) => s === 0 ? v3(-t, y, -EDGE - o) .multiply(v3(-1, 1, 1)) : s === 1 ? v3(EDGE + o, y, t) : s === 2 ? v3(-t, y, EDGE + o) : v3(-EDGE - o, y, -t); let h = 5, st = 0, n = 0;
    for (let t = -EDGE; t < EDGE - .1; t += 3) { const t1 = Math.min(EDGE, t + 3); B.quad(T(t, -5.5, .0), T(t1, -5.5, .0), T(t1, 0, .0), T(t, 0, .0), 'asphalt', { s0: .85 }); if (n-- <= 0) { n = 3 + Math.floor(R() * 5); h = 3 + Math.floor(R() * 6); st = Math.floor(R() * 4); } for (let f = 0; f < h; f++) { const k = R(), c = f ? 'w' + st + (k < .05 ? 'lit' : k < .3 ? 'broken' : k < .5 ? 'board' : k < .75 ? 'dark2' : 'dark') : k < .5 ? 'shutter' : 'w' + st + 'wall'; B.quad(T(t, 0, f * 3.3), T(t1, 0, f * 3.3), T(t1, 0, f * 3.3 + 3.3), T(t, 0, f * 3.3 + 3.3), c, { s0: f ? 1 : .55, e: c.endsWith('lit') ? .9 : 0 }); } }
    const m = new THREE.Mesh(B.build(), matCity); m.receiveShadow = true; const g = new THREE.Group(); g.add(m); scene.add(g);
  }
}
function buildLightMap() {
  const D = new Float32Array(LM * LM * 4), half = EDGE + 6, px = 2 * half / LM; U.half.value = half;
  for (const L of LIGHTS) {
    const n = Math.ceil(L.r / px), ci = Math.floor((L.x + half) / px), cj = Math.floor((L.z + half) / px), rays = 72, free = new Float32Array(rays); // how far the light gets in every direction
    for (let k = 0; k < rays; k++) { const a = k / rays * TAU, c = Math.cos(a), s = Math.sin(a); let d = .8; while (d < L.r && hAt(L.x + c * d, L.z + s * d) < 2.5) d += .7; free[k] = d + .9; }
    for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) { const x = ci + i, y = cj + j; if (x < 0 || y < 0 || x >= LM || y >= LM) continue; const dx = (x + .5) * px - half - L.x, dz = (y + .5) * px - half - L.z, d = Math.hypot(dx, dz); if (d > L.r) continue; const a = (Math.atan2(dz, dx) / TAU * rays + rays) % rays, a0 = Math.floor(a), f = lerp(free[a0 % rays], free[(a0 + 1) % rays], a - a0), k = Math.pow(1 - d / L.r, 2) / (1 + d * d * .025) * clamp((f - d) / 1.2 + .5, 0, 1), q = (y * LM + x) * 4; if (L.fire) D[q + 3] += k * L.fire; else for (let c = 0; c < 3; c++) D[q + c] += k * L.c[c]; }
  }
  const O = new Uint8Array(LM * LM * 4); for (let i = 0; i < D.length; i++) O[i] = Math.min(255, Math.sqrt(D[i]) * 255); const t = new THREE.DataTexture(O, LM, LM, THREE.RGBAFormat); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; U.lm.value = t;
}
// every halo and every flame of the city
function buildGlows() {
  const mk = (n, set, frag, vert) => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); const a = new Float32Array(n * 4), b = new Float32Array(n * 4); for (let i = 0; i < n; i++) set(i, a, b); g.setAttribute('iA', new THREE.InstancedBufferAttribute(a, 4)); g.setAttribute('iB', new THREE.InstancedBufferAttribute(b, 4)); g.instanceCount = n;
    const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { t: U.t }, vertexShader: 'attribute vec4 iA; attribute vec4 iB; varying vec2 v; varying vec3 c; varying float s; uniform float t; void main(){ v = position.xy*2.; c = iB.rgb; s = fract(iA.x*.37 + iA.z*.71)*9.; ' + vert + ' }', fragmentShader: 'varying vec2 v; varying vec3 c; varying float s; uniform float t;\n' + frag })); m.frustumCulled = false; m.renderOrder = 6; scene.add(m); };
  mk(GLOWS.length, (i, a, b) => { const g = GLOWS[i]; a.set([g.x, g.y, g.z, g.s], i * 4); b.set([g.c.r * g.k, g.c.g * g.k, g.c.b * g.k, 0], i * 4); }, 'void main(){ float d = length(v), k = pow(max(1. - d, 0.), 2.6)*.6 + smoothstep(.16, .0, d)*.7; gl_FragColor = vec4(c*k, 1.); }', 'vec4 p = viewMatrix*vec4(iA.xyz, 1.); float z = length(p.xyz); float bad = step(s, 1.1); c *= exp(-pow(z*.0105, 2.))*(1. - bad*step(.45, fract(sin(floor(t*11.) + s*40.)*43.7))*.85); p.xy += position.xy*iA.w; p.z += .4; gl_Position = projectionMatrix*p;');
  mk(FIRES.length, (i, a) => { const f = FIRES[i]; a.set([f.x, f.y, f.z, f.s], i * 4); }, `float h(vec2 p){ return fract(sin(dot(p, vec2(12.9,78.2)))*43758.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
    void main(){ vec2 p = v; p.y = p.y*.5 + .5; float w = n(vec2(p.x*2.6 + s, p.y*2.4 - t*2.6 + s))*.6 + n(vec2(p.x*6., p.y*5. - t*4.6 + s))*.4; float f = 1. - abs(p.x)*(1.35 + p.y*1.5) - p.y*.95 + (w - .5)*1.35*(.3 + p.y); f = smoothstep(.02, .55, f)*smoothstep(0., .08, p.y); vec3 k = mix(vec3(1.,.16,.02), vec3(1.,.72,.22), smoothstep(.2, .85, f)); gl_FragColor = vec4((k*1.9 + vec3(.9,.8,.5)*smoothstep(.75, 1., f))*f, 1.); }`, 'vec4 p = viewMatrix*vec4(iA.xyz + vec3(0.,.95*iA.w,0.), 1.); p.xy += position.xy*vec2(1.25, 2.)*iA.w; gl_Position = projectionMatrix*p;');
}
/* ---------- walls, for everybody who moves ---------- */
function floorAt(x, z, y) { // the highest thing to stand on, not far above y
  let f = groundAt(x, z); const h = hAt(x, z); if (h && y > h - .6) f = Math.max(f, h); for (const o of near(x, z)) if (y > o.h - .6 && (o.r ? (x - o.x) ** 2 + (z - o.z) ** 2 < o.r * o.r : x > o.x0 && x < o.x1 && z > o.z0 && z < o.z1)) f = Math.max(f, o.h); return f;
}
function pushOut(p, r) { // moves p (x, z, y) out of walls and things; true if it touched something
  let hit = false; const lim = EDGE - r; if (Math.abs(p.x) > lim) { p.x = clamp(p.x, -lim, lim); hit = true; } if (Math.abs(p.z) > lim) { p.z = clamp(p.z, -lim, lim); hit = true; }
  const rect = (x0, z0, x1, z1) => { const cx = clamp(p.x, x0, x1), cz = clamp(p.z, z0, z1), dx = p.x - cx, dz = p.z - cz, d = dx * dx + dz * dz; if (d >= r * r) return; hit = true; if (d > 1e-8) { const l = Math.sqrt(d), k = (r - l) / l; p.x += dx * k; p.z += dz * k; } else { const a = [p.x - x0, x1 - p.x, p.z - z0, z1 - p.z], m = Math.min(...a), k = a.indexOf(m); if (k === 0) p.x = x0 - r; else if (k === 1) p.x = x1 + r; else if (k === 2) p.z = z0 - r; else p.z = z1 + r; } };
  const i = Math.floor((p.x + HALF) / PITCH), j = Math.floor((p.z + HALF) / PITCH);
  if (i >= 0 && j >= 0 && i < NB && j < NB) { const X = base(i) + LOT, Z = base(j) + LOT, a = Math.floor((p.x - X) / BAY), b = Math.floor((p.z - Z) / BAY); for (const [q, s] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, 1], [1, -1], [-1, -1]]) { const u = a + q, v = b + s; if (u < 0 || v < 0 || u >= NC || v >= NC) continue; const h = HG[(j * NC + v) * NB * NC + i * NC + u]; if (h && p.y < h - .5) rect(X + u * BAY, Z + v * BAY, X + u * BAY + BAY, Z + v * BAY + BAY); } }
  for (let u = Math.floor((p.x - r) / 8); u <= Math.floor((p.x + r) / 8); u++) for (let v = Math.floor((p.z - r) / 8); v <= Math.floor((p.z + r) / 8); v++) for (const o of COLL.get(u * 1000 + v) || []) { if (p.y > o.h - .5) continue; if (o.r) { const dx = p.x - o.x, dz = p.z - o.z, d = Math.hypot(dx, dz), m = o.r + r; if (d < m) { hit = true; const k = d > 1e-4 ? (m - d) / d : 1; p.x += (d > 1e-4 ? dx : .1) * k; p.z += dz * k; } } else rect(o.x0, o.z0, o.x1, o.z1); }
  return hit;
}
function blocked(x, z) { if (Math.abs(x) > EDGE - .4 || Math.abs(z) > EDGE - .4 || hAt(x, z)) return true; for (const o of near(x, z)) if (o.r ? (x - o.x) ** 2 + (z - o.z) ** 2 < (o.r + .42) ** 2 : x > o.x0 - .42 && x < o.x1 + .42 && z > o.z0 - .42 && z < o.z1 + .42) return true; return false; }
function sees(ax, az, bx, bz) { const d = Math.hypot(bx - ax, bz - az), n = Math.ceil(d / 1.4); for (let i = 1; i < n; i++) if (hAt(lerp(ax, bx, i / n), lerp(az, bz, i / n)) > 2) return false; return true; }
