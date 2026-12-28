# puts the new city into the game: base.html (published 1.105) + the new pieces -> repo/vampire.html
import re,sys; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/js/'; t=open(S+'base.html').read(); P={n:open(S+n+'.js').read() for n in('a_sheet','b_shader','c_builder','d_city','e_blocks')}
def cut(s,a,b): i=s.index(a); j=s.index(b,i); return s[:i],s[i:j],s[j:]
def rep(a,b):
    global t; assert t.count(a)==1,(t.count(a),a[:120]); t=t.replace(a,b)
rep("let dice = mulberry(66613);","let dice = mulberry(66613 + Math.imul(14162, 0x6D2B79F5) | 0);")
h,old,r=cut(t,"/* ================= textures: one big sheet","/* ================= building blocks of geometry")
_,b2,r=cut(r,"/* ================= building blocks of geometry","const SIGNS = [];")
mid,r=r[:r.index("/* ---------- things on the street ---------- */")],r[r.index("/* ---------- things on the street ---------- */"):]
_,oldcity,r=cut(r,"/* ---------- things on the street ---------- */","function buildLightMap() {")
cars=cut(oldcity,"const FLEET = [];","function lamp(B, x, z")[1]; cones=cut(oldcity,"const matCone =","function buildEdge()")[1]
cars=open(S+(sys.argv[2] if len(sys.argv)>2 else 'f_cars.js')).read()
t=h+P['a_sheet']+P['b_shader']+'\n'+P['c_builder']+'\n'+mid+P['d_city'].replace('//CARS\n',cars)+'\n'+P['e_blocks'].replace('//CONES\n',cones)+r
rep("const town = loadCity(); town.catch(() => {});","const town = openCity(); town.catch(() => {});")
rep("seeded(SEED, buildEdge); let n = 0;","let sheet; try { sheet = (await town).pictures(); sheet.catch(() => {}); } catch (e) { console.error(e); $('load').textContent = 'Loading failed. Check the internet and reload.'; return; } matCity = cityMat(false); matCut = cityMat(true); seeded(SEED, buildEdge); let n = 0;")
rep("try { await people; await town; }","try { await people; await sheet; }")
rep("for (const g of CHUNKS) g.visible = Math.hypot(g.userData.x - c.x, g.userData.z - c.z) < L.far + 40;","for (const g of CHUNKS) g.visible = Math.hypot(g.userData.x - c.x, g.userData.z - c.z) < L.far + 40; fullShapes(c, FM || G.mode === 'menu' ? 4 : 1);")
rep("LIGHTS, FIRES, GLOWS, FREE, NW,","LIGHTS, FIRES, GLOWS, FREE, NW, CHUNKS, FULL, fullShapes, PARTS, SHEET, FLEET, carModel, CARLIT,")
rep("p.xy += position.xy*iA.w; p.z += .4; gl_Position = projectionMatrix*p;');","p.xyz *= 1. - .4/max(z, .8); p.xy += position.xy*iA.w; gl_Position = projectionMatrix*p;');") # towards the eye, not sideways
rep("vec3 c = texture2D(t, u).rgb;","vec4 c4 = texture2D(t, u); vec3 c = c4.rgb;")
rep("o = mix(o, vec3(.006,.004,.016), ink);","ink *= .22 + .78*smoothstep(.35, .95, c4.a); o = mix(o, vec3(.006,.004,.016), ink);")
rep("s = clamp(fwidth(v)*.7, .004, .03);","s = clamp(fwidth(v)*.7, .004, .012);") # no light seams beside the ink
rep("celStep(dot(geometryNormal, directLight.direction));');\n","celStep(dot(geometryNormal, directLight.direction));');\n  // moon shadows: the same sixteen looks as before, weighed so that the edge has no teeth\n  C.shadowmap_pars_fragment = C.shadowmap_pars_fragment.replace(/shadow = \\(\\s*texture2DCompare\\( shadowMap, uv, shadowCoord\\.z \\)[\\s\\S]*?\\) \\* \\( 1\\.0 \\/ 9\\.0 \\);/, 'vec2 g = 1. - f, a = g*g*g/6., b = (4. - 6.*f*f + 3.*f*f*f)/6., c = (4. - 6.*g*g + 3.*g*g*g)/6., d = f*f*f/6.; vec4 kx = vec4(a.x, b.x, c.x, d.x), ky = vec4(a.y, b.y, c.y, d.y); shadow = 0.; for (int j = 0; j < 4; j++) for (int i = 0; i < 4; i++) shadow += kx[i]*ky[j]*texture2DCompare( shadowMap, uv + vec2(float(i) - 1., float(j) - 1.)*texelSize, shadowCoord.z );');\n")
rep("{ scale: .8, px: 1.05e6, shadow: 0, far: 165, wet: 1,","{ scale: .8, px: 1.05e6, shadow: 0, far: 165, wet: .8,") # level 2: only windows mirror
rep("__VAMP = { film, filmEnd,","__VAMP = { full: () => fullShapes(camera.position, 99), film, filmEnd,") # for the picture tools: all shapes at once
rep("const APP_VERSION = '22'","const APP_VERSION = '23'")
f=sys.argv[1] if len(sys.argv)>1 else '/home/user/wizard-repo/vampire.html'; open(f,'w').write(t); print(len(t),'characters')
js=t[t.index("import * as THREE"):t.rindex("</script>")]; open(S+'_check.mjs','w').write(js)
