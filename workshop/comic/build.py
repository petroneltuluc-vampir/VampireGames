s=open('/home/user/wizard-repo/vampire.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
rep("/* ================= picture ================= */","const COMIC = /comic/.test(location.hash);\n/* ================= picture ================= */")
rep("const FOG = new THREE.Color('#2a1a2e')","""if (COMIC) { const C = THREE.ShaderChunk, NL = 'float dotNL = saturate( dot( geometryNormal, directLight.direction ) );'; if (!C.lights_lambert_pars_fragment.includes(NL)) throw new Error('chunk');
  C.lights_lambert_pars_fragment = 'float celStep(float d){ float w = max(fwidth(d), .01); return smoothstep(.1 - w, .1 + w, d)*.7 + smoothstep(.6 - w, .6 + w, d)*.3; }\\n' + C.lights_lambert_pars_fragment.replace(NL, 'float dotNL = celStep(dot(geometryNormal, directLight.direction));');
  C.map_fragment = C.map_fragment.replace('texture2D( map, vMapUv )', 'flatMap(map, vMapUv)'); C.map_pars_fragment += `
#ifdef USE_MAP
vec4 flatMap(sampler2D m, vec2 u){ vec4 a = texture2D(m, u, 1.), b = texture2D(m, u, 3.4); float k = abs(dot(a.rgb - b.rgb, vec3(.33))); return vec4(mix(b.rgb, a.rgb, smoothstep(.025, .075, k)), a.a); }
#endif
`; }
const FOG = new THREE.Color('#2a1a2e')""")
rep("vec4 tx = texture2D(map, vMapUv);","vec4 tx = texture2D(map, vMapUv${COMIC ? ', 1.9' : ''});",2)
rep("renderer.clear(); renderer.render(skyScene, camera); renderer.render(scene, camera); fN++;","const world = () => { renderer.clear(); renderer.render(skyScene, camera); renderer.render(scene, camera); }; if (COMIC) INKPASS.draw(world); else world(); fN++;")
rep("outgoingLight = mix(outgoingLight, vec3(1.2,.2,.2), vFl*.7); }`)" if False else "outgoingLight += uEye*glowE*1.9;","${COMIC ? 'if (!cape) outgoingLight *= 1.9;' : ''} outgoingLight += uEye*glowE*1.9;")
i=s.index("/* ---------- each picture ---------- */"); s=s[:i]+open('post.js').read()+s[i:]
s=s.replace("navigator.serviceWorker.register('sw.js')","Promise.resolve()")
open('vampire.html','w').write(s)
