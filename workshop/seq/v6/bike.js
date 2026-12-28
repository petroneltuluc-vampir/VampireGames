const BIKE_INK = CTF && inkMat(.0022, '#1c1420');
// What shiny paint mirrors: a bright sky, a line of light at the horizon and dark ground
const texMirror = (() => {
  const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'), l = g.createLinearGradient(0, 0, 0, 128), P = CTF ? ['#f4ffd8', '#8fb890', '#d8efc0', '#1c3010', '#0c1606'] : DESERT ? ['#5a6c9c', '#8c98b8', '#ffd9a0', '#6a3a1c', '#2c1608'] : ['#4a5fc0', '#4fb8d8', '#b0ffe8', '#143a58', '#08142c'];
  [0, .38, .5, .56, 1].forEach((t, i) => l.addColorStop(t, P[i])); g.fillStyle = l; g.fillRect(0, 0, 256, 128); g.globalAlpha = .5; for (let k = 0; k < 14; k++) { g.fillStyle = k % 2 ? P[3] : P[0]; g.fillRect(k * 19 + 3, 30, 4 + k % 4 * 2, 34); }
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return t;
})();
function makeBike(paintCol = '#7d8a5a', helmCol = '#d8492c') {
  const bike = new THREE.Group(), body = new THREE.Group(); bike.add(body);
  const shiny = (color, shininess, reflectivity, x = {}) => new THREE.MeshPhongMaterial({ color, shininess, specular: CTF ? '#333333' : '#777777', envMap: CTF ? null : texMirror, combine: THREE.MixOperation, reflectivity, ...x });
  const M = { paint: shiny(paintCol, 90, .16), dark: shiny('#23282c', 60, .1), metal: shiny('#b4bcc4', 130, .45), trim: shiny('#f2efe6', 80, .12), suit: new THREE.MeshPhongMaterial({ color: '#525e6b', shininess: 18, specular: '#333333' }), vest: new THREE.MeshPhongMaterial({ color: '#8a5830', shininess: 25, specular: '#442a18' }),
    helm: shiny(helmCol, 130, .22), visor: shiny('#0d1620', 160, .5), glass: shiny('#a8dcec', 160, .5, { transparent: true, opacity: .34, side: THREE.DoubleSide, depthWrite: false }), hot: new THREE.MeshBasicMaterial({ color: '#ffc27a', toneMapped: false }), light: new THREE.MeshBasicMaterial({ color: new THREE.Color(paintCol).lerp(new THREE.Color('#ffffff'), .45), toneMapped: false }), rear: new THREE.MeshBasicMaterial({ color: '#ff4a3a', toneMapped: false }) };
  const parts = {}, put = (m, g, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => { g.applyMatrix4(new THREE.Matrix4().compose(V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V3(1, 1, 1))); (parts[m] = parts[m] || []).push(g); };
  // a smooth body through a row of cross sections [z, y, half width, half height, roundness (2 = ellipse, more = boxier), x]
  const loft = (S, n = 22, sub = 4) => {
    const at = (k, t) => { const g = i => S[clamp(i, 0, S.length - 1)], [a, b, c, d] = [g(k - 1), g(k), g(k + 1), g(k + 2)]; return b.map((v, i) => { const p = a[i], q = c[i], r = d[i], m0 = (q - p) / 2, m1 = (r - v) / 2, u = t * t, w = u * t; return (2 * w - 3 * u + 1) * v + (w - 2 * u + t) * m0 + (3 * u - 2 * w) * q + (w - u) * m1; }); };
    const R = [], pos = [], idx = []; S = S.map(s => [s[0], s[1], s[2], s[3], s[4] || 2, s[5] || 0]); for (let k = 0; k < S.length - 1; k++) for (let j = 0; j < sub; j++) R.push(at(k, j / sub)); R.push(S[S.length - 1]);
    for (const [z, y, w, h, e, x] of R) for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), p = 2 / e; pos.push(x + Math.sign(c) * Math.pow(Math.abs(c), p) * Math.max(.001, w), y + Math.sign(s) * Math.pow(Math.abs(s), p) * Math.max(.001, h), z); }
    for (let k = 0; k < R.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n; idx.push(a, b, a + n, b, b + n, a + n); }
    for (const [k, f] of [[0, 1], [R.length - 1, 0]]) { const c = pos.length / 3; pos.push(R[k][5], R[k][1], R[k][0]); for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n; f ? idx.push(c, b, a) : idx.push(c, a, b); } }
    if (S[0][0] > S[S.length - 1][0]) for (let i = 0; i < idx.length; i += 3) [idx[i], idx[i + 1]] = [idx[i + 1], idx[i]];
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
  };
  const limb = (m, a, b, r0, r1 = r0) => { const A = V3(...a), D = V3(...b).sub(A), l = D.length(), g = new THREE.CylinderGeometry(r1, r0, l, 12, 1, true); g.applyMatrix4(new THREE.Matrix4().compose(A.clone().addScaledVector(D, .5), new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), D.clone().normalize()), V3(1, 1, 1))); (parts[m] = parts[m] || []).push(g); put(m, new THREE.SphereGeometry(r0, 12, 9), ...a); put(m, new THREE.SphereGeometry(r1, 12, 9), ...b); };
  const plate = (m, pts, th, x, y, z, rx, ry, rz) => { const s = new THREE.Shape(pts.map(p => new THREE.Vector2(...p))), g = new THREE.ExtrudeGeometry(s, { depth: th, bevelEnabled: true, bevelSize: .025, bevelThickness: .02, bevelSegments: 2 }); g.translate(0, 0, -th / 2); put(m, g, x, y, z, rx, ry, rz); };
  // hull, belly, nose
  put('paint', loft([[2.45, -.06, .02, .02], [2.2, -.03, .13, .08], [1.6, .04, .27, .19, 2.3], [.9, .1, .36, .29, 2.5], [.2, .05, .36, .25, 2.6], [-.6, .06, .33, .25, 2.5], [-1.2, .14, .25, .2, 2.3], [-1.75, .22, .1, .1]]));
  put('dark', loft([[1.5, -.14, .1, .06], [.9, -.2, .36, .13, 3], [-.4, -.22, .4, .14, 3], [-1.2, -.16, .3, .1, 3], [-1.5, -.1, .1, .05]], 18, 3));
  put('trim', loft([[2.3, .03, .015, .02], [1.7, .2, .05, .04], [1, .37, .065, .035], [.7, .39, .05, .03]], 10, 3)); // light stripe over the nose
  for (const s of [-1, 1]) {
    put('hot', new THREE.SphereGeometry(.05, 10, 8), s * .15, -.02, 2.02);                                   // front lights
    put('dark', loft([[1.35, .06, .02, .08, 2, s * .34], [1.1, .06, .07, .14, 3, s * .37], [.5, .04, .07, .13, 3, s * .4], [.1, .02, .02, .06, 2, s * .37]], 12, 3)); // air intakes
    // engines
    const X = s * .5, Y = -.04; put('paint', loft([[-.35, Y, .13, .13, 2, X], [-.6, Y, .205, .205, 2, X], [-1.15, Y, .225, .225, 2, X], [-1.62, Y, .19, .19, 2, X]], 20, 3));
    put('metal', new THREE.TorusGeometry(.135, .032, 8, 22), X, Y, -.36); put('dark', new THREE.SphereGeometry(.12, 14, 10), X, Y, -.4);
    for (const [z, r] of [[-1.2, .23], [-1.36, .222], [-1.52, .21]]) put('dark', new THREE.TorusGeometry(r, .014, 6, 24), X, Y, z);
    const noz = new THREE.CylinderGeometry(.19, .155, .26, 22, 1, true); put('metal', noz, X, Y, -1.74, Math.PI / 2); put('metal', new THREE.TorusGeometry(.158, .02, 8, 22), X, Y, -1.87); const inner = new THREE.CircleGeometry(.15, 20); put('hot', inner, X, Y, -1.85, 0, Math.PI);
    // swept wing with a tip that stands up
    plate('paint', [[0, .35], [.92, -.35], [.98, -.78], [.3, -.62], [0, -.55]], .035, s * .62, 0, -.95, Math.PI / 2, s < 0 ? Math.PI : 0, s < 0 ? 0 : 0);
    plate('trim', [[-.34, 0], [.1, 0], [-.1, .42], [-.42, .5]], .02, s * 1.58, .02, -1.36, 0, Math.PI / 2 * -1, 0);
    put('light', new THREE.BoxGeometry(.03, .025, .34), s * 1.6, .03, -1.38); put('rear', new THREE.BoxGeometry(.035, .05, .03), s * 1.6, .3, -1.78);
    // steering bar with grips
    limb('metal', [s * .06, .48, 1.0], [s * .36, .56, .86], .022); limb('dark', [s * .36, .56, .86], [s * .5, .55, .76], .035);
    // legs, arms
    limb('suit', [s * .15, .5, -.42], [s * .33, .42, .22], .14, .112); limb('suit', [s * .33, .42, .22], [s * .36, .02, -.18],   .105, .078); put('dark', new THREE.SphereGeometry(.105, 12, 9), s * .335, .43, .23);
    put('dark', loft([[.1, -.06, .03, .03, 2, s * .37], [.02, -.05, .06, .055, 2.4, s * .37], [-.18, -.03, .065, .075, 2.4, s * .37], [-.3, -.02, .05, .06, 2, s * .37]], 12, 3)); put('metal', new THREE.BoxGeometry(.16, .03, .12), s * .38, -.12, -.06);
    limb('vest', [s * .235, 1.05, .1], [s * .37, .8, .34], .105, .085); limb('suit', [s * .37, .8, .34], [s * .43, .58, .74], .078, .058); put('dark', new THREE.SphereGeometry(.066, 10, 8), s * .43, .575, .78);
    put('dark', loft([[.2, 1.06, .02, .03, 2, s * .25], [.12, 1.09, .1, .07, 2.4, s * .26], [0, 1.09, .1, .08, 2.4, s * .26], [-.1, 1.06, .03, .03, 2, s * .25]], 12, 3)); // shoulder pads
  }
  plate('paint', [[-.5, 0], [.25, 0], [-.35, .42], [-.6, .46]], .03, 0, .2, -1.35, 0, -Math.PI / 2, 0); put('rear', new THREE.BoxGeometry(.05, .16, .03), 0, .5, -1.92);
  put('dark', loft([[.05, .32, .1, .05, 2.6], [-.3, .35, .2, .09, 2.6], [-.75, .4, .21, .1, 2.6], [-1.05, .47, .13, .09, 2.4]], 16, 3)); // seat
  put('glass', loft([[1.35, .3, .1, .03], [1.15, .42, .24, .14], [.95, .5, .3, .24], [.86, .52, .31, .27]], 20, 4)); put('light', new THREE.BoxGeometry(.24, .09, .015), 0, .52, .84, -.5);
  // pilot, leaning into the wind
  const tor = loft([[-.1, 0, .12, .1, 2.3], [0, 0, .2, .155, 2.3], [.18, .0, .19, .145, 2.3], [.4, .015, .245, .175, 2.4], [.57, .015, .25, .155, 2.4], [.7, .01, .1, .08]], 20, 4); put('vest', tor, 0, .5, -.42, -.72);
  put('dark', loft([[.03, 0, .205, .162, 2.3], [.12, 0, .203, .16, 2.3]], 18, 1), 0, .5, -.42, -.72);                                              // belt
  put('trim', loft([[.14, .14, .05, .03, 3], [.2, .18, .14, .08, 3.4], [.48, .19, .15, .085, 3.4], [.56, .15, .06, .03, 3]], 16, 3), 0, .5, -.42, -.72); // pack on the back
  put('light', new THREE.BoxGeometry(.035, .012, .24).translate(0, .279, .34), 0, .5, -.42, -.72); for (const s of [-1, 1]) put('dark', new THREE.BoxGeometry(.03, .012, .3).translate(s * .09, .268, .34), 0, .5, -.42, -.72);
  limb('suit', [0, .97, .06], [0, 1.1, .15], .085, .08);
  put('helm', loft([[-.215, .0, .03, .03], [-.19, .005, .1, .1], [-.1, .02, .175, .18], [.02, .02, .19, .19], [.13, .0, .16, .165], [.19, -.03, .08, .09]], 24, 4), 0, 1.225, .2, .12);
  put('visor', loft([[.0, .01, .17, .07, 2.6], [.05, .0, .197, .1, 2.6], [.13, -.005, .18, .105, 2.4], [.2, -.012, .12, .08, 2.2], [.232, -.015, .04, .03]], 20, 4), 0, 1.235, .2, .12);
  put('trim', loft([[-.2, .08, .012, .02], [-.1, .19, .03, .015], [.02, .205, .032, .012], [.12, .165, .02, .012]], 10, 3), 0, 1.225, .2, .12);
  for (const k in parts) { const g = mergeGeos(parts[k]); const m = new THREE.Mesh(g, M[k]); m.castShadow = !['glass', 'hot', 'light', 'rear'].includes(k); body.add(m); }
  if (CTF) body.add(new THREE.Mesh(mergeGeos(['paint', 'dark', 'metal', 'trim', 'suit', 'vest', 'helm'].flatMap(k => parts[k])), BIKE_INK));
