# Hovering in the Canyon Run: lean the phone all the way back (or hold the brake) and the vehicle stops and floats on the spot
import sys
F = '/home/user/vampiregames/flight.html'; t = open(F, encoding='utf-8').read()
def one(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:90]); t = t.replace(a, b)

one("const MAXV = 46, BASEV = 31, MINV = 17;\n",
    "const MAXV = 46, BASEV = 31, MINV = 17;\n"
    "// Hovering: whoever leans back as far as it goes (or keeps the brake down) stops and floats on the spot, and can turn and shoot there. Up to that point leaning back only slows down, as in the other worlds.\n"
    "// For now in the canyon only. o.hov: this vehicle hovers, or is about to\n"
    "const HOVERS = CANYON, floating = o => o.hov && o.v < 5;\n")

one("  const target = IN.speed >= 0 ? lerp(BASEV, MAXV, IN.speed) : lerp(BASEV, MINV, -IN.speed);\n",
    "  S.hov = HOVERS && IN.speed < (S.hov ? -.6 : -.8);\n"
    "  const target = S.hov ? 0 : IN.speed >= 0 ? lerp(BASEV, MAXV, IN.speed) : lerp(BASEV, MINV, -IN.speed);\n")

one("  const e = fly(S, dt, Math.sin(performance.now() / 380) * .06);\n",
    "  const e = fly(S, dt, floating(S) ? Math.sin(performance.now() / 600) * .2 : Math.sin(performance.now() / 380) * .06);\n")

# rock and things on the road push a vehicle on, but not one that hovers
one("o.v = Math.max(9, o.v * Math.exp(-dt * 3 * into)); return into; };",
    "o.v = Math.max(o.hov ? Math.min(9, o.v) : 9, o.v * Math.exp(-dt * 3 * into)); return into; };")
# standing still on purpose is not being stuck
one("  if (!(Math.hypot(o.x - o.hx, o.z - o.hz) < 5)) { o.hx = o.x; o.hz = o.z; o.hT = 0; return false; }\n",
    "  if (o.hov || !(Math.hypot(o.x - o.hx, o.z - o.hz) < 5)) { o.hx = o.x; o.hz = o.z; o.hT = 0; return false; }\n")
# without a tilt sensor: one finger on each side of the screen
one("    for (const x of touches.values()) st += x < innerWidth / 2 ? -1 : 1;\n",
    "    for (const x of touches.values()) st += x < innerWidth / 2 ? -1 : 1; if (HOVERS && touches.size > 1) sp = -1; // two fingers: the brake\n")
open(F, 'w', encoding='utf-8').write(t); print('done')
