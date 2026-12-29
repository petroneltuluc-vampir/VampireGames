# changes in the game for the longer ships
R='/home/user/vampiregames/'
def ed(f,L):
    t=open(R+f).read()
    for a,b in L:
        assert t.count(a)==1,(f,t.count(a),a[:120]); t=t.replace(a,b)
    open(R+f,'w').write(t)
ed('fleet.js',[
 ("rider(B, who, { hip: [0, .15, -.27], lean: .3, hands: [.2, .4, .35], legs: false, cape: 0 });\n      return { parts: [{}, { at: [.42, .03, 0], pair: true }], jets: [[0, .1, -1.9, 1.1]], jetCol: '#c8ff5a',",
  "rider(B, who, { hip: [0, .105, .43], lean: .3, hands: [.19, .355, 1.04], legs: false, cape: 0 });\n      return { parts: [{}, { at: [.42, .03, 0], pair: true }], jets: [[0, .08, -2.5, 1.05]], jetCol: '#c8ff5a',"),
 ("const a = [.13, .355, 1.205], b = [.158, .655, .905], c = [.222, .625, .69], d = [.262, .375, .76], m","const a = [.108, .292, 1.43], b = [.148, .585, .985], c = [.216, .562, .715], d = [.262, .356, .775], m"),
 ("rider(B, who, { hip: [0, .36, .42], lean: .1, hands: [.185, .47, .8], legs: false, cape: 0, wings: false });\n      return { parts: [{}], jets: [[0, .03, -1.95, 1.5], [-.655, -.105, -1.55, .55], [.655, -.105, -1.55, .55]], jetCol: '#ff9a4a' };",
  "rider(B, who, { hip: [0, .335, .42], lean: .1, hands: [.18, .445, .8], legs: false, cape: 0, wings: false });\n      return { parts: [{}], jets: [[0, .03, -2.62, 1.35], [-.59, -.085, -2.34, .5], [.59, -.085, -2.34, .5]], jetCol: '#ff9a4a' };"),
])
print('fleet.js ok')
