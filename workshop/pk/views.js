const word = c => ({ 11: 'Jack', 12: 'Queen', 13: 'King', 14: 'Ace' }[rankOf(c)] || rankOf(c));
const cardLabel = c => c === 'X' ? 'Hidden card' : `${word(c)} of ${SUITNAME[suitOf(c)]}`;
function cardEl(c, opts = {}) {
  const back = c === 'X', el = h(opts.onclick ? 'button' : 'div', { class: 'card' + (opts.small ? ' small' : '') + (back ? ' back' : ' sp') + (opts.state ? ' ' + opts.state : ''), type: opts.onclick ? 'button' : null, 'aria-label': cardLabel(c), title: cardLabel(c), onclick: opts.onclick, 'aria-pressed': opts.pressed == null ? null : String(opts.pressed) });
  if (!back) el.style.setProperty('--scene', sceneURL(c));
  return el;
}
// a small card: the corner of the real one, big enough to read
function miniEl(c, win) {
  const el = h('span', { class: 'mini' + (c === 'X' ? ' back' : '') + (win ? ' win' : ''), role: 'img', 'aria-label': cardLabel(c), title: cardLabel(c) });
  if (c !== 'X') el.style.backgroundImage = sceneURL(c);
  return el;
}
const minis = (cards, use) => h('span', { class: 'minis' + (cards.length > 5 ? ' many' : '') }, cards.map(c => miniEl(c, use && use.includes(c))));
const chipsTxt = n => Number(n).toLocaleString('en-US');
const gameName = id => (KINDS[id] || MIXES[id] || {}).name || '';
const gameText = id => (KINDS[id] || MIXES[id] || {}).text || '';

/* ---------- lobby settings ---------- */
function kindButtons(chosen, pick, mixes) {
  const btn = id => h('button', { type: 'button', class: chosen === id ? 'primary' : '', 'aria-pressed': String(chosen === id), onclick: () => pick(id), text: gameName(id) });
  return [...FAMILIES.map(([f, label]) => h('div', { class: 'kinds' }, h('div', { class: 'label', text: label }), h('div', { class: 'row' }, Object.keys(KINDS).filter(k => KINDS[k].fam === f).map(btn)))),
    mixes ? h('div', { class: 'kinds' }, h('div', { class: 'label', text: 'A mix' }), h('div', { class: 'row' }, Object.keys(MIXES).map(btn))) : null];
}
const lengthTxt = n => n ? `${n} hands, then the most chips win` : 'until one player has all the chips';
const betsTxt = (b, id) => b !== 'usual' ? BETS[b].toLowerCase() : id === 'dealer' ? 'the usual betting of each game' : `the usual: ${BETS[id === 'horse' ? 'fl' : KINDS[id].bets].toLowerCase()}`;
function settingsBox(isHost) {
  const box = h('div', { class: 'wrap', style: 'gap:12px' });
  const info = h('div', { class: 'kindinfo' }, h('strong', { text: gameName(V.game) }), h('p', { class: 'sub', text: gameText(V.game) }));
  if (!isHost) { box.append(h('div', { class: 'label', text: 'The game' }), info, h('p', { class: 'sub', text: `Betting: ${betsTxt(V.bets, V.game)}. Length: ${lengthTxt(V.length)}.` })); return box; }
  const opt = (now, v, label, a) => h('button', { type: 'button', class: now === v ? 'primary' : '', 'aria-pressed': String(now === v), onclick: () => act({ t: 'settings', ...a }), text: label });
  box.append(h('h2', { text: 'Which poker?' }), ...kindButtons(V.game, id => act({ t: 'settings', game: id }), true).filter(Boolean), info,
    h('div', { class: 'kinds' }, h('div', { class: 'label', text: 'Betting' }), h('div', { class: 'row' }, Object.keys(BETS).map(b => opt(V.bets, b, BETS[b], { bets: b }))),
      h('p', { class: 'sub', text: { usual: `The way this game is normally played (${betsTxt('usual', V.game).replace('the usual: ', '')}).`, nl: 'You can bet all your chips at any time.', pl: 'You can bet as much as there is in the pot.', fl: 'Every bet has the same small size. Best for beginners.' }[V.bets] })),
    h('div', { class: 'kinds' }, h('div', { class: 'label', text: 'Length' }), h('div', { class: 'row' }, [[10, '10 hands'], [20, '20 hands'], [0, 'Until one has everything']].map(([n, l]) => opt(V.length, n, l, { length: n }))),
      h('p', { class: 'sub', text: `Everyone starts with ${chipsTxt(START_CHIPS)} play chips. ` + (V.length ? 'After the last hand, the most chips win.' : `The first bets get bigger every ${LEVEL_HANDS} hands, so it doesn't last forever.`) })));
  return box;
}

