// Brushing against a tree does not hurt: the bike is led around it. Only a head-on hit is a crash. o: my own state S, or a computer player
function brush(o, dt) {
  const [t, gap] = nearSolid(o.x, o.z); if (!t || gap > 2.6) return 0;
  const dx = o.x - t[0], dz = o.z - t[1], d = Math.hypot(dx, dz) || 1, nx = dx / d, nz = dz / d, fx = Math.sin(o.yaw), fz = Math.cos(o.yaw), into = -(fx * nx + fz * nz); if (into > .86) return 0; // straight at it
  if (into > 0) { const s = fx * -nz + fz * nx >= 0 ? 1 : -1, want = Math.atan2(-nz * s + nx * .1, nx * s + nz * .1); o.yaw += clamp(wrapA(want - o.yaw), -4.2 * dt, 4.2 * dt); }
  if (gap < 1.05) { o.x += nx * (1.05 - gap); o.z += nz * (1.05 - gap); if (into > 0) o.v *= Math.exp(-dt * 1.2 * into); return Math.max(0, into) + .01; } return 0;
}
