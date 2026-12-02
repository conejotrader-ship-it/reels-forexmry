#!/usr/bin/env python3
"""Genera las páginas v329–v335 (reels del 2 dic 6:00, 9:30, 13:00, 16:30, 20:00, 23:30 y 3 dic 3:00; temas nuevos tras agotar la lista viral). Estilos 7, 4, 6, 2, 5, 1, 3."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
for k, deg, uso, a, b in [('dash', 160, '7.º', 'PANEL · FONDOS DE COBERTURA (LCH)', 'PANEL · LA BALLENA DE LONDRES'),
    ('pizarra', 210, '6.º', None, None),
    ('comic', 170, '7.º', '¡CÓMIC! · PETER LYNCH', '¡CÓMIC! · KERVIEL 2008'),
    ('info', 100, '7.º', 'INFOGRAFÍA · CHINA 2016', 'INFOGRAFÍA · LA CEBOLLA 1958'),
    ('mt5', 230, '7.º', 'EA_Securus.mq5', 'EA_TrustGold.mq5'),
    ('velas', 120, '7.º', 'VELAS · JOHN TEMPLETON 1939', 'VELAS · EL SOL Y LA BOLSA'),
    ('neon', 40, '7.º', 'NEÓN · EVERGRANDE 2021', 'NEÓN · MANSA MUSA 1324')]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = uso
    if a:
        assert a in t['bg'], k
        t['bg'] = t['bg'].replace(a, b)
    g.THEMES[k] = t
R = []
exec(open(os.path.join(HERE, 'content_2dic.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
