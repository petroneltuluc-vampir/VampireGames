F='/home/user/vampiregames/flight.html'; H=open(F,encoding='utf-8').read()
def sub(a,b,n=1):
    global H
    assert H.count(a)==n,(H.count(a),a[:90]); H=H.replace(a,b)
sub("\n  if (want === 'bStart' && typeof DeviceOrientationEvent !== 'undefined' && DeviceOrientationEvent.requestPermission) want = null; // an iPhone only allows steering by tilting right after a tap: it has to be tapped again", "")
sub("return true; } catch (e) { felt = null; return false; } })();\n", "return true; } catch (e) { felt = null; return false; } })();\n  if (want === 'bStart' && isTouch) motion().then(yes => { if (!yes && want === 'bStart' && !felt) { want = null; view(); } }); // Fly was tapped on the page before. If steering by tilting is not allowed yet (iPhone), only a new tap can ask for it\n")
sub("  // ---------------- what a browser only allows during a tap: to feel how the phone is held (iPhone), and the full screen", "  // ---------------- what a browser only allows during a tap: to feel how the phone is held, and the full screen")
open(F,'w',encoding='utf-8').write(H)
