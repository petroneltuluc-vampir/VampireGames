# what the different kinds of surfaces cost: kinds.py <folder/id of the city program> ; all other branches are switched off by constants
import re, os, sys
from var import *
def kinds(s, vs, show=True):
    def fix(s, wall, near, glass, sm=None):
        s = re.sub(r'bool wallN = abs\(N0\.y\) < \.7;', f'bool wallN = {"true" if wall else "false"};', s); s = re.sub(r'float rel = [^;]*;', f'float rel = {"1." if near else "0."};', s)
        s = re.sub(r'glassW = vS\.x < [\d.]+ \? smoothstep\(\.35, \.65, ax\.a\)\*flatN : 0\.', f'glassW = {"1." if glass else "0."}', s); s = s.replace('uWet > .5 && vWN.y > .9 && vWP.y < .6', 'false' if wall else 'true').replace('uWet > .5', 'true').replace('uWet > .9', 'true')
        if not glass and wall: s = re.sub(r'if \(sm > [^{]*\{', 'if (false) {', s)
        return s
    K = {'wall, far': (1, 0, 0), 'wall, near': (1, 1, 0), 'window': (1, 1, 1), 'ground, near': (0, 1, 0), 'ground, far': (0, 0, 0)}; P = []
    for i, (k, a) in enumerate(K.items()): q = f'{O}/k{i}.frag'; open(q, 'w').write(fix(s, *a)); P.append((vs, q))
    return dict(zip(K, cyc(P)))
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True); d = sys.argv[1]
    for k, r in kinds(open(d + '.frag').read(), d + '.vert').items(): print(f'  {k:14s} {r[1]:5.1f} cycles (arith {r[2]:5.1f}, texture {r[3]:4.1f}, load {r[5]:4.1f}, instructions {r[0]:.0f}, threads {r[6]:.0f})')
