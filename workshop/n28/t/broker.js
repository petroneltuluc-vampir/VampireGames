// a small message server on this computer, for testing the online rooms: broker.js DIR_WITH_PACKAGES PORT
const [D, PORT] = process.argv.slice(2), R = require('module').createRequire(D + '/x.js'), aedes = R('aedes')(), ws = R('ws'), http = require('http');
const s = http.createServer((q, r) => r.end('ok')), w = new ws.WebSocketServer({ server: s, handleProtocols: p => p.has('mqtt') ? 'mqtt' : p.values().next().value }); w.on('connection', c => aedes.handle(ws.createWebSocketStream(c))); aedes.on('clientError', () => {}); s.listen(+PORT, '127.0.0.1', () => console.log('broker on ' + PORT));
