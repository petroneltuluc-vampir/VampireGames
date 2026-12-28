p='/home/user/wizard-repo/vampire.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# portraits of the people who speak
rep('<div class="screen hide" id="tale"><div class="card"><div class="kick" id="tKick"></div><h1 id="tTitle"></h1>','<div class="screen hide" id="tale"><div class="card"><div class="who"><i class="face hide" id="tFace"></i><div><div class="kick" id="tKick"></div><h1 id="tTitle"></h1></div></div>')
rep('<div id="radio" aria-live="polite"><b id="rWho"></b><span id="rTxt"></span></div>','<div id="radio" aria-live="polite"><i class="face hide" id="rFace"></i><div><b id="rWho"></b><span id="rTxt"></span></div></div>')
rep("  @media (min-aspect-ratio:1/1) { #radio {","  #radio { display:flex; align-items:center; gap:11px; } .face { flex:none; display:block; width:56px; height:56px; margin:-1px 0 -1px -5px; border-radius:12px; background:#1a0f18 url(vampire-faces.webp) 0 0/400% 300% no-repeat; box-shadow:0 0 0 1.5px rgba(255,120,130,.42); } .comic .face { background-image:url(vampire-faces-comic.webp); } .who { display:flex; align-items:center; gap:16px; } .who .face { width:112px; height:112px; margin:0; border-radius:22px; box-shadow:0 0 0 2px rgba(255,120,130,.42),0 10px 26px rgba(0,0,0,.5); } .who h1 { margin-top:0; }\n  @media (min-aspect-ratio:1/1) { #radio {")
rep("function radioStep(dt) {","""/* small portraits: twelve in one picture, four in a row */
const FACES = ['me', 'ilka', 'emil', 'ada', 'mira', 'nero', 'vesper', 'grigore', 'varga', 'drac', 'eye', 'radio'], WHO = { You: 'me', 'Your own voice': 'me', Ilka: 'ilka', Emil: 'emil', 'Doctor Emil': 'emil', Ada: 'ada', Mira: 'mira', Sister: 'mira', 'Lord Nero': 'nero', 'Lord Vesper': 'vesper', 'Lord Grigore': 'grigore', 'Lord Varga': 'varga', 'Lord Drăculea': 'drac', Voice: 'eye', 'The voice': 'eye', Radio: 'radio', Recording: 'radio' };
function faceOf(el, who) { const i = FACES.indexOf(WHO[who] || WHO[String(who).split(' ')[0]]); el.classList.toggle('hide', i < 0); if (i >= 0) el.style.backgroundPosition = i % 4 / 3 * 100 + '% ' + Math.floor(i / 4) * 50 + '%'; }
if (COMIC) document.documentElement.classList.add('comic');
function radioStep(dt) {""")
rep("$('rWho').textContent = w; $('rTxt').textContent = t;","$('rWho').textContent = w; faceOf($('rFace'), w); $('rTxt').textContent = t;")
rep("function card(o) { $('tKick').textContent = o.k;","function card(o) { $('tKick').textContent = o.k; faceOf($('tFace'), o.face || o.k);")
open(p,'w').write(s); print('ok')
