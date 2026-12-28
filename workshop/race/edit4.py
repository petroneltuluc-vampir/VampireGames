s=open('/home/user/wizard-repo/fleet.js').read(); a=s.index("    cube(B, who, C"); b=s.index("\n    },\n",a)+8
s=s[:a]+'''    cube(B, who, C) { // black edges and a different circuit board on every side
      const a = .86, BLACK = '#0b0c0e'; B.put('matte', BLACK, new THREE.BoxGeometry(a * 2 - .06, a * 2 - .06, a * 2 - .06), 0, .42, 0); const e = (x, y, z, sx, sy, sz) => B.put('gloss', BLACK, new THREE.BoxGeometry(sx, sy, sz), x, y + .42, z), w = .07;
      for (const s of [-1, 1]) for (const t of [-1, 1]) { e(s * a, t * a, 0, w, w, a * 2 + w); e(s * a, 0, t * a, w, a * 2 + w, w); e(0, s * a, t * a, a * 2 + w, w, w); }
      const N = 39, U = .04, GREENS = ['#2fe874', '#22b45c', '#1c9a4e'], DIR = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]];
      [[0, 0], [0, PI / 2], [0, PI], [0, -PI / 2], [PI / 2, 0], [-PI / 2, 0]].forEach(([rx, ry], side) => {
        let sd = 9176 + side * 7331; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647, ri = (p, q) => p + Math.floor(rnd() * (q - p + 1)), turn = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, 0));
        const add = (m, c, g, x, y, z) => B.put(m, c, g.translate(x * U, y * U, a - .03 + z).applyMatrix4(turn), 0, .42, 0), H = (N - 1) / 2, used = new Uint8Array(N * N), free = (x, y) => x >= 0 && y >= 0 && x < N && y < N && !used[y * N + x], take = (x, y) => { used[y * N + x] = 1; };
        add('matte', '#0f5a30', new THREE.BoxGeometry(1.64, 1.64, .03), 0, 0, 0);
        // chips and small parts wherever there is room
        const parts = [], place = (p, q, gap) => { for (let k = 0; k < 40; k++) { const x = ri(2, N - p - 2), y = ri(2, N - q - 2); let ok = true; for (let i = -gap; i < p + gap && ok; i++) for (let j = -gap; j < q + gap; j++) if (x + i >= 0 && y + j >= 0 && x + i < N && y + j < N && used[(y + j) * N + x + i]) { ok = false; break; } if (!ok) continue; for (let i = 0; i < p; i++) for (let j = 0; j < q; j++) take(x + i, y + j); parts.push([x, y, p, q]); return [x + (p - 1) / 2 - H, y + (q - 1) / 2 - H]; } return null; };
        const box = (p, q, gap, col, h, m = 'matte') => { const o = place(p, q, gap); if (o) add(m, col, new THREE.BoxGeometry(p * U, q * U, h), o[0], o[1], h / 2 + .01); return o; };
        const big = box(ri(11, 14), ri(9, 13), 0, '#15171a', .05), nBig = 1; if (big) add('glow', C.light, new THREE.CircleGeometry(.05, 12), big[0] - 2.6, big[1] + 2.4, .066);
        box(ri(5, 7), ri(9, 12), 3, '#1c1f24', .045); box(ri(7, 10), ri(4, 5), 3, '#1c1f24', .045); if (side % 2) box(5, 5, 2, '#c9ced6', .06, 'metal'); const nChips = parts.length;
        for (let i = 0; i < 2 + side % 3; i++) { const o = place(3, 3, 1); if (o) add('gloss', ['#2c4a9a', '#1a1c20', '#c9a24a'][ri(0, 2)], new THREE.CylinderGeometry(.056, .056, .07, 12).rotateX(PI / 2), o[0], o[1], .045); } for (let i = 0; i < 6; i++) { const v = rnd() < .5; box(v ? 1 : 3, v ? 3 : 1, 1, ['#d8c9a0', '#3a3f46', '#a86a3a'][ri(0, 2)], .03); }
        // copper lines walk over the free squares, bend by 45 degrees and end in a ring
        const walk = (x, y, d, len, home) => { if (!free(x, y)) return; const P = [[x, y]]; take(x, y); let since = 0; while (len-- > 0) { const cand = since > 2 && rnd() < .3 ? [d + (rnd() < .5 ? 1 : 7), d, d + 1, d + 7] : [d, d + 1, d + 7]; let go = -1; for (const c of cand) { const [u, v] = DIR[c % 8]; if (free(x + u, y + v) && !(u && v && !free(x + u, y) && !free(x, y + v))) { go = c % 8; break; } } if (go < 0) break; if (go !== d) { P.push([x, y]); since = 0; } d = go; x += DIR[d][0]; y += DIR[d][1]; take(x, y); since++; } P.push([x, y]);
          const c = GREENS[ri(0, 2)], th = rnd() < .12 ? .034 : .02; for (let i = 0; i + 1 < P.length; i++) { const [x0, y0] = P[i], [x1, y1] = P[i + 1], l = Math.hypot(x1 - x0, y1 - y0) * U; if (l) add('glow', c, new THREE.PlaneGeometry(l + th * .6, th).rotateZ(Math.atan2(y1 - y0, x1 - x0)), (x0 + x1) / 2 - H, (y0 + y1) / 2 - H, .02); }
          const ring = q => add('glow', '#ffd67a', new THREE.RingGeometry(.013, .03, 8), q[0] - H, q[1] - H, .024); ring(P[P.length - 1]); if (!home) ring(P[0]); };
        const pins = []; for (const [x, y, p, q] of parts.slice(0, nChips)) { for (let i = 0; i < p; i += 2) pins.push([x + i, y - 1, 6], [x + i, y + q, 2]); for (let j = 0; j < q; j += 2) pins.push([x - 1, y + j, 4], [x + p, y + j, 0]); }
        for (const [x, y, d] of pins) if (free(x, y)) { add('glow', '#c4cacc', new THREE.PlaneGeometry(.03, .03), x - H - DIR[d][0] * .4, y - H - DIR[d][1] * .4, .022); if (rnd() < .85) walk(x, y, d, ri(4, 22), true); }
        for (let i = 0; i < 45; i++) walk(ri(0, N - 1), ri(0, N - 1), ri(0, 7), ri(5, 16), false);
        if (C.team) for (const o of [-1, 1]) { add('glow', C.team, new THREE.PlaneGeometry(1.5, .05), 0, o * 19.2, .03); add('glow', C.team, new THREE.PlaneGeometry(.05, 1.5), o * 19.2, 0, .03); } // capture the flag: a thin line in the colour of the team, inside the black edge
      });
      return { jets: [[0, -.5, 0, 1.4]], jetCol: C.team || '#ff4a3a' };
    },
'''.replace(", nBig = 1","")+s[b:]
x="const B = new Parts(), r = BUILD"; assert x in s; s=s.replace(x,"C.team = team; "+x,1)
open('/home/user/wizard-repo/fleet.js','w').write(s)
