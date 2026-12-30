# canyonlook.js: both canyon games have the same road; the old labyrinth's sand and wall strips go away
F = '/home/user/vampiregames/racing/canyonlook.js'; t = open(F, encoding='utf-8').read()
def one(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:100]); t = t.replace(a, b)
one("['canyon-rock', name === 'race' ? 'canyon-road' : 'canyon-sand', 'canyon-light-' + name]", "['canyon-rock', 'canyon-road', 'canyon-light-' + name]")
one("roadT = name === 'race' ? tex(roadP, 44, 32, true) : tex(roadP, 24, 24); if (name === 'race') roadT.offset.set(0, .5);", "roadT = tex(roadP, 44, 32, true); roadT.offset.set(0, .5);")
one("lm.wrapS = name === 'race' ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping;", "lm.wrapS = THREE.RepeatWrapping;")
i = t.index("  { // the walls of the flag world are cut into strips"); j = t.index("  for (const { q, I, N } of nets) {\n"); print(t[i:j]); t = t[:i] + t[j:]
open(F, 'w', encoding='utf-8').write(t)
