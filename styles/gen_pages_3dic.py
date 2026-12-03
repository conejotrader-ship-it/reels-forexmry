#!/usr/bin/env python3
"""Genera las páginas v336–v342 (reels del 3 dic 6:00, 9:30, 13:00, 16:30, 20:00, 23:30 y 4 dic 3:00). Estilos 17, 11, 50, 20, 8, 10, 9."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
LAB = {'ambar': ('TERMINAL · ÍNDICE DE ÚLCERA  >_', 'TERMINAL · REGLA 180.1  >_'),
       'pizarrab': ('PIZARRA · MQL5 · VOLUMEN DEL LOTE', 'PIZARRA · ORO ESTELAR'),
       'billete': ('BILLETE · ARBITRAJE TRIANGULAR', 'BILLETE · DŌJIMA ≈ 1697')}
for k, deg, uso in [('papercut', 70, '6.º'), ('ambar', 190, '7.º'), ('pizarrab', 200, '6.º'), ('pixel', 60, '6.º'),
                    ('suelo', 120, '7.º'), ('barras', 150, '7.º'), ('billete', 100, '7.º')]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = uso
    lab = LAB.get(k)
    if lab:
        assert lab[0] in t['bg'], k
        t['bg'] = t['bg'].replace(lab[0], lab[1])
    g.THEMES[k] = t
R = []
exec(open(os.path.join(HERE, 'content_3dic.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
