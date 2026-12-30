# open land: the guards stand where they see the way of the attackers
p='/home/user/vampiregames/flight.html'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
rep("""// a place inside the half of a team, q metres behind the shield and w metres beside the middle of the entrance. On open land w counts towards the side from which one sees more of the enemies who are coming
const LOOKS = LAND ? FRONT.gates.map(G => TEAMS.map((_, k) => { const E = TEAMS[1 - k]; return (E.z - G.z) * G.tx - (E.x - G.x) * G.tz > 0 ? -1 : 1; })) : null, atPost = (k, g, q, w) => RING ? CY.point(ringMod(CY.passes[g].s + ringIn(k, g) * q), w * CY.passes[g].look) : FRONT.at(g, FRONT.into(g, k) * q, w * LOOKS[g][k]);
""", """// a place inside the half of a team, q metres behind the shield and w metres beside the middle of the entrance. On open land q counts straight ahead, even if the road bends, and w towards the side from which one sees more of the enemies who are coming
const postOf = (k, g, q, w) => { const G = FRONT.gates[g], e = FRONT.into(g, k), X = G.x + G.tx * e * q, Z = G.z + G.tz * e * q; for (; Math.abs(w) > 1 && collide(X - G.tz * w, Z + G.tx * w, 1.6) < 0; w -= Math.sign(w)) ; return [X - G.tz * w, Z + G.tx * w]; };
// where an attack on an entrance begins: on the road in front of it, as far away as the road is free. [entrance][team]: how many metres
const LANE = LAND ? FRONT.gates.map(G => [0, 1].map(k => { const e = FRONT.into(G.k, k); let q = G.deep[e > 0 ? 1 : 0] + 6; for (; q < 74; q += 4) { const [x, z] = FRONT.at(G.k, e * (q + 4), 0); if (collide(x, z, 3.4) < 0) break; } return q; })) : null;
const LOOKS = LAND ? FRONT.gates.map((G, g) => TEAMS.map((_, k) => { // the way of the attackers: from their base to the beginning of the attack, and on the road to the entrance
  const e = FRONT.into(g, 1 - k), far = LANE[g][1 - k], [X, Z] = FRONT.at(g, e * far, 0), way = []; for (let q = 6; q <= far; q += 4) way.push(FRONT.at(g, e * q, 0)); let [x, z] = [TEAMS[1 - k].x, TEAMS[1 - k].z]; for (let i = 0; i < 90 && Math.hypot(X - x, Z - z) > 8; i++) { [x, z] = NAV.to(x, z, X, Z, 9); if (Math.hypot(G.x - x, G.z - z) < 110) way.push([x, z]); }
  const seen = w => { const [a, b] = postOf(k, g, 12, w), y = groundH(a, b) + 2; return way.filter(([x, z]) => clearLine(a, b, x, z, y, topY(x, z) + 2)).length; }; return seen(5.5) >= seen(-5.5) ? 1 : -1; })) : null, atPost = (k, g, q, w) => RING ? CY.point(ringMod(CY.passes[g].s + ringIn(k, g) * q), w * CY.passes[g].look) : postOf(k, g, q, w * LOOKS[g][k]);
""")
rep("""// where an attack on an entrance begins: on the road in front of it, as far away as the road is free. [entrance][team]: how many metres
const LANE = LAND ? FRONT.gates.map(G => [0, 1].map(k => { const e = FRONT.into(G.k, k); let q = G.deep[e > 0 ? 1 : 0] + 6; for (; q < 74; q += 4) { const [x, z] = FRONT.at(G.k, e * (q + 4), 0); if (collide(x, z, 3.4) < 0) break; } return q; })) : null;
function landRaid""", """function landRaid""")
rep("window.__FLIGHT = { bendWay,", "window.__FLIGHT = { LOOKS, bendWay,")
open(p,'w').write(s)
