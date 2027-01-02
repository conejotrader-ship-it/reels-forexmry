# Reto del lingote en la caja (escena 509) — animación 3D 100 % en código
Three.js (SwiftShader, ≈ 0,4 s por fotograma a 1080x1920). Mano generada con SDF + marching cubes (`hand.py`).
1. `npm i three@0.170 world-atlas topojson-client`; copiar `inter-latin-900/700-normal.woff2` como `i9.woff2` / `i7.woff2`; `python3 hand.py 7` (crea hand.bin/json).
2. `python3 -m http.server 8123`; prueba: `python3 shot.py hoja.jpg 540 hook:1 gente:2`.
3. `python3 render.py 0 2 & python3 render.py 1 2` → `fr/`; unir con ffmpeg en `cine/s509/track.mp4`; `python3 mk509.py`; `cine.py spec_509.json`.
Planos en `SHOT` (scene.js) y tiempos en `tl.json`. Reutilizable: caja, lingote, mano, mapa de Japón, multitud, teléfono.
