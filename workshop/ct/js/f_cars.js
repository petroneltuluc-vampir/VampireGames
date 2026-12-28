/* ---------- parked cars: six models of our own, each as a near, a middle and a far copy; one drawing step per model and copy ---------- */
const FLEET = [], CARLIT = new Set(), carRel = new THREE.Texture(); carRel.flipY = false;
const GL_CAR_V = `attribute vec4 iP, iT; attribute vec2 aK; uniform vec4 uSh; flat varying vec4 vT; varying vec3 vO, vL; varying float vK; flat varying vec2 vR;
void place(inout vec3 p, inout vec3 n){ vO = p; vT = iT; vK = aK.x; float s = fract(iT.a);
  if (iT.a > 9.) { // a wreck: the tyres are gone, roof and lid are bent
    if (aK.x == 1.) { p.y *= .70; p.z = aK.y + (p.z - aK.y)*.88; } else { float h = smoothstep(.45, 1.3, p.y); p += sin(p.zxy*vec3(2.3, 3.9, 3.1) + s*vec3(41., 23., 57.))*vec3(.035, .05, .03)*(.25 + h); p.y -= .09 + h*(.05 + .06*sin(p.z*1.7 + s*31.)); } }
  p.y += (s - .5)*.03*p.x*step(.8, s); float c = cos(iP.w), q = sin(iP.w); vR = vec2(c, q); p.xz = vec2(p.x*c + p.z*q, p.z*c - p.x*q); n.xz = vec2(n.x*c + n.z*q, n.z*c - n.x*q); p += iP.xyz; vec3 e = p - cameraPosition; vL = vec3(e.x*c - e.z*q, e.y, e.x*q + e.z*c); }`;
