s=open('por.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r("nm.inputs[0].default_value=1.0","nm.inputs[0].default_value=1.7 if sss else 1.0")
r("v=rs.uniform(.22,.66","v=rs.uniform(.30,.85"); r("(0,0,-.0012))","(0,0,-.0022))")
r("E=np.ones((m,m,3))*[.80,.72,.68]","E=np.ones((m,m,3))*[.62,.53,.50]")
r(".5,9,(1,.28,.17)",".5,6,(1,.28,.17)")
r("red=cloth('red',(.30,.006,.012),.34,.4)","red=cloth('red',(.26,.005,.010),.5,.15)")
open('por.py','w').write(s)
