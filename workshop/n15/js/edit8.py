p='canyon.src.js'; t=open(p).read()
a=t.index("    const L = []; let bx = BLOW[2] + 4, by = TH * 2 + 10, bh = 0;"); b=t.index("\n",a)
t=t[:a]+"""    const L = [], X0 = BLOW[2] + 4, SHELF = [[X0 + TW + 4, 0, TH * 2 + 8], [X0, TH * 2 + 10, AH]].map(([x, y, y1]) => ({ x, x0: x, y, y1, h: 0 })); // two places on the light picture that are filled row by row
    const box = (w, h) => { w = Math.ceil(w); h = Math.ceil(h); for (const s of SHELF) { if (s.x0 + w + 2 > AW) continue; if (s.x + w + 2 > AW) { if (s.y + s.h + 3 + h > s.y1) continue; s.x = s.x0; s.y += s.h + 3; s.h = 0; } if (s.y + h > s.y1) continue; const b = [s.x, s.y, w, h]; s.x += w + 3; s.h = Math.max(s.h, h); return b; } throw new Error('light picture is full'); };"""+t[b:]
assert t.count("g.n / 190")==1; t=t.replace("g.n / 190","g.n / 155"); open(p,'w').write(t)
