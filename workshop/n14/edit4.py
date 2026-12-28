B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/'
def ed(p,R):
    t=open(B+p).read()
    for a,b in R: assert t.count(a)==1,(p,t.count(a),a[:110]); t=t.replace(a,b)
    open(B+p,'w').write(t)
ed('cc/star.cpp',[
 # no horns: the brow blade ends in a short point that lies close to the helmet
 ("HS.push_back(strand({onto(H,V(.72f,9.16f,.74f),-.01f),V(.86f,9.34f,.44f),V(FEM?.94f:1.02f,FEM?9.62f:9.72f,-.02f)},{.054f,.040f,.005f},20));","HS.push_back(strand({onto(H,V(.72f,9.16f,.74f),-.005f),V(.80f,9.25f,.50f),V(.84f,9.36f,.22f)},{.052f,.034f,.005f},14));"),
 # the crest: one saw-toothed blade, two small teeth on each side
 ("bl(BL,9.02f,1.02f,9.72f,.98f,.150f,.040f); bl(BL,9.22f,.74f,10.22f,.44f,.190f,.046f); bl(BL,9.32f,.34f,10.58f,-.24f,.220f,.050f); bl(BL,9.32f,-.12f,10.50f,-1.00f,.210f,.048f); bl(BL,9.18f,-.52f,10.05f,-1.52f,.180f,.042f); bl(BS,9.10f,.62f,9.72f,.34f,.110f,.030f); bl(BS,9.16f,.22f,9.94f,-.24f,.130f,.034f); bl(BS,9.12f,-.22f,9.82f,-.84f,.120f,.032f); }",
  "bl(BL,8.98f,1.00f,9.62f,1.02f,.200f,.044f); bl(BL,9.14f,.72f,10.02f,.62f,.270f,.054f); bl(BL,9.20f,.32f,10.42f,-.02f,.330f,.060f); bl(BL,9.18f,-.12f,10.40f,-.78f,.330f,.058f); bl(BL,9.06f,-.48f,9.98f,-1.36f,.260f,.050f); bl(BS,9.08f,.48f,9.60f,.18f,.150f,.034f); bl(BS,9.10f,.02f,9.66f,-.48f,.160f,.034f); }"),
 # the woman's crown: seven broad rays
 ("else { star4(A,Sst,p,Pstar,.62f,GOLD,0,.03f); V w=Sst.in(p);","""else { V w=Sst.in(p); if(len(w)<1.9f){ static const float RA[]={0,.50f,-.50f,1.02f,-1.02f,1.62f,-1.62f,2.42f,-2.42f,3.14159f},RL[]={1.40f,1.08f,1.08f,.82f,.82f,.60f,.60f,.32f,.32f,.44f}; for(int i=0;i<10;i++){ float c=cosf(RA[i]),s=sinf(RA[i]); float x=w.x*c-w.y*s,y=w.x*s+w.y*c; const float L=RL[i],hw=.050f+.052f*L; Poly K={0,L,hw,.13f,0,-.10f,-hw,.13f}; float e=inP(x,y,K); if(e<.3f) A.add(GOLD,(fabsf(w.z-.03f)+.85f*e)/1.3124f); } }"""),
 ("(void)sk; Sdr=Seat(H,","(void)sk; Pst2=Pstar; Sdr=Seat(H,"),
])
ed('py/star.py',[
 ("rgb('161a5c') if F_ else rgb('333d6c')","rgb('242c86') if F_ else rgb('46527f')"),
 ("suit=porcelain('suit',rough=.38,coat=.25)","suit=porcelain('suit',rough=.34,film=0.,coat=.45)"),
 ("s.lashes(hb,up=.135,low=.040,n=110,r=.0021)","s.lashes(hb,up=.105,low=.0,n=110,r=.0028)"),
])
ed('py/faces.py',[
 ("h.e('eye-*-slit:.40 eyebrows-*-down:.80 eyebrows-*-extern-up:.75 mouth-depression:.38 mouth-compression:.12 nose-*-elevation:.20'); return h","h.e('eye-*-slit:.78 eyebrows-*-down:1.0 eyebrows-*-extern-up:.80 mouth-depression:.34 mouth-compression:.22 nose-*-elevation:.25'); return h"),
 ("h.e('eye-*-slit:.40 eyebrows-*-down:1.05","h.e('eye-*-slit:.50 eyebrows-*-down:1.10"),
 ("a,rot=(.20,.05) if F else (.06,.02)","a,rot=(.13,.10) if F else (.06,.05)"),
])
ed('cc/moon.cpp',[
 # thorns, not horns
 ("B(V(.72f,9.22f,.86f),V(.88f,9.40f,.50f),V(1.00f,9.72f,.02f),.054f*w,.004f,.055f,12);","B(V(.72f,9.22f,.86f),V(.84f,9.36f,.56f),V(.93f,9.56f,.22f),.050f*w,.004f,.055f,10);"),
])
