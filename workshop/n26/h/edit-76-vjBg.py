f='/tmp/claude-0/s/419743353919/scratchpad/n26/wt/flight.html'; s=open(f,encoding='utf8').read()
a="  #bars b { position:relative; display:block; text-align:center; font-size:.74rem; line-height:17px; text-shadow:0 1px 2px #000,0 0 3px #000; }\n"; assert s.count(a)==1
s=s.replace(a,a+"""  @media (min-aspect-ratio:5/4) { /* in the helmet the displays sit on the breath guard, and the view stays free. 64vw - 75vh is its width */
    .hud.inside #bars { --w:max(196px,min(380px,max(20vw,64vw - 75vh) - 16px)); display:flex; gap:5px; width:var(--w); bottom:max(min(11vh,6.4vw)*.42,env(safe-area-inset-bottom) + 15px); } .hud.inside #bars div { flex:1; margin:0; }
    .hud.inside #prog { left:50%; right:auto; width:max(196px,min(380px,max(20vw,64vw - 75vh) - 16px)); margin-left:calc(max(196px,min(380px,max(20vw,64vw - 75vh) - 16px))/-2); bottom:max(6px,env(safe-area-inset-bottom)); height:5px; }
  }
""")
open(f,'w',encoding='utf8').write(s)
