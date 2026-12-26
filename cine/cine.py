#!/usr/bin/env python3
"""Motor de reels estilo CINE (dic 2026): imagen a pantalla completa, un plano cada 2-3 s, un dato por plano y
subtítulos palabra por palabra. Uso: python3 cine.py <spec.json> <salida.mp4> [--sheet hoja.jpg]
Rutas del spec relativas a su carpeta. spec = {
 "dur": 43, "voice": "voz.mp3", "music": "musica.mp3", "music_db": -15,
 "words": [["Cien",0,0.4], ...]            tiempos de ElevenLabs (creative_get_flow_run_status -> media[].words; vale también {text,start,end})
 "say":   [["dos mil diecisiete","2017"]]  reemplazos para el subtítulo
 "no_caps": [[38.7,43]]                    tramos sin subtítulos
 "shots": [{"t":0,"src":"v0.mp4","ss":0,"speed":1,"from":[1,.5,.5],"to":[1.1,.5,.5]}]  zoom, centro x, centro y (0-1)
 "big":   [{"t":0,"t1":4.3,"lines":[["100 KG",300,"#FFC83D"],["DE ORO",120,"#FFF"]],"y":330}]
 "end":   {"t":38.8,"robot":true} = tarjeta del Robot Trust Gold (1 de cada 4 reels), o pregunta: {"t":38.8,"lines":["¿DÓNDE LO","ESCONDERÍAS?"],"act":"COMÉNTALO"},
 "sfx":   [["boom.wav",0,-6]], "tag":"Recreación con IA"}"""
import sys, os, json, re, subprocess, glob, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FPS, W, H = 30, 1080, 1920; HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(sys.argv[1], encoding='utf-8')); B = os.path.dirname(os.path.abspath(sys.argv[1])); OUT = sys.argv[2]
P = lambda f: os.path.join(B, f); N = int(round(S['dur'] * FPS)); TMP = tempfile.mkdtemp(prefix='cine_'); GOLD = '#FFC83D'
TTF = os.path.join(HERE, 'Inter-Black.ttf')
if not os.path.exists(TTF):
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join('/home/claude', 'styles/node_modules/@fontsource/inter/files/inter-latin-900-normal.woff2')); f.flavor = None; f.save(TTF)
F = lambda s, c={}: c.setdefault(s, ImageFont.truetype(TTF, s))
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
# --- planos ---
SH = S['shots']
for i, s in enumerate(SH):
    s['t1'] = SH[i + 1]['t'] if i + 1 < len(SH) else S['dur']
    if s['src'].endswith('.mp4'):
        d = f'{TMP}/{i}'; os.makedirs(d); sp = s.get('speed', 1)
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(s.get('ss', 0)), '-i', P(s['src']), '-an', '-vf', f'setpts=PTS/{sp},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=5:5:0.6', '-t', str(s['t1'] - s['t'] + .2), '-q:v', '2', d + '/%04d.jpg'], check=True)
        s['fr'] = sorted(glob.glob(d + '/*.jpg'))
        if len(s['fr']) / FPS < s['t1'] - s['t'] - .1: print('AVISO: clip corto, se congela', s['src'], len(s['fr']) / FPS, 's para', round(s['t1'] - s['t'], 2))
    else:
        im = Image.open(P(s['src'])).convert('RGB'); k = max(W * 1.5 / im.width, H * 1.5 / im.height)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); s['im'] = im
def frame(t):
    s = [x for x in SH if x['t'] <= t + 1e-6][-1]; u = (t - s['t']) / (s['t1'] - s['t']); u = u * u * (3 - 2 * u) * .4 + u * .6
    a, b = s.get('from', [1, .5, .5]), s.get('to', [1.1, .5, .5]); z, cx, cy = [a[j] + (b[j] - a[j]) * u for j in range(3)]
    z *= 1 + .05 * (1 - ease((t - s['t']) / .25))                       # golpe de zoom en cada corte
    im = s['im'] if 'im' in s else Image.open(s['fr'][min(len(s['fr']) - 1, int((t - s['t']) * FPS + .5))]).convert('RGB')
    r = W / H; ih = im.height; iw = im.width; bh = min(ih, iw / r) / z; bw = bh * r
    x = min(max(cx * iw - bw / 2, 0), iw - bw); y = min(max(cy * ih - bh / 2, 0), ih - bh)
    im = im.resize((W, H), Image.BICUBIC, box=(x, y, x + bw, y + bh))
    fl = max(0, 1 - (t - s['t']) / .12) * s.get('flash', 0)
    return im, fl
