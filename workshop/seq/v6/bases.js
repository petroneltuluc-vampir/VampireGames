// ---------------------------------------------------------------- the forest: the two bases and their flags
const FLAGS = CTF ? TEAMS.map((T, k) => {
  const y = groundH(T.x, T.z), col = new THREE.Color(T.col), rg = mulberry(300 + k), geo = new THREE.CylinderGeometry(1, 1, 1, 24, 1, true); geo.translate(0, .5, 0); T.y = y;
  const beam = beamMat(T.col), bm = new THREE.Mesh(geo, beam); bm.scale.set(2.6, 240, 2.6); bm.position.set(T.x, y, T.z); bm.renderOrder = 6; scene.add(bm); beam.uniforms.a.value = .9;
  const flat = (g, mat, up) => { const m = new THREE.Mesh(g, mat); m.rotation.x = -Math.PI / 2; m.position.set(T.x, y + up, T.z); m.renderOrder = 2; scene.add(m); return m; };
  const lit = (o, map) => new THREE.MeshBasicMaterial({ color: T.col, map, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
  flat(new THREE.PlaneGeometry(52, 52), lit(.13, texGlow), .5); flat(new THREE.RingGeometry(8.4, 9, 64), lit(.9), .45); flat(new THREE.RingGeometry(3.1, 3.4, 48), lit(.7), .45);
  // six standing stones covered in moss, with a line of light in the team's colour
  const stone = mossy(new THREE.MeshLambertMaterial({ color: '#77787a' }), { up: 1.3, low: .9, reach: 4, patchy: 1.3, start: .5 }), strip = new THREE.MeshBasicMaterial({ color: T.col, toneMapped: false });
  for (let s = 0; s < 6; s++) {
    const a = (s + .5) / 6 * Math.PI * 2, x = T.x + Math.cos(a) * 17, z = T.z + Math.sin(a) * 17, h = 6 + rg() * 3.5, g = new THREE.Group(), m = new THREE.Mesh(new THREE.CylinderGeometry(.75, 1.35, h, 9, 8), stone), p = m.geometry.attributes.position;
    for (let i = 0; i < p.count; i++) { const f = .82 + .36 * vnoise(p.getX(i) * 1.7 + s * 9, p.getY(i) * .9 + p.getZ(i)); p.setX(i, p.getX(i) * f); p.setZ(i, p.getZ(i) * f * .75); } m.geometry.computeVertexNormals(); m.castShadow = m.receiveShadow = true;
    const l = new THREE.Mesh(new THREE.BoxGeometry(.16, h * .55, .1), strip); l.position.set(0, h * .04, -1.02); g.add(m, l, inked(m)); g.position.set(x, groundH(x, z) + h / 2 - .5, z); g.rotation.y = Math.atan2(x - T.x, z - T.z); scene.add(g); collAdd(x, z, 1.05);
  }
  // the flag: a pole, a cloth that waves, a glow, and a sign that shows through the trees
  const f = { k, at: 'home', by: null, x: T.x, z: T.z, y, t: 0, lock: null, lockT: 0, safe: 0, beam }, g = f.mesh = new THREE.Group();
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(.06, .08, 5, 8), new THREE.MeshPhongMaterial({ color: '#e8e4da', shininess: 80 })); pole.position.y = 2.5; g.add(pole);
  const tex = canvasTex(256, 160, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(0,0,0,.72)'; c.translate(w / 2, h / 2); for (let i = 0; i < 3; i++) { c.save(); c.rotate(i * Math.PI * 2 / 3 - .5); c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(12, -34, 48, -40, 66, -16); c.bezierCurveTo(50, 6, 22, 8, 0, 0); c.fill(); c.restore(); } });
  const cloth = new THREE.Mesh(new THREE.PlaneGeometry(3, 1.9, 14, 4).translate(1.5, 0, 0), new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { uT: GT, map: { value: tex }, c: { value: col }, wind: { value: 1 } },
    vertexShader: 'varying vec2 vU; varying float vW; uniform float uT; uniform float wind; void main(){ vU = uv; vec3 p = position; float k = p.x/3.; float a = p.x*2.6 - uT*7.*wind; p.z += sin(a)*.28*k; p.y += sin(a*.7 + 1.)*.1*k - .22*k*k*(2. - wind); vW = cos(a)*k; gl_Position = projectionMatrix*modelViewMatrix*vec4(p, 1.); }',
    fragmentShader: 'varying vec2 vU; varying float vW; uniform sampler2D map; uniform vec3 c; void main(){ float m = texture2D(map, vU).r; gl_FragColor = vec4(c*(.25 + 1.05*m)*(.95 + .3*vW), 1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}' }));
  cloth.position.y = 3.95; g.add(cloth); f.wind = cloth.material.uniforms.wind;
  const gl = new THREE.Sprite(new THREE.SpriteMaterial({ map: texGlow, color: T.col, transparent: true, opacity: .4, depthWrite: false, blending: THREE.AdditiveBlending })); gl.scale.set(7, 7, 1); gl.position.y = 3.4; g.add(gl); scene.add(g);
  const st = canvasTex(64, 64, (c, w) => { c.lineJoin = 'round'; c.lineWidth = 7; c.strokeStyle = 'rgba(8,12,10,.85)'; c.beginPath(); c.moveTo(16, 58); c.lineTo(16, 8); c.lineTo(54, 20); c.lineTo(16, 34); c.stroke(); c.fillStyle = T.col; c.fill(); c.lineWidth = 3.5; c.strokeStyle = '#fff'; c.beginPath(); c.moveTo(16, 58); c.lineTo(16, 8); c.lineTo(54, 20); c.lineTo(16, 34); c.stroke(); });
  f.sign = new THREE.Sprite(new THREE.SpriteMaterial({ map: st, transparent: true, depthTest: false, depthWrite: false, fog: false, opacity: .92 })); f.sign.renderOrder = 9; f.sign.visible = false; scene.add(f.sign);
  return f;
}) : [];
