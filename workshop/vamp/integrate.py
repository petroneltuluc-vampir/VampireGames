import re
R='/home/user/wizard-repo/'
rd=lambda f:open(R+f).read()
def wr(f,s): open(R+f,'w').write(s)
def one(s,a,b):
    assert s.count(a)==1,(a[:80],s.count(a)); return s.replace(a,b)
i=rd('index.html')
m=re.search(r'    <a class="tile" href="flight\.html".*?</a>\n',i,re.S); i=i.replace(m[0],m[0]+'''    <a class="tile" href="vampire.html" style="--c:#7d1626">
      <img src="icon-vampire-512.png" alt="">
      <span class="t"><span class="name">Hungry Vampire</span><span class="sub">Hunt in a dead city full of zombies. Fly when it gets hot.</span><span class="who">1 player</span></span>
    </a>
''')
k="a.tile img{aspect-ratio:1.6}}\n"; i=one(i,k,k+".tiles a.tile:last-child{grid-column:1/-1}.tiles a.tile:last-child img{aspect-ratio:2.1;object-position:50% 24%}\n@media (min-width:760px){.tiles a.tile:last-child img{aspect-ratio:3.4}}\n")
wr('index.html',i)
wr('manifest-vampire.webmanifest',rd('manifest-flight.webmanifest').replace('Alien Worlds','Hungry Vampire').replace('Race a hover bike through a forest, steering by tilting your phone.','A vampire alone in a dead city full of zombies. Hunt, fly, survive.').replace('flight','vampire').replace('"landscape"','"any"').replace('#0f1c14','#120a12'))
s=rd('sw.js'); s=one(s,'games-v63','games-v64'); s=one(s,"'./flight.html'","'./flight.html', './vampire.html'"); s=one(s,"'./manifest-flight.webmanifest'","'./manifest-flight.webmanifest', './manifest-vampire.webmanifest'"); s=one(s,"'./icon-flight-512.png'","'./icon-flight-512.png', './icon-vampire-192.png', './icon-vampire-512.png'"); wr('sw.js',s)
p='.github/workflows/android.yml'; s=rd(p); s=one(s,"      - 'flight.html'\n","      - 'flight.html'\n      - 'vampire.html'\n"); s=one(s,' flight.html ',' flight.html vampire.html '); s=one(s,' manifest-flight.webmanifest',' manifest-flight.webmanifest manifest-vampire.webmanifest'); s=one(s,' icon-flight-512.png',' icon-flight-512.png icon-vampire-192.png icon-vampire-512.png'); wr(p,s)
def bump(s):
    m=re.search(r"APP_VERSION = '(\d+)'",s); return s.replace(m[0],f"APP_VERSION = '{int(m[1])+1}'",1)
for f in ('oracle','chess','escoba','septica','schafkopf'):
    s=rd(f+'.html'); a="['flight.html', 'Alien Worlds']"; b="h('a', { href: 'flight.html', text: 'Alien Worlds' })"
    s=one(s,a,a+", ['vampire.html', 'Hungry Vampire']") if a in s else one(s,b,b+", h('a', { href: 'vampire.html', text: 'Hungry Vampire' })"); wr(f+'.html',bump(s))
