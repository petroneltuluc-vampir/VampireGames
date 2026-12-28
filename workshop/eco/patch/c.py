# the six card games: fewer messages, sleeping sound, a screen that may go dark, no timers while nothing happens
import os, sys
S = os.environ['S']; OLD = S + '/eco/old/'; NEW = S + '/eco/new/'
def rep(s, a, b, n=1):
    c = s.count(a)
    if c != n: sys.exit(f'{NAME}: found {c} times instead of {n}: {a[:120]!r}')
    return s.replace(a, b)
GAMES = ['oracle', 'escoba', 'septica', 'schafkopf', 'poker', 'chess']
for NAME in GAMES:
    s = open(OLD + NAME + '.html').read()
    s = rep(s, '<script src="chat.js"></script>\n', '<script src="chat.js"></script>\n<script src="table.js"></script>\n<script src="store.js"></script>\n')
    # ---- connection
    s = rep(s, "clean: true, keepalive: 20, reconnectPeriod: 2500, connectTimeout: 8000, will });\n}",
               "clean: true, keepalive: 60, reconnectPeriod: 2500, connectTimeout: 8000, will });\n}\n"
               "// After the phone slept, a connection can be dead without anybody noticing: ask the server, and connect again when it does not answer.\n"
               "// Hosts hear this question too, and answer with their key.\n"
               "function checkLine(m) {\n"
               "  if (!m || !m.connected) return; let ok = false;\n"
               "  m.publish(base + '/q', '1', { qos: 1 }, e => { ok = ok || !e; });\n"
               "  setTimeout(() => { if (!ok && (m === mq || hostMqs.includes(m))) try { m.again ? m.again() : m.stream.destroy(); } catch {} }, 4000);\n"
               "}")
    s = rep(s, "  const handlers = {};\n  let ws = null, up = false, stopped = false;", "  const handlers = {};\n  let ws = null, up = false, stopped = false, heard = [];")
    s = rep(s, "    publish(topic, payload, opts) { send({ op: 'pub', topic, payload: String(payload), retain: !!(opts && opts.retain) }); },",
               "    publish(topic, payload, opts, cb) { send({ op: 'pub', topic, payload: String(payload), retain: !!(opts && opts.retain) }); if (cb) heard.push(cb); }, // cb: as soon as anything comes back\n"
               "    get connected() { return up; },\n    again() { if (ws) ws.close(); },")
    s = rep(s, "try { m = JSON.parse(e.data); } catch { return; } if (m.op === 'msg')", "try { m = JSON.parse(e.data); } catch { return; } heard.splice(0).forEach(f => f()); if (m.op === 'msg')")
    s = rep(s, "if (IN_APP && LOCAL) setInterval(async () => {\n  try {", "if (IN_APP && LOCAL) setInterval(async () => {\n  if (document.hidden || (role && !(V && V.phase === 'lobby'))) return; // only where the address is shown\n  try {")
    # ---- host
    s = rep(s, "  setConn('Opening table…'); render();\n  requestWake();\n", "  setConn('Opening table…'); render();\n")
    s = rep(s, "  hostSid = newToken();\n  hostConnect();\n}", "  hostSid = newToken();\n  hostConnect();\n  hostRest(); const beat = VGTable.beat(() => announce()), look = setInterval(hostLook, 5000); hostRest = () => { beat(); clearInterval(look); };\n}\nlet hostRest = () => {}; // stops what only runs while a table is open")
    s = rep(s, "      m.subscribe([myBase + '/h', myBase + '/k', myBase + '/q'], { qos: 1 });", "      m.subscribe([myBase + '/h', myBase + '/k', myBase + '/q', myBase + '/b'], { qos: 1 });")
    s = rep(s, """// Re-announce the table regularly, so it reappears quickly if a server dropped it.
setInterval(() => {
  if (role !== 'host' || !hostPub || !base) return;
  const keyMsg = JSON.stringify({ pub: hostPub, sid: hostSid });
  for (const m of hostMqs) if (m._up) m.publish(base + '/k', keyMsg, { retain: true, qos: 1 });
}, 15000);
""", """// The table is announced again at every beat, so it reappears quickly if a server dropped it. It also tells the players that this phone is awake.
function announce(only) {
  if (role !== 'host' || !hostPub || !base) return;
  const keyMsg = JSON.stringify({ pub: hostPub, sid: hostSid });
  for (const m of only ? [only] : hostMqs) if (m._up) m.publish(base + '/k', keyMsg, { retain: true, qos: 1 });
}
""")
    s = rep(s, """  if (topic === base + '/q') { // a player is looking for this table
    m.publish(base + '/k', JSON.stringify({ pub: hostPub, sid: hostSid }), { retain: true, qos: 1 });
    return;
  }
  if (topic === base + '/k') {
""", """  if (topic === base + '/q') { announce(m); return; } // a player is looking for this table
  if (topic === base + '/b') { for (const c of conns.values()) if (c.inbox === str) stillThere(c); return; } // a player's page was closed
  if (topic === base + '/k') {
    if (!str) { announce(m); return; } // an old connection of this table ended and took the notice down: put it up again
""")
    s = rep(s, "    if (!str || !freshTable || G.phase !== 'lobby' || G.seats.length > 1) return;", "    if (!freshTable || G.phase !== 'lobby' || G.seats.length > 1) return;")
    s = rep(s, "function hostOnData(c, msg) {\n", """// Is this player really gone? Ask once. Without an answer the seat is free after three seconds.
function stillThere(c, then) {
  const seen = c._seen; try { c.send({ t: 'rehello' }); } catch {}
  setTimeout(() => { if (role !== 'host' || !G) return; if (c._seen === seen) hostOnClose(c); if (then) then(); }, 3000);
}
function hostOnData(c, msg) {
""")
    s = rep(s, """    if (!s) { // same name as a seat whose player is away (or went quiet): give that seat back
      s = G.seats.find(x => x.token !== myToken && !x.bot && x.name.toLowerCase() === name.toLowerCase() &&
        (!x.online || Date.now() - ((conns.get(x.token) || {})._seen || 0) > 8000));
      if (s) {""", """    if (!s) { // same name as a seat whose player is away: give that seat back. Is the player there? Then ask first.
      s = G.seats.find(x => x.token !== myToken && !x.bot && x.name.toLowerCase() === name.toLowerCase());
      if (s && s.online && conns.get(s.token)) { if (!msg._asked) { msg._asked = true; stillThere(conns.get(s.token), () => hostOnData(c, msg)); return; } s = null; }
      if (s) {""")
    s = rep(s, "    if (SB) { // swap score board results with the player who just arrived", "    if (SB && msg.sb) { // swap score board results with the player who just arrived")
    s = rep(s, "    if (msg.t === 'ping') { try { c.send({ t: 'pong' }); } catch {} }\n", "    // n: this player speaks only every n seconds. s: this host is content with that.\n    if (msg.t === 'ping') { c._quiet = msg.n > 5 && msg.n < 121 ? msg.n * 2000 + 15000 : 15000; try { c.send({ t: 'pong', s: 1 }); } catch {} }\n")
    s = rep(s, """setInterval(() => {
  if (role !== 'host' || !G) return;
  for (const [token, c] of conns) if (Date.now() - (c._seen || 0) > 15000) { try { c.close(); } catch {} hostOnClose(c); }
}, 5000);
""", """function hostLook() {
  if (role !== 'host' || !G) return;
  for (const [token, c] of conns) if (Date.now() - (c._seen || 0) > (c._quiet || 15000)) { try { c.close(); } catch {} hostOnClose(c); }
}
""")
    if NAME == 'poker': s = rep(s, "  if (changed) broadcast(); else if (!isHost)", "  if (changed) { VGTable.used(); broadcast(); } else if (!isHost)")
    else: s = rep(s, "  if (changed) broadcast();\n", "  if (changed) { VGTable.used(); broadcast(); }\n")
    s = rep(s, """async function requestWake() {
  try { if ('wakeLock' in navigator && document.visibilityState === 'visible') wakeLock = await navigator.wakeLock.request('screen'); } catch {}
}
document.addEventListener('visibilitychange', () => { if (role === 'host' && document.visibilityState === 'visible') requestWake(); });
""", """// So many minutes the screen stays on after the last touch or move (0: as long as the phone is set to). The table lives on the host's phone.
const screenMinutes = () => role === 'host' ? (conns.size ? 20 : 8) : role === 'client' && IN_APP ? 8 : 0;
document.addEventListener('visibilitychange', () => {
  if (document.hidden) return;
  if (role === 'host') { for (const c of conns.values()) c._seen = Date.now(); hostMqs.forEach(checkLine); } // asleep it heard nobody: everyone gets a new start
  else if (role === 'client' && V) { if (lostHost) sendHello(); else ping(); checkLine(mq); }
});
""")
    s = rep(s, "reconnectTimer = null, wakeLock = null;", "reconnectTimer = null;")
    # ---- guest
    s = rep(s, "hostPubSeen = null, triedBrokers = 0, sendChain = Promise.resolve(), clientQueue = Promise.resolve();", "hostPubSeen = null, triedBrokers = 0, sendChain = Promise.resolve(), clientQueue = Promise.resolve();\nlet calmHost = false, scoresSent = false, pingT = 0, askT = 0, helloN = 0, waitT = []; // calmHost: the host is content with a word at every beat")
    s = rep(s, """  const inUse = saved && saved !== myToken && Date.now() - (lsGet('live-' + saved) || 0) < 7000;
""", """  setConn('Connecting…'); joinState = 'connecting'; joinSince = Date.now(); render();
  const inUse = saved && saved !== myToken && (Date.now() - (lsGet('live-' + saved) || 0) < 7000 || await VGTable.taken(saved));
  if (role !== 'client' || code !== c) return; // left again meanwhile
""")
    s = rep(s, """  lsSet('live-' + myToken, Date.now());
  chat.reset();
  setConn('Connecting…'); joinState = 'connecting'; joinSince = Date.now(); render();
""", """  VGTable.seat(myToken);
  chat.reset();
  waitT.forEach(clearTimeout); waitT = [10100, 20100].map(ms => setTimeout(() => { if (role === 'client' && !V) render(); }, ms)); // says what to check when it takes long
""")
    s = rep(s, "  const m = mqttConnect(BROKERS[brokerIdx % BROKERS.length]);", "  const m = mqttConnect(BROKERS[brokerIdx % BROKERS.length], { topic: myBase + '/b', payload: cInbox, qos: 1 }); // the server tells the host when this page is gone")
    s = rep(s, "hostConn = null; triedBrokers = 0;", "hostConn = null; triedBrokers = 0; calmHost = scoresSent = false;")
    s = rep(s, """      setTimeout(() => { if (mq === m && !hostPubSeen && !V && role === 'client') nextBroker(); }, 7000);
    }
    if (V) setConn(""", """      setTimeout(() => { if (mq === m && !hostPubSeen && !V && role === 'client') nextBroker(); }, Math.min(60000, 7000 * 2 ** Math.max(0, triedBrokers++ - 3))); // the longer it takes, the slower
    }
    if (V && !lostHost) ping();
    if (V) setConn(""")
    s = rep(s, "  m.on('message', (topic, payload) => {\n    if (mq !== m) return;\n    const str = payload.toString();\n    clientQueue = clientQueue.then(() => clientOnRelay(topic, str)).catch(() => {});", "  m.on('message', (topic, payload, packet) => {\n    if (mq !== m) return;\n    const str = payload.toString(), kept = !!(packet && packet.retain);\n    clientQueue = clientQueue.then(() => clientOnRelay(topic, str, kept)).catch(() => {});")
    s = rep(s, "async function clientOnRelay(topic, str) {", "async function clientOnRelay(topic, str, kept) {")
    s = rep(s, "      if (V && !lostHost) { lostHost = true; setConn('Waiting for the host…'); render(); }\n      return;", "      if (V) hostLost();\n      return;")
    s = rep(s, "    if (!k.pub || k.pub === hostPubSeen) return;\n    hostPubSeen = k.pub;\n", "    if (!k.pub) return;\n    if (k.pub === hostPubSeen) { if (lostHost) sendHello(); else if (!kept) lastHostMsg = Date.now(); return; } // the same host, still awake or awake again\n    hostPubSeen = k.pub; calmHost = scoresSent = false;\n")
    s = rep(s, "    if (lostHost) { lostHost = false; setConn('Connected'); }\n    if (msg.t === 'view') { setConn('Connected'); receiveView(msg.v); }\n", "    if (lostHost) { lostHost = false; setConn('Connected'); pingLater(); }\n    if (msg.t === 'pong') { if (msg.s && !calmHost) { calmHost = true; pingLater(); } }\n    else if (msg.t === 'view') { setConn('Connected'); VGTable.used(); const first = !V; receiveView(msg.v); if (first) pingLater(); }\n")
    s = rep(s, "    else if (msg.t === 'sb') { if (window.VGScores)", "    else if (msg.t === 'sb') { scoresSent = true; if (window.VGScores)")
    s = rep(s, "function sendHello() { sendToHost({ t: 'hello', name: myName, token: myToken, sb: window.VGScores ? window.VGScores.all() : [] }); }", "function sendHello() { sendToHost({ t: 'hello', name: myName, token: myToken, sb: scoresSent ? undefined : window.VGScores ? window.VGScores.all() : [] }); } // the results go over once")
    s = rep(s, """setInterval(() => { if (role === 'client') lsSet('live-' + myToken, Date.now()); }, 3000);
// a page that closes frees its seat at once, so coming back in a new tab gets the same seat
window.addEventListener('pagehide', () => { if (role === 'client') lsDel('live-' + myToken); });
setInterval(() => {
  if (role !== 'client' || !hostConn || !V) return;
  if (lostHost) { sendHello(); return; }
  sendToHost({ t: 'ping' });
  if (Date.now() - lastHostMsg > 15000) { lostHost = true; setConn('Waiting for the host…'); render(); }
}, 4000);
setInterval(() => { if (role === 'client' && !V) render(); }, 3000);
""", """// A sign of life goes to the host at every beat (every 4 seconds with a host of an older version).
function ping() { if (hostConn && V && !lostHost) sendToHost({ t: 'ping', n: VGTable.BEAT / 1000 }); }
function pingLater() {
  clearTimeout(pingT);
  pingT = setTimeout(() => {
    if (role !== 'client' || !hostConn || !V) return;
    if (lostHost) sendHello(); else { ping(); if (Date.now() - lastHostMsg > (calmHost ? 2.5 * VGTable.BEAT : 15000)) { hostLost(); return; } }
    pingLater();
  }, lostHost ? Math.min(30000, 4000 * 1.5 ** helloN++) : calmHost ? VGTable.wait() : 4000);
}
function hostLost() { if (lostHost) return; lostHost = true; helloN = 0; setConn('Waiting for the host…'); render(); pingLater(); }
// After my own move the host must answer. No answer in 4 seconds: ask again, then the host is gone.
function expectAnswer() {
  clearTimeout(askT); const t = lastHostMsg, quiet = () => role === 'client' && V && !lostHost && lastHostMsg === t;
  askT = setTimeout(() => { if (quiet()) { ping(); askT = setTimeout(() => { if (quiet()) hostLost(); }, 5000); } }, 4000);
}
document.addEventListener('pointerdown', () => { if (role === 'client' && lostHost && helloN > 2) { helloN = 0; sendHello(); pingLater(); } }); // somebody is looking: try at once
""")
    s = rep(s, """    try { wakeLock && wakeLock.release(); } catch {}
    const ms = hostMqs;""", """    hostRest(); hostRest = () => {};
    const ms = hostMqs;""")
    s = rep(s, "  const m = mq; mq = null;\n  if (m) setTimeout(", "  const m = mq; mq = null;\n  if (m && cInbox) try { m.publish(base + '/b', cInbox, { qos: 1 }); } catch {} // the host need not wait for me\n  VGTable.seat(null);\n  if (m) setTimeout(")
    s = rep(s, "  if (hostConn && hostConn.open) { pending = true; hostConn.send({ t: 'act', a }); render(); }", "  if (hostConn && hostConn.open) { pending = true; hostConn.send({ t: 'act', a }); expectAnswer(); render(); }")
    s = rep(s, "function render() {\n  chat.show();", "function render() {\n  VGTable.screen(screenMinutes());" + (" clearTimeout(clockT); clockT = setTimeout(clockTick, 50);" if NAME == 'chess' else "") + "\n  chat.show();")
    s = rep(s, "if (!isHost) sendToHost({ t: 'leave' }); setTimeout(", "if (!isHost) act({ t: 'leave' }); setTimeout(") # the old message was never understood: the seat stayed
    # ---- sound
    s = rep(s, "let actx = null, soundOn = lsGet('sound') !== false;", "let actx = null, soundOn = lsGet('sound') !== false, unlocked = false, quietT = 0;")
    s = rep(s, "  try { if (!actx) actx = new (window.AudioContext || window.webkitAudioContext)(); if (actx.state === 'suspended') actx.resume(); } catch { return null; }\n  return actx;",
               "  try { if (!actx) { actx = new (window.AudioContext || window.webkitAudioContext)(); actx.onstatechange = () => { if (actx.state === 'running') unlocked = true; }; } if (actx.state !== 'running') actx.resume(); } catch { return null; }\n  clearTimeout(quietT); quietT = setTimeout(() => { try { actx.suspend(); } catch {} }, 4000); // between two sounds the phone's loudspeaker part sleeps\n  return actx;")
    s = rep(s, "document.addEventListener('pointerdown', () => { if (soundOn) audio(); }, { passive: true }); // browsers only allow sound after a tap", "document.addEventListener('pointerdown', () => { if (soundOn && (!unlocked || actx.state === 'interrupted')) audio(); }, { passive: true }); // browsers only allow sound after a tap")
    # ---- the font on the cards comes with the game (theme.css), not from another server at every start
    s = rep(s, '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya+SC:wght@500;700&display=swap">\n', '')
    # ---- the files on the phone: store.js
    s = rep(s, "if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {\n  navigator.serviceWorker.register('sw.js').catch(() => {});\n}\n", "VGStore.keep('cards');\n")
    if NAME == 'chess':
        s = rep(s, """setInterval(() => {
  if (role !== 'host' || !G || G.phase !== 'play' || !G.clock) return;
  if (G.clock[G.pos.side] - (Date.now() - G.tick) <= 0) { G.clock[G.pos.side] = 0; timeUp(G); broadcast(); }
}, 500);
""", """let flagT = 0;
function watchClock() { // looks again exactly when the running clock would reach zero
  clearTimeout(flagT);
  if (role !== 'host' || !G || G.phase !== 'play' || !G.clock) return;
  const left = G.clock[G.pos.side] - (Date.now() - G.tick);
  if (left > 0) flagT = setTimeout(watchClock, left + 20); else { G.clock[G.pos.side] = 0; timeUp(G); broadcast(); }
}
""")
        s = rep(s, "  receiveView(viewFor(myToken));\n  scheduleBots();\n}", "  receiveView(viewFor(myToken));\n  scheduleBots(); watchClock();\n}")
        s = rep(s, """setInterval(() => { // keep the running clock ticking between updates
  if (!V || V.phase !== 'play' || !V.clock) return;
  for (const el of document.querySelectorAll('.clock[data-c]')) {
    const ms = clockLeft(el.dataset.c);
    el.textContent = clockText(ms);
    el.classList.toggle('low', ms < 20000);
  }
}, 200);
""", """let clockT = 0;
function clockTick() { // keep the running clock ticking between updates: when its text changes, and only while somebody looks
  clearTimeout(clockT);
  if (!V || V.phase !== 'play' || !V.clock || document.hidden) return;
  for (const el of document.querySelectorAll('.clock[data-c]')) {
    const ms = clockLeft(el.dataset.c), text = clockText(ms);
    if (el.textContent !== text) el.textContent = text;
    el.classList.toggle('low', ms < 20000);
  }
  const ms = clockLeft(V.pos.side); if (ms > 0) clockT = setTimeout(clockTick, ms > 10000 ? Math.min(ms - 9999, (ms % 1000 || 1000) + 5) : 100);
}
document.addEventListener('visibilitychange', clockTick);
""")
    import re; s, n = re.subn(r"APP_VERSION = '(\d+)'", lambda m: f"APP_VERSION = '{int(m[1]) + 1}'", s); assert n == 1
    open(NEW + NAME + '.html', 'w').write(s); print(NAME, len(s))
