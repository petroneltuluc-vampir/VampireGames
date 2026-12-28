R='/home/user/wizard-repo/'
rd=lambda f:open(R+f).read()
def wr(f,s): open(R+f,'w').write(s)
def one(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a)); return s.replace(a,b)
import re
t=rd('theme.css'); k=':root[data-game=septica]{--gold:#1f55b5;--fill:#2560c4}'; t=one(t,k,k+'\n:root[data-game=schafkopf]{--gold:#ab2430;--fill:#b52a35}'); k=':root[data-theme=dark][data-game=septica]{--gold:#8fb8ff;--fill:#2b64c8}'; t=one(t,k,k+'\n:root[data-theme=dark][data-game=schafkopf]{--gold:#ff9d98;--fill:#b8323c}'); wr('theme.css',t)
i=rd('index.html')
i=one(i,'    <a class="tile" href="chess.html"','''    <a class="tile" href="schafkopf.html" style="--c:#97232b">
      <img src="icon-schafkopf-512.png" alt="">
      <span class="t"><span class="name">Schafkopf</span><span class="sub">Call an ace and find your secret partner.</span><span class="who">4 players</span></span>
    </a>
    <a class="tile" href="chess.html"''')
i=one(i,"['septica-lastjoined', 'septica.html', 'Șeptică'], ","['septica-lastjoined', 'septica.html', 'Șeptică'], ['schafkopf-lastjoined', 'schafkopf.html', 'Schafkopf'], ")
i=re.sub(r"@media \(max-width:759px\)\{\.tiles a\.tile:last-child.*?\}\}\n","",i); i=one(i,"repeat(5,minmax(0,1fr))","repeat(3,minmax(0,1fr))"); i=one(i,"@media (min-width:760px){.tiles{grid-template-columns:repeat(3,minmax(0,1fr))}}","@media (min-width:760px){.tiles{grid-template-columns:repeat(3,minmax(0,1fr))}a.tile img{aspect-ratio:1.6}}")
wr('index.html',i)
s=rd('scores.js'); s=one(s,"'septica', 'chess']","'septica', 'schafkopf', 'chess']"); wr('scores.js',s)
s=rd('scores.html'); s=one(s,'Escoba, Șeptică and Chess counts','Escoba, Șeptică, Schafkopf and Chess counts'); s=one(s,"septica: 'Șeptică', chess","septica: 'Șeptică', schafkopf: 'Schafkopf', chess"); s=one(s,"localStorage.getItem('septica-mode') === '\"online\"'","localStorage.getItem('septica-mode') === '\"online\"' || localStorage.getItem('schafkopf-mode') === '\"online\"'"); wr('scores.html',s)
s=rd('manifest.webmanifest'); wr('manifest.webmanifest',one(s,'Șeptică, Chess','Șeptică, Schafkopf, Chess'))
wr('manifest-schafkopf.webmanifest',rd('manifest-septica.webmanifest').replace('Șeptică','Schafkopf').replace('septica','schafkopf'))
s=rd('sw.js'); s=one(s,'games-v62','games-v63'); s=one(s,"'./septica.html'","'./septica.html', './schafkopf.html'"); s=one(s,"'./manifest-septica.webmanifest'","'./manifest-septica.webmanifest', './manifest-schafkopf.webmanifest'"); s=one(s,"'./icon-septica-512.png'","'./icon-septica-512.png', './icon-schafkopf-192.png', './icon-schafkopf-512.png'"); wr('sw.js',s)
p='.github/workflows/android.yml'; s=rd(p); s=one(s,"      - 'septica.html'\n","      - 'septica.html'\n      - 'schafkopf.html'\n"); s=one(s,' septica.html ',' septica.html schafkopf.html '); s=one(s,' manifest-septica.webmanifest',' manifest-septica.webmanifest manifest-schafkopf.webmanifest'); s=one(s,' icon-septica-512.png',' icon-septica-512.png icon-schafkopf-192.png icon-schafkopf-512.png'); s=one(s,'Șeptică, Chess','Șeptică, Schafkopf, Chess'); wr(p,s)
def bump(f,s):
    m=re.search(r"APP_VERSION = '(\d+)'",s); return s.replace(m[0],f"APP_VERSION = '{int(m[1])+1}'",1)
s=rd('oracle.html'); wr('oracle.html',bump('',one(s,"['septica.html', 'Șeptică']","['septica.html', 'Șeptică'], ['schafkopf.html', 'Schafkopf']")))
for f in ('chess','escoba'):
    a="h('a', { href: 'septica.html', text: 'Șeptică' })"; wr(f+'.html',bump('',one(rd(f+'.html'),a,a+", h('a', { href: 'schafkopf.html', text: 'Schafkopf' })")))
a="h('a', { href: 'escoba.html', text: 'Escoba' })"; wr('septica.html',bump('',one(rd('septica.html'),a,a+", h('a', { href: 'schafkopf.html', text: 'Schafkopf' })")))
wr('flight.html',bump('',one(rd('flight.html'),"'septica-name'","'septica-name', 'schafkopf-name'")))
