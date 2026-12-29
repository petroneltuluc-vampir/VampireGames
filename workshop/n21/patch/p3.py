import sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:110]); sys.exit(1)
    s=s.replace(a,b)
rep("const wrapA0 = a => Math.atan2(Math.sin(a), Math.cos(a));\n","const wrapA0 = a => Math.atan2(Math.sin(a), Math.cos(a));\nconst inBend = i => { const a = ((i - 14) % LOOP + LOOP) % LOOP, b = (i + 14) % LOOP; return Math.abs(wrapA0(Math.atan2(PATH_TX[b], PATH_TZ[b]) - Math.atan2(PATH_TX[a], PATH_TZ[a]))) > .24; }; // here nothing stands in the middle of the road\n")
rep("HIGH.push([f, a + L + 18, 19], [f, a + 30, 0]); clearway(f, a + L, a + 145); }","HIGH.push([f, a + L + 18, 19], [f, a + 30, 0]); clearway(f, a + L, a + 200); }")
rep("addDeck(f, a + 74, a + 122, [[0, 9], [14, 9], [48, 0]]); HIGH.push([f, a + 62, 16]); }","addDeck(f, a + 74, a + 122, [[0, 9], [14, 9], [48, 0]]); HIGH.push([f, a + 62, 16]); clearway(f, a + 122, a + 165); }")
rep("[[0, 8.6], [14, 8.8], [48, 0]]); HIGH.push([f, a + 60, 15]);","[[0, 8.6], [14, 8.8], [48, 0]]); HIGH.push([f, a + 60, 15]); clearway(f, a + 120, a + 165);")
rep("clearway(f, a + 50, a + 130); if (SHROOM)","clearway(f, a + 50, a + 215); if (SHROOM)")
rep("clearway(f, a + L, Math.min(e, a + L + 80));","clearway(f, a + L, a + L + 135);")
rep("if (d < 2.2 || nearGate(idx)) continue; prob = .085; }","if (d < (inBend(idx) ? 4.4 : 2.2) || nearGate(idx)) continue; prob = .085; }")
rep("if (on && near || d < HALF_W + 4 && nearCut(x, z, 7.5)) continue;","if (on && (near || !CTF && inBend(idx)) || d < HALF_W + 4 && nearCut(x, z, 7.5)) continue;")
rep("if (d < HALF_W) { if (nearGate(idx)) continue; prob = d < 2.4 ? 0.07 : 0.13; }","if (d < HALF_W) { if (nearGate(idx) || d < 4.4 && inBend(idx)) continue; prob = d < 2.4 ? 0.07 : 0.13; }")
rep("nearGate(trailIndex(x, z)) || nearCut(x, z, 7) : road < HALF_W + 3)","nearGate(trailIndex(x, z)) || road < 5 && inBend(trailIndex(x, z)) || nearCut(x, z, 7) : road < HALF_W + 3)")
open(F,'w',encoding='utf-8').write(s); print('ok')
