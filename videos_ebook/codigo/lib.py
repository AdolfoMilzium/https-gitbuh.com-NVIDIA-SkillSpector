# -*- coding: utf-8 -*-
"""Motor comun de los videos explicativos (estilo del video 0). PIL + numpy + ffmpeg, 1920x1080 @ 30 fps."""
import os, sys, math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
BASE = os.path.dirname(os.path.abspath(__file__))
FD = BASE + '/fuentes/'
ID = BASE + '/iconos/'
LEAD, TAIL = 0.5, 0.9          # aire antes / despues de cada frase (s)
HANDLES = 'Adolfo Milano  ·  @ad0milano  ·  @adomilano'

def F(n, s): return ImageFont.truetype(FD + n, s)

BG = (34, 37, 43); WHITE = (244, 245, 247); GRAY = (197, 203, 214); DIM = (142, 150, 166)
GOLD = (212, 175, 55); GOLDH = (245, 203, 92); TEAL = (61, 214, 190); BLUE = (143, 173, 255)
CORAL = (255, 130, 114); VIOLET = (179, 155, 255); CARD = (46, 50, 58)
ACC = [GOLD, TEAL, BLUE, CORAL, VIOLET]

def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ramp(t, a, d): return ease((t - a) / d)

OV = []   # textos que se salen de pantalla

bg = Image.new('RGB', (W, H), BG); _d = ImageDraw.Draw(bg)
for x in range(60, W, 60):
    for y in range(60, H, 60): _d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=(52, 56, 64))

