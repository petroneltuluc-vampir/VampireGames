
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
  if (part > 8.5) { // machines
    float amp = min(run, 1.), fold = clamp(iB.x, 0., 1.);
    if (part > 9.5 && part < 13.5) { float hz = part < 11.5 ? .33 : -.33, a = ph + (part < 10.5 || part > 12.5 ? 0. : 3.14159), up = max(cos(a), 0.); if (k > .5) rx(p, n, .36, hz - .115, -(amp*(.12 + .95*up) + fold*2.35 + zo*.22)); rx(p, n, .63, hz, amp*(sin(a)*.62 + .05) + fold*1.25 + zo*.13); }
    if (part > 14.5 && part < 15.5) rx(p, n, .78, .36, .05*sin(uT*1.9 + sd*20.)*(1. - amp) - zo*.22 + act*.45 - fold*.7 + sin(ph*2.)*.04*amp);
    if (part > 9.5 && part < 15.5) { p.y += (abs(sin(ph))*.035 - .012)*amp - fold*.4 - zo*.03; if (part > 13.5) p.z += act*.16; if (act > 0.) rx(p, n, .3, -.3, act*.22); }
    if (part > 19.5 && part < 23.5) { float i = part - 20., cx = mod(i + .1, 2.) < 1. ? -.36 : .36, cz = i < 1.5 ? -.36 : .36, a = uT*41.*(i < .5 || i > 2.5 ? 1. : -1.) + sd*9. + i, c = cos(a), s = sin(a); vec2 q = p.xz - vec2(cx, cz); p.xz = vec2(q.x*c + q.y*s, q.y*c - q.x*s) + vec2(cx, cz); }
  } else if (part > 6.5) { float sg = part < 7.5 ? -1. : 1., f = sin(ph)*mix(.75, .22, zo) + zo*.12; rz(p, n, sg*(.06 + .45*k), 0., sg*(sin(ph - .9)*.55*k)); rz(p, n, sg*.05, 0., sg*f); }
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
  float fall = clamp(iB.x, 0., 1.); if (fall > 0. && part < 8.5) { rx(p, n, .1, 0., fall*1.5); p.y -= max(0., fall - .75)*.2; }
  p *= iB.w; if (part > 15.5 || part > 6.5 && part < 8.5) { rx(p, n, 0., 0., -iB.x*.6 - iT.w); rz(p, n, 0., 0., iA.w); }
  float c = cos(iP.w), s = sin(iP.w); p.xz = vec2(p.x*c + p.z*s, p.z*c - p.x*s); n.xz = vec2(n.x*c + n.z*s, n.z*c - n.x*s); p += iP.xyz;
}`;
const matBody = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide });
matBody.onBeforeCompile = sh => {
  cityShader(sh, false);
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + GL_POSE).replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normal, pP = position; pose(pP, objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed = pP; vWP = pP; vWN = objectNormal;');
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vT; varying float vG, vPart, vFl;').replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb *= vT; if (vPart > 24.5 && (dot(vViewPosition, vViewPosition) > 90. || mod(floor(gl_FragCoord.x) + floor(gl_FragCoord.y)*2., 5.) > .5)) discard; if (vPart > 5.5 && vPart < 6.5 && !gl_FrontFacing) diffuseColor.rgb = vec3(.42,.02,.045);')
    .replace('#include <opaque_fragment>', `{ vec3 L = lampAt(vWP.xz)*(1.05*exp(-max(vWP.y - 4., 0.)*.2)) + vec3(.3,.29,.4); outgoingLight += diffuseColor.rgb*L*(.75 + .25*normal.y); float rim = pow(1. - abs(dot(normal, normalize(vViewPosition))), 2.6); outgoingLight += (vec3(.5,.2,.2) + L*.35)*rim*.5; if (vPart > 8.5 && vG < .1 && uWet > .5) { vec3 V = normalize(vWP - cameraPosition), N = normalize(vWN)*(gl_FrontFacing ? 1. : -1.); float fr = .1 + .7*pow(1. - max(dot(-V, N), 0.), 4.); outgoingLight = mix(outgoingLight, around(vWP, reflect(V, N))*1.6, fr); } if (vPart > 8.5 && vG > .5) outgoingLight = vT*1.25; else outgoingLight += diffuseColor.rgb*vG*3.; outgoingLight = mix(outgoingLight, vec3(1.3,.25,.25), vFl*.75); }
    #include <opaque_fragment>`);
};
const matBodyDepth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide });
matBodyDepth.onBeforeCompile = sh => { sh.uniforms.uT = U.t; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + GL_POSE).replace('#include <begin_vertex>', 'vec3 transformed = position, pN = vec3(0.,1.,0.); pose(transformed, pN);'); };
const KINDS = {};
function kind(name, body, max) { const g = body.build(max), m = new THREE.Mesh(g, matBody); m.customDepthMaterial = matBodyDepth; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); KINDS[name] = { g, m, max, n: 0, a: ['iP', 'iA', 'iB', 'iT'].map(k => g.attributes[k]) }; }
kind('bat', batBody(), 40);
const drawReset = () => { for (const k in KINDS) KINDS[k].n = 0; };
function draw(name, x, y, z, yaw, ph, run, zo, act, fall, flash, seed, scale, tint, pitch = 0) { const K = KINDS[name], i = K.n; if (i >= K.max) return; K.n++; const [P, A, B, T] = K.a, j = i * 4; P.array[j] = x; P.array[j + 1] = y; P.array[j + 2] = z; P.array[j + 3] = yaw; A.array[j] = ph; A.array[j + 1] = run; A.array[j + 2] = zo; A.array[j + 3] = act; B.array[j] = fall; B.array[j + 1] = flash; B.array[j + 2] = seed; B.array[j + 3] = scale; T.array[j] = tint[0]; T.array[j + 1] = tint[1]; T.array[j + 2] = tint[2]; T.array[j + 3] = pitch; }
const drawDone = () => { for (const k in KINDS) { const K = KINDS[k]; K.g.instanceCount = K.n; K.m.visible = K.n > 0; if (K.n) for (const a of K.a) a.needsUpdate = true; } };


