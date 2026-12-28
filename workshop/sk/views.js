const sideName = nameOf;
const GAMENAME = { ruf: 'Call an ace', wenz: 'Wenz', geier: 'Geier', solo: 'Solo', ramsch: 'Ramsch' };
const gameName = c => c.type === 'ruf' ? `Game with the ${SUITNAME[c.suit]} ace` : c.type === 'solo' ? `${SUITNAME[c.suit]} Solo` : GAMENAME[c.type];
const pipEl = s => { const e = h('span', { class: 'pip', 'aria-hidden': 'true' }); e.innerHTML = `<svg viewBox="-11 -11 22 22">${PIPS[s]}</svg>`; return e; };
const signed = x => x > 0 ? '+' + x : x < 0 ? '−' + -x : '0';
let pick = null, pickKey = ''; // the game you are about to announce
function renderGame() {
  const me = V.me;
  const offline = V.seats.map((s, i) => s.online ? null : i).filter(x => x !== null);
  if (offline.length && !lostHost) {
    const b = h('div', { class: 'banner wrap', style: 'gap:8px' }, h('span', { text: `${offline.map(nameOf).join(', ')} disconnected. Their seat is kept: they can come back with the same link.` }));
    if (role === 'host') for (const i of offline) b.append(h('div', { class: 'row' },
      h('button', { onclick: () => act({ t: 'autoplay', i }), text: V.seats[i].autoplay ? `Stop playing for ${V.seats[i].name}` : `Let the computer play for ${V.seats[i].name}` })));
    $main.append(b);
  }
  const c = V.ctr || V.high;
  $main.append(h('section', { class: 'panel info-compact' }, h('div', { class: 'info' },
    item('Game', `${V.round} of ${V.target}`),
    item(V.ctr ? 'Playing' : 'Announced', c ? h('span', { class: 'gm' }, c.suit ? pipEl(c.suit) : null, gameName(c)) : 'Nothing yet'),
    c && c.by >= 0 ? item('By', nameOf(c.by)) : null)));
  $main.append(roundTable());
  if (me >= 0) $main.append(handBar());
  else { const mid = h('section', { class: 'panel tablemid' }); mid.append(statusLine()); $main.append(mid); }
  if (V.phase === 'roundEnd' || V.phase === 'over') $main.append(resultPanel());
  const lm = lastMoveEl();
  if (lm) $main.append(h('section', { class: 'panel tablemid' }, lm));
  $main.append(scorePanel());
  $main.append(h('p', { class: 'sub', style: 'text-align:center', text: `Table ${V.code}` }));

  const ctl = h('div', { class: 'row' });
  if (role === 'host') {
    if (!confirmEnd) ctl.append(h('button', { onclick: () => { confirmEnd = true; render(); }, text: 'End game' }));
    else ctl.append(h('span', { class: 'sub', text: 'End this game for everyone and go back to the lobby?' }),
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
function item(label, val) { return h('div', { class: 'item' }, h('span', { class: 'label', text: label }), val instanceof Node ? h('span', { class: 'val' }, val) : h('span', { class: 'val', text: val })); }

function whyNot(c) { // why a card can't be played now
  const o = orderOf(V.ctr), ace = V.ctr.suit + 14, hand = V.myHand;
  if (!V.trick.length) return `You hold the called ace: lead ${SUITNAME[V.ctr.suit]} with the ace itself, or play something else.`;
  const lead = o.cls[V.trick[0].c];
  if (hand.some(x => o.cls[x] === lead)) return lead === V.ctr.suit && hand.includes(ace) && V.ctr.type === 'ruf' && !V.searched ? 'The called ace must be played now.' : `You must follow: play ${lead === 'T' ? 'a trump' : SUITNAME[lead]}.`;
  return 'The called ace must stay in your hand until its suit is led.';
}
function playCard(c) {
  if (V.phase === 'bid') return;
  if (!isMyTurn(V) || pending || lostHost) return;
  if (!legal(V.myHand, V.trick, V.ctr, V.searched).includes(c)) { toast(whyNot(c)); return; }
  act({ t: 'play', c });
}
const shownGame = () => V.ctr || pick || V.high;
function handBar() {
  const me = V.me, myTurn = isMyTurn(V) && !pending && !lostHost, k = V.code + ':' + V.round + ':' + V.bids.join();
  if (pickKey !== k) { pickKey = k; pick = null; }
  const hand = orderedHand(), handEl = h('div', { class: 'hand fan', style: `--k:${Math.max(1, hand.length - 1)}` });
  const ok = V.phase === 'play' && isMyTurn(V) ? legal(V.myHand, V.trick, V.ctr, V.searched) : null, o = orderOf(shownGame());
  for (const c of hand) {
    const el = cardEl(c, { onclick: () => { if (Date.now() - suppressClick < 400) return; playCard(c); }, state: !ok || pending || lostHost ? '' : ok.includes(c) ? 'ok' : 'no' });
    if (o.cls[c] === 'T') { el.append(h('span', { class: 'tchip', text: 'T' })); el.setAttribute('aria-label', el.getAttribute('aria-label') + ', trump'); }
    el.dataset.card = c;
    if (!ok || !ok.includes(c)) el.setAttribute('aria-disabled', 'true');
    handEl.append(el);
  }
  if (hand.length > 1) enableHandDrag(handEl);
  const bar = h('section', { class: 'panel handbar' }, statusLine());
  if (V.phase === 'roundEnd' || V.phase === 'over') { const a = actionArea(); if (a) bar.append(h('div', { class: 'row', style: 'justify-content:center' }, a)); }
  if (hand.length) bar.append(handEl);
  if (V.phase === 'bid' && isMyTurn(V)) bar.append(bidArea(myTurn));
  else if (hand.length) bar.append(h('div', { class: 'row', style: 'justify-content:space-between' },
    h('span', { class: 'sub', text: V.phase === 'bid' ? 'T marks the trumps in the usual game.' : roleText() }),
    hand.length > 1 ? h('button', { class: 'sndbtn', onclick: () => { handOrder = sortHand(V.myHand, shownGame()); render(); }, text: 'Sort' }) : null));
  return bar;
}
function roleText() {
  const c = V.ctr, me = V.me;
  if (c.type === 'ramsch') return 'Everyone for themselves: take as few points as you can.';
  if (c.by === me) return c.type === 'ruf' ? (V.partner !== null ? `You play with ${nameOf(V.partner)}.` : `You play. Your partner has the ${SUITNAME[c.suit]} ace.`) : 'You play alone against three.';
  if (c.type !== 'ruf') return `You play with the others against ${nameOf(c.by)}.`;
  const mine = V.partner === me || (V.myHand.includes(c.suit + 14));
  return mine ? `You have the called ace: you play with ${nameOf(c.by)}.` : `You play against ${nameOf(c.by)}${V.partner !== null ? ' and ' + nameOf(V.partner) : ''}.`;
}
function bidArea(on) {
  const g = { hands: { [V.me]: V.myHand }, high: V.high, geier: V.geier }, can = b => bidOk(g, V.me, b);
  const btn = (b, kids, label) => { const sel = pick && pick.type === b.type && pick.suit === b.suit; return h('button', { class: 'bidbtn' + (sel ? ' primary' : ''), 'aria-pressed': String(!!sel), 'aria-label': label, title: label, disabled: !on || !can(b), onclick: () => { pick = sel ? null : b; handOrder = sortHand(V.myHand, pick || V.high); render(); } }, kids); };
  const box = h('div', { class: 'bidarea' });
  if (!V.high) box.append(h('div', { class: 'bidrow' }, h('span', { class: 'label', text: 'Call an ace' }), ['E', 'G', 'S'].map(s => btn({ type: 'ruf', suit: s }, [pipEl(s)], `Play with the ${SUITNAME[s]} ace`))));
  if (can({ type: 'solo', suit: 'E' })) box.append(h('div', { class: 'bidrow' }, h('span', { class: 'label', text: 'Solo' }), SUITS.map(s => btn({ type: 'solo', suit: s }, [pipEl(s)], `${SUITNAME[s]} Solo`))));
  const wg = ['wenz', 'geier'].filter(t => t === 'wenz' || V.geier).filter(t => can({ type: t, suit: null }));
  const last = h('div', { class: 'bidrow' }, wg.map(t => btn({ type: t, suit: null }, [GAMENAME[t]], GAMENAME[t])));
  last.append(pick ? h('button', { class: 'primary go', disabled: !on, onclick: () => { const b = pick; pick = null; act({ t: 'bid', type: b.type, suit: b.suit }); }, text: pick.type === 'ruf' ? 'Play this' : 'Play ' + gameName(pick) })
    : h('button', { class: 'go', disabled: !on, onclick: () => act({ t: 'pass' }), text: 'Pass' }));
  box.append(last);
  return box;
}
// Four places around the table, you at the bottom; play goes clockwise.
function roundTable() {
  const me = V.me, n = 4, PLACE = [[[50, 95], [50, 73]], [[14, 30], [31, 52]], [[50, 10], [50, 40]], [[86, 30], [69, 52]]];
  const at = (i, what) => { const [x, y] = PLACE[me >= 0 ? (i - me + n) % n : i][what]; return `left:${x}%;top:${y}%`; };
  const t = h('section', { class: 'rt sep', 'aria-label': 'The table' }, h('div', { class: 'rt-felt' }));
  const old = !V.trick.length && V.lastTrick && (Date.now() < holdUntil || V.phase === 'roundEnd' || V.phase === 'over'); // the finished trick stays a moment
  const trick = V.trick.length ? V.trick : old ? V.lastTrick.cards : [], wi = trick.length ? winIndex(trick, V.ctr) : -1;
  trick.forEach((x, k) => t.append(h('div', { class: 'stk', style: at(x.p, 1) }, cardEl(x.c, { state: k === wi ? 'win' : '' }))));
  if (!trick.length && V.phase === 'play') t.append(h('div', { class: 'rt-center' }, h('span', { text: V.turn === me ? 'You lead' : `${nameOf(V.turn)} leads` })));
  if (V.phase === 'bid') t.append(h('div', { class: 'rt-center' }, V.redealt ? h('span', { text: 'Everyone passed: new cards' }) : null, h('span', { text: 'Who plays?' })));
  const live = V.phase === 'play' || V.phase === 'bid', BID = { pass: 'Pass', ruf: 'I play!', wenz: 'Wenz!', geier: 'Geier!', solo: 'Solo!' };
  for (let i = 0; i < n; i++) {
    const s = V.seats[i], turn = live && V.turn === i, c = V.ctr;
    if (i === me) { if (V.phase === 'bid' && V.bids[i]) t.append(h('div', { class: 'stk bidsay', style: at(i, 1), text: BID[V.bids[i]] })); continue; } // your place is the panel with your cards, right below
    if (V.phase === 'bid' && V.bids[i]) t.append(h('div', { class: 'stk bidsay' + (V.bids[i] === 'pass' ? '' : ' yes'), style: at(i, 1), text: BID[V.bids[i]] }));
    const badge = c && c.by === i ? 'Player' : c && c.type === 'ruf' && V.partner === i ? 'Partner' : null;
    t.append(h('div', { class: 'rt-seat' + (turn ? ' turn' : '') + (s.online ? '' : ' offline'), style: at(i, 0) },
      turn ? h('span', { class: 'rt-tag', text: V.phase === 'bid' ? 'Thinking' : 'Playing' }) : null,
      i === V.dealer ? h('span', { class: 'rt-dealer', title: 'Dealer', 'aria-label': 'Dealer', text: 'D' }) : null,
      h('div', { class: 'rt-name', text: nameOf(i) }),
      h('div', { class: 'rt-meta' }, s.online || s.autoplay ? `${V.tricks[i]} trick${V.tricks[i] === 1 ? '' : 's'}` : 'Disconnected',
        s.bot ? h('span', { class: 'cpu', text: 'CPU' }) : (s.autoplay ? h('span', { class: 'cpu', text: 'auto' }) : null)),
      badge ? h('div', { class: 'rt-meta' }, h('span', { class: 'team', text: badge })) : null));
  }
  return t;
}
function lastMoveEl() {
  const m = V.lastTrick;
  if (!m || Date.now() < holdUntil) return null;
  const row = h('div', { class: 'lastmove' }, m.cards.map((x, i) => cardEl(x.c, { small: true, state: i === m.win ? 'win' : '' })));
  return h('div', { class: 'wrap', style: 'gap:6px;align-items:center' }, h('span', { class: 'label', text: 'Last trick' }), row,
    h('p', { class: 'sub', text: `${nameOf(m.by)} took it: ${m.pts} points.` }));
}
const has = i => i === V.me ? 'have' : 'has', wins = i => i === V.me ? 'win' : 'wins';
function headline(r) {
  if (r.type === 'ramsch') return r.march ? `${nameOf(r.by)} took every trick and ${wins(r.by)} the Ramsch!` : `Ramsch: ${nameOf(r.by)} ${has(r.by)} the most points and ${r.by === V.me ? 'lose' : 'loses'}.`;
  const who = r.type === 'ruf' ? `${nameOf(r.by)} and ${r.partner === V.me ? 'you' : nameOf(r.partner)}` : nameOf(r.by), many = r.type === 'ruf' || r.by === V.me;
  return `${who} ${r.win ? (many ? 'win' : 'wins') : (many ? 'lose' : 'loses')} with ${r.pts} points.`;
}
function statusLine() {
  let txt = '', mine = false;
  if (V.phase === 'bid') {
    mine = V.turn === V.me;
    const hi = V.high ? `${nameOf(V.high.by)} ${V.high.by === V.me ? 'announce' : 'announces'}: ${gameName(V.high)}. ` : '';
    txt = mine ? hi + (V.high ? 'Something higher?' : 'Do you want to play?') : `${hi}Waiting for ${nameOf(V.turn)}.`;
  } else if (V.phase === 'play') {
    mine = V.turn === V.me;
    const o = orderOf(V.ctr), pts = pointsIn(V.trick.map(x => x.c)), pile = V.trick.length ? ` ${pts} points in the trick.` : '';
    if (!mine) txt = `Waiting for ${nameOf(V.turn)} to play.${pile}`;
    else if (!V.trick.length) txt = 'Your turn: you lead.';
    else { const l = o.cls[V.trick[0].c]; txt = `Your turn. ${l === 'T' ? 'Trump' : SUITNAME[l]} was led.${pile}`; }
  } else if (V.phase === 'roundEnd') txt = headline(V.history[V.history.length - 1]);
  else if (V.phase === 'over') {
    const top = Math.max(...V.scores), w = V.scores.map((x, i) => x === top ? i : -1).filter(i => i >= 0);
    txt = `${w.map(nameOf).join(' and ')} ${w.length > 1 || w[0] === V.me ? 'win' : 'wins'} the match with ${signed(top)}!`; mine = true;
  }
  return h('div', { class: 'msg' + (mine ? ' mine' : ''), text: txt });
}
function resultPanel() {
  const r = V.history[V.history.length - 1], sec = h('section', { class: 'panel' }, h('h2', { text: r.type === 'ramsch' ? 'Ramsch' : gameName(r) }));
  if (V.phase === 'over') sec.append(h('p', { text: headline(r) }));
  const parts = [];
  if (r.type === 'ramsch') sec.append(h('p', { class: 'sub', text: `Points: ${r.all.map((x, i) => `${nameOf(i)} ${x}`).join(', ')}.${r.virgins ? ` ${r.virgins} without a trick: the price doubles${r.virgins > 1 ? ' each time' : ''}.` : ''}` }));
  else {
    parts.push(r.type === 'ruf' ? 'Game 20' : `${GAMENAME[r.type]} 50`);
    if (r.schneider) parts.push('Schneider 10'); if (r.schwarz) parts.push('Schwarz 10'); if (r.run) parts.push(`${r.run} runners ${r.run * 10}`);
    sec.append(h('p', { class: 'sub', text: `${r.pts} points against ${120 - r.pts}. ${parts.join(' + ')}${parts.length > 1 ? ' = ' + r.value : ''}.${r.type === 'ruf' ? '' : ' The player settles with each of the three.'}` }));
  }
  sec.append(h('div', { class: 'info' }, r.delta.map((d, i) => item(nameOf(i), h('span', { class: d > 0 ? 'pos' : d < 0 ? 'neg' : '', text: signed(d) })))));
  return sec;
}
function actionArea() {
  const off = pending || lostHost;
  if (V.me < 0) return null;
  if (V.phase === 'roundEnd') return h('button', { class: 'primary', disabled: off, onclick: () => act({ t: 'next' }), text: `Deal game ${V.round + 1}` });
  if (V.phase === 'over' && role === 'host') return h('button', { class: 'primary', onclick: () => act({ t: 'end' }), text: 'Back to the lobby for a new match' });
  return null;
}
function scorePanel() {
  const sec = h('section', { class: 'panel' }, h('div', { class: 'row', style: 'justify-content:space-between' }, h('h2', { text: 'Score sheet' }), h('span', { class: 'sub', text: `${V.target} games` })));
  const t = h('table', { class: 'sheet' }, h('thead', null, h('tr', null, h('th', { text: '' }), V.seats.map((_, s) => h('th', { text: nameOf(s) })))));
  const b = h('tbody');
  for (const r of V.history) b.append(h('tr', null, h('td', { class: 'rn', title: gameName(r) }, h('span', { class: 'gm' }, `${r.round} `, r.suit ? pipEl(r.suit) : null, r.type === 'ruf' ? '' : GAMENAME[r.type])), r.delta.map((d, i) => h('td', null, h('span', { class: d > 0 ? 'pos' : 'neg', text: signed(d) }), r.by === i ? h('span', { class: 'sub', title: 'played this game', text: ' •' }) : null))));
  b.append(h('tr', { class: 'total' }, h('td', { text: 'Total' }), V.scores.map(x => h('td', { text: signed(x) }))));
  t.append(b);
  sec.append(h('div', { class: 'scroll' }, t), h('p', { class: 'sub', text: '• played the game' }));
  return sec;
}
function rulesPanel() {
  return h('details', { class: 'panel rules' }, h('summary', { text: 'How to play' }),
    h('p', { text: 'Schafkopf is the Bavarian card game for four players. There are 32 cards in four suits: Eichel (acorns), Gras (leaves), Herz (hearts) and Schellen (bells). Everyone gets 8 cards.' }),
    h('p', { text: 'Trumps, from the top: the four Ober (O), the four Unter (U), each in the order Eichel, Gras, Herz, Schellen, and then the other Herz cards: ace, 10, king, 9, 8, 7. In the other suits the order is ace, 10, king, 9, 8, 7.' }),
    h('p', { text: 'Points: ace 11, 10 is 10, king 4, Ober 3, Unter 2, the rest nothing. That makes 120. The player and their partner need 61 to win; the others need 60.' }),
    h('p', { text: 'Who plays? Starting left of the dealer, everyone passes or announces a game. The highest game wins: Solo beats Wenz, Wenz beats calling an ace. If everyone passes, new cards are dealt (or you play a Ramsch, if you chose that).' }),
    h('p', { text: 'Calling an ace: you call the Eichel, Gras or Schellen ace. Whoever holds it is your secret partner. You must have a card of that suit yourself, not counting Ober and Unter, and not the ace.' }),
    h('p', { text: 'Wenz: you play alone and only the four Unter are trumps. Ober go between king and 9. Solo: you play alone and choose the trump suit; Ober and Unter stay the highest trumps. Geier (if switched on): like a Wenz, but with the Ober as trumps.' }),
    h('p', { text: 'You must follow: trump when trump was led, or the suit that was led. If you can\'t, play any card. The highest trump takes the trick, or else the highest card of the suit led.' }),
    h('p', { text: 'The called ace must be played when its suit is led, and can\'t be thrown away before that. Its holder may lead that suit with a lower card only when holding at least four cards of it.' }),
    h('p', { text: 'Scores: an ace game counts 20, a Wenz, Geier or Solo 50. Schneider (the losers stay low: players with 30 or less, the others with 29 or less) adds 10, Schwarz (no trick at all) another 10. Runners add 10 each: the highest trumps without a gap in one side\'s hands, from 3 on (in a Wenz or Geier from 2 on). Alone against three, you win or pay that three times.' }),
    h('p', { text: 'Ramsch (if switched on): everyone plays alone with the usual trumps. The one with the most points pays 20 to each of the others, doubled for every player without a trick. Taking all the tricks wins instead.' }));
}

