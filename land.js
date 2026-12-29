// The card table for a phone, on its side or upright. All six games of Vampire Cards use it.
//  One half:    the table, with the trump in the bottom right corner. On the left, or on top when the phone is held upright.
//  Other half:  on top the bid, in the middle your cards as a fan, at the bottom the line of the chat (chat.js).
//  Next screen: swipe left for the score board, with the buttons for sound, light or dark, on its side, and the Menu on top.
// A tapped card pops up, and only the Play button plays it. Hold a card and drag it to move it in your hand.
// The game calls show({...}) whenever something has changed, and hide() for its start page and lobby. Nothing runs in between.
window.VGLand = T => { // T: h(), chat, V, role, lost, act(), leave(), redraw(), rules(), title, invite()
const h = T.h, $ = id => document.getElementById(id), app = window.VGApp;
$('toast').insertAdjacentHTML('beforebegin', `<div id="land" hidden>
<section class="lp" id="lTable" aria-label="The table">
  <div id="lLeft"></div>
  <div id="lRight">
    <div id="lTop"><div id="lHead"><div id="lSay" role="status"></div><div id="lSub"></div><div id="lLast"></div></div><div id="lSide"></div></div>
    <div id="lBid"></div>
    <div id="lFan"><div id="lMid"></div><div id="lCards"></div><div id="lAct"></div></div>
    <div id="lLine"><button id="lFull" type="button" aria-label="Full screen" title="Full screen" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button><button id="lScores" type="button">Scores<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>
  </div>
</section>
<section class="lp" id="lBoard" aria-label="Score board">
  <div id="lBar"><button id="lBack" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>Table</button><button id="lYour" type="button" class="primary" hidden>It's your turn</button><h2><span>Score board</span></h2><div id="lSet"></div><button id="lMenu" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 11.5 12 4.5l8.5 7M6 10v9.5h12V10"/></svg>Menu</button></div>
  <div id="lAsk" class="banner" role="alert" hidden></div>
  <div id="lBody"><div id="lA"></div><div id="lB"><div id="lInfo"></div><p id="lConn" class="sub"></p></div></div>
</section></div>`);
const box = $('land'), left = $('lLeft'), right = $('lRight'), say = $('lSay'), side = $('lSide'), bid = $('lBid'), fan = $('lFan'), cards = $('lCards'), acts = $('lAct');
const calm = matchMedia('(prefers-reduced-motion:reduce)'), clamp = (x, a, b) => Math.min(b, Math.max(a, x));
let now = null, late = false, W = 0, H = 0, up = false, page = 0;

/* ---------- entering and leaving ---------- */
const phone = () => matchMedia('(pointer:coarse)').matches && Math.min(screen.width, screen.height) < 600;
const canFull = () => !app && phone() && !document.fullscreenElement && !!document.documentElement.requestFullscreen && !matchMedia('(display-mode:fullscreen)').matches;
/* The table turns with the phone, like every other page. A button on the second screen lays it on its side for good, also when the phone's own rotation is off. */
const canTurn = () => app ? !!app.turn : phone() && !!document.documentElement.requestFullscreen && !!screen.orientation?.lock;
let flat = false, turned = false; try { flat = localStorage.getItem('vg-flat') === '1'; } catch {}
async function turn() { // the app turns the phone's screen itself. A browser goes to full screen first, so that the whole phone is the table
  if (app) { try { app.turn(flat); } catch {} return true; }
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
const way = h('button', { id: 'lWay', type: 'button', class: 'sndbtn', title: 'Keep the table on its side', 'aria-label': 'Keep the table on its side', 'aria-pressed': String(flat), onclick: async () => {
  flat = !flat; const done = await turn(); if (!done) flat = false;
  try { if (flat) localStorage.setItem('vg-flat', '1'); else localStorage.removeItem('vg-flat'); } catch {}
  way.setAttribute('aria-pressed', String(flat)); T.toast(!done ? 'This browser can\'t turn the table. Turn your phone.' : flat ? 'The table stays on its side.' : 'The table turns with your phone.');
} });
way.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="10.5" width="19" height="10.5" rx="2.4"/><path d="M5.5 14v3.5M5 6.5a9.5 9.5 0 0 1 12.5-.8M18 2.4l-.3 3.5-3.5.1"/></svg>';
const home = [...document.querySelectorAll('header.top>.row>*')], row = document.querySelector('header.top>.row'); // sound, light or dark, the state of the connection
function enter() {
  document.body.classList.add('atland'); box.hidden = false; page = 0; swipe = null; box.scrollLeft = 0; $('lAsk').hidden = true;
  for (const el of home) (el.id === 'conn' ? $('lConn') : $('lSet')).append(el);
  if (canTurn()) $('lSet').append(way);
  if (!$('lB').children[2]) $('lB').append(rules(), h('p', { class: 'sub', text: T.title }));
  T.chat.table($('lLine'), right); $('lTable').inert = false; $('lBoard').inert = true;
  if (app ? flat : navigator.userActivation?.isActive) turn(); // in a browser the table opens right after a tap (Start game, Join)
  guard(); size();
}
function rules() {
  const d = T.rules(); d.querySelector('summary').after(h('p', { text: 'The table: ' + (T.how || 'the players and the cards on the table are on top, your own cards below them. Tap a card and it pops up, then tap the button under it. Hold a card and drag it to move it in your hand.') + ' On a computer, or when the phone lies on its side, the two halves stand next to each other. Swipe left for the score board and the Menu, swipe right to come back.' + (canTurn() ? ' The table turns with your phone. The button with the phone and the arrow on top of the score board keeps it on its side.' : '') }));
  return d;
}
function hide() {
  if (box.hidden || leaving) return;
  if (drag) { clearTimeout(drag.timer); drag = null; } now = null; late = false; ending = false; sel.clear(); selKey = null; for (const f of all.values()) f.remove(); all.clear(); order = [];
  for (const el of home) row.append(el); way.remove();
  T.chat.table(null); document.body.classList.remove('atland'); box.hidden = true; left.replaceChildren(); $('lA').replaceChildren(); $('lInfo').replaceChildren();
  try { app?.turn?.(false); } catch {} turnBack(); scrollTo(0, 0);
  if (guarded) { guarded = false; history.back(); }
}

/* ---------- the Menu: the page with all the other games ----------
   The table is saved and your seat is kept, and the menu has a button that leads back to it. */
let leaving = false;
function menu() {
  const V = T.V, over = V.phase === 'over', friends = T.role === 'host' && V.seats.some((s, i) => i !== V.me && s.online && !s.bot);
  const why = over ? '' : friends ? 'You keep this table open. The others have to wait until you come back.' : T.role !== 'host' && !T.lost && V.me >= 0 && V.clock ? 'Your clock keeps running while you are away.' : '';
  if (!why) return toMenu(); // nobody has to wait, or they can play on without you
  $('lAsk').replaceChildren(h('span', { text: why }), h('button', { type: 'button', class: 'primary', onclick: toMenu, text: 'Go to the menu' }), h('button', { type: 'button', onclick: stay, text: 'Stay here' }));
  $('lAsk').hidden = false;
}
const stay = () => { $('lAsk').hidden = true; };
function toMenu() {
  leaving = true; box.inert = true; $('lAsk').replaceChildren(h('span', { text: 'Opening the menu…' })); $('lAsk').hidden = false; // the table stays in view until the menu is there
  T.leave(); let went = false; const off = () => { if (!went) { went = true; location.href = 'cards.html'; } };
  if (!guarded) return off(); guarded = false; addEventListener('popstate', off, { once: true }); setTimeout(off, 400); history.back(); // our own step in the history goes first
}
addEventListener('pageshow', e => { if (e.persisted && leaving) location.reload(); }); // the browser has kept the page that was left
$('lMenu').onclick = menu;

/* ---------- the phone's Back, also as a swipe from the edge of the screen ----------
   It never leaves a running table by mistake: it closes the chat, or it goes to the other screen. */
let guarded = false; // our own step in the browser's history lies on top
function back() { if (box.hidden) return false; if (!$('chat').hidden) T.chat.close(); else if (!$('lAsk').hidden) stay(); else go(page ? 0 : 1); return true; }
function guard() { if (!app && !guarded) { guarded = true; history.pushState({ land: 1 }, ''); } }
addEventListener('popstate', () => {
  if (guarded) { guarded = false; if (back()) guard(); }
  else if (box.hidden && !T.role && new URLSearchParams(location.search).has('table')) history.replaceState(null, '', location.pathname); // the link of a table that you have left
});
window.VGBack = back; // the Android app asks here first

/* ---------- the two screens ----------
   The screen follows your finger, and a short swipe is enough, also a slow one
   (the browser's own paging wants half of the way or a quick flick). */
let slide = 0, settle = 0, swipe = null;
function go(p, now) {
  if (p !== page) {
    const had = box.contains(document.activeElement); page = p; if (p) T.chat.close(); else stay();
    $('lTable').inert = p === 1; $('lBoard').inert = p === 0; your(); if (had) $(p ? 'lBack' : 'lScores').focus({ preventScroll: true }); // the other screen can't be reached with the keyboard
  }
  cancelAnimationFrame(slide); const from = box.scrollLeft, way = p * box.clientWidth - from, t0 = performance.now(), ms = now || calm.matches ? 0 : 110 + 170 * Math.min(1, Math.abs(way) / box.clientWidth);
  const step = t => { const k = ms ? clamp((t - t0) / ms, 0, 1) : 1; slide = k < 1 ? requestAnimationFrame(step) : 0; box.scrollLeft = from + way * (1 - (1 - k) ** 3); };
  step(t0);
}
box.addEventListener('scroll', () => { // moved by the browser itself, for example to show what it has found
  if (slide || (swipe && swipe.on) || Math.abs(box.scrollLeft / (box.clientWidth || 1) - page) < .02) return;
  clearTimeout(settle); settle = setTimeout(() => { if (!slide && !swipe) go(Math.round(box.scrollLeft / (box.clientWidth || 1))); }, 150);
}, { passive: true });
// A table that is wider than its place moves first, as far as it can.
const inner = (e, way) => { const t = e.target.closest('.scroll'); return t && (way < 0 ? t.scrollLeft > 0 : t.scrollLeft < t.scrollWidth - t.clientWidth - 1) ? t : null; };
box.addEventListener('pointerdown', e => { // e.grab: a chess piece that you can drag
  if (e.pointerType !== 'mouse' && e.isPrimary && !e.grab && !e.target.closest('input')) swipe = { id: e.pointerId, x0: e.clientX, y0: e.clientY, x: e.clientX, t: e.timeStamp, v: 0, on: false };
});
box.addEventListener('pointermove', e => {
  const s = swipe; if (!s || e.pointerId !== s.id) return; if (drag && drag.on) { swipe = null; return; }
  if (!s.on) {
    const dx = Math.abs(e.clientX - s.x0), dy = Math.abs(e.clientY - s.y0); if (Math.hypot(dx, dy) < 10) return; if (dx < dy * 1.2) { swipe = null; return; }
    s.on = true; s.el = inner(e, s.x0 - e.clientX) || box; if (s.el === box) { cancelAnimationFrame(slide); slide = 0; } s.from = s.el.scrollLeft; s.x0 = s.x = e.clientX; try { box.setPointerCapture(s.id); } catch {}
  }
  const dt = e.timeStamp - s.t; if (dt > 0) s.v = .5 * s.v + .5 * (e.clientX - s.x) / dt; s.x = e.clientX; s.t = e.timeStamp;
  s.el.scrollLeft = s.from - (s.x - s.x0);
});
for (const n of ['pointerup', 'pointercancel']) box.addEventListener(n, e => {
  const s = swipe; if (!s || e.pointerId !== s.id) return; swipe = null; if (!s.on) return;
  quiet = Date.now(); if (s.el !== box) return; const way = s.x - s.x0; go(way < -25 && s.v < .2 ? 1 : way > 25 && s.v > -.2 ? 0 : page); // moved back again at the end: it stays
});
let wheeled = 0;
box.addEventListener('wheel', e => { // two fingers on a touchpad
  if (Math.abs(e.deltaX) < 12 || Math.abs(e.deltaX) < Math.abs(e.deltaY) * 1.5 || inner(e, e.deltaX)) return;
  const quick = e.timeStamp - wheeled < 250; wheeled = e.timeStamp; if (!quick) go(e.deltaX > 0 ? 1 : 0);
}, { passive: true });
const your = () => { $('lYour').hidden = !(now && now.mine && now.turn === T.V.me); };
$('lScores').onclick = () => go(1); $('lBack').onclick = $('lYour').onclick = () => go(0);
$('lFull').onclick = turn;

/* ---------- sizes ----------
   --u is 1 for a table of 350 x 326 points, about the size on a small phone. Everything follows it, and both ways of holding the phone give the same (land.css). */
function size() {
  if (box.hidden || leaving) return;
  if (document.activeElement?.id === 'chatText' && innerWidth === W && innerHeight < H) return; // the keyboard is open: the table keeps its size
  W = innerWidth; H = innerHeight; up = H > W * 1.05; box.style.height = H + 'px'; box.classList.toggle('up', up);
  $('lFull').hidden = !canFull();
  for (let i = 0; i < 2; i++) box.style.setProperty('--u', clamp(Math.min(left.clientWidth / 350, left.clientHeight / 326), .55, 2.1).toFixed(3)); // twice: the edge of the table follows it too
  document.body.style.setProperty('--mid', up ? right.offsetTop + 'px' : '');
  if (Math.abs(box.scrollLeft - page * box.clientWidth) > 1) go(page, true);
  long(); now?.sized?.(); place();
}
addEventListener('resize', size);

/* ---------- the left half: seats round the table, you at the bottom, play goes clockwise ----------
   For every number of players: where the seat is and where its (first) card lies, in percent, going round from you.
   At the sides several cards of one player lie next to each other towards the middle: -1 from the left, 1 from the right. */
const PLACE = {
  2: [[50, 92.5, 50, 67], [50, 8, 50, 33]],
  3: [[50, 92.5, 50, 69], [16.5, 27, 39, 45, -1], [83.5, 27, 61, 45, 1]],
  4: [[50, 92.5, 50, 72.5], [16.5, 47, 39, 52, -1], [50, 8, 50, 31.5], [83.5, 44, 61, 52, 1]],
  5: [[50, 92.5, 50, 73.5], [16.5, 55, 39, 54, -1], [28, 8, 38, 31.5], [72, 8, 62, 31.5], [83.5, 48, 61, 54, 1]],
  6: [[50, 92.5, 50, 73.5], [16.5, 60, 39, 61, -1], [16.5, 26, 39, 39.5, -1], [50, 8, 50, 28], [83.5, 22.5, 61, 39.5, 1], [83.5, 52.5, 61, 61, 1]],
};
function robot() { // a computer player
  const e = h('span', { class: 'lcpu', title: 'Computer', 'aria-label': 'Computer' });
  e.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M11 1h2v3h4a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3h4zM1 9h2v5H1zm20 0h2v5h-2zM8.5 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm7 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM8 14v2h8v-2zm0 7h8v2H8z"/></svg>'; return e;
}
const ROW = { 2: [50], 3: [27, 73], 4: [17, 50, 83] }; // the others in a row on top, when the cards lie in the middle
function seats(t) { // t: n, me, seat(i), cards(i), mid, corner, and row or place for other places
  const at = (x, y) => `left:${x}%;top:${y}%`, out = [];
  if (t.mid) out.push(h('div', { class: 'lmid' + (t.row ? ' row' : '') }, t.mid));
  for (let i = 0; i < t.n; i++) {
    const k = t.me >= 0 ? (i - t.me + t.n) % t.n : i, [sx, sy, cx, cy, from] = t.place ? t.place[k] : t.row && k ? [ROW[t.n][k - 1], 8] : PLACE[t.n][k], cs = t.cards ? t.cards(i) : null, s = t.seat(i);
    if (cs && cs.length) out.push(h('div', { class: 'lc' + (cy > 66 ? ' low' : '') + (cs.length > 2 ? ' many' : '') + (from < 0 ? ' west' : from ? ' east' : ''), style: from > 0 ? `right:${100 - cx}%;top:${cy}%` : at(cx, cy) }, cs));
    out.push(h('div', { class: 'ls' + (s.turn ? ' turn' : '') + (s.off ? ' off' : '') + (i === t.me ? ' me' : ''), style: at(sx, sy) },
      s.tag ? h('span', { class: 'ltag' + (s.turn ? '' : ' next'), text: s.tag }) : null, s.dealer ? h('span', { class: 'ldeal', title: 'Dealer', 'aria-label': 'Dealer', text: 'D' }) : null,
      h('div', { class: 'lname' }, h('span', { text: s.name }), s.badge ? h('span', { class: 'lbadge', text: s.badge }) : null, s.cpu === 'CPU' ? robot() : s.cpu ? h('span', { class: 'lcpu', text: s.cpu }) : null),
      h('div', { class: 'lmeta' }, s.meta), s.more));
  }
  if (t.corner) out.push(t.corner);
  return out;
}
// The bottom right corner of the table (or the left one): a word on top, a card, and the colour in words. No card: only its outline with a text inside.
const corner = (label, card, word, none, other, more) => h('div', { class: 'lcorner' + (other ? ' other' : '') }, label ? h('span', { class: 'llabel', text: label }) : null, card || (none ? h('div', { class: 'lnone', text: none }) : null), word ? h('span', { class: 'lword' }, word) : null, more ? h('span', { class: 'llabel', text: more }) : null);
// Big numbers side by side: [{ name, value, sub, first }]
const points = list => h('div', { class: 'lpts' }, list.map(p => h('div', { class: p.first ? 'first' : '' }, h('span', { text: p.name }), h('b', { text: p.value }), p.sub ? h('span', { text: p.sub }) : null)));
// Cards in rows in the middle of the table, as big as they fit: els in a field of w x hh (in --u), not wider than most.
function pile(els, w = 336, hh = 194, most = 72) {
  let c = 0, cols = 1; for (let k = 1; k <= els.length; k++) { const r = Math.ceil(els.length / k), x = Math.min(most, (w - 9 * (k - 1)) / k, (hh - 9 * (r - 1)) / r / 1.45); if (x > c + .5) { c = x; cols = k; } }
  return h('div', { class: 'lpile', style: `--n:${cols};--c:${c.toFixed(1)}` }, els);
}
// The last move in one line: who, what, and the cards as small tiles with number and suit, like the corner of a card. Many tiles lie closer together.
const tile = (rank, svg, color, label, win) => { const e = h('span', { class: 'ltile' + (win ? ' win' : ''), role: 'img', 'aria-label': label, title: label, style: `color:${color}` }, h('b', { text: rank })); e.insertAdjacentHTML('beforeend', svg); return e; };
const move = (...kids) => h('div', { class: 'lmove' }, ...kids.map(k => Array.isArray(k) ? h('span', { class: 'lcards' + (k.length > 5 ? ' tight' : ''), style: `--step:${Math.min(21.5, 66 / Math.max(1, k.length - 1)).toFixed(1)}` }, k) : k));
const chip = (label, value) => h('div', { class: 'lchip' }, h('span', { text: label }), h('b', { text: value }));

/* ---------- your cards: a folding fan ---------- */
let order = [], drag = null, quiet = 0, selKey = null; const all = new Map(), sel = new Set(); // card -> its button; the cards that have popped up
// How far does the fan open, and how big can the cards be? n cards in a box of w x hh; low: room for the button under the middle cards.
// T.index: the part of a card's width that has to stay visible, so that you can read the number in its corner.
function solve(n, w, hh, low, most) {
  let best = null; const need = T.index || .26;
  for (const rows of n > 9 ? [1, 2] : [1]) {
    const m = Math.ceil(n / rows), A = m < 2 ? 0 : Math.min(64, 6 + 5.6 * (m - 1)) * Math.PI / 180, sin = Math.sin(A / 2), cos = Math.cos(A / 2);
    for (let c = most; c >= 30; c -= 2) { // c: width of a card
      const t = 1.45 * c, lift = .2 * t, step = rows > 1 ? .36 * t : 0; // lift: how far a card pops up; step: how far the back row stands out
      const R = m < 2 ? 3 * t : Math.min(.64 * c * (m - 1) / A, (w / 2 - 3 - .6 * lift * sin - c / 2 * cos) / sin); if (R < 1.1 * t) continue; // radius of the upper edge
      const strip = m < 2 ? c : R * A / (m - 1), sag = R - (R - t) * cos + c / 2 * sin; // what you see of a card, and how deep the outer cards hang
      if (lift + step + t + low > hh || lift + step + sag > hh + .16 * t) continue;
      const good = Math.min(strip / need, c) * (rows > 1 ? 1 : 1.1) + .05 * c;
      if (!best || good > best.good) best = { good, c, t, lift, step, R, A, m, rows, sag };
    }
  }
  return best || { c: 30, t: 43.5, lift: 6, step: 0, R: 150, A: .6, m: n, rows: 1, sag: 50 };
}
function place() { // puts every card where it belongs in the fan
  const n = order.length; if (!now) return; if (!n) { acts.style.removeProperty('--at'); return; }
  const w = cards.clientWidth, hh = cards.clientHeight; if (!w || !hh) return;
  const go = acts.querySelector('.lgo'), low = now.play ? Math.max(clamp(parseFloat(box.style.getPropertyValue('--u')), .55, 2.1) * 43, go ? go.offsetHeight : 0) + 5 : 4;
  const g = solve(n, w, hh, low, Math.round(clamp(.36 * w, 60, 190) / 2) * 2), full = Math.max(g.lift + g.step + g.t + low, g.lift + g.step + Math.min(g.sag, g.t * 1.2)), top = Math.max(0, (hh - full) * .55), back = g.rows > 1 ? Math.ceil(n / 2) : 0;
  fan.style.setProperty('--w', g.c + 'px'); acts.style.setProperty('--at', Math.min(hh - low + 3, top + g.lift + g.step + g.t + 5) + 'px');
  slots = order.map((c, i) => {
    const row = i < back ? 1 : 0, k = row ? i : i - back, m = row ? back : n - back, a = m < 2 ? 0 : (k / (m - 1) - .5) * g.A * Math.min(1, (m - 1) / Math.max(1, g.m - 1)), r = g.R - g.t / 2;
    return { x: w / 2 + r * Math.sin(a), y: top + g.lift + (row ? 0 : g.step) + g.R - r * Math.cos(a), a };
  });
  order.forEach((c, i) => {
    const f = all.get(c), s = slots[i]; if (!f || (drag && drag.on && drag.c === c)) return;
    const lift = sel.has(c) ? g.lift : f.classList.contains('open') ? g.lift * .4 : 0;
    f.style.zIndex = i + 1; f.style.transform = `translate(${(s.x - g.c / 2).toFixed(1)}px,${(s.y - g.t / 2).toFixed(1)}px) rotate(${s.a.toFixed(4)}rad) translateY(${-lift.toFixed(1)}px)`;
  });
}
let slots = [];
function hand(list) {
  const old = new Set(all.keys()), fresh = [];
  order = list.map(o => o.c);
  for (const o of list) {
    old.delete(o.c); let f = all.get(o.c);
    if (!f) { f = h('button', { type: 'button', class: 'fc', onclick: () => tap(o.c) }); f.dataset.c = o.c; all.set(o.c, f); cards.append(f); fresh.push(f); }
    if (f._sig !== String(o.sig || '')) { f._sig = String(o.sig || ''); const el = o.make(); f.replaceChildren(el); f.setAttribute('aria-label', el.getAttribute('aria-label') + (o.note || '')); f.title = el.title; el.removeAttribute('title'); el.setAttribute('aria-hidden', 'true'); }
    f.classList.toggle('no', !!o.no); f.classList.toggle('open', !!o.open); f.classList.toggle('win', !!o.win); f.classList.toggle('sel', sel.has(o.c));
    if (now.pick) f.setAttribute('aria-pressed', String(sel.has(o.c))); else f.removeAttribute('aria-pressed');
    f.classList.toggle('still', !now.pick);
  }
  for (const c of old) { const f = all.get(c); all.delete(c); sel.delete(c); leave(f); }
  if (fresh.length && !calm.matches) { // new cards come from below, and the fan opens
    const w = cards.clientWidth, hh = cards.clientHeight; for (const f of fresh) { f.style.transition = 'none'; f.style.transform = `translate(${w / 2 - 40}px,${hh}px)`; } void cards.offsetWidth; for (const f of fresh) f.style.transition = '';
  }
}
function leave(f) { // a played card goes to the table
  if (calm.matches || !now) { f.remove(); return; }
  f.classList.add('gone'); f.inert = true; f.style.transform += up ? ' translateY(-90px) scale(.6)' : ' translate(-110px,-50px) scale(.6)'; setTimeout(() => f.remove(), 240);
}
function tap(c) {
  if (!now || !now.pick || Date.now() - quiet < 400) return; // the end of a drag is not a tap
  if (now.pick === 'many') { if (!sel.delete(c)) { if (now.max === 1) sel.clear(); if (!now.max || sel.size < now.max) sel.add(c); } }
  else { const on = sel.has(c); sel.clear(); if (!on) sel.add(c); }
  for (const [k, f] of all) { f.classList.toggle('sel', sel.has(k)); f.setAttribute('aria-pressed', String(sel.has(k))); }
  if (now.picked) now.picked(picked()); else { buttons(); place(); }
}
const picked = () => now && now.pick === 'many' ? [...sel] : [...sel][0] ?? null;
// The button under the cards. now.play(selection) says what it does: { text, name, off, go }, or { note } why it can't be done.
function buttons() {
  const p = now.play ? now.play(picked()) : null, list = (Array.isArray(p) ? p : [p]).filter(Boolean);
  acts.replaceChildren(...[
    now.sort && order.length > 2 && list.length < 2 ? h('button', { type: 'button', class: 'lsort', onclick: now.sort, text: 'Sort' }) : null, // small: [left, right], two more small buttons in the corners
    ...(now.small || []).map((b, i) => h('button', { type: 'button', class: 'lsort' + (i ? ' right' : ''), title: b.title, disabled: b.off, onclick: b.go, text: b.text })),
    list.length ? h('div', { class: 'lgo' }, list.map(b => b.note ? h('span', { class: 'lnote', text: b.note }) : h('button', { type: 'button', class: b.second ? 'lsecond' : 'primary', disabled: b.off, onclick: b.go }, b.text, b.name ? h('span', { class: 'lwhat', text: b.name }) : null))) : null,
  ].filter(Boolean));
}

/* hold and drag: a card takes another place in your hand */
cards.addEventListener('contextmenu', e => e.preventDefault());
cards.addEventListener('pointerdown', e => {
  const f = e.target.closest('.fc'); if (!f || !now || !now.moved || order.length < 2 || drag || (e.pointerType === 'mouse' && e.button !== 0)) return;
  const d = drag = { c: f.dataset.c, f, id: e.pointerId, x0: e.clientX, y0: e.clientY, x: e.clientX, y: e.clientY, on: false, touch: e.pointerType !== 'mouse' };
  if (d.touch) d.timer = setTimeout(() => { if (drag === d) lift(); }, 250); // a short hold, so that a quick swipe still goes to the score board
});
cards.addEventListener('pointermove', e => {
  const d = drag; if (!d || e.pointerId !== d.id) return; d.x = e.clientX; d.y = e.clientY;
  if (!d.on) { const far = Math.hypot(d.x - d.x0, d.y - d.y0); if (d.touch) { if (far > 10) stopDrag(); return; } if (far < 6) return; lift(); }
  follow();
});
function lift() {
  const d = drag; d.on = true; d.f.classList.add('drag'); d.f.style.zIndex = 99;
  try { cards.setPointerCapture(d.id); } catch {} try { navigator.vibrate?.(15); } catch {}
  follow();
}
function follow() {
  const d = drag, b = cards.getBoundingClientRect(), x = d.x - b.left, y = d.y - b.top, w = d.f.offsetWidth, t = d.f.offsetHeight;
  d.f.style.transform = `translate(${(x - w / 2).toFixed(1)}px,${(y - t * .62).toFixed(1)}px) rotate(-.05rad) scale(1.05)`;
  let to = 0, near = Infinity; slots.forEach((s, i) => { const far = Math.hypot(s.x - x, (s.y - t * .2 - y) * .8); if (far < near) { near = far; to = i; } });
  const from = order.indexOf(d.c); if (to !== from) { order.splice(from, 1); order.splice(to, 0, d.c); d.moved = true; place(); }
}
function stopDrag() {
  const d = drag; if (!d) return; drag = null; clearTimeout(d.timer); if (!d.on) return;
  d.f.classList.remove('drag'); quiet = Date.now(); place(); if (d.moved && now?.moved) now.moved(order.slice());
  if (late) { late = null; T.redraw(); } // something has happened on the table meanwhile
}
for (const n of ['pointerup', 'pointercancel']) cards.addEventListener(n, e => { if (drag && e.pointerId === drag.id) stopDrag(); });
cards.addEventListener('keydown', e => { // the arrow keys go from card to card
  const k = { ArrowLeft: -1, ArrowRight: 1 }[e.key], i = order.indexOf(e.target.dataset?.c); if (!k || i < 0) return;
  e.preventDefault(); all.get(order[(i + k + order.length) % order.length])?.focus({ preventScroll: true });
});

/* ---------- on the second screen of every game: who is away, what table this is, the way out ---------- */
let ending = false, book = '';
function about(...facts) {
  const V = T.V, host = T.role === 'host', away = V.seats.map((s, i) => s.online ? -1 : i).filter(i => i >= 0), out = [];
  if (T.lost) out.push(h('div', { class: 'banner', text: 'Lost connection to the host. Trying to reconnect… If the host closed the page, the game is paused until they reopen it.' }));
  else if (away.length) out.push(h('div', { class: 'banner wrap', style: 'gap:8px' }, h('span', { text: `${away.map(i => V.seats[i].name).join(', ')} disconnected. Their seat is kept: they can come back with the same link.` }), host ? away.map(standIn) : null));
  out.push(h('section', { class: 'panel' }, h('div', { class: 'info' }, [['Table', V.code], ...facts].map(([k, v]) => h('div', { class: 'item' }, h('span', { class: 'label', text: k }), h('span', { class: 'val' }, v)))),
    host && ending ? h('p', { class: 'sub', text: 'End this game for everyone and go back to the lobby?' }) : null,
    h('div', { class: 'row' }, !host ? h('button', { type: 'button', onclick: () => T.leave(), text: 'Leave for now' }) : ending
      ? [h('button', { type: 'button', class: 'primary', onclick: () => { ending = false; T.act({ t: 'end' }); }, text: 'Yes, end it' }), h('button', { type: 'button', onclick: () => { ending = false; T.redraw(); }, text: 'Keep playing' })]
      : h('button', { type: 'button', onclick: () => { ending = true; T.redraw(); }, text: 'End game' })),
    host ? null : h('p', { class: 'sub', text: 'Your seat is kept. Open the same link to come back to it.' })));
  const q = host && T.invite();
  if (q) out.push(h('section', { class: 'panel' }, h('h2', { text: 'Invite or bring back a player' }), ...(q.address ? [h('p', { class: 'sub', text: 'Anyone who left: connect to this phone\'s hotspot, then scan the code or open the address. You get your seat and your cards back.' }),
    h('div', { class: 'bigcode', style: 'font-size:1.2rem', text: q.address }), q.qr] : [h('p', { class: 'sub', text: 'Turn on this phone\'s hotspot to show the address and QR code here.' })])));
  return out;
}
const standIn = i => { const s = T.V.seats[i]; return h('button', { type: 'button', onclick: () => T.act({ t: 'autoplay', i }), text: s.autoplay ? `Stop playing for ${s.name}` : `Let the computer play for ${s.name}` }); };

/* ---------- everything together ----------
   say: what is happening, sub: a small line below it, mine: it's up to you, turn: whose turn it is. side: small boxes next to it. bid: what stands below.
   left: what lies on the table. cards: [{ c, make(), sig, no, open, win }], mid: what stands there when you have none.
   pick: 'one', 'many' or nothing, key: a new key forgets what was picked, only: your last card pops up by itself.
   play(selection): the button. sort(), moved(order): arranging the hand. board, info: the two columns of the score board. */
function show(o) {
  if (leaving) return; if (drag && drag.on) { late = true; return; } // not while a card is in the air
  now = o; left.className = o.look || ''; if (box.hidden) enter();
  if (selKey !== o.key || !o.pick) { selKey = o.key; sel.clear(); }
  const wait = !T.lost && !o.mine && T.V.seats[o.turn], gone = wait && !wait.online && !wait.autoplay && !wait.bot; // the game waits for somebody who is not there
  const text = T.lost ? 'Lost the connection to the host. Trying again…' : gone ? `${wait.name} is away. The game waits.` : o.say || '';
  if (say.textContent !== text) say.textContent = text; say.className = T.lost || gone ? 'bad' : o.mine ? 'mine' : ''; $('lSub').textContent = o.sub || '';
  const head = $('lHead'); head.className = o.last === undefined ? '' : 'last' + (o.sub ? ' more' : ''); $('lLast').replaceChildren(...[o.last].flat().filter(Boolean)); // its place is always kept, so that your cards never change their size in the middle of a hand
  side.replaceChildren(...(gone && T.role === 'host' ? [h('button', { type: 'button', class: 'primary', onclick: () => T.act({ t: 'autoplay', i: o.turn }), text: 'Computer plays' })] : [o.side].flat().filter(Boolean))); bid.replaceChildren(...[o.bid].flat().filter(Boolean)); bid.hidden = !bid.firstChild;
  long();
  left.replaceChildren(...[o.left].flat().filter(Boolean));
  const list = o.cards || []; if (o.only && list.length === 1) sel.add(list[0].c); // your last card: nothing to choose
  fan.classList.toggle('free', !o.play); $('lMid').replaceChildren(...(list.length ? [] : [o.mid].flat().filter(Boolean))); hand(list); buttons(); size0();
  const k = T.book?.() || ''; if (k !== book) { book = k; const d = $('lB').querySelector('details'), n = rules(); n.open = d.open; d.replaceWith(n); } // the rules of the kind of poker that is being played
  $('lA').replaceChildren(...[o.board].flat().filter(Boolean)); $('lInfo').replaceChildren(...[o.info].flat().filter(Boolean)); your();
}
const long = () => $('lHead').classList.toggle('two', say.offsetHeight > parseFloat(getComputedStyle(say).lineHeight) * 1.5); // a text in two lines needs the place of the last move
const size0 = () => { if (innerWidth !== W || innerHeight !== H) size(); now.sized?.(); place(); };
return { show, hide, seats, robot, corner, pile, tile, move, chip, points, about, picked, get on() { return !box.hidden; }, unpick() { sel.clear(); if (now) { for (const f of all.values()) f.classList.remove('sel'); } } };
};
