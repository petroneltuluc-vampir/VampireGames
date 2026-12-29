R = '/home/user/vampiregames/'
def sub(name, pairs):
    p = R + name; t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)
sub('land.js', [
("""const way = h('button', { id: 'lWay', type: 'button', class: 'sndbtn', onclick: async () => {""", """const way = h('button', { id: 'lWay', type: 'button', class: 'sndbtn', title: 'Keep the table on its side', 'aria-label': 'Keep the table on its side', 'aria-pressed': String(flat), onclick: async () => {"""),
("""  wayLabel(); T.toast(!done ?""", """  way.setAttribute('aria-pressed', String(flat)); T.toast(!done ?"""),
("""function wayLabel() { const t = flat ? 'The table stays on its side. Tap to let it turn with your phone' : 'Keep the table on its side'; way.title = t; way.setAttribute('aria-label', t); way.setAttribute('aria-pressed', String(flat)); }
""", ""),
("""  if (canTurn()) { $('lSet').append(way); wayLabel(); }
""", """  if (canTurn()) $('lSet').append(way);
"""),
("""  now = o; if (box.hidden) enter();
""", """  now = o; left.className = o.look || ''; if (box.hidden) enter();
"""),
("""  left.replaceChildren(...[o.left].flat().filter(Boolean)); left.className = o.look || '';
""", """  left.replaceChildren(...[o.left].flat().filter(Boolean));
"""),
])