def sprite_text(txt, font, col, maxw=None, lead=1.25, align='left'):
    lines = []
    if maxw:
        cur = ''
        for w_ in txt.split():
            t = (cur + ' ' + w_).strip()
            if font.getlength(t) <= maxw: cur = t
            else: lines.append(cur); cur = w_
        lines.append(cur)
    else: lines = txt.split('\n')
    lh = int(font.size * lead); wd = int(max(font.getlength(l) for l in lines)) + 8
    im = Image.new('RGBA', (wd, lh * len(lines) + 10), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = 2 if align == 'left' else (wd - font.getlength(l)) / 2
        dr.text((x, i * lh), l, font=font, fill=col + (255,))
    return im

def rich(parts, font):
    """Una linea con tramos de distinto color: [(texto, color), ...]"""
    wd = int(sum(font.getlength(t) for t, _ in parts)) + 8
    im = Image.new('RGBA', (wd, int(font.size * 1.3)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 2
    for t, c in parts: d.text((x, 0), t, font=font, fill=c + (255,)); x += font.getlength(t)
    return im

def glow(r, col, peak=70):
    yy, xx = np.mgrid[0:2 * r, 0:2 * r]; dd = np.hypot(xx - r, yy - r) / r
    a = np.where(dd < 1, peak * (1 - dd) ** 2, 0).astype('uint8')
    arr = np.zeros((2 * r, 2 * r, 4), 'uint8'); arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3] = col[0], col[1], col[2], a
    return Image.fromarray(arr, 'RGBA')

def chip(txt, col, font, h=64):
    wd = int(font.getlength(txt)) + 56; im = Image.new('RGBA', (wd, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, wd - 1, h - 1], h // 2, fill=col + (46,), outline=col + (255,), width=2)
    d.text((28, (h - font.size) // 2 - 3), txt, font=font, fill=col + (255,)); return im

def kicker(t, col, font=None):
    font = font or F('Lato-Bold.ttf', 30)
    im = Image.new('RGBA', (int(len(t) * 34 + 40), 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 2
    for ch in t.upper(): d.text((x, 0), ch, font=font, fill=col + (255,)); x += font.getlength(ch) + 5
    return im.crop((0, 0, int(x) + 6, 50))

def put(frame, sp, x, y, a=1.0, scale=1.0, label=''):
    if a <= 0.01: return
    if scale != 1.0: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.LANCZOS)
    if a > .6 and (x + sp.width > W - 50 or x < 0 or y + sp.height > H + 5): OV.append((label, int(x), int(y), sp.width, sp.height))
    if a < 0.999:
        sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v: int(v * a)))
    frame.paste(sp, (int(x), int(y)), sp)

def icon(name, size):
    return Image.open(ID + name + '.png').convert('RGBA').resize((size, size), Image.LANCZOS)

def card(w, h, col, head=None, fill=CARD, r=18, hh=62):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], r, fill=fill + (255,), outline=col + (255,), width=3)
    if head:
        d.rounded_rectangle([0, 0, w - 1, hh], r, fill=col + (255,)); d.rectangle([0, hh // 2, w - 1, hh], fill=col + (255,))
        d.text((w / 2, hh / 2 + 1), head.upper(), font=F('Lato-Black.ttf', 28), fill=(21, 23, 28, 255), anchor='mm')
    return im

def progress(frame, active):
    d = ImageDraw.Draw(frame)
    for i in range(5):
        x0 = 140 + i * 130; col = ACC[i] if i == active else (70, 75, 86)
        if i < active: col = tuple(int(c * .55) for c in ACC[i])
        d.rounded_rectangle([x0, 988, x0 + 110, 994], 3, fill=col)

FOOT = sprite_text(HANDLES, F('Lato-Regular.ttf', 26), DIM)
def footer(frame): put(frame, FOOT, W - FOOT.width - 140, 960, .8, label='footer')

# fuentes de uso comun
KICK = F('Lato-Bold.ttf', 30); H1F = F('Caladea-Bold.ttf', 112); H2F = F('Caladea-Bold.ttf', 80); H3F = F('Caladea-Bold.ttf', 56)
SUB = F('Lato-Regular.ttf', 42); SUBB = F('Lato-Bold.ttf', 42); CHF = F('Lato-Bold.ttf', 32); ITAL = F('Caladea-Italic.ttf', 60)
BODY = F('Lato-Bold.ttf', 34); SMALL = F('Lato-Italic.ttf', 30)

def hdr(f, t, g, title_sprite, kick_sprite, step):
    put(f, kick_sprite, 140, 110 - (1 - ramp(t, 0, .5)) * 14, ramp(t, 0, .5), label='kick')
    put(f, title_sprite, 140, 160 + (1 - ramp(t, .15, .6)) * 24, ramp(t, .15, .6), label='title')
    progress(f, step)

def scene_end(step_col=GOLD):
    q = sprite_text('Descarga la guía completa', H1F, WHITE, lead=1.12)
    s = sprite_text('y avanza una semana a la vez.', SUB, GRAY)
    h1 = sprite_text('Instagram  @ad0milano', F('Lato-Bold.ttf', 40), GOLDH); h2 = sprite_text('TikTok  @adomilano', F('Lato-Bold.ttf', 40), GOLDH)
    tg = sprite_text('EVOLUCIONA. CREA. IMPACTA.', F('Lato-Light.ttf', 30), DIM)
    gl = glow(300, GOLD); ic = icon('doc', 380)
    def fn(f, t, dur):
        put(f, gl, 1060, 330, ramp(t, 0, 1))
        put(f, q, 140, 250 + (1 - ramp(t, .2, .8)) * 40, ramp(t, .2, .8), label='q')
        ImageDraw.Draw(f).rectangle([140, 440, 140 + int(160 * ramp(t, .8, .7)), 444], fill=GOLD)
        put(f, s, 140, 480, ramp(t, 1.0, .7), label='s')
        put(f, h1, 140, 640, ramp(t, 1.5, .6)); put(f, h2, 140, 710, ramp(t, 1.8, .6)); put(f, tg, 140, 820, ramp(t, 2.3, .6))
        a = ramp(t, .5, .8); put(f, ic, 1400, 500 + (1 - a) * 40, a, label='doc')
    return fn

def render_scene(name, dur, fn, out, footer_on=True):
    tmp = out + '.part.mp4'; n = int(round(dur * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS; g = max(0, min(1, t / .45, (dur - t) / .45))
        f = bg.copy(); fn(f, t, dur)
        if footer_on: footer(f)
        if g < 1: f = Image.blend(bg, f, g)
        p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(tmp, out)

def dur_of(mp3): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3]).decode())

def mkpad(path, dur):
    sr = 44100; t = np.arange(int(sr * dur)) / sr
    ch = [[110, 164.81, 220, 261.63], [87.31, 130.81, 174.61, 261.63], [130.81, 196, 261.63, 329.63], [98, 146.83, 196, 293.66]]
    seg = 8.6; out = np.zeros((2, len(t)))
    for k in range(int(dur / seg) + 2):
        f = ch[k % 4]; a = int(k * seg * sr); b = min(len(t), int((k + 1) * seg * sr + 1.5 * sr))
        if a >= len(t): break
        tt = t[a:b] - t[a]; env = np.minimum(1, tt / 1.5) * np.minimum(1, (tt[-1] - tt) / 1.5)
        for i, fr in enumerate(f):
            for det, pan in ((1.0, 0.35 if i % 2 else 0.65), (1.003, 0.65 if i % 2 else 0.35)):
                w = np.sin(2 * np.pi * fr * det * tt) * 0.5 + np.sin(2 * np.pi * fr * 2 * det * tt) * 0.12
                sl = 0.5 + 0.5 * np.sin(2 * np.pi * (0.07 + 0.01 * i) * tt)
                out[0, a:b] += w * env * (0.6 + 0.4 * sl) * 0.05 * (1 - pan); out[1, a:b] += w * env * (0.6 + 0.4 * sl) * 0.05 * pan
    out *= np.minimum(1, t / 2.0) * np.minimum(1, (dur - t) / 3.0)
    out = out / np.max(np.abs(out)) * 0.35
    import wave
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out.T * 32767).astype('<i2').tobytes()); w.close()

def build(tag, title, scenes, voices, outdir, preview=False):
    """scenes: [(name, fn, footer_on)], voices: [mp3 por escena] (misma longitud)."""
    from multiprocessing import Pool
    os.makedirs(outdir + '/sc', exist_ok=True)
    durs = [LEAD + dur_of(v) + TAIL for v in voices]
    starts = np.concatenate([[0], np.cumsum(durs)])[:-1]
    if preview:
        for (name, fn, fo), d in zip(scenes, durs):
            for k, frac in enumerate((.35, .62, .92)):
                f = bg.copy(); fn(f, d * frac, d)
                if fo: footer(f)
                f.resize((960, 540), Image.LANCZOS).save('%s/pv_%s_%s_%d.png' % (outdir, tag, name, k))
        return durs
    jobs = [(name, d, fn, '%s/sc/%s_%s.mp4' % (outdir, tag, name), fo) for (name, fn, fo), d in zip(scenes, durs)]
    global _JOBS; _JOBS = jobs
    with Pool(4) as p: p.map(_runner, range(len(jobs)))
    lst = outdir + '/%s_list.txt' % tag
    open(lst, 'w').write(''.join("file '%s'\n" % os.path.abspath(j[3]) for j in jobs))
    sil = outdir + '/%s_silent.mp4' % tag
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', sil])
    pad = outdir + '/%s_pad.wav' % tag; mkpad(pad, float(np.sum(durs)))
    ins = []; fc = '[1:a]volume=0.55[m];'; mix = '[m]'
    for i, (v, s) in enumerate(zip(voices, starts)):
        off = int((s + LEAD) * 1000); ins += ['-i', v]
        fc += '[%d:a]adelay=%d|%d,volume=1.6[v%d];' % (i + 2, off, off, i); mix += '[v%d]' % i
    out = '%s/%s_con_voz.mp4' % (outdir, title)
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', sil, '-i', pad] + ins + ['-filter_complex', fc + mix + 'amix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.8:level=disabled,volume=0.95[a]' % (len(voices) + 1),
                           '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', out])
    return out

_JOBS = []
def _runner(i):
    name, d, fn, out, fo = _JOBS[i]; render_scene(name, d, fn, out, fo); return name
