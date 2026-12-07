#!/usr/bin/env python3
"""Genera las páginas v364–v370 (reels del 7 dic y 8 dic 3:00). Estilos 42, 41, 44, 31, 43, 46, 45."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
for k, deg in [('domino', 160), ('rayosx', 200), ('chess', 90), ('semaforo', 250), ('coaster', 60), ('vhs', 120), ('book', 220)]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = '6.º' if k == 'semaforo' else '7.º'
    g.THEMES[k] = t
import colorsys
def _dark(h):
    r, gg, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
    hh, l, s_ = colorsys.rgb_to_hls(r, gg, b)
    return '#%02x%02x%02x' % tuple(round(x * 255) for x in colorsys.hls_to_rgb(hh, min(l, .23), s_))
for k in ('domino', 'chess', 'book'):
    g.THEMES[k]['C'] = [_dark(c) for c in g.THEMES[k]['C']]
g.THEMES['book']['sty'] = dict(g.THEMES['book']['sty'], ctaAccent='#7fd0ff')
R = []
exec(open(os.path.join(HERE, 'content_7dic.py'), encoding='utf-8').read())
LBL = {'DOMINÓ EN CADENA · FTX 2022':'DOMINÓ EN CADENA · CITIGROUP 2022','RAYOS X · POR DENTRO DE UN ETF DE ORO':'RAYOS X · EL INODORO DE ORO','AJEDREZ · LA JUGADA DE BURRY':'AJEDREZ · LA JUGADA DE LA PAPA',
 'ROBOTS  ·  MQL5  ·  CRITERIO':'ROBOTS  ·  SOFTWARE  ·  CRITERIO','MONTAÑA RUSA · ONDAS DE ELLIOTT':'MONTAÑA RUSA · ACEITE Y AGUA','▶ PLAY  ·  REPLAY SNB 2011':'▶ PLAY  ·  BOLSA Y LUNA','ENCICLOPEDIA · RECORTE DE AGOSTO 2011':'ENCICLOPEDIA · FRANCIA 1720'}
_b = g.build
def build(r):
    h = _b(r)
    for a, b in LBL.items(): h = h.replace(a, b)
    return h
g.build = build
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
