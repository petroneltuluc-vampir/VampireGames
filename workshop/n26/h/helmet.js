// The inside of the helmet, for the camera "Helmet". helmet.webp holds six grey pictures of one half: the light of the sun
// (near and far side), the light of the sky, the light lines, where the leather is, and what it covers. So the light in the
// helmet can change with every bend. Whatever is hidden behind leather and metal is not drawn at all, which saves heat.
const AX = 2.22, AY = 1.14, // the picture: 1 = half the height of the screen
  X0 = .30, X1 = .76, Y0 = 0, Y1 = .20, EDGE = 1.93; // between X0 and X1 (and Y0 and Y1) it can be stretched, so that it fits every screen

const PLACE = `attribute vec3 u; uniform vec4 fit, sway; varying vec3 vU;
  float bend(float v, float a, float b, float k){ float q = abs(v); return sign(v)*(min(q, a) + clamp(q - a, 0., b - a)*k + max(0., q - b)); }
  vec2 place(vec2 v){ vec2 p = vec2(bend(v.x, ${X0.toFixed(2)}, ${X1.toFixed(2)}, fit.z), bend(v.y, ${Y0.toFixed(2)}, ${Y1.toFixed(2)}, fit.w))*sway.w; float s = sin(sway.z), c = cos(sway.z); return (vec2(p.x*c - p.y*s, p.x*s + p.y*c) + sway.xy)*fit.xy; }
`;

