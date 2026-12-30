// Vampire Racing: who drives and what they drive. The vehicles are made here from code; the heads and chests of the drivers come from racing/riders.js.
// CHARS and CARS are also what the page shows for choosing.
import { SIGNS, DATA } from './racing/riders.js';
export const CHARS = [
  { id: 'vlad', kind: 'Classic vampire', name: 'Vlad', sex: 'm', text: 'The hungry vampire himself.' },
  { id: 'nocta', kind: 'Classic vampire', name: 'Nocta', sex: 'f', text: 'She only races after sunset.' },
  { id: 'krix', kind: 'Insect alien', name: 'Krix', sex: 'm', text: 'Four jaws, two feelers, no brakes.' },
  { id: 'vespira', kind: 'Insect alien', name: 'Vespira', sex: 'f', text: 'A moth. For her, the finish line is a lamp.' },
  { id: 'volt', kind: 'Cyborg', name: 'Volt', sex: 'm', text: 'Half alien, half machine. Charges at night.' },
  { id: 'nyx', kind: 'Cyborg', name: 'Nyx', sex: 'f', text: 'Her left eye sees in the dark. The right one too.' },
  { id: 'ssar', kind: 'Lizard alien', name: 'Ssar', sex: 'm', text: 'Cold blood. Prefers it warm.' },
  { id: 'zsira', kind: 'Lizard alien', name: 'Zsira', sex: 'f', text: 'Opens her frill when somebody overtakes.' },
  { id: 'gogmog', kind: 'Two-headed alien', name: 'Gog and Mog', sex: 'm', text: 'One eye each. They argue about left and right.' },
  { id: 'idada', kind: 'Two-headed alien', name: 'Ida and Ada', sex: 'f', text: 'Two heads, two eyes, one driving licence.' },
  { id: 'falx', kind: 'Moon alien', name: 'Falx', sex: 'm', text: 'He smiled once. The lights went out on three planets.' },
  { id: 'marea', kind: 'Moon alien', name: 'Marea', sex: 'f', text: 'She moves the tides. You are next.' },
  { id: 'rigel', kind: 'Star alien', name: 'Rigel', sex: 'm', text: 'A blue giant with a short temper. Blue giants explode.' },
  { id: 'vega', kind: 'Star alien', name: 'Vega', sex: 'f', text: 'Every freckle is a star that stood in her way.' }
];
// ammo: how a shot looks (see AMMO); col: its colour; gun: where the shots start (side, up, forward); ray: a laser ray instead of single shots, 2: with pulses of energy that run along it; over: how much higher the camera stands behind the vehicle, so that the driver does not hide the ray; cam: 1: a long ship, the camera stays further behind and higher, so that its length can be seen; hides: the driver is inside and cannot be seen
export const CARS = [
  { id: 'bike', name: 'Hover bike', ammo: 'pulse', shoots: 'pulse lasers', text: 'The classic.', paint: '#4e682c', trim: '#de4012' },
  { id: 'needle', name: 'Needle fighter', ammo: 'spike', shoots: 'needles', text: 'It was not built. It grew.', cam: 1, paint: '#88a69c', trim: '#261438', light: '#d8f06a' },
  { id: 'egg', name: 'Silver egg', ammo: 'blue', shoots: 'blue plasma balls', text: 'Solid silver, perfectly smooth.', paint: '#dfe4ec', trim: '#58b8ff', hides: true },
  { id: 'surf', name: 'Flying surfboard', ammo: 'ray', gun: [0, .2, 1.95], ray: 1, over: 2.2, shoots: 'one long laser beam', text: 'Hold the button and keep the beam on the target.', paint: '#ff7a3a', trim: '#ffe04a', light: '#ff3ad0' },
  { id: 'trex', name: 'T-rex skull', ammo: 'green', shoots: 'green plasma balls', text: '66 million years old, and still hungry.', paint: '#bd9668', trim: '#4aff7a' },
  { id: 'cube', name: 'Ancient cube', ammo: 'aqua', gun: [0, .42, 1.1], ray: 2, over: 2.2, shoots: 'a laser ray with pulses of energy', text: 'Older than the stars. Nobody knows who switched it on.', paint: '#302f30', trim: '#2ff0e0', light: '#2fe4f0', hides: true },
  { id: 'shoe', name: 'Flying horseshoe', ammo: 'ring', shoots: 'energy rings', text: 'Brings luck. Mostly to the driver.', paint: '#7c6e5a', trim: '#7a583c', light: '#ffb048' },
  { id: 'heavy', name: 'Heavy fighter', ammo: 'rocket', shoots: 'rockets', text: 'Three tons of rockets and one small seat.', gun: [.72, -.14, 1.3], cam: 1, paint: '#54090b', trim: '#c45812', light: '#ffb45a' },
  { id: 'squid', name: 'Flying squid', ammo: 'ink', shoots: 'ink blobs', text: 'Ten arms, no brakes, very good eyes.', paint: '#ba0e2e', trim: '#ff9660', light: '#28beff' },
  { id: 'saucer', name: 'Flying saucer', ammo: 'bolt', shoots: 'lightning', text: 'Borrowed. The owner does not know yet.', paint: '#8f9db4', trim: '#45c29e', light: '#5affd0' },
  { id: 'skull', name: 'Dragon skull', ammo: 'fire', shoots: 'fireballs', text: 'The dragon is gone. The fire is not.', paint: '#decca6', trim: '#ff7a1a' }
];
export const AMMO = { pulse: null, spike: '#d8f06a', blue: '#3a8cff', ray: '#ff3ad0', green: '#3dff6a', aqua: '#2ff0e0', ring: '#ffc04a', rocket: '#ff7a3a', ink: '#9a6aff', bolt: '#7ae8ff', fire: '#ff8a1e' };
export const charOf = id => CHARS.find(c => c.id === id) || CHARS[0];
export const carOf = id => CARS.find(c => c.id === id) || CARS[0];

