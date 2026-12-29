F='/home/user/vampiregames/flight.html'; s=open(F).read()
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
s=sub(s,"other = (x, z) => x * nx + z * nz < .8; let want;","other = (x, z) => x * nx + z * nz < .75; let want;") # a row of round things beside each other (the hulls of the ships) is no corner
s=sub(s,"APP_VERSION = '57'","APP_VERSION = '58'")
open(F,'w').write(s); print('ok')
