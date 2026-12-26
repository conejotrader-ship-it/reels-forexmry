# Estilo CINE (formato de @forexmry desde el 27 dic 2026)
Ejemplo completo: `spec_ejemplo_moneda.json` (reel 500). Motor: `cine.py` (cabecera = formato del spec). Fuente y efectos incluidos (`sfx/`).

Pasos
1. Guion de un tirón (≈ 70–75 palabras para 30 s, ≈ 100 para 43 s) y UNA sola locución (ElevenLabs, Juan Esteban, eleven_v4). Guardar `media[].words`: de ahí salen los cortes y los subtítulos.
2. Imagen protagonista (el objeto) con gpt_image_2_6, 9:16, high, 2k. Las demás llevan su job_id en `medias` con rol `image_references` para que el objeto sea siempre el mismo.
3. Cortar un plano por idea, cada 2–3 s, justo al empezar la palabra. Un clip de 4 s con Kling cubre ≤ 4 s.
4. `python3 cine.py spec.json - --sheet hoja.jpg` para revisar; luego `python3 cine.py spec.json salida.mp4`.

Versión ligera (diaria, ≈ 55 créditos): 11–12 fotos y 4 clips Kling 4.0 Flash (gancho, acción principal, giro, momento final). Reutilizar `sfx/`; música nueva solo si la historia lo pide.
Versión completa (≈ 85): 13 fotos y 8 clips.

Reglas de imagen: "Cinematic film still, vertical… Photorealistic. No text, no letters, no logos". Personas solo como siluetas o manos, sin rostro. Nada de retratos, marcas ni diseños reales (monedas, logos): inventar uno. `tag`: "Recreación con IA".
Big: solo cifras o 2–3 palabras; no repetir lo que ya dice el subtítulo. Subtítulos a y=1385; no poner nada por debajo de y=1650.
