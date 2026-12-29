W='/tmp/claude-0/s/419743353919/scratchpad/n26/wt/'
def edit(f,L):
    s=open(W+f,encoding='utf8').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(W+f,'w',encoding='utf8').write(s)
edit('fleet.js',[
 ("left = null, leftFoot = null, wings = true } = {})","left = null, leftFoot = null, wings = true, arms = true } = {})"),
 ("    for (const sd of [-1, 1]) {\n      const H = sd < 0 && left ? left : hands,","    if (B.own && !arms) P.l = B.own.l; // the arms would only look cut off\n    for (const sd of [-1, 1]) {\n      const H = sd < 0 && left ? left : hands,"),
 ("scale: .74, at: [0, .08, -.02], legs: false, cape: 0, wings: false });","scale: .74, at: [0, .08, -.02], legs: false, cape: 0, wings: false, arms: false });"),
])
