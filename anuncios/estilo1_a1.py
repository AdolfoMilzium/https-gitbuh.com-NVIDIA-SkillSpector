# -*- coding: utf-8 -*-
"""Anuncio 1 - ESTILO 1: clips de stock de fondo + subtitulos dinamicos palabra por palabra (9:16)."""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../videos_ebook/codigo')
import lib
from lib import F, ramp, glow, mkpad, BG, WHITE, BLUE

VW, VH, FPS = 1080, 1920, 30
LEAD = 0.4
ACC = (143, 173, 255)          # azul del nivel 1
DUR = 19.57; TAIL = 0.9; TOTAL = LEAD + DUR + TAIL
OUT = HERE + '/salida'; TMP = HERE + ('/tmp3' if os.environ.get('IA') else '/tmp1'); os.makedirs(TMP, exist_ok=True)
ST = HERE + '/stock/'

# (archivo, inicio en la voz, fin en la voz, segundo de inicio del clip)
SEGS = [('phone', 0, 4.4, 0.0), ('laptop', 4.4, 8.8, 2.0), ('watch', 8.8, 13.3, 1.0), ('timelapse', 13.3, 16.6, 3.0)]
CTA_AT = 16.6
IA = bool(os.environ.get('IA'))
if IA:
    SEGS = [('ia1', 0, 4.4, 0.0), ('ia2', 4.4, 8.8, 0.0), ('ia3', 8.8, 13.3, 0.0), ('ia4', 13.3, 16.6, 0.0)]

# subtitulos: (inicio, fin, texto, [palabras resaltadas])
CAPS = [
 (0.00, 1.04, 'SI LLEVAS MESES', ['MESES']), (1.12, 2.20, 'CON UNA IDEA GUARDADA', ['IDEA', 'GUARDADA']),
 (2.24, 3.30, 'EN EL CELULAR', []), (3.44, 4.30, 'ESTO ES PARA TI', ['TI']),
 (4.48, 5.60, 'SABES HACER ALGO', ['ALGO']), (5.76, 6.70, 'LO EXPLICAS', []), (6.88, 7.70, 'LO ORGANIZAS', []), (7.84, 8.70, 'LO RESUELVES', ['RESUELVES']),
 (8.80, 10.10, 'Y CADA VEZ QUE PIENSAS', []), (10.16, 11.10, 'EN VENDERLO EN LÍNEA', []), (11.20, 11.95, 'TE DICES:', []), (12.08, 13.20, '"YA VERÉ CÓMO"', ['"YA', 'VERÉ', 'CÓMO"']),
 (13.36, 14.95, 'ESE "YA VERÉ" ES EL QUE', ['"YA', 'VERÉ"']), (15.00, 16.55, 'SE COME LOS MESES', ['COME', 'MESES']),
]
if IA:
    CAPS = [
     (0.00, 2.20, 'Si llevas meses con una idea guardada', ['idea', 'guardada']), (2.24, 4.30, 'en el celular, esto es para ti.', []),
     (4.48, 5.70, 'Sabes hacer algo.', ['algo.']), (5.76, 8.70, 'Lo explicas. Lo organizas. Lo resuelves.', ['resuelves.']),
     (8.80, 11.10, 'Y cada vez que piensas en venderlo en línea,', []), (11.20, 13.20, 'te dices: "ya veré cómo".', ['"ya', 'veré', 'cómo".']),
     (13.36, 15.00, 'Ese "ya veré" es el que', []), (15.00, 16.55, 'se come los meses.', ['come', 'los', 'meses.']),
    ]
CF = F('Lato-Black.ttf', 118); CFS = F('Caladea-Bold.ttf', 88)
OUTLINE = 9

