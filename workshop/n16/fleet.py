# the game side of the new ships: fleet.js
p='/home/user/vampiregames/fleet.js'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
def line(start,new):
    "replaces the whole line that begins with start"
    global t
    i=t.index(start); assert t.count(start)==1,start; j=t.index('\n',i); t=t[:i]+new+t[j:]
line("  { id: 'insect', name: 'Insectoid'","  { id: 'needle', name: 'Needle fighter', ammo: 'spike', shoots: 'needles', text: 'It was not built. It grew.', paint: '#88a69c', trim: '#261438', light: '#d8f06a' },")
line("  { id: 'cube', name: 'Perfect cube'","  { id: 'cube', name: 'Ancient cube', ammo: 'aqua', shoots: 'turquoise plasma balls', text: 'Older than the stars. Nobody knows who switched it on.', paint: '#302f30', trim: '#2ff0e0', light: '#2fe4f0', hides: true },")
line("  { id: 'bat', name: 'Bat glider'","  { id: 'shoe', name: 'Flying horseshoe', ammo: 'ring', shoots: 'energy rings', text: 'Brings luck. Mostly to the driver.', paint: '#7c6e5a', trim: '#7a583c', light: '#ffb048' },\n  { id: 'heavy', name: 'Heavy fighter', ammo: 'rocket', shoots: 'rockets', text: 'Three tons of rockets and one small seat.', paint: '#54090b', trim: '#c45812', light: '#ffb45a' },")
sub("red: '#ff2f2f', ring: '#d08aff',","aqua: '#2ff0e0', ring: '#ffc04a', rocket: '#ff7a3a',")
# the clear wing of the insect ship is no longer needed
i=t.index("  // a clear wing of the insect: a net of points"); j=t.index("  // the skin of one vehicle in the colours of its racer"); t=t[:i]+t[j:]
i=t.index("    insect(B, who, C, G) {"); j=t.index("    egg(B, who, C) {"); t=t[:i]+"""    needle(B, who) { // grown, not built: the wings bend a little, like the fins of a ray
      rider(B, who, { hip: [0, .22, -.28], lean: .35, hands: [.2, .42, .35], legs: false, cape: 0 });
      return { parts: [{}, { at: [.42, .03, 0], pair: true }], jets: [[0, .1, -1.9, 1.1]], jetCol: '#c8ff5a', anim: (t, v, n) => { const a = .015 + Math.sin(t * .0031) * .045; n[1][0].rotation.z = a; n[1][1].rotation.z = -a; } };
    },
"""+t[j:]
i=t.index("    cube(B, who, C) { // black edges"); j=t.index("    bat(B, who) {"); k=t.index("    squid(B, who) {",j); t=t[:i]+"""    cube(B, who, C) { // old stone with a deep round light on every side; the rings in front of the lights turn. In capture the flag the light has the colour of the team
      return { parts: [{}, { at: [0, .42, 0] }, { at: [0, .42, 0] }, { at: [0, .42, 0] }], jets: [[0, -.5, 0, 1.4]], jetCol: C.team || '#38e8ee', anim: (t, v, n) => { n[1][0].rotation.z = t * .0005; n[2][0].rotation.x = -t * .00042; n[3][0].rotation.y = t * .0006; } };
    },
    shoe(B, who) { // the driver sits on a floating disc in the middle, the ring of windows turns round it
      rider(B, who, { hip: [0, .3, .2], lean: .06, hands: [.33, .5, .68], feet: [.2, .06, .64], knee: .2, cape: .6 });
      return { parts: [{}, { at: [0, 0, .42] }], jets: [[-1.095, -.115, -1.12, .8], [1.095, -.115, -1.12, .8]], jetCol: '#ffb45a', anim: (t, v, n) => { n[1][0].rotation.y = t * .0011; } };
    },
    heavy(B, who) { // armour, guns, rockets; the windscreen is made of flat panes
      const a = [.13, .355, 1.205], b = [.158, .655, .905], c = [.222, .625, .69], d = [.262, .375, .76], m = p => [-p[0], p[1], p[2]], g = new THREE.BufferGeometry(), P = [], quad = (p, q, r, s) => P.push(...p, ...q, ...r, ...p, ...r, ...s); quad(a, b, m(b), m(a)); quad(a, d, c, b); quad(m(a), m(b), m(c), m(d)); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals(); g.userData.noInk = true; B.put('glass', null, g);
      rider(B, who, { hip: [0, .36, .42], lean: .1, hands: [.185, .47, .8], legs: false, cape: 0, wings: false });
      return { parts: [{}], jets: [[0, .03, -1.95, 1.5], [-.655, -.105, -1.55, .55], [.655, -.105, -1.55, .55]], jetCol: '#ff9a4a' };
    },
"""+t[k:]
# team colours
i=t.index("    if (team) { const T = new THREE.Color(team);"); j=t.index('\n',i); t=t[:i]+"""    if (team) {
      const T = new THREE.Color(team), W = new THREE.Color('#ffffff'), own = k => new THREE.Color(K[k]); C.paint = T; let b = '#f4f4f0';
      if (K.id === 'egg') C.paint = T.clone().lerp(new THREE.Color('#e8ecf4'), .55), b = null; else if (K.id === 'cube') C.light = T.clone().lerp(W, .1), b = null; else if (K.id === 'skull' || K.id === 'trex') b = T, C.paint = own('paint').lerp(T, .62);
      else if (K.id === 'needle') C.paint = own('paint').lerp(T, .72), b = null; else if (K.id === 'shoe') C.paint = own('paint').lerp(T, .8), b = own('trim').lerp(T, .72); else if (K.id === 'heavy') b = T.clone().lerp(W, .5);
      if (b && !trim) C.trim = b;
    }"""+t[j:]
sub("K.id === 'cube' ? .06 : .3","K.id === 'cube' ? .12 : .3")
sub("C.skin = { a: paint || team ? C.paint : null, b: trim || team ? C.trim : null, light: C.light };","C.skin = { a: paint || team ? C.paint : null, b: trim || (team && !['egg', 'cube', 'needle'].includes(K.id)) ? C.trim : null, light: C.light };")
# lamps with a pattern: the light of the cube is as bright as its picture
sub("uL: { value: l } });","uL: { value: l }, uP: { value: id === 'cube' ? 1 : 0 } });")
sub("uniform vec4 uA, uB; uniform vec3 uL;","uniform vec4 uA, uB; uniform vec3 uL; uniform float uP;")
sub("diffuseColor.rgb *= 1. - lamp; totalEmissiveRadiance += uL*lamp*1.15 + diffuseColor.rgb*.24;","vec3 light = uL*1.15; if (uP > 0.) light = uL*min(shade*2., 1.3) + vec3(smoothstep(.5, 1., shade)*.6); diffuseColor.rgb *= 1. - lamp; totalEmissiveRadiance += light*lamp + diffuseColor.rgb*.24;")
open(p,'w').write(t); print('ok',len(t))
