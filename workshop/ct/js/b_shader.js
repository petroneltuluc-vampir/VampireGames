/* The light map: how much lamp, neon and fire light reaches every spot of the city, seen from above.
   Walls block it. Every material looks it up, so hundreds of lights cost next to nothing. */
const LM = 1024;
const GL_LM = `#define MOON vec3(${MOON_DIR.x.toFixed(3)},${MOON_DIR.y.toFixed(3)},${MOON_DIR.z.toFixed(3)})
uniform sampler2D uLm; uniform float uHalf; uniform float uFire; uniform float uWet; uniform float uT; varying vec3 vWP; varying vec3 vWN;
${COMIC && level < 3 ? `vec4 lmAt(vec2 p){ // the flat light steps of the comic need a round light edge: four looks instead of one
  vec2 q = (p/(2.*uHalf) + .5)*${LM.toFixed(1)} - .5, f = fract(q), i = q - f, g = 1. - f, w0 = g*g*g/6., w1 = (4. - 3.*f*f*(2. - f))/6., w3 = f*f*f/6., a = w0 + w1, b = 1. - a, h0 = (i - .5 + w1/a)/${LM.toFixed(1)}, h1 = (i + 1.5 + w3/b)/${LM.toFixed(1)};
  vec4 c = mix(mix(texture2D(uLm, h1), texture2D(uLm, vec2(h0.x, h1.y)), a.x), mix(texture2D(uLm, vec2(h1.x, h0.y)), texture2D(uLm, h0), a.x), a.y); return c*c; }` : 'vec4 lmAt(vec2 p){ vec4 a = texture2D(uLm, p/(2.*uHalf) + .5); return a*a; }'}
vec3 lampAt(vec2 p){ vec4 a = lmAt(p); return a.rgb*2.6 + vec3(1.,.42,.12)*a.a*2.8*uFire; }
float h21(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x+p.y)*p.x*37.); } float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }
// what a shiny surface shows: the night sky, black roofs, and the lamps down in the street
vec3 around(vec3 p, vec3 Q){ float sky = smoothstep(.12, .3, Q.y + (vn(vec2(atan(Q.x, Q.z)*9., 1.)) - .5)*.16); vec3 c = mix(vec3(.018,.014,.022), mix(vec3(.42,.17,.2), vec3(.1,.08,.17), smoothstep(.1, .75, Q.y)), sky);
  c += vec3(1.,.5,.4)*pow(max(dot(Q, MOON), 0.), 90.)*2.2; float low = 1. - smoothstep(-.1, .35, Q.y); if (low > 0.) { float d = clamp((p.y + .4)/max(-Q.y, .16), 2., 9.); c += lampAt(p.xz + Q.xz*d)*low*.3; } return c; }
// from which side the lamplight comes: the light map is brighter there
float lum1(vec3 c){ return dot(c, vec3(.4,.45,.15)); }
float lampSide(vec2 p, vec2 d){ float a = lum1(lampAt(p + d)), b = lum1(lampAt(p - d)); return (a - b)/(a + b + .03); }`;
function cityShader(sh, ground) {
  Object.assign(sh.uniforms, { uLm: U.lm, uHalf: U.half, uFire: U.fire, uWet: U.wet, uT: U.t });
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP; varying vec3 vWN;' + (ground ? '\nattribute vec2 aU; attribute vec4 aC, aS; varying vec2 vTx; varying vec4 vC; flat varying vec4 vS;' : ''));
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + GL_LM + (ground ? '\nvarying vec2 vTx; varying vec4 vC; flat varying vec4 vS;' : ''));
}
/* A window: glass in the picture (fourth channel of the relief) opens into a room. The room is a box; the ray from the eye is followed to
   its walls and looks up a picture of the furnished room, taken from the middle of the window. In between hang curtains. */
/* Comic: the pictures are flat colours, the lines between them are not in the colour but kept as a distance (fourth channel, 1 on the line, 0 four points
   away). So a line stays thin and clean from near, one screen point wide from afar, and fades before it turns into a grey mush. */
