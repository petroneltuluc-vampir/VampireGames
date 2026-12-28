p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/js/canyon.src.js'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("flip: e === 1, box","flip: e === 0, box"); rep("name: 'cliff', where: s + 1, flip: true,","name: 'cliff', where: s + 1,"); rep("name: 'arch', where: a.s,","name: 'arch', where: a.s, flip: true,"); rep("name: 'tower', where: s, box: box(56, 56), flip: true","name: 'tower', where: s, box: box(56, 56)")
open(p,'w').write(s)
