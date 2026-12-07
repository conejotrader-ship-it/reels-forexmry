#!/usr/bin/env python3
"""Página del reel de bitcoin y el rumor de la IA."""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages_26nov as G
g = G.g
for k, deg in [('glitch', 200)]:
    t = G.recolor(copy.deepcopy(g.THEMES[k]), deg); t['uso'] = '8.º'
    g.THEMES[k] = t
R = []
exec(open(os.path.join(HERE, 'content_btc.py'), encoding='utf-8').read())
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]]
    for r in R:
        if sel and r['n'] not in sel: continue
        open(os.path.join(HERE, r['page'] + '.html'), 'w').write(g.build(r).replace('//SYS.MQL5 > COPYBUFFER_','//ALERTA > BITCOIN_'))
        print('ok', r['page'], r['scene'])
