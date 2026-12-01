# -*- coding: utf-8 -*-
"""Video 5 - Tu primer Reel con llamado a la accion (paso 5)"""
import sys
from kit import *
STEP = 4; COL = ACC[STEP]; KS = ks(STEP)

def seg_bar(f, t, t0, y=900):
    """Anatomia del Reel: gancho / contenido / CTA"""
    d = ImageDraw.Draw(f, 'RGBA'); parts = [('Gancho', GOLD, 150), ('Contenido', TEAL, 470), ('Llamado a la acción', CORAL, 380)]; x = 140
    for i, (n, c, w) in enumerate(parts):
        a = ramp(t, t0 + i * .4, .5); al = int(255 * a)
        d.rounded_rectangle([x, y, x + w - 8, y + 18], 9, fill=c + (al,)); put(f, sprite_text(n, F('Lato-Bold.ttf', 28), c), x, y + 28, a, label='seg'); x += w

def s2():  # gancho
    T = title('Gancho en 2 segundos'); ph = phone(330, 587); lab = tag('Ejemplo ilustrativo', VIOLET)
    hook = sprite_text('¿Quieres crear tu primer producto digital?', F('Caladea-Bold.ttf', 34), WHITE, maxw=250, lead=1.2)
    big = sprite_text('0:00 – 0:02', F('Caladea-Bold.ttf', 120), GOLDH); sm = sprite_text('Lo primero que se ve decide si siguen mirando.', SUB, GRAY, maxw=820, lead=1.3)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); a = ramp(t, .7, .6); put(f, ph, 1340, 300 + (1 - a) * 30, a); put(f, lab, 1340, 240, a)
        put(f, hook, 1375, 520 + (1 - ramp(t, 1.5, .5)) * 18, ramp(t, 1.5, .5), label='hook')
        put(f, big, 140, 360, ramp(t, 1.0, .6), label='big'); put(f, sm, 140, 560, ramp(t, 2.0, .6), label='sm')
        seg_bar(f, t, 2.6, 800)
    return fn

def s3():  # problema -> solucion
    T = title('Problema y solución'); p = card(560, 330, CORAL, 'Problema'); s = card(560, 330, TEAL, 'Solución'); ic = icon('doc', 150)
    pt = sprite_text('No sé por dónde\nempezar mi producto', F('Lato-Bold.ttf', 40), WHITE, lead=1.3, align='center'); st = sprite_text('Mi guía te lleva\nde la idea a la venta', F('Lato-Bold.ttf', 40), WHITE, lead=1.3, align='center')
    cap = sprite_text('Muestra a quién ayudas y cómo.', SUB, GRAY)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); a = ramp(t, .8, .6); put(f, p, 140, 360 + (1 - a) * 24, a); put(f, pt, 140 + 280 - pt.width / 2, 520, a, label='pt')
        arrow(f, 740, 520, ramp(t, 1.8, .5), GOLD, 120)
        a = ramp(t, 2.4, .6); put(f, s, 1000, 360 + (1 - a) * 24, a); put(f, st, 1000 + 280 - st.width / 2, 520, a, label='st'); put(f, ic, 1000 + 410, 740 - 40, a) if False else None
        put(f, cap, 140, 800, ramp(t, 3.4, .6), label='cap')
    return fn

def s4():  # CTA
    T = title('Cierra con un llamado a la acción'); items = [('Descarga', 'doc', GOLD), ('Comenta', 'phone', TEAL), ('Escríbeme', 'star', CORAL)]
    cards = [card(520, 340, c) for _, _, c in items]; ics = [icon(i, 140) for _, i, _ in items]; lbs = [sprite_text(n, F('Lato-Black.ttf', 48), WHITE, align='center') for n, _, _ in items]
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP)
        for j in range(3):
            a = ramp(t, .9 + j * .6, .6); x = 140 + j * 590; y = 360 + (1 - a) * 30; pulse = 1 + (.03 * math.sin((t - 2.6) * 5) if t > 2.6 else 0)
            put(f, cards[j], x, y, a, label='cta'); put(f, ics[j], x + 190, y + 50, a); put(f, lbs[j], x + 260 - lbs[j].width / 2, y + 220, a)
        seg_bar(f, t, 3.0, 860)
    return fn

