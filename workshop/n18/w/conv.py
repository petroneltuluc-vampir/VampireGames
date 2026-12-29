# what is the same in all game pages: the new table's files, its object, the old drag code and the old styles go away
import re
R = '/home/user/wizard-repo/'
DROP = re.compile(r'^(\.bidwrap|\.bidtrump|\.rt[-{. ]|\.opps|\.seat|\.tablemid|\.trick|\.tcard|\.hand|\.bids|\.bidbox|\.accept|\.suitpick|\.card\.ghost|button\.card|\.seatcard|/\* round table \*/|\.msg|@media \(prefers-reduced-motion|\.info-compact|\.stk|\.lastmove|/\* on a computer: the table fits|@media \(min-width:700px\)\{\.rt|\.games)')
def swap(s, a, b, n=1):
    assert s.count(a) >= 1, 'not found: ' + a[:90]
    return s.replace(a, b) if n == 0 else s.replace(a, b, n)
def cut(s, a, b, new=''):
    i = s.index(a); j = s.index(b, i); return s[:i] + new + s[j:]
def common(name, title, index, hand=True, keep=None):
    s = open(R + name).read()
    a = s.index('<style>'); b = s.index('</style>'); out = []; gone = []
    for l in s[a:b].split('\n'): (gone if DROP.match(l) and not (keep and re.match(keep, l)) else out).append(l)
    s = s[:a] + '\n'.join(out) + s[b:]; print(name, len(gone), 'old rules removed')
    s = swap(s, '<link rel="stylesheet" href="theme.css">', '<link rel="stylesheet" href="theme.css">\n<link rel="stylesheet" href="land.css">')
    s = swap(s, '<script src="table.js"></script>', '<script src="table.js"></script>\n<script src="land.js"></script>')
    s = swap(s, "pending = false, confirmEnd = false, joinError", "pending = false, joinError")
    s = swap(s, "function setConn(s) { connState = s;", """const land = VGLand({
  h, chat, act: a => act(a), leave: () => leaveTable(), redraw: () => render(), rules: () => rulesPanel(), title: `%s · version ${APP_VERSION}`, index: %s,
  get V() { return V; }, get role() { return role; }, get lost() { return lostHost; },
  invite: () => LOCAL ? { address: hostAddress() && `http://${hostAddress()}:${LOCALINFO.port || 8080}`, qr: qrCode(shareLink(V.code)) } : null,
});
function setConn(s) { connState = s;""" % (title, index))
    if hand:
        s = swap(s, "let handOrder = null, handKey = null, drag = null, renderPending = false, suppressClick = 0;", "let handOrder = null, handKey = null;")
        s = cut(s, "function enableHandDrag(handEl) {", "function nameOf(i) {")
        s = swap(s, "  if (drag) { renderPending = true; return; } // don't redraw while a finger or the mouse is on a card\n", "")
    i = s.index("function render() {"); j = s.index("  $main.replaceChildren();\n", i)
    s = s[:j] + "  if (role && V && V.phase !== 'lobby') { $main.replaceChildren(); renderGame(); return; }\n  land.hide(); $main.replaceChildren();\n" + s[j + len("  $main.replaceChildren();\n"):]
    s = re.sub(r"  else \{\n    if \(lostHost\) \$main\.append\(h\('div', \{ class: 'banner', text: '[^\n]*\n    if \(V\.phase === 'lobby'\) renderLobby\(\); else renderGame\(\);\n  \}\n", lambda m: m.group(0).replace("if (V.phase === 'lobby') renderLobby(); else renderGame();", "renderLobby();"), s)
    assert 'else renderGame();' not in s
    return s
def save(name, s): open(R + name, 'w').write(s)
