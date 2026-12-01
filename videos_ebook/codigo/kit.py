# -*- coding: utf-8 -*-
"""Componentes reutilizables para los videos 2-5."""
from lib import *

STEPNAMES = ['Elige el problema', 'Crea con IA', 'Diseña la portada', 'Publica y vende', 'Muestra con contenido']
def ks(step): return kicker('Paso %d de 5  ·  %s' % (step + 1, STEPNAMES[step]), ACC[step])

def intro(step, ic, title, sub):
    col = ACC[step]; gl = glow(420, col); icn = icon(ic, 520)
    k = kicker('Paso %d de 5' % (step + 1), col); t = sprite_text(title, H1F, WHITE, lead=1.12); s = sprite_text(sub, SUB, GRAY, maxw=1000, lead=1.3)
    def fn(f, t_, dur):
        put(f, gl, 1000, 100, ramp(t_, 0, 1.2))
        a = ramp(t_, .3, .8); put(f, icn, 1180, 250 + (1 - a) * 40, a, .9 + .1 * a)
        put(f, k, 140, 270 - (1 - ramp(t_, .1, .6)) * 20, ramp(t_, .1, .6))
        ImageDraw.Draw(f).rectangle([140, 320, 140 + int(160 * ramp(t_, .8, .8)), 324], fill=col)
        put(f, t, 140, 350 + (1 - ramp(t_, .35, .8)) * 40, ramp(t_, .35, .8), label='intro_t')
        put(f, s, 140, 350 + t.height + 40, ramp(t_, 1.4, .8), label='intro_s')
        progress(f, step)
    return fn

def title(text): return sprite_text(text, H2F, WHITE)

def row(text, col, w=1300, h=92, ic='check', font=None):
    font = font or F('Lato-Bold.ttf', 42)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 16, fill=CARD + (255,), outline=col + (255,), width=3)
    if ic: im.alpha_composite(icon(ic, 64), (20, (h - 64) // 2))
    d.text((112 if ic else 30, h // 2), text, font=font, fill=WHITE + (255,), anchor='lm'); return im

def node(text, col, w=360, h=200, font=None):
    font = font or F('Lato-Bold.ttf', 40)
    im = card(w, h, col); d = ImageDraw.Draw(im); d.multiline_text((w / 2, h / 2), text, font=font, fill=WHITE + (255,), anchor='mm', align='center', spacing=8); return im

def arrow(f, x, y, a=1.0, col=GOLD, w=44):
    d = ImageDraw.Draw(f, 'RGBA'); al = int(255 * a)
    d.line([x, y, x + w - 10, y], fill=col + (al,), width=6); d.polygon([(x + w, y), (x + w - 18, y - 14), (x + w - 18, y + 14)], fill=col + (al,))

def bar(f, x, y, w, h, frac, col, bgc=(70, 75, 86)):
    d = ImageDraw.Draw(f); d.rounded_rectangle([x, y, x + w, y + h], h // 2, fill=bgc)
    if frac > 0.01: d.rounded_rectangle([x, y, x + max(h, int(w * frac)), y + h], h // 2, fill=col)

def typed(txt, font, col, t, t0, dur, maxw=None, lead=1.3):
    n = int(len(txt) * ramp(t, t0, dur)); return sprite_text(txt[:n], font, col, maxw=maxw, lead=lead) if n > 0 else None

def tag(text, col): return chip(text, col, F('Lato-Bold.ttf', 26), 52)

def cover(w, h, ttl, sub, bgc, fg, acc, busy=False):
    """Maqueta de portada: busy=True -> recargada; False -> una idea + titulo corto."""
    im = Image.new('RGBA', (w, h), bgc + (255,)); d = ImageDraw.Draw(im)
    if busy:
        fonts = [F('Lato-Italic.ttf', max(8, int(w * .07))), F('Caladea-Bold.ttf', max(8, int(w * .09))), F('Lato-Light.ttf', max(8, int(w * .06)))]
        cols = [(200, 120, 80), (110, 160, 120), (150, 110, 190), (190, 180, 90)]
        for i in range(4): d.rectangle([w * .06, h * (.05 + i * .06), w * (.4 + .12 * i), h * (.08 + i * .06)], fill=cols[i])
        yy = h * .30
        for i, line in enumerate(['EL MEJOR MÉTODO', 'Todo sobre dinero', 'ahorro, inversión,', 'deudas y mucho más']):
            d.text((w * .06, yy), line, font=fonts[i % 3], fill=cols[(i + 1) % 4]); yy += h * .085
        d.ellipse([w * .55, h * .66, w * .92, h * .66 + w * .37], outline=cols[2], width=max(2, w // 60))
        d.text((w * .06, h * .90), 'Edición 2026 · Vol. 1 · Autor', font=fonts[2], fill=(120, 124, 132))
    else:
        d.rectangle([0, 0, w, h], fill=bgc); d.rectangle([w * .08, h * .10, w * .08 + w * .16, h * .10 + max(4, h * .012)], fill=acc)
        fb = F('Caladea-Bold.ttf', int(w * .17)); d.multiline_text((w * .08, h * .22), ttl, font=fb, fill=fg, spacing=int(w * .02))
        d.text((w * .08, h * .86), sub, font=F('Lato-Bold.ttf', max(10, int(w * .06))), fill=acc)
        ic = icon('target', int(w * .42)); im.alpha_composite(ic, (int(w * .50), int(h * .50)))
    return im

def phone(w=420, h=747, col=VIOLET):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 46, fill=(24, 26, 31, 255), outline=col + (255,), width=4)
    d.rounded_rectangle([w / 2 - 50, 16, w / 2 + 50, 30], 7, fill=(60, 64, 74, 255)); return im

def fade_slide(t, t0, d=.6): return ramp(t, t0, d)
