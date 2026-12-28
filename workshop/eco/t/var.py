# cycles of changed versions of the real programs
import subprocess, re, os, sys, shutil
S = os.environ['S']; O = S + '/eco/sh/var'; shutil.rmtree(O, ignore_errors=True); os.makedirs(O)
NEW = '''vec2 p4 = shadowCoord.xy*shadowMapSize + .5, f4 = fract(p4), k4 = p4 - f4, w0 = 2. - f4, w1 = 1. + f4, t0 = (k4 - 1.5 + 1./w0)/shadowMapSize, t1 = (k4 + .5 + f4/w1)/shadowMapSize;
 shadow = (w0.y*(w0.x*texture(shadowMap, vec3(t0, shadowCoord.z)) + w1.x*texture(shadowMap, vec3(t1.x, t0.y, shadowCoord.z))) + w1.y*(w0.x*texture(shadowMap, vec3(t0.x, t1.y, shadowCoord.z)) + w1.x*texture(shadowMap, vec3(t1, shadowCoord.z))))/9.;'''
def four(s):
    s = s.replace('uniform sampler2D directionalShadowMap[ 1 ];', 'uniform highp sampler2DShadow directionalShadowMap[ 1 ];').replace('float getShadow( sampler2D shadowMap', 'float getShadow( highp sampler2DShadow shadowMap')
    a = s.index('#if defined( SHADOWMAP_TYPE_PCF )'); b = s.index('#endif', s.index('shadow = texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z );')) + 6
    return s[:a] + NEW + s[b:]
def none(s): return re.sub(r'directLight\.color \*= \( directLight\.visible && receiveShadow \) \? getShadow\(.*?\) : 1\.0;', '', s)
def cyc(pairs):
    o = subprocess.run([S + '/eco/mesa/tool/shc.sh'] + [x for p in pairs for x in p], capture_output=True, text=True, timeout=100).stdout; R = []; 
    for l in o.splitlines():
        if l.startswith('== '): R.append(None)
        elif 'COMPILE' in l or 'LINK' in l or re.match(r'^\d+:\d+', l): print('   ', l[:300])
        m = re.match(r'SHADER-DB: MESA_SHADER_FRAGMENT shader: (\d+) inst, .*? ([\d.]+) cycles, ([\d.]+) arith, ([\d.]+) texture, ([\d.]+) vary, ([\d.]+) ldst, \d+ quadwords, (\d) threads', l)
        if m: R[-1] = [float(x) for x in m.groups()]
    return R
if __name__ == '__main__':
    for f in [('city', '00', 'houses and streets'), ('city', '01', 'people'), ('city', '13', 'cars'), ('city', '06', 'cars far'), ('city', '09', 'leaves, wires'), ('race', '00', 'ground'), ('race', '01', 'trees'), ('race', '06', 'vehicles'), ('race', '08', 'gates')]:
        d = f'{S}/eco/sh/{f[0]}/{f[1]}'; s = open(d + '.frag').read(); P = [(d + '.vert', d + '.frag')]
        for n, g in (('four', four), ('none', none)):
            q = f'{O}/{f[0]}{f[1]}{n}.frag'; open(q, 'w').write(g(s)); P.append((d + '.vert', q))
        R = cyc(P); print(f'{f[2]:20s} ' + ' | '.join(f'{n}: {r[1]:5.1f} cycles (texture {r[3]:4.1f}, threads {r[6]:.0f})' if r else n + ': failed' for n, r in zip(('now', 'four looks', 'without shadows'), R)))
