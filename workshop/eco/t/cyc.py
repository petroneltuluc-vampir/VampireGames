# table of cycles on the Mali-G76 for a folder of programs: cyc.py <folder> [list file from grab.js]
import subprocess, sys, re, glob, os
S = os.environ['S']; d = sys.argv[1]; fs = sorted(glob.glob(d + '/*.frag')); names = {}
if len(sys.argv) > 2:
    for l in open(sys.argv[2]):
        m = re.match(r'(\d\d) (\S*) (\S+) draws (\d+) triangles (\d+)', l)
        if m: names[m[1]] = (m[2], int(m[4]), int(m[5]))
o = subprocess.run([S + '/eco/mesa/tool/shc.sh'] + [x for f in fs for x in (f[:-5] + '.vert', f)], capture_output=True, text=True, timeout=100).stdout
cur = None; R = {}
for l in o.splitlines():
    if l.startswith('== '): cur = os.path.basename(l[3:])[:-5]; R[cur] = {}
    elif 'COMPILE' in l or 'LINK' in l or l.startswith('0:'): print(l[:200])
    m = re.match(r'SHADER-DB: MESA_SHADER_(\w+) shader: (\d+) inst, .*? ([\d.]+) cycles, ([\d.]+) arith, ([\d.]+) texture, ([\d.]+) vary, ([\d.]+) ldst', l)
    if m and cur: R[cur][m[1]] = [float(x) for x in m.groups()[2:]]
print('program                     draws triangles | per corner: cycles | per point: cycles arith texture vary ldst')
for k, r in R.items():
    n = names.get(k, ('', 0, 0)); v = r.get('POSITION', [0])[0] + r.get('VARYING', [0])[0]; f = r.get('FRAGMENT', [0] * 5)
    print(f'{k} {n[0]:22s} {n[1]:6d} {n[2]:8d} | {v:7.1f} | ' + ' '.join(f'{x:7.1f}' for x in f))
