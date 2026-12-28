p='/home/user/wizard-repo/fleet.js'; s=open(p).read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:100]); s=s.replace(a,b)
# --- colours
a=s.index("const LOOKS = {"); b=s.index("// THREE: the library; ink:")
s=s[:a]+'''const LOOKS = { // suit, hands and cape of the small figure in the race; the head and the chest are light copies of the big sculpted ones (racing/riders.js)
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
  ramor: { skin: '#3a2820', suit: '#4a3226', plate: '#4a4e58', gold: '#c9973a', legs: '#2e2426', bare: true },
  capra: { skin: '#5c2c78', suit: '#4c1028', plate: '#3a3444', gold: '#c9973a' }
};

const SIGN = new Uint8Array(128), LAST = SIGNS.length - 1, BUST = {}; [...SIGNS].forEach((c, i) => { SIGN[c.charCodeAt(0)] = i; });
// reads the head and the chest of one character: [{ kind, P points, C colours, I triangles }]
function bustOf(who) {
  if (BUST[who]) return BUST[who]; const s = DATA[who]; let p = 0; const get = () => SIGN[s.charCodeAt(p++)], num = () => { const a = get(); if (a < 64) return a; const b = get(); if (a < LAST) return 64 + (a - 64) * 64 + b; const c = get(); return b * 4096 + c * 64 + get(); }, zig = () => { const v = num(); return v & 1 ? -(v + 1) / 2 : v / 2; }, lin = c => c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4, out = [];
  for (let n = num(); n > 0; n--) {
    const kind = num(), nv = num(), nt = num(), I = new Uint32Array(nt * 3), P = new Float32Array(nv * 3), C = new Float32Array(nv * 3); let top = 0; for (let i = 0; i < I.length; i++) { const d = num(); I[i] = d ? top - d : top++; }
    for (let a = 0; a < 3; a++) for (let i = 0, q = 0; i < nv; i++) P[i * 3 + a] = (q += zig()) / 100; for (let a = 0; a < 3; a++) for (let i = 0, q = 0; i < nv; i++) C[i * 3 + a] = lin((q += zig()) / 63); out.push({ kind: ['matte', 'gloss', 'metal', 'glow', 'wing'][kind >> 1], small: kind & 1, P, C, I });
  }
  return BUST[who] = out;
}

'''+s[b:]
# --- a shape may bring its own colours
R("c.set(col || '#ffffff'); for (let i = 0; i < n; i++) { C[(v + i) * 3] = c.r; C[(v + i) * 3 + 1] = c.g; C[(v + i) * 3 + 2] = c.b; }","if (g.attributes.color) C.set(g.attributes.color.array, v * 3); else { c.set(col || '#ffffff'); for (let i = 0; i < n; i++) { C[(v + i) * 3] = c.r; C[(v + i) * 3 + 1] = c.g; C[(v + i) * 3 + 2] = c.b; } }")
# --- the driver
a=s.index("  function rider(B, who, {"); b=s.index("  // ------------------------------------------------------------ the vehicles. Each gives back")
s=s[:a]+'''  function rider(B, who, { hip = [0, .5, -.42], lean = .72, hands = [.43, .58, .76], feet = [.36, 0, -.2], knee = .3, scale = 1, yaw = 0, at = [0, 0, 0], legs = true, cape = 1, left = null, leftFoot = null, wings = true } = {}) { if (!who) return; // an empty vehicle, for its picture
    const L = LOOKS[who] || LOOKS.vlad, fem = charOf(who).sex === 'f', kind = charOf(who).kind, P = new Parts(new THREE.Matrix4().compose(V(...at), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, yaw, 0)), V(scale, scale, scale))); P.l = B.l;
    const c = Math.cos(lean), s = Math.sin(lean), T = (x, y, z) => [hip[0] + x, hip[1] + y * c - z * s, hip[2] + y * s + z * c], w = fem ? .86 : 1, body = L.chitin ? 'gloss' : 'matte', plate = L.chitin ? 'gloss' : 'metal';
    P.put(body, L.suit, loft([[-.1, 0, .12 * w, .1], [0, 0, .2 * w, .155], [.16, 0, (fem ? .15 : .195), .14], [.3, .005, .235 * w, .165], [.42, .01, .2 * w, .13], [.5, .01, .08, .06]].map(a => [...a.slice(0, 4), 2.3]), 14, 2), ...hip, -PI / 2 + lean, 0, 0); // built along z, turned up
    P.put('metal', L.gold, new THREE.TorusGeometry(.19 * w, .024, 6, 22).scale(1, .8, 1), ...T(0, .07, 0), PI / 2 + lean); // belt
    for (const sd of [-1, 1]) {
      const H = sd < 0 && left ? left : hands, F = sd < 0 && leftFoot ? leftFoot : feet, sh = T(sd * .27 * w, .53, 0), hd = [sd < 0 && left ? H[0] : sd * H[0], H[1], H[2]], el = [(sh[0] + hd[0]) / 2 + sd * .09, (sh[1] + hd[1]) / 2 - .09, (sh[2] + hd[2]) / 2 - .02], mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), bare = L.bare ? L.skin : L.suit;
      P.limb(body, bare, sh, el, .098 * w, .072); P.limb(body, bare, el, hd, .066, .05); P.put('matte', L.skin, ball(.066, 1, 1, 1.15, 10), ...hd); // arm, hand, arm guard with gold rims
      P.put(plate, L.plate, spike(mix(el, hd, .22), mix(el, hd, .84), .092, .068, 12)); for (const [t, r] of [[.22, .09], [.84, .067]]) { const q = mix(el, hd, t), d = V(hd[0] - el[0], hd[1] - el[1], hd[2] - el[2]).normalize(); P.put('metal', L.gold, new THREE.TorusGeometry(r, .013, 5, 14).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), d)), ...q); }
      if (legs) { const ft = [sd < 0 && leftFoot ? F[0] : sd * F[0], F[1], F[2]], th = [hip[0] + sd * .13, hip[1], hip[2]], kn = [(th[0] + ft[0]) / 2 + sd * .06, (th[1] + ft[1]) / 2 + knee * .35, (th[2] + ft[2]) / 2 + knee]; P.limb(body, L.legs || L.suit, th, kn, .13 * w, .1); P.limb(body, L.legs || L.suit, kn, ft, .095, .07); P.put(plate, L.plate, spike(mix(kn, ft, .12), mix(kn, ft, .78), .112, .082, 12)); P.put('metal', L.gold, ball(.05, 1.1, 1.1, .8, 10), kn[0], kn[1] + .02, kn[2] + .075); P.put('matte', '#17151c', loft([[.2, -.05, .03, .03], [.1, -.03, .062, .055], [-.08, -.02, .066, .075], [-.14, -.02, .04, .05]], 10, 2), ...ft); }
    }
    if (cape && L.cape) { // black outside, red inside
      const rows = []; for (let i = 0; i <= 5; i++) { const t = i / 5, wd = .27 + .2 * t; rows.push(Array.from({ length: 9 }, (_, j) => { const u = j / 4 - 1, a = T(0, .6, -.19); return [a[0] + u * wd * w, a[1] - t * .62 * cape + .05 * Math.cos(u * 6 + 1) * t, a[2] - t * .62 * cape - (1 - u * u) * .07 - .03 * Math.sin(u * 7) * t]; })); }
      const g = cloth(rows); P.put('matte', L.cape, g.clone()); const hem = cloth([4.55, 5].map(q => rows[4].map((p, j) => { const u = q - 4, r = rows[5][j]; return [p[0] + (r[0] - p[0]) * u, p[1] + (r[1] - p[1]) * u - .004, p[2] + (r[2] - p[2]) * u - .012]; }))); hem.userData.noInk = true; P.put('matte', L.lining, hem); const g2 = flip(g); g2.translate(0, 0, .012); g2.userData.noInk = true; P.put('matte', L.lining, g2); g.dispose();
    }
    // the sculpted head and chest, bent at the neck: the chest leans with the driver, the head looks ahead
    const k = .178, nk = T(0, .56 + .6 * k, -.1 * k), hp = lean * .16, hcos = Math.cos(hp), hsin = Math.sin(hp);
    for (const b of bustOf(who)) {
      if (b.kind === 'wing' && !wings) continue; const A = new Float32Array(b.P.length); for (let i = 0; i < A.length; i += 3) { const x = b.P[i] * k, y = b.P[i + 1], z = b.P[i + 2] * k; let t = clamp((y - 6.1) / 1.1, 0, 1); t = t * t * (3 - 2 * t); const q = T(x, .56 + (y - 5.95) * k, z), hy = (y - 6.55) * k, hz = z + .1 * k; A[i] = nk[0] + x; A[i + 1] = q[1] + (nk[1] + hy * hcos - hz * hsin - q[1]) * t; A[i + 2] = q[2] + (nk[2] + hy * hsin + hz * hcos - q[2]) * t; }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(A, 3)); g.setAttribute('color', new THREE.BufferAttribute(b.C, 3)); g.setIndex(new THREE.BufferAttribute(b.I, 1)); g.computeVertexNormals(); g.userData.noInk = !!b.small; P.put(b.kind, null, g);
    }
    if (kind === 'Cyborg vampire') { const b = T(0, .3, -.2); P.put('metal', L.plate, ball(.12, 1, 1.4, .6, 12), ...b); P.put('glow', L.lamp, ball(.05, 1, 1, .8, 8), b[0], b[1], b[2] - .08); } // a lamp on the back
    if (kind === 'Lizard vampire') P.put('matte', L.skin, tube([[hip[0], hip[1] - .02, hip[2] - .1], [hip[0] + .05, hip[1] - .1, hip[2] - .45], [hip[0] + .25, hip[1] + .02, hip[2] - .8], [hip[0] + .3, hip[1] + .25, hip[2] - .98]], .095, .012, 16, 8)); // tail
  }

'''+s[b:]
# import on top
i=s.index("export "); j=s.rfind("\n",0,i)+1; s=s[:j]+"import { SIGNS, DATA } from './racing/riders.js';\n"+s[j:]
open(p,'w').write(s)