const LOOKS = { // suit, hands and cape of the small figure in the race; the head and the chest are light copies of the big sculpted ones (racing/riders.js)
  vlad: { skin: '#e2d0c6', suit: '#262c3a', plate: '#343c50', gold: '#c9973a', cape: '#1b1522', lining: '#b0101e' },
  nocta: { skin: '#ecd9d0', suit: '#262c3a', plate: '#343c50', gold: '#c9973a', cape: '#1b1522', lining: '#b0101e' },
  krix: { skin: '#62704c', suit: '#3c4a3a', plate: '#54684c', gold: '#b8863a', chitin: true },
  vespira: { skin: '#8a48a0', suit: '#4a2470', plate: '#7a3490', gold: '#c9973a', chitin: true },
  volt: { skin: '#4a2e24', suit: '#2a3444', plate: '#3e506c', gold: '#8a6a3a', lamp: '#8adcff' },
  nyx: { skin: '#5a3428', suit: '#342c4a', plate: '#524678', gold: '#8a6a3a', lamp: '#c88aff' },
  ssar: { skin: '#6a7234', suit: '#7e2e18', plate: '#4a4a50', gold: '#b8863a', cape: '#2a1c1a', lining: '#8a1c18' },
  zsira: { skin: '#24808a', suit: '#36205e', plate: '#4a3a86', gold: '#c9973a', cape: '#2a1840', lining: '#c04a20' },
  gogmog: { skin: '#5a78b0', skin2: '#2a8684', suit: '#4a3020', plate: '#5a3c28', gold: '#c9973a' },
  idada: { skin: '#d078a4', skin2: '#8a5cc0', suit: '#3e2066', plate: '#54308a', gold: '#c9973a' },
  falx: { skin: '#827d92', suit: '#2a2044', plate: '#6c6480', gold: '#c9973a', cape: '#1e1338', lining: '#5a34b8', lamp: '#8ac4ff', sign: 'moon' },
  marea: { skin: '#b4a9c8', suit: '#33245a', plate: '#8d80a8', gold: '#d0a050', cape: '#24143f', lining: '#8a4ce0', lamp: '#ecc8ff', sign: 'moon' },
  rigel: { skin: '#d6deee', suit: '#2c3450', plate: '#d3daea', gold: '#d8b070', cape: '#18214c', lining: '#3a68e0', lamp: '#5a9cff', sign: 'star' },
  vega: { skin: '#e2e8f5', suit: '#2e3654', plate: '#d9deec', gold: '#dcb678', cape: '#1f194a', lining: '#6a48f0', lamp: '#9a7cff', sign: 'star' }
};

const SIGN = new Uint8Array(128), LAST = SIGNS.length - 1, BUST = {}; [...SIGNS].forEach((c, i) => { SIGN[c.charCodeAt(0)] = i; });
// reads the head and the chest of one character: [{ kind, P points, C colours, I triangles }]
function bustOf(who) {
  if (BUST[who]) return BUST[who]; const s = DATA[who]; let p = 0; const get = () => SIGN[s.charCodeAt(p++)], num = () => { const a = get(); if (a < 64) return a; const b = get(); if (a < LAST) return 64 + (a - 64) * 64 + b; const c = get(); return b * 4096 + c * 64 + get(); }, zig = () => { const v = num(); return v & 1 ? -(v + 1) / 2 : v / 2; }, lin = c => c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4, out = [];
  for (let n = num(); n > 0; n--) {
    const kind = num(), nv = num(), nt = num(), I = new Uint32Array(nt * 3), P = new Float32Array(nv * 3), C = new Float32Array(nv * 3); let top = 0; for (let i = 0; i < I.length; i++) { const d = num(); I[i] = d ? top - d : top++; }
    for (let a = 0; a < 3; a++) for (let i = 0, q = 0; i < nv; i++) P[i * 3 + a] = (q += zig()) / 100; for (let a = 0; a < 3; a++) for (let i = 0, q = 0; i < nv; i++) C[i * 3 + a] = lin((q += zig()) / 63); out.push({ kind: ['matte', 'gloss', 'metal', 'glow', 'wing', 'rib'][kind >> 1], small: kind & 1, P, C, I });
  }
  const seen = new Map(); let n = 0; for (const b of out) { b.same = new Uint32Array(b.P.length / 3); for (let i = 0; i < b.same.length; i++) { const key = b.small + ',' + Math.round(b.P[i * 3] * 100) + ',' + Math.round(b.P[i * 3 + 1] * 100) + ',' + Math.round(b.P[i * 3 + 2] * 100); if (!seen.has(key)) seen.set(key, n++); b.same[i] = seen.get(key); } } out.points = n; // points of two parts that lie on each other
  return BUST[who] = out;
}

