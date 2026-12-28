# camera above the watchman, quieter blue of the allies
import sys; sys.path.insert(0,sys.path[0]); from ed import Ed
e=Ed()
e.r("vAl*(vec3(.06,1.5,3.2)*eyeE + vec3(.01,.30,.62)*(rim*.8 + .05));","vAl*(vec3(.06,1.5,3.2)*eyeE + vec3(.01,.27,.58)*(rim*.75 + .014));")
e.r("tint: [8 + (e.tint?.[0] ?? .5) * .55, (e.tint?.[1] ?? .5) * .85, Math.min(1.6, (e.tint?.[2] ?? .5) * 1.15 + .06)]","tint: [8 + (e.tint?.[0] ?? .5) * .74, (e.tint?.[1] ?? .5) * .9, Math.min(1.6, (e.tint?.[2] ?? .5) * 1.08 + .03)]")
e.r("function cameraStep(dt) {\n","""/* the watchman is as big as a truck: when it stands between you and the camera, the camera looks over its back */
const bigCam = (B, x, y, z) => { const a = x - B.p.x, b = z - B.p.z, s = Math.sin(B.yaw), c = Math.cos(B.yaw), u = a * c - b * s, w = a * s + b * c; return Math.abs(u) < 1.75 && w > -3.1 && w < 4.1 && y < lerp(4.1, 3.2, clamp(B.fall, 0, 1)); };
function cameraStep(dt) {
""")
e.r("cl.y = c.y + H; const cp = Math.cos(c.pitch), sx = -Math.sin(c.yaw) * cp, sz = -Math.cos(c.yaw) * cp, syy = Math.sin(c.pitch);\n  let d = want;","""cl.y = c.y + H; let pi = c.pitch; const B = G.story && S.big; if (B && !m.bat && (B.d < 14 || c.lift > .01)) { let hit = 0; const f = Math.cos(pi); for (let q = .9; q <= want + .4 && !hit; q += .35) hit = bigCam(B, cl.x - Math.sin(c.yaw) * f * q, cl.y + Math.sin(pi) * q, cl.z - Math.cos(c.yaw) * f * q); c.lift = lerp(c.lift || 0, hit ? 1 : 0, 1 - Math.exp(-dt * (hit ? 8 : 2))); pi = lerp(pi, 1.02, c.lift); want += 2.4 * c.lift; } else c.lift = 0;
  const cp = Math.cos(pi), sx = -Math.sin(c.yaw) * cp, sz = -Math.cos(c.yaw) * cp, syy = Math.sin(pi);
  let d = want;""")
e.r("const tall = innerWidth < innerHeight, want = (S.view ||","const tall = innerWidth < innerHeight; let want = (S.view ||")
e.r("* (tall ? 1.25 : 1), H = m.bat ? .5 : 1.62; cl.set(","* (tall ? 1.25 : 1); const H = m.bat ? .5 : 1.62; cl.set(")
e.done()
