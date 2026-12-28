import sys; sys.path.insert(0,sys.path[0]); from ed import Ed; e=Ed()
# comic: while the sky changes, its steps of brightness get soft edges (the city keeps its hard ones); the haze over the city is darker than the sky, so the houses can be seen
e.r("lo: { value: .003 }, nf: { value: new THREE.Vector2(.25, 420) } }","lo: { value: .003 }, dn: U.dawn, nf: { value: new THREE.Vector2(.25, 420) } }")
e.r("uniform vec2 px, nf; uniform float w, ex, lo;\n","uniform vec2 px, nf; uniform float w, ex, lo, dn;\n")
e.r("s = clamp(fwidth(v)*.7, .004, .012);\n","s = clamp(fwidth(v)*.7, .004, .012), d = D(vec2(0.)); s = mix(s, .11, step(.99998, d)*smoothstep(0., .06, abs(dn)));\n")
e.r("    float d = D(vec2(0.)), k = 1. - d, e = max(","    float k = 1. - d, e = max(")
e.r("m: new THREE.Color('#ffd9a0'), f: new THREE.Color('#d99a78') }","m: new THREE.Color('#ffd9a0'), f: new THREE.Color(COMIC ? '#a8646c' : '#d99a78') }")
e.done()
