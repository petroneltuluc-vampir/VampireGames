# a sound that has faded away stops, instead of running on silently. Run once.
F = '/home/user/vampiregames/flight.html'; s = open(F, encoding='utf-8').read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
sub("if (t < old.end) old.g.gain.setTargetAtTime(0, t, tail);", "if (t < old.end) { old.g.gain.setTargetAtTime(0, t, tail); old.s.stop(t + tail * 7); }")
sub("SHOT.last.set(who, { g, n, end: t + L[n][1] });", "SHOT.last.set(who, { s, g, n, end: t + L[n][1] });")
open(F, 'w', encoding='utf-8').write(s)
