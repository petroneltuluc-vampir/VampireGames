if (CTF) {
  for (const t in TYPES) TYPES[t].store = makeStore();
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), Y = V3(0, 1, 0);
  // the colours tell where you are: warm around the orange base, pink in the middle, cool around the blue base
  const WARM = ['#ff9a4a', '#ffc04a', '#ff7058', '#ff8a6a'], ROSE = ['#ff5f8e', '#ff86b4', '#ff6f6a', '#f07ad8'], COOL = ['#38b6e8', '#5a8cff', '#2fd0c4', '#8a7cff'];
  const tintAt = x => { const k = clamp(x / 190 + rnd(-.45, .45), -1, 1); return new THREE.Color(pick(k < -.38 ? WARM : k > .38 ? COOL : ROSE)).multiplyScalar(rnd(.92, 1.08)); };
  const put = (type, x, z, s, yaw, c, tall) => { const y = groundH(x, z) - .5; q.setFromAxisAngle(Y, yaw); m4.compose(V3(x, y, z), q, V3(s, s * tall, s)); storeAdd(TYPES[type].store, m4, c, new THREE.Color().setHSL(rnd(.04, .14), .5, rnd(.88, .97)), x, y + 24 * s, z, 30 * s); TREE_COUNT++; };
  // arches over the paths: fly through
  for (const A of LANES) for (const x of A ? [-185, -95, 0, 95, 185] : [-170, -95, 95, 170]) { const z = laneZ(A, x), dz = laneZ(A, x + 1) - laneZ(A, x - 1), yaw = Math.atan2(2, dz), s = rnd(1.02, 1.2); put('arch', x, z, s, yaw, tintAt(x), 1); for (const k of [-1, 1]) collAdd(x + Math.cos(yaw) * k * 11.6 * s, z - Math.sin(yaw) * k * 11.6 * s, 1.5 * s, 14); }
  // the trees: groves and clearings, always far enough apart to fly between them; a thick belt outside the world
  const TREES = [], kinds = ['balls', 'bowls', 'beads', 'spiral', 'balloon'];
  for (let k = 0; k < 9000 && TREES.length < 420; k++) {
    const a = R() * 6.2832, d = Math.sqrt(R()) * (WORLD_R + 130), x = Math.cos(a) * d, z = Math.sin(a) * d, out = d > WORLD_R + 12, gap = out ? 27 : 30 + 26 * vnoise(x / 80 + 4, z / 80);
    if (d > WORLD_R - 10 && !out || !out && (laneDist(x, z) < LANE_W + 9 || Math.hypot(x, z) < DOME_R + 18 || TEAMS.some(t => Math.hypot(x - t.x, z - t.z) < 44)) || TREES.some(t => Math.hypot(t[0] - x, t[1] - z) < gap)) continue;
    TREES.push([x, z]); const near = !out && laneDist(x, z) < 30, s = rnd(.72, 1.2) * (near ? .9 : 1.1), kind = kinds[Math.floor(clamp(vnoise(x / 60 + 30, z / 60) * 1.5 - .25 + rnd(-.18, .18), 0, .999) * 5)]; put(kind, x, z, s, R() * 6.28, tintAt(x), rnd(.88, 1.15)); collAdd(x, z, (kind === 'balloon' ? 1 : 1.8) * s, 22);
  }
  for (const t in TYPES) { const T = TYPES[t]; finishStore(T.store); T.nearPool = makePool(T.near, 160); T.farPool = makePool(T.far, 260); }
  { // the middle of the world: three crossing arches, and a small shining planet that hangs under them
    const g = new THREE.Group(), y = groundH(0, 0), crown = TYPES.arch.near[1][1], mat = crown.clone(); mat.onBeforeCompile = crown.onBeforeCompile; mat.customProgramCacheKey = crown.customProgramCacheKey; g.position.y = y;
    const add = (B, col) => { const m = new THREE.Mesh(bare(B), mat.clone()); m.material.onBeforeCompile = mat.onBeforeCompile; m.material.customProgramCacheKey = mat.customProgramCacheKey; m.material.color.set(col); m.castShadow = m.receiveShadow = true; const o = new THREE.Group(); o.add(m, inked(m)); g.add(o); return o; };
    ['#ff9a4a', '#ff5f8e', '#38b6e8'].forEach((c, k) => { const B = new SurfaceBuilder(); tubeTo(B, 12, 48, t => { const a = -.1 + t * (Math.PI + .2); return [Math.cos(a) * DOME_R, Math.sin(a) * (DOME_R - 1 + k * 3.4)]; }, t => 2.1 - .9 * Math.sin(t * Math.PI), MID, PALE); const a = (k * 2 + 1) * Math.PI / 6; add(B, c).rotation.y = a; for (const s of [-1, 1]) collAdd(Math.cos(a) * DOME_R * s, -Math.sin(a) * DOME_R * s, 2.3, 16); });
    const P = new SurfaceBuilder(); ballTo(P, 26, 0, 0, 0, 5, DEEP, PALE); const O = new SurfaceBuilder(); O.sheet(40, 1, (u, v) => { const a = u * 6.2832, r = 7 + v * 3.4; return [Math.cos(a) * r, .22, -Math.sin(a) * r]; }, () => [PALE, '#000', 0]); O.sheet(40, 1, (u, v) => { const a = u * 6.2832, r = 7 + v * 3.4; return [Math.cos(a) * r, -.22, Math.sin(a) * r]; }, () => [PALE, '#000', 0]); O.sheet(40, 1, (u, v) => { const a = u * 6.2832; return [Math.cos(a) * 10.4, v * .44 - .22, -Math.sin(a) * 10.4]; }, () => [PALE, '#000', 0]);
    for (const [B, c] of [[P, '#ffd24a'], [O, '#ff86b4']]) { const o = add(B, c); o.position.y = 25; o.rotation.set(.4, 0, .25); } scene.add(g);
  }
