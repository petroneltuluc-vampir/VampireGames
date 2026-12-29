from conv import *
import re
s = common('chess.html', 'Chess', '.27', hand=False)
s = swap(s, "invite: () => LOCAL ?", "how: 'on the left the board, on the right both players and the moves. Tap one of your pieces, tap the square where it goes, and then the Play button. Until then you can choose another square or another piece. Swipe left for the score board, swipe right to come back.',\n  invite: () => LOCAL ?")
s = s.replace("/* Escoba */\n", "")
# styles
a = s.index(".boardpanel{padding:12px"); b = s.index(".board{position:relative;display:grid", a); s = s[:a] + s[b:]
s = swap(s, "aspect-ratio:1;border:7px solid var(--rim);border-radius:10px;overflow:hidden;box-shadow:0 0 0 1px #2b1a0d,0 10px 26px rgba(0,0,0,.45);", "aspect-ratio:1;border:calc(var(--u)*5px) solid var(--rim);border-radius:calc(var(--u)*9px);overflow:hidden;box-shadow:0 0 0 1px #2b1a0d,0 3px 12px rgba(0,0,0,.35);")
s = swap(s, "box-shadow:0 0 0 1px #0b0f14,0 0 18px rgba(63,216,255,.18),0 10px 26px rgba(0,0,0,.45)}", "box-shadow:0 0 0 1px #0b0f14,0 3px 12px rgba(0,0,0,.35)}")
s = swap(s, "button.sq{position:relative;display:block;width:100%;height:auto;aspect-ratio:1;", "#land button.sq{position:relative;display:block;width:100%;height:auto;aspect-ratio:1;")
s = re.sub(r"\.promo\{position:absolute[^\n]*\n\.promo \.pbtn\{[^\n]*\n\.promo \.pbtn:hover[^\n]*\n\.promo \.pbtn \.pc[^\n]*\n", "", s)
a = s.index(".pbar{display:flex;"); b = s.index(".pcprev{", a)
s = s[:a] + """.sq.aim::before{background:rgba(255,205,60,.62);box-shadow:inset 0 0 0 calc(var(--u)*3px) var(--hi)}
.sq .pc.from{opacity:.32}
/* at the table: --u comes from land.css */
#lLeft.chess{background:none;box-shadow:none;border-radius:0;display:grid;place-items:center;container-type:size;margin-right:0}
#lLeft.chess::before{display:none}
.chess .board{width:min(100cqw,100cqh)}
#land.up:has(.chess) #lTable{grid-template-rows:auto min(100vw,56vh) minmax(0,1fr)}
.pbars{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:calc(var(--u)*6px)}
.pbar{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:0 calc(var(--u)*6px);padding:calc(var(--u)*4px) calc(var(--u)*5px) calc(var(--u)*4px) calc(var(--u)*9px);border-radius:calc(var(--u)*13px);background:var(--felt);box-shadow:var(--shadow),0 0 0 1px var(--line);min-height:calc(var(--u)*47px)}
.pbar.turn{box-shadow:0 0 0 calc(var(--u)*3px) var(--hi)}.pbar.off{opacity:.62}
.pname{display:flex;align-items:center;gap:calc(var(--u)*5px);font-weight:700;min-width:0}.pname>span:nth-child(2){overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pcolor{flex:none;width:calc(var(--u)*14px);height:calc(var(--u)*14px);border-radius:50%;border:1.5px solid #2b2420}.pcolor.w{background:#fbf4e4}.pcolor.b{background:#2b2420;box-shadow:0 0 0 1px var(--muted)}
.taken{display:flex;align-items:center;height:calc(var(--u)*17px);min-width:0;color:var(--muted);font-size:var(--s);font-weight:700}
.taken .tk{flex:none;width:calc(var(--u)*16px);height:calc(var(--u)*16px);margin-right:calc(var(--u)*-6.5px);background:center/contain no-repeat}.taken .more{margin-left:calc(var(--u)*10px)}
.clock{grid-column:2;grid-row:1/3;font-weight:700;font-size:calc(var(--t)*1.2);font-variant-numeric:tabular-nums;padding:calc(var(--u)*5px) calc(var(--u)*7px);border-radius:calc(var(--u)*9px);background:var(--felt-2);min-width:calc(var(--u)*54px);text-align:center}
.clock.run{background:var(--ink);color:var(--bg)}.clock.low{color:var(--bad)}.clock.run.low{background:var(--bad);color:#fff}
.moves{list-style:none;margin:0;padding:0;font-variant-numeric:tabular-nums}
.moves li{display:grid;grid-template-columns:2.4em 1fr 1fr;gap:4px}.moves .mn{color:var(--muted)}
.moves .now{color:var(--gold);font-weight:700}
#lA .moves{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:2px 14px}
#lMid .moves{align-self:stretch;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:calc(var(--u)*3px) calc(var(--u)*16px);padding:calc(var(--u)*4px) calc(var(--u)*8px);font-size:calc(var(--t)*1.1)}
.become{display:flex;gap:calc(var(--u)*7px)}
#land .become button{position:relative;width:calc(var(--u)*66px);height:calc(var(--u)*66px);padding:0;background:#ecd6ae;border-radius:calc(var(--u)*13px);box-shadow:var(--shadow)}
#land .become button.on{box-shadow:0 0 0 calc(var(--u)*4px) var(--hi)}
.become .pc{position:absolute;inset:6%;background:center/contain no-repeat}
""" + s[b:]
# choosing and playing a move
s = swap(s, "let sel = null, promo = null, confirmResign = false, clockOffset = 0;", "let sel = null, aim = null, become = 'q', confirmResign = false, clockOffset = 0; // sel: the chosen piece, aim: where it goes, become: what a pawn becomes at the far side")
s = swap(s, "if (!isMyTurn(V)) { sel = null; promo = null; }", "if (!isMyTurn(V)) sel = aim = null;")
a = s.index("function renderGame() {"); b = s.index("// What each side has taken, and who is ahead in material.")
s = s[:a] + r'''// The table lies on its side (land.js). On the left the board, on the right both players, the moves, and the chosen move with the Play button.
const half = x => String(x).replace('0.5', '½').replace('.5', '½');
function renderGame() {
  const me = V.me, off = pending || lostHost, my = isMyTurn(V), bottom = myColor() || 'w', top = bottom === 'w' ? 'b' : 'w', over = V.phase === 'over', move = aimed(), focus = document.activeElement?.closest?.('.sq')?.dataset.sq;
  land.show({
    ...status(), turn: V.phase === 'play' ? colorSeat(V.pos.side) : null, look: 'chess',
    bid: h('div', { class: 'pbars' }, playerBar(top), playerBar(bottom)),
    left: boardEl(bottom === 'b', move),
    mid: move && move.p ? [h('p', { class: 'sub', text: 'Your pawn becomes a' }), h('div', { class: 'become' }, 'qrbn'.split('').map(t => h('button', { type: 'button', class: become === t ? 'on' : '', 'aria-label': PIECE_NAME[t], 'aria-pressed': String(become === t), onclick: () => { become = t; render(); } },
      h('span', { class: 'pc', style: `background-image:${pieceURL(bottom === 'w' ? t.toUpperCase() : t, V.pieces)}` }))))] : V.moves.length ? moveList() : h('p', { class: 'sub', text: 'White moves first.' }),
    play: () => over ? me < 0 ? null : { text: 'Play again', name: 'with the other colour', off, go: () => act({ t: 'next' }) }
      : me >= 0 && V.drawOffer === 1 - me ? [{ text: 'Accept the draw', off, go: () => act({ t: 'drawreply', yes: true }) }, { text: 'Play on', second: true, off, go: () => act({ t: 'drawreply', yes: false }) }]
      : confirmResign ? [{ text: 'Yes, resign', off, go: () => { confirmResign = false; act({ t: 'resign' }); } }, { text: 'Keep playing', second: true, go: () => { confirmResign = false; render(); } }]
      : my ? { text: 'Play', name: move ? moveName(move) : sel === null ? 'tap a piece first' : 'tap a square', off: off || !move, go: () => { const m = move; act({ t: 'move', f: m.f, to: m.t, ...(m.p ? { p: m.p } : {}) }); } } : null,
    small: over || me < 0 || confirmResign || V.drawOffer === 1 - me ? null : [{ text: V.drawOffer === me ? 'Draw offered' : 'Draw?', title: 'Offer a draw', off: off || !V.moves.length || V.drawOffer === me, go: () => act({ t: 'draw' }) }, { text: 'Resign', off, go: () => { confirmResign = true; render(); } }],
    board: [land.points([0, 1].map(i => ({ name: nameOf(i), value: half(V.scores[i]), first: V.scores[i] > V.scores[1 - i] }))), scorePanel(), movesPanel()],
    info: land.about(['Game', V.round], ['Clock', V.minutes ? `${V.minutes} minutes each` : 'No clock'], me < 0 ? ['You', 'are watching'] : ['You play', bottom === 'w' ? 'White' : 'Black']),
  });
  if (focus) document.querySelector(`.sq[data-sq="${focus}"]`)?.focus({ preventScroll: true });
}
''' + s[b:]
a = s.index("function playerBar(color) {"); b = s.index("/* ---------- the board ----------", a)
s = s[:a] + r'''function playerBar(color) {
  const i = colorSeat(color), s = V.seats[i], taken = capturedBy(color), diff = material(color) - material(color === 'w' ? 'b' : 'w'), turn = V.phase === 'play' && V.pos.side === color, away = !s.online && !s.bot;
  const bar = h('div', { class: 'pbar' + (turn || (V.phase === 'over' && V.result.winner === i) ? ' turn' : '') + (away && !s.autoplay ? ' off' : '') },
    h('div', { class: 'pname' }, h('span', { class: 'pcolor ' + color, title: color === 'w' ? 'White' : 'Black' }), h('span', { text: nameOf(i) }), s.bot ? land.robot() : s.autoplay ? h('span', { class: 'lcpu', text: 'auto' }) : away ? h('span', { class: 'lcpu', text: 'away' }) : null),
    h('div', { class: 'taken' }, taken.map(p => h('span', { class: 'tk', style: `background-image:${pieceURL(p, V.pieces)}` })), diff > 0 ? h('span', { class: 'more', text: '+' + diff }) : null));
  if (V.clock) { const ms = clockLeft(color); bar.append(h('span', { class: 'clock' + (turn ? ' run' : '') + (ms < 20000 ? ' low' : ''), 'data-c': color, text: clockText(ms) })); }
  return bar;
}
''' + s[b:]
a = s.index("/* ---------- the board ----------"); b = s.index("function enableBoardDrag(board) {")
s = s[:a] + r'''/* ---------- the board ----------
   Tap one of your pieces, then the square to move it to (or drag it there): the piece stands there, but only the Play button plays the move.
   Dots show where it can go; a ring shows a piece you can take. */
function legalFrom(sq) { return isMyTurn(V) && !pending && !lostHost ? legalMoves(V.pos).filter(m => m.f === sq) : []; }
function aimed() { return sel === null || aim === null ? null : legalFrom(sel).find(m => m.t === aim && (!m.p || m.p === become)) || null; }
function aimAt(f, t) {
  if (!legalFrom(f).some(m => m.t === t)) return false;
  sel = f; aim = t; become = 'q'; confirmResign = false; render(); return true;
}
function tapSquare(sq) {
  if (Date.now() - suppressClick < 350 || !isMyTurn(V)) return;
  const p = V.pos.b[sq];
  if (sel !== null && sq === aim) { aim = null; render(); return; } // the piece goes back
  if (sel !== null && sq !== sel && aimAt(sel, sq)) return;
  sel = p && colorOf(p) === myColor() && (sel !== sq || aim !== null) ? sq : null; aim = null;
  render();
}
function moveName(m) { // the chosen move in words, for the button
  const p = PIECE_NAME[typeOf(V.pos.b[m.f])];
  if (m.castle) return m.castle === 'k' ? 'castle, short side' : 'castle, long side';
  return (m.c ? `${p} takes ${PIECE_NAME[typeOf(m.c)]} on ${sqName(m.t)}` : `${p} to ${sqName(m.t)}`).replace(/^./, c => c.toUpperCase());
}
function boardEl(flip, move) {
  const b = move ? makeMove(V.pos, move).b : V.pos.b, lm = V.lastMove, targets = sel !== null ? legalFrom(sel) : [];
  const checkSq = inCheck(V.pos) && !move ? kingSq(b, V.pos.side) : -1;
  const board = h('div', { class: 'board' + (V.pieces === 'robots' ? ' robots' : ''), role: 'grid', 'aria-label': 'Chess board' });
  for (let row = 0; row < 8; row++) for (let col = 0; col < 8; col++) {
    const r = flip ? row : 7 - row, f = flip ? 7 - col : col, sq = r * 8 + f, from = move && sq === move.f, p = from ? V.pos.b[sq] : b[sq];
    const dark = (r + f) % 2 === 0;
    let cls = 'sq ' + (dark ? 'dk' : 'lt');
    if (lm && (lm.f === sq || lm.t === sq)) cls += ' last';
    if (sel === sq) cls += ' sel';
    if (move && sq === move.t) cls += ' aim';
    if (sq === checkSq) cls += ' chk';
    const tg = targets.find(m => m.t === sq && !(move && sq === move.t));
    const label = sqName(sq) + (p ? ` ${colorOf(p) === 'w' ? 'white' : 'black'} ${PIECE_NAME[typeOf(p)]}` : '') + (from ? ', moves away' : tg ? ', can go here' : '');
    const el = h('button', { class: cls, type: 'button', 'data-sq': sq, 'aria-label': label, onclick: () => tapSquare(sq) });
    if (p) el.append(h('span', { class: 'pc' + (from ? ' from' : ''), style: `background-image:${pieceURL(p, V.pieces)}` }));
    if (tg) el.append(h('span', { class: tg.c ? 'ring' : 'dot' }));
    if (col === 0) el.append(h('span', { class: 'co rk', text: r + 1 }));
    if (row === 7) el.append(h('span', { class: 'co fl', text: FILES[f] }));
    board.append(el);
  }
  enableBoardDrag(board);
  return board;
}
''' + s[b:]
s = swap(s, "const el = e.target.closest('.sq'); if (!el || promo || (e.pointerType", "const el = e.target.closest('.sq'); if (!el || (e.pointerType")
s = swap(s, "if (sel !== d.sq) { sel = d.sq; showTargets(board, d.sq); }", "sel = d.sq; aim = null; showTargets(board, d.sq);")
s = swap(s, "if (tsq < 0 || tsq === d.sq || !tryMove(d.sq, tsq)) render();", "if (tsq < 0 || tsq === d.sq || !aimAt(d.sq, tsq)) render();")
s = swap(s, "  for (const el of board.querySelectorAll('.sq.sel')) el.classList.remove('sel');", "  for (const el of board.querySelectorAll('.sq.sel,.sq.aim')) el.classList.remove('sel', 'aim');")
# status, buttons, moves
a = s.index("function statusLine() {"); b = s.index("function scorePanel() {")
s = s[:a] + r'''function status() {
  let txt = '', mine = false;
  if (V.phase === 'play') {
    const side = V.pos.side, i = colorSeat(side), check = inCheck(V.pos); mine = isMyTurn(V);
    if (V.me >= 0 && V.drawOffer === 1 - V.me) { txt = `${nameOf(1 - V.me)} offers a draw.`; mine = true; }
    else if (confirmResign) txt = 'Give up this game?';
    else if (mine) txt = aim !== null ? 'Play this move, or choose another one.' : sel !== null ? 'Tap the square where it goes.' : check ? 'Check! Get your king out of check.' : 'Your move: tap a piece.';
    else txt = `${check ? 'Check! ' : ''}${nameOf(i)} to move.` + (V.drawOffer === V.me && V.me >= 0 ? ' You offered a draw.' : '');
  } else if (V.phase === 'over') { txt = resultText(V.result); mine = V.result.winner === V.me; }
  return { mine, say: txt };
}
function moveList() {
  const ol = h('ol', { class: 'moves' }), n = V.moves.length;
  for (let i = 0; i < n; i += 2) ol.append(h('li', null, h('span', { class: 'mn', text: (i / 2 + 1) + '.' }), [i, i + 1].map(k => h('span', { class: k === n - 1 ? 'now' : '', text: V.moves[k] || '' }))));
  return ol;
}
const movesPanel = () => h('section', { class: 'panel' }, h('h2', { text: `Game ${V.round}, the moves` }), V.moves.length ? moveList() : h('p', { class: 'sub', text: 'White moves first.' }));
''' + s[b:]
s = swap(s, "h('section', { class: 'panel' }, h('h2', { text: 'Score' }))", "h('section', { class: 'panel' }, h('h2', { text: 'Finished games' }))")
s = swap(s, "Tap one of your pieces: dots show where it can go, and rings show pieces you can take. Tap the square to move there, or drag the piece. When a pawn reaches the far side you choose what it becomes.", "Tap one of your pieces: dots show where it can go, and rings show pieces you can take. Tap a square, or drag the piece there. The move counts when you tap Play. When a pawn reaches the far side you choose what it becomes.")
save('chess.html', s)