// THREE: the library; ink: the material for the outlines (or null); glowTex: a soft round spot; mirror: what polished metal reflects; polish: the same for plain silver
export function makeFleet({ THREE, ink, glowTex, mirror, polish }) {
  const V = (x, y, z) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), PI = Math.PI, clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const M = {
    gloss: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 90, specular: '#3a3a3a' }), matte: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 16, specular: '#262626' }),
    metal: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 130, specular: '#8a8a8a', envMap: mirror || null, combine: THREE.MixOperation, reflectivity: .17 }), chrome: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 160, specular: '#ffffff', envMap: mirror || null, combine: THREE.MixOperation, reflectivity: .72 }),
    silver: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 220, specular: '#ffffff', envMap: polish || mirror || null, combine: THREE.MixOperation, reflectivity: .78 }),
    glass: new THREE.MeshPhongMaterial({ color: '#a8dcec', shininess: 160, specular: '#ffffff', transparent: true, opacity: .26, side: THREE.DoubleSide, depthWrite: false }), glow: new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false }), shade: new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }), wing: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 60, specular: '#446', side: THREE.DoubleSide, transparent: true, opacity: .55, depthWrite: false }) };
  // several shapes as one, each with its own colour
  function join(list) {
    let nv = 0, ni = 0; for (const [g] of list) { nv += g.attributes.position.count; ni += g.index ? g.index.count : g.attributes.position.count; }
    const P = new Float32Array(nv * 3), N = new Float32Array(nv * 3), C = new Float32Array(nv * 3), I = new Uint32Array(ni), c = new THREE.Color(); let v = 0, k = 0;
    for (const [g, col] of list) { const n = g.attributes.position.count; P.set(g.attributes.position.array, v * 3); N.set(g.attributes.normal.array, v * 3); if (g.attributes.color) C.set(g.attributes.color.array, v * 3); else { c.set(col || '#ffffff'); for (let i = 0; i < n; i++) { C[(v + i) * 3] = c.r; C[(v + i) * 3 + 1] = c.g; C[(v + i) * 3 + 2] = c.b; } } if (g.index) for (let i = 0; i < g.index.count; i++) I[k++] = v + g.index.array[i]; else for (let i = 0; i < n; i++) I[k++] = v + i; v += n; g.dispose(); }
    const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.BufferAttribute(P, 3)); o.setAttribute('normal', new THREE.BufferAttribute(N, 3)); o.setAttribute('color', new THREE.BufferAttribute(C, 3)); o.setIndex(new THREE.BufferAttribute(I, 1)); return o;
  }
  // a smooth body through a row of cross sections [z, y, half width, half height, roundness (2 = ellipse, more = boxier), x]
  function loft(S, n = 18, sub = 3) {
    const at = (k, t) => { const g = i => S[clamp(i, 0, S.length - 1)], [a, b, c, d] = [g(k - 1), g(k), g(k + 1), g(k + 2)]; return b.map((v, i) => { const p = a[i], q = c[i], r = d[i], m0 = (q - p) / 2, m1 = (r - v) / 2, u = t * t, w = u * t; return (2 * w - 3 * u + 1) * v + (w - 2 * u + t) * m0 + (3 * u - 2 * w) * q + (w - u) * m1; }); };
    const R = [], pos = [], idx = []; S = S.map(s => [s[0], s[1], s[2], s[3], s[4] || 2, s[5] || 0]); for (let k = 0; k < S.length - 1; k++) for (let j = 0; j < sub; j++) R.push(at(k, j / sub)); R.push(S[S.length - 1]);
    for (const [z, y, w, h, e, x] of R) for (let i = 0; i < n; i++) { const a = i / n * PI * 2, c = Math.cos(a), s = Math.sin(a), p = 2 / e; pos.push(x + Math.sign(c) * Math.pow(Math.abs(c), p) * Math.max(.001, w), y + Math.sign(s) * Math.pow(Math.abs(s), p) * Math.max(.001, h), z); }
    for (let k = 0; k < R.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n; idx.push(a, b, a + n, b, b + n, a + n); }
    for (const [k, f] of [[0, 1], [R.length - 1, 0]]) { const c = pos.length / 3; pos.push(R[k][5], R[k][1], R[k][0]); for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n; f ? idx.push(c, b, a) : idx.push(c, a, b); } }
    if (S[0][0] > S[S.length - 1][0]) for (let i = 0; i < idx.length; i += 3) [idx[i], idx[i + 1]] = [idx[i + 1], idx[i]];
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
  }
  const ball = (r, a = 1, b = 1, c = 1, n = 14) => new THREE.SphereGeometry(r, n, Math.ceil(n * .7)).scale(a, b, c);
  const spike = (a, b, r0, r1 = .004, n = 8) => { const A = V(...a), D = V(...b).sub(A), l = D.length(); return new THREE.CylinderGeometry(r1, r0, l, n).applyMatrix4(new THREE.Matrix4().compose(A.clone().addScaledVector(D, .5), new THREE.Quaternion().setFromUnitVectors(UP, D.normalize()), V(1, 1, 1))); };
  // a bent tube through points that gets thinner: r0 at the start, r1 at the end
  const tube = (pts, r0, r1 = r0, seg = 14, n = 8) => { const cu = new THREE.CatmullRomCurve3(pts.map(p => V(...p))), g = new THREE.TubeGeometry(cu, seg, 1, n), P = g.attributes.position, c = V(0, 0, 0), v = V(0, 0, 0); for (let i = 0; i <= seg; i++) { cu.getPointAt(i / seg, c); const r = r0 + (r1 - r0) * i / seg; for (let j = 0; j <= n; j++) { const k = i * (n + 1) + j; v.fromBufferAttribute(P, k).sub(c).multiplyScalar(r).add(c); P.setXYZ(k, v.x, v.y, v.z); } } return g; };
  // a sheet of cloth between rows of points, with two sides
  const cloth = rows => { const pos = [], idx = [], m = rows[0].length; for (const r of rows) for (const p of r) pos.push(...p); for (let i = 0; i < rows.length - 1; i++) for (let j = 0; j < m - 1; j++) { const a = i * m + j, b = a + 1, c = a + m, d = c + 1; idx.push(a, b, c, b, d, c); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; };
  // a clear screen: the front of an egg-shaped ball with the middle c and the radii r, from cut (0 the middle, 1 the tip) on
  const pane = (c, r, cut, n = 16, m = 8) => { const t0 = Math.asin(cut); return cloth(Array.from({ length: m + 1 }, (_, i) => { const t = t0 + (PI / 2 - t0) * i / m, s = Math.sin(t), w = Math.acos(Math.min(1, cut / s)); return Array.from({ length: n + 1 }, (_, j) => { const f = w * (j / n * 2 - 1); return [c[0] + r[0] * s * Math.sin(f), c[1] + r[1] * Math.cos(t), c[2] + r[2] * s * Math.cos(f)]; }); })); };
  const flip = g => { const h = g.clone(), I = h.index.array, N = h.attributes.normal.array; for (let i = 0; i < I.length; i += 3) { const t = I[i]; I[i] = I[i + 1]; I[i + 1] = t; } for (let i = 0; i < N.length; i++) N[i] = -N[i]; return h; };

  class Parts { // collects shapes by material
    constructor(at = null) { this.l = {}; this.at = at; }
    put(m, col, g, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) { if (x || y || z || rx || ry || rz) g.applyMatrix4(new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V(1, 1, 1))); if (this.at) g.applyMatrix4(this.at); (this.l[m] = this.l[m] || []).push([g, col]); return this; }
    limb(m, col, a, b, r0, r1 = r0, n = 10) { this.put(m, col, spike(a, b, r0, r1, n)); this.put(m, col, ball(r0, 1, 1, 1, n), ...a); this.put(m, col, ball(r1, 1, 1, 1, n), ...b); }
    into(group, outline = true) {
      const solid = ['gloss', 'matte', 'metal', 'chrome', 'silver']; if (outline && ink) { const L = solid.flatMap(k => (this.l[k] || []).filter(e => !e[0].userData.noInk).map(([g]) => [g.clone(), null])); if (L.length) { const o = new THREE.Mesh(join(L), ink); o.userData.ink = true; group.add(o); } }
      for (const k in this.l) { const m = new THREE.Mesh(join(this.l[k]), M[k]); m.castShadow = solid.includes(k); if (k === 'glass') m.renderOrder = 3; group.add(m); } return group;
    }
  }

  // ------------------------------------------------------------ the driver
  // hip: where they sit or stand; lean: how far forward; hands and feet: where they are (the right one, the left is mirrored)
  function rider(B, who, { hip = [0, .5, -.42], lean = .72, hands = [.43, .58, .76], feet = [.36, 0, -.2], knee = .3, scale = 1, yaw = 0, at = [0, 0, 0], legs = true, cape = 1, left = null, leftFoot = null, wings = true, arms = true } = {}) { if (!who) return; // an empty vehicle, for its picture
    const L = LOOKS[who] || LOOKS.vlad, fem = charOf(who).sex === 'f', kind = charOf(who).kind, P = new Parts(new THREE.Matrix4().compose(V(...at), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, yaw, 0)), V(scale, scale, scale))); P.l = B.l;
    const c = Math.cos(lean), s = Math.sin(lean), T = (x, y, z) => [hip[0] + x, hip[1] + y * c - z * s, hip[2] + y * s + z * c], w = fem ? .86 : 1, body = L.chitin ? 'gloss' : 'matte', plate = L.chitin ? 'gloss' : 'metal', plain = g => { g.userData.noInk = true; return g; }; // plain: small, without an outline
    P.put(body, L.suit, loft([[-.1, 0, .12 * w, .1], [0, 0, .2 * w, .155], [.16, 0, (fem ? .15 : .195), .14], [.3, .005, .235 * w, .165], [.42, .01, .2 * w, .13], [.5, .01, .08, .06]].map(a => [...a.slice(0, 4), 2.3]), 14, 2), ...hip, -PI / 2 + lean, 0, 0); // built along z, turned up
    P.put('metal', L.gold, plain(new THREE.TorusGeometry(.19 * w, .024, 5, 16).scale(1, .8, 1)), ...T(0, .07, 0), PI / 2 + lean); // belt
    if (B.own && !arms) P.l = B.own.l; // only a cut-off piece of an arm would be seen
    for (const sd of [-1, 1]) {
      const H = sd < 0 && left ? left : hands, F = sd < 0 && leftFoot ? leftFoot : feet, sh = T(sd * .27 * w, .53, 0), hd = [sd < 0 && left ? H[0] : sd * H[0], H[1], H[2]], el = [(sh[0] + hd[0]) / 2 + sd * .09, (sh[1] + hd[1]) / 2 - .09, (sh[2] + hd[2]) / 2 - .02], mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), bare = L.bare ? L.skin : L.suit;
      P.limb(body, bare, sh, el, .098 * w, .072, 8); P.limb(body, bare, el, hd, .066, .05, 8); P.put('matte', L.skin, ball(.066, 1, 1, 1.15, 8), ...hd); // arm, hand, arm guard with gold rims
      P.put(plate, L.plate, spike(mix(el, hd, .22), mix(el, hd, .84), .092, .068, 12)); for (const [t, r] of [[.22, .09], [.84, .067]]) { const q = mix(el, hd, t), d = V(hd[0] - el[0], hd[1] - el[1], hd[2] - el[2]).normalize(); P.put('metal', L.gold, plain(new THREE.TorusGeometry(r, .013, 4, 11).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), d))), ...q); }
      if (legs) { const ft = [sd < 0 && leftFoot ? F[0] : sd * F[0], F[1], F[2]], th = [hip[0] + sd * .13, hip[1], hip[2]], kn = [(th[0] + ft[0]) / 2 + sd * .06, (th[1] + ft[1]) / 2 + knee * .35, (th[2] + ft[2]) / 2 + knee]; P.limb(body, L.legs || L.suit, th, kn, .13 * w, .1, 8); P.limb(body, L.legs || L.suit, kn, ft, .095, .07, 8); P.put(plate, L.plate, spike(mix(kn, ft, .12), mix(kn, ft, .78), .112, .082, 12)); P.put('metal', L.gold, plain(ball(.05, 1.1, 1.1, .8, 8)), kn[0], kn[1] + .02, kn[2] + .075); P.put('matte', '#17151c', loft([[.2, -.05, .03, .03], [.1, -.03, .062, .055], [-.08, -.02, .066, .075], [-.14, -.02, .04, .05]], 10, 2), ...ft); }
    }
    if (B.own) P.l = B.own.l; // seen through the own eyes: from here on only the shadow is left
    if (cape && L.cape) { // black outside, red inside
      const neck = T(0, .6, -.19), at = (u, t) => [neck[0] + u * (.36 + .16 * t) * w, neck[1] - t * .62 * cape + .05 * Math.cos(u * 6 + 1) * t, neck[2] - t * .62 * cape - (1 - u * u) * .07 - .03 * Math.sin(u * 7) * t], rows = []; for (let i = 0; i <= 5; i++) rows.push(Array.from({ length: 9 }, (_, j) => at(j / 4 - 1, i / 5)));
      const g = cloth(rows); P.put('matte', L.cape, g.clone()); const hem = cloth([4.55, 5].map(q => rows[4].map((p, j) => { const u = q - 4, r = rows[5][j]; return [p[0] + (r[0] - p[0]) * u, p[1] + (r[1] - p[1]) * u - .004, p[2] + (r[2] - p[2]) * u - .012]; }))); hem.userData.noInk = true; P.put('matte', L.lining, hem); const g2 = flip(g); g2.translate(0, 0, .012); g2.userData.noInk = true; P.put('matte', L.lining, g2); g.dispose();
      if (L.sign) { // a sign that shines on the back of the cape: the moon or a star
        const sh = new THREE.Shape(), r = .15; if (L.sign === 'moon') { sh.absarc(0, 0, r, .62, PI * 2 - .62, false); sh.absarc(r * .52, 0, r * .674, -1.05, 1.05, true); } else for (let i = 0; i < 8; i++) { const a = i / 8 * PI * 2 + PI / 2, q = r * (i % 2 ? .28 : i % 4 ? .8 : 1.25); sh[i ? 'lineTo' : 'moveTo'](Math.cos(a) * q, Math.sin(a) * q); }
        const g = plain(new THREE.ShapeGeometry(sh, 8)), q = g.attributes.position, c = Math.cos(.5), s = L.sign === 'moon' ? Math.sin(.5) : 0; // it lies on the cloth
        for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i), X = s ? x * c - y * s : x, t = .42 + (s ? x * s + y * c : y) / (.877 * cape), p = at(X / (.36 + .16 * t) / w, t); q.setXYZ(i, p[0], p[1] + .013, p[2] - .013); } P.put('glow', L.lamp, g);
      }
    }
    // the sculpted head and chest, bent at the neck: the chest leans with the driver, the head looks ahead
    const k = .178, nk = T(0, .56 + .6 * k, -.1 * k), hp = lean * .16, hcos = Math.cos(hp), hsin = Math.sin(hp);
    { const y = 1.9 * k, z = 1.5 * k, e = V(nk[0], nk[1] + y * hcos - z * hsin, nk[2] + y * hsin + z * hcos).applyMatrix4(P.at); B.eye = [e.x, e.y, e.z]; }
    const bust = bustOf(who), N = new Float32Array(bust.points * 3), shapes = bust.filter(b => wings || (b.kind !== 'wing' && b.kind !== 'rib')).map(b => {
      const A = new Float32Array(b.P.length); for (let i = 0; i < A.length; i += 3) { const x = b.P[i] * k, y = b.P[i + 1], z = b.P[i + 2] * k; let t = clamp((y - 6.1) / 1.1, 0, 1); t = t * t * (3 - 2 * t); const q = T(x, .56 + (y - 5.95) * k, z), hy = (y - 6.55) * k, hz = z + .1 * k; A[i] = nk[0] + x; A[i + 1] = q[1] + (nk[1] + hy * hcos - hz * hsin - q[1]) * t; A[i + 2] = q[2] + (nk[2] + hy * hsin + hz * hcos - q[2]) * t; }
      for (let i = 0; i < b.I.length; i += 3) { const p = b.I[i] * 3, q = b.I[i + 1] * 3, r = b.I[i + 2] * 3, ax = A[q] - A[p], ay = A[q + 1] - A[p + 1], az = A[q + 2] - A[p + 2], bx = A[r] - A[p], by = A[r + 1] - A[p + 1], bz = A[r + 2] - A[p + 2], nx = ay * bz - az * by, ny = az * bx - ax * bz, nz = ax * by - ay * bx; for (let j = 0; j < 3; j++) { const o = b.same[b.I[i + j]] * 3; N[o] += nx; N[o + 1] += ny; N[o + 2] += nz; } } return [b, A];
    });
    for (const [b, A] of shapes) {
      const M = new Float32Array(A.length); for (let i = 0; i < b.same.length; i++) { const o = b.same[i] * 3, l = Math.hypot(N[o], N[o + 1], N[o + 2]) || 1; M[i * 3] = N[o] / l; M[i * 3 + 1] = N[o + 1] / l; M[i * 3 + 2] = N[o + 2] / l; }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(A, 3)); g.setAttribute('normal', new THREE.BufferAttribute(M, 3)); g.setAttribute('color', new THREE.BufferAttribute(b.C, 3)); g.setIndex(new THREE.BufferAttribute(b.I, 1)); g.userData.noInk = !!b.small; P.put(b.kind === 'rib' ? 'gloss' : b.kind, null, g);
    }
    if (kind === 'Cyborg') { const b = T(0, .3, -.2); P.put('metal', L.plate, ball(.12, 1, 1.4, .6, 12), ...b); P.put('glow', L.lamp, ball(.05, 1, 1, .8, 8), b[0], b[1], b[2] - .08); } // a lamp on the back
    if (kind === 'Lizard alien') P.put('matte', L.skin, tube([[hip[0], hip[1] - .02, hip[2] - .1], [hip[0] + .05, hip[1] - .1, hip[2] - .45], [hip[0] + .25, hip[1] + .02, hip[2] - .8], [hip[0] + .3, hip[1] + .25, hip[2] - .98]], .095, .012, 16, 8)); // tail
  }

  // ------------------------------------------------------------ the vehicles: light copies of big sculpted ones with a painted skin (racing/vehicles.js, skin-*.webp, mask-*.webp). They load in the background
  const SKIN = {}, SHAPE = {}, waiting = []; let pack = null; const when = f => { if (pack) f(); else waiting.push(f); }, loaded = import('./racing/vehicles.js').then(m => { pack = m; for (const f of waiting.splice(0)) f(); });
  // reads one vehicle: a list of its parts, each { P points, A the point of each corner, U where the corner is in the picture, I triangles }. Of a symmetric vehicle only the right half is stored
  function partsOf(id) {
    const sign = new Uint8Array(128), last = pack.SIGNS.length - 1, s = pack.DATA[id]; [...pack.SIGNS].forEach((c, i) => { sign[c.charCodeAt(0)] = i; }); let p = 0;
    const get = () => sign[s.charCodeAt(p++)], num = () => { const a = get(); if (a < 64) return a; const b = get(); if (a < last) return 64 + (a - 64) * 64 + b; const c = get(); return b * 4096 + c * 64 + get(); }, zig = () => { const v = num(); return v & 1 ? -(v + 1) / 2 : v / 2; }, run = n => { const I = new Uint32Array(n); let top = 0; for (let i = 0; i < n; i++) { const d = num(); I[i] = d ? top - d : top++; } return I; }, row = (n, k, q) => { const F = new Float32Array(n * k); for (let a = 0; a < k; a++) for (let i = 0, v = 0; i < n; i++) F[i * k + a] = (v += zig()) / q; return F; };
    const n = num(), half = !!num(), hard = Math.cos(num() * PI / 180); return Array.from({ length: n }, () => { const nv = num(), np = num(), nt = num(), I = run(nt * 3), A = run(nv); return { half, hard, I, A, P: row(np, 3, 400), U: row(nv, 2, 2048) }; });
  }
  // a part as a shape for drawing: soft surfaces, but hard edges stay hard; and the same with soft edges for the outline. side: 0 the whole, 1 only the right one, -1 only the left one of a pair
  function shapeOf({ half, hard, I, A, P, U }, side) {
    const nt = I.length / 3, np = P.length / 3, F = new Float32Array(nt * 3), E = new Float32Array(nt * 3), S = new Float32Array(np * 3), at = Array.from({ length: np }, () => []), seam = i => half && !side && Math.abs(P[i * 3]) < 1e-4;
    for (let t = 0; t < nt; t++) { const a = A[I[t * 3]] * 3, b = A[I[t * 3 + 1]] * 3, c = A[I[t * 3 + 2]] * 3, ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2], n = [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx], l = Math.hypot(...n) || 1; for (let k = 0; k < 3; k++) { F[t * 3 + k] = n[k]; E[t * 3 + k] = n[k] / l; const i = A[I[t * 3 + k]]; at[i].push(t); S[i * 3] += n[0]; S[i * 3 + 1] += n[1]; S[i * 3 + 2] += n[2]; } }
    const seen = new Map(), pos = [], nor = [], uv = [], idx = [], put = (i, j, k, x, y, z) => { pos.push(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]); nor.push(x, y, z); uv.push(U[j * 2], U[j * 2 + 1]); seen.set(k, seen.size); };
    for (let t = 0; t < nt; t++) for (let k = 0; k < 3; k++) {
      const j = I[t * 3 + k], i = A[j], ex = E[t * 3], ey = E[t * 3 + 1], ez = E[t * 3 + 2]; let x = 0, y = 0, z = 0; for (const q of at[i]) if (E[q * 3] * ex + E[q * 3 + 1] * ey + E[q * 3 + 2] * ez > hard) { x += F[q * 3]; y += F[q * 3 + 1]; z += F[q * 3 + 2]; }
      if (seam(i) && ey * ey + ez * ez - ex * ex > hard) x = 0; const l = Math.hypot(x, y, z) || 1; x /= l; y /= l; z /= l; const key = ((j * 32 + Math.round(x * 15 + 16)) * 32 + Math.round(y * 15 + 16)) * 32 + Math.round(z * 15 + 16); if (!seen.has(key)) put(i, j, key, x, y, z); idx.push(seen.get(key));
    }
    for (let i = 0; i < np; i++) { if (seam(i)) S[i * 3] = 0; const l = Math.hypot(S[i * 3], S[i * 3 + 1], S[i * 3 + 2]) || 1; S[i * 3] /= l; S[i * 3 + 1] /= l; S[i * 3 + 2] /= l; }
    const mirror = (a, k) => { const b = Float32Array.from(a); for (let i = 0; i < b.length; i += k) b[i] = -b[i]; return b; }, turn = (a, f) => { const b = new Uint32Array(a.length); for (let i = 0; i < a.length; i += 3) { b[i] = f(a[i + 1]); b[i + 1] = f(a[i]); b[i + 2] = f(a[i + 2]); } return b; }, two = (a, b) => { const c = new a.constructor(a.length + b.length); c.set(a); c.set(b, a.length); return c; };
    const make = (p, n, u, i, f) => { if (side < 0) { p = mirror(p, 3); n = mirror(n, 3); i = turn(i, k => k); } else if (half && !side) { const m = p.length / 3; i = two(i, turn(i, k => f(k) ? k : k + m)); p = two(p, mirror(p, 3)); n = two(n, mirror(n, 3)); if (u) u = two(u, u); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3)); if (u) g.setAttribute('uv', new THREE.BufferAttribute(u, 2)); g.setIndex(new THREE.BufferAttribute(i, 1)); g.userData.keep = true; return g; };
    return { skin: make(new Float32Array(pos), new Float32Array(nor), new Float32Array(uv), new Uint32Array(idx), () => false), ink: make(P, S, null, I.map(j => A[j]), seam) };
  }
  // the skin of one vehicle in the colours of its racer. The mask picture says what mirrors (red), what has the main colour (green) and the second colour (blue); where green and blue meet, a lamp shines
  const skinOf = id => SKIN[id] = SKIN[id] || ['skin', 'mask'].map((k, i) => { const t = new THREE.TextureLoader().load('racing/' + k + '-' + id + '.webp'); if (!i) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; });
  loaded.then(() => setTimeout(() => CARS.forEach(k => pack?.DATA[k.id] && skinOf(k.id)), 2500)); // the pictures of the others come while the player is still in the menu
  function coat(id, C) {
    const T = skinOf(id);
    const m = new THREE.MeshPhongMaterial({ map: T[0], specularMap: T[1], shininess: 70, specular: '#9a9a9a', envMap: mirror || null, combine: THREE.MixOperation, reflectivity: .55 }), K = carOf(id), power = m.userData.power = { value: id === 'cube' ? 1 : 0 },  lum = c => .2126 * c.r + .7152 * c.g + .0722 * c.b, A = new THREE.Color(K.paint), B = new THREE.Color(K.trim), a = new THREE.Color(C.a || K.paint), b = new THREE.Color(C.b || K.trim), l = new THREE.Color(C.light);
    m.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, { uA: { value: new THREE.Vector4(a.r, a.g, a.b, C.a ? 1 / lum(A) : 0) }, uB: { value: new THREE.Vector4(b.r, b.g, b.b, C.b ? 1 / lum(B) : 0) }, uL: { value: l }, uP: power }); // power: the cube flares up when it shoots
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec4 uA, uB; uniform vec3 uL; uniform float uP;').replace('#include <specularmap_fragment>', `vec3 mk = texture2D(specularMap, vSpecularMapUv).rgb; float lamp = smoothstep(.5, .85, min(mk.g, mk.b)), shade = dot(diffuseColor.rgb, vec3(.2126, .7152, .0722));
        if (uA.w > 0.) diffuseColor.rgb = mix(diffuseColor.rgb, uA.rgb*min(shade*uA.w, 1.6), smoothstep(.3, .7, mk.g)*(1. - lamp)); if (uB.w > 0.) diffuseColor.rgb = mix(diffuseColor.rgb, uB.rgb*min(shade*uB.w, 1.6), smoothstep(.3, .7, mk.b)*(1. - lamp));
        float specularStrength = (.16 + mk.r)*(1. - lamp); vec3 light = uL*1.15; if (uP > 0.) light = (uL*min(shade*2., 1.3) + vec3(smoothstep(.5, 1., shade)*.6))*uP; diffuseColor.rgb *= 1. - lamp; totalEmissiveRadiance += light*lamp + diffuseColor.rgb*.24; // the last part: a little light of its own, so that nobody disappears in a dark world`);
    }; m.customProgramCacheKey = () => 'coat'; return m;
  }

  // ------------------------------------------------------------ the vehicles. Each gives back its jets [x, y, z, size] and moving parts
  const BUILD = {
    bike(B, who) {
      B.put('glass', null, pane([0, .3, .6], [.262, .5, .715], .51)); rider(B, who); return { parts: [{}], jets: [[-.5, -.04, -2.02], [.5, -.04, -2.02]] };
    },
    needle(B, who) { // grown, not built: the wings bend a little, like the fins of a ray
      rider(B, who, { hip: [0, .03, .36], lean: .4, hands: [.19, .33, 1.06], legs: false, cape: 0 });
      return { lift: .3, parts: [{}, { at: [.42, .03, 0], pair: true }], jets: [[0, .08, -2.5, 1.05]], jetCol: '#c8ff5a', glow: [1.6, 7, .4], anim: (t, v, n) => { const a = .015 + Math.sin(t * .0031) * .045; n[1][0].rotation.z = a; n[1][1].rotation.z = -a; } };
    },
    egg(B, who, C) { // lies on its side, the round end behind. All silver, nothing else on it
      const pts = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * PI, y = -Math.cos(a), r = Math.sin(a) * (y > 0 ? 1 - .16 * y * y : 1); pts.push(new THREE.Vector2(Math.max(.0005, r * .92), y * (y > 0 ? 1.56 : 1.18))); }
      const g = new THREE.LatheGeometry(pts, 56); g.computeVertexNormals(); B.put('silver', C.paint, g, 0, .36, -.1, PI / 2); return { jets: [[0, -.42, -.2, 1.2]], jetCol: '#58a8ff', eye: [0, 1.55, .42] };
    },
    surf(B, who) {
      B.put('glow', AMMO.ray, ball(.05, 1, 1, 2.3, 8), 0, .205, 1.88); rider(B, who, { hip: [0, .72, 0], lean: .2, hands: [.72, 1.18, .16], feet: [.5, .13, 0], knee: .3, yaw: 1.15, at: [0, 0, -.05], arms: false }); return { eye: B.eye && [0, B.eye[1], B.eye[2]], parts: [{}], jets: [[-.205, -.17, -1.64, .6], [.205, -.17, -1.64, .6]], jetCol: '#ff6ad8' };
    },
    trex(B, who) { // the jaw snaps
      rider(B, who, { hip: [0, .8, -.82], lean: .3, hands: [.24, 1.1, -.05], feet: [.46, .2, -.7], knee: .2, cape: 1.05 }); return { lift: .15, parts: [{}, { at: [0, .12, -.12] }], jets: [[-.6, .085, -1.78, .9], [.6, .085, -1.78, .9]], jetCol: '#5aff8a', anim: (t, v, n) => { const k = Math.sin(t * .0042), q = Math.max(0, Math.sin(t * .0011)) > .93 ? Math.abs(Math.sin(t * .02)) : .55 + .12 * k; n[1][0].rotation.x = .1 + .26 * q - .36; } };
    },
    cube(B, who, C) { // old stone with a deep round light on every side; the rings in front of the lights turn. In capture the flag the light has the colour of the team
      return { parts: [{}, { at: [0, .42, 0] }, { at: [0, .42, 0] }, { at: [0, .42, 0] }], jets: [[0, -.5, 0, 1.4]], jetCol: C.team || '#38e8ee', eye: [0, 1.78, .34], anim: (t, v, n) => { n[1][0].rotation.z = t * .0005; n[2][0].rotation.x = -t * .00042; n[3][0].rotation.y = t * .0006; } };
    },
    shoe(B, who) { // the driver sits on a floating disc in the middle, the ring of windows turns round it
      rider(B, who, { hip: [0, .3, .2], lean: .06, hands: [.33, .5, .68], feet: [.2, .06, .64], knee: .2, cape: .6 });
      return { parts: [{}, { at: [0, 0, .42] }], jets: [[-1.095, -.115, -1.12, .8], [1.095, -.115, -1.12, .8]], jetCol: '#ffb45a', anim: (t, v, n) => { n[1][0].rotation.y = t * .0011; } };
    },
    heavy(B, who) { // armour, guns, rockets; the windscreen is made of flat panes
      const a = [.108, .292, 1.43], b = [.148, .585, .985], c = [.216, .562, .715], d = [.262, .356, .775], m = p => [-p[0], p[1], p[2]], g = new THREE.BufferGeometry(), P = [], quad = (p, q, r, s) => P.push(...p, ...q, ...r, ...p, ...r, ...s); quad(a, b, m(b), m(a)); quad(a, d, c, b); quad(m(a), m(b), m(c), m(d)); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals(); g.userData.noInk = true; B.put('glass', null, g);
      rider(B, who, { hip: [0, .27, .43], lean: .13, hands: [.18, .41, .83], legs: false, cape: 0, wings: false });
      return { lift: .22, parts: [{}], jets: [[0, .03, -2.62, 1.35], [-.59, -.085, -2.34, .5], [.59, -.085, -2.34, .5]], jetCol: '#ff9a4a', glow: [2.1, 7, .5] };
    },
    squid(B, who) { // swims through the air with its tip first, the arms trail behind
      rider(B, who, { hip: [0, .7, -.12], lean: .5, hands: [.28, .74, .66], feet: [.52, .06, -.05], knee: .28 });
      return { parts: [{}, { at: [.16, .1, 1.45], pair: true }, { at: [.12, .12, -1.2], pair: true }, { at: [.12, -.02, -1.2], pair: true }], jets: [[0, -.3, -1.16, .9]], jetCol: '#a88aff', anim: (t, v, n) => [1, -1].forEach((s, i) => { n[1][i].rotation.z = s * .24 * Math.sin(t * .008); for (const k of [2, 3]) { n[k][i].rotation.x = .1 * Math.sin(t * .006 + k * 2 + i); n[k][i].rotation.y = .12 * Math.sin(t * .0072 + k * 1.7 + i * 2.1); } }) };
    },
    saucer(B, who) { // the ring of lamps turns
      B.put('chrome', '#dfe6ee', tube([[.58, .17, -.85], [.605, .43, -.91], [.63, .69, -.97]], .016, .009, 4, 6)); B.put('glow', '#8affdc', ball(.034, 1, 1, 1, 8), .63, .7, -.97); // the aerial
      B.put('glass', null, new THREE.SphereGeometry(.69, 28, 10, 0, PI * 2, 0, PI / 2).scale(1, 1.3, 1), 0, .345, 0); rider(B, who, { hip: [0, .28, -.2], lean: .08, hands: [.1, .52, .36], scale: .74, at: [0, .08, -.02], legs: false, cape: 0, wings: false });
      return { parts: [{}, {}], jets: [[0, -.3, -.2, 1.5]], jetCol: '#5affd0', anim: (t, v, n) => { n[1][0].rotation.y = t * .0016; } };
    },
    skull(B, who) { // fire in the mouth, chains for reins
      B.put('glow', '#ff9a2a', ball(.1, 1, .7, 2.4, 10), 0, .08, 1.3); rider(B, who, { hip: [0, .92, -.85], lean: .28, hands: [.2, .92, .12], feet: [.2, .22, -.88], knee: .12, cape: 1.1 });
      return { parts: [{}, { at: [0, .105, .02] }], jets: [[-.5, -.05, -1.7, .9], [.5, -.05, -1.7, .9]], jetCol: '#ff7a1a', anim: (t, v, n) => { n[1][0].rotation.x = -.17 + .07 * Math.sin(t * .0031) + .04 * Math.sin(t * .0083); } };
    }
  };

  // car, who: from the lists above; team: the colour of the team (paints the whole vehicle) or null; light: the colour of the racer, for the lights
  // eyes: this one is seen from inside, through the eyes of its driver
  function make({ car = 'bike', who = 'vlad', team = null, light = null, paint = null, trim = null, eyes = false } = {}) {
    const K = carOf(car), veh = new THREE.Group(), body = new THREE.Group(); veh.add(body); const col = new THREE.Color(light || team || K.light || K.trim), C = { paint: paint || K.paint, trim: trim || K.trim, light: col.clone().lerp(new THREE.Color('#ffffff'), K.id === 'cube' ? .12 : .3) };
    if (team) {
      const T = new THREE.Color(team), W = new THREE.Color('#ffffff'), own = k => new THREE.Color(K[k]); C.paint = T; let b = '#f4f4f0';
      if (K.id === 'egg') C.paint = T.clone().lerp(new THREE.Color('#e8ecf4'), .55), b = null; else if (K.id === 'cube') C.light = T.clone().lerp(W, .1), b = null; else if (K.id === 'skull' || K.id === 'trex') b = T, C.paint = own('paint').lerp(T, .62);
      else if (K.id === 'needle') C.paint = own('paint').lerp(T, .72), b = null; else if (K.id === 'shoe') C.paint = own('paint').lerp(T, .8), b = own('trim').lerp(T, .72); else if (K.id === 'heavy') b = T.clone().lerp(W, .5);
      if (b && !trim) C.trim = b;
    }
    C.skin = { a: paint || team ? C.paint : null, b: trim || (team && !['egg', 'cube', 'needle'].includes(K.id)) ? C.trim : null, light: C.light };
    C.team = team; const B = new Parts(); if (eyes) B.own = new Parts(); const r = BUILD[K.id](B, who && charOf(who).id, C, body); if (eyes) delete B.l.glass; B.into(body); // a pane right in front of the eyes would only tint the picture
    if (eyes) { const L = ['gloss', 'matte', 'metal'].flatMap(k => (B.own.l[k] || []).map(([g]) => [g, null])); if (L.length) { const m = new THREE.Mesh(join(L), M.shade); m.castShadow = true; body.add(m); } }
    if (r.parts) { // the light copy of the sculpted vehicle; it comes as soon as it is loaded
      const nodes = r.parts.map(o => (o.pair ? [1, -1] : [0]).map(side => { const g = new THREE.Group(), [x, y, z] = o.at || [0, 0, 0]; g.position.set(side < 0 ? -x : x, y, z); g.userData.side = side; body.add(g); return g; })); r.nodes = nodes;
      const fill = () => { if (veh.userData.gone) return; const m = coat(K.id, C.skin || {}); veh.userData.coat = m; const S = SHAPE[K.id] = SHAPE[K.id] || (L => r.parts.map((o, i) => (o.pair ? [1, -1] : [0]).map(side => shapeOf(L[i], side))))(partsOf(K.id));
        nodes.forEach((N, i) => N.forEach((g, j) => { const h = new THREE.Mesh(S[i][j].skin, m); h.castShadow = true; h.position.copy(g.position).negate(); g.add(h); if (ink) { const o = new THREE.Mesh(S[i][j].ink, ink); o.position.copy(h.position); o.userData.ink = true; g.add(o); } })); };
      when(fill);
    }
    const [gw, gl, gz] = r.glow || [1.6, 3.6, 0], under = new THREE.Mesh(new THREE.PlaneGeometry(gw, gl).translate(0, -gz, 0), new THREE.MeshBasicMaterial({ map: glowTex, color: '#7fd8ff', transparent: true, opacity: .45, blending: THREE.AdditiveBlending, depthWrite: false })); under.rotation.x = -PI / 2; veh.add(under); // glow on the ground
    const flames = r.jets.map(([x, y, z, k = 1]) => { const f = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: r.jetCol || '#ffa040', blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); f.position.set(x, y, z); f.scale.setScalar(.7 * k); f.userData.k = k; body.add(f); return f; });
    Object.assign(veh.userData, { body, under, flames, anim: r.anim ? (t, v) => r.anim(t, v, r.nodes) : null, car: K.id, eye: r.eye || B.eye && [B.eye[0], B.eye[1] + (r.lift || 0), B.eye[2]] }); return veh;
  }
  const free = veh => { veh.userData.gone = true; veh.userData.coat?.dispose(); veh.traverse(o => { if (o.isMesh && !o.geometry.userData.keep) o.geometry.dispose(); if (o.isSprite) o.material.dispose(); }); };
  return { make, free, loaded, materials: M };
}
