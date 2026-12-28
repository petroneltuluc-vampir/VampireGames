# start page, page of the card games, score boards, app.js: from the old versions to the new ones
import os
S = os.environ['S']; OLD, NEW = S + '/eco/old/', S + '/eco/new/'
def edit(name, *pairs):
    s = open(OLD + name, encoding='utf-8').read()
    for a, b, *n in pairs:
        n = n[0] if n else 1; assert s.count(a) == n, (name, s.count(a), a[:90]); s = s.replace(a, b)
    open(NEW + name, 'w', encoding='utf-8').write(s); print(name, len(s))
REG = "  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) navigator.serviceWorker.register('sw.js').catch(() => {});\n"
THEME = '<script src="theme.js"></script>'
edit('index.html', (THEME, THEME + '\n<script src="store.js"></script>'), (REG, '  VGStore.keep(); // the start page itself. A game is loaded when it is opened\n'))
edit('scores.html', (THEME, THEME + '\n<script src="store.js"></script>'), (REG, "  VGStore.keep('cards');\n"))
edit('cards.html', (THEME, THEME + '\n<script src="store.js"></script>'), (REG, "  VGStore.keep('cards');\n"),
     *[(f'<img src="icon-{g}-512.png" alt="">', f'<img src="tile-{g}.webp" alt="">') for g in ['oracle', 'escoba', 'septica', 'schafkopf', 'chess', 'poker']],
     ("        await VGRefresh('cards');\n", "        await VGStore.refresh('cards');\n"))
i = "  // On the website: load the newest files of this game, and of what all games share. The other games are not touched.\n"
s = open(OLD + 'app.js', encoding='utf-8').read(); a = s.index(i); b = s.index("  const foot = links[0];"); old = s[a:b]
edit('app.js', (old, ''), ("PAGE = APK === 'HungryVampire' ? 'vampire.html' : 'flight.html', STORE = APK === 'HungryVampire' ? 'hungry' : 'racing';", "PAGE = APK === 'HungryVampire' ? 'vampire.html' : 'flight.html';"),
     ("    if ('caches' in window) try { await VGRefresh(STORE); } catch (e) {}\n", "    try { await VGStore.refresh(...(APK === 'HungryVampire' ? ['hungry', localStorage.getItem('vampire-style') === '\"comic\"' ? 'hungry-comic' : 'hungry-real'] : ['racing'])); } catch (e) {}\n"))
edit('theme.css', ('@font-face{font-family:"Figtree";src:url(font-figtree.woff2) format("woff2");font-weight:300 900;font-display:swap}\n',
    '@font-face{font-family:"Figtree";src:url(font-figtree.woff2) format("woff2");font-weight:300 900;font-display:swap}\n@font-face{font-family:"Alegreya SC";src:url(font-alegreya-500.woff2) format("woff2");font-weight:500;font-display:swap}\n@font-face{font-family:"Alegreya SC";src:url(font-alegreya-700.woff2) format("woff2");font-weight:700;font-display:swap}\n'))
edit('THIRD_PARTY_NOTICES.md', ("## Fonts (`font-bricolage.woff2`, `font-figtree.woff2`)", "## Fonts (`font-bricolage.woff2`, `font-figtree.woff2`, `font-alegreya-500.woff2`, `font-alegreya-700.woff2`)"),
    ("Both under the SIL Open Font License 1.1", "Alegreya SC: Copyright 2011 The Alegreya Project Authors (https://github.com/huertatipografica/Alegreya).\nAll three under the SIL Open Font License 1.1"))
