import io, glob, subprocess, warnings
warnings.filterwarnings('ignore')
import pymupdf
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
S='/tmp/claude-0/-home-user-https-gitbuh-com-NVIDIA-SkillSpector/61a2bca9-a3ad-5045-a1c6-0a9571db3d03/scratchpad/'
BASE='/home/user/https-gitbuh.com-NVIDIA-SkillSpector/portada_ebook/versiones_anteriores/Guia_base_portada_anterior_usuarios_viejos.pdf'
OUT='/home/user/https-gitbuh.com-NVIDIA-SkillSpector/portada_ebook/Guia_Producto_Digital_con_IA_con_enlaces.pdf'
CLEAN=S+'pdfed/base_clean.pdf'
H=841.8898; W=595.2756
# ---------- A) borrar texto viejo de verdad ----------
doc=pymupdf.open(BASE); n_old=0; n_prox=0
for pn,page in enumerate(doc,1):
    if pn==1: continue
    rects=[]
    for key in ('@milziumproject','@aprendeymonetiza_con_ia'):
        rects+=page.search_for(key)
    pr=page.search_for('Próximamente') if pn in (3,10,16,23,29,36) else []
    for r in rects+pr: page.add_redact_annot(r,fill=False)
    n_old+=len(rects); n_prox+=len(pr)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
doc.save(CLEAN,garbage=3,deflate=True); doc.close(); print('redactados: usuarios',n_old,' proximamente',n_prox)
# ---------- B) portada + botones + enlaces + usuarios nuevos ----------
pdfmetrics.registerFont(TTFont('Lato','/home/user/https-gitbuh.com-NVIDIA-SkillSpector/videos_ebook/codigo/fuentes/Lato-Regular.ttf'))
pdfmetrics.registerFont(TTFont('LatoB','/home/user/https-gitbuh.com-NVIDIA-SkillSpector/videos_ebook/codigo/fuentes/Lato-Bold.ttf'))
URL={3:'UqtRQyg6QYk',10:'DRIvjaEL3kA',16:'YmI7HV5pie8',23:'MQEcxg8R2WA',29:'9yLA9joG0Ic',36:'obSCt7R7ilg'}
DY={3:-64,10:0,16:0,23:0,29:-21,36:-21}
FOOT_COL=(0.290196,0.317647,0.376471); BACK_COL=(0.956863,0.960784,0.968627); CARD_BG=(241/255,243/255,247/255)
def overlay(pn):
    b=io.BytesIO(); c=canvas.Canvas(b,pagesize=(W,H))
    if pn<61:
        c.setFillColorRGB(*FOOT_COL); c.setFont('Lato',7.6); c.drawString(338.9,H-812.89,'@adomilano'); c.drawString(420.98,H-812.89,'@ad0milano')
    else:
        c.setFillColorRGB(*BACK_COL); c.setFont('Lato',12); c.drawString(77.0,H-342.0,'@ad0milano'); c.drawString(77.0,H-363.0,'@adomilano')
    if pn in URL:
        dy=DY[pn]
        c.setFillColorRGB(*CARD_BG); c.rect(229,H-(648+dy),129,28,fill=1,stroke=0)           # tapa el borde punteado
        bx0,bx1=232,358; bt0,bt1=623.5+dy,645+dy; byb=H-bt1; bh=bt1-bt0
        c.setFillColorRGB(212/255,175/255,55/255); c.roundRect(bx0,byb,bx1-bx0,bh,bh/2,fill=1,stroke=0)
        c.setFillColorRGB(.1,.09,.04); tri=c.beginPath(); cx=bx0+17; cy=byb+bh/2
        tri.moveTo(cx-3,cy-4); tri.lineTo(cx-3,cy+4); tri.lineTo(cx+4,cy); tri.close(); c.drawPath(tri,fill=1,stroke=0)
        c.setFont('LatoB',8.6); c.drawString(bx0+27,byb+bh/2-3,'Ver en YouTube')
        c.linkURL('https://www.youtube.com/watch?v='+URL[pn],(54,H-(656+dy),541,H-(544+dy)),relative=0,thickness=0)
    c.save(); b.seek(0); return PdfReader(b).pages[0]
im=Image.open(S+'cover/portada2_4k.png').convert('RGB'); im.save(S+'pdfed/cover_new.pdf',resolution=im.width/(W/72),quality=95)
r=PdfReader(CLEAN); w=PdfWriter(); w.append(PdfReader(S+'pdfed/cover_new.pdf'),pages=[0]); w.append(r,pages=list(range(1,len(r.pages))))
p0=w.pages[0]; p0.mediabox=RectangleObject([0,0,W,H]); p0.cropbox=p0.mediabox
for pn in range(2,62): w.pages[pn-1].merge_page(overlay(pn))
w.add_metadata({'/Title':'Tu primer producto digital con IA','/Author':'Adolfo Milano'}); w.write(OUT); print('ok',len(w.pages))
