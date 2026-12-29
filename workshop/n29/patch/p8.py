F='/home/user/vampiregames/flight.html'; H=open(F,encoding='utf-8').read()
def sub(a,b,n=1):
    global H
    assert H.count(a)==n,(H.count(a),a[:90]); H=H.replace(a,b)
sub("  menu.scrollTop = note ? note.y : 0;\n","  const col = menu.querySelector('.mcol'); if (note) col.style.minHeight = note.h + 'px'; menu.scrollTop = note ? note.y : 0; // as high as it was, because some lines at the end are added later\n")
sub("{ track: sel, y: menu.scrollTop, want, at: Date.now() }","{ track: sel, y: menu.scrollTop, h: col.offsetHeight, want, at: Date.now() }")
sub("    ready() { if (ready) return; ready = true;","    ready() { if (ready) return; ready = true; col.style.minHeight = '';")
sub("  menu.querySelector('.mcol').addEventListener('click', e => { if (e.target === e.currentTarget","  col.addEventListener('click', e => { if (e.target === col")
open(F,'w',encoding='utf-8').write(H)
