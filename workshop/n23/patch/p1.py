# the upright card table: same size as lying down, and the table turns with the phone
import re
R = '/home/user/vampiregames/'
def sub(name, pairs):
    p = R + name; t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)

sub('land.js', [
("""// The card table for a phone on its side. All six games of Vampire Cards use it.
//  Left half:   the table, with the trump in the bottom right corner.
//  Right half:  on top the bid, in the middle your cards as a fan, at the bottom the line of the chat (chat.js).
//  Next screen: swipe left for the score board, with the buttons for sound, light or dark and the Menu on top.
""", """// The card table for a phone, on its side or upright. All six games of Vampire Cards use it.
//  One half:    the table, with the trump in the bottom right corner. On the left, or on top when the phone is held upright.
//  Other half:  on top the bid, in the middle your cards as a fan, at the bottom the line of the chat (chat.js).
//  Next screen: swipe left for the score board, with the buttons for sound, light or dark, on its side, and the Menu on top.
"""),
("""  <div id="lHint" hidden><span>Turn your phone on its side.</span><button id="lTurn" type="button" hidden>Turn the table</button><button id="lHintX" type="button" aria-label="Close this hint">✕</button></div>
""", ""),
("""let now = null, late = false, W = 0, H = 0, up = false, page = 0, hintOff = false;
""", """let now = null, late = false, W = 0, H = 0, up = false, page = 0;
"""),
("""let turned = false;
async function turn() { // full screen and on its side, where the browser can do that
  if (!canFull()) return;
  try { await document.documentElement.requestFullscreen({ navigationUI: 'hide' }); turned = true; await screen.orientation.lock('landscape'); } catch {}
}
function turnBack() {
  if (!turned) return; turned = false;
  try { screen.orientation.unlock(); } catch {}
  if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
}
document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) turned = false; size(); });
""", """/* The table turns with the phone, like every other page. A button on the second screen lays it on its side for good, also when the phone's own rotation is off. */
const canTurn = () => app ? !!app.turn : phone() && !!document.documentElement.requestFullscreen && !!screen.orientation?.lock;
let flat = false, turned = false; try { flat = localStorage.getItem('vg-flat') === '1'; } catch {}
async function turn() { // a browser: full screen, so that the whole phone is the table; there it can also be turned
  if (canFull()) { try { await document.documentElement.requestFullscreen({ navigationUI: 'hide' }); turned = true; } catch {} }
  if (!flat) { try { screen.orientation.unlock(); } catch {} return true; }
  try { await screen.orientation.lock('landscape'); return true; } catch { return false; }
}
function turnBack() {
  if (!turned) return; turned = false;
  try { screen.orientation.unlock(); } catch {}
  if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
}
document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) turned = false; size(); });
const way = h('button', { id: 'lWay', type: 'button', class: 'sndbtn', onclick: async () => {
  flat = !flat; if (app) app.turn(flat); else if (!await turn()) flat = false;
  try { if (flat) localStorage.setItem('vg-flat', '1'); else localStorage.removeItem('vg-flat'); } catch {}
  wayLabel(); T.toast(flat ? 'The table stays on its side.' : 'The table turns with your phone.');
} });
way.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="10.5" width="19" height="10.5" rx="2.4"/><path d="M5.5 14v3.5M5 6.5a9.5 9.5 0 0 1 12.5-.8M18 2.4l-.3 3.5-3.5.1"/></svg>';
function wayLabel() { const t = flat ? 'The table stays on its side. Tap to let it turn with your phone' : 'Keep the table on its side'; way.title = t; way.setAttribute('aria-label', t); way.setAttribute('aria-pressed', String(flat)); }
"""),
("""  document.body.classList.add('atland'); box.hidden = false; hintOff = false; page = 0;""", """  document.body.classList.add('atland'); box.hidden = false; page = 0;"""),
("""  for (const el of home) (el.id === 'conn' ? $('lConn') : $('lSet')).append(el);
""", """  for (const el of home) (el.id === 'conn' ? $('lConn') : $('lSet')).append(el);
  if (canTurn()) { $('lSet').append(way); wayLabel(); }
"""),
("""  try { app?.turn?.(true); } catch {}
""", """  if (flat) try { app?.turn?.(true); } catch {}
"""),
("""'on the left the players and the cards on the table, on the right your own cards. Tap a card and it pops up, then tap the button under it. Hold a card and drag it to move it in your hand. Swipe left for the score board and the Menu, swipe right to come back.') }));
""", """'the players and the cards on the table are on top, your own cards below them. Tap a card and it pops up, then tap the button under it. Hold a card and drag it to move it in your hand.') + ' When the phone lies on its side, the two halves stand next to each other. Swipe left for the score board and the Menu, swipe right to come back.' + (canTurn() ? ' The table turns with your phone. The button with the phone and the arrow on top of the score board keeps it on its side.' : '') }));
"""),
("""  for (const el of home) row.append(el);
""", """  for (const el of home) row.append(el); way.remove();
"""),
("""$('lTurn').onclick = $('lFull').onclick = turn; $('lHintX').onclick = () => { hintOff = true; size(); };
""", """$('lFull').onclick = turn;
"""),
("""/* ---------- sizes ----------
   --u is 1 for a table half of 360 x 330 points, the size on a small phone. Everything on the table follows it. */
""", """/* ---------- sizes ----------
   --u is 1 for a table of 350 x 326 points, about the size on a small phone. Everything follows it, and both ways of holding the phone give the same (land.css). */
"""),
("""  $('lHint').hidden = !(up && !app && phone() && !hintOff); $('lTurn').hidden = $('lFull').hidden = !canFull(); if (up) $('lFull').hidden = true;
  const u = clamp(Math.min(left.clientWidth / 360, left.clientHeight / 330), .55, 2.1); box.style.setProperty('--u', u.toFixed(3));
""", """  $('lFull').hidden = !canFull();
  for (let i = 0; i < 2; i++) box.style.setProperty('--u', clamp(Math.min(left.clientWidth / 350, left.clientHeight / 326), .55, 2.1).toFixed(3)); // twice: the edge of the table follows it too
  document.body.style.setProperty('--mid', up ? right.offsetTop + 'px' : '');
"""),
])
sub('land.css', [
("""/* The card table for a phone on its side (land.js). Loaded after theme.css.
   --u is 1 when half of the screen is 360 x 330 points, as on a small phone; on a tablet or computer it grows. */
""", """/* The card table for a phone, on its side or upright (land.js). Loaded after theme.css.
   --u is 1 when the table is 350 x 326 points, about as on a small phone; on a tablet or computer it grows. */
"""),
("""/* held upright: the table above, your cards below */
#land.up #lTable{grid-template:auto minmax(0,44fr) minmax(0,56fr)/minmax(0,1fr)}
#land.up #lLeft{margin:max(var(--gap),env(safe-area-inset-top,0px)) var(--gap) 2px;grid-row:2}
#land.up #lRight{padding-inline:max(calc(var(--u)*9px),env(safe-area-inset-left,0px));grid-row:3}
#lHint{grid-row:1;display:flex;align-items:center;justify-content:center;gap:10px;padding:max(6px,env(safe-area-inset-top,0px)) 8px 0;font-weight:600}
#lHint button{padding:7px 12px}#lHint #lHintX{background:none;padding:7px 10px}
#land:not(.up) #lHint{display:none}
""", """/* held upright: the table on top, your cards and the chat below it. Both halves are as big as on the phone's side:
   the table is as wide as the screen and keeps its shape, and it never takes more than half of the height. */
#land.up #lTable{--top:env(safe-area-inset-top,0px);grid-template:min(calc(92.5vw + var(--top)),calc(50% + var(--top)/2 - env(safe-area-inset-bottom,0px)/2)) minmax(0,1fr)/minmax(0,1fr)}
#land.up #lLeft{margin:max(var(--gap),var(--top)) var(--gap) 2px}
#land.up #lRight{padding-inline:max(calc(var(--u)*9px),env(safe-area-inset-left,0px))}
"""),
("""body.atland:has(#land.up) .toast{left:50%;top:45%;max-width:92%}
""", """body.atland:has(#land.up) .toast{left:50%;top:calc(var(--mid) + 5px);max-width:92%}
"""),
("""#lSet #mode{width:clamp(44px,calc(var(--u)*44px),58px);padding:0}#lSet #mode svg{width:21px;height:21px}
""", """#lSet #mode,#lSet #lWay{width:clamp(44px,calc(var(--u)*44px),58px);padding:0}#lSet #mode svg,#lSet #lWay svg{width:21px;height:21px}
#lSet #lWay svg{width:23px;height:23px}#lSet #lWay[aria-pressed=true]{background:var(--fill);color:var(--gold-ink)}
"""),
])
sub('chess.html', [
("""#land.up:has(.chess) #lTable{grid-template-rows:auto min(100vw,56vh) minmax(0,1fr)}
""", """#land.up:has(.chess) #lTable{grid-template-rows:min(calc(100vw + var(--top)),56%) minmax(0,1fr)}
"""),
("""  how: 'on the left the board, on the right both players and the moves. Tap one of your pieces, tap the square where it goes, and then the Play button. Until then you can choose another square or another piece. Swipe left for the score board and the Menu, swipe right to come back.',
""", """  how: 'the board is on top, both players and the moves below it. Tap one of your pieces, tap the square where it goes, and then the Play button. Until then you can choose another square or another piece.',
"""),
("""// The table lies on its side (land.js). On the left the board, on the right both players, the moves, and the chosen move with the Play button.
""", """// The table (land.js). In one half the board, in the other both players, the moves, and the chosen move with the Play button.
"""),
])
sub('poker.html', [
("""  how: 'on the left the players, the pot and the shared cards, on the right the betting and your own cards. An eye on a card: everybody sees it. Swipe left for the score board and the Menu, swipe right to come back.',
""", """  how: 'the players, the pot and the shared cards are on top, the betting and your own cards below them. An eye on a card: everybody sees it.',
"""),
("""// The table lies on its side (land.js). On the left the players, the pot and the shared cards, on the right the betting and your own cards.
""", """// The table (land.js). In one half the players, the pot and the shared cards, in the other the betting and your own cards.
"""),
])
sub('oracle.html', [("""// The table lies on its side (land.js): the players and their cards on the left, the bid and your cards on the right.
""", """// The table (land.js): the players and their cards in one half, the bid and your cards in the other.
""")])
sub('escoba.html', [("""// The table lies on its side (land.js): the players and the open cards on the left, your cards on the right.
""", """// The table (land.js): the players and the open cards in one half, your cards in the other.
""")])
sub('septica.html', [("""// The table lies on its side (land.js): the players and the trick on the left, your cards on the right.
""", """// The table (land.js): the players and the trick in one half, your cards in the other.
""")])
sub('schafkopf.html', [("""// The table lies on its side (land.js): the players, the trick and the game that is played on the left, the announcing and your cards on the right.
""", """// The table (land.js): the players, the trick and the game that is played in one half, the announcing and your cards in the other.
""")])
for name, v in dict(oracle=50, escoba=32, septica=10, schafkopf=8, poker=5, chess=17).items():
    sub(name + '.html', [(f"const APP_VERSION = '{v}';", f"const APP_VERSION = '{v + 1}';"), ("const land = VGLand({\n  h, chat, act:", "const land = VGLand({\n  h, chat, toast, act:")])
print('done')
