F='/home/user/vampiregames/flight.html'; H=open(F,encoding='utf-8').read()
def sub(a,b,n=1):
    global H
    assert H.count(a)==n,(H.count(a),a[:90]); H=H.replace(a,b)
sub("  drawn++; shown++; if (drawn === 3) MENU.ready(); // by now everything has been drawn once: a race can begin without a stop\n","  drawn++; shown++;\n")
sub("setTimeout(() => { if (!document.hidden) MENU.ready(); }, 4000); // in case nothing can be drawn","MENU.ready();")
sub("      await pause(); if (MENU.wanted) break;","      await pause(); if (S.state !== 'menu') break;")
sub("and the menu can be used meanwhile. Whoever has tapped Fly already gets everything at once.","and the menu can be used meanwhile. When a race begins, the rest comes at once.")
sub("    get wanted() { return !!want; },\n","")
sub("setTimeout(others, 1200); } }; // the world is there","setTimeout(others, 2500); } }; // the world is there")
open(F,'w',encoding='utf-8').write(H)
