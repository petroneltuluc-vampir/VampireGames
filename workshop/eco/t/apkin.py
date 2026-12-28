# what is inside the published Android apps?   python3 -I apkin.py <folder with the three apk files>
import hashlib
import json
import os
import re
import sys
import zipfile

D = sys.argv[1]
R = '/home/user/wizard-repo/'
L = json.load(open(R + 'files.json'))
for a, home, lists in [
    ('VampireCards', 'cards.html', ['cards']),
    ('HungryVampire', 'vampire.html', ['hungry', 'hungry-real', 'hungry-comic']),
    ('VampireRacing', 'flight.html', ['racing']),
]:
    z = zipfile.ZipFile(f'{D}/{a}.apk')
    n = [x for x in z.namelist() if x.startswith('assets/www/') and not x.endswith('/')]
    bad, names = [], set()
    for x in n:
        f = x[len('assets/www/'):]
        names.add(f)
        src = home if f == 'index.html' else f
        if not os.path.exists(R + src) or z.read(x) != open(R + src, 'rb').read():
            bad.append(f)
    miss = [f for l in lists for f in L['lists'][l] if f not in names]
    v = re.search(rb'1\.\d{3}', z.read('AndroidManifest.xml').replace(b'\0', b''))
    dex = b''.join(z.read(x) for x in z.namelist() if x.endswith('.dex'))
    print(a, len(n), 'files | different from the project:', bad or 'none', '| missing:', miss or 'none',
          '| version', v and v[0].decode(), '| new screen control:', b'keepScreenOn' in dex)
