s=open('por.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r("sheet(cape,120,30,[red,blk],-.0035)","sheet(cape,120,30,[blk,red],.0035)")
r("a=k*2.02; side","a=k*1.68; side"); r("fl=.050+.085*float(side)","fl=.045+.075*float(side)"); r("math.copysign(.016*t*float(side),k)","math.copysign(.034*t*float(side)**2,k)")
r("[1.700,1.662,1.640,1.627,1.622,1.631,1.641]","[1.700,1.660,1.637,1.619,1.613,1.621,1.640]"); r("m=ss(-.003,.004,top-y)","m=ss(-.005,.006,top-y)")
r("rs.normal(0,.0045,len(ax))","rs.normal(0,.0075,len(ax))"); r("(.10,.08,.08),.80)","(.13,.10,.10),.72)")
open('por.py','w').write(s)
