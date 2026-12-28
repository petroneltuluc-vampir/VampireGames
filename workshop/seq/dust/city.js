// the ship graveyard: far away stand the remains of a city of towers
let CITY = null;
if (DUST) {
  CITY = new THREE.Group(); R = mulberry(515); const P = [], C = [], c = new THREE.Color(), haze = FOG.clone();
  const quad = (a, b, d, e, col) => { P.push(...a, ...b, ...d, ...a, ...d, ...e); for (let k = 0; k < 6; k++) C.push(col.r, col.g, col.b); };
  for (const [dist, n, fog, tall] of [[270, 84, .66, 104], [245, 70, .46, 122], [222, 52, .24, 84]]) for (let k = 0; k < n; k++) {
    const t = (k + R()) / n, az = CITY_AZ + (t - .5) * 3.3, mid = Math.exp(-(((t - .5) * 3.1) ** 2)), w = rnd(4, 10.5), h = (tall * (.16 + .84 * mid)) * rnd(.35, 1), lean = R() < .14 ? rnd(-.22, .22) : rnd(-.02, .02), x0 = Math.cos(az) * dist, z0 = Math.sin(az) * dist, sx = -Math.sin(az), sz = Math.cos(az);
    const at = (u, y) => [x0 + sx * (u + lean * y), y - 9, z0 + sz * (u + lean * y)], lit = new THREE.Color('#93a0a4').lerp(haze, fog), dark = new THREE.Color('#4a5866').lerp(haze, fog), win = new THREE.Color('#2f3a48').lerp(haze, fog * .95);
    // a front with a light and a dark side, its top torn off in steps
    const N = 6, J = []; for (let i = 0; i <= N; i++) J.push(h * (R() < .62 && i ? J[i - 1] / h : R() < .3 ? rnd(.55, .85) : rnd(.92, 1))); const cut = w * rnd(-.1, .3);
    for (let i = 0; i < N; i++) { const a = -w + i / N * 2 * w, b = a + 2 * w / N; quad(at(a, -40), at(b, -40), at(b, J[i] + 9 + (i % 3 === 2 ? -rnd(0, 3) : 0)), at(a, J[i] + 9), (a + b) / 2 < cut ? lit : dark); }
    if (R() < .5) { const a = rnd(-w, w * .6); quad(at(a, h * .8), at(a + .5, h * .8), at(a + .5, h * 1.12 + 9), at(a, h * 1.12 + 9), dark); } // bare steel
    for (let y = 12; y < h * .72; y += 3.4) for (let u = -w + 1; u < w - 1.4; u += 2.2) if (R() < .55) quad(at(u, y), at(u + 1.2, y), at(u + 1.2, y + 1.7), at(u, y + 1.7), win);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide, fog: false })); m.frustumCulled = false; CITY.add(m);
  // smoke over the city
  const st = canvasTex(128, 256, (q, w, h) => { for (let i = 0; i < 60; i++) { const t = i / 60, x = w / 2 + Math.sin(t * 5) * 12 + (R() - .5) * 26 * t, r = 5 + 24 * t; q.globalAlpha = .5 * (1 - t); q.fillStyle = i % 3 ? '#8a8076' : '#6b655f'; q.beginPath(); q.arc(x, h - t * (h - 30) - 8, r, 0, 7); q.fill(); } });
  for (const [o, s] of [[-.5, 60], [.15, 85], [.62, 55]]) { const a = CITY_AZ + o, p = new THREE.Mesh(new THREE.PlaneGeometry(s * .5, s), new THREE.MeshBasicMaterial({ map: st, transparent: true, opacity: .6, fog: false, depthWrite: false, side: THREE.DoubleSide })); p.position.set(Math.cos(a) * 218, s * .5 + 8, Math.sin(a) * 218); p.rotation.y = -a - Math.PI / 2; CITY.add(p); }
  SKY_OBJECTS.add(CITY); skyScene.add(SKY_OBJECTS);
}
