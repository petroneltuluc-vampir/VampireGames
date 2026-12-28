p='canyon.src.js'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
i=t.index("for (const q of SPANS) { const n = 23, m = 19"); j=t.index("{ name: 'arch', flip: false }",i); t=t[:j]+"{ name: 'arch', flip: true }"+t[j+len("{ name: 'arch', flip: false }"):]
sub("return [lerp(a[0], k * 1.02, r), lerp(a[1], k * .93, r), lerp(a[2], k * .82, r)]; };","const e = noise(x / 8 + 50, z / 9) * noise(x / 31, z / 31 + 12); return [lerp(a[0], k * lerp(1, .86, e), r), lerp(a[1], k * lerp(.83, .66, e), r), lerp(a[2], k * lerp(.68, .5, e), r)]; }; // bare rock, browner than the sand below")
open(p,'w').write(t)
p='export.mjs'; t=open(p).read()
sub("for(let j=0;j<q.m-1;j++){const a=i*q.m+j","for(let j=0;j<q.m-1-(q.name==='rim');j++){const a=i*q.m+j")
open(p,'w').write(t); print('ok')
