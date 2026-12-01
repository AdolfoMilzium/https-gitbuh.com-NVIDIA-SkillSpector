# -*- coding: utf-8 -*-
"""Video 0 - Recorrido completo: de la idea a tu primera venta (portado del render.py del paquete)"""
import sys
from kit import *

STEPS = [('Elige el problema', 'Un problema que ya sepas resolver y por el que otras personas ya están pagando.', 'Semana 1 · días 1 a 7', 'bulb'),
         ('Crea el contenido con IA', 'La IA hace el borrador. Tú pones tu experiencia, tus ejemplos y tu voz.', 'Semana 2 · días 8 a 14', 'star'),
         ('Diseña la portada', 'Una portada clara, con una sola idea, que se lea incluso en miniatura.', 'Semana 3 · días 15 a 17', 'brush'),
         ('Publica y vende', 'Súbelo a Hotmart o Shopify, haz una compra de prueba y activa la entrega automática.', 'Semana 3 · días 18 a 21', 'card'),
         ('Muestra con contenido', 'Un Reel con llamado a la acción y la constancia de una rutina semanal.', 'Semana 4 · días 22 a 30', 'phone')]
BIGN = F('Caladea-Bold.ttf', 300)

def sc_intro():
    k = kicker('Recorrido completo', GOLDH); t1 = sprite_text('Tu primer producto\ndigital con IA', H1F, WHITE, lead=1.12)
    s = sprite_text('De la idea a tu primera publicación, en cinco pasos', SUB, GRAY); gl = glow(420, BLUE); names = ['bulb', 'star', 'brush', 'card', 'phone']
    ics = [icon(n, 150) for n in names]
    def fn(f, t, dur):
        put(f, gl, 1000, 100, ramp(t, 0, 1.2))
        for j in range(5):
            a = ramp(t, .5 + j * .25, .6); put(f, ics[j], 1180 + (j % 3) * 190 - (80 if j > 2 else 0), 280 + (j // 3) * 230 + (1 - a) * 40, a)
        put(f, k, 140, 330 - (1 - ramp(t, .1, .6)) * 20, ramp(t, .1, .6))
        put(f, t1, 140, 400 + (1 - ramp(t, .35, .8)) * 40, ramp(t, .35, .8), label='t1')
        put(f, s, 140, 690, ramp(t, 1.2, .8), label='s'); ImageDraw.Draw(f).rectangle([140, 370, 140 + int(160 * ramp(t, .9, .8)), 374], fill=GOLD)
    return fn

def sc_step(i):
    col = ACC[i]; ttl, desc, ch, ic = STEPS[i]
    gl = glow(300, col); icn = icon(ic, 520); kk = kicker('Paso %d de 5' % (i + 1), col); n = sprite_text('0%d' % (i + 1), BIGN, col)
    tt = sprite_text(ttl, H2F, WHITE, maxw=1000, lead=1.1); ss = sprite_text(desc, SUB, GRAY, maxw=860, lead=1.3); cc = chip(ch, col, CHF)
    def fn(f, t, dur):
        put(f, gl, 1040, 190, ramp(t, 0, 1)); a = ramp(t, .15, .7); put(f, icn, 1130, 290 + (1 - a) * 30, a, .92 + .08 * a)
        put(f, kk, 140, 170, ramp(t, 0, .5)); put(f, n, 130, 190 - (1 - ramp(t, .1, .7)) * 30, ramp(t, .1, .7), label='n')
        put(f, tt, 140, 560 + (1 - ramp(t, .5, .7)) * 30, ramp(t, .5, .7), label='tt'); put(f, ss, 140, 700 + (1 - ramp(t, .9, .7)) * 20, ramp(t, .9, .7), label='ss')
        put(f, cc, 140, 880, ramp(t, 1.4, .6), label='cc'); progress(f, i)
    return fn

def sc_plan():
    kk = kicker('El plan de 30 días', GOLDH); tt = sprite_text('Un mes, cuatro etapas', H2F, WHITE)
    note = sprite_text('Los resultados dependen de tu tema, tu oferta y tu constancia: nadie los puede garantizar.', F('Lato-Italic.ttf', 30), DIM, maxw=1200)
    names = [('Semana 1', 'Problema y\nvalidación'), ('Semana 2', 'Contenido\ncon IA'), ('Semana 3', 'Diseño y\nplataforma'), ('Semana 4', 'Lanzamiento\ny contenido')]
    ics = [icon(x, 130) for x in ['target', 'star', 'brush', 'phone']]
    def fn(f, t, dur):
        put(f, kk, 140, 150, ramp(t, 0, .5)); put(f, tt, 140, 200, ramp(t, .15, .6)); d = ImageDraw.Draw(f, 'RGBA'); bw = 390; gap = 26
        for j, (a, b) in enumerate(names):
            a_ = ramp(t, 3.2 + j * 2.7, .6); x = 140 + j * (bw + gap); y = 460 + (1 - a_) * 40; col = ACC[j]; al = int(255 * a_)
            d.rounded_rectangle([x, y, x + bw, y + 330], 18, fill=CARD + (al,), outline=col + (al,), width=3)
            d.rounded_rectangle([x, y, x + bw, y + 62], 18, fill=col + (al,)); d.rectangle([x, y + 30, x + bw, y + 62], fill=col + (al,))
            d.text((x + bw / 2, y + 31), a.upper(), font=F('Lato-Black.ttf', 30), fill=(21, 23, 28, al), anchor='mm')
            ic = ics[j].copy(); ic.putalpha(ic.getchannel('A').point(lambda v: int(v * a_))); f.paste(ic, (int(x + bw / 2 - 65), int(y + 90)), ic)
            d.multiline_text((x + bw / 2, y + 270), b, font=F('Lato-Bold.ttf', 36), fill=WHITE + (al,), anchor='mm', align='center', spacing=6)
            if j < 3 and a_ > .5: ax = x + bw + 3; d.polygon([(ax + gap - 4, y + 165), (ax, y + 153), (ax, y + 177)], fill=GOLD + (al,))
        put(f, note, 140, 880, ramp(t, 14.8, .8), label='note')
    return fn

def sc_end():
    q = sprite_text('No necesitas ser experto.\nNecesitas empezar.', H1F, WHITE, lead=1.12); s = sprite_text('Descarga la guía completa y avanza una semana a la vez.', SUB, GRAY, maxw=1100)
    h1 = sprite_text('Instagram  @ad0milano', F('Lato-Bold.ttf', 40), GOLDH); h2 = sprite_text('TikTok  @adomilano', F('Lato-Bold.ttf', 40), GOLDH); tg = sprite_text('EVOLUCIONA. CREA. IMPACTA.', F('Lato-Light.ttf', 30), DIM)
    gl = glow(300, GOLD); ic = icon('doc', 420)
    def fn(f, t, dur):
        put(f, gl, 1000, 120, ramp(t, 0, 1)); put(f, q, 140, 250 + (1 - ramp(t, .2, .8)) * 40, ramp(t, .2, .8), label='q')
        ImageDraw.Draw(f).rectangle([140, 560, 140 + int(160 * ramp(t, .9, .7)), 564], fill=GOLD); put(f, s, 140, 610, ramp(t, 3.6, .7), label='s')
        put(f, h1, 140, 760, ramp(t, 7.0, .6)); put(f, h2, 140, 830, ramp(t, 7.4, .6)); put(f, tg, 140, 940, ramp(t, 8.0, .6))
        a = ramp(t, .5, .8); put(f, ic, 1280, 300 + (1 - a) * 40, a)
    return fn

SCENES = [('intro', sc_intro(), False)] + [('step%d' % i, sc_step(i), True) for i in range(5)] + [('plan', sc_plan(), False), ('end', sc_end(), False)]
V = ['voz/v0_%d.mp3' % i for i in range(8)]
NAME = 'Video0_Recorrido_completo'
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render': print(build('v0', NAME, SCENES, V, 'out'))
    else: d = build('v0', NAME, SCENES, V, 'out', preview=True); print([round(x, 1) for x in d], round(sum(d), 1)); print('OVERFLOW:', OV)
