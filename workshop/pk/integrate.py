import re
R='/home/user/wizard-repo/'
rd=lambda f:open(R+f).read()
def wr(f,s): open(R+f,'w').write(s)
def one(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a)); return s.replace(a,b)
t=rd('theme.css'); k=':root[data-game=schafkopf]{--gold:#ab2430;--fill:#b52a35}'; t=one(t,k,k+'\n:root[data-game=poker]{--gold:#0a6475;--fill:#0c7387}'); k=':root[data-theme=dark][data-game=schafkopf]{--gold:#ff9d98;--fill:#b8323c}'; t=one(t,k,k+'\n:root[data-theme=dark][data-game=poker]{--gold:#74d3e6;--fill:#107c91}'); wr('theme.css',t)
i=rd('index.html')
a=i.index('    <a class="tile" href="flight.html"'); b=i.index('    <a class="tile" href="vampire.html"'); fl=i[a:b]; i=i[:a]+'''    <a class="tile" href="poker.html" style="--c:#0b5a68">
      <img src="icon-poker-512.png" alt="">
      <span class="t"><span class="name">Poker</span><span class="sub">Hold'em, Omaha, Stud, Draw and more. You pick the kind.</span><span class="who">2 to 6 players</span></span>
    </a>
'''+i[b:]
fl=one(one(fl,'class="tile"','class="tile wide flight"'),'icon-flight-512.png','alien-hero.webp')
i=one(i,'    <a class="tile" href="vampire.html"','    <a class="tile wide" href="vampire.html"'); i=one(i,'  </section>\n\n  <a class="panel scores"',fl+'  </section>\n\n  <a class="panel scores"')
i=one(i,'.tiles a.tile:last-child{grid-column:1/-1}.tiles a.tile:last-child img{aspect-ratio:1.75;object-position:50% 30%}','.tiles a.wide{grid-column:1/-1}.tiles a.wide img{aspect-ratio:1.75;object-position:50% 30%}')
i=one(i,'.tiles a.tile:last-child img{aspect-ratio:2.5;object-position:50% 34%}','.tiles a.wide img{aspect-ratio:2.5;object-position:50% 34%}')
i=one(i,"['schafkopf-lastjoined', 'schafkopf.html', 'Schafkopf'], ","['schafkopf-lastjoined', 'schafkopf.html', 'Schafkopf'], ['poker-lastjoined', 'poker.html', 'Poker'], ")
wr('index.html',i)
s=rd('scores.js'); wr('scores.js',one(s,"'schafkopf', 'chess']","'schafkopf', 'poker', 'chess']"))
s=rd('scores.html'); s=one(s,"schafkopf: 'Schafkopf', chess","schafkopf: 'Schafkopf', poker: 'Poker', chess"); s=one(s,"localStorage.getItem('schafkopf-mode') === '\"online\"'","localStorage.getItem('schafkopf-mode') === '\"online\"' || localStorage.getItem('poker-mode') === '\"online\"'"); s=s.replace('Schafkopf and Chess counts','Schafkopf, Poker and Chess counts'); wr('scores.html',s)
s=rd('manifest.webmanifest'); wr('manifest.webmanifest',one(s,'Schafkopf, Chess','Schafkopf, Poker, Chess'))
wr('manifest-poker.webmanifest',rd('manifest-septica.webmanifest').replace('Play the Șeptică card game','Play many kinds of poker').replace('Șeptică','Poker').replace('septica','poker'))
s=rd('sw.js'); s=one(s,'games-v92','games-v93')
for x in ("'./schafkopf.html'","'./manifest-schafkopf.webmanifest'"): s=one(s,x,x+', '+x.replace('schafkopf','poker'))
x="'./icon-schafkopf-512.png'"; s=one(s,x,x+", './icon-poker-192.png', './icon-poker-512.png'"); wr('sw.js',s)
p='.github/workflows/android.yml'; s=rd(p); s=one(s,"      - 'schafkopf.html'\n","      - 'schafkopf.html'\n      - 'poker.html'\n"); s=one(s,' schafkopf.html ',' schafkopf.html poker.html '); s=one(s,' manifest-schafkopf.webmanifest',' manifest-schafkopf.webmanifest manifest-poker.webmanifest'); s=one(s,' icon-schafkopf-512.png',' icon-schafkopf-512.png icon-poker-192.png icon-poker-512.png'); s=one(s,'Schafkopf, Chess','Schafkopf, Poker, Chess'); wr(p,s)
def bump(s):
    m=re.search(r"APP_VERSION = '(\d+)'",s); return s.replace(m[0],f"APP_VERSION = '{int(m[1])+1}'",1)
s=rd('oracle.html'); wr('oracle.html',bump(one(s,"['schafkopf.html', 'Schafkopf']","['schafkopf.html', 'Schafkopf'], ['poker.html', 'Poker']")))
for f in ('chess','escoba','septica'):
    a="h('a', { href: 'schafkopf.html', text: 'Schafkopf' })"; wr(f+'.html',bump(one(rd(f+'.html'),a,a+", h('a', { href: 'poker.html', text: 'Poker' })")))
a="h('a', { href: 'septica.html', text: 'Șeptică' })"; wr('schafkopf.html',bump(one(rd('schafkopf.html'),a,a+", h('a', { href: 'poker.html', text: 'Poker' })")))
wr('flight.html',bump(one(rd('flight.html'),"'schafkopf-name'","'schafkopf-name', 'poker-name'")))
