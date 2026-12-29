F='/home/user/vampiregames/flight.html'; H=open(F,encoding='utf-8').read()
def sub(a,b,n=1):
    global H
    assert H.count(a)==n,(H.count(a),a[:90]); H=H.replace(a,b)
sub("  #menu.first > * { visibility:hidden; } /*", "  #menu.first > * { opacity:0; } #menu.first:not(.again) > * { pointer-events:none; } /*")
sub("@view-transition { navigation:auto; } ", "@view-transition { navigation:auto; } ::view-transition { pointer-events:none; } ")
sub("  menu.classList.add('first'); { const show", "  menu.classList.add('first'); menu.classList.toggle('again', !!note); { const show")
sub("  // until its pictures are ready, the page stays empty (not for long): so the page before can stand until then", "  // until its pictures are ready, the page stays empty (not for long): so the page before can stand until then. If that was this menu too, taps count already")
sub("later(1000); else hop", "later(1800); else hop")
open(F,'w',encoding='utf-8').write(H)
