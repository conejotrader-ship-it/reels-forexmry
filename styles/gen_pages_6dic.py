#!/usr/bin/env python3
"""Genera las páginas v357–v363 (reels del 6 dic 6:00, 9:30, 13:00, 16:30, 20:00, 23:30 y 7 dic 3:00). Estilos 28, 36, 30, 40, 37, 34, 32."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
for k, deg in [('expediente', 40), ('deco', 150), ('velocimetro', 200), ('glitch', 90), ('teletipo', 330), ('lowpoly', 60), ('pixel8', 250)]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = '7.º'
    g.THEMES[k] = t
R = []
exec(open(os.path.join(HERE, 'content_6dic.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
