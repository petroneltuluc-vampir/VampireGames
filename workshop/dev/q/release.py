# puts the finished game into the repository: release.py <film|all>   (film = without the house)
import re,shutil,sys,os
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; R=os.environ.get('R','/home/user/wizard-repo/'); what=sys.argv[1]
film=['vampire-film.webm','vampire-film.mp4','vampire-film-comic.webm','vampire-film-comic.mp4','vampire-film.mp3']; house=['vampire-house-1.bin','vampire-house-2.bin','vampire-house-3.bin','vampire-house-real.bin','vampire-house-comic.bin','vampire-keeper.bin','vampire-keeper-comic.bin','vampire-keeper.webp','vampire-keeper-comic.webp']
new=film+(house if what=='all' else [])
shutil.copyfile(S+('dev/' if what=='all' else 'devf/')+'vampire.html',R+'vampire.html')
for f in new: shutil.copyfile(S+'dev/'+f,R+f)
def edit(f,L):
    s=open(R+f,encoding='utf8').read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(R+f,'w',encoding='utf8').write(s)
s=open(R+'sw.js').read()
if 'later' not in s:
    edit('sw.js',[("'./icon-vampire-192.png', './icon-vampire-512.png']]\n","'./icon-vampire-192.png', './icon-vampire-512.png'],\n    ["+', '.join(f"'./{f}'" for f in new)+"]] // these are big: kept only after they were needed for the first time\n"),
        ("Object.values(STORES).find(([, L]) => L.some(f => full(f) === u))","Object.values(STORES).find(([, L, later = []]) => [...L, ...later].some(f => full(f) === u))"),
        ("// Every game has its own store with its own number. When one game changes, only its number goes up, and the others are left alone.\n","// Every game has its own store with its own number. When one game changes, only its number goes up, and the others are left alone.\n// A second list names files that are not fetched at the start.\n")])
else: s=re.sub(r"\n    \['\./vampire-film\.webm'[^\n]*\]\] //","\n    ["+', '.join(f"'./{f}'" for f in new)+"]] //",s); open(R+'sw.js','w').write(s)
y=open(R+'.github/workflows/android.yml').read(); app=[f for f in new if not f.endswith('.mp4')]
y=y.replace("      - 'vampire-sounds.bin'\n","      - 'vampire-sounds.bin'\n      - 'vampire-film*'\n",1) if 'vampire-film' not in y else y
if what=='all' and 'vampire-house' not in y.split('jobs:')[0]: y=y.replace("      - 'vampire-film*'\n","      - 'vampire-film*'\n      - 'vampire-house*.bin'\n      - 'vampire-keeper*.bin'\n",1)
for f in app:
    if ' '+f+' ' not in y: assert y.count(' manifest-vampire.webmanifest icon-vampire')==1; y=y.replace(' manifest-vampire.webmanifest icon-vampire',' '+f+' manifest-vampire.webmanifest icon-vampire')
open(R+'.github/workflows/android.yml','w').write(y)
t=open(R+'THIRD_PARTY_NOTICES.md',encoding='utf8').read()
if 'Kokoro' not in t:
    t=t.replace("## Moon photograph","""## Voice in the film (`vampire-film.mp3`, used by Hungry Vampire)
Spoken by a computer voice: Kokoro-82M (https://huggingface.co/hexgrad/Kokoro-82M), Apache License 2.0 — https://www.apache.org/licenses/LICENSE-2.0
Made lower and louder for this game. It is not the voice of a real person. The music and the noises of the film were calculated for it.

## Moon photograph""",1)
if what=='all' and 'vampire-house' not in t:
    t=t.replace("## Building materials from ambientCG (`vampire-city-real.bin`, used by Hungry Vampire)","## Building materials from ambientCG (`vampire-city-real.bin`, `vampire-house-real.bin`, `vampire-house-comic.bin`, used by Hungry Vampire)",1).replace("## Fonts drawn on signs, posters and walls (`vampire-city-real.bin`, `vampire-city-comic.bin`, used by Hungry Vampire)","## Fonts drawn on signs, posters and walls (`vampire-city-real.bin`, `vampire-city-comic.bin`, `vampire-house-real.bin`, `vampire-house-comic.bin`, used by Hungry Vampire)",1).replace("`vampire-comic*.bin`, `vampire-hero*.webp`","`vampire-comic*.bin`, `vampire-keeper*`, `vampire-film*`, `vampire-hero*.webp`",1)
    assert t.count('vampire-house')>=2 and 'vampire-keeper*' in t
open(R+'THIRD_PARTY_NOTICES.md','w',encoding='utf8').write(t); print('ok',what,len(new),'new files')
