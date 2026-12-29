# cuts the uploaded sounds to shots, levels them and packs them into one file: cut.py OUT.bin
# file: length of the table (4 bytes), table (JSON), one MP3 with all sounds in a row. Table: { first: s, at: { ammo: [gain, tail, [[start, length], ...]] }, loop: { ammo: [gain, start, end] } }
import sys, os, json, struct, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from look import load
from loud import kw, top, phone
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, sosfiltfilt
R = 48000; W = D + '/../wav/'; SRC = {}
def src(n):
    if n not in SRC: r, x = load(W + n + '.wav'); assert r == R; SRC[n] = x.mean(1).astype(np.float64)
    return SRC[n]
def seg(n, a, b): return src(n)[int(round(a * R)):int(round(b * R))].copy()
def hp(x, f): return sosfilt(butter(2, f, 'hp', fs=R, output='sos'), x)
def shelf(x, f, db): # the lows (below f) louder or quieter
    lo = sosfiltfilt(butter(1, f, 'lp', fs=R, output='sos'), x); return x + lo * (10 ** (db / 20) - 1)
def drive(x, k): p = np.abs(x).max(); return np.tanh(x / p * k) / np.tanh(k) * p # a little saturation: its overtones make deep sounds audible on a small speaker
def ends(x, i, a, b): # soft start (ms), then fade away between a and b (s)
    n = int(i * R / 1000); x[:n] *= np.sin(np.linspace(0, np.pi / 2, n)) ** 2; A, B = int(a * R), min(len(x), int(b * R)); x = x[:B]; t = np.linspace(0, 1, B - A); x[A:] *= np.cos(t * np.pi / 2) ** 2; return x
def punch(x, floor, tau): t = np.arange(len(x)) / R; return x * (floor + (1 - floor) * np.exp(-t / tau)) # a hard start and a quick drop, so that every shot stands out in fast fire
def join(a, b, ms): n = int(ms * R / 1000); t = np.linspace(0, np.pi / 2, n); return np.concatenate([a[:-n], a[-n:] * np.cos(t) + b[:n] * np.sin(t), b[n:]])
def loop(x, ms): n = int(ms * R / 1000); t = np.linspace(0, np.pi / 2, n); y = x[n:].copy(); y[-n:] = y[-n:] * np.cos(t) + x[:n] * np.sin(t); return y # its end runs into its beginning
ZAP, ZAP2, FLASH, WELD = ['freesound_community-' + n for n in ('laser-zap-90575', 'laser-zap-2-90669', 'flash-laser-gun-84914', 'laser-weld-103309')]
SHOT, SIZZLE = 'kalsstockmedia-laser-gun-shot-283838', 'kalsstockmedia-scifi-laser-gun-shot-sizzling-341614'; MG = 'dragon-studio-machine-gun-653000'; SET = 'fronbondi_skegs-sfx-sci-fi-gunshots-set-style-01-sound-effects-460109'
RAY, PLASMA, SCIFI = 'flutie8211-ff-ray-gun-blast-3-638585', 'lordsonny-plasma-gun-fire-162136', 'soundreality-sci-fi-gun-shot-312659'
def rounds(n): # two rounds of the machine gun, then its own echo
    a = [.0185, .1435, .2655, .3885, .5215]; tail = seg(MG, .5215 + .122, 1.25); return ends(join(seg(MG, a[n], a[n] + .25), tail, 9), .6, .5, .95) if n < 3 else ends(seg(MG, a[3], 1.25), .6, .5, .95)
def pew(i): # one shot of the set, then the echo of the last one
    a = [4.858, 5.158, 5.466, 5.756, 6.053, 6.357, 6.656]; L = seg(SET, 6.656, 7.35); return ends(join(seg(SET, a[i], a[i] + .285), L[int(.27 * R):], 14), 1, .33, .62) if i < 6 else ends(L, 1, .33, .62)
def blast(): # the plasma gun without its long loading: the punch, and at once the two falling tones
    return ends(join(seg(PLASMA, 1.494, 1.548), seg(PLASMA, 1.668, 3.0), 14), .8, .38, .95)
