import sys; sys.path.insert(0,sys.path[0]); from ed import Ed; e=Ed()
# own drones: beside me as the camera sees it
e.r("if (e.st === 'wait') { const c = Math.cos(m.yaw), s = Math.sin(m.yaw); const w = 1.75","if (e.st === 'wait') { const c = Math.cos(G.cam.yaw), s = Math.sin(G.cam.yaw); const w = 1.75")
# the camera looks over the watchman, over ambulances and buses, and does not press itself against a wall in the fight
e.r("const bigCam = (B, x, y, z) => { const a = x - B.p.x, b = z - B.p.z, s = Math.sin(B.yaw), c = Math.cos(B.yaw), u = a * c - b * s, w = a * s + b * c; return Math.abs(u) < 1.75 && w > -3.1 && w < 4.1 && y < lerp(4.1, 3.2, clamp(B.fall, 0, 1)); };",
"""const LUMPS = []; // big things near me: x, z, yaw, half width, behind, in front, height
function lookOver(m, B, want, pi) { // how steeply the camera has to look so that nothing big stands between it and me
  LUMPS.length = 0; if (B && B.d < 16) LUMPS.push([B.p.x, B.p.z, B.yaw, 1.75, -3.1, 4.1, lerp(4.1, 3.2, clamp(B.fall, 0, 1))]); for (const k of ['ambulance', 'bus']) { const D = CARS[k]; for (const c of CARPARK[k]) if (Math.abs(c[0] - m.p.x) < 14 && Math.abs(c[2] - m.p.z) < 14) LUMPS.push([c[0], c[2], c[3], D.W / 2 + .15, -D.L / 2 - .15, D.L / 2 + .15, c[1] + D.H]); }
  const f = Math.cos(pi), h = Math.sin(pi), sx = -Math.sin(G.cam.yaw) * f, sz = -Math.cos(G.cam.yaw) * f, fight = B && B.st !== 'dead' && B.d < 16; let need = 0;
  for (let q = .45; q <= want + .4; q += .3) { const x = cl.x + sx * q, y = cl.y + h * q, z = cl.z + sz * q; for (const [X, Z, a, w, b0, b1, H] of LUMPS) { const u = x - X, v = z - Z, s = Math.sin(a), c = Math.cos(a), k = u * s + v * c; if (y < H + .25 && Math.abs(u * c - v * s) < w && k > b0 && k < b1) need = Math.max(need, Math.atan2(H + .35 - cl.y, f * q)); } if (fight && f * q < 2 && hAt(x, z) > y) { need = Math.max(need, Math.acos(clamp((f * q - .5) / 3, .36, 1))); break; } } return Math.min(need, 1.22);
}""")
e.r("const B = G.story && S.big; if (B && !m.bat && (B.d < 14 || c.lift > .01)) { let hit = 0; const f = Math.cos(pi); for (let q = .9; q <= want + .4 && !hit; q += .35) hit = bigCam(B, cl.x - Math.sin(c.yaw) * f * q, cl.y + Math.sin(pi) * q, cl.z - Math.cos(c.yaw) * f * q); c.lift = lerp(c.lift || 0, hit ? 1 : 0, 1 - Math.exp(-dt * (hit ? 8 : 2))); pi = lerp(pi, 1.02, c.lift); want += 2.4 * c.lift; } else c.lift = 0;",
"{ const up = m.bat ? 0 : Math.max(0, lookOver(m, G.story && S.big, want, pi) - pi); c.lift = lerp(c.lift || 0, up, 1 - Math.exp(-dt * (up > (c.lift || 0) ? 8 : 2))); if (c.lift < .004) c.lift = 0; pi += c.lift; want += (G.story && S.big ? 2.6 : 1.1) * Math.min(1, c.lift); }")
# after a strike he is pushed out at once
e.r("dt * 9 / Math.max(.3, Math.hypot(x, z)))","dt * (9 + (m.v || 0) + (m.lunge ? 20 : 0)) / Math.max(.3, Math.hypot(x, z)))")
e.done()
