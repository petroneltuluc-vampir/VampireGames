f='flight.html'; s=open(f).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,('MISSING',a[:90]); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
R("  .mcol { position:relative;","""  .stage { position:fixed; left:0; top:0; width:100%; height:52vh; overflow:hidden; cursor:pointer; border:0; padding:0; background:none; color:inherit; font:inherit; text-align:left; -webkit-mask-image:linear-gradient(#000 80%,transparent); mask-image:linear-gradient(#000 80%,transparent); }
  .stage .bg { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:50% 40%; }
  .stage .who { position:absolute; left:50%; bottom:-6%; height:104%; transform:translateX(-62%); filter:drop-shadow(0 0 26px rgba(10,6,40,.6)); }
  .stage .car { position:absolute; right:1%; bottom:9%; width:min(50%,46vh); filter:drop-shadow(0 10px 14px rgba(6,4,30,.65)); }
  .stage .cap { position:absolute; left:16px; bottom:15%; text-shadow:0 1px 8px #0a0628,0 0 3px #0a0628; line-height:1.25; } .stage .cap b { display:block; font-family:"Bricolage Grotesque",system-ui,sans-serif; font-weight:800; font-size:1.35rem; } .stage .cap span { font-size:.88rem; display:block; }
  .stage .chg { position:absolute; right:12px; top:max(12px,env(safe-area-inset-top)); background:#fff; color:#17181b; border-radius:999px; padding:9px 15px; font-weight:700; font-size:.9rem; }
  #garage { background:#111042; padding:0; display:block; z-index:5; } #garage.hide { display:none; } #garage .stage { cursor:default; } #garage h2 { font-size:1rem; margin:0 0 5px; }
  #garage .mcol { padding-top:calc(50vh - 22px); } .grid { display:grid; gap:6px; } #gWho { grid-template-columns:repeat(6,minmax(0,1fr)); } #gCar { grid-template-columns:repeat(5,minmax(0,1fr)); }
  .grid button { position:relative; border:2px solid transparent; border-radius:13px; padding:0; overflow:hidden; background:#2a2468; aspect-ratio:1; cursor:pointer; } #gCar button { aspect-ratio:1.42; } .grid button.on { border-color:#fff; background:#5a3fc8; box-shadow:0 0 0 2px #ff5a7a; }
  .face { background-image:url(racing/faces.webp); background-size:1200% 100%; } .grid .face { position:absolute; inset:0; } .grid img { position:absolute; inset:3%; width:94%; height:94%; object-fit:contain; }
  #garage p { margin:5px 0 12px; font-size:.9rem; min-height:2.7em; line-height:1.35; } #garage p b { color:#fff; } ul.pl li .face { width:30px; height:30px; border-radius:50%; flex:none; background-color:#2a2468; margin:-3px 0; }
  .mcol { position:relative;""")
