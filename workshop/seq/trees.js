// ---------------------------------------------------------------- the sequoia forest: red giants, moss on everything, glowing seeds
// Moss that grows by itself: on whatever faces up, near the ground, and in patches. up/low: how much of each; reach: how high it climbs (m).
// The moss itself is a picture made once: r = height of the little tufts, g/b = which way they lean, a = soft patches.
// As a picture it stays smooth far away, and is quicker than working it out for every point.
const texMoss = CTF && (() => {
  const N = 512, rg = mulberry(4711), H = new Float32Array(N * N), A = new Float32Array(N * N), D = new Uint8Array(N * N * 4), grid = (n, sd) => { const q = mulberry(sd), g = Array.from({ length: n * n }, () => q()); return (x, y) => { x *= n / N; y *= n / N; const i = x | 0, j = y | 0, s = t => t * t * (3 - 2 * t), u = s(x - i), v = s(y - j), at = (a, b) => g[(b % n) * n + a % n]; return lerp(lerp(at(i, j), at(i + 1, j), u), lerp(at(i, j + 1), at(i + 1, j + 1), u), v); }; };
  const n1 = grid(7, 1), n2 = grid(15, 2), n3 = grid(37, 3), n4 = grid(90, 4), h1 = grid(24, 5);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { A[y * N + x] = n1(x, y) * .7 + n2(x, y) * .3; H[y * N + x] = .16 * h1(x, y); }
  for (let k = 0; k < 9000; k++) { // tufts like little stars, one over the other
    const X = rg() * N, Y = rg() * N, r = 4 + rg() * 7, b = rg() * .5 + .3 * h1(X | 0, Y | 0), n = 5 + (rg() * 3 | 0), p = rg() * 6.3;
    for (let j = -r | 0; j <= r; j++) for (let i = -r | 0; i <= r; i++) { const d = Math.hypot(i, j) / (r * (.68 + .32 * Math.cos(Math.atan2(j, i) * n + p))); if (d >= 1) continue; const o = ((Y + j + N | 0) % N) * N + (X + i + N | 0) % N, h = b + .32 * Math.sqrt(1 - d); if (h > H[o]) H[o] = h; }
  }
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const o = y * N + x, g = (a, b) => H[((y + b + N) % N) * N + (x + a + N) % N], c = v => clamp(127.5 + v * 420, 0, 255); D[o * 4] = clamp(H[o] / 1.1, 0, 1) * 255; D[o * 4 + 1] = c((g(-1, 0) - g(1, 0)) * .5); D[o * 4 + 2] = c((g(0, -1) - g(0, 1)) * .5); D[o * 4 + 3] = clamp((A[o] - .5) * 1.5 + .5, 0, 1) * 255; }
  const t = new THREE.DataTexture(D, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy()); t.needsUpdate = true; return t;
})();
function mossy(mat, { up = 1, low = 0, reach = 6, patchy = .9, start = .55, ground = false } = {}) {
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { uMoss: { value: texMoss }, uM: { value: new THREE.Vector4(up, low, reach, patchy) } });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMW; varying vec3 vMN; varying float vMH;')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
vec4 mw = vec4(position, 1.); vec3 mn = normal; float my = 0.;
#ifdef USE_INSTANCING
mw = instanceMatrix*mw; mn = mat3(instanceMatrix)*mn; my = instanceMatrix[3].y;
#endif
mw = modelMatrix*mw; vMW = mw.xyz; vMN = mat3(modelMatrix)*mn; vMH = mw.y - my - modelMatrix[3].y;`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vMW; varying vec3 vMN; varying float vMH; uniform sampler2D uMoss; uniform vec4 uM; float mossA = 0.;
const vec3 MD = vec3(.06, .215, .085), MM = vec3(.125, .33, .085), ML = vec3(.25, .455, .1); // three greens, like poster paint
float step2(float e, float v){ float w = max(fwidth(v)*.8, .002); return smoothstep(e - w, e + w, v); }`)
      .replace('#include <color_fragment>', `#include <color_fragment>
{ vec3 N = normalize(vMN);
${ground ? `float a = texture2D(uMoss, vMW.xz*.043 + .37).a*.55 + texture2D(uMoss, vMW.xz*.0113 + .2).a*.45, tuft = texture2D(uMoss, vMW.xz*.085).r; mossA = 1.;
  vec3 mc = mix(MD, MM, step2(.43, a + (tuft - .45)*.03)); mc = mix(mc, ML, step2(.6, a + (tuft - .45)*.035));
  diffuseColor.rgb = mc;` : `
  float u = smoothstep(.4, .72, abs(N.y)), z = smoothstep(.35, .65, abs(N.z)/(abs(N.x) + abs(N.z) + .001)); vec3 W = vec3((1. - u)*(1. - z), u, (1. - u)*z);
  float leafy = texture2D(uMoss, vMW.zy*.085 + .3).r*W.x + texture2D(uMoss, vMW.xz*.085).r*W.y + texture2D(uMoss, vMW.xy*.085 + .6).r*W.z;
  float a = texture2D(uMoss, vMW.zy*.043 + .3).a*W.x + texture2D(uMoss, vMW.xz*.043).a*W.y + texture2D(uMoss, vMW.xy*.043 + .6).a*W.z;
  float g = N.y*uM.x + uM.y*exp(-max(0., vMH)/uM.z) + (a - .5)*uM.w*1.7 + (leafy - .45)*.16 - ${(start + .12).toFixed(2)};
  mossA = step2(0., g); vec3 mc = mix(MD, MM, step2(.16, g)); mc = mix(mc, ML, step2(.5, g + (a - .5)*.6));
  diffuseColor.rgb = mix(diffuseColor.rgb*(1. - .42*step2(-.11, g)), mc, mossA);`} }`)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb*mossA*.06;');
  };
  mat.customProgramCacheKey = () => 'mossy' + ground + start + (mat.map ? 1 : 0);
  return mat;
}
// A seed with three wings, like a big glowing maple key. part 0: with veins (own shader), part 3: for the plant shader
function seedGeo(part = 0, size = 1) {
  const B = new SurfaceBuilder(); B.part = part;
  for (let k = 0; k < 3; k++) {
    const A = k * Math.PI * 2 / 3, ca = Math.cos(A), sa = Math.sin(A);
    B.sheet(8, 2, (u, v) => {
      const w = .25 * Math.pow(Math.sin(Math.PI * Math.min(1, u * .84 + .13)), .75), t = v * 2 - 1, r = .07 + u * .95, s = .3 * u * u - .05 + t * w, y = .5 * u * (1 - .5 * u) + t * w * .4;
      return [(r * ca - s * sa) * size, y * size, (r * sa + s * ca) * size];
    }, () => ['#777777', '#ffffff', .8], false);
  }
  B.part = part ? 3 : 1;
  B.sheet(7, 5, (u, v) => { const a = u * Math.PI * 2, t = v * Math.PI, q = Math.sin(t) * .12; return [Math.cos(a) * q * size, (Math.cos(t) * .17 - .03) * size, Math.sin(a) * q * size]; }, () => ['#ffffff', '#ffffff', 1.3]);
  return B.build();
}
const SEED_COLS = ['#2f8cff', '#2dff9a', '#a64dff'];
const SEED_FRAG = `varying vec3 vS; varying vec3 vC; varying float vF; uniform vec3 fogC; void main(){ float t = vS.y*2. - 1., rib = pow(.5 + .5*sin((vS.x - abs(t)*.3)*46.), 5.), mid = exp(-t*t*70.), e = smoothstep(.62, 1., abs(t)) + smoothstep(.9, 1., vS.x);
  float k = vS.z > .5 ? 2.1 : .42 + .3*vS.x + rib*.55 + mid*1.1 + min(e, 1.)*.75; vec3 c = vC*k + vec3(1.)*(vS.z > .5 ? .55 : mid*.22);
  gl_FragColor = vec4(mix(c*1.25, fogC, vF), (vS.z > .5 ? 1. : min(1., .62 + .4*(rib + mid + e))));
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;
const seedMat = col => new THREE.ShaderMaterial({ transparent: true, side: THREE.DoubleSide, uniforms: { c: { value: new THREE.Color(col) }, fogC: { value: FOG }, dens: SEED_DENS },
  vertexShader: 'attribute vec3 aSurf; varying vec3 vS; varying vec3 vC; varying float vF; uniform vec3 c; uniform float dens; void main(){ vS = aSurf; vC = c; vec4 p = modelViewMatrix*vec4(position, 1.); vF = 1. - exp(-dens*dens*p.z*p.z*.5); gl_Position = projectionMatrix*p; }', fragmentShader: SEED_FRAG });
// The seeds that come down from the crowns. They live in a box that moves along with the camera; everything is worked out on the graphics card.
const SEEDS = (() => {
  if (!CTF) return null;
  const N = 420, rg = mulberry(6006), H = new Float32Array(N * 4), C = new Float32Array(N * 3), c = new THREE.Color();
  for (let k = 0; k < N; k++) { H.set([rg(), rg(), rg(), rg()], k * 4); c.set(SEED_COLS[k % 3]); C.set([c.r, c.g, c.b], k * 3); }
  const aH = new THREE.InstancedBufferAttribute(H, 4), aC = new THREE.InstancedBufferAttribute(C, 3), uni = { uT: GT, cam: { value: new THREE.Vector3() }, fogC: { value: FOG }, dens: SEED_DENS };
  const AT = `attribute vec4 aH; attribute vec3 aC; uniform float uT; uniform vec3 cam; uniform float dens; varying vec3 vC; varying float vF;
    vec3 seedAt(out float sz){ vec3 L = vec3(150., 52., 150.); float v = .9 + aH.w*.9; vec3 b = aH.xyz*L; b.y -= uT*v; b.xz += vec2(sin(uT*.5*v + aH.w*40.), cos(uT*.43*v + aH.x*40.))*1.7;
      vec3 lo = cam - vec3(75., 5., 75.); vec3 p = lo + mod(b - lo, L); vec2 q = abs(p.xz - cam.xz)/75.; sz = (.62 + .75*fract(aH.w*7.3))*smoothstep(1., .82, max(q.x, q.y))*smoothstep(1., .9, (p.y - lo.y)/52.); return p; }\n`;
  const g = new THREE.InstancedBufferGeometry(), s = seedGeo(0, 1); g.index = s.index; for (const k of ['position', 'aSurf']) g.setAttribute(k, s.attributes[k]); g.setAttribute('aH', aH); g.setAttribute('aC', aC);
  const wings = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, side: THREE.DoubleSide, uniforms: uni, vertexShader: AT + `attribute vec3 aSurf; varying vec3 vS;
    void main(){ float z; vec3 at = seedAt(z), p = position*z; float a = uT*(1.7 + 1.5*aH.x)*(aH.y > .5 ? 1. : -1.) + aH.z*30., t = .22*sin(uT*.9 + aH.x*50.); float c = cos(a), s = sin(a); p.xz = mat2(c, s, -s, c)*p.xz; p.y += p.x*t; vS = aSurf; vC = aC; vec4 q = viewMatrix*vec4(at + p, 1.); vF = 1. - exp(-dens*dens*q.z*q.z*.55); gl_Position = projectionMatrix*q; }`, fragmentShader: SEED_FRAG }));
  const h = new THREE.InstancedBufferGeometry(), pl = new THREE.PlaneGeometry(2, 2); h.index = pl.index; h.setAttribute('position', pl.attributes.position); h.setAttribute('aH', aH); h.setAttribute('aC', aC);
  const halo = new THREE.Mesh(h, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: uni, vertexShader: AT + 'varying vec2 vQ; void main(){ float z; vec3 at = seedAt(z); at.y += .2*z; vQ = position.xy; vec4 q = viewMatrix*vec4(at, 1.); vF = exp(-dens*dens*q.z*q.z*.7); vC = aC; q.xy += position.xy*2.1*z; gl_Position = projectionMatrix*q; }',
    fragmentShader: 'varying vec2 vQ; varying vec3 vC; varying float vF; void main(){ float r = 1. - min(1., length(vQ)); gl_FragColor = vec4(vC*r*r*r*.42*vF, 1.); }' }));
  for (const m of [wings, halo]) { m.frustumCulled = false; scene.add(m); } wings.renderOrder = 4; halo.renderOrder = 5;
  return { cam: uni.cam.value, show(n) { g.instanceCount = h.instanceCount = Math.min(N, n); }, N };
})();
const texRedBark = CTF && canvasTex(512, 1024, (g, w, h) => { // painted bark: broad flat bands and a few ink lines
  const rg = mulberry(77), r = (a, b) => a + (b - a) * rg(); g.fillStyle = '#b9583c'; g.fillRect(0, 0, w, h);
  const strip = (x, y, l, wd, col) => { const q = Array.from({ length: 9 }, () => (rg() - .5) * 14); g.fillStyle = col; for (const o of [-w, 0, w]) for (const oy of [0, -h]) { g.beginPath(); for (let s = 0; s < 2; s++) for (let k = 0; k <= 32; k++) { const t = (s ? 32 - k : k) / 32, a = t * 8, i = Math.min(7, a | 0), X = x + o + lerp(q[i], q[i + 1], smooth(a - i)), e = wd * .5 * Math.pow(Math.sin(Math.PI * t), .6) * (s ? 1 : -1); g.lineTo(X + e, y + oy + l * t); } g.fill(); } };
  for (let i = 0; i < 13; i++) strip(i * w / 13 + r(-9, 9), r(0, h), r(500, 900), r(14, 30), '#a3462f'); for (let i = 0; i < 12; i++) strip((i + .5) * w / 12 + r(-9, 9), r(0, h), r(300, 700), r(8, 20), '#d0734f');
  for (let i = 0; i < 6; i++) strip((i + .3) * w / 6, r(0, h), r(200, 500), r(5, 9), '#e6936a'); for (let i = 0; i < 17; i++) strip(i * w / 17 + r(-9, 9), r(0, h), r(260, 760), r(4, 8), '#6e2a22');
}, { repeat: true });
const texSeqLeaf = CTF && canvasTex(1024, 1024, (g, w, h) => { // a cloud of leaves in four flat greens, light from above
  const rg = mulberry(78), r = (a, b) => a + (b - a) * rg(), tuft = (x, y, q, col) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, q * .8, 0, 7); g.fill(); for (let k = 0, n = 13; k < n; k++) { const a = k / n * 6.283 + r(-.15, .15), d = q * r(.72, .9); g.beginPath(); g.ellipse(x + Math.cos(a) * d, y + Math.sin(a) * d, q * .34, q * .17, a + r(-.4, .4), 0, 7); g.fill(); } };
  const B = []; for (let k = 0; k < 30; k++) { const a = k * 2.4, d = Math.sqrt(k / 30) * 345; B.push([w / 2 + Math.cos(a) * d * 1.05, h / 2 + Math.sin(a) * d * .82, r(66, 104)]); }
  for (const [x, y, q] of B) tuft(x, y + 14, q, '#2c6a48'); for (const [x, y, q] of B) tuft(x - 6, y - 12, q * .8, '#4b9148'); for (const [x, y, q] of B) if (rg() < .85) tuft(x - 14, y - 34, q * .52, '#86bd4b'); for (const [x, y, q] of B) if (y < h * .56 && rg() < .7) tuft(x - 18, y - 50, q * .26, '#c8e56c');
});
const texDrape = CTF && canvasTex(512, 512, (g, w, h) => { // moss that hangs from the branches: long pointed drops
  const rg = mulberry(79), r = (a, b) => a + (b - a) * rg(), drop = (x, l, q, col) => { g.fillStyle = col; g.beginPath(); g.moveTo(x - q, 0); g.quadraticCurveTo(x - q * .8, l * .55, x + r(-6, 6), l); g.quadraticCurveTo(x + q * .8, l * .55, x + q, 0); g.fill(); };
  for (let k = 0; k < 17; k++) drop((k + .5) * w / 17, h * r(.35, .97), r(17, 26), '#4f8a45'); for (let k = 0; k < 14; k++) drop((k + .5) * w / 14 + r(-8, 8), h * r(.2, .66), r(9, 15), '#86bd4b'); for (let k = 0; k < 8; k++) drop((k + .5) * w / 8, h * r(.1, .3), r(6, 10), '#c8e56c');
});
// one tree, in metres; the trunk is up to 28 m thick at the foot
function seqTree(seed, hi) {
  const rg = mulberry(seed), r = (a, b) => a + (b - a) * rg(), TAU = Math.PI * 2, B = new SurfaceBuilder(), uv = [], leaf = new GeoBuilder(), hang = new GeoBuilder();
  const tex = (n0, fu, fv) => { for (let i = n0; i < B.s.length / 3; i++) uv.push(B.s[i * 3] * fu, fv(i)); };
  const card = (c, s, tilt) => {
    const out = V3(c.x, 0, c.z).normalize(), n = out.clone().multiplyScalar(.5).add(V3(r(-.5, .5), r(.2, 1), r(-.5, .5))).normalize(), f = V3(r(-1, 1), r(-1, 1) * tilt, r(-1, 1)).normalize();
    const u = new THREE.Vector3().crossVectors(f, V3(0, 1, 0)); if (u.lengthSq() < .01) u.set(1, 0, 0); u.normalize().multiplyScalar(s / 2); const v = new THREE.Vector3().crossVectors(u, f).normalize().multiplyScalar(s / 2), sh = r(.55, 1);
    leaf.quad(c.clone().sub(u).sub(v), c.clone().add(u).sub(v), c.clone().add(u).add(v), c.clone().sub(u).add(v), [n, n, n, n], undefined, [sh, sh, sh, sh]);
  };
  const nb = 6 + (seed % 3), ph = r(0, 6), yOf = v => 201 * Math.pow(v, 2.1) - 1;
  B.sheet(hi ? 96 : 40, hi ? 34 : 12, (u, v) => {
    const a = -u * TAU, y = yOf(v), h = Math.max(0, y), foot = Math.exp(-h / 16), n = vnoise(Math.cos(a) * 1.9 + seed, Math.sin(a) * 1.9 + h * .012) - .5;
    const q = trunkR(h) * (1 + foot * .1 * Math.cos(a * nb + ph) + .1 * n + (hi ? .022 * Math.cos(a * 23 + ph + h * .012) + .014 * Math.cos(a * 15 - h * .02) : 0)); return [Math.cos(a) * q, y, Math.sin(a) * q];
  }, (u, v) => { const k = .6 + .4 * clamp(yOf(v) / 14, 0, 1); return [new THREE.Color(k, k, k), '#000000', 0]; });
  tex(0, 16, i => B.p[i * 3 + 1] / 13);
  // heavy limbs, each as big as an ordinary tree, with curtains of moss
  for (let k = 0; k < 11; k++) {
    const y0 = k < 4 ? r(21, 38) : r(38, 95), a = k * 2.4 + r(0, 1), L = r(17, 36), q0 = r(1.1, 2.1), R0 = trunkR(y0) * .85, up = r(-.05, .45), bend = r(-.6, .6), ca = Math.cos(a), sa = Math.sin(a), n0 = B.s.length / 3;
    const at = t => { const d = R0 + t * L, w = bend * t * t * L * .5; return V3(ca * d - sa * w, y0 + up * t * L + 3 * Math.sin(t * 3) - t * t * 4, sa * d + ca * w); };
    B.sheet(hi ? 8 : 4, hi ? 8 : 4, (u, v) => { const p = at(v), q = q0 * (1.4 - v * 1.2), b = u * TAU; return [p.x - sa * Math.cos(b) * q, p.y + Math.sin(b) * q, p.z + ca * Math.cos(b) * q]; }, () => ['#b0b0b0', '#000000', 0]);
    tex(n0, 2, i => B.s[i * 3 + 1] * L / 12);
    for (let j = 0, m = hi ? 9 : 5; j < m; j++) { const t = (j + r(.2, .8)) / m * .92 + .05, p = at(t), w = r(2.2, 4.6), h = r(3, 12) * (1 - t * .3), t2 = at(Math.min(1, t + w / L)), nn = V3(-sa, .5, ca).normalize(); hang.quad(V3(p.x, p.y - h, p.z), V3(t2.x, t2.y - h, t2.z), V3(t2.x, t2.y + .1, t2.z), V3(p.x, p.y + .1, p.z), [nn, nn, nn, nn], undefined, [.5, .5, 1, 1]); }
    for (let j = 0, m = hi ? 13 : 7; j < m; j++) { const t = r(.35, 1.08), p = at(t); card(p.add(V3(r(-5, 5), r(-1, 4), r(-5, 5))), r(6, 11) * (hi ? 1 : 1.3), .6); }
  }
  for (let k = 0, n = hi ? 100 : 44; k < n; k++) { const t = Math.pow(rg(), .85), y = 84 + t * 115, a = r(0, TAU), q = (13 + 24 * Math.pow(Math.sin(Math.PI * clamp(t * .8 + .17, 0, 1)), .8)) * Math.sqrt(r(.2, 1)); card(V3(Math.cos(a) * q, y, Math.sin(a) * q), r(15, 23) * (hi ? 1 : 1.35), .9); }
  const wood = B.build(); wood.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); wood.deleteAttribute('aGlow'); wood.deleteAttribute('aSurf');
  return { wood, leaf: leaf.build(), hang: hang.build() };
}
const redMat = () => mossy(new THREE.MeshLambertMaterial({ map: texRedBark, vertexColors: true, emissive: '#1a0806' }), { up: 1.15, low: 1.05, reach: 22, patchy: 1.15, start: .5 });
const leafyMat = (tex, em) => { const m = foliageMat(tex, em); m.alphaTest = .42; return m; };
function sequoiaTypes() {
  const T = {}, bark = redMat(), leaf = leafyMat(texSeqLeaf, '#0c1c07'), hang = leafyMat(texDrape, '#1a2a08');
  for (const seed of [31, 42, 53]) { const a = seqTree(seed, true), b = seqTree(seed, false); T['seq' + seed] = { rad: trunkR(3), near: [[a.wood, bark, 2, true], [a.wood, INK, 1, false], [a.leaf, leaf, 1, false], [a.hang, hang, 1, false]], far: [[b.wood, bark, 2, false], [b.wood, INK, 1, false], [b.leaf, leaf, 1, false], [b.hang, hang, 1, false]] }; }
  const cones = mergeGeos([0, 1, 2, 3, 4].map(k => { const g = new THREE.ConeGeometry(.25 - k * .042, .34 - k * .025, 18, 2, false), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)), f = p.getY(i) < -.1 ? 1 + .13 * Math.cos(a * 7 + k) : 1; p.setXYZ(i, p.getX(i) * f, p.getY(i) + (f - 1) * .1, p.getZ(i) * f); } g.computeVertexNormals(); g.translate(0, .26 + k * .16, 0); return g; }));
  const coneM = new THREE.MeshLambertMaterial({ color: '#4c9a58', emissive: '#08180c' }), stem = new THREE.CylinderGeometry(.012, .02, .3, 8).translate(0, .12, 0), stemM = new THREE.MeshLambertMaterial({ color: '#8a4a34' }), Y = [[stem, stemM, 2, true], [cones, coneM, 1, true], [cones, INK, 1, false]];
  T.young = { rad: .02, young: true, near: Y, far: Y };
  return T;
}
