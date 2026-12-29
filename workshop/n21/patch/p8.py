# the shield is a round disc, cut off a bit by the ground
import sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:170]); sys.exit(1)
    s=s.replace(a,b)
def cut(a,b,new): # from a up to (not including) b
    global s
    if s.count(a)!=1: print('NOT',s.count(a),'times:',a[:150]); sys.exit(1)
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# ---- the button: a round shield standing on the ground
i=s.index('<svg viewBox="0 0 40 40" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round"><path d="M6 11h28'); j=s.index("</svg>",i)
s=s[:i]+'<svg viewBox="0 0 40 40" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round"><path d="M9.8 31A14.500 14.500 0 1 1 30.200 31z" fill="#fff" fill-opacity=".28" stroke-width="3"/><path d="M20 13.200l5.600 3.300v6.500L20 26.200l-5.600-3.200v-6.500zM20 13.200V7M25.600 16.500l5.200-3M25.600 23l5.500 3.200M14.400 16.500l-5.200-3M14.400 23l-5.500 3.200M20 26.200V31" stroke-width="1.600"/><path d="M4 35.500h32" stroke-width="3"/>'.replace('.500','.5').replace('.200','.2').replace('.600','.6').replace('.300','.3')+s[j:]
# ---- the thing to collect: a small round shield with a ring around it
rep("const p = new THREE.Mesh(WALL_GEO, WALL_SMALL); p.scale.set(1.9, 1.24, 1); p.position.y = -.62; m.add(p);","const p = new THREE.Mesh(WALL_GEO, WALL_SMALL); p.scale.set(1, 1, 1); m.add(p);")
cut("// A wall of blue light across the whole road.","const WALL = {","""// A round shield of blue light that stands across the whole road, cut off a bit by the ground. Whoever puts it up drives on, and it stays behind.
// The first one who runs into it blows up, with or without a shield of their own, and it bursts. It also stops all shots. There are only a few to collect.
// The device of whoever runs into a wall decides, and tells the others.
""")
cut("const WALL = { high: 7,","const WALLS = [], ","") if False else rep("const WALL = { high: 7, back: 5.5,","const WALL = { cut: .62, back: 5.5,")
cut("const wallMat = (cells, rim) =>","ITEM_MAT[2] = ","""// the disc has the radius 1; its scale is [radius, radius, how far below the middle it is cut off (1: not at all)]
const wallMat = (cells, rim) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: GT, uK: { value: cells }, uR: { value: rim }, uFar: { value: LOD.far } },
  vertexShader: 'varying vec2 vP; varying vec2 vS; varying float vD; void main(){ float r = length(modelMatrix[0].xyz), k = length(modelMatrix[2].xyz)/r; vec3 q = vec3(position.x, max(position.y, -k), 0.); vS = vec2(r, k*r); vP = q.xy*r; vec4 p = modelViewMatrix*vec4(q, 1.); vD = -p.z; gl_Position = projectionMatrix*p; }',
  fragmentShader: `varying vec2 vP; varying vec2 vS; varying float vD; uniform float uT, uK, uR, uFar;
    float cell(vec2 p){ const vec2 r = vec2(1., 1.7320508), h = vec2(.5, .8660254); vec2 a = mod(p, r) - h, b = mod(p - h, r) - h, g = abs(dot(a, a) < dot(b, b) ? a : b); return .5 - max(dot(g, h), g.x); }
    void main(){ float l = length(vP), e = cell(vP*uK), w = fwidth(e), line = (1. - smoothstep(.015, .045 + w*1.5, e))*clamp(1.2 - w*2.6, 0., 1.), side = vS.x - l, rim = 1. - smoothstep(uR*.4, uR, side), glow = pow(clamp(l/vS.x, 0., 1.), 5.);
      float band = pow(.5 + .5*sin(l*uK*2.2 - uT*4.), 10.), a = min(.95, .36 + line*.32 + rim*.55 + glow*.16 + band*.13);
      a *= mix(.3, 1., smoothstep(.5, 5., vD))*(1. - smoothstep(uFar*.55, uFar*.95, vD));
      gl_FragColor = vec4(mix(vec3(.0, .27, 1.), vec3(.62, .86, 1.), clamp(line*.5 + rim + glow*.22 + band*.4, 0., 1.)), a); }` });
const WALL_GEO = new THREE.CircleGeometry(1, 64), WALL_BIG = wallMat(.6, .42), WALL_SMALL = wallMat(3.4, .1);
ITEM_GEO[2] = mergeParts([[new THREE.TorusGeometry(1.02, .1, 8, 32), '#dcebff'], ...[0, 1, 2, 3, 4, 5].map(k => [new THREE.BoxGeometry(.3, .24, .3).translate(0, 1.02, 0).rotateZ(k * Math.PI / 3), '#2f7dff'])]);
""")
cut("// where a wall of this vehicle would stand:","function useWall()","""// where the wall of this vehicle stands: in the middle of the road, just behind it, and as wide as the road is there. shut: rock, wood or steel on both sides, nobody gets around it
function wallPlace(r) {
  const o = r.me ? S : r, fx = Math.sin(o.yaw), fz = Math.cos(o.yaw), px = o.x - fx * WALL.back, pz = o.z - fz * WALL.back, air = o.y - 2 - floorY(px, pz, o.y), q = deckFloor(px, pz, o.y);
  let x = px, z = pz, tx = fx, tz = fz, hw = HALF_W + 1.4, top = 1e9, shut = false;
  const along = (X, Z, TX, TZ, H) => { const a = (px - X) * TX + (pz - Z) * TZ, w = (pz - Z) * TX - (px - X) * TZ, e = TX * fx + TZ * fz < 0 ? -1 : 1; if (Math.abs(w) > H + 1.5) return false; x = X + TX * a; z = Z + TZ * a; tx = TX * e; tz = TZ * e; hw = H; return true; }; // on this road?
  const ship = SHIPS.find(s => { const [u, w] = shipLocal(s, px, pz); return Math.abs(u) < s.h && Math.abs(w) < s.tw + 1; });
  if (q && !q.disc) { along(q.x, q.z, q.tx, q.tz, q.hw + .3); shut = true; if (q.ow) top = q.roof + .5; }
  else if (ship) { along(ship.x, ship.z, ship.tx, ship.tz, HALF_W + 1.4); top = ship.top - .3; shut = !ship.open; }
  else if (CANYON) { // from rock to rock
    const room = (a, b, y) => { let d = 0; while (d < 17 && !CY.solid(x + a * d, z + b * d, y)) d += .5; return d; }, wide = (a, b) => { const g = floorY(x, z, o.y), d = Math.max(room(a, b, g + 1.2), room(a, b, g + 4)); return d < 17 ? d + .4 : HALF_W + 1.4; };
    if (!CTF) { const i = nearestIdx(px, pz, o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, 30); }
    else { let best = 1e9; const yaw = o.yaw; for (let k = -3; k <= 3; k++) { const a = Math.sin(yaw + k * .26), b = Math.cos(yaw + k * .26), n = wide(-b, a) + wide(b, -a) + Math.abs(k) * .4; if (n < best) { best = n; tx = a; tz = b; } } }
    const R = wide(-tz, tx), L = wide(tz, -tx); x += -tz * (R - L) / 2; z += tx * (R - L) / 2; hw = (R + L) / 2; shut = true;
  }
  else if (!CTF) { const i = nearestIdx(px, pz, o.idx), [X, Z, TX, TZ] = wayAt(i, WAY.cut); along(X, Z, TX, TZ, (WAY.cut ? CUT_W : HALF_W) + 1.4); }
  else for (const A of LANES) { const X = clamp(px, -264, 264), k = (laneZ(A, X + 1) - laneZ(A, X - 1)) / 2, l = Math.hypot(1, k); if (along(X, laneZ(A, X), 1 / l, k / l, LANE_W + .7)) break; }
  // so large that it covers the whole width at the height where the vehicles fly, 2 m over the ground
  const c = WALL.cut, A = 1 - c * c, R = (-2 * c + Math.sqrt(4 * c * c + A * (hw * hw + 4))) / A; if (air > 9) return { x, z, tx, tz, R, y: o.y, k: 1, shut: false }; // put up high in the air, it hangs there
  let lo = 1e9, hi = -1e9; for (let k = -2; k <= 2; k++) { const g = floorY(x - tz * hw * .42 * k, z + tx * hw * .42 * k, o.y); lo = Math.min(lo, g); hi = Math.max(hi, g); }
  const mid = (lo + hi) / 2, up = Math.max(R * .12, Math.min(R * c, top - R)); return { x, z, tx, tz, R, y: mid + up, k: Math.min(1, (mid + up - lo + (q ? .05 : .6)) / R), shut };
}
""")
cut("function setWall(r) {","// Computer players see a wall in time,","""function setWall(r) {
  const o = r.me ? S : r, p = wallPlace(r), f = n => Math.round(n * 100) / 100, d = [r.id + ':' + ++WALL.n, r.id, f(p.x), f(p.z), Math.round(Math.atan2(p.tx, p.tz) * 1e4) / 1e4, f(p.R), f(p.y), Math.round(p.k * 1e3) / 1e3, +p.shut]; o.walls--;
  addWall(d); if (r.me) { navigator.vibrate?.(40); blip($('bNut'), 'got'); } if (NET.role) netSend({ t: 'wall', id: NET.id, raceId: RACE.id, w: d });
}
function addWall([id, by, x, z, yaw, R, y, k, shut]) { // R: radius, y: height of the middle, k: how far below the middle it is cut off, in radii
  if (WALL.gone.has(id) || WALLS.some(w => w.id === id)) return; if (WALLS.length >= WALL.most) scene.remove(WALLS.shift().mesh);
  const w = { id, by, x, z, tx: Math.sin(yaw), tz: Math.cos(yaw), R: clamp(R, 2, 26), y, k: clamp(k, .05, 1), shut: !!shut, t: 0, eyes: {}, mesh: new THREE.Mesh(WALL_GEO, WALL_BIG) }; w.foot = y - w.k * w.R; w.mesh.rotation.y = yaw; w.mesh.renderOrder = 5; w.mesh.frustumCulled = false; scene.add(w.mesh); WALLS.push(w); wallsDraw();
  sfx.wall(true, 1 - Math.hypot(x - S.x, z - S.z) / 130); return w;
}
function burstWall(w, p) {
  const k = WALLS.indexOf(w); if (k < 0) return; WALLS.splice(k, 1); scene.remove(w.mesh); const d = Math.hypot(w.x - S.x, w.z - S.z); sfx.wall(false, 1 - d / 150); if (d > 190) return;
  for (let i = 0; i < 26; i++) { const a = i * 2.39996, q = w.R * Math.sqrt((i + .5) / 26), c = Math.cos(a) * q, y = w.y + Math.sin(a) * q; if (y > w.foot) sparks(w.x - w.tz * c, y, w.z + w.tx * c, i % 3 ? WALL_BLUE : WALL_PALE, 2, 11); }
  flash(p?.x ?? w.x, p?.y ?? w.foot + 3, p?.z ?? w.z, WALL_BLUE, 19, .45);
}
// does the way from one place to another lead through this wall? Returns how far along, 0 to 1, or -1. m: how much larger than the wall
function crossWall(w, x0, z0, x1, z1, y, m = 0) {
  const a = (x0 - w.x) * w.tx + (z0 - w.z) * w.tz, b = (x1 - w.x) * w.tx + (z1 - w.z) * w.tz; if (a * b > 0 || a === b || y < w.foot - 1 || y > w.y + w.R + m) return -1;
  const t = a / (a - b), x = x0 + (x1 - x0) * t - w.x, z = z0 + (z1 - z0) * t - w.z; return Math.hypot(z * w.tx - x * w.tz, y - w.y) < w.R + m ? t : -1;
}
const wallStops = (x0, z0, x1, z1, y) => WALLS.length > 0 && WALLS.some(w => crossWall(w, x0, z0, x1, z1, y) >= 0); // no shot gets through
""")
rep("const k = e * (w.hw + 2.8), x = w.x - w.tz * k, z = w.z + w.tx * k, g = floorY(x, z, w.y + 6); return collide(x, z, 1.5, g + 2) > 0 && Math.abs(g - w.y) < 5 ?","const k = e * (w.R + 2.2), x = w.x - w.tz * k, z = w.z + w.tx * k, g = floorY(x, z, w.y); return collide(x, z, 1.5, g + 2) > 0 && Math.abs(g - w.foot) < 5 ?")
cut("function wallsDraw() {","// ================================================================ pulse lasers","""function wallsDraw() { // a new wall grows out of the ground
  if (!WALLS.length) return; WALL_BIG.uniforms.uFar.value = LOD.far;
  for (const w of WALLS) { const d = Math.hypot(w.x - camera.position.x, w.z - camera.position.z); if (!(w.mesh.visible = d < LOD.far)) continue; const g = Math.min(1, w.t / .26), q = Math.max(.06, g * (2 - g)), R = w.R * q; w.mesh.position.set(w.x, w.foot + w.k * R, w.z); w.mesh.scale.set(R, R, R * w.k); }
}
""")
rep("w.x - w.tz * w.hw, w.z + w.tx * w.hw), [c, d, q] = edge(w.x + w.tz * w.hw, w.z - w.tx * w.hw)","w.x - w.tz * w.R, w.z + w.tx * w.R), [c, d, q] = edge(w.x + w.tz * w.R, w.z - w.tx * w.R)")
# ---- how to play
rep("add(`<b>Shield walls</b> stand between two posts and shine <b>blue</b>. There are only a few:","add(`<b>Shield walls</b> are round and shine <b>blue</b>. There are only a few:")
rep("and a see-through blue wall stays behind you, as wide as the ${CTF ? 'path' : 'road'}.","and a round, see-through blue shield stays behind you, as wide as the ${CTF ? 'path' : 'road'}.")
rep("The wall also stops shots.`);","It also stops shots.`);")
if 'w.hw' in s[s.index('// ================================================================ shield walls'):s.index('// ================================================================ pulse lasers')]: print('hw is left')
open(F,'w',encoding='utf-8').write(s); print('ok')
