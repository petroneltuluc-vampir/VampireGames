#!/usr/bin/env python3
"""Writes files.json: every file of the games with a fingerprint of its contents.

sw.js keeps the files on the phone and loads a file again only when its fingerprint changes.
So run this after every change of a file:   python3 tools/files.py
Only look whether files.json is right:      python3 tools/files.py --check   (the Android build does this too)

A list names what a game loads when it is opened, so that it also works without the internet.
Files that are in no list (icons for the home screen, films, the house) are kept once they were used.
"""
import glob, hashlib, json, os, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
LISTS = {
    'start': 'index.html theme.css theme.js store.js font-bricolage.woff2 font-figtree.woff2 manifest.webmanifest icon-192.png apple-touch-icon.png cards-hero.webp vampire-hero.webp racing-hero.webp',
    'cards': 'cards.html oracle.html escoba.html septica.html schafkopf.html poker.html chess.html scores.html app.js mqtt.min.js qrcode.js scores.js chat.js table.js land.js land.css tile-*.webp font-alegreya-500.woff2 font-alegreya-700.woff2 '
             'icon-cards-192.png icon-oracle-192.png icon-escoba-192.png icon-septica-192.png icon-schafkopf-192.png icon-poker-192.png icon-chess-192.png '
             'manifest-cards.webmanifest manifest-oracle.webmanifest manifest-escoba.webmanifest manifest-septica.webmanifest manifest-schafkopf.webmanifest manifest-poker.webmanifest manifest-chess.webmanifest',
    'racing': 'flight.html app.js three.module.min.js mqtt.min.js qrcode.js fleet.js racing/* megaliths.bin darkmegaliths.bin manifest-flight.webmanifest icon-flight-192.png',
    'hungry': 'vampire.html app.js three.module.min.js vampire-people.bin vampire-story.bin vampire-scrubs.bin vampire-machines.bin vampire-city.bin vampire-sounds.bin vampire-moon.webp manifest-vampire.webmanifest icon-vampire-192.png',
    'hungry-real': 'vampire-city-real.bin vampire-camp.bin vampire-items.bin vampire-faces.webp vampire-scrubs.webp vampire-wake.webp vampire-sack.bin vampire-crown.bin vampire-hero.webp',
    'hungry-comic': 'vampire-city-comic.bin vampire-camp-comic.bin vampire-items-comic.bin vampire-comic.bin vampire-comic2.bin vampire-faces-comic.webp vampire-scrubs-comic.bin vampire-scrubs-comic.webp vampire-wake-comic.webp vampire-sack-comic.bin vampire-crown-comic.bin vampire-hero-comic.webp',
}
OTHER = '*.png *.webp *.bin *.webm *.mp4 *.mp3'  # kept once they were used


def names(patterns):
    out = []
    for p in patterns.split():
        hit = sorted(glob.glob(p))
        if not hit and '*' not in p:
            sys.exit('files.py: there is no ' + p)
        out += [n for n in hit if n not in out]
    return out


lists = {k: names(v) for k, v in LISTS.items()}
listed = {n for v in lists.values() for n in v}
lost = [n for n in names('*.html *.js *.css *.woff2 *.webmanifest') if n not in listed and n != 'sw.js']
if lost:
    sys.exit('files.py: in no list: ' + ' '.join(lost))
every = sorted(listed | set(names(OTHER)))
mark = {n: hashlib.sha256(open(n, 'rb').read()).hexdigest()[:10] for n in every}
text = '{"lists": {\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v)}' for k, v in lists.items()) + '\n},\n"files": {\n' + ',\n'.join(f'  {json.dumps(n)}: "{m}"' for n, m in mark.items()) + '\n}}\n'
old = open('files.json').read() if os.path.exists('files.json') else ''
if '--check' in sys.argv:
    if text != old:
        sys.exit('files.json is out of date. Run: python3 tools/files.py')
    print('files.json is right')
else:
    changed = [n for n, m in mark.items() if f'{json.dumps(n)}: "{m}"' not in old]
    open('files.json', 'w').write(text)
    print(f'files.json: {len(mark)} files, new or changed: {" ".join(changed) or "none"}')
