import io, os, sys
import qrcode
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

R = '/home/user/https-gitbuh.com-NVIDIA-SkillSpector/'
SRC = R + 'portada_ebook/Guia_Producto_Digital_con_IA_con_enlaces.pdf'
OUT = sys.argv[1]
FD = R + 'videos_ebook/codigo/fuentes/'
pdfmetrics.registerFont(TTFont('LatoB', FD + 'Lato-Bold.ttf'))
pdfmetrics.registerFont(TTFont('LatoR', FD + 'Lato-Regular.ttf'))
H = 841.8897705078125
IDS = {3: 'UqtRQyg6QYk', 10: 'DRIvjaEL3kA', 16: 'YmI7HV5pie8', 23: 'MQEcxg8R2WA', 29: '9yLA9joG0Ic', 36: 'obSCt7R7ilg'}
DY = {3: -64, 10: 0, 16: 0, 23: 0, 29: -21, 36: -21}

def qr_matrix(url):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=1)
    q.add_data(url); q.make(fit=True)
    return q.get_matrix()

r = PdfReader(SRC); w = PdfWriter(); w.append(r)
for p, vid in IDS.items():
    dy = DY[p]
    url = 'https://www.youtube.com/watch?v=' + vid
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(595.2755737304688, H))
    # --- codigo QR: baldosa blanca con zona de silencio, esquina inferior derecha de la tarjeta
    tile = 54; qx0 = 485; qtop = 597 + dy  # coordenadas desde arriba
    ty = H - (qtop + tile)
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(.78, .62, .16); c.setLineWidth(.6)
    c.rect(qx0, ty, tile, tile, fill=1, stroke=1)
    m = qr_matrix(url); n = len(m); inner = tile - 6; cell = inner / n
    c.setFillColorRGB(.05, .06, .09)
    for i, row in enumerate(m):
        for j, v in enumerate(row):
            if v:
                c.rect(qx0 + 3 + j * cell, ty + 3 + (n - 1 - i) * cell, cell + .15, cell + .15, fill=1, stroke=0)
    # --- direccion escrita, a la derecha del boton
    c.setFillColorRGB(.16, .17, .22)
    c.setFont('LatoR', 6.0)
    c.drawString(364, H - (624 + dy), 'Desde el celular, escribe:')
    txt = 'tuprimerproductodigital.com/videos'
    fs = 7.0
    while pdfmetrics.stringWidth(txt, 'LatoB', fs) > 116: fs -= .1
    c.setFont('LatoB', fs)
    c.drawString(364, H - (633.5 + dy), txt)
    c.setFont('LatoR', 6.0)
    c.drawString(364, H - (642 + dy), 'o escanea el QR con otro dispositivo')
    # zona clicable en QR y texto
    c.linkURL(url, (qx0, ty, qx0 + tile, ty + tile), relative=0, thickness=0)
    c.linkURL('https://tuprimerproductodigital.com/videos', (362, H - (645 + dy), 482, H - (620 + dy)), relative=0, thickness=0)
    c.save(); buf.seek(0)
    w.pages[p - 1].merge_page(PdfReader(buf).pages[0])
w.add_metadata({'/Title': 'Tu primer producto digital con IA', '/Author': 'Adolfo Milano'})
w.write(OUT); print('ok', OUT)
