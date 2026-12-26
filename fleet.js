// Vampire Racing: who drives and what they drive. All shapes are made here from code, nothing is loaded.
// CHARS and CARS are also what the page shows for choosing.
export const CHARS = [
  { id: 'vlad', kind: 'Classic vampire', name: 'Vlad', sex: 'm', text: 'The hungry vampire himself.' },
  { id: 'nocta', kind: 'Classic vampire', name: 'Nocta', sex: 'f', text: 'She only races after sunset.' },
  { id: 'krix', kind: 'Insect vampire', name: 'Krix', sex: 'm', text: 'Four jaws, two fangs, no brakes.' },
  { id: 'vespira', kind: 'Insect vampire', name: 'Vespira', sex: 'f', text: 'A moth that flies towards blood, not light.' },
  { id: 'volt', kind: 'Cyborg vampire', name: 'Volt', sex: 'm', text: 'Half vampire, half machine. Charges at night.' },
  { id: 'nyx', kind: 'Cyborg vampire', name: 'Nyx', sex: 'f', text: 'Her left eye sees in the dark. The right one too.' },
  { id: 'ssar', kind: 'Lizard vampire', name: 'Ssar', sex: 'm', text: 'Cold blood. Prefers it warm.' },
  { id: 'zsira', kind: 'Lizard vampire', name: 'Zsira', sex: 'f', text: 'Opens her frill when somebody overtakes.' },
  { id: 'gogmog', kind: 'Two-headed vampire', name: 'Gog and Mog', sex: 'm', text: 'One eye each. They argue about left and right.' },
  { id: 'idada', kind: 'Two-headed vampire', name: 'Ida and Ada', sex: 'f', text: 'Two heads, two eyes, one driving licence.' },
  { id: 'ramor', kind: 'Minotaur vampire', name: 'Asterion', sex: 'm', text: 'Got out of the labyrinth. Straight through the walls.' },
  { id: 'capra', kind: 'Horned vampire', name: 'Capra', sex: 'f', text: 'Elegant, until somebody touches her horns.' }
];
// ammo: how a shot looks (see AMMO); col: its colour; hides: the driver is inside and cannot be seen
export const CARS = [
  { id: 'bike', name: 'Hover bike', ammo: 'pulse', shoots: 'pulse lasers', text: 'The classic.', paint: '#7d8a5a', trim: '#d8492c' },
  { id: 'insect', name: 'Insectoid', ammo: 'spike', shoots: 'spikes', text: 'Half beetle, half engine.', paint: '#3f8f3a', trim: '#c8e04a' },
  { id: 'egg', name: 'Silver egg', ammo: 'blue', shoots: 'blue plasma balls', text: 'Solid silver, perfectly smooth. Nobody knows who is inside.', paint: '#dfe4ec', trim: '#58b8ff', hides: true },
  { id: 'surf', name: 'Flying surfboard', ammo: 'ray', shoots: 'one long laser beam', text: 'For everyone who likes to stand. Hold the button and keep the beam on the target.', paint: '#ff7a3a', trim: '#ffe04a' },
  { id: 'trex', name: 'T-rex skull', ammo: 'green', shoots: 'green plasma balls', text: '66 million years old, and still hungry.', paint: '#bd9668', trim: '#4aff7a' },
  { id: 'cube', name: 'Perfect cube', ammo: 'red', shoots: 'red plasma balls', text: 'Every side is the front. Do not spill anything on it.', paint: '#1d2a24', trim: '#ff3a3a', hides: true },
  { id: 'bat', name: 'Bat glider', ammo: 'ring', shoots: 'sound rings', text: 'Screams so high that only the target hears it.', paint: '#5a2a7a', trim: '#ff5a9a' },
  { id: 'squid', name: 'Flying squid', ammo: 'ink', shoots: 'ink blobs', text: 'Ten arms, no brakes, very good eyes.', paint: '#e0506e', trim: '#ffc2a8' },
  { id: 'saucer', name: 'Flying saucer', ammo: 'bolt', shoots: 'lightning', text: 'Borrowed. The owner does not know yet.', paint: '#8f9db4', trim: '#5affd0' },
  { id: 'skull', name: 'Dragon skull', ammo: 'fire', shoots: 'fireballs', text: 'The dragon is gone. The fire is not.', paint: '#d8cba8', trim: '#ff7a1a' }
];
export const AMMO = { pulse: null, spike: '#d8f06a', blue: '#3a8cff', ray: '#ff3ad0', green: '#3dff6a', red: '#ff2f2f', ring: '#d08aff', ink: '#9a6aff', bolt: '#7ae8ff', fire: '#ff8a1e' };
export const charOf = id => CHARS.find(c => c.id === id) || CHARS[0];
export const carOf = id => CARS.find(c => c.id === id) || CARS[0];

const LOOKS = { // for the small figure in the race
  vlad: { skin: '#ead6d2', suit: '#26252e', hair: '#1d171b', cape: '#1c1622', lining: '#b01020' },
  nocta: { skin: '#f0dadc', suit: '#8a1028', hair: '#2a1424', cape: '#1e1424', lining: '#c01430' },
  krix: { skin: '#5f8a6c', suit: '#355c4c', hair: '#8a2c2c', cape: '#24483e', lining: '#d8a040', eye: '#ff9a20' },
  vespira: { skin: '#a068c8', suit: '#5c3290', hair: '#fbe6d8', cape: '#7a48b0', lining: '#ff5a90', eye: '#ff4a90' },
  volt: { skin: '#4c4248', suit: '#4a505e', hair: '#24262e', cape: '#4a505e', lining: '#b01226', lamp: '#4ac8ff', bare: true },
  nyx: { skin: '#9486a6', suit: '#2c2840', hair: '#24202e', cape: '#161422', lining: '#b81448' },
  ssar: { skin: '#5a7c34', suit: '#a4482a', hair: '#e6cd96', cape: '#2a1c1a', lining: '#a81820' },
  zsira: { skin: '#1f7f8c', suit: '#6e143e', hair: '#ffd68c', cape: '#1c2c40', lining: '#eb5a38' },
  gogmog: { skin: '#7882b4', skin2: '#4a8a90', fur: '#a8927c', suit: '#4a3028', hair: '#1e182c', cape: '#241630', lining: '#b01a30' },
  idada: { skin: '#c07aa0', skin2: '#8a5cb0', fur: '#9a60b0', suit: '#48206a', hair: '#7a3aa0', hair2: '#ff8040', cape: '#2a1640', lining: '#cc2454' },
  ramor: { skin: '#3c2c2a', suit: '#5e4032', hair: '#7a4c30', fur: '#b8a48c', cape: '#4a5060', lining: '#a81420', horn: '#cbbd9c', legs: '#2e2628', bare: true },
  capra: { skin: '#7a4078', suit: '#5e1222', hair: '#f0eaf6', cape: '#241630', lining: '#c01838', horn: '#382a30' }
};

