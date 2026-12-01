# -*- coding: utf-8 -*-
"""Video 1 - Como elegir el problema que vale la pena resolver (paso 1)"""
import sys
from lib import *

STEP = 0; COL = ACC[STEP]
KS = kicker('Paso 1 de 5  ·  Elige el problema', COL)

# ---- 1. apertura
def s1():
    gl = glow(420, COL); ic = icon('bulb', 520)
    k = kicker('Paso 1 de 5', COL); t = sprite_text('Elige el problema\ncorrecto', H1F, WHITE, lead=1.12)
    s = sprite_text('Antes de crear nada.', SUB, GRAY)
    def fn(f, t_, dur):
        put(f, gl, 1000, 100, ramp(t_, 0, 1.2))
        a = ramp(t_, .3, .8); put(f, ic, 1180, 250 + (1 - a) * 40, a, .9 + .1 * a)
        put(f, k, 140, 330 - (1 - ramp(t_, .1, .6)) * 20, ramp(t_, .1, .6))
        put(f, t, 140, 400 + (1 - ramp(t_, .35, .8)) * 40, ramp(t_, .35, .8), label='t')
        ImageDraw.Draw(f).rectangle([140, 370, 140 + int(160 * ramp(t_, .8, .8)), 374], fill=COL)
        put(f, s, 140, 690, ramp(t_, 1.4, .8))
        progress(f, STEP)
    return fn

# ---- 2. inventario de habilidades
def s2():
    t = sprite_text('Tu inventario de habilidades', H2F, WHITE); sub = sprite_text('Anota lo que ya sabes resolver, sin filtrar todavía.', SUB, GRAY)
    items = [('Te lo piden', 'phone', 'Consultas y preguntas\nque ya recibes', TEAL), ('Lo explicas fácil', 'bulb', 'Temas que enseñas\nsin esfuerzo', GOLD), ('Ya lo hiciste', 'check', 'Problemas que resolviste\npara ti mismo', CORAL)]
    cards = [card(520, 440, c, h) for h, _, _, c in items]; bodies = [sprite_text(b, BODY, WHITE, lead=1.3, align='center') for _, _, b, _ in items]
    icons = [icon(i, 150) for _, i, _, _ in items]
    def fn(f, t_, dur):
        hdr(f, t_, 1, t, KS, STEP); put(f, sub, 140, 270, ramp(t_, .6, .6), label='sub')
        for j in range(3):
            a = ramp(t_, 1.8 + j * 1.5, .7); x = 140 + j * 590; y = 400 + (1 - a) * 40
            put(f, cards[j], x, y, a, label='card'); put(f, icons[j], x + 185, y + 100, a); put(f, bodies[j], x + 260 - bodies[j].width / 2, y + 285, a, label='body')
    return fn

# ---- 3. otras personas ya pagan
def s3():
    t = sprite_text('¿Otras personas ya pagan por esto?', H2F, WHITE)
    topics = ['Planificar un presupuesto', 'Escribir un currículum', 'Organizar tu semana', 'Un tema sin señales']
    tops = [chip(x, [TEAL, TEAL, TEAL, CORAL][i], CHF) for i, x in enumerate(topics)]
    box = card(500, 420, BLUE, 'Búsqueda'); srch = [sprite_text(x, F('Lato-Bold.ttf', 40), WHITE) for x in ('Cursos', 'Guías', 'Servicios')]
    ok = icon('check', 74); note1 = sprite_text('Ya hay quien paga:\nbuena señal', F('Lato-Bold.ttf', 36), TEAL, lead=1.25)
    note2 = sprite_text('Sin señales:\nvalida antes', F('Lato-Bold.ttf', 36), CORAL, lead=1.25)
    q = sprite_text('?', F('Caladea-Bold.ttf', 66), CORAL)
    def fn(f, t_, dur):
        hdr(f, t_, 1, t, KS, STEP)
        for i, c in enumerate(tops):
            a = ramp(t_, .9 + i * .35, .6); put(f, c, 140, 330 + i * 120 + (1 - a) * 24, a, label='topic')
        a = ramp(t_, 1.6, .7); put(f, box, 820, 330, a); d = ImageDraw.Draw(f)
        for j, s_ in enumerate(srch):
            aj = ramp(t_, 2.4 + j * .55, .5); put(f, s_, 880, 440 + j * 90 + (1 - aj) * 14, aj, label='srch')
        # resultados a la derecha de cada tema
        for i in range(4):
            r = ramp(t_, 4.2 + i * .4, .5); y = 330 + i * 120
            if i < 3: put(f, ok, 1420, y - 6, r)
            else: put(f, q, 1440, y - 8, r)
        put(f, note1, 1520, 430, ramp(t_, 4.6, .6), label='n1'); put(f, note2, 1520, 700, ramp(t_, 5.4, .6), label='n2')
    return fn

