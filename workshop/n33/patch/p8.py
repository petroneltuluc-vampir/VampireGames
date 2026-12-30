p='/home/user/vampiregames/flight.html'; s=open(p).read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
# the menu
rep("    'desert-flag': 'Capture the flag under a ringed planet. Two teams, two flags, and three wide tracks through a field of tall rocks.',",
    "    'desert-flag': 'Capture the flag in the whole land of the desert race, under a ringed planet. A shield wall cuts it into two halves and leaves only two entrances. Guard them, or break through.',")
rep("t === 'canyon-flag' ? 5 : 3); // (3 against 3", "/^(canyon|desert)-flag$/.test(t) ? 5 : 3); // (3 against 3")
# rooms: a phone with an older version has another map for this track
rep("trackNow = t => t + (t === 'canyon-flag' ? 3 : 2),", "trackNow = t => t + (/^(canyon|desert)-flag$/.test(t) ? 3 : 2),")
# whoever starts from a standstill only bumps into things at first
rep("""const HOVERS = CANYON || WORLD === 'desert', floating = o => o.hov && o.v < 5;""", """const HOVERS = CANYON || WORLD === 'desert', floating = o => o.hov && o.v < 5, BUMP = HOVERS ? 11 : 0; // slower than BUMP nobody crashes: whoever starts from a standstill in front of a rock only bumps into it, and is led around it""")
rep("""    const gap = S.ram ? -1 : collide(S.x, S.z, 0.75, S.y); S.ram = false;
    if (gap < 0) {
""", """    const gap = S.ram ? -1 : collide(S.x, S.z, 0.75, S.y), t = gap < 0 && !S.ram && S.v < BUMP && nearSolid(S.x, S.z, S.y)[0]; S.ram = false;
    if (t) { const dx = S.x - t[0], dz = S.z - t[1], d = Math.hypot(dx, dz) || 1, k = slide(S, dx / d, dz / d, -gap, dt); if (k > .3 && !S.scrape) { S.scrape = .5; sfx.thud(); S.shake = Math.max(S.shake || 0, k * .4); } }
    else if (gap < 0) {
""")
# the help
rep("There are only a few: ${RING ? 'in the narrow side ways and in the air over the road' : CTF ? 'at the high places' :", "There are only a few: ${RING ? 'in the narrow side ways and in the air over the road' : OPEN ? 'at the high places' :")
rep("as wide as the ${CTF ? 'path' : 'road'}.", "as wide as the ${OPEN ? 'path' : 'road'}.")
rep("${RING ? ' With one of them you can close an entrance for a while.' : ''}", "${SPLIT ? ' With one of them you can close an entrance for a while.' : ''}")
rep("    if (RING) { // a list of its own", "    if (SPLIT) { // a list of its own")
rep("      add('The canyon is a loop: <b>two ways</b> lead from base to base. A <b>violet shield wall</b> cuts it into two halves, one for each team. No vehicle and no shot gets through the wall. The only ways to the other side are its <b>two entrances</b>.');",
    "      add((RING ? 'The canyon is a loop: <b>two ways</b> lead from base to base. A <b>violet shield wall</b> cuts it into two halves, one for each team.' : 'A <b>violet shield wall</b> cuts the desert into two halves, one for each team. You can leave the road and fly anywhere in the land.') + ' No vehicle and no shot gets through the wall. The only ways to the other side are its <b>two entrances</b>.');")
rep("      add('The <b>map</b> shows the whole canyon: the half of each team in its colour, the entrances, the flags and everybody. If you only touch the rock or the violet wall, it leads you along. You crash when you hit the rock head-on.');",
    "      add(`The <b>map</b> shows the whole ${RING ? 'canyon' : 'desert'}: the half of each team in its colour, the entrances, the flags and everybody. If you only touch ${RING ? 'the rock' : 'a rock'} or the violet wall, it leads you along. You crash when you hit ${RING ? 'the rock' : 'a rock'} head-on.`);")
open(p,'w').write(s); print('ok')
