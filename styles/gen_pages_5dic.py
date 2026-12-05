#!/usr/bin/env python3
"""Genera las páginas v350–v356 (reels del 5 dic 6:00, 9:30, 13:00, 16:30, 20:00, 23:30 y 6 dic 3:00). Estilos 24, 25, 26, 27, 29, 35, 33 (6.º uso)."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
for k, deg in [('split', 200), ('documental', 30), ('monitores', 250), ('reloj', 20), ('radar', 280), ('acuarela', 120), ('iso', 300)]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = '6.º'
    g.THEMES[k] = t
R = []
exec(open(os.path.join(HERE, 'content_5dic.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
