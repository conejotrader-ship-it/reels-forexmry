#!/usr/bin/env python3
"""¿Ya se hizo este tema? Uso: python3 styles/ya_hecho.py "bre-x" "busang"  (desde cualquier carpeta).
Busca cada término sin distinguir mayúsculas, tildes, guiones ni espacios en docs/calendario.md, videos/ y covers/.
Usar SIEMPRE con 2–3 términos (nombre, lugar, año) antes de escribir un guion. Sale con código 1 si hay coincidencias."""
import sys, os, re, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def n(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()))
if len(sys.argv) < 2: sys.exit(__doc__)
L = [('calendario', l.strip()) for l in open(R + '/docs/calendario.md', encoding='utf-8')]
L += [(d, f) for d in ('videos', 'covers') for f in sorted(os.listdir(f'{R}/{d}'))]
hit = 0
for q in sys.argv[1:]:
    m = [(o, l) for o, l in L if n(q) and n(q) in n(l)]; hit += len(m)
    print(f'== {q}: {len(m)}')
    for o, l in m[:6]:
        i = max(0, l.lower().find(q.lower()) - 60); print('  ', o, '|', l[i:i+170])
sys.exit(1 if hit else 0)
