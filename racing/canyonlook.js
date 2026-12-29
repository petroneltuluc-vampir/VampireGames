// How the canyon looks: rock and sand with light that was worked out beforehand (racing/canyon-light-*.webp), crystals, stones, dry bushes.
// The light picture: above, the light that comes from everywhere (its square root); below, how far it is to the edge of the sun's shade (half grey: the edge).
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t;
const picture = src => new Promise(ok => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => ok(null); i.src = src; });
const rng = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

export async function makeLook(CY, { THREE, scene, renderer, SC, SUN_DIR, name, pause = () => {} }) { // pause: other things may happen in between
  const [rockP, roadP, lightP] = await Promise.all(['canyon-rock', name === 'race' ? 'canyon-road' : 'canyon-sand', 'canyon-light-' + name].map(f => picture('racing/' + f + '.webp')));
  const aniso = Math.min(8, renderer.capabilities.getMaxAnisotropy());
  const tex = (img, sx, sy, mirror) => { const t = new THREE.Texture(img || (() => { const c = document.createElement('canvas'); c.width = c.height = 4; const g = c.getContext('2d'); g.fillStyle = '#c99a6c'; g.fillRect(0, 0, 4, 4); return c; })()); t.wrapS = THREE.RepeatWrapping; t.wrapT = mirror ? THREE.MirroredRepeatWrapping : THREE.RepeatWrapping; t.repeat.set(1 / sx, 1 / sy); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; t.needsUpdate = true; return t; };
  const rockT = tex(rockP, 64, 48), roadT = name === 'race' ? tex(roadP, 44, 32, true) : tex(roadP, 24, 24); if (name === 'race') roadT.offset.set(0, .5);
  // ---------------- the light
  let LW = 4096, LH = 512, px;
  if (lightP) {
    LW = lightP.width; LH = lightP.height / 2; const c = document.createElement('canvas'); c.width = LW; c.height = LH * 2; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(lightP, 0, 0);
    px = g.getImageData(0, 0, LW, LH).data; const b = g.getImageData(0, LH, LW, LH).data; for (let i = 0; i < px.length; i += 4) px[i + 3] = b[i + 1]; c.width = c.height = 1;
  } else { LW = LH = 4; px = new Uint8ClampedArray(64).fill(190); }
  const lm = new THREE.DataTexture(px, LW, LH); lm.minFilter = THREE.LinearMipmapLinearFilter; lm.magFilter = THREE.LinearFilter; lm.generateMipmaps = true; lm.anisotropy = Math.min(4, aniso); lm.wrapS = name === 'race' ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; lm.needsUpdate = true;
  const U = { uLm: { value: lm }, uSunC: { value: new THREE.Color(1, .92, .78).multiplyScalar(1.45) }, uAmb: { value: new THREE.Color(.94, .97, 1.1).multiplyScalar(CY.lightMax * 1.72) }, uDir: { value: SUN_DIR }, uNear: { value: 9 / (SC.far - SC.near) } };
  // The surface keeps the sun's shade from the picture. The live shadows of vehicles are added to it: only what is less than 9 m away counts, the walls themselves are in the picture.
  const lit = map => {
    const m = new THREE.MeshLambertMaterial({ map, vertexColors: true });
    m.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, U);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 lmUv; varying vec2 vLm; varying float vNL; uniform vec3 uDir;').replace('#include <color_vertex>', 'vColor = vec4(pow(color.rgb*1.5, vec3(2.2)), 1.);').replace('#include <begin_vertex>', '#include <begin_vertex>\nvLm = lmUv; vNL = dot(normal, uDir);');
      const F = sh.fragmentShader, a = F.indexOf('#include <normal_fragment_begin>'), b = F.indexOf('#include <envmap_fragment>');
      sh.fragmentShader = (F.slice(0, a) + `
vec4 lm = texture2D(uLm, vLm); float e = max(fwidth(lm.a)*.75, .07), sunny = vNL > 0. ? smoothstep(.5 - e, .5 + e, lm.a) : 0.;
#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
if (sunny > 0. && receiveShadow) { vec3 q = vDirectionalShadowCoord[0].xyz + vec3(0., 0., directionalLightShadows[0].shadowBias); vec2 n = directionalLightShadows[0].shadowMapSize; float v = sunAt(q, n); if (v < 1.) sunny *= max(v, 1. - sunAt(q - vec3(0., 0., uNear), n)); }
#endif
vec3 outgoingLight = diffuseColor.rgb*(lm.rgb*lm.rgb*uAmb + uSunC*max(vNL, 0.)*sunny);
outgoingLight = min(outgoingLight, .6 + (outgoingLight - .6)*.5); // very bright places keep their pattern and do not turn white
` + F.slice(b)).replace('#include <common>', '#include <common>\nvarying vec2 vLm; varying float vNL; uniform sampler2D uLm; uniform vec3 uSunC, uAmb; uniform float uNear;');
    };
    m.customProgramCacheKey = () => 'canyon'; return m;
  };
  const mats = { rock: lit(rockT), road: lit(roadT) };
  // how much of the sun and how much of the light from everywhere reaches the ground here, 0 to 1
  const L2 = [1, 1];
  function lightAt(x, z) {
    const [u, v] = CY.lightUV(x, z), i = clamp(u * LW | 0, 0, LW - 1), j = clamp(v * LH | 0, 0, LH - 1), k = (j * LW + i) * 4;
    L2[0] = clamp((px[k + 3] / 255 - .5) * 3 + .5, 0, 1); const a = (px[k] + px[k + 1] + px[k + 2]) / 765; L2[1] = clamp(a * a * CY.lightMax / .42, 0, 1); return L2;
  }
  // ---------------- all surfaces, cut into pieces, so that only what is near and in view is drawn
  await pause(); const parts = new Map(), pieces = [], nets = [], sheets = CY.sheets(); for (const q of sheets) {
    await pause();
    const { P, T, L, C, m } = q, n = P.length / 3, N = new Float32Array(n * 3); let I = q.I;
    if (!I) { I = []; for (let i = 0; i < q.n - 1; i++) { if (q.skip && q.skip[i + 1]) continue; for (let j = 0; j < m - 1; j++) { const a = i * m + j, b = a + m; q.flip ? I.push(a, b, a + 1, b, b + 1, a + 1) : I.push(a, a + 1, b, b, a + 1, b + 1); } } }
    for (let k = 0; k < I.length; k += 3) {
      const a = I[k] * 3, b = I[k + 1] * 3, c = I[k + 2] * 3, x1 = P[b] - P[a], y1 = P[b + 1] - P[a + 1], z1 = P[b + 2] - P[a + 2], x2 = P[c] - P[a], y2 = P[c + 1] - P[a + 1], z2 = P[c + 2] - P[a + 2], x = y1 * z2 - z1 * y2, y = z1 * x2 - x1 * z2, z = x1 * y2 - y1 * x2;
      for (const v of [a, b, c]) { N[v] += x; N[v + 1] += y; N[v + 2] += z; }
    }
    const join = (a, b) => { for (let e = 0; e < 3; e++) N[a * 3 + e] = N[b * 3 + e] = N[a * 3 + e] + N[b * 3 + e]; }; // where a net closes, both ends have the same direction
    if (q.name.startsWith('wall') || q.name === 'tower') for (let j = 0; j < m; j++) join(j, (q.n - 1) * m + j); if (q.name === 'arch') for (let i = 0; i < q.n; i++) join(i * m, i * m + m - 1);
    nets.push({ q, I, N });
  }
  { // the walls of the flag world are cut into strips: where two of them meet, both have the same direction
    const M = new Map(), ends = f => { for (const { q, N } of nets) if (q.name === 'cliff' || q.name === 'rim') for (const i of [0, q.n - 1]) for (let j = 0; j < q.m; j++) { const v = (i * q.m + j) * 3; f(q.kind + Math.round(q.P[v] * 50) + ',' + Math.round(q.P[v + 1] * 50) + ',' + Math.round(q.P[v + 2] * 50), N, v); } };
    ends((k, N, v) => { const a = M.get(k) || M.set(k, [0, 0, 0]).get(k); a[0] += N[v]; a[1] += N[v + 1]; a[2] += N[v + 2]; }); ends((k, N, v) => { const a = M.get(k); N[v] = a[0]; N[v + 1] = a[1]; N[v + 2] = a[2]; });
  }
  for (const { q, I, N } of nets) {
    const { P, T, L, C } = q, n = P.length / 3, nums = new Map();
    for (let k = 0; k < I.length; k += 3) {
      if (k % 6144 === 0) await pause();
      const key = CY.pieceOf(q, I[k]) + q.kind; let G = parts.get(key); if (!G) parts.set(key, G = { kind: q.kind, at: CY.pieceOf(q, I[k]), P: [], N: [], T: [], L: [], C: [], I: [] }); let num = nums.get(key); if (!num) nums.set(key, num = new Int32Array(n).fill(-1));
      for (let e = 0; e < 3; e++) { const v = I[k + e]; if (num[v] < 0) { num[v] = G.P.length / 3; const l = 127 / (Math.hypot(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]) || 1); G.P.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); G.N.push(N[v * 3] * l, N[v * 3 + 1] * l, N[v * 3 + 2] * l, 0); G.T.push(T[v * 2], T[v * 2 + 1]); G.L.push(L[v * 2] * 65535, L[v * 2 + 1] * 65535); G.C.push(C[v * 3], C[v * 3 + 1], C[v * 3 + 2], 255); } G.I.push(num[v]); }
    }
  }
  for (const G of parts.values()) {
    await pause();
    const g = new THREE.BufferGeometry(), put = (n, a, k, norm) => g.setAttribute(n, new THREE.BufferAttribute(a, k, norm)); put('position', new Float32Array(G.P), 3); put('normal', new Int8Array(G.N), 4, true); put('uv', new Float32Array(G.T), 2); put('lmUv', new Uint16Array(G.L), 2, true); put('color', new Uint8Array(G.C), 4, true);
    g.setIndex(G.P.length / 3 < 65536 ? new THREE.BufferAttribute(new Uint16Array(G.I), 1) : new THREE.BufferAttribute(new Uint32Array(G.I), 1)); g.computeBoundingSphere();
    const o = new THREE.Mesh(g, mats[G.kind]); o.castShadow = G.kind === 'rock'; o.receiveShadow = true; o.userData.at = G.at; scene.add(o); pieces.push(o);
  }
  parts.clear();
  function draw(cam, far) { for (const o of pieces) o.visible = CY.pieceNear(o.userData.at, cam, far, o.geometry.boundingSphere); }

  // ================================================================ what grows and lies about
  // a bush of long pointed crystals with a few dark thorns between them. Its colour comes from the instance, the shapes only carry light and dark
  function crystalGeo(seed, n, sides, thorns, wide) {
    const R = rng(seed), P = [], C = [], I = [], v = new THREE.Vector3(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), d = new THREE.Vector3();
    const rod = (dir, base, len, r, k, tip, lo, hi, twist) => {
      q.setFromUnitVectors(up, dir); const o = P.length / 3, put = (x, y, z, c) => { v.set(x, y, z).applyQuaternion(q); P.push(v.x + base[0], v.y + base[1], v.z + base[2]); C.push(c, c, c); };
      for (let i = 0; i < k; i++) { const a = twist + i / k * 6.2832; put(Math.cos(a) * r * .72, 0, Math.sin(a) * r * .72, lo); } if (tip) for (let i = 0; i < k; i++) { const a = twist + i / k * 6.2832; put(Math.cos(a) * r, len * (1 - tip), Math.sin(a) * r, lerp(lo, hi, .62) * (i % 2 ? 1 : .86)); } put(0, len, 0, hi);
      const top = P.length / 3 - 1, b = tip ? o + k : o; if (tip) for (let i = 0; i < k; i++) { const j = (i + 1) % k; I.push(o + i, o + k + i, o + j, o + j, o + k + i, o + k + j); } for (let i = 0; i < k; i++) I.push(b + i, top, b + (i + 1) % k);
    };
    for (let i = 0; i < n; i++) { // the longest ones in the middle, almost upright
      const t = (i + .5) / n, a = i * 2.39996 + R(), lean = wide * t ** .8 * (.85 + .3 * R()); d.set(Math.cos(a) * Math.sin(lean), Math.cos(lean), Math.sin(a) * Math.sin(lean)); const len = lerp(1, .42, t) * (.75 + .4 * R()), r = (.036 + .036 * R()) * (sides < 5 ? 1.6 : 1) * (1.15 - .35 * t);
      rod(d, [Math.cos(a) * .2 * t, -.04, Math.sin(a) * .2 * t], len, r, sides, .2 + .12 * R(), .3, 1.5, R() * 6);
    }
    for (let i = 0; i < thorns; i++) { const a = i * 2.7 + R(), lean = .5 + .85 * R(); d.set(Math.cos(a) * Math.sin(lean), Math.cos(lean), Math.sin(a) * Math.sin(lean)); rod(d, [Math.cos(a) * .1, -.03, Math.sin(a) * .1], .65 + .45 * R(), .022, 3, 0, .05, .13, 0); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeVertexNormals(); return g;
  }
  // a rounded block of the same rock
  function boulderGeo(seed, detail, noise) {
    const g = new THREE.IcosahedronGeometry(1, detail), p = g.attributes.position, uv = new Float32Array(p.count * 2), o = seed * 7.3;
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = .72 + .5 * noise(x * 1.3 + y * .7 + o, z * 1.3 - y * .6 + 9) + .1 * noise(x * 4 + o, y * 5 + z * 3), step = Math.round(y * 3.2) / 3.2, r = k * (1 + .07 * Math.cos((y - step) * 20)); // soft layers
      p.setXYZ(i, x * r * 1.12, y * r * .82, z * r); const a = Math.atan2(z, x); uv[i * 2] = a / 6.2832 * 7 + seed * 11; uv[i * 2 + 1] = y * 1.7 + seed * 5;
    }
    for (let i = 0; i < p.count; i += 3) { let lo = 1e9, hi = -1e9; for (let e = 0; e < 3; e++) { lo = Math.min(lo, uv[(i + e) * 2]); hi = Math.max(hi, uv[(i + e) * 2]); } if (hi - lo > 3.5) for (let e = 0; e < 3; e++) if (uv[(i + e) * 2] < lo + 3.5) uv[(i + e) * 2] += 7; } // no smeared strip where the picture meets itself
    g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); // smooth directions, although the triangles do not share their corners
    const M = new Map(), key = i => Math.round(p.getX(i) * 500) + ',' + Math.round(p.getY(i) * 500) + ',' + Math.round(p.getZ(i) * 500); g.computeVertexNormals(); const n = g.attributes.normal; for (let i = 0; i < p.count; i++) { const k = key(i), a = M.get(k) || M.set(k, [0, 0, 0]).get(k); a[0] += n.getX(i); a[1] += n.getY(i); a[2] += n.getZ(i); } for (let i = 0; i < p.count; i++) { const a = M.get(key(i)), l = Math.hypot(...a) || 1; n.setXYZ(i, a[0] / l, a[1] / l, a[2] / l); } return g;
  }
  function pebbleGeo(seed) { const R = rng(seed), g = new THREE.IcosahedronGeometry(1, 0), p = g.attributes.position, M = new Map(); for (let i = 0; i < p.count; i++) { const k = p.getX(i).toFixed(2) + p.getY(i).toFixed(2) + p.getZ(i).toFixed(2), s = M.get(k) || M.set(k, .72 + .5 * R()).get(k); p.setXYZ(i, p.getX(i) * s * 1.15, p.getY(i) * s * .72, p.getZ(i) * s); } g.computeVertexNormals(); return g; }
  // a post of a gate: rounded blocks of rock on top of each other, a little crooked. Between them it is dark
  function pillarGeo(seed, h, noise) {
    const R = rng(seed), n = 14, rows = 30, blocks = 5, P = [], T = [], C = [], I = [], B = Array.from({ length: blocks }, (_, k) => [lerp(1.02, .6, k / (blocks - 1)) * (.9 + .2 * R()), (R() - .5) * .22, (R() - .5) * .22, R() * 6]);
    for (let j = 0; j <= rows; j++) { const t = j / rows * blocks * .9999, k = t | 0, f = Math.abs((t - k) * 2 - 1), [r, x, z, o] = B[k], y = j / rows * h - .4, e = 1 - .26 * f ** 5, c = 1 - .55 * f ** 8;
      for (let i = 0; i <= n; i++) { const a = i / n * 6.2832, q = r * e * (.88 + .3 * noise(Math.cos(a) * 1.4 + o, Math.sin(a) * 1.4 + y * .9 + 7)); P.push(x + Math.cos(a) * q, y, z + Math.sin(a) * q); T.push(i / n * 6 + seed * 3, y + seed * 2.3); C.push(c, c, c); } }
    const w = n + 1; for (let j = 0; j < rows; j++) for (let i = 0; i < n; i++) { const a = j * w + i; I.push(a, a + w, a + 1, a + 1, a + w, a + w + 1); } const top = P.length / 3; P.push(B[4][1], h - .3, B[4][2]); T.push(3 + seed * 3, h + 1 + seed * 2.3); C.push(1, 1, 1); for (let i = 0; i < n; i++) I.push(rows * w + i, top, rows * w + i + 1);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(T, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeVertexNormals();
    const N = g.attributes.normal; for (let j = 0; j <= rows; j++) { const a = j * w, b = a + n, x = N.getX(a) + N.getX(b), y = N.getY(a) + N.getY(b), z = N.getZ(a) + N.getZ(b), l = Math.hypot(x, y, z) || 1; N.setXYZ(a, x / l, y / l, z / l); N.setXYZ(b, x / l, y / l, z / l); } return g;
  }
  const crystalMat = new THREE.MeshPhongMaterial({ vertexColors: true, flatShading: true, shininess: 70, specular: '#8890b8' }); crystalMat.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb*.3;'); };
  const blockT = rockT.clone(); blockT.repeat.set(1 / 40, 1 / 30); blockT.needsUpdate = true;
  return { mats, pieces, draw, lightAt, U, crystalGeo, boulderGeo, pebbleGeo, pillarGeo, crystalMat, blockMat: new THREE.MeshLambertMaterial({ map: blockT }), pillarMat: new THREE.MeshLambertMaterial({ map: blockT, vertexColors: true }), pebbleMat: new THREE.MeshLambertMaterial({ flatShading: true }) };
}
