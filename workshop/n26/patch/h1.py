# helmet view, step 1: fleet.js knows where the eyes are and can leave out the own head (only its shadow stays)
import sys; f = sys.argv[1] + '/fleet.js'; s = open(f, encoding='utf8').read()
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
sub("    if (cape && L.cape) { // black outside, red inside", "    if (B.own) P.l = B.own.l; // seen through the own eyes: from here on only the shadow is left\n    if (cape && L.cape) { // black outside, red inside")
sub("    const bust = bustOf(who), N = new Float32Array", "    { const y = 1.9 * k, z = 1.5 * k, e = V(nk[0], nk[1] + y * hcos - z * hsin, nk[2] + y * hsin + z * hcos).applyMatrix4(P.at); B.eye = [e.x, e.y, e.z]; }\n    const bust = bustOf(who), N = new Float32Array")
sub("  function make({ car = 'bike', who = 'vlad', team = null, light = null, paint = null, trim = null } = {}) {", "  // eyes: this one is seen from inside, through the eyes of its driver\n  function make({ car = 'bike', who = 'vlad', team = null, light = null, paint = null, trim = null, eyes = false } = {}) {")
sub("    C.team = team; const B = new Parts(), r = BUILD[K.id](B, who && charOf(who).id, C, body); B.into(body);", "    C.team = team; const B = new Parts(); if (eyes) B.own = new Parts(); const r = BUILD[K.id](B, who && charOf(who).id, C, body); B.into(body);\n    if (eyes) { const L = ['gloss', 'matte', 'metal'].flatMap(k => (B.own.l[k] || []).map(([g]) => [g, null])); if (L.length) { const m = new THREE.Mesh(join(L), M.shade); m.castShadow = true; body.add(m); } }")
sub("anim: r.anim ? (t, v) => r.anim(t, v, r.nodes) : null, car: K.id }); return veh;", "anim: r.anim ? (t, v) => r.anim(t, v, r.nodes) : null, car: K.id, eye: r.eye || B.eye }); return veh;")
sub("glow: new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false }),", "glow: new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false }), shade: new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }),")
open(f, 'w', encoding='utf8').write(s); print('fleet.js', len(s))