def s5():  # rutina semanal
    T = title('Una rutina semanal sencilla'); days = ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb', 'Dom']; plan = {0: ('Grabar', GOLD), 2: ('Editar', TEAL), 4: ('Publicar', CORAL)}
    ex = tag('Ejemplo de rutina', VIOLET)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); put(f, ex, 140, 330, ramp(t, .6, .5)); d = ImageDraw.Draw(f, 'RGBA')
        for i, dname in enumerate(days):
            a = ramp(t, .8 + i * .15, .5); x = 140 + i * 240; y = 400 + (1 - a) * 20; col = plan[i][1] if i in plan else (90, 96, 110); al = int(255 * a)
            d.rounded_rectangle([x, y, x + 214, y + 330], 18, fill=CARD + (al,), outline=col + (al,), width=3)
            d.text((x + 107, y + 50), dname.upper(), font=F('Lato-Black.ttf', 34), fill=col + (al,), anchor='mm')
            if i in plan:
                b = ramp(t, 2.0 + list(plan).index(i) * .8, .5); d.rounded_rectangle([x + 14, y + 130, x + 200, y + 190], 30, fill=col + (int(255 * b * a),))
                d.text((x + 107, y + 160), plan[i][0], font=F('Lato-Black.ttf', 30), fill=(21, 23, 28, int(255 * b * a)), anchor='mm')
        put(f, sprite_text('Constancia pequeña, cada semana.', SUB, GRAY), 140, 810, ramp(t, 4.2, .6), label='foot')
    return fn

def s6():  # medir y ajustar
    T = title('Mide y ajusta'); ex = tag('Gráfico ilustrativo', VIOLET); metrics = [('Alcance', BLUE), ('Guardados', TEAL), ('Clics al enlace', GOLD)]
    labs = [sprite_text(n, F('Lato-Bold.ttf', 36), WHITE) for n, _ in metrics]; adj = sprite_text('Repite lo que funciona. Cambia lo que no.', F('Lato-Bold.ttf', 44), COL)
    def fn(f, t, dur):
        hdr(f, t, 1, T, KS, STEP); put(f, ex, 140, 330, ramp(t, .6, .5)); d = ImageDraw.Draw(f, 'RGBA')
        for i, (n, c) in enumerate(metrics):
            a = ramp(t, .9 + i * .5, .5); x = 140 + i * 590; d.rounded_rectangle([x, 410, x + 520, 740], 18, fill=CARD + (int(255 * a),), outline=c + (int(255 * a),), width=3)
            put(f, labs[i], x + 36, 436, a, label='lab')
            for k, h_ in enumerate((.35, .5, .45, .7, .85)):
                b = ramp(t, 1.4 + i * .5 + k * .12, .5); bh = int(200 * h_ * b); d.rounded_rectangle([x + 40 + k * 90, 700 - bh, x + 40 + k * 90 + 64, 700], 8, fill=c + (255,))
        put(f, adj, 140, 800, ramp(t, 2.0, .6), label='adj')
    return fn

SCENES = [('s1', intro(STEP, 'phone', 'Tu primer Reel con\nllamado a la acción', 'Muestra tu producto a quien aún no te conoce.'), True), ('s2', s2(), True), ('s3', s3(), True), ('s4', s4(), True), ('s5', s5(), True), ('s6', s6(), True), ('end', scene_end(), False)]
V = ['voz/v5_%d.mp3' % i for i in range(1, 7)] + ['voz/cierre.mp3']
NAME = 'Video5_Tu_primer_Reel_con_CTA'
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'render': print(build('v5', NAME, SCENES, V, 'out'))
    else: d = build('v5', NAME, SCENES, V, 'out', preview=True); print([round(x, 1) for x in d], round(sum(d), 1)); print('OVERFLOW:', OV)
