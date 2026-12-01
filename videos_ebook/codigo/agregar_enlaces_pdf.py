import io, sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
import subprocess
SRC='/home/user/https-gitbuh.com-NVIDIA-SkillSpector/portada_ebook/Guia_Producto_Digital_con_IA_nueva_portada.pdf'
OUT='/home/user/https-gitbuh.com-NVIDIA-SkillSpector/portada_ebook/Guia_Producto_Digital_con_IA_con_enlaces.pdf'
FD='/home/user/https-gitbuh.com-NVIDIA-SkillSpector/videos_ebook/codigo/fuentes/'
pdfmetrics.registerFont(TTFont('LatoB',FD+'Lato-Bold.ttf'))
URL={3:'https://www.youtube.com/watch?v=UqtRQyg6QYk',10:'https://www.youtube.com/watch?v=DRIvjaEL3kA',16:'https://www.youtube.com/watch?v=YmI7HV5pie8',23:'https://www.youtube.com/watch?v=MQEcxg8R2WA',29:'https://www.youtube.com/watch?v=9yLA9joG0Ic',36:'https://www.youtube.com/watch?v=obSCt7R7ilg'}
DY={3:-64,10:0,16:0,23:0,29:-21,36:-21}
H=841.8898
# color de fondo de la tarjeta (muestreado)
subprocess.run(['pdftoppm','-r','72','-f','10','-l','10','-png',SRC,'/tmp/_p10'],check=True)
import glob; im=Image.open(glob.glob('/tmp/_p10*.png')[0]).convert('RGB'); bgc=im.getpixel((420,600)); print('bg',bgc)
bg=tuple(c/255 for c in bgc)
r=PdfReader(SRC); w=PdfWriter(); w.append(r)
for p,url in URL.items():
    dy=DY[p]; buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=(595.2756,H))
    # tapa el boton punteado
    x0,x1=229,358; t0,t1=620+dy,648+dy
    c.setFillColorRGB(*bg); c.setStrokeColorRGB(*bg); c.rect(x0,H-t1,x1-x0,t1-t0,fill=1,stroke=0)
    # boton dorado
    bx0,bx1=232,358; bt0,bt1=623.5+dy,645+dy; byb=H-bt1; bh=bt1-bt0
    c.setFillColorRGB(212/255,175/255,55/255); c.roundRect(bx0,byb,bx1-bx0,bh,bh/2,fill=1,stroke=0)
    c.setFillColorRGB(.1,.09,.04); tri=c.beginPath(); cx=bx0+17; cy=byb+bh/2
    tri.moveTo(cx-3,cy-4); tri.lineTo(cx-3,cy+4); tri.lineTo(cx+4,cy); tri.close(); c.drawPath(tri,fill=1,stroke=0)
    c.setFont('LatoB',8.6); c.drawString(bx0+27,byb+bh/2-3,'Ver en YouTube')
    # zona clicable: toda la tarjeta
    c.linkURL(url,(54,H-(656+dy),541,H-(544+dy)),relative=0,thickness=0)
    c.save(); buf.seek(0)
    w.pages[p-1].merge_page(PdfReader(buf).pages[0])
w.add_metadata({'/Title':'Tu primer producto digital con IA','/Author':'Adolfo Milano'})
w.write(OUT); print('ok')
