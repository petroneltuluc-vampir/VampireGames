// The chat and the light/dark button of the card games.
// Everyone sends to the host, who keeps the last messages with the table and passes them on.
// It lives outside the main area, so a redraw of the table never disturbs what you are typing.
// The game passes in T: role, V, G, conns, token, connected, save(), send(msg), myTurn(V), sound(), toast(text), h().
window.VGChat = T => {
const h = T.h;
document.getElementById('snd').insertAdjacentHTML('afterend', `<button id="mode" class="sndbtn" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="moon" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/><g class="sun"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></g></svg></button>`);
document.getElementById('toast').insertAdjacentHTML('beforebegin', `<button id="chatBtn" type="button" hidden aria-label="Open the chat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-8l-5 4v-4H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/></svg><b id="chatNew" hidden></b></button>
<button id="chatPeek" type="button" hidden></button>
<section id="chat" hidden aria-label="Chat">
  <div class="chathead"><h2>Chat</h2><span id="chatTurn" hidden>It's your turn</span><button id="chatClose" class="sndbtn" type="button">Close</button></div>
  <div id="chatList" role="log" aria-live="polite"></div>
  <div id="chatQuick" role="group" aria-label="Send an emoji"></div>
  <form id="chatForm"><input type="text" id="chatText" maxlength="200" placeholder="Write a message" autocomplete="off" enterkeyhint="send" aria-label="Your message"><button class="primary" type="submit">Send</button></form>
</section>`);
const CHAT_KEEP = 60, CHAT_LEN = 200;
const chatUI = Object.fromEntries(['chat', 'chatBtn', 'chatNew', 'chatPeek', 'chatTurn', 'chatList', 'chatForm', 'chatText', 'chatClose'].map(id => [id, document.getElementById(id)]));
let chatMsgs = [], chatUnread = 0, chatReady = false, peekTimer = null, line = null; // line: the last message, below your cards (land.js)
const chatClean = x => String(x || '').replace(/\s+/g, ' ').trim().slice(0, CHAT_LEN);
const myTableName = () => { const V = T.V; return V && V.me >= 0 ? V.seats[V.me].name : null; };
function chatHost(token, text) { // host only: check it, keep it, pass it on
  const G = T.G, s = G && G.seats.find(x => x.token === token), x = chatClean(text);
  if (!s || s.bot || !x) return;
  const old = G.chat || (G.chat = []), now = Date.now();
  if (old.filter(m => m.n === s.name && now - m.at < 10000).length >= 8) return; // no flooding
  const m = { id: Math.random().toString(36).slice(2, 12), n: s.name, x, at: now };
  old.push(m); if (old.length > CHAT_KEEP) old.splice(0, old.length - CHAT_KEEP);
  for (const [, c] of T.conns) { try { if (c.open) c.send({ t: 'chat', m: [m] }); } catch {} }
  T.save(); chatGot([m], false);
}
function chatGot(list, all) { // all: the messages from before you arrived
  chatReady = true;
  if (!Array.isArray(list)) return;
  const have = new Set(chatMsgs.map(m => m.id));
  const add = list.filter(m => m && typeof m.x === 'string' && !have.has(m.id)).map(m => ({ id: String(m.id), n: chatClean(m.n).slice(0, 24), x: chatClean(m.x), at: Number(m.at) || Date.now() }));
  if (add.length) {
    chatMsgs = chatMsgs.concat(add).sort((a, b) => a.at - b.at).slice(-CHAT_KEEP);
    const others = add.filter(m => m.n !== myTableName());
    if (others.length && !all) {
      T.sound();
      if (chatUI.chat.hidden) {
        chatUnread += others.length; const m = others[others.length - 1]; chatUI.chatPeek.replaceChildren(h('b', { text: m.n + ': ' }), m.x); chatUI.chatPeek.hidden = !!line; line?.classList.add('new');
        clearTimeout(peekTimer); peekTimer = setTimeout(() => { chatUI.chatPeek.hidden = true; line?.classList.remove('new'); }, 4500);
      }
    }
    chatDraw();
  }
  chatShow();
}
function chatDraw() {
  const L = chatUI.chatList, me = myTableName();
  L.replaceChildren(...(chatMsgs.length ? chatMsgs.map((m, i) => h('div', { class: 'cm' + (m.n === me ? ' me' : '') },
    m.n !== me && (!i || chatMsgs[i - 1].n !== m.n) ? h('div', { class: 'cn', text: m.n }) : null, h('div', { class: 'cx', text: m.x }),
    h('div', { class: 'ct', text: new Date(m.at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) })))
    : [h('p', { class: 'sub', text: 'No messages yet. Everyone at the table can read what you write here.' })]));
  L.scrollTop = L.scrollHeight;
}
function chatShow() { // which parts are visible right now
  const V = T.V, at = !!(T.role && V && V.me >= 0 && (line || chatMsgs.length || V.seats.some((s, i) => i !== V.me && !s.bot))), open = !chatUI.chat.hidden;
  if (!at && open) chatUI.chat.hidden = true;
  if (!at || line) chatUI.chatPeek.hidden = true;
  chatUI.chatBtn.hidden = !at || !!line || !chatUI.chat.hidden;
  chatUI.chatNew.hidden = !chatUnread; chatUI.chatNew.textContent = chatUnread > 9 ? '9+' : chatUnread;
  chatUI.chatBtn.setAttribute('aria-label', chatUnread ? `Open the chat, ${chatUnread} new` : 'Open the chat');
  chatUI.chatTurn.hidden = !T.myTurn(V);
  document.body.classList.toggle('haschat', at && !line);
  document.body.classList.toggle('chatopen', !chatUI.chat.hidden && !line);
  if (line) {
    const m = chatMsgs[chatMsgs.length - 1]; line.querySelector('span').replaceChildren(...(m ? [h('b', { text: (m.n === myTableName() ? 'You' : m.n) + ': ' }), m.x] : ['No messages yet']));
    line.classList.toggle('none', !m); line.querySelector('i').hidden = !chatUnread; line.querySelector('i').textContent = chatUnread > 9 ? '9+' : chatUnread; line.hidden = !at;
  }
}
// At the card table the last message stands in a line below your cards, and the open chat covers the cards.
// under: where the line goes; over: what the chat covers. Nothing: back to the round button.
function chatTable(under, over) {
  if (under && !line) {
    line = h('button', { id: 'chatLine', type: 'button', title: 'Open the chat', onclick: () => chatOpen(true) }, h('span'), h('i', { hidden: true }));
    line.prepend(chatUI.chatBtn.querySelector('svg').cloneNode(true)); under.prepend(line); over.append(chatUI.chat);
  } else if (!under && line) { line.remove(); line = null; document.getElementById('toast').before(chatUI.chat); }
  chatUI.chat.hidden = true; chatUI.chat.className = ''; chatUI.chat.style.cssText = ''; chatShow();
}
function chatOpen(on) {
  chatUI.chat.hidden = !on; chatUI.chatPeek.hidden = true; if (on) { chatUnread = 0; line?.classList.remove('new'); }
  chatShow(); if (on) { chatDraw(); chatPlace(); if (!line || !matchMedia('(pointer:coarse)').matches) chatUI.chatText.focus(); } else { chatUI.chatText.blur(); chatPlace(); }
}
function chatReset() { chatMsgs = []; chatUnread = 0; chatReady = false; chatUI.chat.hidden = true; chatUI.chatText.value = ''; }
// keep the chat above the phone's keyboard
let told = false; // does this browser tell how much room the keyboard leaves?
function chatPlace(guess) {
  const v = window.visualViewport, c = chatUI.chat; if (!v || (c.hidden && !line)) return;
  if (line) { // at the card table, while you type. Phone held upright: it keeps its size and stands on the keyboard. On its side: it fills what the keyboard leaves free (guess: no word about it, so the top of the screen)
    const r = c.parentElement.getBoundingClientRect(), all = r.top + r.height, less = v.height < all - 60, on = !c.hidden && document.activeElement === chatUI.chatText, up = on && less && v.height > 280, low = on && !up && (less || (guess === true && !told)); if (on && less) told = true;
    const e = up ? 4 : 0, high = up ? Math.min(r.height, v.height) - 8 : less ? v.height - 6 : Math.max(112, all * .36);
    c.classList.toggle('low', low); c.classList.toggle('up', up); c.style.cssText = up || low ? `position:fixed;left:${r.left + e}px;width:${r.width - 2 * e}px;top:${v.offsetTop + (up ? v.height - high - 4 : 3)}px;height:${high}px` : '';
    if (up || low) chatUI.chatList.scrollTop = chatUI.chatList.scrollHeight; return;
  }
  const gap = Math.max(0, innerHeight - v.height - v.offsetTop); c.style.bottom = gap > 40 ? gap + 'px' : ''; c.style.maxHeight = gap > 40 ? v.height - 12 + 'px' : '';
}
if (window.visualViewport) for (const e of ['resize', 'scroll']) visualViewport.addEventListener(e, () => chatPlace());
chatUI.chatBtn.onclick = chatUI.chatPeek.onclick = () => chatOpen(true);
chatUI.chatClose.onclick = () => chatOpen(false);
chatUI.chat.addEventListener('keydown', e => { if (e.key === 'Escape') { chatOpen(false); (line || chatUI.chatBtn).focus(); } });
chatUI.chatText.addEventListener('focus', () => { setTimeout(chatPlace, 300); setTimeout(() => chatPlace(matchMedia('(pointer:coarse)').matches), 900); }); chatUI.chatText.addEventListener('blur', () => setTimeout(chatPlace, 50));
function chatSend(x) { // true when it is on its way
  if (T.role === 'host') chatHost(T.token, x);
  else if (!T.connected) { T.toast('Not connected to the host right now.'); return false; }
  else if (!chatReady) { T.toast('The host needs the newest version of the game to chat.'); return false; }
  else T.send({ t: 'chat', x });
  return true;
}
chatUI.chatForm.addEventListener('submit', e => {
  e.preventDefault(); const x = chatClean(chatUI.chatText.value);
  if (x && chatSend(x)) { chatUI.chatText.value = ''; chatUI.chatText.focus(); }
});
// One tap sends the emoji. What you are typing stays, and the phone's keyboard stays as it is.
for (const [x, name] of [['👍', 'Thumbs up'], ['😂', 'Laughing'], ['😮', 'Surprised'], ['😢', 'Sad'], ['😡', 'Angry'], ['😈', 'Laughing devil'], ['🎉', 'Party'], ['❤️', 'Heart']])
  document.getElementById('chatQuick').append(h('button', { type: 'button', 'aria-label': name, title: name, onpointerdown: e => e.preventDefault(), onmousedown: e => e.preventDefault(), onclick: () => chatSend(x), text: x }));
{ // light / dark button
  const b = document.getElementById('mode'), label = () => { const t = VGTheme.dark() ? 'Switch to light mode' : 'Switch to dark mode'; b.setAttribute('aria-label', t); b.title = t; };
  b.addEventListener('click', () => VGTheme.toggle()); window.addEventListener('vg-theme', label); label();
}
return { host: chatHost, got: chatGot, show: chatShow, reset: chatReset, table: chatTable, close: () => { if (!chatUI.chat.hidden) chatOpen(false); } };
};
window.VGChat.line = 1; // knows the line below the cards: the pages ask for it, so a new page never runs with an old copy of this file
