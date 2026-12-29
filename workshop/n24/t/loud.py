# loudness of sounds: loud.py wav [wav ...]. peak; loudest 50 ms, 200 ms and 400 ms (K-weighted, dB); the same through a small phone speaker (nothing below about 350 Hz)
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, bilinear, lfilter
def kw(x, r):
    # ITU-R BS.1770 filters for 48 kHz
    a = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); return lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], a)
def top(x, r, w): n = int(r * w); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2])); n = min(n, len(x) - 1); return -.691 + 10 * np.log10(((c[n:] - c[:-n]) / n).max() + 1e-12)
def phone(x, r): return sosfilt(butter(2, 350, 'hp', fs=r, output='sos'), sosfilt(butter(1, 9000, 'lp', fs=r, output='sos'), x))
def measure(x, r): k = kw(x, r); q = kw(phone(x, r), r); return [20 * np.log10(np.abs(x).max() + 1e-9)] + [top(k, r, w) for w in (.05, .2, .4)] + [top(q, r, w) for w in (.05, .2, .4)]
if __name__ == '__main__':
    print(f'{"":26} {"peak":>6} | full  50ms  200ms  400ms | phone 50ms 200ms  400ms')
    for p in sys.argv[1:]:
        r, x = wavfile.read(p); x = x.astype(np.float64); x = x if x.ndim == 1 else x.mean(1); m = measure(x, r); print(f'{p.split("/")[-1][:-4]:26} {m[0]:6.1f} | {m[1]:10.1f} {m[2]:6.1f} {m[3]:6.1f} | {m[4]:10.1f} {m[5]:6.1f} {m[6]:6.1f}')
