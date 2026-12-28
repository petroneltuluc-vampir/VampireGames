// a blue seed becomes a bubble around the bike; it stops one hit
const bubbleMat = CTF && new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uT: GT },
  vertexShader: 'varying vec3 vN; varying vec3 vP; varying vec3 vO; void main(){ vO = position; vN = normalize(normalMatrix*normal); vec4 p = modelViewMatrix*vec4(position, 1.); vP = p.xyz; gl_Position = projectionMatrix*p; }',
  fragmentShader: 'varying vec3 vN; varying vec3 vP; varying vec3 vO; uniform float uT; void main(){ float f = pow(1. - abs(dot(normalize(vN), normalize(vP))), 2.2), a = atan(vO.x, vO.z), w = pow(.5 + .5*sin(a*3. + vO.y*5. - uT*2.5), 8.); gl_FragColor = vec4(vec3(.12, .42, 1.)*(f*1.1 + w*.16 + .035), 1.); }' });
const bubbleGeo = CTF && new THREE.SphereGeometry(1, 28, 18);
function shieldsDraw() {
  for (const f of FLAGS) f.mesh.visible = !(f.at === 'held' && racerById(f.by)?.me && camK < .8); // my own flag must not fill the picture when the camera is close
  for (const r of RACE.list) { const o = r.me ? S : r, on = !!o.shield && !r.gone; if (!r.me && !ownBike(r)) { if (r.hadShield && !on && !r.gone) { const p = posOf(r); burst(2, p.x, p.y + .4, p.z); if (Math.hypot(p.x - S.x, p.z - S.z) < 60) sfx.shield(false); } r.hadShield = on; } /* broken on another device */ if (on && !o.bubble) { o.bubble = new THREE.Mesh(bubbleGeo, bubbleMat); o.bubble.renderOrder = 7; scene.add(o.bubble); } if (o.bubble) { o.bubble.visible = on; if (on) { const p = posOf(r); o.bubble.position.set(p.x, p.y + .5, p.z); o.bubble.rotation.y = p.yaw; o.bubble.scale.set(1.75, 1.45, 2.7); } } }
}
function shieldStops(r, by) { // was this hit stopped?
  const o = r.me ? S : r; if (!o.shield) return false; o.shield = 0; const p = posOf(r); burst(2, p.x, p.y + .4, p.z);
  if (r.me) { sfx.shield(false); showMsg('Your shield held!', 'It is used up now', 1.3); showItems(); } else if (racerById(by)?.me) { sfx.shield(false); showMsg(r.name + ' had a shield', '', 1.1); }
  return true;
}
