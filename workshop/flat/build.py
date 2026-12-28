import re
s=open('base.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:110]); s=s.replace(a,b)
rep("function cell(name, draw) {",open('plain.js').read().rstrip()+"\nfunction plainCell(name) { const i = CELLS[name], g = G2; g.save(); g.scale(CELL / 256, CELL / 256); g.beginPath(); g.rect(i % GRID * 256, Math.floor(i / GRID) * 256, 256, 256); g.clip(); g.translate(i % GRID * 256, Math.floor(i / GRID) * 256); PLAIN[name](g); g.restore(); }\nfunction cell(name, draw) {")
rep("256, Math.floor(i / GRID) * 256); draw(g, 256); g.restore();\n}","256, Math.floor(i / GRID) * 256); draw(g, 256); g.restore(); if (PLAIN && PLAIN[name]) plainCell(name); // the first drawing still runs, so that the dice fall the same in both styles\n}")
rep("CELL, CELL); x.drawImage(X","CELL, CELL); if (PLAIN) plainCell(k); x.drawImage(X")
# light only: no wet streets, no mirrored noise
rep("U.wet.value = L.wet;","U.wet.value = COMIC ? 0 : L.wet;")
# cars: clean paint
rep("vec3 c = tx.rgb*mix(vec3(1.), vT.rgb, paint);","${COMIC ? 'grime = rust = 0.; tx.rgb = mix(vec3(dot(tx.rgb, vec3(.33))), tx.rgb, .9); tx.rgb = mix(tx.rgb, vec3(1.05), paint); d1 = d2 = d3 = .3;' : ''} vec3 c = tx.rgb*mix(vec3(1.), vT.rgb, paint);")
# people: painted clothes
rep("const res = await fetch('vampire-people.bin');","const flat = COMIC && await fetch('vampire-comic.bin').then(async r => { if (!r.ok) throw 0; const b = await r.arrayBuffer(), n = new DataView(b).getUint32(0, true), J = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))); return id => new Uint8Array(b, 4 + n + J[id][0], J[id][1]); }).catch(() => null); // clothes and faces in plain colours\n  const res = await fetch('vampire-people.bin');")
rep("pic = new Blob([get(Uint8Array, P.tex)]","pic = new Blob([flat ? flat(id) : get(Uint8Array, P.tex)]")
s=s.replace("map, vMapUv${COMIC ? ', 1.6' : ''}","map, vMapUv")
i=s.index("  C.map_fragment = C.map_fragment.replace('texture2D( map"); j=s.index("`; }\nconst FOG",i); s=s[:i].rstrip()+"\n}"+s[j+len("`; }"):]
rep("if (COMIC) { // light in flat steps, and pictures without their small details","if (COMIC) { // light in flat steps")
rep("${COMIC && dead ? ` float bl","${false ? ` float bl")
# the sky without clouds of noise
rep("*smoothstep(.0, .2, v.y); c = mix(c, mix(vec3(.06","*smoothstep(.0, .2, v.y)${COMIC ? '*0.' : ''}; c = mix(c, mix(vec3(.06")
rep("${COMIC ? 'if (!cape) outgoingLight *= 1.9;' : ''}","${COMIC ? 'if (!cape) outgoingLight *= 1.3;' : ''}")
rep("outgoingLight += vec3(1.,.6,.5)*pow(max(dot(normal, normalize(md + V)), 0.), 24.)*.13;","${COMIC ? '' : 'outgoingLight += vec3(1.,.6,.5)*pow(max(dot(normal, normalize(md + V)), 0.), 24.)*.13;'}")
rep("*rim*(cape ? .3 : .42)*","*rim*(cape ? .3 : ${COMIC ? '.12' : '.42'})*")
rep("*(1. - glass*.9), burnt); diffuseColor.rgb = c;","*(1. - glass*.9), burnt); ${COMIC ? 'c = mix(c, vec3(.075,.06,.065)*(1. - glass*.7), burnt);' : ''} diffuseColor.rgb = c;")
rep("APP_VERSION = '17'","APP_VERSION = '18'")
exec(open('ink.py').read())
open('/home/user/wizard-repo/vampire.html','w').write(s)