def build_bg():
    parts = []
    for i, (n, a, b, ss) in enumerate(SEGS):
        s0 = 0 if i == 0 else a + LEAD; s1 = b + LEAD if i < len(SEGS) - 1 else CTA_AT + LEAD
        if i == len(SEGS) - 1: s1 = CTA_AT + LEAD
        d = s1 - s0; p = '%s/seg%d.mp4' % (TMP, i)
        vf = ('scale=-2:1920,crop=1080:1920,eq=brightness=-0.12:saturation=1.1:contrast=1.05,'
              'colorbalance=bs=.08:bm=.04,fps=30,format=yuv420p')
        subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(ss), '-stream_loop', '-1', '-i', ST + n + '.mp4', '-t', '%.3f' % d, '-an', '-vf', vf,
                               '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', p])
        parts.append(p)
    lst = TMP + '/l.txt'; open(lst, 'w').write(''.join("file '%s'\n" % p for p in parts))
    out = TMP + '/bg.mp4'
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out]); return out

# ---- capa de brillo / vineta (para que el texto se lea siempre)
_yy, _xx = np.mgrid[0:VH, 0:VW]
_vig = (0.50 + 0.50 * np.clip(1 - (np.hypot((_xx - VW / 2) / (VW * .75), (_yy - VH * .5) / (VH * .62))), 0, 1)).astype('float32')[..., None]
_grad = np.clip((_yy - VH * .45) / (VH * .5), 0, 1).astype('float32')[..., None] * .35   # oscurece abajo

_cache = {}
def cap_sprite(text, hl, scale_font=None):
    scale_font = scale_font or (CFS if IA else CF)
    k = (text, tuple(hl))
    if k in _cache: return _cache[k]
    words = text.split(); sp = scale_font.getlength(' '); maxw = VW - 2 * 70
    lines = []; cur = []; wd = 0
    for w in words:
        l = scale_font.getlength(w)
        if cur and wd + sp + l > maxw: lines.append(cur); cur = []; wd = 0
        wd += (sp if cur else 0) + l; cur.append((w, l))
    lines.append(cur)
    lh = int(scale_font.size * 1.12); H = lh * len(lines) + 40
    im = Image.new('RGBA', (VW, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for li, ln in enumerate(lines):
        tw = sum(l for _, l in ln) + sp * (len(ln) - 1); x = (VW - tw) / 2; y = 10 + li * lh
        for w, l in ln:
            col = ACC if w in hl else (255, 255, 255)
            if w in hl and not IA:
                d.rounded_rectangle([x - 14, y + 8, x + l + 14, y + lh - 6], 22, fill=(17, 20, 28, 235))
            d.text((x, y), w, font=scale_font, fill=col + (255,), stroke_width=(5 if IA else (OUTLINE if w not in hl else 0)), stroke_fill=(10, 12, 18, 255))
            x += l + sp
    _cache[k] = im; return im

def pop(t):   # escala con rebote al aparecer
    a = max(0.0, min(1.0, t / 0.16)); return 0.78 + 0.22 * a + 0.07 * np.sin(a * np.pi) * (1 - a * .0)

def brand_bg(t):
    f = lib.bg.resize((VW, VH)) if False else None
    return None

dots = Image.new('RGB', (VW, VH), BG); _d = ImageDraw.Draw(dots)
for x in range(60, VW, 60):
    for y in range(60, VH, 60): _d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=(52, 56, 64))
HANDLE = lib.sprite_text('Adolfo Milano  ·  @ad0milano  ·  @adomilano', F('Lato-Regular.ttf', 28), (190, 196, 208))
BIGF = F('Caladea-Bold.ttf', 100); BTN = F('Lato-Black.ttf', 48)

def paste(f, sp, x, y, a=1.0, scale=1.0):
    if a <= .01: return
    if scale != 1.0: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.LANCZOS)
    if a < .999: sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v: int(v * a)))
    f.paste(sp, (int(x), int(y)), sp)

