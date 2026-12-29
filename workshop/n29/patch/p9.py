F='/home/user/vampiregames/flight.html'; H=open(F,encoding='utf-8').read()
def sub(a,b,n=1):
    global H
    assert H.count(a)==n,(H.count(a),a[:90]); H=H.replace(a,b)
sub("  const col = menu.querySelector('.mcol'); if (note) col.style.minHeight = note.h + 'px'; menu.scrollTop = note ? note.y : 0; // as high as it was, because some lines at the end are added later\n",
    "  const col = menu.querySelector('.mcol'), there = () => { menu.scrollTop = note ? note.y : 0; }; if (note) col.style.minHeight = note.h + 'px'; there(); // as high as it was, because some lines at the end are added later\n")
sub("  // until its pictures are ready, the page stays empty","  // until its pictures and letters are ready, the page stays empty")
sub("{ const show = () => { menu.classList.remove('first'); requestAnimationFrame","{ const show = () => { if (!menu.classList.contains('first')) return; if (note) there(); menu.classList.remove('first'); requestAnimationFrame")
sub("Promise.all(all(stage, 'img').map(i => i.getAttribute('src') && i.decode().catch(() => {}))).then(show);","Promise.all([...all(stage, 'img').map(i => i.getAttribute('src') && i.decode()), ...['800 1em \"Bricolage Grotesque\"', '400 1em Figtree'].map(f => document.fonts.load(f))].map(x => Promise.resolve(x).catch(() => {}))).then(show);")
open(F,'w',encoding='utf-8').write(H)