yy = np.linspace(0, 1, H)[:, None, None]
SHADE = 1 - .38 * np.clip(1 - yy / .32, 0, 1) - .5 * np.clip((yy - .62) / .38, 0, 1)
RG = np.random.default_rng(3); GR = [RG.normal(0, 5, (H // 2, W // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[:, :, None] for _ in range(6)]
# --- subtítulos ---
WD = [[w['text'], w['start'], w['end']] if isinstance(w, dict) else list(w) for w in S['words']]; norm = lambda s: re.sub(r'[^\wáéíóúñü]', '', s.lower())
for a, b in S.get('say', []):
    q = [norm(x) for x in a.split()]; i = 0
    while i <= len(WD) - len(q):
        if [norm(w[0]) for w in WD[i:i + len(q)]] == q:
            m = re.search(r'[.,?!:]+$', WD[i + len(q) - 1][0]); WD[i:i + len(q)] = [[b + (m.group() if m else ''), WD[i][1], WD[i + len(q) - 1][2]]]
        i += 1
CH = [[]]
for w in WD:
    c = CH[-1]
    if c and (len(' '.join(x[0] for x in c)) + len(w[0]) > 19 or re.search(r'[.?!:,]$', c[-1][0]) or len(c) == 4): CH.append([]); c = CH[-1]
    c.append(w)
for a, b in zip(CH, CH[1:]):                                              # no terminar un grupo en palabra suelta (con, una, la...)
    while len(a) > 1 and len(norm(a[-1][0])) <= 3 and not re.search(r'[.?!:,]$|\d', a[-1][0]) and len(b) < 4 and len(' '.join(x[0] for x in b)) + len(a[-1][0]) < 24: b.insert(0, a.pop())
def text(d, xy, s, f, fill, anchor='mm', sw=0): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill='#000')
def shadow(L, blur=14, k=.9):
    a = L.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, int(v * 1.6 * k))); o = Image.new('RGBA', L.size, (0, 0, 0, 0)); o.putalpha(a); o.alpha_composite(L); return o
def caps(im, t):
    if any(a <= t < b for a, b in S.get('no_caps', [])): return
    c = [c for i, c in enumerate(CH) if c[0][1] - .03 <= t < (min(CH[i + 1][0][1] - .03, c[-1][2] + .6) if i + 1 < len(CH) else c[-1][2] + .6)]
    if not c: return
    c = c[-1]; clean = lambda s: re.sub(r'[.,:]+$', '', s).upper(); ws = [clean(x[0]) for x in c]; sz = 88; sp = 24
    while sum(F(sz).getlength(w) for w in ws) + sp * (len(ws) - 1) > 940: sz -= 3
    f = F(sz); tot = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1); x = W / 2 - tot / 2; y = S.get('cap_y', 1385)
    L = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L); act = max([i for i, w in enumerate(c) if w[1] - .03 <= t] or [0])
    for i, w in enumerate(ws):
        l = f.getlength(w)
        if i == act: d.rounded_rectangle([x - 14, 130 - sz * .56, x + l + 14, 130 + sz * .54], 20, fill=GOLD)
        text(d, (x + l / 2, 130), w, f, '#111' if i == act else '#FFF', sw=0 if i == act else 5); x += l + sp
    im.alpha_composite(shadow(L), (0, y - 130))
