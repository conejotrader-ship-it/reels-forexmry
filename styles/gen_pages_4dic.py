#!/usr/bin/env python3
"""Genera las páginas v343–v349 (reels del 4 dic 6:00, 9:30, 13:00, 16:30, 20:00, 23:30 y 5 dic 3:00). Estilos 19, 14, 13, 12, 15, 16, 18 (7.º uso)."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
LAB = {'periodico': ('LA GACETA DE LOS BONOS · EDICIÓN 1994', 'LA GACETA · EDICIÓN SEPTIEMBRE 2008'),
       'blueprint': ('PLANO · KAMA · @forexmry', 'PLANO · ÍNDICE DE RASCACIELOS · @forexmry'),
       'libro': ('LIBRO DE ÓRDENES  ·  BID / ASK', 'LIBRO DE ACCIONES  ·  VOC 1602')}
for k, deg in [('cuaderno', 40), ('lingotes', 150), ('suizo', 90), ('periodico', 210), ('sumie', 60), ('blueprint', 170), ('libro', 120)]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = '7.º'
    lab = LAB.get(k)
    if lab:
        assert lab[0] in t['bg'], k
        t['bg'] = t['bg'].replace(lab[0], lab[1])
    g.THEMES[k] = t
R = []
exec(open(os.path.join(HERE, 'content_4dic.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
