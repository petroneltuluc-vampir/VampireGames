# quick.py OUT.jpg columns who:car[:long] picture... : the menu on a phone (lying down + upright), simulated on the photos, to judge what stays visible
import sys; from PIL import Image, ImageDraw
R = '/home/user/vampiregames/racing/'; o, c, w, F = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(':'), sys.argv[4:]; who = Image.open(R + w[0] + '.webp').convert('RGBA'); car = Image.open(R + 'car-' + w[1] + '.webp').convert('RGBA'); lng = len(w) > 2
def put(I, A, W, H, x, y): A = A.resize((round(W), round(H)), Image.LANCZOS); I.paste(A, (round(x), round(y)), A)
def cover(P, W, H, px): k = max(W / P.width, H / P.height); P = P.resize((round(P.width * k), round(P.height * k)), Image.LANCZOS); x = round((P.width - W) * px); y = (P.height - H) // 2; return P.crop((x, y, x + W, y + H))
def lying(P):
    W, H = 760, 360; I = cover(P, W, H, .5).convert('RGB'); h = H * .66; ww = h * who.width / who.height; put(I, who, ww, h, -.1 * ww, H - h); cw = min(W * .29, H * .64) if lng else min(W * .25, H * .56); ch = cw * car.height / car.width; put(I, car, cw, ch, W * (.24 if lng else .26), H * .96 - ch); d = Image.new('RGB', (W - 410, H), (17, 16, 66)); I.paste(Image.blend(I.crop((410, 0, W, H)), d, .68), (410, 0)); D = ImageDraw.Draw(I); D.rounded_rectangle((16, 12, 242, 48), 18, fill='white'); return I
def up(P):
    W, H = 360, 395; I = cover(P, W, H, .28).convert('RGB'); h = H * .74; ww = h * who.width / who.height; put(I, who, ww, h, -.14 * ww, H * 1.02 - h); cw = min(W * .62, 760 * .64) if lng else min(W * .52, 760 * .54); ch = cw * car.height / car.width; put(I, car, cw, ch, W * (.99 if lng else .97) - cw, H * (.93 if lng else .92) - ch); D = ImageDraw.Draw(I); D.rounded_rectangle((122, 12, 348, 48), 18, fill='white'); return I
T = []
for f in F:
    P = Image.open(f).convert('RGB'); a, b = lying(P), up(P); t = Image.new('RGB', (760 + 332, 364), (90, 90, 90)); t.paste(a, (0, 0)); t.paste(b.resize((328, 360), Image.LANCZOS), (764, 0)); ImageDraw.Draw(t).text((420, 340), f.split('/')[-1], fill='white'); T.append(t)
S = Image.new('RGB', (c * 1096, 368 * ((len(T) + c - 1) // c)))
for i, t in enumerate(T): S.paste(t, (i % c * 1096, i // c * 368))
S.save(o, quality=88); print(o.split('/')[-1], S.size)
