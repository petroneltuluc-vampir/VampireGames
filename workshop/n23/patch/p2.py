R = '/home/user/vampiregames/'
def sub(name, pairs):
    p = R + name; t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)
sub('chat.js', [
("""  if (line) { // at the card table: while you type, it fills what the keyboard leaves free (guess: no word about it, so the top of the screen)
    const r = c.parentElement.getBoundingClientRect(), all = r.top + r.height, less = v.height < all - 60, on = !c.hidden && document.activeElement === chatUI.chatText, low = on && (less || (guess === true && !told)); if (on && less) told = true;
    c.classList.toggle('low', low); c.style.cssText = low ? `position:fixed;left:${r.left}px;width:${r.width}px;top:${v.offsetTop + 3}px;height:${less ? v.height - 6 : Math.max(112, all * .36)}px` : '';
    if (low) chatUI.chatList.scrollTop = chatUI.chatList.scrollHeight; return;
  }
""", """  if (line) { // at the card table, while you type. Phone held upright: it keeps its size and stands on the keyboard. On its side: it fills what the keyboard leaves free (guess: no word about it, so the top of the screen)
    const r = c.parentElement.getBoundingClientRect(), all = r.top + r.height, less = v.height < all - 60, on = !c.hidden && document.activeElement === chatUI.chatText, up = on && less && v.height > 280, low = on && !up && (less || (guess === true && !told)); if (on && less) told = true;
    const e = up ? 4 : 0, high = up ? Math.min(r.height, v.height) - 8 : less ? v.height - 6 : Math.max(112, all * .36);
    c.classList.toggle('low', low); c.classList.toggle('up', up); c.style.cssText = up || low ? `position:fixed;left:${r.left + e}px;width:${r.width - 2 * e}px;top:${v.offsetTop + (up ? v.height - high - 4 : 3)}px;height:${high}px` : '';
    if (up || low) chatUI.chatList.scrollTop = chatUI.chatList.scrollHeight; return;
  }
"""),
])
sub('land.css', [
("""#lRight #chat.low{inset:auto;padding:6px 8px;gap:5px;border-radius:12px;z-index:60}
""", """#lRight #chat.low,#lRight #chat.up{inset:auto;z-index:60}#lRight #chat.low{padding:6px 8px;gap:5px;border-radius:12px}
"""),
])
