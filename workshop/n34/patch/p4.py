R='/home/user/vampiregames/'
class F:
    def __init__(s,n): s.n=R+n; s.t=open(s.n).read()
    def rep(s,a,b,n=1):
        c=s.t.count(a); assert c==n,(c,a[:120]); s.t=s.t.replace(a,b)
    def save(s): open(s.n,'w').write(s.t)
f=F('fleet.js')
f.rep("gun: [0, .2, 1.95], ray: 1, over: 1,","gun: [0, .2, 1.95], ray: 1, over: .6,")
f.rep("gun: [0, .42, 1.1], ray: 2, over: .5,","gun: [0, .42, 1.1], ray: 2,")
f.rep("leftFoot: null","leftFoot: null",0)
f.rep("yaw: 1.15, at: [0, 0, -.05], arms: false }); return { parts: [{}], jets: [[-.205, -.17, -1.64, .6]","yaw: 1.15, at: [0, 0, -.05], arms: false }); return { eye: B.eye && [0, B.eye[1], B.eye[2]], parts: [{}], jets: [[-.205, -.17, -1.64, .6]") # over the middle of the board, so that its nose and the ray are in the middle of the picture
f.save()
f=F('flight.html')
f.rep("const K = carOf(bike.userData.car), long = K.cam || 0, back = lerp(7.2 + 2 * long, 14.5 + long, far), up = lerp(2.6 + 2.1 * long + (K.over || 0), 7.6, far) + 1.3 * still;","const K = carOf(bike.userData.car), long = K.cam || 0, over = K.over || 0, back = lerp(7.2 + 2 * long, 14.5 + long, far), up = lerp(2.6 + 2.1 * long + over, 7.6, far) + 1.3 * still;")
f.rep("look.set(S.x + fx * lerp(8, 16, far), S.y + lerp(1 - 1.7 * long, 4.2, far),","look.set(S.x + fx * lerp(8, 16, far), S.y + lerp(1 - 1.7 * long - .5 * over, 4.2, far),")
f.rep("gV.set(eyes ? V.eye[0] : side, up, ahead)","gV.set(side, up, ahead)")
f.rep("// out of the middle of the vehicle, also when it leans; through the eyes of the driver out of the middle of the picture","// out of the middle of the vehicle, also when it leans")
f.rep("r.col, .34, .17, .75, b.end ? 0 : -1e-3)","r.col, .36, .13, .8, b.end ? 0 : -1e-3)")
f.rep("r.col, .4, .19, .8, b.end ? .22 : -.22)","r.col, .42, .16, .8, b.end ? .22 : -.22)")
f.save()