# ---- 4. si hay demanda
def s4():
    t = sprite_text('Hay demanda: el tema funciona', H2F, WHITE)
    labels = [sprite_text(x, F('Lato-Bold.ttf', 34), GRAY) for x in ('Cursos', 'Guías', 'Servicios')]
    note = sprite_text('Gráfico ilustrativo', SMALL, DIM)
    big = sprite_text('Tu producto\nno compite', H3F, WHITE, lead=1.15); small = sprite_text('Confirma que el tema funciona\ny entra con tu propio enfoque.', F('Lato-Regular.ttf', 38), GRAY, lead=1.3)
    ic = icon('check', 150); panel = card(700, 480, TEAL)
    def fn(f, t_, dur):
        hdr(f, t_, 1, t, KS, STEP); d = ImageDraw.Draw(f, 'RGBA'); base = 800
        d.line([140, base, 900, base], fill=(90, 96, 110, 255), width=3)
        for j, hgt in enumerate((250, 360, 300)):
            a = ramp(t_, 1.0 + j * .5, .9); w = 170; x = 180 + j * 230; h = int(hgt * a)
            d.rounded_rectangle([x, base - h, x + w, base], 12, fill=TEAL + (int(255 * min(1, a * 2)),))
            put(f, labels[j], x + w / 2 - labels[j].width / 2, base + 24, ramp(t_, 1.4 + j * .5, .5), label='lbl')
        put(f, note, 140, 900, ramp(t_, 2.4, .6), label='note')
        a = ramp(t_, 2.6, .8); put(f, panel, 1060, 330 + (1 - a) * 30, a); put(f, ic, 1110, 380 + (1 - a) * 30, a)
        put(f, big, 1110, 540 + (1 - a) * 30, a, label='big'); put(f, small, 1110, 690 + (1 - a) * 30, ramp(t_, 3.2, .7), label='small')
    return fn

# ---- 5. uno solo
def s5():
    t = sprite_text('Un solo enfoque, bien claro', H2F, WHITE)
    items = [('1', 'problema', 'target', GOLD), ('1', 'persona', 'star', TEAL), ('1', 'resultado claro', 'check', CORAL)]
    cards = [card(520, 460, c) for _, _, _, c in items]
    nums = [sprite_text(n, F('Caladea-Bold.ttf', 190), c) for n, _, _, c in items]
    labs = [sprite_text(l, F('Lato-Bold.ttf', 42), WHITE, align='center') for _, l, _, _ in items]; icons = [icon(i, 110) for _, _, i, _ in items]
    def fn(f, t_, dur):
        hdr(f, t_, 1, t, KS, STEP)
        for j in range(3):
            a = ramp(t_, 1.0 + j * .8, .7); x = 140 + j * 590; y = 360 + (1 - a) * 40
            put(f, cards[j], x, y, a); put(f, nums[j], x + 70, y + 20, a, label='num'); put(f, icons[j], x + 340, y + 70, a)
            put(f, labs[j], x + 260 - labs[j].width / 2, y + 340, a, label='lab')
    return fn

# ---- 6. frase plantilla
def s6():
    k = sprite_text('Escríbelo así', F('Lato-Bold.ttf', 34), GOLDH)
    tpl = rich([('Yo ayudo a ', WHITE), ('quién', TEAL), (', a lograr ', WHITE), ('qué', GOLDH), ('.', WHITE)], F('Caladea-Bold.ttf', 92))
    exlab = chip('Ejemplo ilustrativo', VIOLET, F('Lato-Bold.ttf', 28), 56); panel = card(1640, 250, VIOLET)
    ex = 'Yo ayudo a freelancers nuevos a enviar su primera propuesta en un día.'
    def fn(f, t_, dur):
        progress(f, STEP); put(f, KS, 140, 110, ramp(t_, 0, .5), label='kick')
        put(f, k, 140, 200, ramp(t_, .2, .5)); put(f, tpl, 140, 270 + (1 - ramp(t_, .4, .7)) * 24, ramp(t_, .4, .7), label='tpl')
        a = ramp(t_, 2.4, .7); put(f, panel, 140, 520 + (1 - a) * 30, a); put(f, exlab, 140, 452 + (1 - a) * 30, a)
        n = int(len(ex) * ramp(t_, 3.2, 3.2))
        if n > 0: put(f, sprite_text(ex[:n], F('Caladea-Italic.ttf', 48), WHITE, maxw=1560, lead=1.3), 190, 590 + (1 - a) * 30, 1, label='ex')
    return fn

SCENES = [('s1', s1(), True), ('s2', s2(), True), ('s3', s3(), True), ('s4', s4(), True), ('s5', s5(), True), ('s6', s6(), True), ('end', scene_end(), False)]
V = ['voz/v1_%d.mp3' % i for i in range(1, 7)] + ['voz/cierre.mp3']

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    if mode == 'preview':
        d = build('v1', 'Video1_Elegir_el_problema', SCENES, V, 'out', preview=True); print([round(x, 1) for x in d], round(sum(d), 1)); print('OVERFLOW:', OV)
    else:
        print(build('v1', 'Video1_Elegir_el_problema', SCENES, V, 'out'))
