# the race: recorded shots, one kind per vehicle. Run once.
import re
F = '/home/user/vampiregames/flight.html'; s = open(F, encoding='utf-8').read(); s0 = s
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# 1. loading: when the sound starts, not before
sub("""const EN = { lastV: 0, lastT: 0, acc: 0, load: 0, f: 0 };
""", """const EN = { lastV: 0, lastT: 0, acc: 0, load: 0, f: 0 };
// The shots are recordings, one kind for every vehicle, all in one file (racing/shots.bin, see THIRD_PARTY_NOTICES.md). A table at its start says where they are.
// Until the file is there, every gun sounds like a simple pulse.
const SHOT = { last: new Map() };
const shotsLoad = () => SHOT.get ||= (async () => {
  try {
    const r = await fetch('./racing/shots.bin'); if (!r.ok) throw 0; const b = await r.arrayBuffer(), n = new DataView(b).getUint32(0, true), T = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n)));
    const q = await new Promise((ok, no) => { AU.ctx.decodeAudioData(b.slice(4 + n), ok, no)?.catch?.(() => {}); }), x = q.getChannelData(0);
    let i = 0; while (i < x.length && Math.abs(x[i]) < .2) i++; // not every browser puts the same silence in front of an MP3: the first loud moment tells how much
    SHOT.off = i / q.sampleRate - T.first; SHOT.T = T; SHOT.buf = q;
  } catch { SHOT.get = null; }
})();
""")
sub("""AU.windGain.connect(master);
  } catch (e) { AU.ctx = null; }""", """AU.windGain.connect(master); shotsLoad();
  } catch (e) { AU.ctx = null; }""")
# 2. the shots
a = s.index("  shot(kind, k) { // every kind of ammo has its own sound"); b = s.index("  hitmark() {", a)
s = s[:a] + """  shot(kind, k, who) { // every vehicle has its own. The next shot of a gun lets its last one fade away faster, so that fast fire stays clear; only the last one rings out
    if (!AU.ctx || k <= .02) return; const C = AU.ctx, t = C.currentTime, q = SHOT.buf && SHOT.T.at[kind]; if (!q) return sfx.laser(k); const [gain, tail, L] = q, old = SHOT.last.get(who);
    let n = Math.floor(Math.random() * L.length); if (old) { if (t < old.end) old.g.gain.setTargetAtTime(0, t, tail); if (L.length > 1 && n === old.n) n = (n + 1) % L.length; }
    const s = C.createBufferSource(), g = C.createGain(); s.buffer = SHOT.buf; s.playbackRate.value = .97 + Math.random() * .06; g.gain.value = gain * k; s.connect(g); g.connect(AU.master); s.start(t, L[n][0] + SHOT.off, L[n][1]); SHOT.last.set(who, { g, n, end: t + L[n][1] });
  },
  beam(k) { // crackles as long as it is called again and again, then it stops by itself
    if (!AU.ctx || k <= .02) return; const C = AU.ctx, t = C.currentTime, q = SHOT.buf && SHOT.T.loop.ray; let B = AU.beam;
    if (!q) { if (!(t - AU.beamT < .13)) { AU.beamT = t; sfx.laser(k * .5); } return; }
    if (!B || t >= B.end) { const s = C.createBufferSource(), g = C.createGain(), a = q[1] + SHOT.off, b = q[2] + SHOT.off; s.buffer = SHOT.buf; s.loop = true; s.loopStart = a; s.loopEnd = b; g.gain.value = 0; s.connect(g); g.connect(AU.master); s.start(t, a + Math.random() * (b - a)); B = AU.beam = { s, g, k: 0, at: 0, end: 0 }; }
    if (t - B.at > .02 || k > B.k) { B.k = k; B.at = t; B.end = t + .5; B.g.gain.cancelScheduledValues(t); B.g.gain.setTargetAtTime(q[0] * k, t, .02); B.g.gain.setTargetAtTime(0, t + .12, .05); B.s.stop(B.end); }
  },
""" + s[b:]
sub("""  shoot() { tone(190, .12, 'triangle', .35); tone(120, .16, 'sine', .3, .03); },
""", "")
sub("""  laser(k) { // a pulse: a tone that falls very fast""", """  laser(k) { // a simple pulse: a tone that falls very fast""")
# 3. who shoots
sub("""if (r.me) sfx.shot(carOf(r.car).ammo, 1); else if (d < 100) sfx.shot(carOf(r.car).ammo, .45 * (1 - d / 100));""", """if (r.me) sfx.shot(carOf(r.car).ammo, 1, r.id); else if (d < 100) sfx.shot(carOf(r.car).ammo, .45 * (1 - d / 100), r.id);""")
sub("""if (AU.ctx) AU.master.gain.value = AU.on ? .7 : 0; hush();""", """if (AU.ctx) AU.master.gain.value = AU.on ? .8 : 0; hush();""")
sub("""const APP_VERSION = '54';""", """const APP_VERSION = '55';""")
open(F, 'w', encoding='utf-8').write(s); print(len(s0), '->', len(s))