const GL_INK = `const vec3 INK = vec3(.004,.003,.006);
float inkF(float a, float f){ float d = (1. - a)*4., hw = max(.8, f*.34); f += .12; return clamp((min(hw, d + .5*f) - max(-hw, d - .5*f))/f, 0., 1.)*smoothstep(.02, .14, a)*(1. - smoothstep(2.4, 6.5, f)); }
float inkAt(float a, vec2 fw){ return inkF(a, clamp(fwidth(a)*4., min(fw.x, fw.y), max(fw.x, fw.y))); }`;
const GL_WIN = () => `#define SIZE ${SZ}
vec4 tileAt(float layer, vec2 q, float k){ q = clamp(q, .006, .994); return vec4(vec2(mod(k, 2.), floor(k*.5))*.5 + q*.5, layer, 0.); }
uniform vec4 uOpen[${SHEET.win}]; uniform float uRoom, uShopRoom, uCurt, uCrack, uRooms; float foot;
vec4 tap(float layer, vec2 q, float k, float s){ return textureLod(uSheet, tileAt(layer, q, k).xyz, log2(foot*s)); }
vec4 tapX(float layer, vec2 q, float k, float s){ return textureLod(uAux, tileAt(layer, q, k).xyz, log2(foot*s*.5)); }
void window(vec3 N, vec3 T, vec3 V, vec4 tx, vec4 ax, vec3 L, inout vec3 base, out vec3 emit, out float shine){
  float lay = vS.x, st = vS.y, rn = vS.z/255., kind = mod(st, 4.), cur = floor(st/4.); vec4 op = uOpen[int(lay + .5)]; bool shop = lay > 6.5 && lay < 11.5; float H = shop ? 3.66 : 3.2;
  vec2 p = vec2(vTx.x*3., (1. - vTx.y)*H); vec3 v = vec3(dot(V, T), V.y, max(-dot(V, N), .05)); float lit = kind > .5 && kind < 1.5 ? 1. : 0., open = 0.; shine = 1.; emit = vec3(0.);
  vec3 lamp = mix(vec3(1.,.80,.55), vec3(.95,.92,.80), step(.72, fract(rn*7.3))), room = vec3(0.);
  if (kind > 1.5 && kind < 2.5) { vec2 w = op.zw - op.xy, q = (p - op.xy)/w; float k = floor(fract(rn*5.7)*4.), s = 768./w.x*float(SIZE)/512.; vec4 c = tap(uCrack, q, k, s); open = step(.5, tapX(uCrack, q, k, s).a); ${COMIC ? 'base = mix(mix(base, c.rgb, 1. - open), INK, inkF(c.a, foot*768./w.x)); }' : 'base = mix(base, c.rgb, .55*(1. - open)); shine = 1. - open; }'}
  #ifdef ROOMS
  { float D = shop ? 4. : 3.4, K = shop ? 5. : 7.; vec2 q = p; if (!shop && fract(rn*3.1) > .5) { q.x = 3. - q.x; v.x = -v.x; } vec2 lo = vec2(0., shop ? .1 : 0.), hi = vec2(3., shop ? 3.2 : 3.); vec2 tt = (mix(lo, hi, step(0., v.xy)) - q)/(sign(v.xy + 1e-5)*max(abs(v.xy), 1e-4)); float t = min(min(tt.x, tt.y), D/v.z); vec3 h = vec3(q, 0.) + v*max(t, 0.); vec2 c = (lo + hi)*.5, s = (h.xy - c)*K/(K + h.z)/(hi - lo) + .5; s.y = 1. - s.y;
    ${COMIC ? 'vec4 rc; ' : ''}if (shop) ${COMIC ? 'rc' : 'room'} = textureLod(uSheet, vec3(clamp(s, .004, .996), uShopRoom + lay - 7.), log2(foot*float(SIZE)*.8))${COMIC ? '' : '.rgb'}; else { float id = floor(fract(rn*11.9)*uRooms); ${COMIC ? 'rc' : 'room'} = tap(uRoom + floor(id*.25), s, mod(id, 4.), float(SIZE)*.42)${COMIC ? '' : '.rgb'}; }${COMIC ? ' room = mix(rc.rgb, INK, inkF(rc.a, foot*512.*(shop ? .8 : .42))); }' : ' }'}
  #else
  room = vec3(.22,.17,.12);
  #endif
  emit = room*(lit > .5 ? lamp*${COMIC ? '1.7' : '2.5'} : ${COMIC ? 'vec3(.10,.11,.19)' : 'vec3(.052,.056,.085)'} + L*.05);${COMIC ? ' if (lit < .5) emit += base*.55; else emit = mix(emit, vec3(1.,.95,.8), step(.05, base.b)*.10);' : ''}
  if (cur > .5) { vec2 q = (p + v.xy/v.z*.10 - op.xy)/(op.zw - op.xy); if (q.x > 0. && q.x < 1.) { vec2 w = vec2(q.x, 1. - q.y); float s = 768./(op.z - op.x)*float(SIZE)/512.; vec4 c4 = tap(uCurt, w, cur - 1., s); vec3 cc = c4.rgb; float a = ${COMIC ? 'step(tapX(uCurt, w, cur - 1., s).a, .5)' : '1. - tapX(uCurt, w, cur - 1., s).a'}; vec3 dye = mix(vec3(1.), mix(vec3(1.,.45,.38), vec3(.55,.75,.62), step(.5, fract(rn*9.7))), step(.35, fract(rn*4.3))); cc *= dye; emit = mix(emit, cc*(lit > .5 ? lamp*(.95 - .4*q.y) : L*.42 + vec3(${COMIC ? '.16,.16,.25' : '.020,.020,.030'})), a);${COMIC ? ' emit = mix(emit, INK, inkF(c4.a, foot*768./(op.z - op.x)));' : ''} } }
  ${COMIC ? 'base = mix(base*(lit > .5 ? .15 : .8), vec3(0.), open);' : 'emit = mix(emit, emit*.72, 1. - open); base = mix(base*.55, vec3(0.), open);'}
}`;
function cityMat(cut) {
  const m = new THREE.MeshLambertMaterial({ side: cut ? THREE.DoubleSide : THREE.FrontSide, shadowSide: THREE.FrontSide });
  m.onBeforeCompile = sh => {
    cityShader(sh, true); Object.assign(sh.uniforms, { uSheet: { value: cut ? SHEET.cut : SHEET.tex }, uAux: { value: SHEET.aux }, uOpen: { value: OPENS() }, uRoom: { value: LAYER('rooms0') }, uShopRoom: { value: LAYER('room_shop') }, uCurt: { value: LAYER('curtains') }, uCrack: { value: LAYER('cracks') }, uRooms: { value: SHEET.rooms || 4 } });
    sh.vertexShader = sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvWP = (modelMatrix*vec4(position, 1.)).xyz; vWN = normal; vTx = aU*8.000854; vC = aC; vS = aS;');
    sh.fragmentShader = sh.fragmentShader.replace('void main() {', `uniform sampler2DArray uSheet, uAux;\n${cut ? '' : '#define ROOMS\n' + (COMIC ? GL_INK + '\n' : '') + GL_WIN()}\nvoid main() {`).replace('#include <map_fragment>', cut ? `vec4 tx = texture(uSheet, vec3(vTx, vS.x)); vec2 fw = fwidth(vTx)*${SZ.toFixed(1)}; if (tx.a*(1. + .28*max(0., log2(max(fw.x, fw.y)))) < .42) discard; diffuseColor.rgb = tx.rgb*vC.rgb; vec3 N0 = normalize(vWN)*(gl_FrontFacing ? 1. : -1.), nW = N0; bool wallN = abs(N0.y) < .7;` : `
      vec4 tx = texture(uSheet, vec3(vTx, vS.x)), ax = ${COMIC ? `vS.x > ${(SHEET.win - .5).toFixed(1)} && vC.a < .002 ? vec4(.502,.502,0.,0.) : ` : ''}texture(uAux, vec3(vTx, vS.x)); if (vS.y == 4. && vS.x > ${(SHEET.win - .5).toFixed(1)}) ax.r = 1.004 - ax.r; vec2 fw = fwidth(vTx); foot = max(max(fw.x, fw.y), 1e-5); vec3 N0 = normalize(vWN), nW = N0; bool wallN = abs(N0.y) < .7; vec3 T = wallN ? normalize(vec3(N0.z, 0., -N0.x)) : vec3(1.,0.,0.), Bt = cross(N0, T); float flatN = vS.w > 127. ? 0. : 1.;
      float rel = uWet > .5 ? 1. - smoothstep(.008, .014, foot) : 0.; // the relief fades where it is too small to be seen
      if (rel > 0.) { vec2 q = (ax.rg - .502)*2.*flatN*rel; nW = normalize(T*q.x*1.15 + Bt*q.y*1.15 + N0*sqrt(max(1. - dot(q, q), .1))); }
      diffuseColor.rgb = tx.rgb*vC.rgb;${COMIC ? ' float ik = inkAt(tx.a, fw*512.); tx.rgb = mix(tx.rgb, INK, ik); diffuseColor.rgb = tx.rgb*vC.rgb;' : ''} if (wallN && uWet > .5) { float w = vn(vec2(vWP.x + vWP.z, vWP.y*.7)*.31); diffuseColor.rgb *= mix(.66, 1.16, w); }
      vec3 V = normalize(vWP - cameraPosition), L0 = lampAt(vWP.xz + N0.xz*.9), emitW = vec3(0.); float glassW = vS.x < ${SHEET.win.toFixed(1)} ? smoothstep(.35, .65, ax.a)*flatN : 0., shineW = 0.;
      if (glassW > .01) { vec3 b = diffuseColor.rgb; window(N0, T, V, tx, ax, L0, b, emitW, shineW); diffuseColor.rgb = mix(diffuseColor.rgb, b, glassW); emitW *= glassW${COMIC ? '*(1. - ik)' : ''}; }`)
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal = normalize((viewMatrix*vec4(nW, 0.)).xyz);').replace('#include <opaque_fragment>', cut ? `
      { vec3 L = lampAt(vWP.xz + N0.xz*.9); float up = mix(.55, 1., clamp(1. - abs(vWP.y - 2.5)/9., 0., 1.))*exp(-max(vWP.y - 4., 0.)*.16); outgoingLight += diffuseColor.rgb*L*up; }
      #include <opaque_fragment>${COMIC ? '\n gl_FragColor.a = .3; // leaves and wires: hardly any outline, see INKPASS' : ''}` : `
      { vec3 L = L0; float up = mix(.55, 1., clamp(1. - abs(vWP.y - 2.5)/9., 0., 1.))*exp(-max(vWP.y - 4., 0.)*.16);
        if (rel > 0.) { vec3 D; if (wallN) { float s = lampSide(vWP.xz + N0.xz*.9, T.xz*1.5); D = normalize(T*clamp(s*1.6, -1.1, 1.1) + vec3(0., clamp((5.6 - vWP.y)*.28, -.85, .85), 0.) + N0*.72); } else D = normalize(vec3(lampSide(vWP.xz, vec2(1.7, 0.))*1.5, .62, lampSide(vWP.xz, vec2(0., 1.7))*1.5)); L *= mix(1., clamp(1. + dot(nW - N0, D)/max(dot(N0, D), .35), 0., 2.2), rel); }
        outgoingLight += diffuseColor.rgb*L*up*(1. - glassW*.7);
        outgoingLight += tx.rgb*vC.rgb*vC.a*2.6*(vS.x < ${SHEET.win.toFixed(1)} ? 0. : ax.a);
        float sm = glassW > .01 ? shineW : ax.b*ax.b*.55; outgoingLight += emitW;
        if (sm > (uWet > .9 ? .04 : .6) && uWet > .5 && (rel > 0. || glassW > .01 || !wallN)) { vec3 g = normalize(mix(nW, N0 + (vec3(vn(vWP.xy*.9), vn(vWP.yz*.9 + 7.), vn(vWP.zx*.9 + 3.)) - .5)*.07, glassW)), Q = reflect(V, g); float fr = mix(.035, .07, glassW) + .85*pow(1. - max(dot(-V, g), 0.), 4.); outgoingLight = mix(outgoingLight, around(vWP, Q)*1.5, fr*sm); }
        if (uWet > .5 && vWN.y > .9 && vWP.y < .6) { // wet ground: the lamps and the moon shine back from the puddles
          vec3 Q = reflect(V, vec3(0.,1.,0.)); float n = vn(vWP.xz*.23), pud = smoothstep(.5, .68, n), rough = vn(vWP.xz*3.1) - .5;
          vec2 at = vWP.xz + Q.xz/max(Q.y, .12)*4.6 + rough*1.6*(1. - pud*.7) + (nW.xz)*2.5*(1. - pud); float fr = .06 + .8*pow(1. - max(-V.y, 0.), 4.);
          vec3 l2 = lampAt(at); outgoingLight = mix(outgoingLight, outgoingLight*.55, pud*.6) + (l2*l2*.55 + vec3(.05,.03,.055) + vec3(1.,.36,.26)*pow(max(dot(Q, MOON), 0.), 40.)*.5)*fr*(.22 + pud*1.3); } }
      #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'city' + (cut ? 1 : 0);
  return m;
}
// where the glass of every window layer lies inside its bay (metres): for curtains and broken panes
const OPENS = () => { const o = Array.from({ length: SHEET.win }, () => new THREE.Vector4(0, 0, 3, 3.2)); [['win0', .98, .84, 2.02, 2.66], ['win1', 1, .84, 2, 2.38], ['win2', 1.03, .84, 1.97, 2.36], ['win3', .5, .88, 2.5, 2.52], ['win4', .94, 1.16, 2.06, 2.38], ['win5', .93, .8, 2.07, 2.9], ['tower', .3, 1, 2.7, 3], ['shop', .2, .72, 2.8, 2.7], ['shopB', .2, .72, 2.8, 2.7], ['shopC', .2, .72, 2.8, 2.7], ['shopD', .2, .72, 2.8, 2.7], ['shoplit', .2, .72, 2.8, 2.7]].forEach(([k, ...v]) => { if (SHEET.L[k] < SHEET.win) o[SHEET.L[k]].set(...v); }); return o; };
let matCity, matCut; // made as soon as the picture stack is there