R("    .mcol { margin:0 0 0 53%;","    .stage { width:54%; height:100%; -webkit-mask-image:linear-gradient(90deg,#000 84%,transparent); mask-image:linear-gradient(90deg,#000 84%,transparent); } .stage .who { height:100%; bottom:0; transform:translateX(-66%); } .stage .car { width:min(48%,62vh); right:5%; bottom:4%; } .stage .cap { left:max(16px,env(safe-area-inset-left)); bottom:16px; } .stage .chg { right:auto; left:max(16px,env(safe-area-inset-left)); }\n    #garage .mcol { padding-top:calc(12px + env(safe-area-inset-top)); }\n    .mcol { margin:0 0 0 53%;")
R("details { margin:4px 0; } summary { padding:6px 0; } }","details { margin:4px 0; } summary { padding:6px 0; } #garage p { min-height:0; margin:3px 0 7px; font-size:.82rem; } #garage .mcol { max-width:520px; } #gWho button { aspect-ratio:1.18; } #gCar button { aspect-ratio:1.7; } .grid { gap:5px; } }")
import re
i=s.index('<img id="hero"'); j=s.index('>',i)+1
stage='''<div class="stage"%s><img class="bg" src="racing/bg.webp" alt=""><img class="who" alt=""><img class="car" alt=""><div class="cap"><b></b><span></span></div>%s</div>'''
s=s[:i]+stage%(' id="stage" role="button" tabindex="0" aria-label="Choose character and vehicle"','<span class="chg">Choose character and vehicle</span>')+s[j:]
R("    <h1>Alien Worlds</h1>","    <h1>Vampire Racing</h1>")
R('<div class="screen hide" id="roomEntry">','<div class="screen hide" id="garage">'+stage%('','')+'''
  <div class="mcol">
    <h2 id="gWhoT">Character</h2><div class="grid" id="gWho" role="group" aria-labelledby="gWhoT"></div><p id="gWhoP"></p>
    <h2 id="gCarT">Vehicle</h2><div class="grid" id="gCar" role="group" aria-labelledby="gCarT"></div><p id="gCarP"></p>
    <button class="go" id="gDone">Done</button>
  </div>
</div>

<div class="screen hide" id="roomEntry">''')
R('<ul class="pl" id="lPlayers"></ul>','<ul class="pl" id="lPlayers"></ul>\n    <div class="row"><button class="rb" id="lLook">Change my character or vehicle</button></div>')
R("$('bStart').onclick = start;",'''// ---------------------------------------------------------------- choosing the character and the vehicle
const garage = (() => {
  const facePos = id => CHARS.findIndex(c => c.id === id) / (CHARS.length - 1) * 100 + '% 0';
  const face = id => { const d = document.createElement('span'); d.className = 'face'; d.style.backgroundPosition = facePos(id); return d; };
  const show = () => {
    const c = charOf(ME.who), k = carOf(ME.car);
    for (const s of document.querySelectorAll('.stage')) { const set = (q, src, alt) => { const i = s.querySelector(q); if (i.getAttribute('src') !== src) i.src = src; i.alt = alt; }; set('.who', 'racing/' + c.id + '.webp', c.name + ', ' + c.kind.toLowerCase()); set('.car', 'racing/car-' + k.id + '.webp', k.name); s.querySelector('.cap b').textContent = c.name; s.querySelector('.cap span').textContent = k.name; }
    const line = (p, b, t) => { p.replaceChildren(Object.assign(document.createElement('b'), { textContent: b }), ' ' + t); };
    line($('gWhoP'), c.name + ', ' + c.kind.toLowerCase() + '.', c.text); line($('gCarP'), k.name + ': shoots ' + k.shoots + '.', k.text + (k.hides ? ' The driver sits inside, so nobody sees you during the race.' : ''));
    for (const [g, id] of [['gWho', c.id], ['gCar', k.id]]) for (const b of $(g).children) { const on = b.dataset.id === id; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }
  };
  let back = 'menu', then = null, built = false;
  const build = () => { if (built) return; built = true;
    for (const x of ['m', 'f']) for (const c of CHARS) if (c.sex === x) { const b = document.createElement('button'); b.dataset.id = c.id; b.setAttribute('aria-label', c.name + ', ' + c.kind.toLowerCase() + (x === 'f' ? ', female' : ', male')); b.append(face(c.id)); $('gWho').append(b); }
    for (const k of CARS) { const b = document.createElement('button'), i = document.createElement('img'); b.dataset.id = k.id; b.setAttribute('aria-label', k.name + ', shoots ' + k.shoots); i.src = 'racing/car-' + k.id + '.webp'; i.alt = ''; b.append(i); $('gCar').append(b); }
    for (const [g, key] of [['gWho', 'who'], ['gCar', 'car']]) $(g).addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; ME[key] = b.dataset.id; store.set(key, ME[key]); show(); });
  };
  const open = (from, next = null) => { back = from; then = next; build(); show(); $(from).classList.add('hide'); $('garage').classList.remove('hide'); $('garage').scrollTop = 0; $('gDone').textContent = next ? 'Race' : 'Done'; };
  const close = () => {
    if ($('garage').classList.contains('hide')) return; $('garage').classList.add('hide'); store.set('who', ME.who); store.set('car', ME.car);
    if (back === 'lobby') { if (!NET.role || RACE.on) return; const p = NET.players.get(NET.id); if (NET.role === 'host' && p) { Object.assign(p, ME); publishRoom(); } else netSend({ t: 'join', id: NET.id, name: NET.name, ...ME }); showLobby(); return; }
    $(back).classList.remove('hide'); if (!then) setMyVehicle(ME); then?.();
  };
  $('gDone').onclick = close; const st = $('stage'); st.onclick = () => open('menu'); st.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open('menu'); } }; $('lLook').onclick = () => open('lobby'); show();
  return { open, close, face, show, get chosen() { return store.get('who', null) != null; } };
})();
$('bStart').onclick = () => { if (garage.chosen) start(); else garage.open('menu', start); }; // the first time: who do you want to be?''')
R("['menu', 'done', 'pause', 'lobby', 'roomEntry'].forEach(id => $(id).classList.add('hide')); $('hud')","['menu', 'done', 'pause', 'lobby', 'roomEntry', 'garage'].forEach(id => $(id).classList.add('hide')); $('hud')")
R("['pause', 'done', 'hud', 'lobby', 'roomEntry'].forEach","['pause', 'done', 'hud', 'lobby', 'roomEntry', 'garage'].forEach")
R("['menu', 'lobby', 'done', 'hud', 'pause'].forEach","['menu', 'lobby', 'done', 'hud', 'pause', 'garage'].forEach")
R("    li.append(dot, nm, tag); ul.append(li);\n  });","    li.append(dot, ...(p.who ? [garage.face(p.who)] : []), nm, tag); ul.append(li);\n  });")
R("    if (firstTime) showLobby();","    if (firstTime) showLobby();")
# words
R("<title>Alien Worlds</title>","<title>Vampire Racing</title>")
R('content="Race a hover bike through a forest, steering by tilting your phone."','content="Vampires race through strange worlds: choose a character and a vehicle, and steer by tilting your phone."')
R("Alien Worlds","Vampire Racing",0)
R(">Alien forest<",">Alien forest<")
R("Your bike has <b>pulse lasers</b>. Hold","<b>Your vehicle shoots.</b> Each one has its own kind of ammo, but all are equally fast and equally strong. Hold")
R("They aim by themselves at the bike with the white ring.","The shots aim by themselves at the vehicle with the white ring.")
R("Race a hover bike through an old forest. Fly through every gate and don't hit the trees.","Race through an old forest.")
R("your bike slides past it","you slide past it")
R("Touch a carrier with your bike, or fly","Touch a carrier with your vehicle, or fly")
R("'Fire the lasers'","'Shoot'")
R("setMyVehicle, ","") if "setMyVehicle, " in s and False else None
R("window.__FLIGHT = { ","window.__FLIGHT = { ME, FLEET, CARS, CHARS, garage, SHOTS, get bike() { return bike; }, ")
R("const APP_VERSION = '38'","const APP_VERSION = '39'")
R("location.port === '8080') document","/^808\\d$/.test(location.port)) document")
s=s.replace('<a class="back" href="index.html">‹ Vampire Games</a>','<a class="back home" href="index.html">‹ All games</a>')
open(f,'w').write(s)