/* ---------- people: real body scans with recorded movement ----------
   vampire-people.bin holds the meshes, the movements and the pictures (Microsoft Rocketbox, MIT License,
   changed for this game). Every movement is worked out once for every body and kept in a texture; the
   graphics chip then bends all copies of a person in one go. */
const PEOPLE = {}, CLIP = { m: {}, f: {} }, PMAX2 = 26, CAPES = { me: { col: '#33203a', len: .2, r: .5, arc: 3.6 }, vampM: { col: '#ffffff', len: .3, r: .42, arc: 3.3, tint: 1 }, vampF: { col: '#ffffff', len: .42, r: .4, arc: 3.2, tint: 1 } };
const GL_SKIN = `attribute vec3 aB, aW; attribute float aC; varying vec3 vB; attribute vec4 iP, iF, iG, iT; uniform highp sampler2D uB; uniform float uT; varying float vFl, vCp; varying vec3 vT;
void bone(int b, int f, float w, inout vec4 a, inout vec4 c, inout vec4 d){ a += w*texelFetch(uB, ivec2(b*3, f), 0); c += w*texelFetch(uB, ivec2(b*3 + 1, f), 0); d += w*texelFetch(uB, ivec2(b*3 + 2, f), 0); }
void pose(inout vec3 p, inout vec3 n){
  vec4 a = vec4(0.), c = vec4(0.), d = vec4(0.); int f0 = int(iF.x), f1 = int(iF.y), f2 = int(iF.w);
  for (int k = 0; k < 3; k++) { float w = k == 0 ? aW.x : k == 1 ? aW.y : aW.z; if (w < .02) continue; int b = int((k == 0 ? aB.x : k == 1 ? aB.y : aB.z) + .5);
    float u = iG.x > 1.5 ? iG.x - 2. : b > 2 && b < 15 ? iG.x : b == 2 ? iG.x*.5 : 0.; float r = w*(1. - u); if (r > .01) { if (iF.z < .99) bone(b, f0, r*(1. - iF.z), a, c, d); if (iF.z > .01) bone(b, f1, r*iF.z, a, c, d); } if (u > .01) bone(b, f2, w*u, a, c, d); }
  vec4 q = vec4(p, 1.); p = vec3(dot(a, q), dot(c, q), dot(d, q)); n = normalize(vec3(dot(a.xyz, n), dot(c.xyz, n), dot(d.xyz, n)));
  vFl = iG.y; vCp = aC; vB = position; vT = iT.rgb;
  if (aC > .001 && aC < 1.5) { float t = aC, run = iG.w, s = iT.w*20., q2 = t*t; p.z -= q2*(run*.62 + .03); p.y += q2*run*.3; p.z += sin(uT*(3. + run*7.) + q.x*7. + q.y*5. + s)*.07*q2*(.3 + run); p.x += sin(uT*(2.2 + run*6.) + q.y*6. + s)*.05*q2*(.3 + run); n = normalize(n + vec3(cos(uT*(3. + run*7.) + q.x*7. + q.y*5. + s)*.35*t*(.3 + run), 0., 0.)); float wq = iT.w > 5. ? (iT.w > 25. ? iT.w - 30. : iT.w - 10.) : 0.; p.y = max(p.y, .04); float up = max(-cos(wq), 0.); if (iT.w > 5. && iT.w < 25.) { p.z -= q2*(.16 + .05*sin(uT*2.1 + s)); p.x *= 1. + .25*q2; p.x -= sin(wq)*q2*.22; } p.y += up*q2*.42; p.z -= up*t*.24*(1.2 - t*.45); }
  if (iT.w > 5.) { float q3 = iT.w > 25. ? iT.w - 30. : iT.w - 10., cq = cos(q3), sq = sin(q3); p.y -= .95; if (iT.w > 25.) { p.yz = vec2(p.y*cq - p.z*sq, p.z*cq + p.y*sq); n.yz = vec2(n.y*cq - n.z*sq, n.z*cq + n.y*sq); } else { p.xy = vec2(p.x*cq - p.y*sq, p.y*cq + p.x*sq); n.xy = vec2(n.x*cq - n.y*sq, n.y*cq + n.x*sq); } p.y += .95; }
  p *= iG.z; float cy = cos(iP.w), sy = sin(iP.w); p.xz = vec2(p.x*cy + p.z*sy, p.z*cy - p.x*sy); n.xz = vec2(n.x*cy + n.z*sy, n.z*cy - n.x*sy); p += iP.xyz;
}`;
function bodyMat(tex, bones, eye, capeCol, capeTint) {
  const m = new THREE.MeshLambertMaterial({ map: tex, side: THREE.DoubleSide, alphaTest: .42 }), u = { uB: { value: bones }, uEye: { value: new THREE.Color(eye) }, uCape: { value: new THREE.Color(capeCol || '#000') }, uCt: { value: capeTint || 0 } };
  m.onBeforeCompile = sh => { cityShader(sh, false); Object.assign(sh.uniforms, u);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + GL_SKIN).replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normal, pP = position; pose(pP, objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed = pP; vWP = pP; vWN = objectNormal;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vFl, vCp; varying vec3 vT, vB; uniform vec3 uEye, uCape; uniform float uCt;')
      .replace('#include <map_fragment>', `float glowE = 0.; bool cape = vCp > .0005 && vCp < 1.5;
      if (vCp > 3.5) diffuseColor = vec4(vec3(vCp - 4.)*vec3(1.,.96,.98), 1.); else if (cape) { diffuseColor = vec4(gl_FrontFacing ? mix(uCape, vT*.2 + .012, uCt) : vec3(.36,.012,.03), 1.); }
      else { vec4 tx = texture2D(map, vMapUv); if (vCp < -.01) { float bz = vB.z, bx = abs(vB.x); vec2 hc = vec2((vB.x + sign(vB.x)*vB.z)*1500., vB.y*170. + bx*60.); float ha = fract(sin(floor(hc.x)*127.1 + floor(hc.y + fract(sin(floor(hc.x)*91.7)*437.5)*3.)*311.7)*43758.5);
        float bt = bz < .034 ? mix(1.69, 1.656, clamp((bz - .012)/.022, 0., 1.)) : bz < .068 ? mix(1.656, 1.6235, (bz - .034)/.034) : bz < .088 ? mix(1.6235, 1.619, (bz - .068)/.02) : mix(1.619, 1.6405, clamp((bz - .088)/.03, 0., 1.)), bb = bz < .06 ? mix(1.594, 1.571, clamp((bz - .03)/.03, 0., 1.)) : mix(1.571, 1.548, clamp((bz - .06)/.04, 0., 1.));
        vec2 lp = vec2(bx/.0265, (vB.y - 1.6155)/.0078); float ed = min(min(bt - vB.y, vB.y - bb)*330., (dot(lp, lp) - 1.)*2.2); if (ed < ha*1.1 - .3 - vCp*.5 || vCp < -.2 && ha < -vCp*.5 - .06) discard; tx = vec4(vec3(.019,.016,.019)*(.5 - vCp*.9)*(.55 + ha*.9), 1.); } diffuseColor *= tx; vec2 e = vec2((vMapUv.x - .631)*2., (vMapUv.y - .6407)*1.4545); if (vMapUv.x > .5) glowE = smoothstep(.0235, .0195, length(e)); else diffuseColor.rgb *= .8 + .4*fract(vT.r*7.31); }`)
      .replace('#include <opaque_fragment>', `{ vec3 V = normalize(vViewPosition); vec3 L = lampAt(vWP.xz)*(1.1*exp(-max(vWP.y - 4., 0.)*.2)) + vec3(.34,.32,.42); float nv = abs(dot(normal, V)); outgoingLight += diffuseColor.rgb*L*(.5 + .3*normal.y + .35*nv);
        float rim = pow(1. - nv, 3.2); outgoingLight += (vec3(.42,.18,.18) + L*.4)*rim*(cape ? .3 : .42)*(.35 + .65*smoothstep(0., .25, dot(diffuseColor.rgb, vec3(.5))));
        vec3 md = normalize((viewMatrix*vec4(${MOON_DIR.x.toFixed(3)},${MOON_DIR.y.toFixed(3)},${MOON_DIR.z.toFixed(3)},0.)).xyz); outgoingLight += vec3(1.,.6,.5)*pow(max(dot(normal, normalize(md + V)), 0.), 24.)*.13; outgoingLight += uEye*glowE*1.9; outgoingLight = mix(outgoingLight, vec3(1.2,.2,.2), vFl*.7); }
      #include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'people'; const d = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); d.onBeforeCompile = sh => { sh.uniforms.uT = U.t; sh.uniforms.uB = u.uB; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + GL_SKIN).replace('#include <begin_vertex>', 'vec3 transformed = position, pN = vec3(0.,1.,0.); pose(transformed, pN);'); }; d.customProgramCacheKey = () => 'peopleD'; m.userData.d = d; return m;
}
async function loadPeople(say) {
  const res = await fetch('vampire-people.bin'); if (!res.ok) throw new Error('people ' + res.status); const buf = await res.arrayBuffer(), n = new DataView(buf).getUint32(0, true), J = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), base = 4 + n, get = (T, [o, l]) => new T(buf, base + o, l), NB3 = J.bones.length;
  const v = v3(0, 0, 0), one = v3(1, 1, 1), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), rows = {};
  for (const s of 'mf') { let o = 0; for (const k in J.clips[s]) { const c = J.clips[s][k], up = 2, loop = !/claw|grab|die/.test(k); CLIP[s][k] = { o, n: c.n * up, stride: c.stride, loop }; o += c.n * up; } for (const k in POSES) { CLIP[s][k] = { o, n: POSES[k], stride: 0, loop: !/leap|coil|land/.test(k) }; o += POSES[k]; } rows[s] = o; }
  let i = 0; for (const id in J.people) {
    const P = J.people[id], s = P.sex, W = NB3 * 3, F = new Float32Array(W * rows[s] * 4), wm = J.bones.map(() => new THREE.Matrix4()), inv = [], L = new THREE.Matrix4();
    J.bones.forEach((_, b) => { L.compose(v.fromArray(P.bp[b]), q0.fromArray(P.bq[b]), one); if (J.parent[b] < 0) wm[b].copy(L); else wm[b].multiplyMatrices(wm[J.parent[b]], L); inv.push(wm[b].clone().invert()); });
    for (const k in J.clips[s]) { const c = J.clips[s][k], C = CLIP[s][k], Q = get(Int16Array, c.q), T = get(Int16Array, c.p);
      for (let f = 0; f < C.n; f++) { const a = f >> 1, b2 = C.loop ? (a + 1) % c.n : Math.min(a + 1, c.n - 1), t = (f & 1) * .5;
        for (let b = 0; b < NB3; b++) { const u = (a * NB3 + b) * 4, w = (b2 * NB3 + b) * 4; q0.set(Q[u], Q[u + 1], Q[u + 2], Q[u + 3]).normalize(); if (t) { q1.set(Q[w], Q[w + 1], Q[w + 2], Q[w + 3]).normalize(); q0.slerp(q1, t); } if (!b) { v.set(lerp(T[a * 3], T[b2 * 3], t) / 1e4, lerp(T[a * 3 + 1], T[b2 * 3 + 1], t) / 1e4, lerp(T[a * 3 + 2], T[b2 * 3 + 2], t) / 1e4); } else v.fromArray(P.bp[b]); L.compose(v, q0, one); if (J.parent[b] < 0) wm[b].copy(L); else wm[b].multiplyMatrices(wm[J.parent[b]], L);
          const e = new THREE.Matrix4().multiplyMatrices(wm[b], inv[b]).elements, r = ((C.o + f) * W + b * 3) * 4; for (let j = 0; j < 3; j++) { F[r + j * 4] = e[j]; F[r + j * 4 + 1] = e[4 + j]; F[r + j * 4 + 2] = e[8 + j]; F[r + j * 4 + 3] = e[12 + j]; } } } }
    for (const k in POSES) poseRows(J, P, J.clips[s].idle, CLIP[s][k], k, F, W, inv, get);
    const bt = new THREE.DataTexture(F, W, rows[s], THREE.RGBAFormat, THREE.FloatType); bt.needsUpdate = true;
    const small = level >= 3, pic = new Blob([get(Uint8Array, P.tex)], { type: 'image/webp' }), bm = await createImageBitmap(pic, { premultiplyAlpha: 'none', colorSpaceConversion: 'none', ...(small ? { resizeWidth: 768, resizeHeight: 512, resizeQuality: 'medium' } : {}) }).catch(() => createImageBitmap(pic)); const tx = new THREE.Texture(bm); tx.flipY = false; tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 4; tx.generateMipmaps = true; tx.needsUpdate = true;
    // the body, and a cape for the vampires
    if (P.beard) heroBeard(P, heroFace(Float32Array.from(get(Int16Array, P.pos), x => x / 15000), P.n), get(Uint16Array, P.i0)); const pre = P.beard ? heroHead(P, heroFace(Float32Array.from(get(Int16Array, P.pos), x => x / 15000), P.n), Float32Array.from(get(Int8Array, P.nor), x => x / 127), get(Uint16Array, P.i0)) : null, HH = pre ? pre.p.length / 3 : 0, N = P.n, cp = CAPES[id], cape = cp ? makeCape(cp, P.sex) : null, M = N + (cape ? cape.p.length / 3 : 0) + (P.beard ? P.beard.v.length * SHELLS : 0) + HH, pos = new Float32Array(M * 3), nor = new Float32Array(M * 3), uv = new Float32Array(M * 2), bo = new Uint8Array(M * 3), we = new Uint8Array(M * 3), ca = new Float32Array(M); get(Int16Array, P.pos).forEach((x, j) => pos[j] = x / 15000); if (pre) heroFace(pos, N); get(Int8Array, P.nor).forEach((x, j) => nor[j] = x / 127); get(Uint16Array, P.uv).forEach((x, j) => uv[j] = x / 65535); bo.set(get(Uint8Array, P.bone)); we.set(get(Uint8Array, P.wei));
    if (cape) { pos.set(cape.p, N * 3); nor.set(cape.n, N * 3); bo.set(cape.b, N * 3); we.set(cape.w, N * 3); ca.set(cape.c, N); } if (P.beard) { const at = M - HH; growBeard(P.beard, N + (cape ? cape.p.length / 3 : 0), pos, nor, uv, bo, we, ca); pos.set(pre.p, at * 3); nor.set(pre.n, at * 3); ca.set(pre.c, at); for (let k = 0; k < HH; k++) { bo[(at + k) * 3] = J.bones.indexOf('Bip01_Head'); we[(at + k) * 3] = 255; } }
    const mat = bodyMat(tx, bt, id[0] === 'z' ? '#4a4630' : id[0] === 'h' ? '#000000' : '#ff1a10', cp && cp.col, cp && cp.tint), at = { position: [pos, 3], normal: [nor, 3], uv: [uv, 2], aB: [bo, 3], aW: [we, 3, true], aC: [ca, 1] }, attrs = {}; for (const k in at) attrs[k] = new THREE.BufferAttribute(at[k][0], at[k][1], !!at[k][2]);
    const max = id === 'me' ? 1 : id[0] === 'v' ? 18 : 14; PEOPLE[id] = { sex: s, lod: [P.i0, P.i1].map(ix => { let I = Array.from(get(Uint16Array, ix)); if (pre) { for (const t of pre.i) I.push(M - HH + t); } if (P.beard && ix === P.i0) for (let k = 0; k < SHELLS; k++) for (const t of P.beard.t) I.push(M - HH - (SHELLS - k) * P.beard.v.length + t); if (cape) for (const x of cape.i) I.push(x + N); const g = new THREE.InstancedBufferGeometry(); for (const k in attrs) g.setAttribute(k, attrs[k]); g.setIndex(I); const a = ['iP', 'iF', 'iG', 'iT'].map(k => { const q = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); q.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, q); return q; }); g.instanceCount = 0; const m = new THREE.Mesh(g, mat); m.customDepthMaterial = mat.userData.d; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.visible = false; scene.add(m); return { g, m, a, max, n: 0 }; }) };
    say(++i / 11); await new Promise(r => setTimeout(r));
  }
}
const SHELLS = 7;
function growBeard(B, at, pos, nor, uv, bo, we, ca) { // the same skin again, a little further out each time; every layer shows only the hairs that are long enough
  for (let k = 1; k <= SHELLS; k++) B.v.forEach((s, j) => { const d = at++, t = k / SHELLS, l = B.l[j] * t + .0006; for (let q = 0; q < 3; q++) { pos[d * 3 + q] = pos[s * 3 + q] + nor[s * 3 + q] * l * .8; nor[d * 3 + q] = nor[s * 3 + q]; bo[d * 3 + q] = bo[s * 3 + q]; we[d * 3 + q] = we[s * 3 + q]; } pos[d * 3 + 1] -= l * (.25 + t * .75); uv[d * 2] = uv[s * 2]; uv[d * 2 + 1] = uv[s * 2 + 1]; ca[d] = -t; });
}
function makeCape(o, sex) { // hangs from the shoulders; the folds get deeper towards the hem
  const f = sex === 'f' ? .92 : 1, nu = 34, nv = 12, p = [], b = [], w = [], c = [], ix = [], sheet = (nu, nv, F, flip) => { const s = p.length / 3; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const q = F(i / nu, j / nv); p.push(q[0], q[1], q[2]); c.push(q[3]); const k = Math.round(255 * clamp(1.05 - q[3] * .9, .15, 1)); b.push(4, 1, 0); w.push(k, 255 - k, 0); } for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = s + j * (nu + 1) + i, d = a + nu + 1; flip ? ix.push(a, a + 1, d, a + 1, d + 1, d) : ix.push(a, d, a + 1, a + 1, d, d + 1); } };
  sheet(nu, nv, (u, t) => { const a = (u - .5) * o.arc, k = Math.pow(t, .7), fold = Math.cos(u * TAU * 5.5) * .034 * k + Math.cos(u * TAU * 11 + 1) * .01 * k, rx = lerp(.19 * f, o.r, k) + fold, rz = lerp(.135, o.r * .74, k) + fold, drop = Math.pow(Math.abs(u - .5) * 2, 2.4) * .06 * (1 - t); return [Math.sin(a) * rx, lerp(1.5 * f - drop, o.len, t), -Math.cos(a) * rz - .035, .001 + t]; }, true);
  sheet(22, 3, (u, t) => { const a = (u - .5) * 4.3, r = .098 + t * .062, h = .17 * (.45 + .55 * Math.pow(Math.abs(Math.sin(a * .72)), 1.5)); return [Math.sin(a) * r * 1.12 * f, (1.485 + t * h) * f, -Math.cos(a) * r - .025, .001]; }, false);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); return { p, n: g.attributes.normal.array, b, w, c, i: ix };
}
const fr = (s, k, t) => { const C = CLIP[s][k]; return C.o + (C.loop ? Math.floor((t - Math.floor(t)) * C.n) : Math.min(C.n - 1, Math.floor(clamp(t, 0, 1) * C.n))); };
function drawPerson(id, e, dt, o = {}) { // chooses the movement that fits what the person does
  const P = PEOPLE[id]; if (!P) return; const d = o.near ? 0 : Math.hypot(e.p.x - camera.position.x, e.p.z - camera.position.z), K = P.lod[d < (level > 2 ? 9 : 17) ? 0 : 1]; if (K.n >= K.max) return; const s = P.sex, z = e.k === 'z', v = Math.min(e.run * 6, 9), T = U.t.value + e.seed * 20, i = K.n++ * 4, [A, F, Gx, Tt] = K.a; let a, b, m;
  const wk = CLIP[s][z ? 'zwalk' : 'walk'], rn = CLIP[s][z ? 'zrun' : 'run'], q = z ? clamp((v - 1.8) / 2.4, 0, 1) : clamp((v - 1.9) / 2.6, 0, 1); e.cyc = (e.cyc ?? e.seed) + v * dt / lerp(wk.stride * (z ? .9 : 1), rn.stride * (z ? 1.75 : 1.12), q);
  if (e.fall > 0) { a = b = fr(s, 'die', (e.dieT ?? 1) / 1.05); m = 0; } else if (e.held) { a = b = fr(s, 'held', T); m = 0; } else if (v < 1.5 && !z || v < .8) { a = fr(s, 'idle', T / 2.7); b = fr(s, z ? 'zwalk' : 'walk', e.cyc); m = z ? clamp(.35 + v, 0, 1) : v / 1.5; } else { a = fr(s, z ? 'zwalk' : 'walk', e.cyc); b = fr(s, z ? 'zrun' : 'run', e.cyc); m = q; }
  let ac = 0, w = 0, full = 0; if (e.fall > 0 || e.held) e.fade = e.lastF = 0; else { if (e.pose) { [a, b, m] = poseFrames(s, e, T); e.lastA = 0; } if ((e.pose || '') !== (e.pk || '')) { if (e.pk !== undefined && !(e.fade > 0)) { e.fade = e.pose === 'leap' ? .16 : .3; e.fadeC = 0; } e.pk = e.pose || ''; } if (e.fade > 0) { e.fade -= dt; full = soft(e.fade / .3); ac = e.fadeC ? fr(s, e.fadeC, 0) : e.lastF || a; } else { e.lastF = m > .5 ? b : a; if (e.pose === 'climb' && e.dash > .01) { ac = fr(s, 'dash', e.pph); full = e.dash; if (full > .5) e.lastF = ac; } } } if (!full && !(e.fall > 0) && !e.held && !e.pose) { if (o.bite) { ac = fr(s, 'bite', T * 1.4); w = 1; } else if (o.lunge) { ac = fr(s, 'grab', .4); w = 1; } else if (e.wind > 0) { ac = fr(s, z ? 'grab' : 'claw', (.3 - e.wind) * 1.3); w = 1; } else if (e.act > 0) { ac = fr(s, z ? 'grab' : 'claw', (z ? .4 : .12) + (1 - e.act) * (z ? .6 : .88)); w = clamp(e.act * 3.5, 0, 1); } else if (e.lastA) { ac = e.lastA; } } if (w) e.lastA = ac; e.aw = (e.aw || 0) + (w - (e.aw || 0)) * (1 - Math.exp(-dt * 20)); if (!ac) e.aw = 0;
  A.array[i] = e.p.x; A.array[i + 1] = e.p.y; A.array[i + 2] = e.p.z; A.array[i + 3] = e.yaw; F.array[i] = a; F.array[i + 1] = b; F.array[i + 2] = m; F.array[i + 3] = ac || a; Gx.array[i] = full > .004 ? 2 + Math.min(1, full) : e.aw < .02 ? 0 : e.aw; Gx.array[i + 1] = e.flash; Gx.array[i + 2] = e.sc; Gx.array[i + 3] = e.fall > 0 ? 0 : clamp(e.run + (o.air || 0), 0, 1.5); const c = e.tint || WHITE; Tt.array[i] = c[0]; Tt.array[i + 1] = c[1]; Tt.array[i + 2] = c[2]; Tt.array[i + 3] = e.fall > 0 ? e.seed : e.tilt ?? e.seed;
}
const peopleReset = () => { for (const k in PEOPLE) for (const l of PEOPLE[k].lod) l.n = 0; }, peopleDone = () => { for (const k in PEOPLE) for (const l of PEOPLE[k].lod) { l.g.instanceCount = l.n; l.m.visible = l.n > 0; if (l.n) for (const a of l.a) a.needsUpdate = true; } };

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
const MOON_T = new THREE.TextureLoader().load('vampire-moon.webp'); MOON_T.anisotropy = 4;
{ const m = new THREE.Mesh(new THREE.SphereGeometry(100, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, uniforms: { t: U.t, M: { value: MOON_DIR }, F: { value: FOG }, mT: { value: MOON_T }, dn: U.dawn }, vertexShader: 'varying vec3 d; void main(){ d = position; gl_Position = projectionMatrix*vec4(mat3(viewMatrix)*position, 1.); }', fragmentShader: `varying vec3 d; uniform float t; uniform vec3 M, F; uniform sampler2D mT; uniform float dn;
  float h(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x+p.y)*p.x*37.); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); } float fb(vec2 p){ return n(p)*.5 + n(p*2.1+7.)*.27 + n(p*4.3+3.)*.15 + n(p*9.)*.08; }
  void main(){ vec3 v = normalize(d); float y = max(v.y, 0.); vec3 c = mix(F, vec3(.022,.018,.06), smoothstep(0., .55, y)); c = mix(c, vec3(.30,.09,.12), exp(-y*7.)*.45);
    vec2 g = v.xz/(v.y + .35)*70., id = floor(g); float s = h(id); c += vec3(.9,.92,1.)*smoothstep(.2, 0., length(fract(g) - .5 - (vec2(h(id + 3.), h(id + 9.)) - .5)*.5))*step(.968, s)*(.5 + .5*sin(t*2. + s*400.))*smoothstep(.05, .35, y);
    float m = dot(v, M); vec3 a = normalize(cross(M, vec3(0.,1.,0.))), b = cross(a, M); vec2 q = vec2(dot(v, a), dot(v, b))/.135; float r = length(q), disc = smoothstep(1.01, .98, r)*step(0., m); vec4 mp = texture2D(mT, q*.4883 + .5); vec3 mc = mp.rgb*mp.rgb*vec3(1.45,.95,.85) + vec3(.04,.004,.004); c = mix(c, mc, disc); c += vec3(.75,.16,.12)*(pow(max(m, 0.), 60.)*.45 + pow(max(m, 0.), 9.)*.16)*(1. - disc*.86);
    vec2 w = v.xz/(v.y + .16)*1.5 + t*.006; float k = smoothstep(.42, .78, fb(w))*smoothstep(.0, .2, v.y); c = mix(c, mix(vec3(.06,.035,.075), vec3(.6,.2,.17), pow(max(m, 0.), 14.)), k*.8*(1. - disc*.62));
    c = mix(c, F*1.45, smoothstep(.012, -.05, v.y)); if (dn > 0.) { float e = max(-dot(normalize(v.xz + 1e-4), normalize(M.xz)), 0.); vec3 k2 = mix(vec3(.95,.5,.26), vec3(.22,.38,.66), smoothstep(-.02, .55, v.y)); k2 += vec3(1.,.55,.22)*pow(e, 5.)*exp(-y*5.)*1.1; vec3 sd = normalize(vec3(-M.x, .13, -M.z)); float sm = dot(v, sd); k2 += vec3(1.,.8,.5)*(smoothstep(.9985, .9992, sm)*6. + pow(max(sm, 0.), 220.)*1.4); k2 = mix(k2, vec3(1.05,.72,.55), k*.55); c = mix(c, k2, dn); } else c = mix(c, c*vec3(2.2,.5,.55) + vec3(.09,.0,.012), -dn); gl_FragColor = vec4(c, 1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }` })); m.frustumCulled = false; skyScene.add(m); }

/* ---------- our vampire: heavy brows; the short black beard is grown by growBeard ---------- */
function heroHead(P, pos, nor, idx) {
  const p = [], n = [], c = [], ix = [], rn = mulberry(11), rr = (a, b) => a + (b - a) * rn();
  // locks: thin tapering tubes that curl
  const tube = (P2, r0, sh, flat = .7) => { const s = p.length / 3, K = P2.length, up = v3(0, 1, 0), d = v3(0, 0, 0), a = v3(0, 0, 0), b = v3(0, 0, 0); for (let k = 0; k < K; k++) { const t = k / (K - 1), r = r0 * Math.sin(Math.min(1, .28 + t * .9) * Math.PI) ** .7 * (1 - t * .35) + .0004; d.subVectors(P2[Math.min(K - 1, k + 1)], P2[Math.max(0, k - 1)]).normalize(); a.crossVectors(d, Math.abs(d.y) > .9 ? v3(0, 0, 1) : up).normalize(); b.crossVectors(a, d); for (let i = 0; i <= 6; i++) { const q = i / 6 * TAU, x = Math.cos(q), y = Math.sin(q); p.push(P2[k].x + (a.x * x + b.x * y * flat) * r, P2[k].y + (a.y * x + b.y * y * flat) * r, P2[k].z + (a.z * x + b.z * y * flat) * r); n.push(a.x * x + b.x * y, a.y * x + b.y * y, a.z * x + b.z * y); c.push(4 + sh * (.45 + .75 * t) * (i % 2 ? .8 : 1.15)); } } for (let k = 0; k < K - 1; k++) for (let i = 0; i < 6; i++) { const q = s + k * 7 + i; ix.push(q, q + 7, q + 1, q + 1, q + 7, q + 8); } };
  const F = []; for (let k = 0; k < idx.length; k += 3) { const a = idx[k] * 3, b = idx[k + 1] * 3, d = idx[k + 2] * 3; if (pos[a + 1] > 1.58 && pos[a + 1] < 1.76 && pos[a + 2] > .05) F.push([a, b, d]); }
  const skin = (x, y) => { let z = -1; for (const [a, b, d] of F) { const x1 = pos[b] - pos[a], y1 = pos[b + 1] - pos[a + 1], x2 = pos[d] - pos[a], y2 = pos[d + 1] - pos[a + 1], D = x1 * y2 - x2 * y1; if (Math.abs(D) < 1e-12) continue; const px = x - pos[a], py = y - pos[a + 1], u = (px * y2 - x2 * py) / D, v = (x1 * py - px * y1) / D; if (u < -.01 || v < -.01 || u + v > 1.01) continue; z = Math.max(z, pos[a + 2] + u * (pos[b + 2] - pos[a + 2]) + v * (pos[d + 2] - pos[a + 2])); } return z < 0 ? .1 : z; };
  const used = [], B = P.beard;
  for (const s of [-1, 1]) { for (let i = 0; i < 9; i++) { const q = []; for (let k = 0; k <= 7; k++) { const t = k / 7, e = i / 9 + t * .3, x = s * (.0105 + e * .045), y = 1.6955 + .0125 * Math.min(1, e / .72) - Math.max(0, e - .78) * .016 + (i % 2 - .5) * .003; q.push(v3(x, y, skin(x, y) + .0022)); } tube(q, .0052, .006 + (i % 3) * .006, .8); } }
  return { p, n, c, i: ix };
}

/* the head of our vampire: broad nose, heavy ridge over the eyes, strong cheekbones and jaw */
function heroFace(p, n) {
  const st = (a, b, t) => { const q = clamp((t - a) / (b - a), 0, 1); return q * q * (3 - 2 * q); }, g = (t, c, w) => Math.exp(-(((t - c) / w) ** 2));
  for (let i = 0; i < n; i++) { const j = i * 3, x = p[j], y = p[j + 1], z = p[j + 2], ax = Math.abs(x), sg = Math.sign(x); if (y < 1.55 || ax > .13) continue;
    const nose = g(y, 1.655, .02) * st(.03, .012, ax) * st(.112, .124, z), br = g(y, 1.7045, .0085) * st(.045, .095, z) * st(.066, .045, ax), ch = g(y, 1.658, .013) * g(ax, .062, .018) * st(.03, .07, z), jaw = st(1.655, 1.605, y) * st(1.555, 1.585, y) * st(.03, .06, ax);
    p[j] += x * .08 * nose + sg * (.0045 * ch + .005 * jaw); p[j + 1] -= .003 * br; p[j + 2] += .0035 * nose + .0045 * br + .0045 * ch; }
  return p;
}

/* the skin under the beard: the whole lower face; the picture program cuts a clean line */
function heroBeard(P, p, ix) { const v = [], l = [], t = [], id = new Map(), ok = i => p[i * 3 + 1] > 1.535 && p[i * 3 + 1] < 1.705 && p[i * 3 + 2] > .008 && Math.abs(p[i * 3]) < .1, add = i => { if (!id.has(i)) { id.set(i, v.length); v.push(i); const x = Math.abs(p[i * 3]), y = p[i * 3 + 1], q = 1 - clamp((x - .012) / .045, 0, 1), k = clamp((1.622 - y) / .034, 0, 1); l.push(.005 + .012 * q * k); } return id.get(i); }; for (let k = 0; k < ix.length; k += 3) if (ok(ix[k]) && ok(ix[k + 1]) && ok(ix[k + 2])) t.push(add(ix[k]), add(ix[k + 1]), add(ix[k + 2])); P.beard = { v, l, t }; }