// THREE: the library; ink: the material for the outlines (or null); glowTex: a soft round spot; mirror: what polished metal reflects; polish: the same for plain silver
export function makeFleet({ THREE, ink, glowTex, mirror, polish }) {
  const V = (x, y, z) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), PI = Math.PI, clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const M = {
    gloss: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 90, specular: '#3a3a3a' }), matte: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 16, specular: '#262626' }),
    metal: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 130, specular: '#8a8a8a', envMap: mirror || null, combine: THREE.MixOperation, reflectivity: .17 }), chrome: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 160, specular: '#ffffff', envMap: mirror || null, combine: THREE.MixOperation, reflectivity: .72 }),
    silver: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 220, specular: '#ffffff', envMap: polish || mirror || null, combine: THREE.MixOperation, reflectivity: .78 }),
    glass: new THREE.MeshPhongMaterial({ color: '#a8dcec', shininess: 160, specular: '#ffffff', transparent: true, opacity: .26, side: THREE.DoubleSide, depthWrite: false }), glow: new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false }), wing: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 60, specular: '#446', side: THREE.DoubleSide, transparent: true, opacity: .55, depthWrite: false }) };
  // several shapes as one, each with its own colour
  function join(list) {
    let nv = 0, ni = 0; for (const [g] of list) { nv += g.attributes.position.count; ni += g.index ? g.index.count : g.attributes.position.count; }
    const P = new Float32Array(nv * 3), N = new Float32Array(nv * 3), C = new Float32Array(nv * 3), I = new Uint32Array(ni), c = new THREE.Color(); let v = 0, k = 0;
    for (const [g, col] of list) { const n = g.attributes.position.count; P.set(g.attributes.position.array, v * 3); N.set(g.attributes.normal.array, v * 3); c.set(col || '#ffffff'); for (let i = 0; i < n; i++) { C[(v + i) * 3] = c.r; C[(v + i) * 3 + 1] = c.g; C[(v + i) * 3 + 2] = c.b; } if (g.index) for (let i = 0; i < g.index.count; i++) I[k++] = v + g.index.array[i]; else for (let i = 0; i < n; i++) I[k++] = v + i; v += n; g.dispose(); }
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
  const flat = (pts, th = .035, bevel = .015) => { const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(p => new THREE.Vector2(...p))), { depth: th, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 1 }); g.translate(0, 0, -th / 2); return g; };
  // a sheet of cloth between rows of points, with two sides
  const cloth = rows => { const pos = [], idx = [], m = rows[0].length; for (const r of rows) for (const p of r) pos.push(...p); for (let i = 0; i < rows.length - 1; i++) for (let j = 0; j < m - 1; j++) { const a = i * m + j, b = a + 1, c = a + m, d = c + 1; idx.push(a, b, c, b, d, c); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; };
  const flip = g => { const h = g.clone(), I = h.index.array, N = h.attributes.normal.array; for (let i = 0; i < I.length; i += 3) { const t = I[i]; I[i] = I[i + 1]; I[i + 1] = t; } for (let i = 0; i < N.length; i++) N[i] = -N[i]; return h; };

  class Parts { // collects shapes by material
    constructor(at = null) { this.l = {}; this.at = at; }
    put(m, col, g, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) { if (x || y || z || rx || ry || rz) g.applyMatrix4(new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V(1, 1, 1))); if (this.at) g.applyMatrix4(this.at); (this.l[m] = this.l[m] || []).push([g, col]); return this; }
    limb(m, col, a, b, r0, r1 = r0) { this.put(m, col, spike(a, b, r0, r1, 10)); this.put(m, col, ball(r0, 1, 1, 1, 10), ...a); this.put(m, col, ball(r1, 1, 1, 1, 10), ...b); }
    into(group, outline = true) {
      const solid = ['gloss', 'matte', 'metal', 'chrome', 'silver']; if (outline && ink) { const L = solid.flatMap(k => (this.l[k] || []).filter(e => !e[0].userData.noInk).map(([g]) => [g.clone(), null])); if (L.length) { const o = new THREE.Mesh(join(L), ink); o.userData.ink = true; group.add(o); } }
      for (const k in this.l) { const m = new THREE.Mesh(join(this.l[k]), M[k]); m.castShadow = solid.includes(k); if (k === 'glass') m.renderOrder = 3; group.add(m); } return group;
    }
  }

  // ------------------------------------------------------------ the driver
  // hip: where they sit or stand; lean: how far forward; hands and feet: where they are (the right one, the left is mirrored)
  function rider(B, who, { hip = [0, .5, -.42], lean = .72, hands = [.43, .58, .76], feet = [.36, 0, -.2], knee = .3, scale = 1, yaw = 0, at = [0, 0, 0], legs = true, cape = 1, left = null, leftFoot = null } = {}) { if (!who) return; // an empty vehicle, for its picture
    const L = LOOKS[who] || LOOKS.vlad, fem = charOf(who).sex === 'f', kind = charOf(who).kind, P = new Parts(new THREE.Matrix4().compose(V(...at), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, yaw, 0)), V(scale, scale, scale))); P.l = B.l;
    const c = Math.cos(lean), s = Math.sin(lean), T = (x, y, z) => [hip[0] + x, hip[1] + y * c - z * s, hip[2] + y * s + z * c], w = fem ? .84 : 1, armour = /Insect|Cyborg|Lizard/.test(kind) && !(who === 'zsira'), body = armour ? 'gloss' : 'matte';
    P.put(body, L.suit, loft([[-.1, 0, .12 * w, .1], [0, 0, .2 * w, .155], [.18, 0, (fem ? .145 : .19), .135], [.4, .015, .24 * w, .17], [.57, .015, .245 * w, .15], [.68, .01, .1, .08]].map(a => [...a.slice(0, 4), 2.3]), 14, 2), ...hip, -PI / 2 + lean + 0, 0, 0); // built along z, turned up
    for (const sd of [-1, 1]) {
      const H = sd < 0 && left ? left : hands, F = sd < 0 && leftFoot ? leftFoot : feet, sh = T(sd * .24 * w, .55, 0), hd = [sd < 0 && left ? H[0] : sd * H[0], H[1], H[2]], el = [(sh[0] + hd[0]) / 2 + sd * .09, (sh[1] + hd[1]) / 2 - .09, (sh[2] + hd[2]) / 2 - .02];
      P.limb(body, L.suit, sh, el, .098 * w, .075); P.limb(body, L.suit, el, hd, .072, .052); P.put('matte', L.skin, ball(.068, 1, 1, 1.1, 10), ...hd); P.put(armour ? 'metal' : 'matte', armour ? '#8a90a0' : L.cape, ball(.13 * w, 1.1, .75, 1, 10), ...T(sd * .25 * w, .59, 0));
      if (legs) { const ft = [sd < 0 && leftFoot ? F[0] : sd * F[0], F[1], F[2]], th = [hip[0] + sd * .13, hip[1], hip[2]], kn = [(th[0] + ft[0]) / 2 + sd * .06, (th[1] + ft[1]) / 2 + knee * .35, (th[2] + ft[2]) / 2 + knee]; P.limb(body, L.legs || L.suit, th, kn, .13 * w, .1); P.limb(body, L.legs || L.suit, kn, ft, .095, .07); P.put('matte', '#17151c', loft([[.2, -.05, .03, .03], [.1, -.03, .062, .055], [-.08, -.02, .066, .075], [-.14, -.02, .04, .05]], 10, 2), ...ft); }
    }
    const nk = T(0, .72, 0), hc = [nk[0], nk[1] + .2, nk[2] + .1]; if (kind !== 'Two-headed vampire') P.limb('matte', L.skin, T(0, .6, 0), [hc[0], hc[1] - .1, hc[2] - .02], .085 * w, .08 * w);
    // cape and collar: black outside, red inside
    if (cape && !L.bare) {
      const rows = []; for (let i = 0; i <= 5; i++) { const t = i / 5, wd = .27 + .2 * t; rows.push(Array.from({ length: 9 }, (_, j) => { const u = j / 4 - 1, a = T(0, .62, -.13); return [a[0] + u * wd * w, a[1] - t * .62 * cape + .05 * Math.cos(u * 6 + 1) * t, a[2] - t * .62 * cape - (1 - u * u) * .07 - .03 * Math.sin(u * 7) * t]; })); }
      const g = cloth(rows); P.put('matte', L.cape, g.clone()); const hem = cloth([4.55, 5].map(q => rows[4].map((p, j) => { const u = q - 4, r = rows[5][j]; return [p[0] + (r[0] - p[0]) * u, p[1] + (r[1] - p[1]) * u - .004, p[2] + (r[2] - p[2]) * u - .012]; }))); hem.userData.noInk = true; P.put('matte', L.lining, hem); const g2 = flip(g); g2.translate(0, 0, .012); g2.userData.noInk = true; P.put('matte', L.lining, g2); g.dispose();
      const ring = (r, e) => { const R2 = []; for (let i = 0; i <= 2; i++) { const t = i / 2; R2.push(Array.from({ length: 11 }, (_, j) => { const a = (j / 10 - .5) * 3.9, r2 = r + t * .085, b = T(0, .63, 0); return [b[0] + Math.sin(a) * r2 * 1.1, b[1] + t * (.17 + .07 * Math.abs(Math.sin(a))), b[2] - Math.cos(a) * r2 - e]; })); } return cloth(R2); };
      const c1 = ring(.135, 0); P.put('matte', L.cape, c1.clone()); const c2 = flip(c1); c2.userData.noInk = true; P.put('matte', L.lining, c2); c1.dispose();
    }
    const h = (m, col, g, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => P.put(m, col, g, hc[0] + x, hc[1] + y, hc[2] + z, rx, ry, rz);
    const skull = (x, y, k = 1) => { h('matte', L.skin, ball(.19 * k, .95, 1.06, 1.05, 16), x, y, 0); h('matte', L.skin, ball(.12 * k, .95, .9, 1), x, y - .1 * k, .06); };
    const ears = (x, y, k = 1, sides = [-1, 1]) => { for (const sd of sides) h('matte', L.skin, spike([sd * .15 * k, -.02, -.01], [sd * .32 * k, .13 * k, -.07], .05 * k, .004, 6), x, y, 0); };
    const eyes = (x, y, col = '#ff2a1a', r = .032, sides = [-1, 1], dx = .075) => { for (const sd of sides) h('glow', col, ball(r, 1, 1, .6, 8), x + sd * dx, y + .015, .185); };
    const longHair = (col, x = 0, y = 0) => { h('gloss', col, ball(.212, 1.02, 1.05, 1, 16), x, y + .03, -.03); h('gloss', col, loft([[.05, 0, .2, .1], [-.2, .02, .225, .1, 2.4], [-.45, .06, .2, .08, 2.4], [-.68, .14, .08, .03]], 14, 3), x, y, -.12, -PI / 2, 0, PI); };
    const fangs = (x = 0, y = 0) => { for (const sd of [-1, 1]) h('matte', '#ffffff', spike([sd * .035, -.12, .175], [sd * .035, -.185, .18], .013, .002, 5), x, y, 0); };
    const horns = (r, k) => { for (const sd of [-1, 1]) { const pts = []; for (let i = 0; i <= 16; i++) { const t = i / 16, a = 1.9 - t * 6, q = (.19 - .1 * t) * k; pts.push([sd * (.15 + .16 * t * t + .05 * t), .08 + q * Math.sin(a), -.03 + q * Math.cos(a)]); } h('matte', L.horn, tube(pts, r, .012, 26, 8)); } };
    if (kind === 'Classic vampire') { skull(0, 0); ears(0, 0); eyes(0, 0); if (fem) longHair(L.hair); else { h('gloss', L.hair, ball(.215, 1, 1.02, 1, 16), 0, .045, -.035); h('gloss', L.hair, ball(.13, 1, .9, .8), .02, .16, .08); h('matte', L.hair, ball(.14, .95, 1, .85), 0, -.13, .07); } fangs(); }
    else if (kind === 'Insect vampire') {
      h('gloss', L.skin, ball(.19, 1, 1, 1, 16), 0, .02, 0); h('gloss', L.skin, ball(.1, .9, 1.3, 1), 0, -.14, .09); if (!fem) { h('gloss', L.skin, ball(.17, 1, .95, 1.15, 14), 0, .11, -.02); for (const sd of [-1, 1]) h('gloss', L.skin, tube([[sd * .1, -.08, .13], [sd * .23, -.17, .2], [sd * .15, -.3, .25], [sd * .03, -.34, .27]], .055, .008, 14, 7)); }
      for (const sd of [-1, 1]) { h(fem ? 'gloss' : 'glow', L.eye, fem ? ball(.115, .85, 1.1, 1, 12) : ball(.05, 1.3, .6, .8, 10), sd * (fem ? .14 : .115), fem ? .05 : .03, fem ? .07 : .15); h('gloss', L.hair, tube([[sd * .06, .18, .02], [sd * .12, .4, .1], [sd * .34, .46, .02]], .02, .007, 10, 6)); if (fem) for (let i = 1; i < 7; i++) { const t = i / 7, x = sd * (.08 + .26 * t), y = .3 + .17 * t, l = .1 * Math.sin(t * 2.8) + .02; h('matte', L.hair, spike([x, y - l, .07], [x, y + l, .07], .009, .009, 4)); } h('matte', '#f4e8c8', spike([sd * .05, -.2, .12], [sd * .02, -.29, .14], .02, .003, 5)); }
      if (fem) { for (let i = 0; i < 9; i++) { const a = i / 9 * PI * 2, b = T(0, .64, 0); P.put('matte', L.hair, ball(.1, 1, .85, 1, 8), b[0] + Math.sin(a) * .15, b[1], b[2] + Math.cos(a) * .13); } } else for (let i = 0; i < 3; i++) h('matte', '#f0dca8', spike([0, .19 - .07 * i, -.05 - .07 * i], [0, .34 - .09 * i, -.13 - .11 * i], .035, .004, 6));
    } else if (kind === 'Cyborg vampire') {
      skull(0, 0); ears(0, 0, .9, [1]); eyes(0, 0, '#ff2a1a', .032, [1]); h('metal', '#565c6a', ball(.2, .97, 1.06, 1.05, 16).translate(0, 0, 0), -.012, .004, -.012); h('matte', L.skin, ball(.195, .95, 1.06, 1.05, 14), .022, 0, .01); h('metal', '#555c6e', new THREE.TorusGeometry(.055, .016, 6, 12), -.08, .02, .185); h('glow', L.lamp || '#ff3a3a', ball(.036, 1, 1, .6, 8), -.08, .02, .19); fangs();
      // bald, with tubes from the back of the jaw and the head into the neck
      const hose = (p, r) => { h('gloss', '#5a6070', tube(p, r, r, 14, 7)); h('metal', '#8a92a6', ball(r * 1.5, 1, 1, 1, 8), ...p[0]); };
      for (const sd of [-1, 1]) { hose([[sd * .14, -.08, .1], [sd * .25, -.18, .14], [sd * .22, -.3, .08], [sd * .07, -.34, .02]], .028); hose([[sd * .1, -.04, -.17], [sd * .16, -.14, -.25], [sd * .12, -.27, -.2], [sd * .04, -.32, -.08]], .028); h('matte', '#e02a30', tube([[sd * .1, -.15, .13], [sd * .16, -.25, .17], [sd * .05, -.33, .08]], .011, .011, 10, 5)); h('metal', '#8a92a6', ball(.07, .5, 1, 1, 10), sd * .2, 0, -.02); }
      const b = T(0, .3, -.17); P.put('metal', '#7a8296', ball(.12, 1, 1.4, .6, 12), ...b); P.put('glow', '#ff3040', ball(.05, 1, 1, .8, 8), b[0], b[1], b[2] - .08);
    } else if (kind === 'Lizard vampire') {
      h('matte', L.skin, ball(.18, .95, .95, 1.15, 16)); h('matte', L.skin, loft([[.0, 0, .14, .12], [.18, -.02, .11, .085, 2.4], [.34, -.03, .08, .06, 2.4], [.39, -.03, .03, .03]], 12, 3), 0, -.03, .06); for (const sd of [-1, 1]) { h('glow', '#ffc41e', ball(.034, .7, 1, 1, 8), sd * .125, .075, .11); h('matte', '#ffffff', spike([sd * .06, -.08, .36], [sd * .06, -.16, .37], .014, .002, 5)); }
      if (fem) { const g = new THREE.CircleGeometry(.4, 22), Q = g.attributes.position; for (let i = 1; i < Q.count; i++) { const k = i % 2 ? 1 : .9; Q.setXYZ(i, Q.getX(i) * k, Q.getY(i) * k, i % 2 ? .02 : -.03); } g.computeVertexNormals(); const g2 = flip(g); g2.translate(0, 0, -.012); h('matte', '#f0643c', g, 0, .03, -.08, -.15); h('matte', '#2a8ab8', g2, 0, .03, -.08, -.15); for (let i = 0; i < 11; i++) { const a = (i / 11) * PI * 2 + PI / 2; h('matte', L.hair, spike([Math.cos(a) * .12, .03 + Math.sin(a) * .12, -.06], [Math.cos(a) * .43, .03 + Math.sin(a) * .43, -.13], .017, .006, 5)); } }
      else { h('matte', L.skin, ball(.14, 1, 1.05, 1.1, 14), 0, .13, -.03); for (const sd of [-1, 1]) { h('matte', L.skin, tube([[sd * .03, .07, .2], [sd * .17, .15, .08]], .045, .04, 6, 7)); for (const [x, y, z, X, Y, Z] of [[.05, .24, -.04, .08, .4, -.02], [.13, .18, -.08, .26, .32, -.06], [.16, .08, -.1, .33, .14, -.05]]) h('matte', L.hair, spike([sd * x, y, z], [sd * X, Y, Z], .036, .003, 6)); } }
      for (let i = -3; i < 4; i++) h('matte', '#ffffff', spike([i * .026, -.055, .39 - .012 * i * i], [i * .026, -.1, .395 - .012 * i * i], .013, .002, 4));
      P.put('matte', L.skin, tube([[hip[0], hip[1] - .02, hip[2] - .1], [hip[0] + .05, hip[1] - .1, hip[2] - .45], [hip[0] + .25, hip[1] + .02, hip[2] - .8], [hip[0] + .3, hip[1] + .25, hip[2] - .98]], .095, .012, 16, 8));
    } else if (kind === 'Two-headed vampire') {
      const skin = L.skin; for (const [x, k] of [[-.23, 0], [.23, 1]]) { const y = fem ? .2 - k * .1 : .08 + k * .16; L.skin = k ? L.skin2 : skin; const n = tube([T(x * .3, .55, 0), [hc[0] + x * .9, hc[1] - .16, hc[2] + .05], [hc[0] + x * 1.1, hc[1] + y * .4 - .03, hc[2] - .07], [hc[0] + x, hc[1] + y - .06, hc[2] - .02]], .08, .062, 14, 8); P.put('matte', L.skin, n); for (let i = 0; i < 3; i++) h('matte', '#d69a3a', new THREE.TorusGeometry(.082, .014, 6, 14), x * .72, -.24 + i * .035, .03, PI / 2); skull(x, y, .88); ears(x, y, .95); h('matte', '#ffffff', ball(.08, 1, 1, .7, 10), x, y + .035, .135); h('glow', fem ? '#3ad27a' : '#ffb41e', ball(.038, 1, 1, .5, 8), x, y + .035, .195); h('matte', L.skin, ball(.035, .8, 1.5, 1, 8), x, y - .07, .18); fangs(x, y + .0); }
      L.skin = skin; for (const sd of [-1, 1]) for (let i = 0; i < 7; i++) { const a = i / 6 * 2.6 - 1.3, q = T(sd * (.2 + .1 * Math.cos(a)), .6, 0), z = Math.sin(a) * .15; P.put('matte', L.fur, spike([q[0], q[1] + .03, q[2] + z], [q[0] + sd * .13, q[1] - .13, q[2] + z * 1.7], .085, .008, 6)); }
      if (fem) { h('gloss', L.hair, ball(.186, 1.02, 1, 1, 14), -.23, .25, -.035); h('gloss', L.hair, tube([[-.38, .24, -.06], [-.5, .02, -.1], [-.46, -.32, -.14]], .06, .02, 10, 8)); for (let i = 0; i < 6; i++) h('matte', L.hair2, spike([.23, .2 + .05 * Math.sin(i * .6), .1 - .055 * i], [.23, .5 - .02 * Math.abs(i - 2), .12 - .085 * i], .045, .004, 5)); }
      else { for (let i = 0; i < 5; i++) h('matte', '#e8dcc0', spike([.23 + (i - 2) * .06, .38, .02], [.23 + (i - 2) * .13, .58 - .03 * Math.abs(i - 2), 0], .03, .003, 5)); h('matte', '#e8e4f0', spike([-.23, -.08, .13], [-.23, -.32, .15], .045, .006, 7)); for (let i = 0; i < 3; i++) h('matte', '#e8dcc0', spike([-.23, .26 - .02 * i, .04 - .08 * i], [-.23, .36 - .03 * i, .0 - .11 * i], .03, .003, 5)); }
    } else if (kind === 'Minotaur vampire') {
      h('matte', L.skin, ball(.18, 1, 1, 1.1, 16), 0, .04, -.02); h('matte', L.skin, loft([[.02, .02, .15, .14], [.16, -.05, .12, .11, 2.3], [.29, -.11, .1, .085, 2.4], [.34, -.12, .05, .04]], 12, 3), 0, -.02, .04); h('gloss', '#17121a', ball(.085, 1.15, .75, .6, 12), 0, -.12, .36);
      for (const sd of [-1, 1]) { h('glow', '#ff4a18', ball(.026, 1.2, .8, .8, 8), sd * .105, .06, .15); h('matte', L.skin, tube([[sd * .02, .1, .19], [sd * .16, .13, .12]], .035, .025, 6, 7)); h('matte', '#ffffff', spike([sd * .075, -.15, .33], [sd * .075, -.24, .35], .017, .002, 5)); h('matte', L.skin, spike([sd * .15, .06, -.03], [sd * .36, 0, -.05], .055, .006, 7));
        h('matte', L.horn, tube([[sd * .1, .17, -.03], [sd * .33, .16, -.05], [sd * .52, .26, 0], [sd * .55, .46, .05], [sd * .45, .64, .08]], .082, .008, 24, 9)); h('matte', '#d69a3a', new THREE.TorusGeometry(.062, .014, 6, 14), sd * .43, .195, -.025, 0, sd * PI / 2 - sd * .3, 0); }
      h('matte', '#d69a3a', flat([[0, -.16], [.03, -.12], [.075, .05], [.045, .14], [-.045, .14], [-.075, .05], [-.03, -.12]], .03), 0, .1, .2, -.35);
      for (let i = 0; i < 18; i++) { const a = (i / 18) * PI * 2, z = Math.cos(a), x = Math.sin(a); if (z > .75) continue; h('matte', L.hair, spike([x * .15, .06 + .03 * (i % 2), z * .13 - .05], [x * .27, -.34 - .07 * (i % 3), z * .2 - .04], .085, .01, 6)); } for (let i = -1; i < 2; i++) { h('matte', L.hair, spike([i * .06, -.16, .16], [i * .04, -.44 + .06 * Math.abs(i), .2], .06, .008, 7)); h('matte', L.hair, spike([i * .06, .18, .0], [i * .09, .3, .1], .055, .006, 6)); }
      const w0 = T(0, .1, 0), hp = T(0, -.02, 0); P.put('matte', '#2e2628', ball(.235, 1.05, .8, .95, 14), ...hp); P.put('matte', '#d69a3a', new THREE.TorusGeometry(.2, .03, 7, 22).scale(1, .82, 1), ...w0, PI / 2 + lean); P.limb('matte', '#241a1c', T(-.2, .6, .1), T(.17, .16, .17), .035, .035); P.limb('matte', '#241a1c', T(-.2, .6, -.14), T(.17, .16, -.15), .035, .035);
      const q = T(-.27, .6, 0), m = T(.28, .6, 0); for (let i = 0; i < 10; i++) { const a = i / 10 * PI * 2; P.put('matte', L.fur, spike([q[0] + Math.cos(a) * .05, q[1] + .06, q[2] + Math.sin(a) * .06], [q[0] + Math.cos(a) * .2 - .05, q[1] - .16, q[2] + Math.sin(a) * .2], .1, .01, 6)); } // pelt
      for (let i = 0; i < 3; i++) { P.put('metal', '#59606e', ball(.17 - .015 * i, 1.05, .62, 1.05, 14), m[0] + .055 * i, m[1] + .03 - .075 * i, m[2]); P.put('matte', '#d69a3a', new THREE.TorusGeometry(.17 - .015 * i, .011, 5, 20), m[0] + .055 * i, m[1] + .015 - .075 * i, m[2], PI / 2 - .1, .25, 0); }
    } else { skull(0, 0); eyes(0, 0, fem ? '#ff3a30' : '#ffc41e'); fangs(); for (const sd of [-1, 1]) h('matte', L.skin, ball(.07, 1.7, .6, .5, 8), sd * .24, -.05, 0, 0, 0, sd * -.4); if (fem) longHair(L.hair); else { for (let i = 0; i < 16; i++) { const a = i * 2.4, r = Math.sqrt((i + .5) / 16) * 1.5; const n = [Math.sin(r) * Math.sin(a), Math.cos(r), Math.sin(r) * Math.cos(a) * .8 - .2]; h('matte', L.hair, ball(.07, 1, 1, 1, 8), n[0] * .17, n[1] * .18 + .02, n[2] * .18 - .02); } h('matte', L.hair, spike([0, -.17, .12], [0, -.36, .13], .06, .008, 8)); } horns(fem ? .076 : .084, fem ? 1.3 : 1.45); }
  }

  // ------------------------------------------------------------ the vehicles. Each gives back its jets [x, y, z, size] and moving parts
  const jet = (B, x, y, z, r, metal = '#aab2be', dark = '#23282c') => { B.put('metal', metal, new THREE.CylinderGeometry(r * 1.05, r * .85, r * 1.5, 16, 1, true), x, y, z, PI / 2); B.put('metal', metal, new THREE.TorusGeometry(r * .86, r * .12, 6, 16), x, y, z - r * .75); B.put('glow', '#ffc27a', new THREE.CircleGeometry(r * .8, 14), x, y, z - r * .55, 0, PI); B.put('matte', dark, ball(r * .9, 1, 1, .5, 12), x, y, z + r * .6); };
  const BUILD = {
    bike(B, who, C) {
      const D = '#23282c', T = '#f2efe6';
      B.put('gloss', C.paint, loft([[2.45, -.06, .02, .02], [2.2, -.03, .13, .08], [1.6, .04, .27, .19, 2.3], [.9, .1, .36, .29, 2.5], [.2, .05, .36, .25, 2.6], [-.6, .06, .33, .25, 2.5], [-1.2, .14, .25, .2, 2.3], [-1.75, .22, .1, .1]], 20)); B.put('matte', D, loft([[1.5, -.14, .1, .06], [.9, -.2, .36, .13, 3], [-.4, -.22, .4, .14, 3], [-1.2, -.16, .3, .1, 3], [-1.5, -.1, .1, .05]])); B.put('gloss', C.trim, loft([[2.3, .03, .015, .02], [1.7, .2, .05, .04], [1, .37, .065, .035], [.7, .39, .05, .03]], 10));
      for (const s of [-1, 1]) {
        B.put('glow', '#ffe2a8', ball(.05, 1, 1, 1, 8), s * .15, -.02, 2.02); B.put('matte', D, loft([[1.35, .06, .02, .08, 2, s * .34], [1.1, .06, .07, .14, 3, s * .37], [.5, .04, .07, .13, 3, s * .4], [.1, .02, .02, .06, 2, s * .37]], 10, 2));
        B.put('gloss', C.paint, loft([[-.35, -.04, .13, .13, 2, s * .5], [-.6, -.04, .205, .205, 2, s * .5], [-1.15, -.04, .225, .225, 2, s * .5], [-1.62, -.04, .19, .19, 2, s * .5]])); B.put('metal', '#b4bcc4', new THREE.TorusGeometry(.135, .032, 6, 18), s * .5, -.04, -.36); jet(B, s * .5, -.04, -1.74, .18);
        B.put('gloss', C.paint, flat([[0, .35], [.92, -.35], [.98, -.78], [.3, -.62], [0, -.55]].map(p => [p[0] * s, p[1]])), s * .62, 0, -.95, PI / 2); B.put('gloss', C.trim, flat([[-.34, 0], [.1, 0], [-.1, .42], [-.42, .5]], .02), s * 1.58, .02, -1.36, 0, -PI / 2, 0); B.put('glow', C.light, new THREE.BoxGeometry(.03, .025, .34), s * 1.6, .03, -1.38);
        B.limb('metal', '#b4bcc4', [s * .06, .48, 1], [s * .36, .56, .86], .022); B.limb('matte', D, [s * .36, .56, .86], [s * .5, .55, .76], .035);
        B.put('metal', '#b4bcc4', new THREE.BoxGeometry(.2, .05, .3), s * .32, -.03, 1.12); B.put('matte', D, new THREE.CylinderGeometry(.062, .085, .72, 12), s * .42, -.03, 1.2, PI / 2); B.put('metal', '#b4bcc4', new THREE.CylinderGeometry(.034, .034, .56, 10), s * .42, -.03, 1.8, PI / 2); for (const z of [1.62, 1.78]) B.put('glow', C.light, new THREE.TorusGeometry(.05, .014, 6, 12), s * .42, -.03, z);
      }
      B.put('gloss', C.paint, flat([[-.5, 0], [.25, 0], [-.35, .42], [-.6, .46]], .03), 0, .2, -1.35, 0, -PI / 2, 0); B.put('matte', D, loft([[.05, .32, .1, .05, 2.6], [-.3, .35, .2, .09, 2.6], [-.75, .4, .21, .1, 2.6], [-1.05, .47, .13, .09, 2.4]], 14)); B.put('glass', null, loft([[1.35, .3, .1, .03], [1.15, .42, .24, .14], [.95, .5, .3, .24], [.86, .52, .31, .27]], 16)); void T;
      rider(B, who); return { jets: [[-.5, -.04, -2.02], [.5, -.04, -2.02]] };
    },
    insect(B, who, C, G) {
      const D = '#1c2618', sh = C.paint;
      // abdomen in rings, middle, head
      for (let i = 0; i < 6; i++) { const t = i / 5; B.put('gloss', i % 2 ? sh : C.trim, ball(.36 - .19 * t * t, 1, .82, .72, 16), 0, .02 - .1 * t + .12 * t * t, -.62 - .29 * i); } B.put('matte', '#e8dcae', spike([0, .02, -2.1], [0, .1, -2.62], .07, .004));
      B.put('gloss', sh, loft([[1, .04, .16, .14], [.7, .08, .36, .28], [.1, .06, .42, .31], [-.5, .04, .3, .24], [-.8, .04, .14, .12]], 18)); B.put('gloss', C.trim, loft([[.95, .24, .02, .02], [.5, .355, .06, .03], [0, .365, .06, .03]], 8));
      B.put('gloss', sh, ball(.34, 1.05, .8, .95, 16), 0, .1, 1.42); B.put('gloss', D, ball(.16, 1.2, .7, .8), 0, -.02, 1.74);
      const wings = [];
      for (const s of [-1, 1]) {
        B.put('gloss', '#ff3a2a', ball(.2, .75, .95, 1.1, 14), s * .28, .2, 1.52); B.put('gloss', C.trim, tube([[s * .12, .34, 1.6], [s * .25, .72, 1.95], [s * .62, .8, 2.3]], .03, .01, 12, 6)); B.put('matte', '#e8dcae', tube([[s * .16, -.05, 1.75], [s * .3, -.1, 2.12], [s * .06, -.12, 2.4]], .065, .008, 10, 8)); // eyes, feelers, jaws
        for (let i = 0; i < 3; i++) { const z = .55 - i * .5; B.limb('gloss', D, [s * .34, -.05, z], [s * .82, .16 - .04 * i, z - .12], .05, .042); B.limb('gloss', sh, [s * .82, .16 - .04 * i, z - .12], [s * .98, -.38, z - .45], .045, .014); }
        B.put('metal', '#9aa28a', new THREE.CylinderGeometry(.045, .07, .6, 10), s * .3, -.12, 1.2, PI / 2); jet(B, s * .32, -.12, -.95, .13); B.put('glow', C.light, ball(.05, 1, 1, 1.6, 8), s * .4, .16, .3);
        for (let i = 0; i < 4; i++) B.put('matte', '#e8dcae', spike([s * .2, .24 - .02 * i, -.62 - .29 * i], [s * .34, .46 - .05 * i, -.76 - .29 * i], .045, .004, 6));
        const w = new THREE.Group(), W = new Parts(); w.position.set(s * .26, .3, -.12); W.put('wing', '#d8f4c8', flat([[0, 0], [.5, .22], [1.5, .1], [1.72, -.18], [1.4, -.42], [.5, -.3]].map(p => [p[0] * s, p[1]]), .012, 0), 0, 0, 0, PI / 2 + .1, 0, s * .18); W.put('wing', '#c8e8b8', flat([[0, 0], [.4, -.1], [1.1, -.45], [1.12, -.72], [.8, -.8], [.3, -.45]].map(p => [p[0] * s, p[1]]), .012, 0), 0, -.03, 0, PI / 2 + .1, 0, s * .1); W.into(w, false); G.add(w); wings.push([w, s]);
      }
      rider(B, who, { hip: [0, .52, -.35], hands: [.3, .5, .85], feet: [.46, -.05, -.05] }); return { jets: [[-.32, -.12, -1.12, .75], [.32, -.12, -1.12, .75]], anim: t => { for (const [w, s] of wings) w.rotation.z = s * (.22 + Math.sin(t * .055) * .3); } };
    },
    egg(B, who, C) { // lies on its side, the round end behind
      const pts = []; for (let i = 0; i <= 36; i++) { const a = i / 36 * PI, y = -Math.cos(a), r = Math.sin(a) * (y > 0 ? 1 - .16 * y * y : 1); pts.push(new THREE.Vector2(Math.max(.0005, r * .92), y * (y > 0 ? 1.56 : 1.18))); }
      const g = new THREE.LatheGeometry(pts, 48); g.computeVertexNormals(); B.put('silver', C.paint, g, 0, .36, -.1, PI / 2); return { jets: [[0, -.42, -.2, 1.2]], jetCol: '#58a8ff' };
    },
    surf(B, who, C) {
      B.put('gloss', C.paint, loft([[2.35, .16, .03, .02], [2.1, .08, .24, .035], [1.4, 0, .44, .055], [.3, -.03, .52, .06], [-.9, -.02, .47, .058], [-1.65, .03, .32, .045], [-1.95, .06, .12, .03]], 20, 4)); B.put('gloss', C.trim, loft([[2, .11, .02, .02], [1.3, .055, .07, .02], [-.9, .035, .07, .02], [-1.7, .075, .03, .015]], 8, 3));
      for (const s of [-1, 1]) { B.put('gloss', C.trim, loft([[1.7, .045, .02, .02, 2, s * .26], [.6, .02, .05, .025, 2, s * .38], [-.9, .02, .05, .025, 2, s * .36], [-1.5, .05, .02, .015, 2, s * .28]], 8, 3)); B.put('glow', C.light, loft([[2, .06, .012, .012, 2, s * .3], [1.4, -.01, .014, .014, 2, s * .47], [.3, -.04, .014, .014, 2, s * .55], [-.9, -.03, .014, .014, 2, s * .5], [-1.7, .02, .012, .012, 2, s * .31]], 6, 4)); B.put('gloss', '#22242e', flat([[0, 0], [.42, 0], [.05, -.42], [-.12, -.45]], .03), s * .28, -.02, -1.35, 0, PI / 2, 0); jet(B, s * .2, -.14, -1.35, .11); }
      B.put('gloss', '#22242e', flat([[0, 0], [.5, 0], [.05, -.36], [-.14, -.4]], .03), 0, -.02, -1.55, 0, PI / 2, 0); B.put('metal', '#b4bcc4', ball(.1, 1, .6, 1.6), 0, .16, 1.75); B.put('glow', AMMO.ray, ball(.05), 0, .17, 1.92); for (const z of [.45, -.55]) B.put('matte', '#2a2c36', new THREE.BoxGeometry(.7, .025, .34), 0, .04, z);
      rider(B, who, { hip: [0, .72, 0], lean: .2, hands: [.72, 1.18, .16], feet: [.5, .13, 0], knee: .3, yaw: 1.15, at: [0, 0, -.05] }); return { jets: [[-.2, -.14, -1.56, .6], [.2, -.14, -1.56, .6]], jetCol: '#ff6ad8' };
    },
    trex(B, who, C, G) { // the old skull of a tyrannosaur: deep and blunt, with banana teeth and a jaw that snaps
      const bone = C.paint, b2 = new THREE.Color(C.paint).multiplyScalar(.7), dark = '#1a0f0a', tooth = '#f6ead0', D = '#2a2620';
      B.put('matte', bone, loft([[2.12, .4, .12, .16], [2.0, .42, .25, .33, 2.8], [1.6, .47, .29, .4, 3], [1.15, .53, .33, .45, 3], [.8, .58, .45, .49, 2.8], [.4, .58, .62, .5, 2.7], [.02, .55, .64, .46, 2.7], [-.22, .5, .44, .34, 2.4]], 22));
      const jaw = new THREE.Group(), J = new Parts(); jaw.position.set(0, .16, .15); J.put('matte', b2, loft([[1.8, .0, .1, .08], [1.66, -.03, .22, .15, 2.7], [1.1, -.07, .28, .17, 2.8], [.5, -.02, .4, .2, 2.7], [.05, .02, .42, .16, 2.6], [-.12, .04, .3, .08]], 18)); 
      for (const s of [-1, 1]) {
        const hole = (x, y, z, p, q, r) => B.put('matte', dark, ball(1, p, q, r, 12), s * x, y, z); hole(.35, .56, 1.08, .07, .27, .27); hole(.3, .5, 1.52, .05, .12, .12); hole(.19, .62, 1.94, .09, .1, .13); hole(.54, .72, .5, .12, .19, .15); hole(.61, .52, .06, .09, .32, .17); hole(.56, .36, .5, .1, .1, .13); // windows of the skull, nose, eye
        B.put('glow', C.light, ball(.1, .7, 1, 1, 10), s * .61, .72, .54); B.put('matte', b2, tube([[s * .22, .96, 1.25], [s * .42, 1.06, .85], [s * .62, 1.0, .5], [s * .64, .84, .24]], .06, .1, 10, 8)); B.put('matte', b2, tube([[s * .36, .2, 1.1], [s * .55, .18, .6], [s * .66, .24, .1]], .05, .09, 8, 8));
        for (let i = 0; i < 9; i++) { const z = 1.98 - .15 * i, x = s * (.17 + .02 * i), l = [.14, .2, .28, .34, .3, .24, .26, .18, .12][i]; B.put('matte', tooth, tube([[x, .14, z], [x * 1.02, .14 - l * .6, z + .01], [x * .98, .14 - l, z - .05]], .05, .005, 5, 7)); }
        for (let i = 0; i < 8; i++) { const z = 1.66 - .15 * i, x = s * (.13 + .022 * i); J.put('matte', tooth, tube([[x, .05, z], [x, .14, z + .01], [x, .2 + .05 * (i % 2), z - .04]], .04, .005, 4, 6)); }
        J.put('matte', dark, ball(1, .05, .06, .14, 10), s * .4, .0, .45);
        B.put('metal', D, loft([[-.35, .06, .1, .1, 2, s * .56], [-.6, .06, .18, .18, 2, s * .56], [-1.3, .06, .17, .17, 2, s * .56]], 14, 2)); jet(B, s * .56, .06, -1.45, .16); B.put('glow', C.light, new THREE.BoxGeometry(.03, .03, .7), s * .72, .16, -.9); B.limb('metal', D, [s * .3, .25, -.1], [s * .5, .1, -.55], .06);
      }
      J.into(jaw); G.add(jaw);
      for (let i = 0; i < 6; i++) { const z = -.38 - .27 * i, k = 1.15 - .1 * i, y = .3 - .02 * i * i; B.put('matte', bone, ball(.16 * k, 1.2, 1, .8, 10), 0, y, z); B.put('matte', b2, spike([0, y + .08, z], [0, y + .3 * k, z - .1], .07, .02, 6)); } B.put('matte', '#3a241a', loft([[-.4, .58, .28, .06, 3], [-.8, .58, .32, .07, 3], [-1.25, .64, .26, .07, 3]], 14, 2));
      rider(B, who, { hip: [0, .8, -.82], lean: .3, hands: [.24, 1.1, -.05], feet: [.46, .2, -.7], knee: .2, cape: 1.05 }); return { jets: [[-.56, .06, -1.7, .9], [.56, .06, -1.7, .9]], jetCol: '#5aff8a', anim: t => { const k = Math.sin(t * .0042), q = Math.max(0, Math.sin(t * .0011)) > .93 ? Math.abs(Math.sin(t * .02)) : .55 + .12 * k; jaw.rotation.x = .1 + .26 * q; } };
    },
    cube(B, who, C) { // black edges and a different circuit board on every side
      const a = .86, BLACK = '#0b0c0e'; B.put('matte', BLACK, new THREE.BoxGeometry(a * 2 - .06, a * 2 - .06, a * 2 - .06), 0, .42, 0); const e = (x, y, z, sx, sy, sz) => B.put('gloss', BLACK, new THREE.BoxGeometry(sx, sy, sz), x, y + .42, z), w = .07;
      for (const s of [-1, 1]) for (const t of [-1, 1]) { e(s * a, t * a, 0, w, w, a * 2 + w); e(s * a, 0, t * a, w, a * 2 + w, w); e(0, s * a, t * a, a * 2 + w, w, w); }
      const N = 39, U = .04, GREENS = ['#2fe874', '#22b45c', '#1c9a4e'], DIR = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]];
      [[0, 0], [0, PI / 2], [0, PI], [0, -PI / 2], [PI / 2, 0], [-PI / 2, 0]].forEach(([rx, ry], side) => {
        let sd = 9176 + side * 7331; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647, ri = (p, q) => p + Math.floor(rnd() * (q - p + 1)), turn = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, 0));
        const add = (m, c, g, x, y, z) => B.put(m, c, g.translate(x * U, y * U, a - .03 + z).applyMatrix4(turn), 0, .42, 0), H = (N - 1) / 2, used = new Uint8Array(N * N), free = (x, y) => x >= 0 && y >= 0 && x < N && y < N && !used[y * N + x], take = (x, y) => { used[y * N + x] = 1; };
        add('matte', '#0f5a30', new THREE.BoxGeometry(1.64, 1.64, .03), 0, 0, 0);
        // chips and small parts wherever there is room
        const parts = [], place = (p, q, gap) => { for (let k = 0; k < 40; k++) { const x = ri(2, N - p - 2), y = ri(2, N - q - 2); let ok = true; for (let i = -gap; i < p + gap && ok; i++) for (let j = -gap; j < q + gap; j++) if (x + i >= 0 && y + j >= 0 && x + i < N && y + j < N && used[(y + j) * N + x + i]) { ok = false; break; } if (!ok) continue; for (let i = 0; i < p; i++) for (let j = 0; j < q; j++) take(x + i, y + j); parts.push([x, y, p, q]); return [x + (p - 1) / 2 - H, y + (q - 1) / 2 - H]; } return null; };
        const box = (p, q, gap, col, h, m = 'matte') => { const o = place(p, q, gap); if (o) add(m, col, new THREE.BoxGeometry(p * U, q * U, h), o[0], o[1], h / 2 + .01); return o; };
        const big = box(ri(11, 14), ri(9, 13), 0, '#15171a', .05); if (big) add('glow', C.light, new THREE.CircleGeometry(.05, 12), big[0] - 2.6, big[1] + 2.4, .066);
        box(ri(5, 7), ri(9, 12), 3, '#1c1f24', .045); box(ri(7, 10), ri(4, 5), 3, '#1c1f24', .045); if (side % 2) box(5, 5, 2, '#c9ced6', .06, 'metal'); const nChips = parts.length;
        for (let i = 0; i < 2 + side % 3; i++) { const o = place(3, 3, 1); if (o) add('gloss', ['#2c4a9a', '#1a1c20', '#c9a24a'][ri(0, 2)], new THREE.CylinderGeometry(.056, .056, .07, 12).rotateX(PI / 2), o[0], o[1], .045); } for (let i = 0; i < 6; i++) { const v = rnd() < .5; box(v ? 1 : 3, v ? 3 : 1, 1, ['#d8c9a0', '#3a3f46', '#a86a3a'][ri(0, 2)], .03); }
        // copper lines walk over the free squares, bend by 45 degrees and end in a ring
        const walk = (x, y, d, len, home) => { if (!free(x, y)) return; const P = [[x, y]]; take(x, y); let since = 0; while (len-- > 0) { const cand = since > 2 && rnd() < .3 ? [d + (rnd() < .5 ? 1 : 7), d, d + 1, d + 7] : [d, d + 1, d + 7]; let go = -1; for (const c of cand) { const [u, v] = DIR[c % 8]; if (free(x + u, y + v) && !(u && v && !free(x + u, y) && !free(x, y + v))) { go = c % 8; break; } } if (go < 0) break; if (go !== d) { P.push([x, y]); since = 0; } d = go; x += DIR[d][0]; y += DIR[d][1]; take(x, y); since++; } P.push([x, y]);
          const c = GREENS[ri(0, 2)], th = rnd() < .12 ? .034 : .02; for (let i = 0; i + 1 < P.length; i++) { const [x0, y0] = P[i], [x1, y1] = P[i + 1], l = Math.hypot(x1 - x0, y1 - y0) * U; if (l) add('glow', c, new THREE.PlaneGeometry(l + th * .6, th).rotateZ(Math.atan2(y1 - y0, x1 - x0)), (x0 + x1) / 2 - H, (y0 + y1) / 2 - H, .02); }
          const ring = q => add('glow', '#ffd67a', new THREE.RingGeometry(.013, .03, 8), q[0] - H, q[1] - H, .024); ring(P[P.length - 1]); if (!home) ring(P[0]); };
        const pins = []; for (const [x, y, p, q] of parts.slice(0, nChips)) { for (let i = 0; i < p; i += 2) pins.push([x + i, y - 1, 6], [x + i, y + q, 2]); for (let j = 0; j < q; j += 2) pins.push([x - 1, y + j, 4], [x + p, y + j, 0]); }
        for (const [x, y, d] of pins) if (free(x, y)) { add('glow', '#c4cacc', new THREE.PlaneGeometry(.03, .03), x - H - DIR[d][0] * .4, y - H - DIR[d][1] * .4, .022); if (rnd() < .85) walk(x, y, d, ri(4, 22), true); }
        for (let i = 0; i < 45; i++) walk(ri(0, N - 1), ri(0, N - 1), ri(0, 7), ri(5, 16), false);
        if (C.team) for (const o of [-1, 1]) { add('glow', C.team, new THREE.PlaneGeometry(1.5, .05), 0, o * 19.2, .03); add('glow', C.team, new THREE.PlaneGeometry(.05, 1.5), o * 19.2, 0, .03); } // capture the flag: a thin line in the colour of the team, inside the black edge
      });
      return { jets: [[0, -.5, 0, 1.4]], jetCol: C.team || '#ff4a3a' };
    },
    bat(B, who, C, G) {
      const D = '#1d1226'; B.put('matte', C.paint, loft([[1.3, .1, .1, .1], [.8, .1, .28, .26], [0, .05, .36, .3], [-.8, .06, .22, .2], [-1.4, .12, .06, .06]], 16)); B.put('matte', C.paint, ball(.32, 1, .92, 1, 18), 0, .24, 1.35); B.put('matte', '#c88aa0', ball(.13, 1.1, .8, .8, 12), 0, .16, 1.62);
      const wings = []; for (const s of [-1, 1]) {
        B.put('matte', C.paint, spike([s * .16, .42, 1.3], [s * .34, .96, 1.16], .15, .01, 10)); B.put('matte', C.trim, spike([s * .17, .44, 1.35], [s * .33, .88, 1.23], .085, .006, 8)); B.put('glow', '#ff3a3a', ball(.06, 1, .8, .7, 8), s * .13, .3, 1.62); B.put('matte', '#ffffff', spike([s * .05, .1, 1.68], [s * .05, -.03, 1.69], .022, .003, 6)); B.limb('matte', D, [s * .15, -.2, -.3], [s * .2, -.42, -.45], .035, .02); jet(B, s * .22, -.1, -.9, .12);
        const w = new THREE.Group(), W = new Parts(); w.position.set(s * .28, .2, .25); const tips = [[1.9, .1], [1.75, -.95], [1.05, -1.2], [.3, -1.12]], arm = [.85, .42], rows = []; for (let i = 0; i <= 12; i++) { const t = i / 12 * 3, k = Math.min(2, Math.floor(t)), u = t - k, q = 1 - .2 * Math.sin(u * PI), x = (tips[k][0] + (tips[k + 1][0] - tips[k][0]) * u) * q, z = (tips[k][1] + (tips[k + 1][1] - tips[k][1]) * u) * q; rows.push([0, .5, 1].map(r => [s * x * r, .06 * Math.sin(r * PI) - .04 * r * Math.sin(u * PI), z * r])); }
        const arc = cloth(rows); W.put('matte', C.trim, s > 0 ? arc : flip(arc)); const un = s > 0 ? flip(arc) : arc.clone(); un.translate(0, -.012, 0); W.put('matte', D, un); { const g = cloth([[[0, 0, .15], [s * arm[0] * .5, .05, .32], [s * arm[0], .06, arm[1]]], [[0, .01, 0], [s * .9, .05, .06], [s * 1.9, 0, .1]]]); W.put('matte', C.trim, s > 0 ? g : flip(g)); const g2 = s > 0 ? flip(g) : g.clone(); g2.translate(0, -.012, 0); W.put('matte', D, g2); }
        W.limb('matte', C.paint, [0, .02, .12], [s * arm[0], .06, arm[1]], .055, .04); for (const [x, z] of tips) W.put('matte', C.paint, tube([[s * arm[0] * .98, .06, arm[1]], [s * (arm[0] * .4 + x * .6), .08, z * .55 + .14], [s * x, 0, z]], .032, .008, 8, 6)); W.put('matte', '#f0e6d8', spike([s * arm[0], .06, arm[1]], [s * (arm[0] + .04), .1, arm[1] + .2], .03, .003, 6)); W.put('glow', C.light, ball(.045, 1, 1, 1, 8), s * 1.9, .02, .1); W.into(w); G.add(w); wings.push([w, s]);
      }
      rider(B, who, { hip: [0, .48, -.3], hands: [.26, .56, .78], feet: [.4, -.05, -.2] }); return { jets: [[-.22, -.1, -1.08, .65], [.22, -.1, -1.08, .65]], jetCol: '#c86aff', anim: (t, v) => { for (const [w, s] of wings) w.rotation.z = s * (.1 + Math.sin(t * .0065) * .26); } };
    },
    squid(B, who, C, G) { // swims through the air with its tip first, the arms trail behind
      const sk = C.paint, lt = C.trim, dk = new THREE.Color(C.paint).multiplyScalar(.62);
      B.put('gloss', sk, loft([[2.5, .22, .02, .02], [2.2, .2, .15, .14], [1.6, .16, .33, .3], [.8, .12, .46, .4], [0, .1, .49, .42], [-.5, .1, .44, .38], [-.62, .1, .38, .33]], 22, 4)); B.put('gloss', dk, new THREE.TorusGeometry(.4, .05, 8, 22), 0, .1, -.6); B.put('gloss', lt, loft([[-.45, .08, .34, .3], [-.8, .08, .4, .33], [-1.08, .08, .33, .28], [-1.25, .08, .2, .18]], 18));
      const wave = []; // the two fins and the arms move
      for (const s of [-1, 1]) {
        const f = new THREE.Group(), W = new Parts(); f.position.set(s * .12, .22, 1.75); W.put('gloss', sk, loft([[.62, 0, .02, .015, 2, 0], [.35, 0, .2, .035, 2, s * .2], [-.1, 0, .42, .045, 2, s * .42], [-.5, 0, .3, .035, 2, s * .34], [-.8, 0, .04, .015, 2, s * .1]], 12, 3)); W.put('gloss', lt, loft([[.3, .03, .02, .012, 2, s * .3], [-.1, .035, .03, .02, 2, s * .7], [-.45, .03, .02, .012, 2, s * .52]], 8, 2)); W.into(f); G.add(f); wave.push(t => { f.rotation.z = s * (.12 + .28 * Math.sin(t * .009)); });
        B.put('gloss', '#fff8ea', ball(.24, .7, 1, 1, 16), s * .36, .2, -.86); B.put('gloss', '#ffb82a', ball(.17, .5, 1, 1, 14), s * .47, .21, -.84); B.put('gloss', '#120a18', ball(.1, .5, 1.25, .7, 12), s * .53, .21, -.83); B.put('glow', '#ffffff', ball(.03, 1, 1, 1, 6), s * .57, .28, -.8);
        for (let i = 0; i < 5; i++) B.put('gloss', dk, ball(.06 + .02 * (i % 3), 1, .35, 1.2, 8), s * (.2 + .05 * (i % 2)), .5 - .015 * i * i + (i % 2 ? -.02 : 0), .95 - .36 * i * .8);
        B.put('glow', C.light, loft([[1.7, .12, .012, .012, 2, s * .33], [.8, .08, .016, .016, 2, s * .475], [0, .06, .016, .016, 2, s * .505], [-.5, .06, .012, .012, 2, s * .45]], 6, 3));
      }
      for (let g = 0; g < 4; g++) { const o = new THREE.Group(), W = new Parts(), sx = g % 2 ? 1 : -1, up = g > 1 ? 1 : -1; o.position.set(0, .08, -1.1);
        for (let i = 0; i < 2; i++) { const x = sx * (.09 + .11 * i), y = up * (.13 - .07 * i), l = 1.15 + .25 * i, c = i ? sk : dk, P = [[x * .8, y * .8, .05], [x * 1.9, y * 1.7, -.35], [x * 2.3, y * 1.2 - .05, -l * .7], [x * 3.1, y * 2.4, -l], [x * 2.7, y * 3.4, -l - .18]]; W.put('gloss', c, tube(P, .085, .014, 18, 8)); for (let k = 1; k < 6; k++) { const q = k / 6, a = P[Math.floor(q * 4)], b = P[Math.floor(q * 4) + 1], u = q * 4 % 1; W.put('gloss', lt, ball(.034 * (1.2 - q), 1, 1, 1, 6), a[0] + (b[0] - a[0]) * u - sx * .04, a[1] + (b[1] - a[1]) * u - up * .05, a[2] + (b[2] - a[2]) * u); } }
        if (up < 0) { W.put('gloss', lt, tube([[sx * .12, 0, 0], [sx * .42, -.12, -.6], [sx * .4, .02, -1.2], [sx * .62, .0, -1.75]], .045, .03, 16, 6)); W.put('gloss', sk, ball(.12, .8, .45, 1.9, 10), sx * .66, .0, -1.88); } // the two long ones
        W.into(o); G.add(o); wave.push(t => { o.rotation.x = .1 * Math.sin(t * .006 + g * 1.3); o.rotation.y = .13 * Math.sin(t * .0072 + g * 1.7); }); }
      B.put('metal', '#8a92a6', new THREE.CylinderGeometry(.12, .16, .4, 14, 1, true), 0, -.26, -.85, PI / 2); B.put('matte', '#3a2230', loft([[.35, .5, .22, .06, 3], [-.1, .52, .28, .07, 3], [-.5, .5, .22, .07, 3]], 14, 2)); for (const s of [-1, 1]) B.put('matte', '#3a2230', tube([[s * .28, .72, .62], [s * .36, .55, .8], [s * .2, .5, 1.15]], .018, .018, 8, 5));
      rider(B, who, { hip: [0, .7, -.12], lean: .5, hands: [.28, .74, .66], feet: [.52, .06, -.05], knee: .28 }); return { jets: [[0, -.26, -1.1, .9]], jetCol: '#a88aff', anim: t => wave.forEach(f => f(t)) };
    },
    saucer(B, who, C, G) {
      const lathe = (p, n = 44) => { const g = new THREE.LatheGeometry(p.map(q => new THREE.Vector2(...q)), n); g.computeVertexNormals(); return g; }; B.put('metal', C.paint, lathe([[.001, -.3], [.5, -.27], [.95, -.14], [1.5, 0], [1.56, .04], [1.5, .08], [1, .2], [.72, .27], [.66, .26]])); B.put('gloss', C.trim, new THREE.TorusGeometry(1.53, .055, 8, 44), 0, .04, 0, PI / 2); B.put('matte', '#2a2f3c', new THREE.CircleGeometry(.68, 24), 0, .2, 0, -PI / 2); B.put('metal', '#6a7488', new THREE.TorusGeometry(.7, .05, 8, 32), 0, .27, 0, PI / 2);
      const ring = new THREE.Group(), W = new Parts(); for (let i = 0; i < 12; i++) { const a = i / 12 * PI * 2; W.put('glow', i % 3 ? C.light : '#ffffff', ball(.065, 1, .6, 1, 8), Math.sin(a) * 1.22, .155, Math.cos(a) * 1.22); W.put('glow', '#ffe9a8', ball(.05, 1, .6, 1, 8), Math.sin(a) * .95, -.16, Math.cos(a) * .95); } W.into(ring, false); G.add(ring);
      B.put('glass', null, new THREE.SphereGeometry(.7, 24, 10, 0, PI * 2, 0, PI / 2).scale(1, 1.42, 1), 0, .26, 0); for (const s of [-1, 1]) { B.limb('metal', '#aab2be', [s * .5, .16, 1.1], [s * .5, .2, 1.75], .04, .02); B.put('glow', AMMO.bolt, ball(.055), s * .5, .2, 1.8); } B.limb('metal', '#aab2be', [0, .2, .3], [0, .5, .42], .025); B.put('gloss', '#ff4a5a', ball(.05), 0, .53, .43);
      rider(B, who, { hip: [0, .28, -.2], lean: .08, hands: [.1, .52, .36], scale: .74, at: [0, .08, -.02], legs: false, cape: 0 }); return { jets: [[0, -.3, -.2, 1.5]], jetCol: '#5affd0', anim: t => { ring.rotation.y = t * .0016; } };
    },
    skull(B, who, C) {
      const D = '#2a1c18', bone = C.paint, bone2 = new THREE.Color(C.paint).multiplyScalar(.78);
      B.put('matte', bone, loft([[2.3, .02, .08, .05], [2.15, .06, .2, .13, 2.4], [1.6, .12, .25, .15, 2.4], [1.05, .22, .33, .22, 2.4], [.65, .3, .46, .3, 2.3], [.2, .26, .44, .3], [-.12, .16, .24, .2]], 18)); B.put('matte', bone2, loft([[2.1, -.2, .12, .04], [1.5, -.24, .2, .055, 2.6], [.7, -.22, .32, .08, 2.6], [.25, -.08, .36, .12, 2.6]], 12)); // skull and lower jaw
      for (const s of [-1, 1]) {
        B.put('matte', '#120806', ball(.17, .7, .85, 1.1, 12), s * .36, .3, .78); B.put('glow', '#ff7a1a', ball(.085, .8, 1, 1, 10), s * .42, .3, .82); B.put('matte', '#120806', ball(.07, .7, .6, 1.2, 8), s * .13, .17, 2.05); B.put('matte', bone, tube([[s * .3, .52, .95], [s * .46, .5, .66], [s * .46, .38, .4]], .07, .06, 8, 8)); // eye hole, nose, brow
        B.put('matte', '#8a6a44', tube([[s * .32, .46, .25], [s * .56, .72, -.1], [s * .76, .86, -.65], [s * .7, .74, -1.15]], .12, .012, 16, 8)); B.put('matte', '#8a6a44', tube([[s * .42, .2, .15], [s * .72, .2, -.1], [s * .92, .3, -.45]], .075, .008, 10, 8));
        for (let i = 0; i < 7; i++) { const z = 2.12 - .2 * i, x = s * (.17 + .02 * i), l = i === 1 ? .2 : .11; B.put('matte', '#fff6e0', spike([x, .0, z], [x, -l, z + .01], .034, .003, 6)); if (i) B.put('matte', '#fff6e0', spike([x * .92, -.21, z], [x * .92, -.1, z + .01], .03, .003, 6)); }
        B.limb('matte', bone2, [s * .3, -.08, .1], [s * .42, -.2, -.75], .07, .055); B.put('gloss', D, loft([[-.5, -.06, .1, .1, 2, s * .5], [-.75, -.06, .17, .17, 2, s * .5], [-1.35, -.06, .16, .16, 2, s * .5]], 14, 2)); jet(B, s * .5, -.06, -1.5, .15); B.put('glow', C.light, new THREE.BoxGeometry(.03, .03, .8), s * .62, .1, -.9);
      }
      B.put('glow', '#ff9a2a', ball(.11, 1.1, .5, 1.6, 10), 0, -.08, 1.65); // fire in the mouth
      for (let i = 0; i < 6; i++) { const z = -.3 - .26 * i, k = 1 - .08 * i; B.put('matte', bone, ball(.13 * k, 1.2, 1, .85, 10), 0, .0 + .015 * i * i * .3, z); B.put('matte', bone2, spike([0, .06, z], [0, .3 * k + .0, z - .12], .05, .006, 6)); if (i > 1) for (const s of [-1, 1]) B.put('matte', bone, tube([[s * .1, 0, z], [s * .34, .02, z - .05], [s * .36, -.24, z + .02]], .035, .01, 8, 6)); } B.put('matte', '#3a2a24', loft([[-.35, .1, .36, .05, 4], [-1.35, .12, .3, .05, 4]], 14, 1));
      rider(B, who, { hip: [0, .92, -.85], lean: .28, hands: [.2, .92, .12], feet: [.2, .22, -.88], knee: .12, cape: 1.1 }); for (const s of [-1, 1]) B.put('matte', '#4a2414', tube([[s * .2, .92, .12], [s * .3, .66, .4], [s * .3, .3, 1.02]], .016, .016, 8, 5)); return { jets: [[-.5, -.06, -1.75, .9], [.5, -.06, -1.75, .9]], jetCol: '#ff7a1a' };
    }
  };

  // car, who: from the lists above; team: the colour of the team (paints the whole vehicle) or null; light: the colour of the racer, for the lights
  function make({ car = 'bike', who = 'vlad', team = null, light = null, paint = null, trim = null } = {}) {
    const K = carOf(car), veh = new THREE.Group(), body = new THREE.Group(); veh.add(body); const col = new THREE.Color(light || team || K.trim), C = { paint: paint || K.paint, trim: trim || K.trim, light: col.clone().lerp(new THREE.Color('#ffffff'), K.id === 'cube' ? .06 : .3) };
    if (team) { const T = new THREE.Color(team); if (K.id === 'egg') C.paint = T.clone().lerp(new THREE.Color('#e8ecf4'), .55); else if (K.id === 'cube') C.paint = T; else if (K.id === 'skull' || K.id === 'trex') C.trim = T, C.paint = new THREE.Color(K.paint).lerp(T, .45); else C.paint = T; if (!trim && !['egg', 'cube', 'skull', 'trex'].includes(K.id)) C.trim = '#f4f4f0'; if (K.id === 'bat' || K.id === 'surf') { C.trim = K.id === 'bat' ? T : '#f4f4f0'; if (K.id === 'bat') C.paint = '#3a2a4a'; } }
    C.team = team; const B = new Parts(), r = BUILD[K.id](B, who && charOf(who).id, C, body); B.into(body);
    const under = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 3.6), new THREE.MeshBasicMaterial({ map: glowTex, color: '#7fd8ff', transparent: true, opacity: .45, blending: THREE.AdditiveBlending, depthWrite: false })); under.rotation.x = -PI / 2; veh.add(under); // glow on the ground
    const flames = r.jets.map(([x, y, z, k = 1]) => { const f = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: r.jetCol || '#ffa040', blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); f.position.set(x, y, z); f.scale.setScalar(.7 * k); f.userData.k = k; body.add(f); return f; });
    veh.userData = { body, under, flames, anim: r.anim || null, car: K.id }; return veh;
  }
  const free = veh => veh.traverse(o => { if (o.isMesh) o.geometry.dispose(); if (o.isSprite) o.material.dispose(); });
  return { make, free, materials: M };
}
