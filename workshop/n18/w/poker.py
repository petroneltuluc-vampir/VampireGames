from conv import *
import re
s = common('poker.html', 'Poker', '.27', hand=False, keep=r'^\.pos')
s = swap(s, "invite: () => LOCAL ?", "book: () => V ? [V.cur || V.game, V.lim, V.bb].join() : '', // the rules change with the kind of poker\n  invite: () => LOCAL ?")
s = re.sub(r"  if \(v\.phase !== 'lobby' && \(!prev \|\| prev\.phase === 'lobby'\)\) setTimeout\([^\n]*\n", "", s, count=1)
s = swap(s, " document.body.classList.toggle('ingame', !!(role && V && V.phase !== 'lobby'));", "")
a = s.index("/* poker */"); b = s.index("</style>")
s = s[:a] + """/* poker */
.kinds{display:flex;flex-direction:column;gap:6px}.kinds .row{gap:8px}.kinds button{padding:9px 13px}
.kindinfo{background:var(--felt-2);border-radius:14px;padding:12px 14px}.kindinfo p{margin-top:2px}
.minis{display:inline-flex;justify-content:center;margin-top:3px}
.mini{--m:1px;display:block;flex:none;width:calc(var(--m)*25);height:calc(var(--m)*36);border-radius:calc(var(--m)*5);border:1px solid #cdbf9f;background:#fffdf7 0 calc(var(--m)*-4)/calc(var(--m)*100) calc(var(--m)*145) no-repeat;box-shadow:0 1px 2px rgba(0,0,0,.3)}
.mini.back{width:calc(var(--m)*20);height:calc(var(--m)*29);align-self:center;background:repeating-linear-gradient(45deg,var(--wiz-a) 0 4px,#6a4cb8 4px 8px);border-color:#fff}
.mini+.mini{margin-left:2px}
.mini.win{border-color:var(--gold);box-shadow:0 0 0 2px var(--gold)}
.shown,.ranking{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.shown li{background:var(--felt-2);border-radius:14px;padding:10px 12px;display:flex;flex-direction:column;gap:4px}
.shown .who{display:flex;justify-content:space-between;gap:10px;font-variant-numeric:tabular-nums}
.shown li>div:not(.who),.ranking li{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center}
.rules h2{margin:14px 0 8px;color:var(--ink)}
.rules .ranking{color:var(--ink)}
/* at the table: --u comes from land.css */
.ls .minis{display:flex;height:calc(var(--u)*36px)}.ls .mini{--m:calc(var(--u)*1px)}
.ls .mini+.mini{margin-left:calc(var(--u)*-3px)}.ls .mini.back+.mini{margin-left:calc(var(--u)*-10px)}.ls .mini.back+.mini.back{margin-left:calc(var(--u)*-12px)}
.ls .many .mini+.mini{margin-left:calc(var(--u)*-8px)}.ls .many .mini.back+.mini{margin-left:calc(var(--u)*-13px)}.ls .many .mini.back+.mini.back{margin-left:calc(var(--u)*-15px)}
.ls .mini.win{border-color:var(--hi);box-shadow:0 0 0 calc(var(--u)*2px) var(--hi)}
.ls .put{position:absolute;left:50%;bottom:calc(var(--u)*-9px);transform:translateX(-50%);background:var(--hi);color:var(--hi-ink);font-weight:700;border-radius:99px;padding:0 calc(var(--u)*9px);font-variant-numeric:tabular-nums;box-shadow:0 1px 4px rgba(0,0,0,.3)}
.ppot{position:absolute;left:50%;top:var(--y);transform:translate(-50%,-50%);text-align:center;line-height:1.15;font-size:var(--s);font-weight:600}
.ppot strong{display:block;font-size:calc(var(--t)*1.5);font-variant-numeric:tabular-nums;color:#fff}
.pboard{position:absolute;left:50%;top:66%;transform:translate(-50%,-50%);display:flex;gap:calc(var(--u)*5px)}
.slot{width:calc(var(--u)*50px);height:calc(var(--u)*72.5px);border:calc(var(--u)*1.5px) dashed rgba(255,255,255,.24);border-radius:calc(var(--u)*5px)}
.pboard .card.win{box-shadow:0 0 0 calc(var(--u)*3.5px) var(--hi),0 6px 16px rgba(0,0,0,.35)}
#lLeft .lcorner .lword{white-space:normal;line-height:1.15;border-radius:calc(var(--u)*11px)}
.pbets{display:flex;gap:calc(var(--u)*7px)}
#land .pbets button{flex:1 1 0;min-width:0;height:calc(var(--u)*41px);padding:0 4px;font-weight:700;background:var(--felt);box-shadow:var(--shadow),0 0 0 1px var(--line)}#land .pbets button.primary{background:var(--fill)}
.psize{display:flex;flex-direction:column;gap:calc(var(--u)*4px)}
.psize input{width:100%;height:calc(var(--u)*30px);margin:0;accent-color:var(--fill);touch-action:none}
.psize>div{display:flex;gap:calc(var(--u)*5px)}
#land .psize button{flex:1 1 0;height:calc(var(--u)*32px);padding:0 4px;background:var(--felt);box-shadow:0 0 0 1px var(--line)}
#lMid .kinds{width:100%}#lMid .kinds .row{gap:6px}#land #lMid .kinds button{padding:7px 11px;background:var(--felt);box-shadow:0 0 0 1px var(--line)}
""" + s[b:]
s = swap(s, "cards.length > 5 ? ' many'", "cards.length > 4 ? ' many'")
a = s.index("let sel = new Set(), betTo = null"); b = s.index("const winnersOf = r =>")
s = s[:a] + r'''let betTo = null, sizing = false, turnKey = '';
function freshTurn() { // forget the bet (and the picked cards) when something new has to be decided
  const k = [V.code, V.round, V.phase, V.si, V.turn, V.opt ? V.opt.bet : ''].join(); if (k !== turnKey) { turnKey = k; betTo = null; sizing = false; }
}
''' + s[b:]
a = s.index("// The others sit round the table in playing order"); b = s.index("const verb = (i, a, b) =>")
s = s[:a] + r'''// The table lies on its side (land.js). On the left the players, the pot and the shared cards, on the right the betting and your own cards.
const SEATS = { 2: [[50, 15]], 3: [[24, 15], [76, 15]], 4: [[17, 15], [50, 15], [83, 15]], 5: [[17, 41], [30, 15], [70, 15], [83, 41]], 6: [[17, 41], [17, 15], [50, 15], [83, 15], [83, 41]] };
const signed = n => (n > 0 ? '+' : '') + chipsTxt(n);
function renderGame() {
  freshTurn();
  const n = V.seats.length, me = V.me, off = pending || lostHost, my = isMyTurn(V), k = V.cur ? KINDS[V.cur] : null, r = V.result, winners = winnersOf(r), live = V.phase === 'play' || V.phase === 'choose', ended = !live;
  const picking = my && V.phase === 'play' && (V.step === 'draw' || V.step === 'toss'), inHand = me >= 0 && V.dealt[me] && !V.folded[me], pot = r ? r.pots.reduce((a, p) => a + p.amt, 0) : V.pot, last = ended && V.history[V.history.length - 1];
  const use = new Set([...winners].flatMap(i => { const x = r.info[i]; return x ? [...(r.pots.some(p => p.hi.includes(i)) ? x.use : []), ...(x.loUse && r.pots.some(p => p.lo && p.lo.includes(i)) ? x.loUse : [])] : []; }));
  const mine = !inHand ? [] : k && k.fam === 'stud' ? V.myHand : sortHand(V.myHand, k), kinds = V.phase === 'choose' && my;
  land.show({
    ...status(), turn: live ? V.turn : null, key: turnKey, look: 'plain',
    side: me < 0 ? null : [last ? land.chip('This hand', signed(last.d[me])) : null, land.chip('Your chips', chipsTxt(V.chips[me]))],
    bid: [my && V.phase === 'play' && !picking ? betArea(off) : null, V.have && inHand ? h('p', { class: 'sub', text: `You have: ${V.have}` }) : null],
    left: [...land.seats({ n, me: Math.max(0, me), place: [[50, 92.5], ...SEATS[n]],
      seat: i => { const s = V.seats[i], turn = live && V.turn === i, won = winners.has(i), out = !V.dealt[i] && V.phase !== 'choose', away = !s.online && !s.autoplay, info = r && r.info[i];
        return { name: nameOf(i), turn: turn || won, dealer: i === V.dealer, off: away || V.folded[i] || out, cpu: s.bot ? 'CPU' : s.autoplay ? 'auto' : null,
          tag: turn ? V.phase === 'choose' ? 'Picks the game' : i === me ? 'Your turn' : 'Thinking' : won ? 'Wins!' : out ? 'Out' : V.said[i] || null,
          meta: away ? 'Away' : out && !V.chips[i] ? 'No chips left' : `● ${chipsTxt(V.chips[i])}` + (i === me && V.put[i] && !r ? ` · bet ${chipsTxt(V.put[i])}` : ''),
          more: i === me ? null : [out ? null : V.folded[i] ? h('span', { class: 'minis' }) : minis(V.cards[i], info && won ? info.use : null), V.put[i] && !r ? h('span', { class: 'put', text: chipsTxt(V.put[i]) }) : null] }; },
      corner: land.corner(null, null, gameName(V.cur || V.game), null, false, V.lim ? BETS[V.lim] : null) }),
      land.corner(null, null, V.length ? `Hand ${V.round} of ${V.length}` : `Hand ${V.round}`, null, true, k && k.fam === 'stud' ? `Ante ${V.bb / 4}` : `Blinds ${V.bb / 2}/${V.bb}`),
      h('div', { class: 'ppot', style: `--y:${k && k.fam === 'board' ? 41 : 60}%` }, 'Pot', h('strong', { text: chipsTxt(pot) })),
      k && k.fam === 'board' ? h('div', { class: 'pboard' }, Array.from({ length: 5 }, (_, i) => V.board[i] ? cardEl(V.board[i], { state: use.has(V.board[i]) ? 'win' : '' }) : h('div', { class: 'slot' }))) : null],
    cards: mine.map(c => ({ c, make: () => cardEl(c), open: V.myUp.includes(c), win: winners.has(me) && r.info[me] && r.info[me].use.includes(c) })), pick: picking ? 'many' : null, max: V.step === 'toss' ? 1 : 0,
    mid: kinds ? kindButtons(null, id => act({ t: 'choose', v: id }), false).filter(Boolean) : h('p', { class: 'sub', text: V.phase === 'choose' || me < 0 ? '' : !V.dealt[me] ? 'You have no chips left. You can watch.' : V.folded[me] ? 'You folded this hand.' : '' }),
    play: ended ? () => V.phase === 'roundEnd' ? { text: 'Deal the next hand', off: off || me < 0, go: () => act({ t: 'next' }) } : role === 'host' ? { text: 'Back to the lobby', off, go: () => act({ t: 'end' }) } : null
      : picking ? l => V.step === 'toss' ? { text: 'Throw it away', name: l.length ? cardLabel(l[0]) : 'tap a card first', off: off || l.length !== 1, go: () => act({ t: 'draw', cards: l }) }
        : { text: l.length ? `Swap ${l.length} card${l.length === 1 ? '' : 's'}` : 'Keep all my cards', off, go: () => act({ t: 'draw', cards: l }) } : null,
    board: [land.points(V.chips.map((x, i) => ({ name: nameOf(i), value: chipsTxt(x), first: x === Math.max(...V.chips) }))), r ? resultPanel() : null, scorePanel()],
    info: land.about(['Game', gameName(V.cur || V.game)], ['Hand', V.length ? `${V.round} of ${V.length}` : V.round], k && k.fam === 'stud' ? ['Ante', V.bb / 4] : ['Blinds', `${V.bb / 2}/${V.bb}`]),
  });
}
// Fold, call or raise; for a raise you first choose how much.
function betArea(off) {
  const o = V.opt; if (!o) return null;
  const to = betTo = Math.min(o.max, Math.max(o.min, betTo == null ? o.min : betTo)), out = [], btn = (text, go, cls) => h('button', { type: 'button', class: cls, disabled: off, onclick: go, text });
  const label = x => x === o.all ? `All in: ${chipsTxt(x)}` : `${o.bet ? 'Raise to' : 'Bet'} ${chipsTxt(x)}`;
  const range = o.raise && o.max > o.min, go = btn(range && !sizing ? (o.bet ? 'Raise…' : 'Bet…') : label(to), () => { if (range && !sizing) { sizing = true; render(); } else act({ t: 'bet', to: betTo }); }, 'primary');
  if (range && sizing) {
    const step = 5, sl = h('input', { type: 'range', min: 0, max: Math.ceil((o.max - o.min) / step), step: 1, 'aria-label': 'How much to bet' });
    const set = x => { betTo = Math.min(o.max, Math.max(o.min, x)); sl.value = Math.ceil((betTo - o.min) / step); go.textContent = label(betTo); sl.setAttribute('aria-valuetext', label(betTo)); };
    sl.addEventListener('input', () => { betTo = Math.min(o.max, o.min + sl.value * step); go.textContent = label(betTo); sl.setAttribute('aria-valuetext', label(betTo)); });
    const full = o.bet + o.pot + o.call, half = Math.round((o.bet + (o.pot + o.call) / 2) / 5) * 5, pre = [['Least', o.min]];
    if (half > o.min && half < o.max) pre.push(['Half pot', half]);
    if (full > o.min && full < o.max) pre.push(['Pot', full]);
    pre.push([o.max === o.all ? 'All in' : 'Most', o.max]);
    out.push(h('div', { class: 'psize' }, h('div', null, pre.map(([t, x]) => btn(t, () => set(x), ''))), sl)); set(to);
  }
  out.push(h('div', { class: 'pbets' }, o.call ? btn('Fold', () => act({ t: 'fold' }), '') : null, btn(o.call ? (o.call === V.chips[V.me] ? `All in: ${chipsTxt(o.call)}` : `Call ${chipsTxt(o.call)}`) : 'Check', () => act({ t: 'call' }), o.raise ? '' : 'primary'), o.raise ? go : null));
  return out;
}
''' + s[b:]
s = swap(s, "function statusLine() {", "function status() {")
s = swap(s, "  return h('div', { class: 'msg' + (mine ? ' mine' : ''), 'aria-live': 'polite', text: txt });", "  return { mine, say: txt };")
save('poker.html', s)
