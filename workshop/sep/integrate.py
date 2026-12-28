import re,base64,subprocess,json,glob
from fontTools.ttLib import TTFont
from fontTools import subset
R='/home/user/wizard-repo/'
rd=lambda f:open(R+f).read()
def wr(f,s): open(R+f,'w').write(s)
def one(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a)); return s.replace(a,b)
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
ff=''
for fam,q,rng in (('Bricolage Grotesque','Bricolage+Grotesque:wght@200..800','200 800'),('Figtree','Figtree:wght@300..900','300 900')):
    css=subprocess.run(['curl','-s','-m','20','-A',UA,f'https://fonts.googleapis.com/css2?family={q}&display=swap'],capture_output=True,text=True).stdout
    u=re.search(r'/\* latin-ext \*/.*?url\((.*?)\)',css,re.S).group(1)
    subprocess.run(['curl','-s','-m','20','-o','/tmp/x.woff2',u],check=True)
    subprocess.run(['pyftsubset','/tmp/x.woff2','--unicodes=U+0102-0103,U+0218-021B,U+015E-015F','--flavor=woff2','--output-file=/tmp/y.woff2'],check=True)
    d=open('/tmp/y.woff2','rb').read(); c=TTFont('/tmp/y.woff2').getBestCmap(); print(fam,len(d),[chr(x) for x in c])
    ff+=f'@font-face{{font-family:"{fam}";src:url(data:font/woff2;base64,{base64.b64encode(d).decode()}) format("woff2");font-weight:{rng};font-display:swap;unicode-range:U+0102-0103,U+0218-021B,U+015E-015F}}\n'
t=rd('theme.css'); assert 'U+0102' not in t
k='\n:root{\n  color-scheme:light;'
t=one(t,k,'\n/* the Romanian letters ă ș ț, which the two files above do not have */\n'+ff.rstrip()+'\n'+k)
t=one(t,':root[data-game=chess]{--gold:#97480c;--fill:#a34f10}',':root[data-game=chess]{--gold:#97480c;--fill:#a34f10}\n:root[data-game=septica]{--gold:#1f55b5;--fill:#2560c4}')
t=one(t,':root[data-theme=dark][data-game=chess]{--gold:#f2ab6c;--fill:#ad5716}',':root[data-theme=dark][data-game=chess]{--gold:#f2ab6c;--fill:#ad5716}\n:root[data-theme=dark][data-game=septica]{--gold:#8fb8ff;--fill:#2b64c8}')
wr('theme.css',t)
i=rd('index.html')
i=one(i,'    <a class="tile" href="chess.html"','''    <a class="tile" href="septica.html" style="--c:#1d3f8a">
      <img src="icon-septica-512.png" alt="">
      <span class="t"><span class="name">Șeptică</span><span class="sub">Cut with a seven and catch the tens and aces.</span><span class="who">2 to 4 players</span></span>
    </a>
    <a class="tile" href="chess.html"''')
i=one(i,"['escoba-lastjoined', 'escoba.html', 'Escoba'], ","['escoba-lastjoined', 'escoba.html', 'Escoba'], ['septica-lastjoined', 'septica.html', 'Șeptică'], ")
wr('index.html',i)
s=rd('scores.js'); s=one(s,"['wizard', 'escoba', 'chess']","['wizard', 'escoba', 'septica', 'chess']"); s=one(s,'for partners in Escoba.','for partners in Escoba and Șeptică.'); s=one(s,"partners in Escoba don't","partners don't"); wr('scores.js',s)
s=rd('scores.html'); s=one(s,'Robot Oracle, Escoba and Chess counts','Robot Oracle, Escoba, Șeptică and Chess counts'); s=one(s,"In Escoba with four players,","In Escoba and Șeptică with four players,"); s=one(s,'(in Escoba with teams, both partners win)','(with teams, both partners win)'); s=one(s,"escoba: 'Escoba', chess","escoba: 'Escoba', septica: 'Șeptică', chess"); s=one(s,"localStorage.getItem('escoba-mode') === '\"online\"'","localStorage.getItem('escoba-mode') === '\"online\"' || localStorage.getItem('septica-mode') === '\"online\"'"); wr('scores.html',s)
s=rd('manifest.webmanifest'); wr('manifest.webmanifest',one(s,'Robot Oracle, Escoba, Chess','Robot Oracle, Escoba, Șeptică, Chess'))
wr('manifest-septica.webmanifest',rd('manifest-escoba.webmanifest').replace('Escoba','Șeptică').replace('escoba','septica'))
s=rd('sw.js'); s=one(s,'games-v61','games-v62'); s=one(s,"'./escoba.html'","'./escoba.html', './septica.html'"); s=one(s,"'./manifest-escoba.webmanifest'","'./manifest-escoba.webmanifest', './manifest-septica.webmanifest'"); s=one(s,"'./icon-escoba-512.png'","'./icon-escoba-512.png', './icon-septica-192.png', './icon-septica-512.png'"); wr('sw.js',s)
p='.github/workflows/android.yml'; s=rd(p); s=one(s,"      - 'escoba.html'\n","      - 'escoba.html'\n      - 'septica.html'\n"); s=one(s,' oracle.html escoba.html ',' oracle.html escoba.html septica.html '); s=one(s,' manifest-escoba.webmanifest',' manifest-escoba.webmanifest manifest-septica.webmanifest'); s=one(s,' icon-escoba-512.png',' icon-escoba-512.png icon-septica-192.png icon-septica-512.png'); s=one(s,'Robot Oracle, Escoba, Chess','Robot Oracle, Escoba, Șeptică, Chess'); wr(p,s)
s=rd('oracle.html'); s=one(s,"['escoba.html', 'Escoba']","['escoba.html', 'Escoba'], ['septica.html', 'Șeptică']"); wr('oracle.html',one(s,"APP_VERSION = '41'","APP_VERSION = '42'"))
for f,v in(('chess',8),('escoba',22)):
    s=rd(f+'.html'); a="h('a', { href: 'escoba.html', text: 'Escoba' })" if f=='chess' else "h('a', { href: 'oracle.html', text: 'Robot Oracle' })"
    s=one(s,a,a+", h('a', { href: 'septica.html', text: 'Șeptică' })"); wr(f+'.html',one(s,f"APP_VERSION = '{v}'",f"APP_VERSION = '{v+1}'"))
s=rd('flight.html'); s=one(s,"'escoba-name'","'escoba-name', 'septica-name'"); wr('flight.html',one(s,"APP_VERSION = '16'","APP_VERSION = '17'"))
