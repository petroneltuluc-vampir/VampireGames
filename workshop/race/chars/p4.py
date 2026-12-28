import re
t=open('chars2.cpp').read(); L=t.split('\n')
for i,l in enumerate(L):
    if l.startswith('static void ramMap'):
        l=l.replace("F.lidU=.24f;F.lidL=.5f;F.tilt=.16f;F.brow=1.45f;","F.lidU=.16f;F.lidL=.40f;F.tilt=.34f;F.brow=1.9f;F.brows=false;").replace("F.nose=1.25f","F.nose=.88f").replace("ramHorns(A,q,1.f);","ramHorns(A,(q-V(.10f,.04f,-.04f))*(1/1.32f),1.f); for(int k=0;k<2;k++) A.add(TOOTH,bez(q,V(.165f,-.44f,.86f),V(.185f,-.64f,.93f),V(.160f,-.86f,.88f),.056f,.005f)); A.add(BROW,bez(q,V(.09f,.26f,1.0f),V(.34f,.50f,.92f),V(.74f,.66f,.52f),.085f,.014f)+.005f*sinf(q.x*45-q.y*50)); for(int k=0;k<2;k++) A.add(HORN,cone(q,V(.44f+.05f*k,-.62f+.24f*k,.42f-.06f*k),V(.60f+.12f*k,-.76f+.24f*k,.52f-.02f*k),.055f,.006f),.03f);")
        assert 'BROW,bez' in l and '1/1.32f' in l; L[i]=l
    if '{{"ramor"' in l:
        L[i]=l.replace('RGB(176,96,84),RGB(120,50,50),RGB(110,34,40),RGB(90,20,30),RGB(228,220,206),RGB(255,196,30)','RGB(98,8,22),RGB(62,4,18),RGB(60,4,30),RGB(50,2,14),RGB(134,130,142),RGB(255,190,20)').replace('RGB(196,170,130)','RGB(50,42,42)').replace(',org,vio,',',org*.8f,vio*.8f,').replace(',.96f,-.86f}',',.88f,-.80f}')
    if l.startswith('static V ramPaint'):
        L[i]=l.replace("c=basicPaint(m,p,c);","c=basicPaint(m,p,c); if(C->L.horn.x<.1f){ if(m==BROW) return V(.012f,.008f,.012f); V h=toHead(p); if(m==SKIN){ c=c*mixf(.6f,1.12f,ss(.3f,.65f,fbm(h*3.f))); } if(m==HORN) c=mix(c,V(.22f,.13f,.08f),.5f*ss(.45f,.75f,fbm(h*V(5,14,5)))); }")
open('chars2.cpp','w').write('\n'.join(L))
