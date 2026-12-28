import sys; sys.path.insert(0,sys.path[0]); from ed import Ed; e=Ed()
# two yards in the city are closed on all sides: whoever has no energy left could not get out again
e.r("function takeOff() { const m = G.me; if (m.bat || m.bite) return; if (G.energy < 5) { say('Too hungry to fly', 'You need 5 energy.', 1.6); return; } G.energy -= FLY_START; m.bat = 1;",
"""function shut(p) { // a yard that is closed on all sides: no street leads out of it
  return !HO && p.y < 3 && [[1, 0], [-1, 0], [0, 1], [0, -1]].every(([u, v]) => [3, 6, 9, 12, 15].some(d => hAt(p.x + u * d, p.z + v * d))) && !ahead(p, field(places().home.x, places().home.z), 0);
}
function takeOff() { const m = G.me; if (m.bat || m.bite) return; const y = G.energy < 25 && shut(m.p); if (G.energy < 5 && !y) { say('Too hungry to fly', 'You need 5 energy.', 1.6); return; } if (y) say('A closed yard', 'No street leads out of here. The way over the roof is free.', 2.6); m.out = y ? 6 : 0; G.energy = Math.max(0, G.energy - (y ? 0 : FLY_START)); m.bat = 1;""")
e.r("    G.energy = Math.max(0, G.energy - flyCost() * dt); G.stats.flyT += dt; if (G.energy <= 0) { land();",
    "    G.energy = Math.max(0, G.energy - (m.out > 0 ? 0 : flyCost() * dt)); G.stats.flyT += dt; if ((m.out = (m.out || 0) - dt) <= 0 && G.energy <= 0) { land();")
e.r("window.__VAMP = { D, GAP, CR,","window.__VAMP = { shut, D, GAP, CR,")
e.done()