export async function makeHelmet({ THREE, scene }) {
  const img = new Image(); img.src = new URL('./helmet.webp', import.meta.url).href; await img.decode();
  const W = img.naturalWidth / 2, H = img.naturalHeight / 3, cv = document.createElement('canvas'); cv.width = W * 2; cv.height = H * 3;
  const cx = cv.getContext('2d', { willReadFrequently: true }); cx.drawImage(img, 0, 0);
  const px = cx.getImageData(0, 0, W * 2, H * 3).data, A = new Uint8Array(W * H * 4), B = new Uint8Array(W * H * 2), at = (c, r, x, y) => px[((r * H + y) * W * 2 + c * W + x) * 4];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = (H - 1 - y) * W + x; A[i * 4] = at(0, 0, x, y); A[i * 4 + 1] = at(1, 0, x, y); A[i * 4 + 2] = at(0, 1, x, y); A[i * 4 + 3] = at(1, 2, x, y); B[i * 2] = at(1, 1, x, y); B[i * 2 + 1] = at(0, 2, x, y); }
  cv.width = cv.height = 1;
  const tex = (d, f) => { const t = new THREE.DataTexture(d, W, H, f); t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.unpackAlignment = 1; t.needsUpdate = true; return t; };

  // a net of small fields: those that are covered completely, and those that are partly glass. Clear glass is left out
  const line = (m, cuts, n) => { const L = [0]; for (let i = 1; i < cuts.length; i++) { const k = Math.max(1, Math.round((cuts[i] - cuts[i - 1]) * n)); for (let j = 1; j <= k; j++) L.push(cuts[i - 1] + (cuts[i] - cuts[i - 1]) * j / k); } return [...L.slice(1).reverse().map(v => -v), ...L]; };
  const xs = line(AX, [0, X0, X1, AX], 24), ys = line(AY, [0, Y1, AY], 24), P = [], U = [], solid = [], soft = [], nx = xs.length;
  for (const y of ys) for (const x of xs) { P.push(x, y, 0); U.push(Math.abs(x) / AX, (y + AY) / (2 * AY), Math.sign(x)); }
  for (let j = 0; j + 1 < ys.length; j++) for (let i = 0; i + 1 < nx; i++) {
    const xa = Math.min(Math.abs(xs[i]), Math.abs(xs[i + 1])) / AX * W, xb = Math.max(Math.abs(xs[i]), Math.abs(xs[i + 1])) / AX * W, ya = (ys[j] + AY) / (2 * AY) * H, yb = (ys[j + 1] + AY) / (2 * AY) * H; let lo = 255, hi = 0, any = 0;
    for (let y = Math.max(0, Math.floor(ya) - 3); y < Math.min(H, yb + 3); y++) for (let x = Math.max(0, Math.floor(xa) - 3); x < Math.min(W, xb + 3); x++) { const q = (y * W + x) * 4, a = A[q + 3]; if (a < lo) lo = a; if (a > hi) hi = a; const l = Math.max(A[q], A[q + 1], A[q + 2]); if (l > any) any = l; }
    const p = j * nx + i, F = [p, p + 1, p + nx + 1, p, p + nx + 1, p + nx]; if (lo >= 250) solid.push(...F); else if (hi > 3 || any > 9 || B[(Math.floor(ya) * W + Math.floor(xa)) * 2] > 9) soft.push(...F);
  }
  const u = { ta: { value: tex(A, THREE.RGBAFormat) }, tb: { value: tex(B, THREE.RGFormat) }, fit: { value: new THREE.Vector4(1, 1, 1, 1) }, sway: { value: new THREE.Vector4(0, 0, 0, 1) }, amb: { value: new THREE.Color() }, sunC: { value: new THREE.Color() }, sunW: { value: new THREE.Vector2() }, lamp: { value: new THREE.Color() }, hide: { value: new THREE.Color() }, metal: { value: new THREE.Color('#c9ccd6') }, back: { value: .3 } };
  const mat = soft => new THREE.ShaderMaterial({
    uniforms: u, depthTest: !soft, depthWrite: !soft, depthFunc: THREE.AlwaysDepth, transparent: soft, premultipliedAlpha: true, fog: false, defines: soft ? { SOFT: 1 } : {},
    vertexShader: PLACE + 'void main(){ vU = u; gl_Position = vec4(place(position.xy), -1., 1.); }',
    fragmentShader: `uniform sampler2D ta, tb; uniform vec3 amb, sunC, lamp, hide, metal; uniform vec2 sunW; uniform float back; varying vec3 vU;
      vec3 enc(vec3 c){
      #ifdef TONE_MAPPING
        c = toneMapping(c);
      #endif
        return linearToOutputTexel(vec4(c, 1.)).rgb; }
      void main(){ vec4 a = texture2D(ta, vU.xy); vec2 b = texture2D(tb, vU.xy).rg; a.rgb *= a.rgb; b.x *= b.x;
        vec2 s = vU.z < 0. ? a.rg : a.gr; vec3 l = amb*a.b*.30 + sunC*dot(s, sunW)*.50; float q = max(l.r, max(l.g, l.b));
        vec3 c = l*mix(metal, hide, b.y) + l*b.y*smoothstep(.16, .7, q)*.3 + lamp*min(b.x, .7)*mix(vec3(1.45), hide*2. + .2, b.y) + max(b.x - .7, 0.)*1.8;
      #ifdef SOFT
        vec3 d = vec3(back); float o = 1. - a.a; gl_FragColor = vec4(max(enc(c + d*o) - enc(d)*o, 0.), a.a);
      #else
        gl_FragColor = vec4(enc(c), 1.);
      #endif
      }` });
  const geo = I => { const g = new THREE.BufferGeometry(); g.setAttribute('position', gp); g.setAttribute('u', gu); g.setIndex(I); return g; }, gp = new THREE.Float32BufferAttribute(P, 3), gu = new THREE.Float32BufferAttribute(U, 3);
  const M = [[solid, false, -2000], [soft, true, 5000]].map(([I, s, order]) => { const m = new THREE.Mesh(geo(I), mat(s)); m.frustumCulled = false; m.matrixAutoUpdate = false; m.renderOrder = order; m.visible = false; scene.add(m); return m; });

  // a crash breaks the glass: rays from one point, joined by short arcs. It mends itself after the start
  const broken = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.ShaderMaterial({ uniforms: { fit: u.fit, sway: u.sway, k: { value: 0 } }, transparent: true, premultipliedAlpha: true, depthWrite: false, side: THREE.DoubleSide,
    vertexShader: PLACE + 'void main(){ vU = u; gl_Position = vec4(place(position.xy), -.9999, 1.); }', fragmentShader: 'uniform float k; varying vec3 vU; void main(){ float a = vU.y*k*(1. - vU.x*vU.x); gl_FragColor = vec4(vec3(vU.z)*a, a); }' }));
  broken.frustumCulled = false; broken.matrixAutoUpdate = false; broken.renderOrder = 4990; broken.visible = false; scene.add(broken); let mend = 0;
  function crack() {
    const R = Math.random, P = [], U = [], cx = (R() < .5 ? -1 : 1) * (.75 + R() * .55), cy = -.25 + R() * .7, n = 11 + Math.floor(R() * 4), rays = [];
    const seg = (a, b, w0, w1, k, c, dx = 0) => { let x = b[1] - a[1], y = a[0] - b[0]; const l = Math.hypot(x, y) || 1; x /= l; y /= l; const v = [[a, w0, -1], [a, w0, 1], [b, w1, 1], [a, w0, -1], [b, w1, 1], [b, w1, -1]]; for (const [p, w, s] of v) { P.push(p[0] + x * w * s + dx, p[1] + y * w * s - dx, 0); U.push(s, k, c); } };
    const line = (L, w, k) => { for (let i = 1; i < L.length; i++) { const f = 1 - (i - 1) / L.length, g = 1 - i / L.length; seg(L[i - 1], L[i], w * (.35 + f), w * (.35 + g), k * .55, 0, .0035); seg(L[i - 1], L[i], w * (.35 + f), w * (.35 + g), k, 1); } };
    for (let i = 0; i < n; i++) { let a = (i + R() * .7) / n * Math.PI * 2, r = 0; const L = [[cx, cy]], end = .25 + R() * R() * 1.1; while (r < end) { const d = .05 + R() * .09; r += d; a += (R() - .5) * .34; const p = L[L.length - 1]; L.push([p[0] + Math.cos(a) * d, p[1] + Math.sin(a) * d]); } rays.push(L); line(L, .0062, .8); if (R() < .6) { const j = Math.min(L.length - 1, 2 + Math.floor(R() * 3)), Q = [L[j]]; let b = a + (R() < .5 ? -.7 : .7); for (let m = 0; m < 3; m++) { const p = Q[m], d = .04 + R() * .07; b += (R() - .5) * .3; Q.push([p[0] + Math.cos(b) * d, p[1] + Math.sin(b) * d]); } line(Q, .004, .6); } }
    for (let i = 0; i < n; i++) for (const m of [1, 2, 3, 4]) { // splinters between the rays: some catch the light
      const X = rays[i], Y = rays[(i + 1) % n], a = X[m], b = Y[m]; if (!a || !b) break; const k = R() < .55 ? .05 + R() * .2 / m : 0; if (k) for (const p of [X[m - 1], a, b, X[m - 1], b, Y[m - 1]]) { P.push(p[0], p[1], 0); U.push(0, k, 1); }
      if (R() < .95 - m * .18) line([a, [(a[0] + b[0]) / 2 + (R() - .5) * .02, (a[1] + b[1]) / 2 + (R() - .5) * .02], b], .004, .6);
    }
    broken.geometry.dispose(); const g = broken.geometry = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('u', new THREE.Float32BufferAttribute(U, 3)); mend = 1;
  }

  const sway = { x: 0, y: 0, r: 0, z: 0, vx: 0, vy: 0, vr: 0, vz: 0 }, tmp = new THREE.Color(); let asp = 0, flash = 0; const fc = new THREE.Color();
  return {
    parts: M, uniforms: u, size: [solid.length / 3, soft.length / 3],
    on: false,
    show(on) { this.on = M[0].visible = M[1].visible = on; if (!on) { broken.visible = false; mend = 0; } },
    crack,
    // how the picture is laid over the screen: corners keep their shape, the straight parts between them become longer or shorter
    fit(aspect) {
      if (aspect === asp) return; asp = aspect; const rim = .17, least = X0 + (X1 - X0) * .15 + EDGE - X1 + rim, k = Math.min(1, aspect / least), w = aspect / k, h = 1 / k;
      u.fit.value.set(k / aspect, k, (w - rim - (EDGE - X1) - X0) / (X1 - X0), (h - (1 - Y1)) / Y1);
    },
    colors(hide, lamp) { const h = u.hide.value.set(hide), g = h.r * .3 + h.g * .59 + h.b * .11; h.lerp(tmp.setRGB(g, g, g), .1); u.lamp.value.set(lamp); },
    flash(c, k) { fc.set(c); flash = Math.max(flash, k); },
    kick(k) { sway.vy -= k; },
    // sun: direction to the sun seen from the head (x right, y up, z to the front); bank and push: how the driver is pressed to the side and back
    step(dt, { sun, sunC, amb, bank, push, back, down }) {
      dt = Math.min(dt, .05); const S = sway, spring = (p, v, to) => { S[v] += ((to - S[p]) * 130 - S[v] * 13) * dt; S[p] += S[v] * dt; };
      spring('x', 'vx', bank * .045); spring('y', 'vy', 0); spring('r', 'vr', bank * .035); spring('z', 'vz', push * .02); u.sway.value.set(S.x, Math.max(-.07, Math.min(.07, S.y)), S.r, 1 - S.z);
      const f = Math.max(0, Math.min(1, (sun.z + .25) / .8)); u.sunW.value.set(f * Math.max(0, Math.min(1, .5 - sun.x * .8)), f * Math.max(0, Math.min(1, .5 + sun.x * .8))); u.sunC.value.copy(sunC); u.amb.value.copy(amb); u.back.value = back;
      if (mend > 0) { if (!down) mend = Math.max(0, mend - dt * .7); broken.material.uniforms.k.value = Math.min(1, mend * 1.6); } broken.visible = mend > 0;
      if (flash > .01) { u.amb.value.add(tmp.copy(fc).multiplyScalar(flash)); flash *= Math.exp(-dt * 16); } else flash = 0;
    }
  };
}