/* The room behind the glass: seats, dashboard, steering wheel, and the street seen through the windows on the other side. */
const GL_CAB = `uniform vec4 uCa, uCb, uRow[2], uBox, uSt; uniform vec3 uSeat; uniform float uPil[9];
float web(vec2 q, float s, float f){ float r = length(q) + 1e-4, a = atan(q.y, q.x), n = 11., w = .003 + f*.6, v = clamp(.0035/w + .30, 0., 1.); a += (vn(vec2(r*9. + s, cos(a)*2. + s*3.)) - .5)*.55; float ray = smoothstep(.5 - w*1.9/max(r, .02), .5, abs(fract(a*n/6.2832) - .5))*smoothstep(.75, .15, r), l = log2(r/.05 + 1.), ring = smoothstep(.5 - max(.05, w*1.4/(r + .05)), .5, abs(fract(l + .22*cos(a*n)) - .5))*smoothstep(.42, .12, r); return clamp(max(ray, ring*.8)*v + smoothstep(.022, .008, r), 0., 1.); }
float rb(vec2 p, vec2 h, float r){ vec2 d = abs(p) - h + r; return min(max(d.x, d.y), 0.) + length(max(d, 0.)) - r; }
vec3 seat(vec3 q, float m, vec3 am){ return uSeat*am*(.35 + .65*smoothstep(0., -.05, m))*(.86 + .14*cos(q.x*54.))*(.55 + .75*smoothstep(uCa.y, uCa.w, q.y)); }
vec3 inside(vec3 o, vec3 d, vec3 wp, vec3 wd, vec3 L){
  vec3 inv = vec3(d.x < 0. ? -1. : 1., d.y < 0. ? -1. : 1., d.z < 0. ? -1. : 1.)/max(abs(d), vec3(1e-3)), am = vec3(.075,.072,.098) + L*.42; float bus = step(1.5, uRow[0].z);
  float tx = ((d.x < 0. ? -uCa.x : uCa.x) - o.x)*inv.x, ty = ((d.y < 0. ? uCa.y : uCa.w) - o.y)*inv.y, tz = ((d.z < 0. ? uCb.x : uCb.y + .6) - o.z)*inv.z, t = max(min(tx, min(ty, tz)), 0.); vec3 h = o + d*t, c;
  if (t > ty - 1e-4) c = (d.y > 0. ? vec3(.20,.19,.17) : vec3(.045,.042,.04))*am;
  else { float w = smoothstep(uCa.z, uCa.z + .02, h.y)*smoothstep(uCa.w - .04, uCa.w - .07, h.y); if (tx < tz) w *= step(.05, abs(fract(h.z/(bus > .5 ? 1.6 : 1.1) + .42) - .5)*1.1); else w *= step(abs(h.x), uCa.x - .10); c = mix(vec3(.075,.070,.066)*am, around(wp + wd*2., wd)*.85 + lampAt(wp.xz + wd.xz*5.)*.07, w); }
  float b = uCa.z - .03, k = (b - o.y)*inv.y; vec3 q = o + d*k; if (d.y < 0. && k > 0. && k < t && q.z > uCb.y) { t = k; c = vec3(.050,.048,.046)*am*(.6 + .4*smoothstep(uCb.y + .5, uCb.y, q.z)); }
  k = (uCb.y - o.z)*inv.z; q = o + d*k; if (d.z > 0. && k > 0. && k < t && q.y < b) { t = k; c = vec3(.040,.038,.036)*am*(.7 + .6*step(.0, sin(q.x*17. + 1.)*sin(q.y*40.))); }
  if (bus < .5) for (int i = 0; i < 2; i++) { vec4 r = uRow[i]; if (r.w < .5) continue; float X = r.z > .5 ? 0. : .36, W = r.z > .5 ? uCa.x - .15 : .235, H = r.z > .5 ? .34 : .36;
    k = (r.x - o.z - .203*(o.y - r.y))/(d.z + .203*d.y); q = o + d*k; if (k > 0. && k < t) { float m = min(rb(vec2(abs(q.x) - X, q.y - r.y - .30), vec2(W, .31), .07), rb(vec2(abs(q.x) - H, q.y - r.y - .70), vec2(.13, .085), .04)); if (m < 0.) { t = k; c = seat(q, m, am); } }
    k = (r.y + .035 - o.y)*inv.y; q = o + d*k; if (d.y < 0. && k > 0. && k < t) { float m = rb(vec2(abs(q.x) - X, q.z - r.x - .27), vec2(W, .26), .06); if (m < 0.) { t = k; c = seat(q, m, am)*1.15; } } }
  else { for (int i = 0; i < 9; i++) { float z = i < 3 ? 1.35 + .75*float(i) : -1.35 - .75*float(i - 3); k = (z - o.z - .14*(o.y - .92))/(d.z + .14*d.y); q = o + d*k; if (k > 0. && k < t) { float m = rb(vec2(abs(q.x) - .74, q.y - 1.27), vec2(.40, .36), .05); if (m < 0.) { t = k; c = seat(q, m, am); } } }
    vec2 e = d.xz/max(dot(d.xz, d.xz), 1e-4); for (int i = 0; i < 14; i++) { vec2 C = vec2(i < 7 ? .36 : -.36, -5. + 1.5*float(i < 7 ? i : i - 7)); k = dot(C - o.xz, e); if (k > 0. && k < t && length(o.xz + d.xz*k - C) < .018) { t = k; c = vec3(.62,.36,.05)*am*1.4; } } }
  if (uBox.x > 0.) { vec3 lo = vec3(-uBox.x, uBox.y, uBox.w), hi = vec3(uBox.x, uBox.z, uSt.w), a = (lo - o)/d, e = (hi - o)/d, n = min(a, e), f = max(a, e); float s = max(n.x, max(n.y, n.z)), g = min(f.x, min(f.y, f.z)); if (s > 0. && s < g && s < t) { t = s; q = o + d*s; c = (n.y > n.x && n.y > n.z ? vec3(.20,.085,.035) : vec3(.13,.052,.022))*am*(.8 + .3*sin(q.z*33. + q.x*7.)); if (abs(q.y - uBox.z + .07) < .012) c = vec3(.5,.42,.25)*am; } }
  vec3 sn = vec3(0., .41, -.912); k = dot(uSt.xyz - o, sn)/dot(d, sn); q = o + d*k - uSt.xyz; if (k > 0. && k < t) { float r = length(q); if (abs(r - .175) < .013 || r < .05 || (r < .175 && abs(q.y + .3*abs(q.x)) < .013)) c = vec3(.022)*am; }
  return c; }`;
