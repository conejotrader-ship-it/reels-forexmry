#!/usr/bin/env python3
"""Genera las páginas v315–v321 (reels del 29 nov 6:00, 9:30, 13:00, 16:30, 20:00, 23:30 y 30 nov 3:00; lista viral). Estilos 36, 37, 38, 39, 47, 48, 49 (nuevas paletas)."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
for k, deg, a, b in [('deco', 90, 'ART DÉCO · ACKMAN 2020', 'ART DÉCO · LA BRUJA DE WALL STREET'),
    ('teletipo', 200, 'CME  GC  +  ES  +  ZN  ·  TELETIPO  ·  INTERÉS ABIERTO', 'TELETIPO  ·  NUEVA YORK  ·  JULIO 1914  ·  BOLSA CERRADA'),
    ('crt', 120, 'C:\\\\MQL5\\\\EXPERTS> ORDERCHECK_', 'C:\\\\EA> MARTINGALA.EX5_'),
    ('holo', 130, 'HOLOGRAMA · GESTORES DE ACTIVOS', 'HOLOGRAMA · LINGOTE DE TOI'),
    ('calor', 60, 'MAPA DE CALOR · MFI 0–100', 'MAPA DE CALOR · AÑOS DEL SUPER BOWL'),
    ('burbujas', 100, 'BURBUJAS · MAYORES BANCOS 2025', 'BURBUJAS · EL MITO DE WATERLOO'),
    ('camara', 200, 'CÁMARA · DENTRO DEL MARGEN CME', 'CÁMARA · EL CUARTO DE HOUNSLOW')]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = '6.º'
    assert a in t['bg'], k
    t['bg'] = t['bg'].replace(a, b)
    if k == 'teletipo': t['bg'] = t['bg'].replace("'ABIERTOS'", "'CERRADA'")
    g.THEMES[k] = t
R = []
exec(open(os.path.join(HERE, 'content_29nov.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r))
        print('ok', r['page'], r['scene'])
