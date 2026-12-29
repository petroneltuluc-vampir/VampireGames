# where exactly does every shot begin, and which of the repeated ones are really different? (the set and the machine gun)
import sys; sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from look import *
W = sys.argv[0].rsplit('/', 2)[0] + '/wav/'
def mono(n): r, x = load(W + n + '.wav'); return r, x.mean(1)
def starts(m, r, thr, gap): # rising edges of the high part (above 3 kHz), which every shot begins with
    from scipy.signal import butter, sosfiltfilt
    h = np.abs(sosfiltfilt(butter(3, 3000, 'hp', fs=r, output='sos'), m)); n = int(.002 * r); e = np.convolve(h, np.ones(n) / n, 'same'); out = []; last = -9
    for i in range(int(.012 * r), len(e), 24):
        if e[i] > thr and e[i] > 2.2 * e[i - int(.012 * r)] and (i / r - last) > gap: out.append(i / r); last = i / r
    return out
r, m = mono('fronbondi_skegs-sfx-sci-fi-gunshots-set-style-01-sound-effects-460109'); s = starts(m, r, .02, .09); print('set:', len(s), [round(v, 3) for v in s])
r2, g = mono('dragon-studio-machine-gun-653000'); q = starts(g, r2, .03, .07); print('machine gun:', [round(v, 3) for v in q])
def like(m, r, a, b, w=.12):
    n = int(w * r); A = m[int(a * r):int(a * r) + n]; best = 0
    for d in range(-240, 241, 4): B = m[int(b * r) + d:int(b * r) + d + n]; best = max(best, float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum() + 1e-12)))
    return best
print('set, how alike the shots of one row are:', [round(like(m, r, s[i], s[i + 1]), 2) for i in range(len(s) - 1)]); print('machine gun, alike:', [round(like(g, r2, q[i], q[i + 1], .08), 2) for i in range(len(q) - 1)])
