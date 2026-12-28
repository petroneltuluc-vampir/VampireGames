
/* ================= everybody who moves =================
   Each kind is one mesh, drawn once for all its members. Arms, legs, capes and wings are bent in the
   vertex shader. Parts: 0 body, 1 head, 2/3 arms, 4/5 legs, 6 cape, 7/8 wings. */
class Body {
  constructor() { this.p = []; this.c = []; this.s = []; this.i = []; }
  v(x, y, z, col, part, bend, tint, glow) { this.p.push(x, y, z); this.c.push(...col); this.s.push(part, bend, tint, glow); return this.p.length / 3 - 1; }
  loft(sec, seg, col, o = {}) { // sec: [y, rx, rz, cx, cz, colour?]
    col = hex(col); const b = this.p.length / 3; sec.forEach(([y, rx, rz, cx = 0, cz = 0, k]) => { const c = k ? hex(k) : col; for (let q = 0; q < seg; q++) { const a = q / seg * TAU; this.v(cx + Math.cos(a) * rx, y, cz + Math.sin(a) * rz, c, o.part || 0, o.bend ? o.bend(y) : 0, k ? 0 : o.tint || 0, o.glow || 0); } });
    const up = sec[sec.length - 1][0] > sec[0][0]; for (let r = 0; r < sec.length - 1; r++) for (let q = 0; q < seg; q++) { const a = b + r * seg + q, d = b + r * seg + (q + 1) % seg, e = a + seg, f = d + seg; up ? this.i.push(a, e, d, d, e, f) : this.i.push(a, d, e, d, f, e); } return this;
  }
  ball(x, y, z, rx, ry, rz, col, o = {}, seg = 7) { const s = []; for (let k = 0; k <= 4; k++) { const a = -Math.PI / 2 + k / 4 * Math.PI; s.push([y + Math.sin(a) * ry, Math.max(.001, Math.cos(a) * rx), Math.max(.001, Math.cos(a) * rz), x, z]); } return this.loft(s, seg, col, o); }
  sheet(nu, nv, f, col, o) { col = hex(col); const b = this.p.length / 3; for (let v = 0; v <= nv; v++) for (let u = 0; u <= nu; u++) { const q = f(u / nu, v / nv); this.v(q[0], q[1], q[2], col, o.part, o.bendV ? v / nv : o.bendU ? u / nu : 0, o.tint || 0, 0); } for (let v = 0; v < nv; v++) for (let u = 0; u < nu; u++) { const a = b + v * (nu + 1) + u; o.flip ? this.i.push(a, a + 1, a + nu + 1, a + 1, a + nu + 2, a + nu + 1) : this.i.push(a, a + nu + 1, a + 1, a + 1, a + nu + 1, a + nu + 2); } return this; }
  build(max) {
    const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setIndex(this.i); g.computeVertexNormals(); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(this.s, 4));
    for (const n of ['iP', 'iA', 'iB', 'iT']) { const a = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, a); } g.instanceCount = 0; return g;
  }
}
function person(o) {
  const b = new Body(), S = o.skin, sk = { part: 1 }, T = o.top, w = o.w || 1, tt = o.tintTop ?? 1;
  b.loft([[.84, .13 * w, .1], [.9, .165 * w, .12], [1.02, .15 * w, .11], [1.18, .175 * w, .125], [1.33, .208 * w, .13], [1.41, .205 * w, .115], [1.47, .1, .08], [1.5, .058, .06, 0, 0, S], [1.6, .052, .055, 0, .01, S]], 10, T, { tint: tt });
  if (o.shirt) b.loft([[1.02, .004, .01, 0, .1], [1.14, .024, .022, 0, .112], [1.3, .05, .026, 0, .114], [1.42, .064, .03, 0, .09], [1.47, .045, .02, 0, .065]], 6, o.shirt);
  if (o.belt) b.loft([[.9, .172 * w, .127], [.95, .166 * w, .123]], 10, o.belt);
  for (const s of [-1, 1]) {
    const arm = { part: s < 0 ? 2 : 3, bend: y => clamp((1.19 - y) / .11, 0, 1), tint: tt }, leg = { part: s < 0 ? 4 : 5, bend: y => clamp((.55 - y) / .12, 0, 1), tint: o.tintLeg || 0 }, x = s * .218 * w, l = s * .092;
    b.loft([[1.46, .03, .04, x - s * .03], [1.42, .068, .072, x - s * .01], [1.32, .062, .066, x], [1.18, .05, .054, x], [1.1, .048, .052, x], [.96, .042, .044, x], ...(o.torn && s < 0 ? [[1.08, .036, .038, x, 0, S]] : [])].sort((a, c) => c[0] - a[0]), 7, T, arm);
    b.loft([[.97, .032, .03, x, 0], [.9, .036, .026, x, .004], [.83, .034, .022, x, .012], [.76, .016, .014, x, .02]], 6, S, arm);
    if (o.claw) for (const q of [-1, 0, 1]) b.loft([[.79, .008, .008, x + q * .018, .02], [.69, .001, .001, x + q * .022, .045]], 3, '#e8dccb', arm);
    b.loft([[.93, .06, .07, l], [.86, .088, .095, l], [.7, .078, .084, l], [.55, .058, .064, l], [.47, .056, .062, l], [.34, .054, .062, l, -.008], [.14, .042, .046, l]], 8, o.legs, leg);
    b.loft([[.2, .05, .055, l, 0], [.12, .053, .075, l, .02], [.07, .056, .125, l, .055], [0, .058, .13, l, .058], [-.001, .001, .001, l, .05]], 8, o.shoes, leg);
  }
  b.loft([[1.555, .03, .035, 0, .035], [1.58, .06, .066, 0, .028], [1.625, .078, .09, 0, .012], [1.68, .084, .1, 0, 0], [1.74, .083, .1, 0, -.004], [1.79, .062, .078, 0, -.008], [1.815, .001, .001, 0, -.008]], 11, S, sk);
  b.ball(0, 1.664, .1, .014, .024, .018, S, sk, 5); for (const s of [-1, 1]) { b.ball(s * .034, 1.69, .087, .015, .009, .011, o.eyes, { part: 1, glow: o.glow || 0 }, 6); b.ball(s * .035, 1.712, .092, .022, .006, .008, o.hair, sk, 5); b.loft([[1.645, .008, .014, s * .083, -.004], [1.68, .012, .022, s * .087, -.006], [o.ears ? 1.755 : 1.71, .002, .004, s * .094, -.02]], 5, S, sk); }
  b.ball(0, 1.62, .09, .026, .006, .008, o.lips || '#7a3a38', sk, 6); if (o.ears) for (const s of [-1, 1]) b.loft([[1.618, .006, .005, s * .017, .1], [1.598, .001, .001, s * .017, .1]], 4, '#fffaf0', sk);
  const H = o.hair, hs = o.long; if (H) { b.loft([[1.72, .091, .098, 0, -.022], [1.765, .092, .108, 0, -.012], [1.81, .068, .086, 0, -.01], [1.838, .001, .001, 0, -.012]], 11, H, { part: 1, tint: o.tintHair || 0 }); b.loft([[hs ? 1.32 : 1.58, hs ? .06 : .05, .016, 0, hs ? -.115 : -.06], [1.5, .085, .04, 0, -.085], [1.64, .092, .055, 0, -.055], [1.75, .092, .08, 0, -.03]], 9, H, { part: 1, tint: o.tintHair || 0 }); if (o.peak) b.loft([[1.722, .001, .001, 0, .099], [1.765, .045, .02, 0, .085], [1.8, .06, .03, 0, .05]], 6, H, sk); }
  if (o.pack) { b.loft([[.98, .1, .05, 0, -.17], [1.02, .14, .075, 0, -.18], [1.32, .13, .07, 0, -.175], [1.4, .07, .04, 0, -.15]], 8, o.pack); for (const s of [-1, 1]) b.loft([[1.05, .02, .012, s * .13, .118], [1.3, .022, .012, s * .12, .13], [1.44, .024, .05, s * .1, .05]], 4, o.pack); }
  if (o.cape) { const L = o.cape.len; b.sheet(12, 9, (u, v) => { const a = (u - .5) * (o.cape.arc || 3.5), r = lerp(.17, o.cape.r || .44, Math.pow(v, .8)) + Math.cos(u * 34) * .016 * v; return [Math.sin(a) * r * 1.18, lerp(1.45, L, v) + (Math.abs(((u * 6) % 1) - .5) - .25) * .13 * (v > .99 ? 1 : 0), -Math.cos(a) * r * .8 - .02]; }, o.cape.col, { part: 6, bendV: 1, tint: o.cape.tint || 0, flip: true });
    b.sheet(10, 2, (u, v) => { const a = (u - .5) * 3.9, r = .115 + v * .075; return [Math.sin(a) * r * 1.1, 1.44 + v * (.15 + .06 * Math.abs(Math.sin(a))), -Math.cos(a) * r - .01]; }, o.cape.col, { part: 6, tint: o.cape.tint || 0, flip: false }); b.ball(0, 1.43, .115, .022, .022, .012, '#ff3048', { glow: .5 }, 6); }
  return b;
}
function batBody() {
  const b = new Body(), F = '#5e4656', W = '#6e3044'; b.loft([[-.1, .001, .001, 0, -.2], [-.07, .05, .05, 0, -.17], [0, .085, .16, 0, 0], [.07, .06, .09, 0, .03], [.1, .001, .001, 0, .03]], 8, F); b.ball(0, .06, .2, .07, .065, .075, F, {}, 8); b.ball(0, .035, .275, .028, .022, .03, '#6a4a50', {}, 6);
  for (const s of [-1, 1]) { b.loft([[.09, .028, .012, s * .045, .19], [.16, .032, .01, s * .06, .185], [.24, .001, .001, s * .075, .175]], 5, F); b.ball(s * .03, .08, .262, .013, .013, .01, '#ff3a3a', { glow: 1 }, 5);
    b.sheet(12, 4, (u, v) => { const x = .06 + u * 1.12, lead = .1 + Math.sin(u * 2.6) * .16 - u * u * .16, rib = Math.abs(Math.sin(u * Math.PI * 3)), trail = -.34 + u * .2 + rib * .13; return [s * x, .03 + Math.sin(v * 3.1) * .035, lerp(lead, trail, v)]; }, W, { part: s < 0 ? 7 : 8, bendU: 1, flip: s < 0 });
    for (const e of [.34, .67, 1]) b.sheet(1, 1, (u, v) => { const k = lerp(.32, e, v), x = .06 + k * 1.12, w = .02 * (1 - v * .6); return [s * x, .055, .1 + Math.sin(k * 2.6) * .16 - k * k * .16 - (e === 1 ? 0 : v * .4) + (u - .5) * w]; }, F, { part: s < 0 ? 7 : 8, bendU: 0, flip: s < 0 }); }
  // the wing bones need the bend of the place they lie on
  for (let i = 0; i < b.p.length / 3; i++) if (b.s[i * 4] >= 7) b.s[i * 4 + 1] = clamp((Math.abs(b.p[i * 3]) - .06) / 1.12, 0, 1); return b;
}
const GL_POSE = `attribute vec4 aS, iP, iA, iB, iT; varying vec3 vT; varying float vG, vPart, vFl; uniform float uT;
void rx(inout vec3 p, inout vec3 n, float y, float z, float a){ float c = cos(a), s = sin(a); p.y -= y; p.z -= z; p.yz = vec2(p.y*c + p.z*s, p.z*c - p.y*s); n.yz = vec2(n.y*c + n.z*s, n.z*c - n.y*s); p.y += y; p.z += z; }
void rz(inout vec3 p, inout vec3 n, float x, float y, float a){ float c = cos(a), s = sin(a); p.x -= x; p.y -= y; p.xy = vec2(p.x*c - p.y*s, p.x*s + p.y*c); n.xy = vec2(n.x*c - n.y*s, n.x*s + n.y*c); p.x += x; p.y += y; }
void pose(inout vec3 p, inout vec3 n){
  float part = aS.x, k = aS.y, ph = iA.x, run = iA.y, zo = iA.z, act = iA.w, sd = iB.z; vG = aS.w; vPart = part; vFl = iB.y; vT = mix(vec3(1.), iT.rgb, aS.z);
  if (part > 6.5) { float sg = part < 7.5 ? -1. : 1., f = sin(ph)*mix(.75, .22, zo) + zo*.12; rz(p, n, sg*(.06 + .45*k), 0., sg*(sin(ph - .9)*.55*k)); rz(p, n, sg*.05, 0., sg*f); }
  else {
    float amp = min(run, 1.);
    if (part > 3.5 && part < 5.5) { float sg = part < 4.5 ? 1. : -1., a = ph + (sg > 0. ? 0. : 3.14159); float sw = sin(a), up = max(cos(a), 0.); if (k > 0.) rx(p, n, .5, 0., -k*(amp*(.35 + 1.25*up) + zo*.1)); rx(p, n, .9, 0., amp*(sw*.85 + .18)); }
    else if (part > 1.5 && part < 3.5) { float sg = part < 2.5 ? -1. : 1., a = ph + (sg < 0. ? 3.14159 : 0.), idle = sin(uT*1.6 + sd*20.)*.04; float z2 = zo*(1. + .13*sin(uT*3.1 + sd*30. + sg)); 
      float strike = act*(sg > 0. ? 1. : .55); float el = mix(.18 + amp*1.15, .22 + .25*fract(sd*7. + sg), zo); el = mix(el, .45, strike); if (k > 0.) rx(p, n, 1.14, 0., el*k);
      float sh = mix(sin(a)*.8*amp + idle, 1.42*z2, zo); sh = mix(sh, 1.2 + 1.1*sin(act*3.14159), strike); rx(p, n, 1.41, 0., sh); rz(p, n, sg*.23, 1.41, sg*(.07 + strike*.25*sin(act*6.))); }
    else if (part > .5 && part < 1.5) { rx(p, n, 1.5, 0., .1*amp - zo*.15 + act*.12); if (zo > .5) rz(p, n, 0., 1.52, (fract(sd*13.) - .5)*.9 + sin(uT*2. + sd*9.)*.08); }
    else if (part > 5.5) { float q = k*k; float air = clamp(iB.x < 0. ? 1. : 0., 0., 1.); rx(p, n, 1.44, -.1, -k*(.85*amp + .5*max(run - 1., 0.) + sin(uT*2. + sd*7.)*.03) ); p.z -= q*amp*.12; p.x += sin(uT*7.*(.4 + amp) + p.y*5.)*.05*q*(.35 + amp); p.z += sin(uT*9.*(.3 + amp) + p.x*7. + p.y*4.)*.075*q*(.25 + amp); }
    float lean = -(amp*.17 + zo*.16 + act*.2); if (part < 3.5 || part > 5.5) rx(p, n, .9, 0., lean); p.y += abs(sin(ph))*.055*amp; if (part < 3.5) p.x += sin(ph)*.015*amp;
  }
  float fall = clamp(iB.x, 0., 1.); if (fall > 0.) { rx(p, n, .1, 0., fall*1.5); p.y -= max(0., fall - .75)*.2; }
  p *= iB.w; if (part > 6.5) { rx(p, n, 0., 0., -iB.x*.6 - iT.w); rz(p, n, 0., 0., iA.w); }
  float c = cos(iP.w), s = sin(iP.w); p.xz = vec2(p.x*c + p.z*s, p.z*c - p.x*s); n.xz = vec2(n.x*c + n.z*s, n.z*c - n.x*s); p += iP.xyz;
}`;
const matBody = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide });
matBody.onBeforeCompile = sh => {
  cityShader(sh, false);
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + GL_POSE).replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normal, pP = position; pose(pP, objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed = pP; vWP = pP; vWN = objectNormal;');
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vT; varying float vG, vPart, vFl;').replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb *= vT; if (vPart > 5.5 && vPart < 6.5 && !gl_FrontFacing) diffuseColor.rgb = vec3(.42,.02,.045);')
    .replace('#include <opaque_fragment>', `{ vec3 L = lampAt(vWP.xz)*(1.05*exp(-max(vWP.y - 4., 0.)*.2)) + vec3(.3,.29,.4); outgoingLight += diffuseColor.rgb*L*(.75 + .25*normal.y); float rim = pow(1. - abs(dot(normal, normalize(vViewPosition))), 2.6); outgoingLight += (vec3(.5,.2,.2) + L*.35)*rim*.5; outgoingLight += diffuseColor.rgb*vG*3.; outgoingLight = mix(outgoingLight, vec3(1.3,.25,.25), vFl*.75); }
    #include <opaque_fragment>`);
};
const matBodyDepth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide });
matBodyDepth.onBeforeCompile = sh => { sh.uniforms.uT = U.t; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + GL_POSE).replace('#include <begin_vertex>', 'vec3 transformed = position, pN = vec3(0.,1.,0.); pose(transformed, pN);'); };
const KINDS = {};
function kind(name, body, max) { const g = body.build(max), m = new THREE.Mesh(g, matBody); m.customDepthMaterial = matBodyDepth; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); KINDS[name] = { g, max, n: 0, a: ['iP', 'iA', 'iB', 'iT'].map(k => g.attributes[k]) }; }
kind('me', person({ skin: '#e9d3c8', top: '#231a28', tintTop: 0, shirt: '#c9c0c0', belt: '#6b1420', legs: '#1b1620', shoes: '#0e0b10', eyes: '#ff5040', glow: 1, hair: '#17121a', peak: 1, ears: 1, claw: 1, lips: '#a02634', cape: { len: .22, r: .5, col: '#2a1628' } }), 1);
kind('vamp', person({ skin: '#dccfd4', top: '#8a8a92', shirt: '#2a2228', belt: '#1a1418', legs: '#2a2530', shoes: '#120e14', eyes: '#ff3030', glow: 1, hair: '#e6e0e6', tintHair: 0, long: 1, peak: 1, ears: 1, claw: 1, lips: '#6a1c2c', cape: { len: .42, arc: 3, r: .36, col: '#7c7c86', tint: 1 } }), 14);
kind('human0', person({ skin: '#c99a7c', top: '#f0f0f0', shirt: '#e8e0d0', legs: '#4a5a7c', shoes: '#d8d2c8', eyes: '#20140f', hair: '#4a2e1e', pack: '#5a4a38' }), 14);
kind('human1', person({ skin: '#8a5a40', top: '#f0f0f0', legs: '#3c3a42', shoes: '#c04a3a', eyes: '#140c08', hair: '#1c1412', long: 1, w: .92, belt: '#6a4a2a', pack: '#8a6a3a' }), 14);
kind('zomb0', person({ skin: '#8ba078', top: '#a8a296', torn: 1, shirt: '#5a4a42', legs: '#4a4640', shoes: '#2a2420', eyes: '#f4f09a', glow: .8, hair: '#3a332a', lips: '#3a1a18' }), 26);
kind('zomb1', person({ skin: '#7d9284', top: '#b0a8a0', torn: 1, w: 1.08, belt: '#2a2220', legs: '#3a4048', shoes: '#241e1c', eyes: '#f4f09a', glow: .8, lips: '#3a1a18' }), 26);
kind('bat', batBody(), 40);
const drawReset = () => { for (const k in KINDS) KINDS[k].n = 0; };
function draw(name, x, y, z, yaw, ph, run, zo, act, fall, flash, seed, scale, tint, pitch = 0) { const K = KINDS[name], i = K.n; if (i >= K.max) return; K.n++; const [P, A, B, T] = K.a, j = i * 4; P.array[j] = x; P.array[j + 1] = y; P.array[j + 2] = z; P.array[j + 3] = yaw; A.array[j] = ph; A.array[j + 1] = run; A.array[j + 2] = zo; A.array[j + 3] = act; B.array[j] = fall; B.array[j + 1] = flash; B.array[j + 2] = seed; B.array[j + 3] = scale; T.array[j] = tint[0]; T.array[j + 1] = tint[1]; T.array[j + 2] = tint[2]; T.array[j + 3] = pitch; }
const drawDone = () => { for (const k in KINDS) { const K = KINDS[k]; K.g.instanceCount = K.n; if (K.n) for (const a of K.a) a.needsUpdate = true; } };

