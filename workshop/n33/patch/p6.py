# the openings where the road is free on both sides, the shield runs diagonally
p='/home/user/vampiregames/racing/courses.js'; s=open(p).read()
a="flag: { bases: [1000, 2380], gates: [92, 1508], deep: [30, 18], line: [[[-405, 6], [-340, 4]], 1, [[-190, -6], [-80, 6], [0, 9], [80, 6], [190, -8]], 0, [[405, -20]]] }"
assert s.count(a)==1
s=s.replace(a,"flag: { bases: [360, 1820], gates: [35, 1296], deep: [[36, 36], [36, 26]], line: [[[-405, 92], [-220, 96]], 1, [[-60, 56], [0, 12], [80, 0], [200, -40]], 0, [[405, -84]]] }")
open(p,'w').write(s)
p='/home/user/vampiregames/racing/front.js'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
rep("half: HALF, deep: F.deep }; })", "half: HALF, deep: F.deep[k] }; })")
rep("F.deep: how far a court reaches [against the course, along it].", "F.deep: for each opening, how far its court reaches [against the course, along it].")
open(p,'w').write(s)
