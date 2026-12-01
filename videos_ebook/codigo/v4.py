# -*- coding: utf-8 -*-
"""Video 4 - Publica tu producto y haz tu compra de prueba (paso 4). Maquetas ilustrativas, sin pantallas de terceros."""
import sys
from kit import *
STEP = 3; COL = ACC[STEP]; KS = ks(STEP)

def s2():  # cuenta + subir archivo
    T = title('Crea tu cuenta y sube el archivo')
    c1 = chip('Hotmart', GOLD, F('Lato-Bold.ttf', 36), 72); c2 = chip('Shopify', TEAL, F('Lato-Bold.ttf', 36), 72); o = sprite_text('o', SUB, GRAY)
    zone = card(980, 420, COL, 'Subir archivo'); doc = icon('doc', 200); fn_ = sprite_text('mi-guia.pdf', F('Lato-Bold.ttf', 38), WHITE); ok = icon('check', 72)
    ex = tag('Maqueta ilustrativa', VIOLET); done = sprite_text('Archivo subido', F('Lato-Bold.ttf', 38), TEAL)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP)
        a = ramp(t, .7, .5); put(f, c1, 140, 270, a); put(f, o, 140 + c1.width + 24, 270, a); put(f, c2, 140 + c1.width + 24 + o.width + 24, 270, ramp(t, 1.1, .5))
        a = ramp(t, 1.5, .6); put(f, zone, 140, 400, a, label='zone'); put(f, ex, 1160, 400 - 12, a)
        p = ramp(t, 2.4, 1.6); put(f, doc, 220 + (1 - ease(p)) * 240, 480 + (1 - ease(p)) * -40, ramp(t, 1.9, .5))
        put(f, fn_, 470, 520, ramp(t, 2.0, .5), label='fn')
        bar(f, 470, 600, 560, 14, ramp(t, 2.6, 1.4), COL)
        if t > 4.0: put(f, ok, 470, 680, ramp(t, 4.0, .4)); put(f, done, 560, 690, ramp(t, 4.0, .4), label='done')
    return fn

def s3():  # pagina de venta
    T = title('Tu página de venta'); page = card(1040, 560, COL); ex = tag('Maqueta ilustrativa', VIOLET)
    k1 = sprite_text('TÍTULO', F('Lato-Black.ttf', 26), GOLDH); k2 = sprite_text('BENEFICIO', F('Lato-Black.ttf', 26), TEAL); k3 = sprite_text('PRECIO', F('Lato-Black.ttf', 26), CORAL)
    t1 = sprite_text('Guía para ordenar tu presupuesto', F('Caladea-Bold.ttf', 54), WHITE); t2 = sprite_text('Aprende a ordenar tus gastos en una semana.', F('Lato-Regular.ttf', 38), GRAY, maxw=900)
    btn = Image.new('RGBA', (360, 84), (0, 0, 0, 0)); ImageDraw.Draw(btn).rounded_rectangle([0, 0, 359, 83], 42, fill=CORAL + (255,)); ImageDraw.Draw(btn).text((180, 42), 'Precio: tú lo defines', font=F('Lato-Black.ttf', 28), fill=(21, 23, 28, 255), anchor='mm')
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); a = ramp(t, .7, .6); put(f, page, 140, 340, a); put(f, ex, 1210, 340 - 8, a)
        put(f, k1, 190, 390, ramp(t, 1.2, .4)); put(f, t1, 190, 425 + (1 - ramp(t, 1.4, .5)) * 14, ramp(t, 1.4, .5), label='t1')
        put(f, k2, 190, 530, ramp(t, 2.8, .4)); put(f, t2, 190, 568, ramp(t, 3.0, .5), label='t2')
        put(f, k3, 190, 726, ramp(t, 4.4, .4)); put(f, btn, 190, 764, ramp(t, 4.6, .5), label='btn')
    return fn

