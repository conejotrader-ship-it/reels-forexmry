#!/usr/bin/env python3
"""Genera las páginas v322–v328 (reels del 1 dic 6:00, 9:30, 13:00, 16:30, 20:00, 23:30 y 2 dic 3:00; lista viral). Estilos 32, 35, 21, 33, 28, 22, 23."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
for k, deg, uso in [('pixel8', 200, '5.º'), ('acuarela', 150, '5.º'), ('timeline', 130, '6.º'), ('iso', 40, '5.º'),
                    ('expediente', 200, '6.º'), ('noticiero', 120, '6.º'), ('mapa', 150, '6.º')]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = uso
    g.THEMES[k] = t
LAB = {'pixel8': ('NIVEL 1 · CRIPTO · 8 BITS', 'PERSONAJES · 8 BITS · TOKIO'),
       'acuarela': ('ACUARELA · BEAR STEARNS 2008', 'ACUARELA · EL LÁPIZ LABIAL'),
       'iso': ('CIUDAD ISOMÉTRICA · DERIVADOS 2025', 'ORO CURIOSO · TU CELULAR'),
       'expediente': ('EXPEDIENTE · BOLSAS', 'EXPEDIENTE · MADOFF')}
for k, (a, b) in LAB.items():
    assert a in g.THEMES[k]['bg'], k
    g.THEMES[k]['bg'] = g.THEMES[k]['bg'].replace(a, b)
R = []
exec(open(os.path.join(HERE, 'content_1dic.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
