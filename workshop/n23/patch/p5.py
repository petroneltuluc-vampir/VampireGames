# The computer player's wait counts from the last move. Before, every connection that came back started it again, so with a shaky line it could wait for ever.
R = '/home/user/vampiregames/'
END = {
 'oracle': ("  const delay = G.phase === 'play' && !G.trick.length && G.lastTrick ? 2600 : 1000; // let people see the last trick\n", None, "  }, delay);\n}", "  }, delay - (performance.now() - moved));\n}"),
 'escoba': (None, None, "  }, 1700); // time to see the last move\n}", "  }, 1700 - (performance.now() - moved)); // time to see the last move\n}"),
 'septica': (None, None, "  }, !G.trick.length && G.lastTrick ? 3000 : 1400); // time to see the last trick\n}", "  }, (!G.trick.length && G.lastTrick ? 3000 : 1400) - (performance.now() - moved)); // time to see the last trick\n}"),
 'schafkopf': (None, None, "  }, G.phase === 'play' && !G.trick.length && G.lastTrick ? 2900 : 1100); // time to see the last trick\n}", "  }, (G.phase === 'play' && !G.trick.length && G.lastTrick ? 2900 : 1100) - (performance.now() - moved)); // time to see the last trick\n}"),
 'poker': (None, None, "  }, 1300);\n}", "  }, 1300 - (performance.now() - moved));\n}"),
 'chess': (None, None, "  }, 700);\n}", "  }, 700 - (performance.now() - moved));\n}"),
}
for g, (_, _, old, new) in END.items():
    p = R + g + '.html'; t = open(p, encoding='utf-8').read()
    def sub(a, b):
        global t
        assert t.count(a) == 1, (g, t.count(a), a[:80]); t = t.replace(a, b)
    sub("let botTimer = null;\n", "let botTimer = null, moved = 0; // moved: when the last move was made. The computer player's wait counts from there, also when a connection comes back in between\n")
    sub(old, new)
    sub("  if (changed) { VGTable.used(); broadcast(); }", "  if (changed) { moved = performance.now(); VGTable.used(); broadcast(); }")
    sub("  role = 'host'; freshTable = !isResume; serverTrouble = false;", "  role = 'host'; freshTable = !isResume; serverTrouble = false; moved = performance.now();")
    if g == 'poker': sub("{ goOn(g); broadcast(); } }, 1900); return; }", "{ goOn(g); moved = performance.now(); broadcast(); } }, 1900 - (performance.now() - moved)); return; }")
    open(p, 'w', encoding='utf-8').write(t)
