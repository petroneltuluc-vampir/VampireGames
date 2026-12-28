s=open('head_v3.html').read()
a=s.index('<div class="screen" id="menu">'); b=s.index('<div class="screen hide" id="pause">')
s=s[:a]+'''<div class="screen" id="menu"><img id="hero" src="vampire-hero.webp" alt="A pale vampire with red eyes and a black and grey beard in front of a blood moon"><div class="mcol">
  <h1>Hungry Vampire</h1>
  <p class="best" id="best"></p>
  <button class="go" id="bStart" disabled><span id="load">Building the city…</span></button>
  <div class="row"><span>Zombies</span><div class="seg" id="segD"><button data-v="easy">Slow</button><button data-v="normal">Fast</button><button data-v="hard">Very fast</button></div></div>
  <div class="row"><span>Graphics</span><div class="seg" id="segG"><button data-v="auto">Automatic</button><button data-v="high">Beautiful</button><button data-v="low">Fast</button></div></div>
  <div class="row"><span>Sound</span><div class="seg" id="segS"><button data-v="1">On</button><button data-v="0">Off</button></div></div>
  <details><summary>How to play</summary>
  <p>You survived the zombie apocalypse. The city did not. Hunt through its ruins and collect as much energy as you can.</p>
  <ul>
    <li><b>Humans</b> run away, but they are easy prey: <b>+10 energy</b> each.</li>
    <li><b>Zombies</b> are fast and hunt you. You can kill them, but they give you nothing.</li>
    <li><b>Vampires</b> show their energy above their heads. <span class="g">Green</span>: weaker than you. Catch them and take all of it. <span class="r">Red</span>: stronger. Run!</li>
    <li><b>Fly</b> turns you into a bat. It saves your life, but it burns energy fast. Fly at a house to rise over it, and land on the roof to be safe.</li>
  </ul>
  <p id="how"></p></details>
  <div class="foot"><a class="back" href="index.html">‹ Vampire Games</a><span id="ver"></span></div>
</div></div>
'''+s[b:]
css='''  #menu { background:#12050b; padding:0; display:block; }
  #hero { position:fixed; left:0; top:0; width:100%; height:56vh; object-fit:cover; object-position:51% 38%; -webkit-mask-image:linear-gradient(#000 72%,transparent); mask-image:linear-gradient(#000 72%,transparent); }
  .mcol { position:relative; box-sizing:border-box; max-width:520px; margin:0 auto; padding:calc(47vh - 26px) calc(22px + var(--sr)) calc(20px + var(--sb)) calc(22px + var(--sl)); }
  .mcol h1 { font-size:2.7rem; text-shadow:0 2px 18px #12050b,0 0 40px #12050b; } .mcol .best { margin:.2em 0 0; min-height:1.4em; }
  details { margin:14px 0; } summary { cursor:pointer; font-weight:700; padding:10px 0; font-size:.98rem; }
  @media (min-aspect-ratio:1/1) {
    #hero { width:58%; height:100%; object-position:50% 30%; -webkit-mask-image:linear-gradient(90deg,#000 76%,transparent); mask-image:linear-gradient(90deg,#000 76%,transparent); }
    .mcol { margin:0 0 0 56%; max-width:560px; min-height:100%; display:flex; flex-direction:column; justify-content:center; padding:calc(16px + var(--st)) calc(26px + var(--sr)) calc(16px + var(--sb)) 10px; }
  }
  @media (min-aspect-ratio:1/1) and (max-height:560px) { .mcol h1 { font-size:2rem; } .mcol .row { margin:5px 0; } .mcol .go { margin:8px 0; padding:12px; } .mcol .seg button { padding:7px 11px; } .mcol .best { font-size:.88rem; } details { margin:4px 0; } summary { padding:6px 0; } }
</style>'''
assert s.count('</style>')==1; s=s.replace('</style>',css)
open('head.html','w').write(s)
