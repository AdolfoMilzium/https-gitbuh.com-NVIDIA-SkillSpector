# -*- coding: utf-8 -*-
"""Video 3 - Una portada que se lea hasta en miniatura (paso 3)"""
import sys
from kit import *
STEP = 2; COL = ACC[STEP]; KS = ks(STEP)
DARK = (28, 32, 44); GOLDC = (245, 203, 92)

def s2():  # una idea, titulo corto
    T = title('Una idea, un título corto')
    bad = cover(340, 480, '', '', (52, 55, 62), WHITE, GOLD, busy=True); good = cover(340, 480, 'Tu\nprimer\nebook', 'GUÍA 2026', DARK, WHITE, GOLDC)
    lb = chip('Demasiado en una portada', CORAL, F('Lato-Bold.ttf', 30)); lg = chip('Una sola idea', TEAL, F('Lato-Bold.ttf', 30))
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP)
        a = ramp(t, .8, .7); put(f, bad, 420, 330 + (1 - a) * 30, a); put(f, lb, 420 + 170 - lb.width / 2, 330 + 480 + 22, a, label='lb')
        a = ramp(t, 1.8, .7); put(f, good, 1160, 330 + (1 - a) * 30, a); put(f, lg, 1160 + 170 - lg.width / 2, 330 + 480 + 22, a, label='lg')
    return fn

def s3():  # contraste
    T = title('Texto grande y con contraste')
    def panel(w, h, bgc, fgc, label):
        im = Image.new('RGBA', (w, h), bgc + (255,)); d = ImageDraw.Draw(im); d.text((w / 2, h / 2), label, font=F('Caladea-Bold.ttf', 130), fill=fgc, anchor='mm'); return im
    low = panel(740, 340, (88, 94, 108), (120, 126, 140), 'Título'); hi = panel(740, 340, DARK, WHITE, 'Título')
    l1 = chip('Poco contraste', CORAL, F('Lato-Bold.ttf', 30)); l2 = chip('Buen contraste', TEAL, F('Lato-Bold.ttf', 30))
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP)
        a = ramp(t, .8, .7); put(f, low, 140, 360 + (1 - a) * 30, a); put(f, l1, 140, 730, a, label='l1')
        a = ramp(t, 1.8, .7); put(f, hi, 1040, 360 + (1 - a) * 30, a); put(f, l2, 1040, 730, a, label='l2')
    return fn

def s4():  # prueba de miniatura
    T = title('Pruébala en miniatura'); sizes = [360, 220, 130, 70]
    base = cover(720, 1020, 'Tu\nprimer\nebook', 'GUÍA 2026', DARK, WHITE, GOLDC); sprites = [base.resize((int(s * .7), s), Image.LANCZOS) for s in sizes]
    ok = icon('check', 90); tx = sprite_text('Si se lee, funciona.', H3F, WHITE)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); x = 190
        for i, sp in enumerate(sprites):
            a = ramp(t, .8 + i * .55, .6); put(f, sp, x, 360 + (360 - sizes[i]) + (1 - a) * 20, a); x += sp.width + 70
        a = ramp(t, 3.0, .6); put(f, ok, 1080, 420, a); put(f, tx, 1080, 540 + (1 - a) * 16, a, label='tx')
    return fn

def s5():  # consistencia
    T = title('Mismos colores, mismas fuentes')
    tiles = [('Portada', cover(380, 540, 'Tu\nprimer\nebook', 'GUÍA 2026', DARK, WHITE, GOLDC)), ('Página de venta', None), ('Reel', None)]
    def pageimg():
        im = Image.new('RGBA', (560, 540), DARK + (255,)); d = ImageDraw.Draw(im)
        d.text((30, 40), 'Tu primer ebook', font=F('Caladea-Bold.ttf', 56), fill=WHITE); d.rectangle([30, 120, 130, 126], fill=GOLDC)
        for i in range(4): d.rounded_rectangle([30, 170 + i * 52, 30 + 480 - (i % 2) * 120, 186 + i * 52], 8, fill=(90, 96, 110))
        d.rounded_rectangle([30, 420, 270, 492], 36, fill=GOLDC); d.text((150, 456), 'Descargar', font=F('Lato-Black.ttf', 30), fill=DARK, anchor='mm'); return im
    def reelimg():
        im = Image.new('RGBA', (320, 540), DARK + (255,)); d = ImageDraw.Draw(im)
        d.text((24, 120), 'Tu primer\nebook', font=F('Caladea-Bold.ttf', 56), fill=WHITE, spacing=6); d.rectangle([24, 80, 104, 86], fill=GOLDC)
        d.rounded_rectangle([24, 440, 250, 500], 30, fill=GOLDC); d.text((137, 470), 'Descarga la guía', font=F('Lato-Black.ttf', 24), fill=DARK, anchor='mm'); return im
    imgs = [tiles[0][1], pageimg(), reelimg()]; imgs = [im.resize((int(im.width * 460 / im.height), 460), Image.LANCZOS) for im in imgs]; labs = [chip(x[0], BLUE, F('Lato-Bold.ttf', 28), 56) for x in tiles]
    gap = 130; tot = sum(i.width for i in imgs) + 2 * gap; x0 = (1920 - tot) // 2; xs = []; x = x0
    for im in imgs: xs.append(x); x += im.width + gap
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP)
        for i, im in enumerate(imgs):
            a = ramp(t, .8 + i * .6, .6); put(f, im, xs[i], 330 + (1 - a) * 24, a); put(f, labs[i], xs[i], 330 + 460 + 20, a, label='lab')
    return fn

SCENES = [('s1', intro(STEP, 'brush', 'Una portada que\nse lea en miniatura', 'Se ve primero y casi siempre en pequeño.'), True), ('s2', s2(), True), ('s3', s3(), True), ('s4', s4(), True), ('s5', s5(), True), ('end', scene_end(), False)]
V = ['voz/v3_%d.mp3' % i for i in range(1, 6)] + ['voz/cierre.mp3']
NAME = 'Video3_Portada_que_se_lee_en_miniatura'
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render': print(build('v3', NAME, SCENES, V, 'out'))
    else: d = build('v3', NAME, SCENES, V, 'out', preview=True); print([round(x, 1) for x in d], round(sum(d), 1)); print('OVERFLOW:', OV)