def s4():  # entrega automatica
    T = title('Entrega automática'); nodes = [node('Compra', GOLD, 300, 150), node('Correo', BLUE, 300, 150), node('Descarga', TEAL, 300, 150)]
    on = Image.new('RGBA', (180, 90), (0, 0, 0, 0))
    def tog(p):
        im = Image.new('RGBA', (180, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = tuple(int(70 + (cc - 70) * p) for cc in TEAL)
        d.rounded_rectangle([0, 0, 179, 89], 45, fill=c + (255,)); x = 8 + int(88 * p); d.ellipse([x, 8, x + 74, 82], fill=WHITE + (255,)); return im
    lab = sprite_text('Entrega automática', F('Lato-Bold.ttf', 42), WHITE); st = sprite_text('ACTIVADA', F('Lato-Black.ttf', 30), TEAL)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); p = ramp(t, 1.0, .5); put(f, tog(p), 140, 340, 1); put(f, lab, 360, 360, 1, label='lab'); put(f, st, 360 + lab.width + 24, 372, ramp(t, 1.4, .4))
        for i, n in enumerate(nodes):
            a = ramp(t, 1.8 + i * .6, .6); x = 140 + i * 460; put(f, n, x, 560 + (1 - a) * 24, a)
            if i < 2: arrow(f, x + 316, 635, ramp(t, 2.2 + i * .6, .4), COL, 100 - 40)
    return fn

def s5():  # compra de prueba
    T = title('Haz una compra de prueba'); items = ['Hago la compra de prueba', 'Llega el correo', 'La descarga funciona', 'El archivo abre bien']
    rs = [row(x, COL) for x in items]; hl = sprite_text('Revísalo tú, antes que tus clientes.', SUB, GRAY)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP)
        for i, r in enumerate(rs):
            a = ramp(t, 1.0 + i * .75, .5); put(f, r, 140, 330 + i * 115 + (1 - a) * 20, a, label='row')
        put(f, hl, 140, 830, ramp(t, 4.3, .5), label='hl')
    return fn

def s6():  # enlace
    T = title('Comparte tu enlace de venta'); link = Image.new('RGBA', (1100, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(link)
    d.rounded_rectangle([0, 0, 1099, 119], 60, fill=CARD + (255,), outline=COL + (255,), width=4); d.text((550, 60), 'tu-enlace.com/venta', font=F('Lato-Bold.ttf', 52), fill=WHITE + (255,), anchor='mm')
    ex = tag('Enlace ilustrativo', VIOLET); gl = glow(300, COL, 90); ok = icon('check', 90)
    chips = [chip(x, c, F('Lato-Bold.ttf', 34), 72) for x, c in (('Instagram', GOLD), ('TikTok', TEAL), ('WhatsApp', BLUE))]
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); put(f, gl, 390, 150, ramp(t, .6, .8)); a = ramp(t, .8, .6); put(f, link, 140, 410 + (1 - a) * 24, a); put(f, ex, 140, 340, a)
        put(f, ok, 1290, 425, ramp(t, 1.8, .4))
        for i, c in enumerate(chips):
            a = ramp(t, 2.2 + i * .35, .5); put(f, c, 140 + i * 300, 660 + (1 - a) * 20, a)
    return fn

SCENES = [('s1', intro(STEP, 'card', 'Publica y haz tu\ncompra de prueba', 'Ya tienes el producto: ahora toca publicarlo.'), True), ('s2', s2(), True), ('s3', s3(), True), ('s4', s4(), True), ('s5', s5(), True), ('s6', s6(), True), ('end', scene_end(), False)]
V = ['voz/v4_%d.mp3' % i for i in range(1, 7)] + ['voz/cierre.mp3']
NAME = 'Video4_Publica_y_compra_de_prueba'
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render': print(build('v4', NAME, SCENES, V, 'out'))
    else: d = build('v4', NAME, SCENES, V, 'out', preview=True); print([round(x, 1) for x in d], round(sum(d), 1)); print('OVERFLOW:', OV)
