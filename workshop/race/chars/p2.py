s=open('chars.cpp').read()
def R(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b)
R("return .030f*fabsf(sinf(w*3.1f))+.013f*sinf(w*17)+.006f*sinf(w*41+v*2);","return .034f*fabsf(sinf(w*2.6f))+.011f*sinf(w*9.f);")
R("d=smax(d,-(d+.42f)-.0f,.05f);","d=smax(d,-(d+.34f),.05f);")
open('chars.cpp','w').write(s)
s=open('chars2.cpp').read()
R("for(int i=0;i<34;i++){ float a=i*2.39996f,r=sqrtf((i+.5f)/34)*1.45f;","hairCap(A,h,-.02f,.06f); for(int i=0;i<60;i++){ float a=i*2.39996f,r=sqrtf((i+.5f)/60)*1.6f;")
R("if(c.z>.55f&&c.y<.72f)continue;","if(c.z>.42f&&c.y<.80f)continue;")
R("ball(h,c,.25f+.03f*sinf(i*3.f))","ball(h,c,.22f+.03f*sinf(i*3.f))")
open('chars2.cpp','w').write(s)
r=open('render.h').read(); r=r.replace("i<150&&t<tmax","i<220&&t<tmax").replace("t+=d*.82f","t+=d*.7f"); open('render.h','w').write(r)
