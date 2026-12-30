// how far one sees along the course from every place, forwards and backwards, 2.2 m over the floor in the middle of the road
import { makeRace, LOOP } from '/home/user/vampiregames/racing/canyon.js';
const C = makeRace(), W = s => ((s % LOOP) + LOOP) % LOOP;
const see = (s0, w0, s1, w1) => { const [x0, z0] = C.point(s0, w0), [x1, z1] = C.point(s1, w1), y0 = C.floor(W(s0), w0) + 2.2, y1 = C.floor(W(s1), w1) + 2.2, d = Math.hypot(x1 - x0, z1 - z0), n = Math.ceil(d / 1.5); for (let i = 1; i < n; i++) { const t = i / n; if (C.solid(x0 + (x1 - x0) * t, z0 + (z1 - z0) * t, y0 + (y1 - y0) * t)) return false; } return true; };
const reach = (s, g) => { let d = 0; while (d < 320 && see(s, 0, s + g * (d + 5), 0)) d += 5; return d; };
let out = ''; for (let s = 0; s < LOOP; s += 30) out += String(s).padStart(5) + '  back ' + String(reach(s, -1)).padStart(4) + '  ahead ' + String(reach(s, 1)).padStart(4) + '   width ' + (C.wide(s, 0) + C.wide(s, 1)).toFixed(0) + '\n';
console.log(out);