def big(im, t):
    for b in S.get('big', []):
        if not b['t'] <= t < b['t1']: continue
        k = 1 if b['t'] == 0 else ease((t - b['t']) / .22); al = min(1, (b['t1'] - t) / .12); L = Image.new('RGBA', (W, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L); y = 40
        for s, sz, col in b['lines']:
            while F(sz).getlength(s) > 960: sz -= 4
            text(d, (W / 2, y + sz * .5), s, F(sz), col, sw=4); y += sz * 1.02
        L = shadow(L, 26, .8)
        if k < 1: w = max(2, int(W * (1.35 - .35 * k))); h = int(900 * w / W); L = L.resize((w, h), Image.BICUBIC).crop(((w - W) // 2, 0, (w - W) // 2 + W, 900))
        a = min(1, k * 1.4) * al
        if a < 1: L.putalpha(L.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(L, (0, b.get('y', 250)))
def ROBOT(c=[]):
    if not c:
        i = Image.open(os.path.join('/home/claude', 'styles/robot_trust_gold.png')).convert('RGBA'); i = i.crop(i.getchannel('A').getbbox()); k = min(800 / i.height, 760 / i.width); c.append(i.resize((int(i.width * k), int(i.height * k)), Image.LANCZOS))
    return c[0]
def end(im, t):
    e = S.get('end')
    if not e or t < e['t']: return
    k = ease((t - e['t']) / .3); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); y = e.get('y', 1010)
    if e.get('robot'):
        rb = ROBOT(); L = Image.new('RGBA', (W, H), (6, 8, 14, 235)); g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([230, 260, 850, 1060], fill=(255, 200, 61, 95)); L.alpha_composite(g.filter(ImageFilter.GaussianBlur(120))); L.alpha_composite(rb, ((W - rb.width) // 2, 250)); d = ImageDraw.Draw(L)
        for s, z, yy_, c in [('ROBOT', 60, 1130, '#FFF'), ('TRUST GOLD', 130, 1225, '#FFF'), ('MR. Y', 130, 1355, GOLD), ('www.trustgoldmry.com', 52, 1580, '#FFF'), ('@forexmry', 44, 1645, '#FFF')]: text(d, (W / 2, yy_), s, F(z), c, sw=3)
        d.rounded_rectangle([W / 2 - 250, 1445, W / 2 + 250, 1535], 45, fill=GOLD); text(d, (W / 2, 1490), 'LINK EN BIO', F(50), '#111')
        if k < 1: L.putalpha(L.split()[3].point(lambda v: int(v * k)))
        im.alpha_composite(L); return
    sz = min([int(150 * 940 / max(940, F(150).getlength(s))) for s in e['lines']])
    for i, s in enumerate(e['lines']): text(d, (W / 2, y + i * sz * 1.08), s, F(sz), GOLD if i == len(e['lines']) - 1 else '#FFF', sw=4)
    y += len(e['lines']) * sz * 1.08 + 20; p = 1 + .03 * np.sin((t - e['t']) * 7); d.rounded_rectangle([W / 2 - 270 * p, y - 55 * p, W / 2 + 270 * p, y + 55 * p], 55, fill=GOLD); text(d, (W / 2, y), e.get('act', 'COMÉNTALO'), F(56), '#111')
    text(d, (W / 2, y + 110), '@forexmry', F(44), '#FFF', sw=3); L = shadow(L, 18, .8)
    if k < 1: L.putalpha(L.split()[3].point(lambda v: int(v * k)))
    im.alpha_composite(L)
def draw(i):
    t = i / FPS; im, fl = frame(t); a = np.asarray(im, np.float32) * SHADE + GR[i % 6]
    if fl: a = a + (255 - a) * fl
    e = S.get('end')
    if e and t >= e['t']: a = a * (1 - .62 * ease((t - e['t']) / .5) * np.clip((yy - .3) / .25, 0, 1))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); big(im, t); caps(im, t); end(im, t)
    if S.get('tag'): d = ImageDraw.Draw(im); d.text((W / 2, 150), S['tag'], font=F(26), fill=(255, 255, 255), anchor='mm', stroke_width=2, stroke_fill='#000')
    return im.convert('RGB')
if '--sheet' in sys.argv:
    T = [s['t'] + min(.5, (s['t1'] - s['t']) / 2) for s in SH]; T[0] = 0.0; c = 7; r = -(-len(T) // c); o = Image.new('RGB', (c * 288, r * 512))
    for j, t in enumerate(T): o.paste(draw(int(t * FPS)).resize((284, 505), Image.LANCZOS), (j % c * 288, j // c * 512))
    o.save(sys.argv[sys.argv.index('--sheet') + 1], quality=90)
    if OUT == '-': sys.exit()
v = f'{TMP}/v.mp4'; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
from multiprocessing import Pool
def raw(i): return draw(i).tobytes()
with Pool(max(1, (os.cpu_count() or 2))) as pool:
    for i, x in enumerate(pool.imap(raw, range(N), 4)): p.stdin.write(x)
p.stdin.close(); p.wait()
inp = ['-i', v, '-i', P(S['voice']), '-i', P(S['music'])]; fc = [f"[1:a]aresample=48000,volume=2dB,apad=whole_dur={S['dur']},asplit=2[vo][sc]", f"[2:a]aresample=48000,volume={S.get('music_db', -15)}dB,apad=whole_dur={S['dur']},afade=t=out:st={S['dur']-1}:d=1[mu]", '[mu][sc]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=300[md]']; mix = '[vo][md]'
for j, (f, t, db) in enumerate(S.get('sfx', [])): inp += ['-i', P(f)]; fc.append(f'[{j+3}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(t*1000)}:all=1[x{j}]'); mix += f'[x{j}]'
fc.append(f"{mix}amix=inputs={2+len(S.get('sfx', []))}:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(S['dur']), '-movflags', '+faststart', OUT], check=True); print('ok', OUT)
