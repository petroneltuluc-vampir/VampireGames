# the first second of every sound from the moment of the shot, two in a row. zoom.py OUT
import sys; sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from look import *
W = sys.argv[0].rsplit('/', 2)[0] + '/wav/'
L = [('soundreality-sci-fi-gun-shot-312659', 0, .7), ('kalsstockmedia-laser-gun-shot-283838', .35, 1.15), ('freesound_community-laser-zap-90575', .08, .88), ('freesound_community-laser-zap-2-90669', 0, 1), ('freesound_community-flash-laser-gun-84914', .2, 1.2), ('kalsstockmedia-scifi-laser-gun-shot-sizzling-341614', 0, 1), ('dragon-studio-machine-gun-653000', 0, 1), ('flutie8211-ff-ray-gun-blast-3-638585', 0, 1), ('lordsonny-plasma-gun-fire-162136', 1.4, 2.4), ('fronbondi_skegs-sfx-sci-fi-gunshots-set-style-01-sound-effects-460109', .25, 1.05), ('fronbondi_skegs-sfx-sci-fi-gunshots-set-style-01-sound-effects-460109', 4.4, 5.4), ('freesound_community-laser-weld-103309', 0, 1.2)]
I = [draw(W + n + '.wav', 1000, a, b)[0] for n, a, b in L]; H = Image.new('RGB', (2010, 430 * ((len(I) + 1) // 2)), (200, 0, 0)); [H.paste(im, (1010 * (i % 2), 430 * (i // 2))) for i, im in enumerate(I)]; H.save(sys.argv[1])
for n in dict.fromkeys(n for n, _, _ in L):
    r, x = load(W + n + '.wav'); l, q = x[:, 0], x[:, -1]; c = float((l * q).sum() / np.sqrt((l ** 2).sum() * (q ** 2).sum() + 1e-12)); print(f'{n[:52]:52} left/right alike {c:5.2f}   mono loses {20 * np.log10(np.sqrt((((l + q) / 2) ** 2).mean()) / np.sqrt(((l ** 2 + q ** 2) / 2).mean())):5.1f} dB')
