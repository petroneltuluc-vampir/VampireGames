# measures a sound and draws it: loudness over time and a spectrogram with a logarithmic pitch axis. look.py OUT wav [wav ...] [from-to in s]
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw, ImageFont
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
def load(p):
    r, x = wavfile.read(p); x = x.astype(np.float32)
    if x.ndim == 1: x = x[:, None]
    return r, x
def env(m, r, w=.005): n = max(1, int(r * w)); k = len(m) // n; return np.sqrt((m[:k * n].reshape(k, n) ** 2).mean(1) + 1e-12)
def onsets(m, r):
    e = 20 * np.log10(env(m, r, .005) + 1e-6); pk = e.max(); out = []; last = -9
    for i in range(3, len(e)):
        if e[i] > pk - 26 and e[i] - min(e[max(0, i - 4):i]) > 9 and (i - last) * .005 > .045: out.append(round(i * .005, 3)); last = i
    return out
def colour(v): # dark blue - violet - orange - white
    P = np.array([[8, 8, 20], [50, 20, 110], [170, 40, 120], [250, 130, 50], [255, 245, 200]], float); v = np.clip(v, 0, 1) * 4; i = np.minimum(v.astype(int), 3); t = (v - i)[..., None]; return (P[i] * (1 - t) + P[i + 1] * t).astype(np.uint8)
def draw(p, W=1500, a=None, b=None):
    r, x = load(p); a = a or 0; b = b or len(x) / r; x = x[int(a * r):int(b * r)]; m = x.mean(1); d = len(m) / r
    im = Image.new('RGB', (W, 420), (18, 18, 24)); g = ImageDraw.Draw(im); H0, H1 = 34, 110
    n = W; idx = np.linspace(0, len(m), n + 1).astype(int)
    for i in range(n):
        s = m[idx[i]:max(idx[i] + 1, idx[i + 1])]; g.line((i, H0 + H1 / 2 - s.max() * H1 / 2, i, H0 + H1 / 2 - s.min() * H1 / 2), fill=(120, 220, 190))
    N = 1024 if d < 3 else 2048; hop = max(32, min(N // 4, int(len(m) / W / 1.0) or 1)); f, t, Z = stft(m, r, nperseg=N, noverlap=N - hop, boundary='zeros'); M = 20 * np.log10(np.abs(Z) + 1e-7); top = M.max(); h = 250
    fr = np.geomspace(50, 20000, h); J = np.interp(fr, f, np.arange(len(f))); j0 = np.floor(J).astype(int); j1 = np.minimum(j0 + 1, len(f) - 1); q = (J - j0)[:, None]; G = M[j0] * (1 - q) + M[j1] * q; ti = np.linspace(0, G.shape[1] - 1, W).astype(int); G = G[::-1, ti]
    im.paste(Image.fromarray(colour((G - (top - 72)) / 72)), (0, 150))
    for hz in (100, 200, 500, 1000, 2000, 5000, 10000): y = 150 + h - 1 - int(np.interp(np.log(hz), np.log(fr), np.arange(h))); g.line((0, y, 10, y), fill=(255, 255, 255)); g.text((13, y - 7), str(hz), font=F(11), fill=(220, 220, 220))
    st = next(s for s in (.05, .1, .2, .5, 1, 2) if d / s <= 24)
    for k in range(int(d / st) + 1): X = int(k * st / d * W); g.line((X, 146, X, 150), fill=(255, 255, 255)); g.text((X + 2, 402), f'{a + k * st:.2f}'.rstrip('0').rstrip('.'), font=F(12), fill=(200, 200, 200))
    pk = np.abs(x).max(); L = 20 * np.log10(np.sqrt((m ** 2).mean()) + 1e-9); name = p.split('/')[-1][:-4]; g.text((6, 6), f'{name}   {d:.2f} s   peak {20 * np.log10(pk + 1e-9):.1f} dB   mean {L:.1f} dB   {x.shape[1]} ch', font=F(16), fill=(255, 255, 255)); return im, m, r, name, d, pk
if __name__ == '__main__':
    out, *ps = sys.argv[1:]; ab = [None, None]
    if ps[-1].count('-') == 1 and not ps[-1].endswith('.wav'): ab = [float(v) for v in ps.pop().split('-')]
    I = []
    for p in ps:
        im, m, r, name, d, pk = draw(p, 1500, *ab); I.append(im); o = onsets(m, r); e = env(m, r, .01); c = np.cumsum(e ** 2) / (e ** 2).sum(); print(f'{name[:58]:58} {d:6.2f} s  peak {pk:.2f}  shots {len(o)}: {o[:24]}  energy 5..95 %: {np.searchsorted(c, .05) * .01:.2f}..{np.searchsorted(c, .95) * .01:.2f}')
    H = Image.new('RGB', (1500, 430 * len(I)), (200, 0, 0)); [H.paste(im, (0, 430 * i)) for i, im in enumerate(I)]; H.save(out)
