# desert and mushroom worlds in anime style; runs inside patch.py (s, rep)
def cut(a,b,new,inc=False):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j+(len(b) if inc else 0):]
# --- light and colour for all worlds
rep("CTF ? THREE.LinearToneMapping : THREE.ACESFilmicToneMapping; // plain, bright colours in the forest","THREE.LinearToneMapping; // plain, bright colours")
rep("(CTF ? 'smoothstep(.36, .64, shadow)' : 'shadow')","'smoothstep(.36, .64, shadow)'")
rep("(CTF ? '.2' : '.55')","(SHROOM ? '.3' : '.2')")
rep("the forest is drawn like an anime film","everything is drawn like an anime film")
rep("if (CTF) {\n  const C = THREE.ShaderChunk","{\n  const C = THREE.ShaderChunk")
rep("const INK = CTF && inkMat();","const INK = SHROOM ? inkMat(.0036, '#150c40') : DESERT ? inkMat(.0036, '#3a1a30') : inkMat();")
rep("const BIKE_INK = CTF && inkMat","const BIKE_INK = inkMat")
rep("specular: CTF ? '#333333' : '#777777', envMap: CTF ? null : texMirror,","specular: '#333333', envMap: null,")
rep("  if (CTF) body.add(new THREE.Mesh(mergeGeos(","  body.add(new THREE.Mesh(mergeGeos(")
rep("SHROOM ? '#0f5c80' : DESERT ? '#7d8fa8' : '#93cdb9'","SHROOM ? '#1c78a4' : DESERT ? '#e6a88c' : '#93cdb9'")
rep("SHROOM ? '#0b0a38' : DESERT ? '#050a1d' : '#f0f7c4'","SHROOM ? '#1d1560' : DESERT ? '#2b2f78' : '#f0f7c4'")
rep("new THREE.HemisphereLight('#4aa8d8', '#4a2a78', 1.15)","new THREE.HemisphereLight('#8fc8ff', '#7a5ad0', 1.7)")
rep("new THREE.HemisphereLight('#5d7cc0', '#8a5d3a', 1.0)","new THREE.HemisphereLight('#a9a8f0', '#c98a78', 1.75)")
rep("SHROOM ? '#8fdcff' : DESERT ? '#ffd39c'","SHROOM ? '#b8e4ff' : DESERT ? '#ffe2b0'"); rep("SHROOM ? 1.15 : DESERT ? 3.0 : 2.5","SHROOM ? 1.5 : DESERT ? 2.5 : 2.5")
# --- skies
STEP="    float st(float e, float v){ float w = max(fwidth(v), .0015); return smoothstep(e - w, e + w, v); }\n    float star(vec3 d, float n, float lim){ vec3 q = d*n, i = floor(q); float r = h1(i); vec3 f = abs(fract(q) - .5); float l = length(f); return step(lim, r)*st(.62, 1. - l*(1.6 - .8*h1(i + 3.))); }\n"
cut("    void main(){\n      vec3 d = normalize(vP); float h = clamp(d.y, 0., 1.);\n      vec3 c = mix(mid, top, pow(h, .42));","    }`;",STEP+r'''    // evening in the desert: the sky in flat bands, long clouds, far table mountains
    float mesa(float az, float n, float k){ float x = az/6.28318*n, i = floor(x), f = fract(x) - .5, r = h1(vec3(i - n*floor(i/n), k, 7.)), a = h1(vec3(i - n*floor(i/n), k, 9.)); float w = .16 + .26*r; return (.02 + .075*a)*(1. - smoothstep(w, w + .07, abs(f)))*step(.25, r) + (.02 + .02*a)*(1. - smoothstep(w*.4, w*.4 + .04, abs(f + .1)))*step(.5, a); }
    void main(){
      vec3 d = normalize(vP); float h = d.y, az = atan(d.x, d.z), wv = .012*sin(az*3.) + .006*sin(az*7. + 1.);
      vec3 rose = vec3(.62, .22, .34), vio = vec3(.26, .13, .42);
      vec3 c = mix(mid, mix(mid, rose, .5), st(.1, h + wv)); c = mix(c, rose, st(.17, h - wv)); c = mix(c, mix(rose, vio, .6), st(.25, h + wv)); c = mix(c, vio, st(.34, h - wv)); c = mix(c, mix(vio, top, .55), st(.46, h + wv)); c = mix(c, top, st(.6, h - wv));
      float s = max(dot(d, sun), 0.); c += vec3(1., .62, .3)*(st(.955, s)*.07 + st(.982, s)*.12); c = mix(c, vec3(1., .93, .74), st(.9955, s));
      vec3 bn = normalize(vec3(.55, .42, .72)); float band = exp(-pow(dot(d, bn)*4.2, 2.)), cl = band*(n3(d*5.)*.65 + n3(d*13.)*.35);
      c += vec3(.16, .12, .24)*(st(.4, cl) + st(.54, cl))*smoothstep(.3, .5, h)*(1. - smoothstep(.6, .9, s));
      c = mix(c, vec3(1., .95, .85), min(1., star(d, 95., .988) + star(d, 210., .985)*.6)*smoothstep(.24, .42, h));
      for (int i = 0; i < 2; i++) { float k = float(i), y = .15 + .13*k; float cd = n3(vec3(d.x*3.2, h*26. + k*9., d.z*3.2))*.7 + n3(vec3(d.x*9., h*44., d.z*9. + k))*.3 - abs(h - y)*5.5; c = mix(c, mix(vec3(.95, .55, .45), vec3(.5, .24, .5), k), st(.5, cd)*.75); c = mix(c, mix(vec3(1., .8, .6), vec3(.78, .4, .55), k), st(.5, cd - .1 + (h - y)*1.4)*.75); }
      c = mix(c, mix(mid, vec3(.5, .2, .36), .38), st(0., mesa(az + 1.3, 15., 1.)*1.25 + .015 - h)); c = mix(c, mix(mid, vec3(.45, .16, .28), .6), st(0., mesa(az, 11., 2.) - h));
      c = mix(mid, c, smoothstep(-.03, .035, h));
      gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
''')
cut("    void main(){\n      vec3 d = normalize(vP); float h = clamp(d.y, 0., 1.);\n      vec3 c = mix(mid, top, pow(h, .5));","      // giants on the horizon",r'''    void main(){
      vec3 d = normalize(vP); float h = clamp(d.y, 0., 1.), az = atan(d.x, d.z), wv = .014*sin(az*3.) + .007*sin(az*8. + 1.);
      vec3 c = mix(mid, top, .22*st(.13, h + wv) + .22*st(.24, h - wv) + .22*st(.37, h + wv) + .2*st(.52, h - wv) + .14*st(.7, h));
      // painted clouds in two tones
      float cl = n3(d*vec3(2.6, 6., 2.6) + 2.)*.62 + n3(d*vec3(7., 14., 7.))*.28 + n3(d*17.)*.1, hi = smoothstep(.04, .2, h); vec3 cc = mix(vec3(.12, .42, .62), vec3(.42, .2, .62), st(.5, n3(d*1.7 + 5.)));
      c = mix(c, cc, st(.56, cl)*.4*hi); c = mix(c, cc*1.45, st(.64, cl)*.45*hi);
      // northern lights as flat ribbons
      if (uQ < .5) for (int i = 0; i < 2; i++) { float k = float(i), y0 = .34 + .17*k + .07*sin(az*(2. + k) + uT*.05 + k*2.) + .025*sin(az*7. - uT*.08 + k), y = h - y0, on = smoothstep(-.2, .5, sin(az + k*2.1 + .6));
        vec3 a = k < 1. ? vec3(.2, 1., .75) : vec3(1., .45, .85); float tall = .1 + .05*n3(vec3(az*14. + k*9., uT*.1, k)); c = mix(c, a, st(0., y)*(1. - st(tall, y))*.2*on); c = mix(c, a, st(0., y)*(1. - st(tall*.42, y))*.28*on); }
      vec3 sc = vec3(1., .97, .88); float tw = .7 + .3*sin(uT*1.5 + d.x*40.); c = mix(c, sc, min(1., star(d, 90., .988) + star(d, 190., .986)*.6*tw)*smoothstep(.12, .35, h));
      // two moons, each in two tones with a few flat craters
      vec3 m1 = normalize(vec3(-.55, .46, .7)), m2 = normalize(vec3(.8, .34, -.35)); float e1 = dot(d, m1), e2 = dot(d, m2);
      c += vec3(1., .55, .75)*(st(.976, e1)*.04 + st(.983, e1)*.05) + vec3(.4, 1., .9)*(st(.992, e2)*.07 + st(.995, e2)*.08);
      if (e1 > .985) { float l = dot(d - m1*e1, vec3(.55, .75, -.2)); vec3 q = mix(vec3(.42, .16, .4), vec3(.62, .27, .42), st(-.035, l)); q = mix(q, vec3(.78, .45, .46), st(.06, l)); q *= 1. - .16*st(.6, n3(d*24.)); c = mix(c, q, st(.989, e1)); }
      if (e2 > .995) { vec3 q = mix(vec3(.14, .4, .46), vec3(.42, .72, .66), st(-.01, dot(d - m2*e2, vec3(-.3, .8, .4)))); q *= 1. - .14*st(.6, n3(d*50.)); c = mix(c, q, st(.9973, e2)); }
''')
rep("vec2 p = vec2(az, d.y); vec3 mist = mid*1.12;","vec2 p = vec2(az, d.y); vec3 mist = mid;")
rep("c = mix(mist*.62, mist*.36, smoothstep(0., t, y)); c = mix(c, mist*.4 + col*.12, cap); c += col*gill*(.2 + .16*(1. - min(1., abs(x)/w))); c += col*stem*.07*smoothstep(rim*.4, rim, y); ","c = mist*.72; c = mix(c, mist*.62 + col*.1 + col*.09*st(.35, (y - rim)/(w*.42) - x/w*.5), cap); c = mix(c, mist*.7 + col*.28, gill); ")
# the forest's sky starts with the same functions: its own st() goes
rep("    float st(float e, float v){ float w = max(fwidth(v), .003); return smoothstep(e - w, e + w, v); }\n","")
# --- painted pictures
rep("  if (CTF) { // drawn with few, broad leaves in two greens","  { // drawn with few, broad leaves in two greens")
cut("const texSand = canvasTex(512, 512","const texRock = canvasTex(","")
cut("const texRock = canvasTex(256, 256","const texShrub = canvasTex(",r'''const texRock = canvasTex(512, 512, (g, w, h) => { // painted sandstone: broad flat layers, a few cracks
  const wave = (y, a, p) => { const P = []; for (let x = 0; x <= w; x += 8) P.push([x, y + a * Math.sin(x / w * 6.2832 * 2 + p) + a * .6 * Math.sin(x / w * 6.2832 * 5 + p * 2)]); return P; };
  g.fillStyle = '#e9d3b4'; g.fillRect(0, 0, w, h);
  for (let k = 0; k < 9; k++) { const y = (k + .5) * h / 9, p = R() * 6, t = 9 + R() * 17, A = wave(y, 5, p), B = wave(y + t, 6, p + .5); g.fillStyle = ['#d3a583', '#fbeccd', '#c08d72'][k % 3]; g.beginPath(); for (const [x, v] of A) g.lineTo(x, v); for (const [x, v] of B.reverse()) g.lineTo(x, v); g.fill(); }
  g.strokeStyle = '#8f5a50'; g.lineCap = 'round'; for (let k = 0; k < 15; k++) { let x = 20 + R() * (w - 40), y = R() * h * .9; g.lineWidth = 3 + R() * 2; g.beginPath(); g.moveTo(x, y); for (let i = 0; i < 3; i++) { x += (R() - .5) * 26; y += 12 + R() * 20; g.lineTo(x, y); } g.stroke(); }
}, { repeat: true });
''')
cut("const texShrub = canvasTex(256, 256","// ---------------------------------------------------------------- alien sky",r'''const texShrub = canvasTex(512, 512, (g, w, h) => { // a round desert bush: spiky leaves in three flat tones
  const leaf = (a, l, q, col) => { g.save(); g.translate(w / 2, h - 6); g.rotate(a); g.fillStyle = col; g.beginPath(); g.moveTo(-q * .4, 0); g.quadraticCurveTo(-q, -l * .5, 0, -l); g.quadraticCurveTo(q, -l * .5, q * .4, 0); g.fill(); g.restore(); };
  for (const [n, l, q, col] of [[13, 400, 34, '#4d6a58'], [11, 330, 30, '#7d9a62'], [8, 240, 23, '#b9c777']]) for (let k = 0; k < n; k++) { const a = ((k + .5) / n - .5) * 2.5; leaf(a + (R() - .5) * .08, l * (1 - Math.abs(a) * .22) * (.88 + R() * .2), q, col); }
});

''')
rep("foliageMat(texShrub, '#140e08')","foliageMat(texShrub, '#3a4a34')")
# planet, ring, moons
cut("  const planetTex = canvasTex(512, 256","  const ringTex",r'''  const planetTex = canvasTex(512, 256, (g, w, h) => { // flat bands with wavy edges and one big storm
    g.fillStyle = '#5f8fe0'; g.fillRect(0, 0, w, h);
    [['#8fbcf4', 0, 34], ['#4672c8', 52, 22], ['#bfe0ff', 84, 16], ['#7aa8ee', 112, 26], ['#3a5fb4', 150, 24], ['#a4ccfa', 184, 14], ['#4672c8', 208, 48]].forEach(([c, y, t], k) => { g.fillStyle = c; g.beginPath(); for (let x = 0; x <= w; x += 8) g.lineTo(x, y ? y + 4 * Math.sin(x / w * 6.2832 * (3 + k % 3) + k) : -2); for (let x = w; x >= 0; x -= 8) g.lineTo(x, y + t + 4 * Math.sin(x / w * 6.2832 * (4 - k % 2) + k * 2)); g.fill(); });
    for (const x of [130, 390]) for (const [q, c] of [[1, '#e8f4ff'], [.68, '#8fbcf4'], [.36, '#e8f4ff']]) { g.fillStyle = c; g.beginPath(); g.ellipse(x, 140, 34 * q, 15 * q, 0, 0, 7); g.fill(); }
  });
''')
cut("      const a = (.25 + .6 * Math.pow(Math.sin(t * Math.PI), .6))","      g.lineWidth = 1.5;","      const a = t < .04 || (t > .6 && t < .66) || t > .97 ? 0 : [.85, .55, .95, .7, .4, .9, .75, .5][Math.min(7, t * 8 | 0)];\n      g.strokeStyle = `rgba(${['255,226,196', '244,184,168', '255,240,214'][(t * 8 | 0) % 3]},${a})`;\n")
rep("for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(80,95,110,${.1 + R() * .25})`; g.beginPath(); g.arc(R() * w, R() * h, 1 + R() * 5, 0, 7); g.fill(); }","for (let i = 0; i < 16; i++) { g.fillStyle = '#93a2bc'; g.beginPath(); g.arc(R() * w, R() * h, 2 + R() * 6, 0, 7); g.fill(); }")
rep("emissive: new THREE.Color('#1c3458')","emissive: new THREE.Color('#2a2a6a')"); rep("new THREE.AmbientLight('#8090b0', .5)","new THREE.AmbientLight('#a0a0e8', 1.1)")
# --- ground
rep("new THREE.MeshLambertMaterial({ map: DESERT ? texSand : texGround, vertexColors: true }); if (SHROOM)","new THREE.MeshLambertMaterial({ map: CTF ? texGround : null, vertexColors: true }); if (DESERT) sandy(m); if (SHROOM)")
rep("  if (DESERT) texSand.repeat.set(size / 6, size / 6);\n","")
cut("        tmp.copy(cSand).lerp(cLight,","        continue;",'''        col.set([clamp((HALF_W + 1.5 - d) / 4 + .5, 0, 1), fbm(x / 40, z / 40, 3), n], i * 3); // not a colour: how much road, and two slow patterns for the shader
''')
rep("// a pool of coloured light on the ground (mushroom world)",r'''// Painted sand: three flat tones with soft shapes, wind lines in some places, the road a little redder. Its colour attribute carries patterns.
function sandy(mat) {
  mat.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvMW = position;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vMW;\n' + GLSL_NOISE + '\n' + GLSL_STEP).replace('#include <color_fragment>', `
{ vec2 p = vMW.xz; float a = sn2(p*.055)*.55 + sn2(p*.13 + 5.)*.3 + vColor.g*.3, far = length(vViewPosition), warp = sn2(p*.09)*7. + sn2(p*.3)*1.2;
  vec3 c = mix(vec3(.72, .37, .2), vec3(.86, .5, .27), step2(.46, a)); c = mix(c, vec3(.97, .66, .38), step2(.66, a));
  float road = step2(.5, vColor.r + (sn2(p*.35) - .5)*.35); c = mix(c, mix(vec3(.62, .28, .17), vec3(.7, .34, .2), step2(.5, a)), road*.85);
  float ln = abs(fract((p.x*.55 + p.y*.8 + warp)*.42) - .5), on = smoothstep(.42, .62, sn2(p*.05 + 9.) + .12*sn2(p*.8))*(1. - road)*(1. - smoothstep(35., 80., far));
  c = mix(c, c*vec3(.8, .7, .72), (1. - step2(.045*on, ln))*step(.02, on)); diffuseColor.rgb = c; }`);
  };
  mat.customProgramCacheKey = () => 'sandy';
}
// a pool of coloured light on the ground (mushroom world)''')
# --- the glowing things
i=s.index("function glowing(mat, kind, look = {}) {"); s=s[:i]+"const GLSL_STEP = 'float step2(float e, float v){ float w = max(fwidth(v)*.8, .002); return smoothstep(e - w, e + w, v); }\\nvec3 flat3(vec3 g){ float l = max(g.r, max(g.g, g.b)), q = .22*step2(.1, l) + .24*step2(.3, l) + .26*step2(.56, l) + .24*step2(.95, l); return g/max(l, .001)*q; }'; // hard edges without jaggies; light in four flat steps\n"+s[i:]
rep("uniform float uOwn; uniform float uQ;\n${GLSL_NOISE}`)","uniform float uOwn; uniform float uQ;\n${GLSL_NOISE}\n${GLSL_STEP}`)")
cut("float dn = sn2(vObj.xz*.9), fine = sn2(vObj.xz*4.);","` : `",r'''vec2 p = vObj.xz; float a = sn2(p*.07)*.6 + sn2(p*.19 + 3.)*.4, wob = sn2(p*.55)*.16 - .08; a = mix(a, .5, smoothstep(50., 170., length(vViewPosition))*.8);
float road = step2(7.2, 14.4 - vSurf.x + wob*4.);
// moss in three flat tones, light from the mushrooms as flat pools
diffuseColor.rgb *= .72 + .3*step2(.42, a) + .34*step2(.62, a);
float l = max(gl.r, max(gl.g, gl.b)); gl = flat3(gl*(1. + wob*2.5/max(l, .25)))*.62;
if (uQ < .5 && road < .99) { vec2 sp = dots(p*.5, .1); gl += (sp.y < .4 ? vec3(.3,1.,.85) : sp.y < .7 ? vec3(1.,.55,.85) : vec3(1.,.8,.4))*step(.45, sp.x)*.42*(1. - road)*step2(.6, sn2(p*.07 + 4.))*(1. - smoothstep(25., 50., length(vViewPosition))); }
// the road: a calm dark band with slow ribbons of light
vec2 q = p*.1 + .3*vec2(sn2(p*.14 + uT*.05), sn2(p*.14 + 9. - uT*.04)); float ve = vein(q);
vec3 rc = mix(vec3(.2,.7,1.), vec3(.75,.35,1.), step2(.5, sn2(p*.03 + 3.)));
diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.13,.1,.4)*(1. + .28*step2(.5, a)), road); gl = mix(gl, rc*(.2*step2(.45, ve) + .3*step2(.8, ve)), road);
''')
cut("float part = vSurf.z, pulse","`) + '\\ntotalEmissiveRadiance += gl'",r'''float part = vSurf.z, pulse = .92 + .08*sin(uT*1.1 + vSeed*3.); vec3 own = max(gl, vec3(0.)); float ol = max(own.r, max(own.g, own.b)); vec3 hue = own/max(ol, .001);
if (part < .5) { // stem: broad painted strips, a few threads of light
  float f = sn2(vec2(vSurf.x*13., vSurf.y*2.2 + vSeed)); diffuseColor.rgb *= .72 + .38*step2(.42, f) + .4*step2(.7, f); gl = hue*(.1 + .16*step2(.62, vSurf.y) + .2*step2(.86, vSurf.y));
  if (uQ < .5) gl += vc*step2(.72, vein(vec2(vSurf.x*5. + vSeed, vSurf.y*2.6 + .4*f)))*.32;
} else if (part < 1.5) { // cap from above: one clear colour, a lighter rim, big round dots
  float w = .03*sin(vSurf.x*6.2832*9. + vSeed); diffuseColor.rgb = mix(diffuseColor.rgb, hue*.6, .35); diffuseColor.rgb *= 1. + .3*step2(.62, vSurf.y + w); gl = hue*(.12 + .12*step2(.62, vSurf.y + w));
  vec2 cp = vec2(cos(vSurf.x*6.2832), sin(vSurf.x*6.2832))*vSurf.y; float d1 = dots(cp*4.2 + vSeed, .4).x; float dot1 = step2(.3, d1)*(1. - uOwn*.35); diffuseColor.rgb = mix(diffuseColor.rgb, spot*.5, dot1); gl = mix(gl, spot*.62, dot1);
  gl = mix(gl, rimc*.7, step2(.93, vSurf.y));
} else if (part < 2.5) { // gills: clear ribs, brightest around the stem
  float rib = step2(.5, .5 + .5*sin(vSurf.x*6.2832*(uOwn > .5 ? 16. : 26.))); gl = hue*(.42 + .2*rib + .16*(1. - step2(.45, vSurf.y)))*pulse; diffuseColor.rgb = hue*.25;
} else { gl = hue*min(ol, .8)*.85*pulse; diffuseColor.rgb = mix(diffuseColor.rgb, hue, .4)*.6; }
''')
# ink around the mushrooms: one closed skin over the cap and one around the stem
rep("function shroomTypes() {",r'''function mushroomInk(B, o, fine, ox = 0, oz = 0, size = 1, yaw = 0) {
  const ph = mulberry(o.seed)() * 0 + (r => (r(), r()))(mulberry(o.seed)) * 0 + mulberry(o.seed)() * 6, cy = Math.cos(yaw), sy = Math.sin(yaw), TAU = Math.PI * 2, none = () => ['#000000', '#000000', 0];
  const place = (x, y, z) => [ox + (x * cy + z * sy) * size, y * size, oz + (z * cy - x * sy) * size], bend = t => o.lean * (t * t * (3 - 2 * t)) + o.lean * .35 * Math.sin(t * Math.PI), tilt = o.lean * .9, cx = bend(1), wav = a => 1 + o.ruffle * Math.sin(a * 5 + ph) + o.ruffle * .6 * Math.sin(a * 9 + ph * 2);
  const cap = (r, y, a) => { const x = Math.cos(a) * r, z = Math.sin(a) * r; return place(cx + x, y - x * tilt, z); };
  B.sheet(fine ? 26 : 11, fine ? 8 : 6, (u, k) => { const a = u * TAU; if (k <= .5) { const v = k * 2, t = Math.sin(v * Math.PI / 2); return cap(o.R * t * (1 + (wav(a) - 1) * t), o.rim + o.H * Math.pow(Math.max(0, Math.cos(v * Math.PI / 2)), .85) + .012 * t, a); } const v = 2 - k * 2; return cap(lerp(o.stem * 1.2, o.R * .985, v) * (1 + (wav(a) - 1) * v), o.rim + o.hollow * (1 - Math.pow(v, 1.6)), a); }, none);
  B.sheet(fine ? 12 : 5, fine ? 7 : 3, (u, k) => { const a = u * TAU, v = 1 - k, r = o.stem * (1 + .8 * Math.pow(1 - v, 5) + .7 * Math.pow(v, 9)) * (fine ? 1.05 + .1 * Math.sin(a * 3 + v * 9) : 1); return place(bend(v) + Math.cos(a) * r, v * (o.rim + o.hollow), Math.sin(a) * r); }, none);
}
function shroomTypes() {''')
s=s.replace("mulberry(o.seed)() * 0 + (r => (r(), r()))(mulberry(o.seed)) * 0 + mulberry(o.seed)() * 6","mulberry(o.seed)() * 6")
rep("T[k] = { rad: L.stem * 1.25, look: L, near: [[a.build(), mat, 1, true]], far: [[b.build(), mat, 1, false]] };","const ia = new SurfaceBuilder(), ib = new SurfaceBuilder(); mushroomInk(ia, L, true); mushroomInk(ib, L, false);\n    T[k] = { rad: L.stem * 1.25, look: L, near: [[a.build(), mat, 1, true], [ia.build(), INK, 1, false]], far: [[b.build(), mat, 1, false], [ib.build(), INK, 1, false]] };")
rep("  const a = new SurfaceBuilder(), b = new SurfaceBuilder(), mat = make({ own: true });","  const a = new SurfaceBuilder(), b = new SurfaceBuilder(), ink = new SurfaceBuilder(), mat = make({ own: true });")
rep("addMushroom(a, o, true, x, z, s, y); if (i < 3)","addMushroom(a, o, true, x, z, s, y); mushroomInk(ink, o, false, x, z, s, y); if (i < 3)")
rep("near: [[a.build(), mat, 1, true]], far: [[b.build(), mat, 1, false]] };\n  return T;","near: [[a.build(), mat, 1, true], [ink.build(), INK, 1, false]], far: [[b.build(), mat, 1, false]] };\n  return T;")
rep("const m = new THREE.Mesh(B.build(), mat); m.scale.setScalar(H);","const IB = new SurfaceBuilder(); mushroomInk(IB, looks[k], true); const m = new THREE.Mesh(B.build(), mat); m.add(new THREE.Mesh(IB.build(), INK)); m.scale.setScalar(H);")
rep("im.frustumCulled = false; im.castShadow = true; scene.add(im);\n}","im.frustumCulled = false; im.castShadow = true; scene.add(im); { const o = new THREE.InstancedMesh(cg, INK, list.length); o.instanceMatrix = im.instanceMatrix; o.frustumCulled = false; scene.add(o); }\n}")
rep("totalEmissiveRadiance += diffuseColor.rgb*(.35 + .9*pow(1. - abs(dot(normalize(normal), normalize(vViewPosition))), 2.));","totalEmissiveRadiance += diffuseColor.rgb*.3;")
# fewer, broader ferns between the mushrooms
rep("    if (DESERT && R() < .7) continue;","    if (SHROOM && R() < .6) continue;\n    if (DESERT && R() < .7) continue;")
rep("totalEmissiveRadiance += diffuseColor.rgb * diffuseColor.rgb * .9;","totalEmissiveRadiance += diffuseColor.rgb * .3;")
# softer shine: plain colours need less of it
rep("halos.push([x, y + h * .6, z, h * 1.7, tint, .22]);","halos.push([x, y + h * .6, z, h * 1.7, tint, .1]);"); rep("new THREE.Color(T.look.halo), .3]);","new THREE.Color(T.look.halo), .13]);")
rep("vC = aGlow*instanceColor*f*(.35 + .3*k);","vC = aGlow*instanceColor*f*(.3 + .2*k);")
cut("  vec3 c = mix(vec3(.02,.16,.3), vec3(.05,.5,.62), w)","  float f = 1. - exp(","""  vec3 c = mix(vec3(.05,.3,.55), vec3(.1,.5,.72), smoothstep(.48, .52, w)); c = mix(c, vec3(.45,.9,.95), smoothstep(.2, .24, rings)*.7); c = mix(c, vec3(.75,1.,.95), smoothstep(.93, .945, r + n*.05));
  if (uQ < .5) { vec2 d = dots(vW*.8, .14); c = mix(c, vec3(.9,1.,1.), step(.5, d.x)*(.5 + .5*sin(uT*2. + d.y*40.))); }
""")
rep("mix(c*c*vec3(.2,.34,.4), fog1, f)","mix(c*c, fog1, f)")
# --- desert stones
rep("const g = CTF ? new THREE.SphereGeometry(1, 16, 11) : new THREE.IcosahedronGeometry(1, 1);","const g = CTF ? new THREE.SphereGeometry(1, 16, 11) : new THREE.SphereGeometry(1, 11, 7);"); rep("const s = CTF ? .7 + .6 * vnoise(p.getX(i) * 1.4 + p.getY(i) + 5, p.getZ(i) * 1.4 - p.getY(i) * .8 + 9) : .75 + R() * .45;","const s = .7 + .6 * vnoise(p.getX(i) * 1.4 + p.getY(i) + 5, p.getZ(i) * 1.4 - p.getY(i) * .8 + 9);")
rep("new THREE.MeshLambertMaterial({ vertexColors: !DESERT, color: DESERT ? '#e0c49a' : '#ffffff', emissive: SHROOM ? '#0a2230' : '#000000', map: DESERT ? texRock : texGround }), 1, true]]","new THREE.MeshLambertMaterial({ color: DESERT ? '#e8a880' : '#8a8ae0', map: DESERT ? texRock : null }), 1, true], ...(CTF ? [] : [[rockGeo, INK, 1, false]])]")
rep("    if (t < .04) r *= 1.25; // a little apron of sand at the bottom","    r *= 1 + .35 * Math.max(0, 1 - t / .09) ** 2; // a wider foot")
rep("cBase = new THREE.Color('#a86c3c'), cMid = new THREE.Color('#d6b27a'), cTop = new THREE.Color('#ead2a0')","cBase = new THREE.Color('#b8604a'), cMid = new THREE.Color('#e08a5c'), cTop = new THREE.Color('#f4b47c')")
rep("    c.multiplyScalar(.9 + .1 * Math.sin(t * 46 + ph));\n","")
rep("near: [[pinnacleGeo(seed, 16, 12), mat, 1, true]], far: [[pinnacleGeo(seed, 7, 4), mat, 1, false]] };","near: (g => [[g, mat, 1, true], [g, INK, 1, false]])(pinnacleGeo(seed, 20, 16)), far: (g => [[g, mat, 1, false], [g, INK, 1, false]])(pinnacleGeo(seed, 9, 7)) };")
rep("    const post = new THREE.Mesh(new THREE.CylinderGeometry(.28, .38, 7.5, 10), gateMatPost);\n    post.position.set(sd * (GATE_HALF + .4), 3.6, 0); post.castShadow = true; g.add(post);","    const post = new THREE.Mesh(new THREE.CylinderGeometry(.28, .38, 7.5, 14), gateMatPost);\n    post.position.set(sd * (GATE_HALF + .4), 3.6, 0); post.castShadow = true; g.add(post, inked(post));")
rep("const APP_VERSION = '23'","const APP_VERSION = '24'")
