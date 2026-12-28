if (CTF) {
  for (const t in TYPES) TYPES[t].store = makeStore();
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), Y = V3(0, 1, 0), big = Object.keys(TYPES).filter(t => !TYPES[t].young);
  for (const t of TREES) { const T = TYPES[pick(big)], y = groundH(t.x, t.z) - 5, g = rnd(.74, 1.02); q.setFromAxisAngle(Y, R() * 6.28); m4.compose(V3(t.x, y, t.z), q, V3(t.s, rnd(.9, 1.15), t.s)); storeAdd(T.store, m4, new THREE.Color().setHSL(rnd(.2, .29), rnd(.2, .5), rnd(.62, .86)), new THREE.Color(g, g * rnd(.86, 1), g * rnd(.8, 1)), t.x, y + 95, t.z, 112); collAdd(t.x, t.z, trunkR(3.5) * t.s); TREE_COUNT++; }
  // the roots: one shape for each tree. The tips are so low that bikes hop over them
  const rootMat = mossy(new THREE.MeshLambertMaterial({ map: texRedBark, vertexColors: true, emissive: '#1c0703' }), { up: 1.35, low: .75, reach: 3, patchy: 1.1, start: .62 });
  for (const t of TREES) {
    const B = new SurfaceBuilder(), uv = [];
    for (const o of t.roots) {
      if (o.pts.length < 2) continue; const P = [], O = o.pts; for (let i = 0; i < O.length; i++) { P.push(O[i]); if (i < O.length - 1) { const a = O[Math.max(0, i - 1)], b = O[i], c = O[i + 1], d = O[Math.min(O.length - 1, i + 2)]; P.push(b.map((v, k) => (v + c[k]) * .5625 - (a[k] + d[k]) * .0625)); } } const n = P.length; // twice as fine, along a soft curve
      const n0 = B.s.length / 3, W = DETAILED ? 28 : 18, ph = R() * 9;
      B.sheet(W, n - 1, (u, v) => {
        const i = Math.min(n - 1, Math.round(v * (n - 1))), A = P[Math.max(0, i - 1)], C = P[Math.min(n - 1, i + 1)], l = Math.hypot(C[0] - A[0], C[1] - A[1]) || 1, nx = -(C[1] - A[1]) / l, nz = (C[0] - A[0]) / l, [x, z, r0, h0] = P[i], tip = i === n - 1, soft = Math.min(1, i / 4), r = tip ? .15 : r0 * (.35 + .65 * Math.sqrt(soft)), h = tip ? 0 : h0 * (.55 + .45 * soft);
        const a = (u * 2 - 1) * 1.72, k = 1 + .045 * Math.sin(a * 3 + ph + i * .12) + .08 * (vnoise(x / 14 + a, z / 14) - .5), s = Math.sin(clamp(a, -1.57, 1.57)) * r * k, X = x + nx * s, Z = z + nz * s, up = Math.pow(Math.max(0, Math.cos(a)), .72);
        return [X, groundH(X, Z) - .5 - (Math.abs(a) > 1.6 ? 1.5 : 0) + (h + .5) * up * k - skirtOf(h) * up * .9, Z];
      }, () => ['#d8d0cc', '#000000', 0], false);
      for (let i = n0; i < B.s.length / 3; i++) uv.push(B.s[i * 3] * 3, B.s[i * 3 + 1] * n * 2 / 13);
      for (const [x, z, r, h] of P) if (h <= ROOT_PASS + .6) smallAdd(x, z, r, h - skirtOf(h) + .9);
    }
    const g = B.build(); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.deleteAttribute('aGlow'); g.deleteAttribute('aSurf'); g.computeBoundingSphere(); const m = new THREE.Mesh(g, rootMat); m.castShadow = m.receiveShadow = true; const g2 = new THREE.Group(); g2.add(m, inked(m)); scene.add(g2); t.mesh = g2;
  }
  for (let k = 0, n = 0; k < 4000 && n < 55; k++) { // young trees at the edges of the valleys show how big the old ones are
    const [x, z] = inWorld(), c = collide(x, z, 0), h = rnd(7, 20); if (c < 1.5 || c > 6 || !woodFree(x, z)) continue; n++; const y = groundH(x, z) - .4; q.setFromAxisAngle(Y, R() * 6.28); m4.compose(V3(x, y, z), q, V3(h, h, h)); storeAdd(TYPES.young.store, m4, new THREE.Color().setHSL(rnd(.22, .3), rnd(.3, .5), rnd(.7, .9)), new THREE.Color(1, 1, 1), x, y + h * .5, z, h * .6); collAdd(x, z, .35);
  }
  for (const t in TYPES) { const T = TYPES[t]; finishStore(T.store); T.nearPool = makePool(T.near, 220); T.farPool = makePool(T.far, 900); }
  // fallen trunks: the giant ones are hollow, bikes can fly right through them; the thin ones are hopped over
  const barkM = redMat(); barkM.side = THREE.DoubleSide; const TAU = Math.PI * 2;
  const hollow = (() => {
    const B = new SurfaceBuilder(), L = LOG_L, rg = mulberry(91), rag = [rg() * 6, rg() * 6], uv = [], edge = (k, u) => 1.5 + Math.sin(u * TAU * 2 + rag[k]) + .45 * Math.sin(u * TAU * 5 + rag[k] * 2), // softly worn ends
     z = (u, v) => lerp(-L / 2 + edge(0, u), L / 2 - edge(1, u), v), wob = (a, v) => 1 + .05 * Math.cos(a * 9 + v * 3) + .05 * Math.sin(a * 4 + v * 5);
    B.sheet(64, 14, (u, v) => { const a = -u * TAU, k = 6.5 * wob(a, v); return [Math.cos(a) * k, Math.sin(a) * k, z(u, v)]; }, () => ['#c8c8c8', '#000000', 0]);
    B.sheet(64, 14, (u, v) => { const a = u * TAU, k = 5.75 * wob(-a, v); return [Math.cos(a) * k, Math.sin(a) * k, z(1 - u, v)]; }, () => ['#8a7a70', '#000000', 0]);
    for (const e of [0, 1]) B.sheet(64, 1, (u, v) => { const a = -u * TAU, k = (v ? 5.75 : 6.5) * wob(a, e); return [Math.cos(a) * k, Math.sin(a) * k, z(u, e)]; }, () => ['#e0c8a0', '#000000', 0]);
    for (let i = 0; i < B.s.length / 3; i++) uv.push(B.s[i * 3] * 5, B.p[i * 3 + 2] / 17);
    const g = B.build(); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); return g;
  })();
  LOGS.forEach(([x, z, a]) => {
    const m = new THREE.Mesh(hollow, barkM); m.position.set(x, groundH(x, z) + 2.9, z); m.rotation.y = a; m.castShadow = m.receiveShadow = true; scene.add(m, inked(m));
    const sx = Math.sin(a), cz = Math.cos(a); for (let d = -LOG_L / 2 + 2; d <= LOG_L / 2 - 2; d += 1.5) for (const s of [-1, 1]) collAdd(x + sx * d + cz * s * 6.2, z + cz * d - sx * s * 6.2, .7);
  });
  const lg = new THREE.CylinderGeometry(.82, 1, 1, 12, 5); lg.rotateX(Math.PI / 2); { const n = lg.attributes.position.count, c = new Float32Array(n * 3).fill(.8); lg.setAttribute('color', new THREE.BufferAttribute(c, 3)); }
  const NL = 30, logs = new THREE.InstancedMesh(lg, barkM, NL), e = new THREE.Euler(); let n = 0;
  for (let k = 0; k < 2500 && n < NL; k++) {
    const [x, z] = inWorld(), a = R() * TAU, L = rnd(9, 19), r = rnd(.55, 1.05), sx = Math.sin(a), cz = Math.cos(a); let ok = woodFree(x, z);
    for (let d = -L / 2; ok && d <= L / 2; d += 2) if (collide(x + sx * d, z + cz * d, 0) < 1.5) ok = false; if (!ok) continue;
    const y1 = groundH(x + sx * L / 2, z + cz * L / 2), y0 = groundH(x - sx * L / 2, z - cz * L / 2), y = Math.max((y0 + y1) / 2, groundH(x, z) - .2) + r * .55;
    q.setFromEuler(e.set(-Math.atan2(y1 - y0, L), a, 0, 'YXZ')); m4.compose(V3(x, y, z), q, V3(r, r, L)); logs.setMatrixAt(n++, m4);
    for (let d = -L / 2; d <= L / 2; d += 1.6) { const px = x + sx * d, pz = z + cz * d; smallAdd(px, pz, r, y + (y1 - y0) * d / L + r - groundH(px, pz)); }
  }
  logs.count = n; logs.castShadow = logs.receiveShadow = true; logs.frustumCulled = false; scene.add(logs); { const o = new THREE.InstancedMesh(lg, INK, NL); o.instanceMatrix = logs.instanceMatrix; o.count = n; o.frustumCulled = false; scene.add(o); }
  // the mother tree in the middle stands on its roots; there is room to fly between them
  {
    const MUM = 1.65, B = new SurfaceBuilder(), uv = [], leaf = new GeoBuilder(), hang = new GeoBuilder(), NR = 7, rg = mulberry(17), r = (a, b) => a + (b - a) * rg(), g0 = groundH(0, 0);
    const mark = (n0, fu, fv) => { for (let i = n0; i < B.s.length / 3; i++) uv.push(B.s[i * 3] * fu, fv(i)); };
    const Rm = h => 10.5 * (1 - .4 * h / 130) + 3 * Math.exp(-(h - 11) / 7);
    B.sheet(56, 18, (u, v) => { const a = -u * TAU, y = 10.5 + 125 * Math.pow(v, 1.8), n = vnoise(Math.cos(a) * 2 + 9, Math.sin(a) * 2 + y * .02) - .5, k = Rm(y) * (1 + .16 * n + .045 * Math.cos(a * 18) + .1 * Math.exp(-(y - 10) / 9) * Math.cos(a * NR)); return [Math.cos(a) * k, y, Math.sin(a) * k]; }, () => ['#ffffff', '#000000', 0]); mark(0, 14, i => B.p[i * 3 + 1] / 17);
    let n0 = B.s.length / 3; B.sheet(56, 5, (u, v) => { const a = u * TAU, k = v * 13.4 * (1 + .1 * Math.cos(a * NR)); return [Math.cos(a) * k, 14.5 - 4 * v * v + .8 * Math.sin(a * 5) * v * (1 - v), Math.sin(a) * k]; }, () => ['#7a6a60', '#000000', 0]); mark(n0, 9, i => B.s[i * 3 + 1] * 1.5);
    for (let k = 0; k < NR; k++) {
      const a = k / NR * TAU + Math.PI / NR, ca = Math.cos(a), sa = Math.sin(a), tw = r(-.12, .12); n0 = B.s.length / 3;
      const at = t => { const d = 9.5 + 9.5 * Math.sin(Math.min(1, t) * 1.45) + t * t * 1.5, y = 17 * Math.pow(1 - t, 1.05) - 1.2, b = a + tw * t; return [Math.cos(b) * d, y, Math.sin(b) * d]; };
      B.sheet(14, 14, (u, v) => { const p = at(v), b = u * TAU, q = (3.2 - 1.7 * Math.sin(Math.min(1, v * 1.15) * 1.5) + 1.5 * Math.pow(v, 6)) * (1 + .09 * Math.cos(b * 5 + v * 6)); return [p[0] - sa * Math.cos(b) * q + ca * Math.sin(b) * q * .8, p[1] + Math.sin(b) * q * .45, p[2] + ca * Math.cos(b) * q + sa * Math.sin(b) * q * .8]; }, () => ['#d0c8c4', '#000000', 0]); mark(n0, 2, i => B.s[i * 3 + 1] * 1.4);
      for (let t = .15; t < 1.01; t += .085) { const c = at(t); MUM_LEGS.push([c[0] * MUM, g0 + c[1] * MUM, c[2] * MUM, 2.4 * MUM]); }
      const f = at(.88); collAdd(f[0] * MUM, f[2] * MUM, 1.9 * MUM); const f2 = at(.7); collAdd(f2[0] * MUM, f2[2] * MUM, 1.2 * MUM);
    }
    for (let k = 0; k < 60; k++) { const a = r(0, TAU), d = r(3, 13), x = Math.cos(a) * d, z = Math.sin(a) * d, h = r(1.5, 5), w = r(1, 2.4), y = 14.2 - 4 * (d / 13.4) ** 2, c = Math.cos(a + 1.3) * w, s = Math.sin(a + 1.3) * w, nn = V3(Math.cos(a), .4, Math.sin(a)).normalize(); hang.quad(V3(x, y - h, z), V3(x + c, y - h, z + s), V3(x + c, y + .6, z + s), V3(x, y + .6, z), [nn, nn, nn, nn], undefined, [.5, .5, 1, 1]); }
    for (let k = 0; k < 150; k++) { const a = r(0, TAU), y = r(48, 140), d = r(8, 24) * Math.sin(Math.PI * clamp((y - 40) / 110, .1, .95)), c = V3(Math.cos(a) * d, y, Math.sin(a) * d), s = r(9, 14) / 2, f = V3(r(-1, 1), r(-.8, .8), r(-1, 1)).normalize(), u = new THREE.Vector3().crossVectors(f, V3(0, 1, 0)).normalize().multiplyScalar(s), v = new THREE.Vector3().crossVectors(u, f).normalize().multiplyScalar(s), nn = V3(Math.cos(a) * .5, .8, Math.sin(a) * .5).normalize(), sh = r(.5, .85); leaf.quad(c.clone().sub(u).sub(v), c.clone().add(u).sub(v), c.clone().add(u).add(v), c.clone().sub(u).add(v), [nn, nn, nn, nn], undefined, [sh, sh, sh, sh]); }
    const g = B.build(); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); const big = new THREE.Group(); big.position.y = g0; big.scale.setScalar(MUM);
    for (const [geo, mat, sh] of [[g, barkM, true], [leaf.build(), leafyMat(texSeqLeaf, '#0c1c07'), false], [hang.build(), leafyMat(texDrape, '#1a2a08'), false]]) { const m = new THREE.Mesh(geo, mat); m.castShadow = sh; m.receiveShadow = true; big.add(m); if (sh) big.add(inked(m)); }
    // seeds that never fell: they glow under the roof of roots
    const im = new THREE.InstancedMesh(seedGeo(3, 1), glowing(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }), 'plant', { own: true }), 46);
    for (let k = 0; k < 46; k++) { const a = r(0, TAU), d = r(2, 12.5), s = r(.7, 1.5); q.setFromEuler(e.set(Math.PI + r(-.3, .3), r(0, 6), r(-.3, .3))); m4.compose(V3(Math.cos(a) * d, 13.4 - 4 * (d / 13.4) ** 2 - r(.4, 3.5), Math.sin(a) * d), q, V3(s, s, s)); im.setMatrixAt(k, m4); im.setColorAt(k, new THREE.Color(SEED_COLS[k % 3])); }
    im.frustumCulled = false; big.add(im); scene.add(big);
  }
} else
