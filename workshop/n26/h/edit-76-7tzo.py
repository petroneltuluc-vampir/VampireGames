W='/tmp/claude-0/s/419743353919/scratchpad/n26/wt/'
def edit(f,L):
    s=open(W+f,encoding='utf8').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(W+f,'w',encoding='utf8').write(s)
edit('fleet.js',[
 ("left = null, leftFoot = null, wings = true, arms = true } = {})","left = null, leftFoot = null, wings = true } = {})"),
 ("    if (B.own && !arms) P.l = B.own.l; // the arms would only look cut off\n",""),
 ("scale: .74, at: [0, .08, -.02], legs: false, cape: 0, wings: false, arms: false });","scale: .74, at: [0, .08, -.02], legs: false, cape: 0, wings: false });"),
])
edit('racing/helmet.js',[("l*b.y*smoothstep(.08, .5, q)*.35","l*b.y*smoothstep(.16, .7, q)*.3"),("h.lerp(tmp.setRGB(g, g, g), .2);","h.lerp(tmp.setRGB(g, g, g), .1);")])
edit('flight.html',[("multiplyScalar(hemi.intensity * 1.35); HELM.step","multiplyScalar(hemi.intensity * 1.35); { const l = H.amb.r * .3 + H.amb.g * .59 + H.amb.b * .11; if (l > 1.3) H.amb.multiplyScalar(1.3 / l); } HELM.step")])
