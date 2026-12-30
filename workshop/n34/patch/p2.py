# one proper ray instead of three cones inside each other: white in the middle, then its colour, then a soft glow. Pulses of the same kind, a whole chain of them
import sys
R='/home/user/vampiregames/'
f=R+'flight.html'; t=open(f).read()
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(c,a[:140]); t=t.replace(a,b)
i=t.index("// the ray: a cone that gets a little wider far away"); j=t.index("const gM = new THREE.Matrix4(), gQ"); t=t[:i]+r"""// The ray: white in the middle, then its colour, then a glow that fades out. How bright a point is depends on how far the line of sight passes from the middle, so the edge is soft from every side. Far away it gets wider, so that it stays visible.
// look: how much of the width is coloured and how much is white, how strong the glow is, how much it crackles (below 0: it ends in the air and fades out there).
const lightMat = (vert, frag) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.BackSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: { uT: GT }, vertexShader: 'varying vec3 vC;' + vert,
  fragmentShader: 'varying vec3 vC; uniform float uT; void lit(float s, float body, float core, float glow, float k){ float w = 1. - smoothstep(core*.6, core*1.4, s), b = 1. - smoothstep(body*.8, body*1.15, s), g = (1. - s)*(1. - s)*glow*(1. - b); gl_FragColor = vec4(mix(vC, vec3(1.), max(w, b*.12)), 1.);\n#include <colorspace_fragment>\ngl_FragColor = vec4(gl_FragColor.rgb*(b + g), b + g*.45)*k; }' + frag });
const RAY = (() => {
  const N = 12, g = new THREE.CylinderGeometry(1, 1, 1, 12, 8, true).rotateX(Math.PI / 2).translate(0, 0, .5), look = new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4); g.setAttribute('look', look);
  const o = new THREE.InstancedMesh(g, lightMat('attribute vec4 look; varying vec4 vL; varying vec3 vN, vV, vA; varying vec2 vZ; void main(){ vC = instanceColor; vL = look; vec3 a = instanceMatrix[2].xyz, n = instanceMatrix[0].xyz*position.x + instanceMatrix[1].xyz*position.y, p = instanceMatrix[3].xyz + a*position.z; vZ = vec2(position.z, length(a)); p += n*max(1., distance(cameraPosition, p)*.04); vN = normalize(n); vA = normalize(a); vV = cameraPosition - p; gl_Position = projectionMatrix*viewMatrix*vec4(p, 1.); }',
    'varying vec4 vL; varying vec3 vN, vV, vA; varying vec2 vZ; void main(){ vec3 A = normalize(vA), V = normalize(vV - A*dot(vV, A)); float q = dot(normalize(vN), V), s = sqrt(max(0., 1. - q*q)), z = vZ.x*vZ.y, c = abs(vL.w); s *= 1. - c*(.5 + .5*sin(z*1.9 - uT*83.)*sin(z*.53 + uT*37.)); lit(min(s, 1.), vL.x, vL.y, vL.z, smoothstep(0., .5, z)*(vL.w < 0. ? 1. - smoothstep(.7, 1., vZ.x) : 1.)); }'), N);
  o.setColorAt(0, WHITE); o.count = 0; o.frustumCulled = false; o.renderOrder = 6; scene.add(o); let n = 0;
  return { start() { n = 0; }, end() { o.count = n; o.visible = n > 0; if (n) o.instanceMatrix.needsUpdate = o.instanceColor.needsUpdate = look.needsUpdate = true; },
    put(x, y, z, X, Y, Z, w, col, body, core, glow, crackle) { if (n >= N) return; const h = Math.hypot(X, Z); gP.set(x, y, z); gQ.setFromEuler(gE.set(-Math.atan2(Y, h), Math.atan2(X, Z), 0, 'YXZ')); o.setMatrixAt(n, gM.compose(gP, gQ, gS.set(w, w, Math.hypot(h, Y)))); o.setColorAt(n, col); look.setXYZW(n++, body, core, glow, crackle); } };
})();
"""+t[j:]
i=t.index("  { // the pulses on the ray of the cube: a long bright drop"); j=t.index("  { const cone = inst(new THREE.ConeGeometry(.12, 1.7, 7)"); t=t[:i]+r"""  { // the pulses on the ray of the cube: a long drop of light with a white heart. The big ones carry two rings, like the sides of the cube
    const drop = inst(new THREE.IcosahedronGeometry(1.04, 1), lightMat('varying vec3 vO, vP; void main(){ vC = instanceColor; vec3 a = instanceMatrix[0].xyz, b = instanceMatrix[1].xyz, c = instanceMatrix[2].xyz, r = cameraPosition - instanceMatrix[3].xyz; vO = vec3(dot(a, r)/dot(a, a), dot(b, r)/dot(b, b), dot(c, r)/dot(c, c)); vP = position; gl_Position = projectionMatrix*viewMatrix*instanceMatrix*vec4(position, 1.); }',
      'varying vec3 vO, vP; void main(){ lit(min(length(cross(vO, normalize(vP - vO))), 1.), .5, .3, .9, 1.); }')), tor = inst(new THREE.TorusGeometry(1, .1, 6, 28), mat(.95, { depthWrite: false }), 2); drop.visible = true; let rings = 0;
    out.aqua = S([drop, tor], (n, b, w, t, fx, fz) => { if (!n) rings = 0; const g = -b.pitch, q = w * Math.min(1, .4 + b.age * 8) * (b.big ? 1 + .08 * Math.sin(t * 41 + n * 2) : .56); at(drop, n, b.x, b.y, b.z, g, b.yaw, 0, q * .62, q * .62, q * 1.7, b.col); if (b.big) for (let k = 0; k < 2; k++) { const l = k ? -.62 : .3, r = q * (k ? .5 : .72); at(tor, rings++, b.x + fx * l * q, b.y + b.pitch * l * q, b.z + fz * l * q, g, b.yaw, 0, r, r, r, b.col); } });
    out.aqua.rings = () => { tor.count = rings; };
  }
"""+t[j:]
i=t.index("  let nb = 0, np = 0; for (const r of RACE.list) {"); j=t.index("  for (const m of [glow, body, core]) { m.count = nr;"); t=t[:i]+r"""  let np = 0; RAY.start(); for (const r of RACE.list) {
    const b = r.beam, V = (r.me ? bike : r.mesh)?.userData; if (r.flare != null && V?.coat) { const k = Math.exp((r.flare - GUN.clock) * 8); V.coat.userData.power.value = 1 + 1.6 * k; if (k < .02) r.flare = null; } // the cube flares up with every pulse
    if (!b?.lit || b.len < .5) continue; const cube = rayOf(r) > 1, eyes = r.me && inHelmet(); let x, y, z; if (V?.body) { const [side, up, ahead] = carOf(r.car).gun; V.body.updateWorldMatrix(true, false); ({ x, y, z } = V.body.localToWorld(gV.set(eyes ? V.eye[0] : side, up, ahead))); } else [x, y, z] = beamGun(r, posOf(r)); // out of the middle of the vehicle, also when it leans; through the eyes of the driver out of the middle of the picture
    const X = b.x - x, Y = b.y - y, Z = b.z - z, f = Math.min(1, b.tail / b.len), q = (1 + .1 * Math.sin(t * 47) + .06 * Math.sin(t * 83)) * (eyes ? .55 : 1); if (cube) RAY.put(x + X * f, y + Y * f, z + Z * f, X * (1 - f), Y * (1 - f), Z * (1 - f), .3 * (eyes ? .55 : 1), r.col, .34, .17, .75, b.end ? 0 : -1e-3); else RAY.put(x, y, z, X, Y, Z, .46 * q, r.col, .4, .19, .8, b.end ? .22 : -.22);
    if (cube) { const yaw = Math.atan2(X, Z), pitch = Math.atan2(Y, Math.hypot(X, Z)), gap = LASER.speed * gunGap(r.me ? S : r) / 3; for (const u of b.pulses) for (let i = 0; i < 3; i++) { const a = u.a - i * gap, k = a / b.len; if (a <= 0 || k >= 1 || k < f || np >= 90) continue; const px = x + X * k, py = y + Y * k, pz = z + Z * k, d = Math.hypot(px - camera.position.x, py - camera.position.y, pz - camera.position.z); SHOTS.aqua.draw({ x: px, y: py, z: pz, yaw, pitch, age: a / LASER.speed, col: r.col, big: !i }, np++, Math.max(eyes ? Math.min(1, d / 9) : 1, d * .04), t); } } // one big pulse for every shot, and two small ones behind it
  }
  if (SPLIT) for (const r of RACE.list) if (r.feed > 0 && r.feedAt && !r.gone) { // the light that feeds a guard. Through the eyes of the driver it is thin, and ends at the nose
    const p = posOf(r), eyes = r.me && inHelmet(), a = eyes ? 2.6 : 0, [x, y, z] = r.feedAt; RAY.put(x, y, z, p.x + Math.sin(p.yaw) * a - x, p.y + .3 - y, p.z + Math.cos(p.yaw) * a - z, Math.min(1, r.feed * 10) * (.8 + .3 * Math.sin(t * 12.57)) * (eyes ? .1 : .5), GUARD.col, .16, .07, .7, 0);
  }
  RAY.end();
"""+t[j:]
rep("for (const m of s.meshes) { m.count = s.n * (m.userData.per || 1);","for (const m of s.meshes) { m.count = s.n * (m.userData.per || 1);",1)
rep("if (m.instanceColor) m.instanceColor.needsUpdate = true; } } }\n","if (m.instanceColor) m.instanceColor.needsUpdate = true; } } }\n  SHOTS.aqua.rings();\n")
# does the ray end at something, or in the air?
rep("pulses ? 1 : 3, 9); flash(b.x, b.y, b.z, col, pulses ? 1.5 : 2.6, .1); }","pulses ? 1 : 3, 9); flash(b.x, b.y, b.z, col, pulses ? 1.5 : 2.6, .1); } b.end = hit || wall;")
open(f,'w').write(t)