function carMat(M, l) {
  const near = !l && !COMIC, m = new THREE.MeshLambertMaterial({ map: carTex, side: l ? THREE.FrontSide : THREE.DoubleSide }), v4 = (...a) => ({ value: new THREE.Vector4(...a.map(x => x || 0)) }), c = M.cab, row = i => { const r = M.rows[i]; return new THREE.Vector4(...(r ? [...r, 1] : [0, 0, 0, 0])); }, x = M.box || [0, 0, 0, 0, 0], w = M.wheel;
  const own = near ? { uRel: { value: carRel }, uCa: v4(c[0], c[1], c[2], c[3]), uCb: v4(c[4], c[5]), uRow: { value: [row(0), row(1)] }, uBox: v4(x[0], x[1], x[2], x[3]), uSt: v4(w[0], w[1], w[2], x[4]), uSeat: { value: new THREE.Vector3(...M.seat) }, uPil: { value: [...M.pil, ...Array(9).fill(-99)].slice(0, 9) } } : l < 2 && !COMIC ? { uRel: { value: carRel } } : {}; Object.assign(own, { uSh: M.sh, uLp: v4(...M.lamp, 0, 0) });
  m.onBeforeCompile = sh => { cityShader(sh, false); Object.assign(sh.uniforms, own);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + GL_CAR_V).replace('#include <uv_vertex>', '#include <uv_vertex>\n if (aK.x > 1.5 && aK.x < 3.5) { float q = fract(iT.a*7.31 + iP.x*.37), i = floor(q*9.); vMapUv += aK.x < 2.5 ? uSh.xy*(mod(i, 3.)*.5333) + uSh.zw*(floor(i/3.)*.125) : uSh.zw*(.26*step(.6, q)); }').replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normal, pP = position; place(pP, objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed = pP; vWP = pP; vWN = objectNormal;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\n#define ${near ? 'NEAR' : l < 2 ? 'MIDDLE' : 'DISTANT'}\nuniform vec4 uLp; flat varying vec4 vT; varying vec3 vO, vL; varying float vK; flat varying vec2 vR; ${l < 2 && !COMIC ? 'uniform sampler2D uRel;' : ''}`).replace('void main() {', (near ? GL_CAB : '') + '\nvoid main() {').replace('#include <map_fragment>', COMIC ? `
      vec4 tx = texture2D(map, vMapUv); if (tx.a > .14 && tx.a < .42) tx.rgb = vec3(min(tx.r, min(tx.g, tx.b))); float paint = smoothstep(.62, .74, tx.a), glass = 1. - smoothstep(.20, .32, tx.a), burnt = vT.a > 9. ? 1. : 0., lit = vT.a > 4. && vT.a < 9. ? 1. : 0.; vec3 nW = normalize(vWN)*(gl_FrontFacing ? 1. : -1.), emitC = vec3(0.);
      vec3 c = tx.rgb*mix(vec3(1.), vT.rgb*1.15, paint); c = mix(c, vec3(.075,.06,.065)*(1. - glass*.7), burnt); if (lit > .5 && vO.z > 0. && length(vec2(abs(vO.x), vO.y) - uLp.xy) < .13) emitC = tx.rgb*1.6; if (vK > 2.5 && vK < 3.5) emitC = tx.rgb*(1. - burnt); diffuseColor.rgb = c;` : `
      vec4 tx = texture2D(map, vMapUv); if (tx.a > .14 && tx.a < .42) tx.rgb = vec3(min(tx.r, min(tx.g, tx.b))); float sd = fract(vT.a)*43., burnt = vT.a > 9. ? 1. : 0., lit = vT.a > 4. && vT.a < 9. ? 1. : 0., paint = smoothstep(.62, .74, tx.a), glass = 1. - smoothstep(.20, .32, tx.a), gloss = 0., back = gl_FrontFacing ? 1. : -1.; vec3 N0 = normalize(vWN)*back, nW = N0, V = normalize(vWP - cameraPosition), emitC = vec3(0.), L0 = lampAt(vWP.xz + N0.xz*1.1);
      #ifndef DISTANT
      { vec4 rl = texture2D(uRel, vMapUv); vec3 dn = (rl.rgb - .50196)*2.*back; dn.x *= vK > 1.5 ? 0. : sign(vO.x); dn.xz = vec2(dn.x*vR.x + dn.z*vR.y, dn.z*vR.x - dn.x*vR.y); nW = normalize(N0 + dn); gloss = rl.a; }
      #ifdef NEAR
      float rim = gloss; gloss *= 1. - glass; vec2 fo = fwidth(vO.xz); float foot = max(max(fo.x, fo.y), fwidth(vO.y));
      #endif
      float d2 = vn(vO.zy*7. + vO.x*5. + sd), d3 = vn(vO.zy*19. + vO.x*13. + sd);
      #else
      float d2 = .5, d3 = .5;
      #endif
      float d1 = vn(vO.zy*vec2(1.3,1.7) + vO.x*.8 + sd), old = fract(sd*3.77), aff = clamp((1. - tx.a)/.17, 0., 1.)*(1. - smoothstep(.05, .14, fwidth(tx.a))), rust = smoothstep(0., .10, aff*.80 + d2*.20 + d3*.17 - mix(.95, .52, old*old))*paint, low = 1. - smoothstep(.2, 1.1, vO.y), grime = clamp(low*.42 + (d1*.65 + d2*.35)*.55 - .12, 0., .8)*(vK > 1.5 ? .4 : 1.);
      vec3 c = tx.rgb*mix(vec3(1.), vT.rgb*1.12, paint); if (glass < .5) { c = mix(c, vec3(.15,.125,.10)*(.35 + dot(tx.rgb, vec3(.33))*.8), grime*.72); float up = max(nW.y, 0.); c = mix(c, vec3(.14,.125,.105), up*up*smoothstep(.40, .80, d1)*(.15 + .4*fract(sd*1.93))); }
      c = mix(c, mix(vec3(.13,.052,.026), vec3(.30,.115,.040), d3*d2*2.)*(.4 + dot(tx.rgb, vec3(.33))*.7), rust); float shinyC = max(paint*(1. - rust)*(1. - grime*.75)*(.55 + .45*fract(sd*5.1)), gloss*.9), chrome = smoothstep(.62, .85, gloss);
      if (vK < 1.5) c = mix(c, mix(vec3(.030,.026,.025), vec3(.125,.062,.038), smoothstep(.3, .8, d1*.4 + d2*.35 + d3*.25))*(.35 + dot(tx.rgb, vec3(.33))*.9), burnt*(1. - glass)*(vK > .5 ? .8 : 1.)); else c *= 1. - burnt*.8; shinyC *= 1. - burnt*.92;
      #ifdef NEAR
      if (glass > .3) { float nx = dot(N0.xz, vec2(vR.x, -vR.y)), which = N0.x*vR.y + N0.z*vR.x > 0. ? 100. : 101., hi = uCb.y + .2, lo = uCb.x; bool sideW = abs(nx) > .62; if (sideW) { which = 20.*sign(vO.x); for (int i = 0; i < 9; i++) { if (vO.z < uPil[i]) { which += 1.; hi = uPil[i]; } else { lo = max(lo, uPil[i]); break; } } }
        float dice = h21(vec2(which + 40., sd)), gone = max(burnt, step(dice, .13)); float jag = .10 + .55*pow(vn(vO.zy*6. + vO.x*7. + sd), 3.) + .22*vn(vO.zy*21. + vO.x*17. + sd); gone *= smoothstep(jag, jag + .035, rim); float crk = 0.; if (dice > .13 && dice < .32) { vec2 q = vec2(sideW ? vO.z - (hi + lo)*.5 : vO.x - (dice < .22 ? .34 : -.30), vO.y - mix(uCa.z, uCa.w, .55)); crk = web(q + (fract(vec2(dice*91., dice*57.)) - .5)*vec2(.4, .2), sd, foot)*smoothstep(0., .08, rim); }
        vec3 room = inside(vO, normalize(vL), vWP, V, L0)*(1. - burnt*.75); float du = clamp((tx.r + smoothstep(.42, .0, rim)*(.12 + .45*d2))*(.5 + .8*fract(sd*2.7)) + grime*.10 + crk*.55, 0., .92)*(1. - gone); room = mix(room, vec3(.150,.135,.112)*(L0*.42 + vec3(.075,.068,.10)), du*.85); emitC = room*glass; c = mix(c, vec3(0.), glass); shinyC = mix(shinyC, (1. - gone)*(1. - du*.6)*(1. - burnt*.5), glass); }
      #else
      #ifdef DISTANT
      const vec3 thru = vec3(.09,.05,.07);
      #else
      vec3 thru = glass > .3 ? around(vWP + V*2., V) : vec3(0.);
      #endif
      if (glass > .3) { c *= (1. - burnt*.7)*.22; shinyC = max(shinyC, glass*(1. - burnt*.8)*.8); if (gloss < .3) emitC = glass*(1. - burnt*.6)*(min(thru, vec3(.3))*.12 + lampAt(vWP.xz + V.xz*5.)*.018 + vec3(.150,.135,.112)*(L0*.42 + vec3(.075,.068,.10))*.17); } // the light that comes through from the other side
      #endif
      if (lit > .5 && vO.z > 0. && gloss > .35 && length(vec2(abs(vO.x), vO.y) - uLp.xy) < .14) emitC += tx.rgb*vec3(3.4,2.9,2.1); if (vK > 2.5 && vK < 3.5) emitC += tx.rgb*tx.rgb*1.5*(1. - burnt)*step(.3, fract(sd*1.7)); diffuseColor.rgb = c;`)
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal = normalize((viewMatrix*vec4(nW, 0.)).xyz);').replace('#include <opaque_fragment>', COMIC ? `{ outgoingLight += diffuseColor.rgb*lampAt(vWP.xz + nW.xz*1.1)*(.72 + .35*nW.y) + emitC; outgoingLight *= mix(.45, 1., smoothstep(0., .4, vO.y + max(nW.y, 0.))); }
      #include <opaque_fragment>` : `{ vec3 L = L0, D = vec3(0., 1., 0.); 
        #ifndef DISTANT
        if (uWet > .5) { float sx = lampSide(vWP.xz, vec2(1.7, 0.)), sz = lampSide(vWP.xz, vec2(0., 1.7)); D = normalize(vec3(sx*1.6, .55, sz*1.6)); L *= clamp(dot(nW, D)*1.15 + .30, .10, 1.6); }
        #endif
        outgoingLight += diffuseColor.rgb*L*(.80 + .25*nW.y); outgoingLight *= mix(.62, 1., smoothstep(0., .30, vO.y + max(nW.y, 0.))); outgoingLight += emitC;
        if (uWet > .5 && shinyC > .02) { vec3 Q = reflect(V, nW); float f0 = mix(mix(.045, .07, glass), .62, chrome), fr = f0 + (1. - f0)*.85*pow(1. - max(dot(-V, nW), 0.), 4.); 
          #ifdef DISTANT
          vec3 e = mix(vec3(.027,.021,.033), mix(vec3(.63,.255,.30), vec3(.15,.12,.255), smoothstep(.1, .75, Q.y)), smoothstep(.12, .3, Q.y));
          #else
          vec3 e = min(around(vWP, Q)*1.5, vec3(1.5));
          #endif

          #ifndef DISTANT
          e += L0*pow(max(dot(Q, normalize(D + vec3(0., .15, 0.))), 0.), 34.)*1.7;
          #endif
          outgoingLight = mix(outgoingLight, e*mix(vec3(1.), diffuseColor.rgb*1.5, chrome), clamp(fr*shinyC, 0., 1.)); } }
      #include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'car' + l; return m;
}
function carShape(M, S, l, get) { // the stored half, its mirror image, the wheels, the plates
  const P = [], N = [], T = [], K = [], I = [], at = (p, n, u, v, k = 0, w = 0) => { P.push(...p); N.push(...n); T.push(u, v); K.push(k, w); return P.length / 3 - 1; }, [nv, ni, oP, oN, oU, oI] = M.lod[l], p = get(Int16Array, oP, nv), n = get(Int8Array, oN, nv), u = get(Uint16Array, oU, nv), ix = get(Uint16Array, oI);
  for (const s of [1, -1]) { const b = P.length / 3; for (let i = 0; i < nv; i++) at([s * p[i * 3] / 4000, p[i * 3 + 1] / 4000, p[i * 3 + 2] / 4000], [s * n[i * 4] / 127, n[i * 4 + 1] / 127, n[i * 4 + 2] / 127], u[i * 2] / 65535, u[i * 2 + 1] / 65535); for (let i = 0; i < ni; i += 3) s > 0 ? I.push(b + ix[i], b + ix[i + 1], b + ix[i + 2]) : I.push(b + ix[i], b + ix[i + 2], b + ix[i + 1]); }
  const f = M.wf, t = M.wt, seg = [18, 12, 10][l]; for (const [z, R, w, x, ty] of M.w) for (const s of [1, -1]) {
    const h = w / 2, Rr = R * (ty === 3 ? .6 : ty === 2 ? .62 : .66), o = h - .012, dish = ty === 3 ? .075 : ty === 2 ? .02 : .04, mid = ty === 3 ? o - .01 : ty === 2 ? o + .015 : o - .012, tri = (a, b, c) => s > 0 ? I.push(a, b, c) : I.push(a, c, b), rings = [[R * .985, h * .86], [Rr + .01, o], [Rr * .88, o - dish]].slice(0, 3 - l);
    const ring = rings.map(([r, d]) => Array.from({ length: seg + 1 }, (_, i) => { const a = i / seg * TAU, y = Math.sin(a) * r, q = Math.cos(a) * r; return at([s * (x + d), R + y, z + q], [s, 0, 0], f[0] + y * f[2] + q * f[4], f[1] + y * f[3] + q * f[5], 1, z); })), hub = at([s * (x + mid), R, z], [s, 0, 0], f[0], f[1], 1, z);
    for (let i = 0; i < seg; i++) { for (let k = 0; k + 1 < ring.length; k++) { const A = ring[k], B = ring[k + 1]; tri(A[i], B[i], A[i + 1]); tri(A[i + 1], B[i], B[i + 1]); } const A = ring[ring.length - 1]; tri(A[i], hub, A[i + 1]); }
    if (l < 2) { const k = seg / 6, V = []; for (let i = 0; i <= seg; i++) { const a = i / seg * TAU, j = i % (2 * k), q = (j > k ? 2 * k - j : j) / k * TAU * R / 6, y = Math.sin(a), c = Math.cos(a); V.push([-h * .86, h * .86].map(d => at([s * (x + d), R + y * R * .985, z + c * R * .985], [0, y, c], t[0] + q * t[2] + (d + h) * t[4], t[1] + q * t[3] + (d + h) * t[5], 1, z))); } for (let i = 0; i < seg; i++) { tri(V[i][0], V[i][1], V[i + 1][0]); tri(V[i + 1][0], V[i][1], V[i + 1][1]); } } }
  for (const [x, y, z, rx, ry, rz, ux, uy, uz, hx, hy, x0, y0, x1, y1, kind] of M.signs) { if (l > 1 && kind === 2) continue; const n = [ry * uz - rz * uy, rz * ux - rx * uz, rx * uy - ry * ux], q = [[-1, -1, x0, y1], [1, -1, x1, y1], [1, 1, x1, y0], [-1, 1, x0, y0]].map(([a, b, c, d]) => at([x + rx * hx * a + ux * hy * b, y + ry * hx * a + uy * hy * b, z + rz * hx * a + uz * hy * b], n, S[0] + c * S[2] + d * S[4], S[1] + c * S[3] + d * S[5], kind || 4)); I.push(q[0], q[1], q[2], q[0], q[2], q[3]); }
  const n4 = new Int8Array(P.length / 3 * 4), u2 = new Uint16Array(T.length); for (let i = 0; i < P.length / 3; i++) for (let k = 0; k < 3; k++) n4[i * 4 + k] = Math.round(N[i * 3 + k] * 127); T.forEach((v, i) => u2[i] = Math.round(clamp(v, 0, 1) * 65535));
  return { index: new THREE.BufferAttribute(new Uint16Array(I), 1), at: { position: new THREE.Float32BufferAttribute(P, 3), normal: new THREE.BufferAttribute(n4, 4, true), uv: new THREE.BufferAttribute(u2, 2, true), aK: new THREE.Float32BufferAttribute(K, 2) } };
}
const MODELS = { hatchback: ['city', 'sedan', .38], pickup: ['pickup', 'hearse', .24], ambulance: ['ambu'], bus: ['bus'] }, carModel = (k, x, z) => { const m = MODELS[k]; return m[2] && hash(x, 3, z) < m[2] ? m[1] : m[0]; };
function buildCars(J, get) {
  const dep = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }), none = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }), S = J.sheet, sh = { value: new THREE.Vector4(S[2], S[3], S[4], S[5]) };
  dep.onBeforeCompile = s => { s.uniforms.uSh = sh; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + GL_CAR_V).replace('#include <begin_vertex>', 'vec3 transformed = position - normal*.035, pN = vec3(0.,1.,0.); place(transformed, pN);'); }; dep.customProgramCacheKey = () => 'carsD';
  for (const kind in MODELS) for (const id of MODELS[kind].filter(k => typeof k === 'string')) { const M = { ...J[id], sh }, shapes = [0, 1, 2].map(l => carShape(M, S, l, get)); const make = (s, mat, max) => { const g = new THREE.InstancedBufferGeometry(); for (const a in s.at) g.setAttribute(a, s.at[a]); g.setIndex(s.index); const a = ['iP', 'iT'].map(n => { const q = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); q.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, q); return q; }); g.instanceCount = 0; const m = new THREE.Mesh(g, mat); m.frustumCulled = false; m.visible = false; scene.add(m); return { g, m, a, max, n: 0 }; };
    const lod = shapes.map((s, l) => { const L = make(s, carMat(M, l), l === 2 ? 170 : 40); L.m.receiveShadow = true; return L; }), dark = make(shapes[2], none, 90); dark.m.castShadow = true; dark.m.customDepthMaterial = dep; dark.m.onBeforeRender = () => { dark.g.instanceCount = 0; }; dark.m.onAfterRender = () => { dark.g.instanceCount = dark.n; };
    FLEET.push({ kind, id, list: null, r: CARS[kind].L, lod, dark }); }
}
const camF = new THREE.Vector3();
function showCars(far) { // only what can be seen; the shadows come from the simplest copy
  const c = camera.position, k0 = level > 2 ? 0 : level > 1 ? 7 : 11, k1 = level > 2 ? 14 : 28, f2 = Math.min(far, 160) ** 2; camera.getWorldDirection(camF); const s = moon.target.position, fl = Math.hypot(camF.x, camF.z) || 1, fx = camF.x / fl, fz = camF.z / fl, tv = Math.tan(camera.fov * Math.PI / 360), low = fl - Math.abs(camF.y) * tv, wide = low > .12 ? Math.min(1.5, Math.atan(tv * camera.aspect / low) + .05) : 0, sw = Math.sin(wide), cw = Math.cos(wide);
  for (const F of FLEET) {
    if (!F.list || F.count !== CARPARK[F.kind].length) { F.count = CARPARK[F.kind].length; F.list = CARPARK[F.kind].filter(e => carModel(F.kind, e[0], e[2]) === F.id).map(e => { const q = e.slice(0, 8); if (CARLIT.has(e)) q[7] += 5; if (F.id === 'hearse') { const h = hash(e[0], 5, e[2]); [q[4], q[5], q[6]] = h < .7 ? [.022, .022, .027] : h < .85 ? [.060, .010, .014] : [.05, .055, .065]; } return q; }); }
    const all = [...F.lod, F.dark], big = Math.max(0, F.r - 4) * .6; for (const l of all) l.n = 0; const put = (l, e) => { if (l.n >= l.max) return false; const i = l.n++ * 4; for (let j = 0; j < 4; j++) { l.a[0].array[i + j] = e[j]; l.a[1].array[i + j] = e[4 + j]; } return true; };
    for (const e of F.list) { const dx = e[0] - c.x, dz = e[2] - c.z, d = dx * dx + dz * dz; if (d > f2) continue; if (Math.abs(e[0] - s.x) < 52 && Math.abs(e[2] - s.z) < 52) put(F.dark, e); if (wide) { const a = dx * fx + dz * fz, b = Math.abs(dx * fz - dz * fx); if (a < -F.r || b * cw - a * sw > F.r) continue; } else if (dx * camF.x + dz * camF.z < -F.r) continue; const q = Math.sqrt(d) - big; q < k0 && put(F.lod[0], e) || q < k1 && put(F.lod[1], e) || put(F.lod[2], e); }
    for (const l of all) { l.g.instanceCount = l.n; l.m.visible = l.n > 0; if (l.n) for (const a of l.a) { a.clearUpdateRanges?.(); a.needsUpdate = true; } } }
}
