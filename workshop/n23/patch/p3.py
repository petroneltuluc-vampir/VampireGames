R = '/home/user/vampiregames/'
def sub(name, pairs):
    p = R + name; t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)
sub('land.js', [
("""async function turn() { // a browser: full screen, so that the whole phone is the table; there it can also be turned
  if (canFull())""", """async function turn() { // the app turns the phone's screen itself. A browser goes to full screen first, so that the whole phone is the table
  if (app) { try { app.turn(flat); } catch {} return true; }
  if (canFull())"""),
("""  flat = !flat; if (app) app.turn(flat); else if (!await turn()) flat = false;
""", """  flat = !flat; const done = await turn(); if (!done) flat = false;
"""),
("""  wayLabel(); T.toast(flat ? 'The table stays on its side.' : 'The table turns with your phone.');
""", """  wayLabel(); T.toast(!done ? 'This browser can\\'t turn the table. Turn your phone.' : flat ? 'The table stays on its side.' : 'The table turns with your phone.');
"""),
("""  if (flat) try { app?.turn?.(true); } catch {}
  if (navigator.userActivation?.isActive) turn(); // the table opens right after a tap (Start game, Join)
""", """  if (app ? flat : navigator.userActivation?.isActive) turn(); // in a browser the table opens right after a tap (Start game, Join)
"""),
("""' When the phone lies on its side, the two halves stand next to each other. Swipe""", """' On a computer, or when the phone lies on its side, the two halves stand next to each other. Swipe"""),
])