/* ---------- the game ---------- */
let sel = new Set(), betTo = null, sizing = false, turnKey = '';
function freshTurn() { // forget picked cards and the bet when something new has to be decided
  const k = [V.code, V.round, V.phase, V.si, V.turn, V.opt ? V.opt.bet : ''].join(); if (k !== turnKey) { turnKey = k; sel = new Set(); betTo = null; sizing = false; }
}
function renderGame() {
  const me = V.me; freshTurn();
  const offline = V.seats.map((s, i) => s.online ? null : i).filter(x => x !== null);
  if (offline.length && !lostHost) {
    const b = h('div', { class: 'banner wrap', style: 'gap:8px' }, h('span', { text: `${offline.map(nameOf).join(', ')} disconnected. Their seat is kept: they can come back with the same link.` }));
    if (role === 'host') for (const i of offline) b.append(h('div', { class: 'row' },
      h('button', { onclick: () => act({ t: 'autoplay', i }), text: V.seats[i].autoplay ? `Stop playing for ${V.seats[i].name}` : `Let the computer play for ${V.seats[i].name}` })));
    $main.append(b);
  }
  $main.append(h('div', { class: 'gline' }, h('strong', { text: V.cur ? gameName(V.cur) : gameName(V.game) }),
    h('span', { class: 'sub', text: [V.length ? `Hand ${V.round} of ${V.length}` : `Hand ${V.round}`, V.cur && KINDS[V.cur].fam === 'stud' ? `Ante ${V.bb / 4}` : `Blinds ${V.bb / 2}/${V.bb}`].filter(Boolean).join(' · ') })));
  $main.append(tableEl());
  if (me >= 0) $main.append(handBar());
  if (V.result) $main.append(resultPanel());
  $main.append(scorePanel());
  $main.append(h('p', { class: 'sub', style: 'text-align:center', text: `Table ${V.code}` }));

  const ctl = h('div', { class: 'row' });
  if (role === 'host') {
    if (!confirmEnd) ctl.append(h('button', { onclick: () => { confirmEnd = true; render(); }, text: 'End game' }));
    else ctl.append(h('span', { class: 'sub', text: 'End this game for everyone and go back to the lobby? There you can pick another kind of poker.' }),
      h('button', { class: 'primary', onclick: () => { confirmEnd = false; act({ t: 'end' }); }, text: 'Yes, end it' }),
      h('button', { onclick: () => { confirmEnd = false; render(); }, text: 'Keep playing' }));
  } else ctl.append(h('button', { onclick: () => leaveTable(), text: 'Leave for now' }), h('span', { class: 'sub', text: 'Your seat is kept. Open the same link to come back to it.' }));
  if (role === 'host' && LOCAL) {
    const ip = hostAddress();
    const box = h('section', { class: 'panel' }, h('h2', { text: 'Invite or bring back a player' }));
    if (ip) {
      box.append(h('p', { class: 'sub', text: 'Anyone who left: connect to this phone\'s hotspot, then scan the code or open the address. You get your seat and your cards back.' }),
        h('div', { class: 'bigcode', style: 'font-size:1.2rem', text: `http://${ip}:${LOCALINFO.port || 8080}` }));
      const q = qrCode(shareLink(V.code)); if (q) box.append(q);
    } else box.append(h('p', { class: 'sub', text: 'Turn on this phone\'s hotspot to show the address and QR code here.' }));
    $main.append(box);
  }
  $main.append(ctl);
}
const winnersOf = r => new Set(r ? r.pots.flatMap(p => [...p.hi, ...(p.lo || [])]) : []);
// The others sit round the table in playing order, starting on your left; the shared cards lie in front of you.
function tableEl() {
  const n = V.seats.length, me = Math.max(0, V.me), areas = { 1: ['b'], 2: ['a', 'c'], 3: ['a', 'b', 'c'], 4: ['d', 'a', 'c', 'e'], 5: ['d', 'a', 'b', 'c', 'e'] }[n - 1];
  const t = h('section', { class: 'pk' + (n > 4 ? ' two' : ''), 'aria-label': 'The table' });
  for (let k = 1; k < n; k++) t.append(seatEl((me + k) % n, areas[k - 1]));
  const mid = h('div', { class: 'pot' }, h('span', { class: 'rt-lbl', text: 'Pot' }), h('strong', { text: chipsTxt(V.result ? V.result.pots.reduce((a, p) => a + p.amt, 0) : V.pot) }));
  t.append(mid);
  if (V.cur && KINDS[V.cur].fam === 'board') {
    const wins = V.result ? [...winnersOf(V.result)] : [], use = new Set(wins.length ? wins.flatMap(i => { const x = V.result.info[i]; return x ? [...(V.result.pots.some(p => p.hi.includes(i)) ? x.use : []), ...(x.loUse && V.result.pots.some(p => p.lo && p.lo.includes(i)) ? x.loUse : [])] : []; }) : []);
    t.append(h('div', { class: 'board' }, Array.from({ length: 5 }, (_, i) => V.board[i] ? cardEl(V.board[i], { state: use.has(V.board[i]) ? 'win' : '' }) : h('div', { class: 'slot' }))));
  }
  return t;
}
function seatEl(i, area) {
  const s = V.seats[i], turn = V.turn === i, won = V.result && winnersOf(V.result).has(i), gone = !V.dealt[i];
  const cards = V.cards[i], info = V.result && V.result.info[i];
  return h('div', { class: 'ps' + (turn ? ' turn' : '') + (won ? ' won' : '') + (V.folded[i] || gone ? ' fold' : '') + (s.online ? '' : ' offline'), style: `grid-area:${area}` },
    i === V.dealer ? h('span', { class: 'rt-dealer', title: 'Dealer', 'aria-label': 'Dealer', text: 'D' }) : null,
    h('div', { class: 'rt-name', text: s.name }),
    h('div', { class: 'stack' }, V.phase === 'choose' || V.chips[i] || !gone ? `● ${chipsTxt(V.chips[i])}` : 'No chips left', s.bot ? h('span', { class: 'cpu', text: 'CPU' }) : (s.autoplay ? h('span', { class: 'cpu', text: 'auto' }) : null)),
    h('div', { class: 'say', text: turn ? (V.phase === 'choose' ? 'Picks the game' : 'Thinking…') : gone ? 'Out' : won ? 'Wins!' : V.said[i] || '\u00a0' }),
    V.folded[i] || gone ? null : minis(cards, info && won ? info.use : null),
    V.put[i] && !V.result ? h('div', { class: 'bet', text: chipsTxt(V.put[i]) }) : null);
}
function handBar() {
  const me = V.me, my = isMyTurn(V) && !pending && !lostHost, k = V.cur ? KINDS[V.cur] : null, picking = my && (V.step === 'draw' || V.step === 'toss');
  const bar = h('section', { class: 'panel handbar' + (V.phase === 'choose' ? ' still' : '') }, statusLine());
  if (V.phase === 'choose' && isMyTurn(V)) { bar.append(...kindButtons(null, id => act({ t: 'choose', v: id }), false).filter(Boolean)); return bar; }
  if (V.myHand.length && !V.folded[me]) {
    const hand = k.fam === 'stud' ? V.myHand : sortHand(V.myHand, k), info = V.result && V.result.info[me];
    const el = h('div', { class: 'hand n' + hand.length, style: `--n:${hand.length}` });
    for (const c of hand) {
      const up = V.myUp.includes(c);
      el.append(cardEl(c, { pressed: picking ? sel.has(c) : null, state: (sel.has(c) ? 'pick' : '') + (up ? ' upc' : '') + (info && info.use.includes(c) && winnersOf(V.result).has(me) ? ' win' : ''),
        onclick: picking ? () => { if (sel.has(c)) sel.delete(c); else { if (V.step === 'toss') sel.clear(); sel.add(c); } render(); } : null }));
    }
    bar.append(el);
  }
  bar.append(h('div', { class: 'mystack' }, V.have ? h('span', { class: 'sub', text: `You have: ${V.have}` }) : null, h('span', null, '● ', h('strong', { text: chipsTxt(V.chips[me]) }), ' chips'), me === V.dealer ? h('span', { class: 'rt-dealer', title: 'Dealer', 'aria-label': 'You are the dealer', text: 'D' }) : null, V.put[me] && !V.result ? h('span', { class: 'sub', text: `Bet: ${chipsTxt(V.put[me])}` }) : null));
  const a = actionArea(my); if (a) bar.append(a);
  return bar;
}
function actionArea(my) {
  const off = pending || lostHost;
  if (V.phase === 'roundEnd') return h('div', { class: 'acts' }, h('button', { class: 'primary', disabled: off, onclick: () => act({ t: 'next' }), text: 'Deal the next hand' }));
  if (V.phase === 'over') return role === 'host' ? h('div', { class: 'acts' }, h('button', { class: 'primary', onclick: () => act({ t: 'end' }), text: 'Back to the lobby for a new game' })) : null;
  if (!my) return null;
  if (V.step === 'toss') return h('div', { class: 'acts' }, h('button', { class: 'primary', disabled: sel.size !== 1, onclick: () => act({ t: 'draw', cards: [...sel] }), text: sel.size ? 'Throw this card away' : 'Tap the card to throw away' }));
  if (V.step === 'draw') return h('div', { class: 'acts' }, h('button', { class: 'primary', onclick: () => act({ t: 'draw', cards: [...sel] }), text: sel.size ? `Swap ${sel.size} card${sel.size === 1 ? '' : 's'}` : 'Keep all my cards' }));
  const o = V.opt; if (!o) return null;
  const to = betTo = Math.min(o.max, Math.max(o.min, betTo == null ? o.min : betTo)), box = h('div', { class: 'wrap', style: 'gap:10px' });
  const label = x => x === o.all ? `All in: ${chipsTxt(x)}` : `${o.bet ? 'Raise to' : 'Bet'} ${chipsTxt(x)}`;
  const range = o.raise && o.max > o.min, go = h('button', { class: 'primary', onclick: () => { if (range && !sizing) { sizing = true; render(); } else act({ t: 'bet', to: betTo }); }, text: range && !sizing ? (o.bet ? 'Raise…' : 'Bet…') : label(to) });
  if (range && sizing) {
    const step = 5, sl = h('input', { type: 'range', min: 0, max: Math.ceil((o.max - o.min) / step), step: 1, 'aria-label': 'How much to bet' });
    const set = x => { betTo = Math.min(o.max, Math.max(o.min, x)); sl.value = Math.ceil((betTo - o.min) / step); go.textContent = label(betTo); sl.setAttribute('aria-valuetext', label(betTo)); };
    sl.addEventListener('input', () => { betTo = Math.min(o.max, o.min + sl.value * step); go.textContent = label(betTo); sl.setAttribute('aria-valuetext', label(betTo)); });
    const full = o.bet + o.pot + o.call, half = Math.round((o.bet + (o.pot + o.call) / 2) / 5) * 5, pre = [['Least', o.min]];
    if (half > o.min && half < o.max) pre.push(['Half pot', half]);
    if (full > o.min && full < o.max) pre.push(['Pot', full]);
    pre.push([o.max === o.all ? 'All in' : 'Most', o.max]);
    box.append(h('div', { class: 'sizes' }, sl, h('div', { class: 'row' }, pre.map(([t, x]) => h('button', { type: 'button', class: 'sndbtn', onclick: () => set(x), text: t })))));
    set(to);
  }
  box.append(h('div', { class: 'acts' }, o.call ? h('button', { onclick: () => act({ t: 'fold' }), text: 'Fold' }) : null,
    h('button', { class: o.raise ? '' : 'primary', onclick: () => act({ t: 'call' }), text: o.call ? (o.call === V.chips[V.me] ? `All in: ${chipsTxt(o.call)}` : `Call ${chipsTxt(o.call)}`) : 'Check' }), o.raise ? go : null));
  return box;
}
const verb = (i, a, b) => i === V.me ? a : b;
const listAnd = a => a.length < 2 ? a[0] : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
function statusLine() {
  let txt = '', mine = isMyTurn(V); const t = V.turn, last = V.last && V.last.p !== V.me ? `${nameOf(V.last.p)}: ${V.last.say}. ` : '';
  if (V.phase === 'choose') txt = mine ? 'You deal. Which poker for this hand?' : `${nameOf(t)} picks the game for this hand.`;
  else if (V.phase === 'play') {
    if (V.run) txt = 'All the bets are in. The rest of the cards come now.';
    else if (!mine) txt = V.folded[V.me] ? `You folded. ${last}` : !V.dealt[V.me] ? `You have no chips left. ${last}` : `${last}Waiting for ${nameOf(t)}.`;
    else if (V.step === 'draw') txt = V.swapsLeft > 1 ? `Tap the cards you want to swap (${V.swapsLeft} swaps left).` : 'Tap the cards you want to swap.';
    else if (V.step === 'toss') txt = 'Throw one of your three cards away.';
    else txt = (V.last && /^(Bet|Raise|All)/.test(V.last.say) ? last : '') + (V.opt && V.opt.call ? `Your turn: ${chipsTxt(V.opt.call)} to stay in.` : 'Your turn: no bet yet.');
  } else if (V.phase === 'over') {
    const w = V.seats.map((_, i) => i).filter(i => V.places[i] === 1); mine = w.includes(V.me);
    txt = w.length > 1 ? `A tie: ${listAnd(w.map(nameOf))} have the most chips!` : `${nameOf(w[0])} ${verb(w[0], 'win', 'wins')} the game with ${chipsTxt(V.chips[w[0]])} chips!`;
  } else { const w = [...winnersOf(V.result)]; mine = w.includes(V.me); txt = V.result.fold ? `${nameOf(w[0])} ${verb(w[0], 'win', 'wins')} the pot. Everyone else folded.` : w.length > 1 ? `${listAnd(w.map(nameOf))} share the chips.` : `${nameOf(w[0])} ${verb(w[0], 'win', 'wins')} with ${V.result.info[w[0]].hi}.`; }
  return h('div', { class: 'msg' + (mine ? ' mine' : ''), 'aria-live': 'polite', text: txt });
}
function resultPanel() {
  const r = V.result, d = V.history[V.history.length - 1].d, sec = h('section', { class: 'panel' }, h('h2', { text: `Hand ${V.round}` }));
  r.pots.forEach((p, i) => {
    const name = r.pots.length === 1 ? 'The pot' : i ? `Side pot ${r.pots.length > 2 ? i : ''}`.trim() : 'Main pot', who = l => listAnd(l.map(nameOf));
    sec.append(h('p', { class: 'sub', text: `${name}, ${chipsTxt(p.amt)}: ` + (p.lo ? `high hand ${who(p.hi)}, low hand ${who(p.lo)}.` : `${who(p.hi)}.` + (KINDS[V.cur].lo && !r.fold ? ' Nobody had a low hand.' : '')) }));
  });
  const ul = h('ul', { class: 'shown' });
  for (const i of V.seats.map((_, x) => x).filter(x => V.dealt[x]).sort((a, b) => d[b] - d[a])) {
    const x = r.info[i];
    ul.append(h('li', null, h('div', { class: 'who' }, h('strong', { text: nameOf(i) }), h('span', { class: d[i] > 0 ? 'pos' : d[i] < 0 ? 'neg' : '', text: (d[i] > 0 ? '+' : '') + chipsTxt(d[i]) })),
      x ? h('div', null, minis(x.use, winnersOf(r).has(i) ? x.use : null), h('span', { class: 'sub', text: x.hi + (KINDS[V.cur].lo ? ` · ${x.lo || 'no low hand'}` : '') })) : h('span', { class: 'sub', text: V.folded[i] ? 'Folded' : 'Didn\'t have to show' })));
  }
  sec.append(ul); return sec;
}
function scorePanel() {
  const sec = h('section', { class: 'panel' }, h('div', { class: 'row', style: 'justify-content:space-between' }, h('h2', { text: 'Chips' }), h('span', { class: 'sub', text: lengthTxt(V.length) })));
  const t = h('table', { class: 'sheet' }, h('thead', null, h('tr', null, h('th', { text: 'Hand' }), V.seats.map((_, i) => h('th', { text: nameOf(i) })))));
  const b = h('tbody'), mixed = V.game in MIXES;
  for (const r of V.history) b.append(h('tr', null, h('td', { class: 'rn', text: r.round + (mixed ? ` · ${gameName(r.cur)}` : '') }), r.d.map(x => h('td', null, h('span', { class: x > 0 ? 'pos' : x < 0 ? 'neg' : '', text: x > 0 ? '+' + chipsTxt(x) : x ? chipsTxt(x) : '·' })))));
  b.append(h('tr', { class: 'total' }, h('td', { text: 'Now' }), V.chips.map(x => h('td', { text: chipsTxt(x) }))));
  t.append(b); sec.append(h('div', { class: 'scroll' }, t));
  return sec;
}
const RANKING = [['Straight flush', 'five in a row, one suit', 'S10 S11 S12 S13 S14'], ['Four of a kind', '', 'H9 S9 C9 D9 H13'], ['Full house', 'three and two', 'S12 H12 D12 C4 H4'], ['Flush', 'five of one suit', 'D2 D6 D9 D11 D14'], ['Straight', 'five in a row', 'C5 H6 S7 D8 C9'], ['Three of a kind', '', 'H8 S8 C8 D3 S13'], ['Two pair', '', 'H14 C14 S6 D6 H10'], ['Pair', '', 'S11 H11 C3 D7 S9'], ['High card', 'nothing of the above', 'H14 C10 S8 D5 C2']];
let rulesOpen = false;
function rulesPanel() {
  const id = V && (V.cur || V.game), det = h('details', { class: 'panel rules', open: rulesOpen }, h('summary', { text: 'How to play' }));
  det.addEventListener('toggle', () => { if (det.isConnected) rulesOpen = det.open; });
  if (id) det.append(h('p', null, h('strong', { text: gameName(id) + '. ' }), gameText(id)));
  if (V && V.lim) det.append(h('p', { text: { nl: 'No limit: you can bet all your chips at any time.', pl: 'Pot limit: you can bet as much as there is in the pot.', fl: `Fixed limit: bets and raises are ${V.bb}, later ${V.bb * 2}, with at most three raises in a round.` }[V.lim] }));
  if (V && V.cur && KINDS[V.cur].fam === 'stud') det.append(h('p', { text: 'Your raised cards are the open ones: everyone sees them.' }));
  det.append(h('p', { text: 'You play for play chips. There is no real money in this game. Whoever has the most chips at the end wins.' }),
    h('p', { text: 'In every betting round you can check (do nothing, if nobody has bet), bet, call (pay the same as the others), raise (pay more) or fold (give up the hand). If everyone else folds, you win the pot without showing your cards. That is why bluffing works.' }),
    h('p', { text: 'With no chips left you are all in: you stay in the hand, but you can only win as much from each player as you put in yourself. The rest goes into a side pot.' }),
    h('p', { text: 'Blinds are small bets that two players must make before the cards come. The deal moves on after every hand, so everybody pays them. In the stud games everyone pays a little (the ante) and the lowest open card has to start.' }),
    h('h2', { text: 'The hands, best first' }),
    h('ul', { class: 'ranking' }, RANKING.map(([n, t, c]) => h('li', null, minis(c.split(' ')), h('span', null, h('strong', { text: n }), t ? ` (${t})` : '')))),
    h('h2', { text: 'All the kinds of poker' }), ...[...Object.keys(KINDS), ...Object.keys(MIXES)].filter(x => x !== id).map(x => h('p', null, h('strong', { text: gameName(x) + '. ' }), gameText(x))));
  return det;
}