/* ---------- soft shadows under the feet, dust, smoke, sparks ---------- */
const quadGeo = n => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); for (const k of ['iA', 'iB']) { const a = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, a); } g.instanceCount = 0; return g; };
const blobs = quadGeo(90); { const m = new THREE.Mesh(blobs, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: 'attribute vec4 iA, iB; varying vec2 v; varying float a; void main(){ v = position.xy*2.; a = iB.x; gl_Position = projectionMatrix*viewMatrix*vec4(iA.x + position.x*iA.w, iA.y + .045, iA.z - position.y*iA.w, 1.); }', fragmentShader: 'varying vec2 v; varying float a; void main(){ gl_FragColor = vec4(0.,0.,.01, a*smoothstep(1., .1, length(v))); }' })); m.frustumCulled = false; m.renderOrder = 2; scene.add(m); }
let blobN = 0; const blob = (x, y, z, s, a) => { if (blobN >= 90) return; blobs.attributes.iA.setXYZW(blobN, x, y, z, s); blobs.attributes.iB.setX(blobN++, a); };
const PMAX = 260, PT = Array.from({ length: PMAX }, () => ({ l: 0 })); let pNext = 0;
const mkP = add => { const g = quadGeo(PMAX), m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, vertexShader: 'attribute vec4 iA, iB; varying vec2 v; varying vec4 c; void main(){ v = position.xy*2.; c = iB; vec4 p = viewMatrix*vec4(iA.xyz, 1.); p.xy += position.xy*iA.w; gl_Position = projectionMatrix*p; }', fragmentShader: `varying vec2 v; varying vec4 c; void main(){ float d = length(v); float k = ${add ? 'pow(max(1. - d, 0.), 1.8)*2.' : 'smoothstep(1., .2, d)'}; gl_FragColor = vec4(c.rgb${add ? '*k*c.a, 1.' : ', c.a*k'}); }` })); m.frustumCulled = false; m.renderOrder = add ? 8 : 7; scene.add(m); return g; };
const pAdd = mkP(true), pSoft = mkP(false);
function puff(x, y, z, o) { const p = PT[pNext++ % PMAX]; Object.assign(p, { x, y, z, vx: 0, vy: 0, vz: 0, g: 0, s0: .3, s1: 1, a: .6, add: 0, c: [.1, .06, .12], home: 0, drag: 1.5 }, o); p.l = p.L = o.life || .8; }
function particles(dt) {
  let a = 0, b = 0; for (const p of PT) { if (p.l <= 0) continue; p.l -= dt; if (p.l <= 0) continue; const q = 1 - p.l / p.L, d = Math.exp(-p.drag * dt); p.vx *= d; p.vz *= d; p.vy = p.vy * d - p.g * dt; if (p.home) { const k = 1 - Math.exp(-dt * 26 * q * q); p.x = lerp(p.x, G.me.p.x, k); p.y = lerp(p.y, G.me.p.y + 1.2, k); p.z = lerp(p.z, G.me.p.z, k); } p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
    const g = p.add ? pAdd : pSoft, i = p.add ? a++ : b++; g.attributes.iA.setXYZW(i, p.x, p.y, p.z, lerp(p.s0, p.s1, Math.sqrt(q))); g.attributes.iB.setXYZW(i, p.c[0], p.c[1], p.c[2], p.a * (1 - q)); }
  pAdd.instanceCount = a; pSoft.instanceCount = b; for (const g of [pAdd, pSoft]) { g.attributes.iA.needsUpdate = g.attributes.iB.needsUpdate = true; }
}
const poof = (x, y, z, n = 16) => { for (let i = 0; i < n; i++) puff(x + rand(-.3, .3), y + rand(.1, 1.7), z + rand(-.3, .3), { vx: rand(-3, 3), vy: rand(0, 2.4), vz: rand(-3, 3), s0: .5, s1: rand(1, 2.2), a: .75, life: rand(.4, .9), c: [.07, .03, .09] }); };
const sparks = (x, y, z, col, n = 14, home = 1) => { const c = hex(col); for (let i = 0; i < n; i++) puff(x + rand(-.3, .3), y + rand(-.3, .3), z + rand(-.3, .3), { vx: rand(-4, 4), vy: rand(0, 4), vz: rand(-4, 4), s0: .34, s1: .16, a: 1, life: rand(.6, 1), add: 1, c, home, drag: 3 }); };
const rand = (a, b) => a + (b - a) * Math.random();
{ // ash and embers in the air, always around the camera
  const n = 420, p = new Float32Array(n * 3), s = new Float32Array(n); for (let i = 0; i < n; i++) { p[i * 3] = R() * 40; p[i * 3 + 1] = R() * 18; p[i * 3 + 2] = R() * 40; s[i] = R(); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('s', new THREE.BufferAttribute(s, 1));
  const m = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { t: U.t, h: { value: 700 } }, vertexShader: 'attribute float s; uniform float t, h; varying vec3 c; void main(){ vec3 q = position + vec3(t*.7 + sin(t*.6 + s*30.)*1.2, s > .7 ? t*.7 : -t*.35, sin(t*.5 + s*50.)*1.4); q = mod(q - cameraPosition + vec3(20.,9.,20.), vec3(40.,18.,40.)) - vec3(20.,9.,20.); float d = length(q); c = (s > .7 ? vec3(1.,.35,.08)*1.3 : vec3(.4,.34,.4)*.5)*smoothstep(20., 9., d)*smoothstep(1., 3., d); vec4 p = viewMatrix*vec4(q + cameraPosition, 1.); gl_PointSize = min(h*.05/max(-p.z, .1), 6.); gl_Position = projectionMatrix*p; }', fragmentShader: 'varying vec3 c; void main(){ float d = length(gl_PointCoord - .5)*2.; gl_FragColor = vec4(c*max(1. - d, 0.), 1.); }' })); m.frustumCulled = false; m.renderOrder = 9; scene.add(m); var ashU = m.material.uniforms.h;
}
/* ---------- the sky ---------- */
{ const m = new THREE.Mesh(new THREE.SphereGeometry(100, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, uniforms: { t: U.t, M: { value: MOON_DIR }, F: { value: FOG } }, vertexShader: 'varying vec3 d; void main(){ d = position; gl_Position = projectionMatrix*vec4(mat3(viewMatrix)*position, 1.); }', fragmentShader: `varying vec3 d; uniform float t; uniform vec3 M, F;
  float h(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x+p.y)*p.x*37.); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); } float fb(vec2 p){ return n(p)*.5 + n(p*2.1+7.)*.27 + n(p*4.3+3.)*.15 + n(p*9.)*.08; }
  void main(){ vec3 v = normalize(d); float y = max(v.y, 0.); vec3 c = mix(F, vec3(.022,.018,.06), smoothstep(0., .55, y)); c = mix(c, vec3(.30,.09,.12), exp(-y*7.)*.45);
    vec2 g = v.xz/(v.y + .35)*70., id = floor(g); float s = h(id); c += vec3(.9,.92,1.)*smoothstep(.2, 0., length(fract(g) - .5 - (vec2(h(id + 3.), h(id + 9.)) - .5)*.5))*step(.968, s)*(.5 + .5*sin(t*2. + s*400.))*smoothstep(.05, .35, y);
    float m = dot(v, M); vec3 a = normalize(cross(M, vec3(0.,1.,0.))), b = cross(a, M); vec2 q = vec2(dot(v, a), dot(v, b))/.135; float r = length(q), disc = smoothstep(1.01, .98, r)*step(0., m); float cr = fb(q*2.2 + 5.)*.55 + smoothstep(.45, .6, n(q*1.6 + 2.))*.22; vec3 mc = mix(vec3(1.25,.62,.42), vec3(.62,.2,.17), cr)*(1.05 - .35*r*r);
    c = mix(c, mc, disc); c += vec3(.75,.24,.16)*(pow(max(m, 0.), 60.)*.45 + pow(max(m, 0.), 9.)*.16);
    vec2 w = v.xz/(v.y + .16)*1.5 + t*.006; float k = smoothstep(.42, .78, fb(w))*smoothstep(.0, .2, v.y); c = mix(c, mix(vec3(.06,.035,.075), vec3(.6,.2,.17), pow(max(m, 0.), 14.)), k*.8);
    gl_FragColor = vec4(c, 1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }` })); m.frustumCulled = false; skyScene.add(m); }