def cta_scene(t):
    f = dots.copy(); g = glow(700, ACC, 42); paste(f, g, VW / 2 - 700 + 100 * np.sin(t * .5), 700)
    words = [('SÍGUEME', 1), ('Esta semana te muestro', 0), ('cómo salir de ahí.', 2)]
    y = 640
    for txt, mode in words:
        if mode == 1: font = F('Lato-Black.ttf', 130)
        else: font = F('Caladea-Bold.ttf', 84)
        col = ACC if mode in (1, 2) else (244, 245, 247)
        sp_ = lib.sprite_text(txt, font, col); a = ramp(t, .15 * y / 640 - .1 + (y - 640) / 900, .5)
        paste(f, sp_, (VW - sp_.width) / 2, y + (1 - a) * 24, a); y += int(font.size * 1.3)
    a = ramp(t, 1.0, .5); txt = '@ad0milano  ·  @adomilano'; wd = int(BTN.getlength(txt)) + 90
    im = Image.new('RGBA', (wd, 118), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, wd - 1, 117], 59, fill=ACC + (255,)); dr.text((wd / 2, 61), txt, font=BTN, fill=(21, 23, 28, 255), anchor='mm')
    pulse = 1 + .018 * np.sin(t * 5); paste(f, im, (VW - wd * pulse) / 2, y + 40 + (1 - a) * 30, a, pulse)
    return f

def render():
    bgv = build_bg(); tmp = OUT + '/Anuncio1_Estilo%d.silent.mp4' % (3 if IA else 1) + ''; n = int(round(TOTAL * FPS))
    rd = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', bgv, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    wr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (VW, VH), '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    fsz = VW * VH * 3; cta_t0 = CTA_AT + LEAD; last = None
    for k in range(n):
        t = k / FPS; tt = t - LEAD
        raw = rd.stdout.read(fsz)
        if t >= cta_t0 or len(raw) < fsz:
            f = cta_scene(t - cta_t0)
            # corte a fundido
            if t - cta_t0 < .25 and len(raw) == fsz:
                v = Image.frombytes('RGB', (VW, VH), raw); f = Image.blend(v, f, (t - cta_t0) / .25)
        else:
            v = Image.frombytes('RGB', (VW, VH), raw)
            # zoom de impacto al cambiar subtitulo + zoom lento
            cur = None
            for c in CAPS:
                if c[0] <= tt < c[1] + .08: cur = c
            z = 1.0 + .0035 * t
            if cur and not IA: z += .055 * max(0, 1 - (tt - cur[0]) / .22)
            if z > 1.001:
                w2, h2 = VW / z, VH / z; v = v.crop((int((VW - w2) / 2), int((VH - h2) / 2), int((VW + w2) / 2), int((VH + h2) / 2))).resize((VW, VH), Image.BILINEAR)
            a = np.asarray(v).astype('float32') * _vig * (1 - _grad)
            f = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
            if cur:
                sp = cap_sprite(cur[2], cur[3]); s = 1.0 if IA else pop(tt - cur[0])
                if tt > cur[1]: pass
                paste(f, sp, (VW - sp.width * s) / 2, (1330 if IA else 1010) - sp.height * s / 2, (min(1, (tt - cur[0]) / .35) if IA else 1.0), s)
            # barra de progreso fina arriba
            ImageDraw.Draw(f).rectangle([0, 0, int(VW * max(0.001, min(1, tt / DUR))), 8], fill=ACC)
        g = max(0, min(1, t / .3, (TOTAL - t) / .45))
        if g < 1: f = Image.blend(Image.new('RGB', (VW, VH), BG), f, g)
        wr.stdin.write(f.tobytes())
    wr.stdin.close(); assert wr.wait() == 0; rd.stdout.close(); rd.wait()
    pad = TMP + '/pad.wav'; mkpad(pad, TOTAL); ms = int(LEAD * 1000); out = OUT + ('/Anuncio1_Estilo3_EscenasIA.mp4' if IA else '/Anuncio1_Estilo1_ClipsDinamicos.mp4')
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', pad, '-i', HERE + '/voz/n1.mp3', '-filter_complex',
        '[1:a]volume=0.38[m];[2:a]adelay=%d|%d,volume=1.5[v];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=disabled[a]' % (ms, ms),
        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    os.remove(tmp); print('ok', out)

if __name__ == '__main__': render()
