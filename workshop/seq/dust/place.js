} else if (DUST) {
  // wreckage between the ships: beside the way, and here and there on it
  for (const t in TYPES) TYPES[t].store = makeStore();
  const SP = 15, m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion(), Y = V3(0, 1, 0), names = Object.keys(TYPES);
  for (let gx = -440; gx < 440; gx += SP) for (let gz = -440; gz < 440; gz += SP) {
    const x = gx + (R() - .5) * SP * .85, z = gz + (R() - .5) * SP * .85, d = trailDist(x, z); if (d > 118 || inShip(x, z, 12)) continue;
    const idx = trailIndex(x, z), near = nearGate(idx), group = fbm(x / 45 + 11, z / 45 - 3, 2), on = d < HALF_W + 2; if (on && near) continue;
    if (R() > (on ? .4 : clamp((group - .3) * 1.5, .1, .62))) continue;
    const name = on ? pick(['beam', 'plate', 'rib', 'beam']) : pick(names), T = TYPES[name], s = on ? rnd(.6, .85) : R() < .16 && d > 24 ? rnd(1.6, 2.6) : rnd(.7, 1.3), y = groundH(x, z) - .25 * s, a = R() * 6.28;
    q.setFromAxisAngle(Y, a).multiply(q2.setFromEuler(new THREE.Euler(rnd(-.12, .12), 0, rnd(-.12, .12)))); m4.compose(V3(x, y, z), q, V3(s, s, s)); const c = new THREE.Color().setHSL(rnd(.05, .13), rnd(0, .25), rnd(.72, .95)); storeAdd(T.store, m4, c, c, x, y + 2 * s, z, 7 * s); collAdd(x, z, T.rad * s, 4 * s); TREE_COUNT++;
  }
  for (const t in TYPES) { const T = TYPES[t]; finishStore(T.store); T.nearPool = makePool(T.near, 160); T.farPool = makePool(T.far, 400); }
  buildShips();
