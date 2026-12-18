# -*- coding: utf-8 -*-
"""Anuncios 1-5 (voz Adolfo Premiun, estilo 1: clips de stock + subtitulos dinamicos). Uso: python3 estilo1.py N"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../videos_ebook/codigo')
import lib
from lib import F, ramp, glow, mkpad, BG, WHITE, BLUE

VW, VH, FPS = 1080, 1920, 30
LEAD = 0.4; IA = False
N = int(sys.argv[1])
OUT = HERE + '/salida'; TMP = HERE + '/tmpA%d' % N; os.makedirs(TMP, exist_ok=True)
ST = HERE + '/stock/'
BLUEc=(143,173,255); TEAL=(110,214,200); VIOLET=(185,150,255); GOLD=(212,175,55); CORAL=(255,140,120)
CTA_BTN = 'Enlace en mi perfil'
SPECS = {
1: dict(name='Anuncio1_Inconsciente', acc=BLUEc, cta=17.28-0.68, segs=[('phone',0,4.5,0),('laptop',4.5,8.9,2),('watch',8.9,13.3,1),('timelapse',13.3,16.6,3)],
  cta_lines=[('SÍGUEME',1),('Esta semana te muestro',0),('cómo salir de ahí.',2)], btn='@ad0milano  ·  @adomilano',
  caps=[(0.15,1.1,'SI LLEVAS MESES',['MESES']),(1.12,2.2,'CON UNA IDEA GUARDADA',['IDEA','GUARDADA']),(2.16,3.1,'EN EL CELULAR',[]),(3.2,4.5,'ESTO ES PARA TI',['TI']),
  (4.56,5.78,'SABES HACER ALGO',['ALGO']),(5.8,6.74,'LO EXPLICAS',[]),(6.76,7.7,'LO ORGANIZAS',[]),(7.72,8.85,'LO RESUELVES',['RESUELVES']),
  (8.88,10.1,'Y CADA VEZ QUE PIENSAS',[]),(10.1,11.0,'EN VENDERLO EN LÍNEA',[]),(11.04,12.05,'TE DICES:',[]),(12.08,13.3,'"YA VERÉ CÓMO"',['"YA','VERÉ','CÓMO"']),
  (13.32,15.0,'ESE "YA VERÉ" ES EL QUE',['"YA','VERÉ"']),(15.04,16.58,'SE COME LOS MESES',['COME','MESES'])]),
2: dict(name='Anuncio2_Problema', acc=TEAL, cta=20.3, segs=[('notebook',0,5.8,0),('sched',5.8,10,0),('laptopnotes',10,16.5,2),('typing',16.5,20.3,0)],
  cta_lines=[('TEST GRATIS',1),('2 minutos',0),('Descubre tu primer paso',2)], btn=CTA_BTN,
  caps=[(0.15,1.0,'NO AVANZAS',['AVANZAS']),(1.0,2.2,'CON TU PRODUCTO DIGITAL',['DIGITAL']),(2.28,3.95,'PORQUE EMPIEZAS POR EL FINAL',['FINAL']),(4.0,5.75,'ELIGES EL FORMATO PRIMERO',['FORMATO']),
  (5.8,8.28,'¿EBOOK, CURSO O PLANTILLA?',[]),(8.29,9.94,'PERO LO PRIMERO ES ELEGIR',[]),(9.95,12.34,'EL PROBLEMA QUE VALE LA PENA RESOLVER',['PROBLEMA']),
  (12.36,14.0,'CUANDO ELIGES BIEN EL PROBLEMA',['BIEN']),(14.08,16.5,'EL FORMATO CASI SE DECIDE SOLO',['SOLO']),(16.56,18.35,'HAZ EL TEST GRATIS',['TEST','GRATIS']),(18.4,20.3,'DESCUBRE TU PRIMER PASO',['PASO'])]),
3: dict(name='Anuncio3_Solucion', acc=VIOLET, cta=31.55, segs=[('laptopnotes',0,5.2,0),('hands',5.2,11.4,0),('sched',11.4,18.6,0),('diary',18.6,24.3,0),('calendar',24.3,28.4,0),('homeoffice',28.4,31.55,0)],
  cta_lines=[('TEST GRATIS',1),('Descubre en cuál',0),('paso estás',2)], btn=CTA_BTN,
  caps=[(0.29,2.5,'CREAR TU PRIMER PRODUCTO DIGITAL CON IA',['IA']),(2.64,5.2,'NO ES PEDIRLE A LA IA QUE LO HAGA TODO',['TODO']),(5.24,7.4,'SI LE DICES: "CRÉAME UN PRODUCTO"',['"CRÉAME','PRODUCTO"']),
  (7.44,9.1,'TE DA ALGO GENÉRICO',['GENÉRICO']),(9.2,11.4,'FUNCIONA CUANDO SIGUES UN ORDEN',['ORDEN']),(11.44,13.6,'UNO: ELIGE EL PROBLEMA',['UNO:']),(13.72,16.4,'DOS: CREA EL CONTENIDO CON IA',['DOS:']),
  (16.43,18.6,'TRES: DISEÑA LA PORTADA',['TRES:']),(18.64,21.7,'CUATRO: PUBLICA Y HAZ TU COMPRA DE PRUEBA',['CUATRO:']),(21.76,24.3,'CINCO: GRÁBATE TU PRIMER REEL',['CINCO:']),
  (24.32,28.4,'LA IA ACELERA CADA PASO, PERO EL ORDEN LO PONES TÚ',['ORDEN','TÚ']),(28.44,31.55,'HAZ EL TEST GRATIS Y DESCUBRE EN CUÁL PASO ESTÁS',['TEST'])]),
4: dict(name='Anuncio4_Producto', acc=GOLD, cta=20.85, segs=[('sketch',0,4.66,0),('laptopnotes',4.66,9.75,2),('homeoffice',9.75,16.4,0),('laptop',16.4,20.85,1)],
  cta_lines=[('TEST GRATIS',1),('Y luego decides',0),('la guía · USD 27',2)], btn=CTA_BTN,
  caps=[(0.3,1.85,'ESTO ES LO QUE RECIBES CON LA GUÍA',['GUÍA']),(1.9,4.66,'TU PRIMER PRODUCTO DIGITAL CON IA',['IA']),(4.69,7.9,'61 PÁGINAS CON LA RUTA EN 5 PASOS',['61','5']),
  (7.92,9.72,'6 VIDEOS EXPLICATIVOS',['6']),(9.8,13.25,'PLAN DE 30 DÍAS PARA SABER QUÉ HACER CADA SEMANA',['30']),(13.3,16.35,'ENTRADA AL WORKSHOP EN VIVO DEL SÁBADO 2 DE ENERO',['WORKSHOP','2']),
  (16.4,18.42,'TODO POR USD 27',['USD','27']),(18.43,20.85,'¿DUDAS? HAZ PRIMERO EL TEST GRATIS',['TEST'])],
  clic=dict(cta=19.4, tail=(18.43,19.35,'¿DUDAS?',[]))),
5: dict(name='Anuncio5_Decision', acc=CORAL, cta=17.5, segs=[('conf',0,4.6,0),('laptop',4.6,8.45,1),('typing',8.45,14.55,0),('watch',14.55,17.5,0)],
  cta_lines=[('WORKSHOP',1),('en vivo · Sáb 2 ene',0),('Zoom · hora de Colombia',2)], btn=CTA_BTN,
  caps=[(0.1,1.75,'EL SÁBADO 2 DE ENERO',['2','ENERO']),(1.8,2.78,'WORKSHOP EN VIVO',['WORKSHOP','VIVO']),(2.8,4.6,'POR ZOOM, HORA DE COLOMBIA',['ZOOM,']),
  (4.7,8.4,'10 A 12 DE LA MAÑANA Y DE 1 A 2 DE LA TARDE',['10','12']),(8.45,11.5,'ES PRÁCTICO: TRABAJAMOS TU PRODUCTO EN CLASE',['PRÁCTICO:']),
  (11.55,14.55,'ENTRADA INCLUIDA CON LA GUÍA DE USD 27',['INCLUIDA','27']),(14.56,17.5,'AL COMPRAR, RECIBES ACCESO AL GRUPO DE WHATSAPP',['WHATSAPP'])]),
}
S = SPECS[N]; ACC = S['acc']; CAPS = S['caps']; SEGS = S['segs']; CTA_AT = S['cta']
CLIC = N > 1 and not os.environ.get('NOCLIC')
VOICE = HERE + '/voz/a%d%s.mp3' % (N, 'c' if CLIC else '')
if CLIC and 'clic' in S: CAPS = CAPS[:-1] + [S['clic']['tail']]; CTA_AT = S['clic']['cta']; S['segs'][-1] = S['segs'][-1]
if CLIC: S['btn'] = 'Haz clic ahora' if N == 5 else 'Haz el test ahora'
DUR = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VOICE]))
TAIL = 0.9 + (2.4 if (N in (4, 5) and not CLIC) else 0); TOTAL = LEAD + DUR + TAIL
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
    words = S['cta_lines']
    y = 640
    for txt, mode in words:
        if mode == 1: font = F('Lato-Black.ttf', 130)
        else: font = F('Caladea-Bold.ttf', 84)
        col = ACC if mode in (1, 2) else (244, 245, 247)
        sp_ = lib.sprite_text(txt, font, col); a = ramp(t, .15 * y / 640 - .1 + (y - 640) / 900, .5)
        paste(f, sp_, (VW - sp_.width) / 2, y + (1 - a) * 24, a); y += int(font.size * 1.3)
    a = ramp(t, 1.0, .5); txt = S['btn']; wd = int(BTN.getlength(txt)) + 90
    im = Image.new('RGBA', (wd, 118), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, wd - 1, 117], 59, fill=ACC + (255,)); dr.text((wd / 2, 61), txt, font=BTN, fill=(21, 23, 28, 255), anchor='mm')
    pulse = 1 + .018 * np.sin(t * 5); paste(f, im, (VW - wd * pulse) / 2, y + 40 + (1 - a) * 30, a, pulse)
    return f

def render():
    bgv = build_bg(); tmp = TMP + '/silent.mp4'; n = int(round(TOTAL * FPS))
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
    pad = TMP + '/pad.wav'; mkpad(pad, TOTAL); ms = int(LEAD * 1000); out = OUT + '/%s_VozAdolfo%s.mp4' % (S['name'], '_Clic' if CLIC else '')
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', pad, '-i', VOICE, '-filter_complex',
        '[1:a]volume=0.38[m];[2:a]adelay=%d|%d,volume=1.5[v];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=disabled[a]' % (ms, ms),
        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    import shutil; shutil.rmtree(TMP); print('ok', out)

if __name__ == '__main__': render()
