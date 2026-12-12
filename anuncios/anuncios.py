# -*- coding: utf-8 -*-
"""5 anuncios verticales 9:16 (1080x1920) - uno por nivel de conciencia.
Uso: python3 anuncios.py [1..5|all]   (PREVIEW=1 guarda cuadros de prueba en vez de renderizar)"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../videos_ebook/codigo')
import lib
from lib import F, ramp, ease, glow, icon, mkpad, BG, WHITE, GRAY, DIM, GOLD, GOLDH, TEAL, BLUE, CORAL, VIOLET, CARD

VW, VH, FPS = 1080, 1920, 30
LEAD, TAIL = 0.4, 0.9
MX = 90                      # margen lateral (zona segura de Reels/TikTok)
URL = 'tuprimerproductodigital.com'

HF = F('Caladea-Bold.ttf', 96); HF2 = F('Caladea-Bold.ttf', 84); SUBF = F('Lato-Bold.ttf', 50)
BIG = F('Caladea-Bold.ttf', 330); LBL = F('Lato-Bold.ttf', 62); SM = F('Lato-Regular.ttf', 34)
STEPF = F('Caladea-Bold.ttf', 66); NUMF = F('Lato-Black.ttf', 48); BTN = F('Lato-Black.ttf', 44)
KICKF = F('Lato-Bold.ttf', 30)

# ---------- fondo
bgimg = Image.new('RGB', (VW, VH), BG); _d = ImageDraw.Draw(bgimg)
for x in range(60, VW, 60):
    for y in range(60, VH, 60): _d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=(52, 56, 64))
HANDLE = lib.sprite_text('Adolfo Milano  ·  @ad0milano  ·  @adomilano', F('Lato-Regular.ttf', 28), DIM)

def paste(f, sp, x, y, a=1.0, scale=1.0):
    if a <= .01: return
    if scale != 1.0: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.LANCZOS)
    if a < .999:
        sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v: int(v * a)))
    f.paste(sp, (int(x), int(y)), sp)

_wc = {}
def wsprite(word, font, col):
    k = (word, id(font), col)
    if k not in _wc: _wc[k] = lib.sprite_text(word, font, col)
    return _wc[k]

def layout(text, font, accent, maxw=VW - 2 * MX):
    """'*dorado*' marca palabras resaltadas. Devuelve lineas de [(palabra, color)]."""
    toks = []; on = False
    for i, seg in enumerate(text.split('*')):
        for w in seg.split(): toks.append((w, accent if on else WHITE))
        on = not on if i < len(text.split('*')) - 1 else on
    # (el toggle se hace por segmento)
    toks = []; on = False
    for seg in text.split('*'):
        for w in seg.split(): toks.append((w, accent if on else WHITE))
        on = not on
    lines = []; cur = []; wd = 0; sp = font.getlength(' ')
    for w, c in toks:
        l = font.getlength(w)
        if cur and wd + sp + l > maxw: lines.append(cur); cur = []; wd = 0
        wd += (sp if cur else 0) + l; cur.append((w, c, l))
    if cur: lines.append(cur)
    return lines

def draw_words(f, text, font, accent, t, y0, span, lead=1.22, center=True, maxw=VW - 2 * MX):
    lines = layout(text, font, accent, maxw); lh = int(font.size * lead); sp = font.getlength(' ')
    tot = sum(len(l) for l in lines); n = 0
    for li, ln in enumerate(lines):
        wd = sum(w[2] for w in ln) + sp * (len(ln) - 1)
        x = (VW - wd) / 2 if center else MX; y = y0 + li * lh
        for w, c, l in ln:
            a = ramp(t, span * n / max(1, tot), .28)
            paste(f, wsprite(w, font, c), x, y + (1 - a) * 22, a); x += l + sp; n += 1
    return len(lines) * lh

def block_h(text, font, lead=1.22, maxw=VW - 2 * MX):
    return len(layout(text, font, GOLD, maxw)) * int(font.size * lead)

# ---------- tipos de escena
def b_text(f, b, t, d, acc):
    h = block_h(b['t'], HF); ic = b.get('ic'); ih = 330 if ic else 0
    top = 800 - (h + ih) / 2 + (0)
    if ic:
        a = ramp(t, 0, .5); paste(f, glow(300, acc, 60), VW / 2 - 300, top - 60, a)
        paste(f, icon(ic, 260), VW / 2 - 130, top + (1 - a) * 30, a, .9 + .1 * a)
    draw_words(f, b['t'], HF, acc, t, top + ih, min(d * .62, 2.2))

def b_stat(f, b, t, d, acc):
    big = lib.sprite_text(b['big'], BIG, acc); lab = b['lab']
    a = ramp(t, 0, .5); lh = block_h(lab, LBL, maxw=VW - 2 * MX)
    top = 800 - (big.height + lh) / 2
    paste(f, glow(520, acc, 55), VW / 2 - 520, top - 120, a)
    paste(f, big, (VW - big.width) / 2, top + (1 - a) * 40, a, .92 + .08 * a)
    draw_words(f, lab, LBL, acc, t - .25, top + big.height + 10, min(d * .5, 1.4), lead=1.25)

def b_steps(f, b, t, d, acc, k):
    ttl = lib.sprite_text('Tu ruta en 5 pasos', F('Lato-Bold.ttf', 46), DIM)
    paste(f, ttl, (VW - ttl.width) / 2, 430, 1)
    items = b['items']
    for i, it in enumerate(items[:k + 1]):
        y = 560 + i * 170; cur = (i == k); a = ramp(t, 0, .45) if cur else 1
        col = acc if cur else (170, 176, 188)
        im = Image.new('RGBA', (VW - 2 * MX, 130), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([0, 0, im.width - 1, 129], 24, fill=(CARD + (255,)) if cur else (40, 44, 51, 255), outline=col + (255,), width=3 if cur else 2)
        dr.ellipse([22, 25, 102, 105], fill=col + (255,)); dr.text((62, 66), str(i + 1), font=NUMF, fill=(21, 23, 28, 255), anchor='mm')
        fs=STEPF
        while fs.getlength(it) > im.width - 165: fs = F('Caladea-Bold.ttf', fs.size - 2)
        dr.text((135, 64), it, font=fs, fill=(WHITE if cur else (190, 196, 208)) + (255,), anchor='lm')
        paste(f, im, MX + (1 - a) * 60, y, a)

def b_cta(f, b, t, d, acc):
    h = block_h(b['t'], HF); top = 640 - h / 2
    draw_words(f, b['t'], HF, acc, t, top, min(d * .5, 1.6))
    a = ramp(t, 1.0, .5); txt = b['btn']; wd = int(BTN.getlength(txt)) + 90
    im = Image.new('RGBA', (wd, 120), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, wd - 1, 119], 60, fill=acc + (255,)); dr.text((wd / 2, 62), txt, font=BTN, fill=(21, 23, 28, 255), anchor='mm')
    y = top + h + 70; paste(f, glow(380, acc, 50), VW / 2 - 380, y - 270, a)
    pulse = 1 + .018 * np.sin(t * 5)
    paste(f, im, (VW - wd * pulse) / 2, y + (1 - a) * 30, a, pulse)
    if b.get('sub'):
        s = lib.sprite_text(b['sub'], F('Lato-Bold.ttf', 44), GRAY); paste(f, s, (VW - s.width) / 2, y + 170, ramp(t, 1.5, .5))

KIND = {'text': b_text, 'stat': b_stat, 'cta': b_cta}

def frame_at(v, t):
    f = bgimg.copy(); acc = v['acc']
    g = glow(700, acc, 38); paste(f, g, VW / 2 - 700 + 120 * np.sin(t * .5), 700 + 80 * np.cos(t * .4))
    tt = t - LEAD; beats = v['beats']; cur = None
    for i, b in enumerate(beats):
        if tt >= b['s'] - .02 and (i == len(beats) - 1 or tt < beats[i + 1]['s'] - .02): cur = i
    if cur is not None:
        b = beats[cur]; end = beats[cur + 1]['s'] if cur + 1 < len(beats) else v['dur'] + TAIL
        lt = tt - b['s']; d = end - b['s']
        if b['k'] == 'steps': b_steps(f, b, lt, d, acc, b['i'])
        else: KIND[b['k']](f, b, lt, d, acc)
    # pie fijo
    paste(f, HANDLE, (VW - HANDLE.width) / 2, 1500, .8)
    # fundido de entrada/salida
    total = LEAD + v['dur'] + TAIL; g = max(0, min(1, t / .35, (total - t) / .45))
    if g < 1: f = Image.blend(bgimg, f, g)
    return f

def render(v, out, preview=False):
    total = LEAD + v['dur'] + TAIL
    if preview:
        for j, frac in enumerate((.12, .3, .5, .7, .9, .985)):
            frame_at(v, total * frac).resize((540, 960), Image.LANCZOS).save('%s/pv_%s_%d.png' % (os.path.dirname(out), v['id'], j))
        return
    tmp = out + '.silent.mp4'; n = int(round(total * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (VW, VH), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(frame_at(v, k / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    pad = out + '.pad.wav'; mkpad(pad, total)
    ms = int(LEAD * 1000)
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', pad, '-i', v['voz'], '-filter_complex',
        '[1:a]volume=0.42[m];[2:a]adelay=%d|%d,volume=1.5[v];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=disabled[a]' % (ms, ms),
        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    os.remove(tmp); os.remove(pad)

# ---------- guiones (tiempos = inicio de cada frase en la voz, segun marcas de palabra de ElevenLabs)
V = {}
V[1] = dict(id='n1_inconsciente', name='Anuncio1_Inconsciente', acc=BLUE, voz=HERE + '/voz/n1.mp3', dur=19.57, beats=[
    dict(k='text', s=0,     ic='phone', t='Si llevas meses con una *idea guardada* en el celular, esto es para ti.'),
    dict(k='text', s=4.48,  t='Sabes *hacer algo.*'),
    dict(k='text', s=5.76,  t='Lo explicas.\nLo organizas.\nLo *resuelves.*'.replace('\n', ' ')),
    dict(k='text', s=8.8,   ic='bulb', t='Y cada vez que piensas en venderlo en línea, te dices: *"ya veré cómo".*'),
    dict(k='text', s=13.36, t='Ese "ya veré" es el que se *come los meses.*'),
    dict(k='cta',  s=16.64, t='Sígueme: esta semana te muestro cómo *salir de ahí.*', btn='@ad0milano  ·  @adomilano')])
V[2] = dict(id='n2_problema', name='Anuncio2_Problema', acc=TEAL, voz=HERE + '/voz/n2.mp3', dur=20.11, beats=[
    dict(k='text', s=0,     ic='target', t='No avanzas con tu producto digital porque *empiezas por el final.*'),
    dict(k='text', s=3.76,  t='Eliges el *formato* primero: ¿ebook, curso o plantilla?'),
    dict(k='text', s=7.76,  ic='bulb', t='Pero lo primero es elegir el *problema* que vale la pena resolver.'),
    dict(k='text', s=11.68, t='Cuando eliges bien el problema, el formato *casi se decide solo.*'),
    dict(k='cta',  s=15.6,  t='Haz el *test gratis* de 2 minutos y descubre tu primer paso.', btn=URL, sub='Enlace en mi perfil')])
STEPS = ['Elige el problema', 'Crea el contenido con IA', 'Diseña la portada', 'Publica y compra de prueba', 'Graba tu primer Reel']
V[3] = dict(id='n3_solucion', name='Anuncio3_Solucion', acc=VIOLET, voz=HERE + '/voz/n3.mp3', dur=30.2, beats=[
    dict(k='text', s=0,     ic='brush', t='Crear tu primer producto digital con IA *no es pedirle a la IA que lo haga todo.*'),
    dict(k='text', s=4.72,  t='Si le dices *"créame un producto",* te da algo genérico.'),
    dict(k='text', s=8.32,  t='Funciona cuando *sigues un orden.*'),
    dict(k='steps', s=10.48, i=0, items=STEPS), dict(k='steps', s=12.56, i=1, items=STEPS), dict(k='steps', s=15.23, i=2, items=STEPS),
    dict(k='steps', s=17.24, i=3, items=STEPS), dict(k='steps', s=20.12, i=4, items=STEPS),
    dict(k='text', s=22.56, t='La IA acelera cada paso, pero *el orden lo pones tú.*'),
    dict(k='cta',  s=26.16, t='Haz el *test gratis* y descubre en cuál paso estás.', btn=URL, sub='Enlace en mi perfil')])
V[4] = dict(id='n4_producto', name='Anuncio4_Producto', acc=GOLD, voz=HERE + '/voz/n4.mp3', dur=22.36, beats=[
    dict(k='text', s=0,     ic='doc', t='Esto es lo que recibes con la guía *"Tu primer producto digital con IA".*'),
    dict(k='stat', s=4.8,   big='61', lab='páginas con la ruta en *5 pasos*'),
    dict(k='stat', s=7.84,  big='6', lab='videos *explicativos*'),
    dict(k='stat', s=9.68,  big='30', lab='días: un plan para saber *qué hacer cada semana*'),
    dict(k='text', s=13.24, ic='star', t='Entrada al *Workshop en vivo* del 26 de diciembre.'),
    dict(k='stat', s=16.6,  big='USD 27', lab='*Todo* en un solo pago'),
    dict(k='cta',  s=18.7,  t='¿Dudas? Haz primero el *test gratis.*', btn=URL, sub='Enlace en mi perfil')])
V[5] = dict(id='n5_decision', name='Anuncio5_Decision', acc=CORAL, voz=HERE + '/voz/n5.mp3', dur=20.27, beats=[
    dict(k='stat', s=0,     big='26 DIC', lab='Sábado · *Workshop en vivo*'),
    dict(k='text', s=3.88,  ic='phone', t='Por *Zoom,* hora de Colombia: 10:00 a. m. a 12:00 m. y 1:00 a 2:00 p. m.'),
    dict(k='text', s=9.32,  t='Es *práctico:* trabajamos tu producto durante la clase.'),
    dict(k='text', s=12.44, ic='check', t='Entrada *incluida* con la guía de *USD 27.*'),
    dict(k='text', s=15.6,  t='Al comprar, recibes el acceso al *grupo de WhatsApp.*'),
    dict(k='cta',  s=18.44, t='Entra desde el *enlace de mi perfil.*', btn=URL)])

if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 'all'
    ids = [1, 2, 3, 4, 5] if arg == 'all' else [int(arg)]
    out = HERE + '/salida'; os.makedirs(out, exist_ok=True)
    for i in ids:
        v = V[i]; render(v, '%s/%s.mp4' % (out, v['name']), preview=bool(os.environ.get('PREVIEW'))); print('ok', v['name'])
