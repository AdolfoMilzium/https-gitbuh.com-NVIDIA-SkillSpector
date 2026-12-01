from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
S='/tmp/claude-0/-home-user-https-gitbuh-com-NVIDIA-SkillSpector/61a2bca9-a3ad-5045-a1c6-0a9571db3d03/scratchpad/'
FU=S+'cover/Unbounded-900.ttf'; FS=S+'cover/Syncopate-700.ttf'; FR=S+'cover/Rajdhani-700.ttf'
ACC=[(245,203,92),(61,214,190),(143,173,255),(255,130,114),(179,155,255)]
T=[("PASO 1 DE 5","ELIGE BIEN\nTU PROBLEMA"),("PASO 2 DE 5","ESCRIBE TU\nEBOOK CON IA"),("PASO 3 DE 5","PORTADA QUE\nSE LEE EN\nMINIATURA"),("PASO 4 DE 5","PUBLICA Y\nHAZ TU COMPRA\nDE PRUEBA"),("PASO 5 DE 5","MUESTRA TU\nPRODUCTO\nCON UN REEL")]
bgsrc=Image.open(S+'cover/tunnel_x4.png').convert('RGB'); cover=Image.open('/home/user/https-gitbuh.com-NVIDIA-SkillSpector/portada_ebook/portada_premium_4K.png').convert('RGBA')
def fit(lines,maxw,start=120):
    s=start
    while s>30:
        f=ImageFont.truetype(FU,s)
        if max(f.getlength(l) for l in lines)<=maxw: return f
        s-=2
    return ImageFont.truetype(FU,30)
for i,(k,t) in enumerate(T):
    col=ACC[i]; W,H=1280,720
    bg=bgsrc.resize((W,int(bgsrc.height*W/bgsrc.width)),Image.LANCZOS).crop((0,300,W,300+H)).point(lambda v:int(v*.55))
    ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov)
    for x in range(W):  # degradado oscuro de izquierda a derecha
        a=int(235*max(0,1-x/ (W*.85))); d.line([(x,0),(x,H)],fill=(4,6,12,a))
    im=bg.convert('RGBA'); im.alpha_composite(ov)
    # portada
    c=cover.resize((int(600*cover.width/cover.height),600),Image.LANCZOS); sh=Image.new('RGBA',(c.width+120,c.height+120),(0,0,0,0)); ImageDraw.Draw(sh).rectangle([60,70,60+c.width,70+c.height],fill=(0,0,0,200)); sh=sh.filter(ImageFilter.GaussianBlur(26))
    card=Image.new('RGBA',sh.size,(0,0,0,0)); card.alpha_composite(sh); card.alpha_composite(c,(60,60)); ImageDraw.Draw(card).rectangle([60,60,60+c.width,60+c.height],outline=col+(255,),width=4)
    card=card.rotate(-5,resample=Image.BICUBIC,expand=True); im.alpha_composite(card,(W-card.width+40,40))
    d=ImageDraw.Draw(im)
    # etiqueta de paso
    kf=ImageFont.truetype(FS,26); w=kf.getlength(k)+48; d.rounded_rectangle([56,48,56+w,48+58],8,fill=col+(255,)); d.text((56+24,48+29),k,font=kf,fill=(18,18,24),anchor='lm')
    lines=t.split('\n'); f=fit(lines,640,130); tot=int(f.size*1.12)*len(lines); y=max(130,(H-tot)//2-10)
    for l in lines:
        d.text((60,y),l,font=f,fill=(255,255,255),stroke_width=6,stroke_fill=(0,0,0)); y+=int(f.size*1.12)
    # linea de acento bajo el titulo
    d.rectangle([60,y+14,60+190,y+24],fill=col)
    ff=ImageFont.truetype(FS,20); d.text((60,H-70),"TU PRIMER PRODUCTO DIGITAL CON IA",font=ff,fill=(224,185,74)); 
    im.convert('RGB').save('thumb%d.jpg'%(i+1),quality=90)
