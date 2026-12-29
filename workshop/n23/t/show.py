# the pictures for the user: six upright tables side by side, and one game in both directions at the same scale
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
D = sys.argv[1]; BG = (30, 28, 34)
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
def card(im, r=44):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255); return im.convert('RGB'), m
names = [('oracle', 'Robot Oracle'), ('escoba', 'Escoba'), ('septica', 'Șeptică'), ('schafkopf', 'Schafkopf'), ('poker', 'Poker'), ('chess', 'Chess')]
w, h, g, t = 720, 1480, 50, 70
W = Image.new('RGB', (3 * w + 4 * g, 2 * (h + t) + 3 * g), BG); d = ImageDraw.Draw(W)
for i, (n, name) in enumerate(names):
    x, y = g + (i % 3) * (w + g), g + (i // 3) * (h + t + g); im, m = card(Image.open(f'{D}/{n}-360x740.png')); d.text((x + w // 2, y + t // 2 - 6), name, font=F(38), fill=(235, 232, 240), anchor='mm'); W.paste(im, (x, y + t), m)
W.save(f'{D}/six-upright.png')
a, ma = card(Image.open(f'{D}/schafkopf-360x740.png')); b, mb = card(Image.open(f'{D}/schafkopf-740x360.png'))
B = Image.new('RGB', (a.size[0] + b.size[0] + 3 * g, a.size[1] + 2 * g), BG); B.paste(a, (g, g), ma); B.paste(b, (2 * g + a.size[0], g + (a.size[1] - b.size[1]) // 2), mb); B.save(f'{D}/both-ways.png'); print(W.size, B.size)
