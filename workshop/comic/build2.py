import subprocess
R='/home/user/wizard-repo'; s=subprocess.check_output(['git','-C',R,'show','9ef9a18:vampire.html']).decode()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
rep("const APP_VERSION = '15'","const APP_VERSION = '16'")
rep("const gfx = store.get('gfx', 'auto');","const gfx = store.get('gfx', 'auto'), COMIC = store.get('style', 'real') === 'comic'; // comic: flat light, few colours and ink lines, see INKPASS")
rep("const FOG = new THREE.Color('#2a1a2e')","""if (COMIC) { // light in flat steps, and pictures without their small details
  const C = THREE.ShaderChunk, NL = 'float dotNL = saturate( dot( geometryNormal, directLight.direction ) );';
  C.lights_lambert_pars_fragment = 'float celStep(float d){ float w = max(fwidth(d), .01); return smoothstep(.1 - w, .1 + w, d)*.7 + smoothstep(.6 - w, .6 + w, d)*.3; }\\n' + C.lights_lambert_pars_fragment.replace(NL, 'float dotNL = celStep(dot(geometryNormal, directLight.direction));');
  C.map_fragment = C.map_fragment.replace('texture2D( map, vMapUv )', 'flatMap(map, vMapUv)'); C.map_pars_fragment += `
#ifdef USE_MAP
vec4 flatMap(sampler2D m, vec2 u){ ${level > 2 ? 'return texture2D(m, u, 1.6);' : ''} vec4 a = texture2D(m, u, .8), b = texture2D(m, u, 3.4); float k = abs(dot(a.rgb - b.rgb, vec3(.33))); return vec4(mix(b.rgb, a.rgb, smoothstep(.03, .085, k)), a.a); }
#endif
`; }
const FOG = new THREE.Color('#2a1a2e')""")
rep("c = mix(c, mc, disc); c += vec3(.75,.16,.12)*(","${COMIC ? 'mc = mc*3. + vec3(.12,.02,.02);' : ''} c = mix(c, mc, disc); c += ${COMIC ? 'vec3(.17,.035,.03)' : 'vec3(.75,.16,.12)'}*(")
# walls without relief and stains
rep("if (uWet > .5) { vec3 T = wallN ?","if (${COMIC ? 'false' : 'uWet > .5'}) { vec3 T = wallN ?")
rep("vec4 tx = texture2D(map, vMapUv);","vec4 tx = texture2D(map, vMapUv${COMIC ? ', 1.6' : ''});",2)
# people: brighter; zombies with sick green skin, red blood and shining eyes
rep("function bodyMat(tex, bones, eye, capeCol, capeTint) {","function bodyMat(tex, bones, eye, capeCol, capeTint, dead) {")
rep("else diffuseColor.rgb *= .8 + .4*fract(vT.r*7.31); }`)","else diffuseColor.rgb *= .8 + .4*fract(vT.r*7.31);${COMIC && dead ? ` float bl = smoothstep(1.7, 2.6, tx.r/max(tx.g, .004))*smoothstep(1.5, 2.4, tx.r/max(tx.b, .004)); if (vMapUv.x > .5) diffuseColor.rgb = dot(diffuseColor.rgb, vec3(.34))*vec3(.82,1.3,.72); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.34,.006,.012), bl);` : ''} }`)")
rep("outgoingLight += uEye*glowE*1.9;","${COMIC ? 'if (!cape) outgoingLight *= 1.9;' : ''} outgoingLight += uEye*glowE*${COMIC && dead ? '5.' : '1.9'};")
rep("m.customProgramCacheKey = () => 'people'; const d","m.customProgramCacheKey = () => 'people' + (dead ? 1 : 0); const d")
rep("bodyMat(tx, bt, id[0] === 'z' ? '#4a4630' :","bodyMat(tx, bt, id[0] === 'z' ? COMIC ? '#e8c832' : '#4a4630' :"); rep("cp && cp.col, cp && cp.tint), at =","cp && cp.col, cp && cp.tint, id[0] === 'z'), at =")
rep("  renderer.clear(); renderer.render(skyScene, camera); renderer.render(scene, camera); fN++;","  const all = () => { renderer.clear(); renderer.render(skyScene, camera); renderer.render(scene, camera); }; if (COMIC) INKPASS.draw(all); else all(); fN++;")
i=s.index("/* ---------- each picture ---------- */"); s=s[:i]+open('post.js').read()+s[i:]
rep("seg('segS', soundOn ? 1 : 0,","seg('segY', COMIC ? 'comic' : 'real', v => { store.set('style', v); location.reload(); }); seg('segS', soundOn ? 1 : 0,")
rep('  <div class="row"><span>Sound</span><div class="seg" id="segS">','  <div class="row"><span>Style</span><div class="seg" id="segY"><button data-v="real">Realistic</button><button data-v="comic">Comic</button></div></div>\n  <div class="row"><span>Sound</span><div class="seg" id="segS">')
open(R+'/vampire.html','w').write(s)
