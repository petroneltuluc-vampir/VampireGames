# helmet view, step 2: a third camera, at the eyes of the driver
import sys; f = sys.argv[1] + '/flight.html'; s = open(f, encoding='utf8').read()
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
sub('<div class="seg camSeg"><button data-c="low">Low</button><button data-c="high">High</button></div>', '<div class="seg camSeg"><button data-c="low">Low</button><button data-c="high">High</button><button data-c="helmet">Helmet</button></div>', 2)
sub("""let camHigh = store.get('cam', 'low') === 'high';
function setCam(high, save = true) { camHigh = high; if (save) store.set('cam', high ? 'high' : 'low'); for (const b of document.querySelectorAll('.camSeg button')) b.classList.toggle('on', (b.dataset.c === 'high') === high); }
for (const s of document.querySelectorAll('.camSeg')) s.addEventListener('click', e => { const c = e.target.dataset && e.target.dataset.c; if (c) setCam(c === 'high'); });
""", """const CAMS = ['low', 'high', 'helmet']; let cam = 'low', camHigh = false, camFov = 0; // low and high: behind the vehicle; helmet: through the eyes of the driver
function setCam(c, save = true) {
  cam = CAMS.includes(c) ? c : 'low'; camHigh = cam === 'high'; if (save) store.set('cam', cam); for (const b of document.querySelectorAll('.camSeg button')) b.classList.toggle('on', b.dataset.c === cam);
  const mine = save && RACE.list.find(r => r.me); if (mine) { setMyVehicle(lookOf(mine)); snapCamera(); shown = 0; wake(); }
}
for (const s of document.querySelectorAll('.camSeg')) s.addEventListener('click', e => { const c = e.target.dataset && e.target.dataset.c; if (c) setCam(c); });
""")
sub("setCam(!camHigh); });\nsetCam(camHigh, false);", "setCam(CAMS[(CAMS.indexOf(cam) + 1) % 3]); });\nsetCam(store.get('cam', 'low'), false);")
sub("function setMyVehicle(look) { const k = JSON.stringify(look);", "function setMyVehicle(look) { look = { ...look, eyes: cam === 'helmet' && RACE.on }; const k = JSON.stringify(look);")

# the camera itself
sub("""  // camera
  camTarget(tmpV, tmpL);
  const k = 1 - Math.exp(-dt * 7.5);
  camPos.lerp(tmpV, k); camLook.lerp(tmpL, 1 - Math.exp(-dt * 12));
  camera.position.copy(camPos); camClear(dt); if (DUST) shipCam(camera.position); if (CANYON) CY.keep(camera.position, .9, S); tubeCam(camera.position, true);
  if (S.shake > 0) { S.shake -= dt * 1.5; camera.position.x += (Math.random() - .5) * S.shake * .6; camera.position.y += (Math.random() - .5) * S.shake * .6; }
  camera.up.set(-Math.cos(S.yaw) * S.bank * .25, 1, Math.sin(S.yaw) * S.bank * .25).normalize();
  aimCam();
""", """  // camera
  const helmet = inHelmet(); if (S.shake > 0) S.shake -= dt * 1.5;
  if (helmet) eyeCam(B); else {
    camTarget(tmpV, tmpL);
    const k = 1 - Math.exp(-dt * 7.5);
    camPos.lerp(tmpV, k); camLook.lerp(tmpL, 1 - Math.exp(-dt * 12));
    camera.position.copy(camPos); camClear(dt); if (DUST) shipCam(camera.position); if (CANYON) CY.keep(camera.position, .9, S); tubeCam(camera.position, true);
    if (S.shake > 0) { camera.position.x += (Math.random() - .5) * S.shake * .6; camera.position.y += (Math.random() - .5) * S.shake * .6; }
    camera.up.set(-Math.cos(S.yaw) * S.bank * .25, 1, Math.sin(S.yaw) * S.bank * .25).normalize();
    aimCam();
  }
""")
sub("  aimCam(); scatterUpdate();", "  if (!helmet) aimCam(); scatterUpdate();")
sub("const tmpV = new THREE.Vector3(), tmpL = new THREE.Vector3();\nconst PUT", """const tmpV = new THREE.Vector3(), tmpL = new THREE.Vector3();
// the view from inside the helmet: the head moves with the vehicle, but it leans and nods less than the vehicle does, so that the horizon stays calm
const inHelmet = () => !!bike.userData.eye && cam === 'helmet' && RACE.on && S.state !== 'menu', eyeE = new THREE.Euler(0, 0, 0, 'YXZ');
function eyeCam(B) {
  bike.updateMatrixWorld(); B.body.localToWorld(camera.position.set(...B.eye)); const j = Math.max(0, S.shake || 0) * .05, r = () => (Math.random() - .5) * j;
  camera.up.set(0, 1, 0); camera.quaternion.setFromEuler(eyeE.set((S.pitch || 0) * .7 - .09 + r(), S.yaw + Math.PI - S.bank * .12 + r(), -S.bank * .5 + r()));
}
const PUT""")
sub("bike.visible = !S.dead && !(S.invuln > 0 && Math.floor(now / 90) % 2 === 0);", "bike.visible = !S.dead && !(S.invuln > 0 && !inHelmet() && Math.floor(now / 90) % 2 === 0);")
open(f, 'w', encoding='utf8').write(s); print('flight.html', len(s))
