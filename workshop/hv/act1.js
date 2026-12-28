const put = (x, z, y, id, roll, ph) => { const f = V.faceNear(x, z, 9); if (!f) { console.error('no wall ' + x + ' ' + z); return; } const e = V.being('z', { x: f.x + f.nx * .3, y, z: f.z + f.nz * .3 }, { hp: 2, d: 5 }); V.onWall(e, f, y); e.wall.roll = roll; e.wall.rr = roll; e.look = id; e.id = 'zom' + id; e.pph = ph; G.z.push(e); };
put(-49, 36, 5.2, 1, .5, .2); put(-53, 36, 9.0, 2, -.7, .6); put(-50.5, 26, 6.6, 3, .4, .45); put(-57, 26, 10, 0, 2.6, .8);
for (let i = 0; i < 3; i++) V.update(1 / 60); G.z = G.z.filter(e => e.wall);
