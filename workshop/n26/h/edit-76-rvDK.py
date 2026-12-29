W='/tmp/claude-0/s/419743353919/scratchpad/n26/wt/'
def edit(f,L):
    s=open(W+f,encoding='utf8').read()
    for a,b,n in L:
        assert s.count(a)==n,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(W+f,'w',encoding='utf8').write(s)
cam="      <li>The camera <b>Low</b> or <b>High</b> shows your vehicle from behind. <b>Helmet</b> shows the race through the eyes of your driver.</li>\n"
edit('flight.html',[
 ("      <li>No tilt sensor? Then hold the left or the right side of the screen to steer.</li>\n","      <li>No tilt sensor? Then hold the left or the right side of the screen to steer.</li>\n"+cam,1),
 ("Press Esc to pause and C to change the camera.</li>\n","Press Esc to pause and C to change the camera.</li>\n"+cam,1),
 ("beamOn(r, null, e); if (NET.role","beamOn(r, null, e); if (r.me && HELM?.on) HELM.flash(r.col, .4); if (NET.role",1),
 ("const APP_VERSION = '55';","const APP_VERSION = '56';",1),
])
