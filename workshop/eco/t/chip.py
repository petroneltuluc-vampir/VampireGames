# adds the cycles: chip.py <tag> [more tags]
import subprocess, sys, re, json, os
S = os.environ['S']
def run(tag, show=True):
    d = f'{S}/eco/sh/chip-{tag}'; I = json.load(open(d + '/info.json')); n = len(I['progs']); a = [f'{d}/{i:02d}.{x}' for i in range(n) for x in ('vert', 'frag')]
    o = subprocess.run([S + '/eco/mesa/tool/shc.sh'] + a, capture_output=True, text=True, timeout=100).stdout; R = []; 
    for l in o.splitlines():
        if l.startswith('== '): R.append({})
        elif 'COMPILE' in l or 'LINK' in l: print(l[:200])
        m = re.match(r'SHADER-DB: MESA_SHADER_(\w+) shader: .*? ([\d.]+) cycles,', l)
        if m: R[-1][m[1]] = float(m[2])
    P = I['w'] * I['h']; T = {'sky': 0, 'corners': 0, 'shadow picture': 0, 'surfaces': 0, 'other': 0}; rows = []
    for q, r in zip(I['progs'], R):
        v = q['tri'] * .7 * (r.get('POSITION', 0) + r.get('VARYING', 0) * (0 if q['depth'] else 1)); f = q['pts'] * P * r.get('FRAGMENT', 0); src = open(f"{d}/{I['progs'].index(q):02d}.frag").read()
        g = 'shadow picture' if q['depth'] else 'sky' if 'uniform vec3 M, F;' in src or 'planet(' in src or 'uniform vec3 top' in src else 'surfaces' if 'RE_Direct' in src else 'other'; T['corners' if not q['depth'] else g] += v; T[g] += f; rows.append((v + f, q, r, v, f, g))
    if show:
        for t, q, r, v, f, g in sorted(rows, key=lambda x: -x[0])[:14]: print(f"  {t/1e6:7.2f} M  {q['nm']:20s} {g:15s} draws {q['draws']:5.1f} triangles {q['tri']:8.0f} | layers of points {q['pts']:.2f} x {r.get('FRAGMENT',0):5.1f} cycles = {f/1e6:6.2f} M | corners {v/1e6:5.2f} M")
    return T, sum(T.values()), I
if __name__ == '__main__':
    for tag in sys.argv[1:]:
        T, s, I = run(tag); print(f"{tag}: {s/1e6:.1f} million cycles per picture ({I['w']}x{I['h']}): " + ', '.join(f'{k} {v/1e6:.1f}' for k, v in T.items()) + '\n')
