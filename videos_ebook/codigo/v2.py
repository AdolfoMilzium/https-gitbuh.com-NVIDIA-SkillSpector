# -*- coding: utf-8 -*-
"""Video 2 - De brief a capitulo con IA, paso a paso (paso 2)"""
import sys
from kit import *
STEP = 1; COL = ACC[STEP]; KS = ks(STEP)

def s2():  # brief
    T = title('Primero, el brief'); sub = sprite_text('Una ficha corta que guía todo lo demás.', SUB, GRAY)
    rows = [('Tema', 'Cómo ordenar tu presupuesto', GOLD), ('Para quién', 'Freelancers que recién empiezan', TEAL), ('Resultado', 'Ordenar tus gastos en una semana', CORAL), ('Estructura', '5 capítulos, uno por paso', VIOLET)]
    panel = card(1120, 560, COL, 'Brief del capítulo'); ic = icon('doc', 380); ex = tag('Ejemplo ilustrativo', VIOLET)
    lab = [sprite_text(r[0].upper(), F('Lato-Black.ttf', 28), r[2]) for r in rows]; val = [sprite_text(r[1], F('Lato-Bold.ttf', 40), WHITE) for r in rows]
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); put(f, sub, 140, 262, ramp(t, .6, .6), label='sub')
        put(f, panel, 140, 340, ramp(t, 1.0, .6), label='panel')
        for i in range(4):
            a = ramp(t, 1.8 + i * .7, .5); y = 440 + i * 112 + (1 - a) * 16
            put(f, lab[i], 190, y + 8, a); put(f, val[i], 440, y, a, label='val')
            if i < 3: ImageDraw.Draw(f, 'RGBA').line([190, y + 78, 1210, y + 78], fill=(255, 255, 255, int(40 * a)), width=1)
        a = ramp(t, 1.2, .8); put(f, ic, 1400, 420 + (1 - a) * 30, a); put(f, ex, 1400, 340, a)
    return fn

def s3():  # prompt + capitulos
    T = title('Un borrador por capítulo'); chat = card(980, 330, BLUE, 'Tu prompt')
    msg = 'Escribe un borrador del capítulo 1 usando este brief. Tono cercano y ejemplos simples.'; cap = sprite_text('Uno a la vez, sin saltarte pasos.', SUB, GRAY)
    tiles = [row('Capítulo %d' % (i + 1), BLUE if i == 0 else (90, 96, 110), 540, 84, None, F('Lato-Bold.ttf', 38)) for i in range(5)]
    chk = icon('check', 56)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); a = ramp(t, .7, .6); put(f, chat, 140, 340 + (1 - a) * 24, a)
        s = typed(msg, F('Lato-Regular.ttf', 40), WHITE, t, 1.2, 2.6, maxw=880)
        if s: put(f, s, 180, 440, 1, label='msg')
        put(f, cap, 140, 720, ramp(t, 3.4, .6), label='cap')
        for i in range(5):
            a = ramp(t, 1.2 + i * .25, .5); y = 340 + i * 100 + (1 - a) * 20; put(f, tiles[i], 1240, y, a * (1 if (t < 3.2 and i == 0) or t >= 3.2 and i <= 1 else .55))
            if t > 3.2 and i == 0: put(f, chk, 1240 + 540 - 80, y + 14, ramp(t, 3.2, .4))
        d = ImageDraw.Draw(f)
        if t > 2.9: bar(f, 1260, 340 + 100 + 62, 500, 8, ramp(t, 3.2, 2.4), BLUE)
    return fn

def s4():  # tu voz
    T = title('Ahora ponle tu sello'); doc = card(900, 560, (90, 96, 110))
    items = [('+ Tus ejemplos', GOLD, 1.6, 1), ('+ Tu experiencia', TEAL, 2.4, 3), ('+ Tu forma de explicar', CORAL, 3.2, 5)]
    chips = [chip(x[0], x[1], F('Lato-Bold.ttf', 40), 84) for x in items]; widths = [.95, .8, .9, .6, .85, .7, .9, .5]
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); put(f, doc, 140, 340, ramp(t, .6, .6)); d = ImageDraw.Draw(f, 'RGBA')
        for i, w_ in enumerate(widths):
            col = (90, 96, 110); hh = 14
            for (_, c, t0, line) in items:
                if i == line and t > t0: col = tuple(int(90 + (cc - 90) * ramp(t, t0, .5)) for cc in c) if False else c; hh = 22
            d.rounded_rectangle([190, 400 + i * 62, 190 + int(800 * w_), 400 + i * 62 + hh], 8, fill=col + (255,))
        for j, c in enumerate(chips):
            a = ramp(t, items[j][2] - .4, .6); put(f, c, 1130 + (1 - a) * 60, 400 + j * 130, a, label='chip')
    return fn

def s5():  # revision
    T = title('Revisa antes de publicar'); rs = [row('Verifica los datos', TEAL), row('Quita el relleno', GOLD), row('Confirma cada afirmación', CORAL)]
    note = sprite_text('La última palabra siempre es tuya.', SUB, GRAY)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP)
        for i, r in enumerate(rs):
            a = ramp(t, 1.0 + i * .9, .6); put(f, r, 140 + (1 - a) * -40, 340 + i * 130, a, label='row')
        put(f, note, 140, 780, ramp(t, 4.2, .6), label='note')
    return fn

def s6():  # cierre del flujo
    T = title('De brief a capítulo'); labels = ['Brief', 'Borrador\nde la IA', 'Tu voz', 'Capítulo']; cols = [BLUE, GRAY, TEAL, GOLD]
    nodes = [node(l, c) for l, c in zip(labels, cols)]; cap = sprite_text('Aquí está la diferencia', F('Lato-Bold.ttf', 38), TEAL); gl = glow(260, TEAL, 90)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); put(f, gl, 910, 260, ramp(t, 1.8, .8))
        for i, n in enumerate(nodes):
            a = ramp(t, .7 + i * .5, .6); x = 150 + i * 420; put(f, n, x, 420 + (1 - a) * 24, a)
            if i < 3: arrow(f, x + 372, 520, ramp(t, 1.1 + i * .5, .4), COL, 36)
        a = ramp(t, 2.0, .6); put(f, cap, 150 + 2 * 420 + 180 - cap.width / 2, 660, a, label='cap')
    return fn

SCENES = [('s1', intro(STEP, 'star', 'De brief a\ncapítulo con IA', 'La IA escribe rápido; tú aportas lo que nadie más tiene.'), True), ('s2', s2(), True), ('s3', s3(), True), ('s4', s4(), True), ('s5', s5(), True), ('s6', s6(), True), ('end', scene_end(), False)]
V = ['voz/v2_%d.mp3' % i for i in range(1, 7)] + ['voz/cierre.mp3']
NAME = 'Video2_De_brief_a_capitulo_con_IA'
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render': print(build('v2', NAME, SCENES, V, 'out'))
    else: d = build('v2', NAME, SCENES, V, 'out', preview=True); print([round(x, 1) for x in d], round(sum(d), 1)); print('OVERFLOW:', OV)
