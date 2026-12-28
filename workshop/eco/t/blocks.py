import re, os, sys
from var import *
d = S + '/eco/sh/city/00'; s = four(open(d + '.frag').read()); V = {}
def cut(t, a, b, r=''): i = t.index(a); j = t.index(b, i) + len(b); return t[:i] + r + t[j:]
V['with four looks'] = s
V['no windows'] = re.sub(r'if \(glassW > \.01\) \{ vec3 b = diffuseColor\.rgb; window\(.*?\n', '\n', s)
V['no wet ground'] = cut(s, 'if (uWet > .5 && vWN.y > .9 && vWP.y < .6) {', 'fr*(.22 + pud*1.3); }')
V['no mirror'] = cut(s, 'if (sm > (uWet > .9 ? .04 : .6)', 'around(vWP, Q)*1.5, fr*sm); }')
V['no relief light'] = cut(s, 'if (rel > 0.) { vec3 D;', 'max(dot(N0, D), .35), 0., 2.2), rel); }')
V['no relief'] = cut(s, 'if (rel > 0.) { vec2 q =', '.1))); }')
V['no wall noise'] = cut(s, 'if (wallN && uWet > .5) { float w', 'mix(.66, 1.16, w); }')
t = V['no windows']
for a, b in (('if (uWet > .5 && vWN.y > .9 && vWP.y < .6) {', 'fr*(.22 + pud*1.3); }'), ('if (sm > (uWet > .9 ? .04 : .6)', 'around(vWP, Q)*1.5, fr*sm); }')): t = cut(t, a, b)
V['no windows, wet, mirror'] = t
t = cut(t, 'if (rel > 0.) { vec3 D;', 'max(dot(N0, D), .35), 0., 2.2), rel); }'); t = cut(t, 'if (rel > 0.) { vec2 q =', '.1))); }'); V['also no relief at all'] = t
P = []
for i, (k, x) in enumerate(V.items()): q = f'{O}/b{i:02d}.frag'; open(q, 'w').write(x); P.append((d + '.vert', q))
base = None
for k, r in zip(V, cyc(P)): base = base or r; print(f'{k:28s} {r[1]:5.1f} cycles, arith {r[2]:5.1f}, texture {r[3]:4.1f}, load {r[5]:4.1f}, threads {r[6]:.0f}   saves {base[1] - r[1]:5.1f}')
