# the eyes get used to the dark: in a dark room the picture slowly becomes brighter, in a bright one a little darker
from patch import *
rep("const on = J.vis[W.room]; W.rooms.forEach((r, k) => { for (const m of r.l) m.visible = on.includes(k); }); }; return W;",
    "const on = J.vis[W.room]; W.rooms.forEach((r, k) => { for (const m of r.l) m.visible = on.includes(k); });\n    const g = clamp((.005 / (J.rooms[W.room].b || .005)) ** .45, .85, 1.75), t = U.t.value; W.ex = W.ex ? W.ex + (g - W.ex) * clamp((t - W.et) * 1.1, 0, 1) : g; W.et = t; renderer.toneMappingExposure = (COMIC ? 2.1 : 2.2) * W.ex; /* the eyes get used to dark and bright rooms */ }; return W;")
# no goal light inside the Keeper: he is easy to see and wears his number
rep("const d = dist(p, c); beam.visible = HO.near(p); beam.position.set(", "const d = dist(p, c); beam.visible = HO.near(p) && !(S.boss && p === S.boss.p); beam.position.set(")
# comic: indoors the darkest of the five tones is a little lighter, so that coffins and cupboards keep their ink lines
rep("ex: { value: 1.34 }, nf: { value: new THREE.Vector2(.25, 420) } }", "ex: { value: 1.34 }, lo: { value: .003 }, nf: { value: new THREE.Vector2(.25, 420) } }")
rep("uniform vec2 px, nf; uniform float w, ex;", "uniform vec2 px, nf; uniform float w, ex, lo;")
rep("float q = .003 + .017*stp(BA, v, s)", "float q = lo + .017*stp(BA, v, s)")
rep("m.uniforms.ex.value = renderer.toneMappingExposure;", "m.uniforms.ex.value = renderer.toneMappingExposure; m.uniforms.lo.value = HO ? .012 : .003;")