CUT = { # ammo: [loudness wanted (dB), how fast the tail goes when the next shot comes (s), sounds]
    'pulse':  [-20.0, .045, [hp(ends(seg(ZAP, .1172, .9), .5, .3, .62), 60)]],
    'spike':  [-20.0, .040, [hp(rounds(n), 60) for n in (0, 1, 3)]],
    'blue':   [-20.0, .050, [hp(shelf(pew(n), 160, -4), 55) for n in (0, 1, 6)]],
    'green':  [-19.5, .060, [hp(drive(shelf(blast(), 130, -5), 1.6), 50)]],
    'aqua':   [-20.0, .060, [hp(drive(seg(ZAP2, .0445, 1.4), 1.8), 50)]],
    'ring':   [-20.0, .035, [hp(ends(seg(FLASH, .2870, 1.4), 1.5, .45, .85), 60)]],
    'rocket': [-19.5, .040, [hp(punch(ends(seg(SHOT, .4715, 1.5), .8, .5, 1.0), .2, .075), 55)]],
    'ink':    [-20.0, .040, [hp(ends(seg(SCIFI, .0450, .6), .5, .3, .46), 50)]],
    'bolt':   [-20.0, .050, [hp(ends(seg(RAY, .0242, .9), .5, .5, .8), 55)]],
    'fire':   [-19.5, .040, [hp(punch(drive(shelf(ends(seg(SIZZLE, .0445, 1.6), .8, .45, 1.05), 110, -3), 1.4), .2, .085), 50)]],
}
CUT['aqua'][2][0] = ends(CUT['aqua'][2][0], .5, .45, .95)
BEAM = hp(seg(WELD, 2.0, 5.2), 80)
def level(x): k, q = kw(x, R), kw(phone(x, R), R); return top(k, R, .2), top(q, R, .2)
def soft(x, lim): # the few highest peaks are rounded off
    a = np.abs(x); k = lim * .8; y = np.where(a > k, k + (lim - k) * np.tanh((a - k) / (lim - k)), a); return np.sign(x) * y
if __name__ == '__main__':
    out = sys.argv[1]; tmp = out[:-4]; row = [np.zeros(int(.03 * R))]; at = {}; pos = len(row[0]); prev = {}
    def put(x):
        global pos
        s = pos; row.append(x); row.append(np.zeros(int(.045 * R))); pos += len(x) + int(.045 * R); return [round(s / R, 5), round(len(x) / R, 5)]
    for k, (want, tail, L) in CUT.items():
        full, ph = np.mean([level(x) for x in L], 0); have = .4 * full + .6 * ph; pk = max(np.abs(x).max() for x in L); g = 10 ** ((want - have) / 20); peak = pk * g; L2 = L
        if peak > .62: L2 = [soft(x * g, .62) / g for x in L] # leaves room for the engine and the explosions
        n = .89 / max(np.abs(x).max() for x in L2); at[k] = [round(g / n, 4), tail, [put(x * n) for x in L2]]; prev[k] = L2
        print(f'{k:7} {len(L)} x  {np.mean([len(x) for x in L]) / R:.2f} s   full {full:6.1f}  phone {ph:6.1f}   gain {20 * np.log10(g):5.1f} dB   peak then {20 * np.log10(peak):5.1f} dB{"  rounded" if peak > .62 else ""}')
    B = loop(BEAM, 160); full, ph = level(B); have = .3 * full + .7 * ph; g = 10 ** ((-23.5 - have) / 20); n = .89 / np.abs(B).max(); pre = B[-int(.06 * R):]; post = B[:int(.06 * R)]; row.append(pre * n); pos += len(pre); s = pos; row.append(B * n); row.append(post * n); pos += len(B) + len(post)
    LOOP = {'ray': [round(g / n, 4), round(s / R, 5), round((s + len(B)) / R, 5)]}; print(f'ray     loop {len(B) / R:.2f} s   full {full:6.1f}  phone {ph:6.1f}   gain {20 * np.log10(g):5.1f} dB')
    x = np.concatenate(row + [np.zeros(int(.05 * R))]).astype(np.float32); wavfile.write(tmp + '.wav', R, x)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp + '.wav', '-map_metadata', '-1', '-c:a', 'libmp3lame', '-q:a', os.environ.get('Q', '3'), '-id3v2_version', '0', '-write_id3v1', '0', tmp + '.mp3'], check=True)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', tmp + '.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(R), '-'], capture_output=True, check=True).stdout; y = np.frombuffer(raw, np.float32)
    # the decoded sound begins a little later than the original, and not equally late in every browser. The first loud moment tells how much
    m = min(len(x), len(y)); c = max(range(-3000, 3001), key=lambda d: float((x[4000:40000] * y[4000 + d:40000 + d]).sum())); first = int(np.argmax(np.abs(y) > .2)); print('decoded: shifted by', c, 'samples; first loud moment', first, '->', round((first - c) / R, 5), 's')
    T = {'first': round((first - c) / R, 6), 'at': at, 'loop': LOOP}; j = json.dumps(T, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); mp3 = open(tmp + '.mp3', 'rb').read(); open(out, 'wb').write(struct.pack('<I', len(j)) + j + mp3); print(f'{len(x) / R:.1f} s, {len(mp3) / 1000:.0f} KB mp3, {os.path.getsize(out) / 1000:.0f} KB'); print(j.decode())
