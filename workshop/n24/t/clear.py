# how far the sound drops between two shots of fast fire (dB). clear.py fast-*.wav
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from loud import *
for p in sys.argv[1:]:
    r, x = wavfile.read(p); x = x.astype(float); o = []
    for y in (kw(x, r), kw(phone(x, r), r)):
        n = int(.012 * r); e = np.sqrt(np.convolve(y ** 2, np.ones(n) / n, 'same') + 1e-12); d = []
        for i in range(1, 5): a = int((.05 + i * .24) * r); d.append(20 * np.log10(e[a:a + int(.13 * r)].max() / e[a - int(.06 * r):a - int(.004 * r)].min()))
        o.append(np.mean(d))
    print(f'{os.path.basename(p)[5:-4]:8} full {o[0]:5.1f}  phone {o[1]:5.1f}')
