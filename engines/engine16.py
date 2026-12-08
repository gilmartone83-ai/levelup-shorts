import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
BK=(14,10,12); DR=(48,14,16); EM=(255,122,30); GO=(255,208,70); BL=(110,140,255); BD=(170,28,36); BN=(70,58,60); SK=(214,204,190)
random.seed(16); EMB=[(random.randint(0,PW),random.randint(30,290),random.random()*6) for _ in range(46)]
def abyss(d,t):
    for k in range(17):
        c=tuple(int(BK[i]+(DR[i]-BK[i])*k/16) for i in range(3)); d.rectangle([0,26+k*16,PW,26+k*16+16],fill=c)
    for ex,ey,ph in EMB:
        yy=296-int((ey+t*(16+ph*4))%260)
        if int(t*3+ph)%2: d.rectangle([ex,yy,ex+1,yy+1],fill=EM)
    d.rectangle([0,262,PW,PH],fill=(30,18,18)); d.rectangle([0,262,PW,266],fill=BD); d.rectangle([0,296,PW,299],fill=BD)
    for i,x in enumerate((20,70,130,190,240)): d.line([(x,268),(x+8,280),(x-2,290)],fill=EM if int(t*2+i)%2 else (150,50,20),width=1)
def header(d,sc,lt):
    panel(d,10,32,260,62,BK,EM); ptx(d,18,47,'PATH OF EXILE 2',9,SK,'lm'); ptx(d,252,47,sc.get('badge','NEWS'),9,GO,'rm')
def hood(d,x,y,col,s=1,eye=(255,70,70)):
    d.polygon([(x-14*s,y+46*s),(x-8*s,y),(x+8*s,y),(x+14*s,y+46*s)],fill=col,outline=(0,0,0)); d.ellipse([x-9*s,y-12*s,x+9*s,y+4*s],fill=col,outline=(0,0,0)); d.rectangle([x-4*s,y-6*s,x+4*s,y-3*s],fill=eye)
def beam(d,x,t,col=GO,top=100):
    w=10+int(math.sin(t*6)*2)
    for i,a in enumerate((60,100,160)): d.rectangle([x-w//2+i*2,top,x+w//2-i*2,262],fill=tuple(int(BK[j]+(col[j]-BK[j])*a/255) for j in range(3)))
def dagger(d,x,y,s=1): d.polygon([(x,y-18*s),(x+3*s,y),(x-3*s,y)],fill=(220,230,240),outline=(0,0,0)); d.rectangle([x-5*s,y,x+5*s,y+2*s],fill=GO); d.rectangle([x-1,y+2*s,x+1,y+8*s],fill=BN)
def sword(d,x,y,s=1): d.polygon([(x,y-34*s),(x+3*s,y),(x-3*s,y)],fill=(220,230,240),outline=(0,0,0)); d.rectangle([x-8*s,y,x+8*s,y+3*s],fill=GO); d.rectangle([x-1,y+3*s,x+1,y+12*s],fill=BN)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='date':
        beam(d,135,t,EM)
        d.rectangle([60,124,210,250],fill=SK,outline=(0,0,0),width=3); d.rectangle([60,124,210,152],fill=BD); ptx(d,135,138,'DICEMBRE 2026',10,WH)
        ptx(d,135,200,'11',50,BK,sh=None); ptx(d,135,239,'VERSIONE 1.0',9,BD,sh=None)
        ptx(d,135,104,'ESCE LA 1.0',12,GO)
    elif k=='f2p':
        p=1+int(math.sin(t*6)*1)
        d.polygon([(55,140),(215,140),(230,176),(215,212),(55,212),(40,176)],fill=GO,outline=(0,0,0)); d.ellipse([50,168,62,180],fill=BK)
        ptx(d,135,170,'FREE',32+p,BK,sh=None); ptx(d,135,198,'TO PLAY',16,BD,sh=None)
        for i,(nm,x) in enumerate((('PC',50),('PS5',135),('XBOX',220))):
            d.rectangle([x-34,230,x+34,252],fill=BK,outline=EM,width=2); ptx(d,x,241,nm,11,SK,sh=None)
        ptx(d,135,112,'DIVENTA GRATIS',13,GO)
    elif k=='story':
        for i,(nm,x,n) in enumerate((('ATTO 5',70,0),('ATTO 6',200,1))):
            d.rectangle([x-52,130,x+52,206],fill=(34,22,26),outline=EM,width=2); ptx(d,x,152,nm,13,SK); 
            for q in range(3): d.rectangle([x-34+q*26,170,x-16+q*26,192],fill=BN,outline=(0,0,0))
        ptx(d,70,226,'24',22,GO); ptx(d,70,248,'NUOVE AREE',8,SK); ptx(d,200,226,'18',22,RE); ptx(d,200,248,'NUOVI BOSS',8,SK)
        ptx(d,135,104,'LA STORIA SI CHIUDE',11,GO); ptx(d,135,281,'CAMPAGNA COMPLETA AL LANCIO 1.0',8,SK)
    elif k=='classes':
        d.rectangle([14,120,130,246],fill=(28,16,22),outline=(120,70,200),width=2); d.rectangle([140,120,256,246],fill=(36,16,14),outline=EM,width=2)
        hood(d,72,160,(30,22,48),1.2); dagger(d,100,190,1.2); ptx(d,72,134,'SHADOW',11,(190,150,255))
        hood(d,198,160,(110,40,40),1.2,eye=(255,220,100)); sword(d,226,212,1); ptx(d,198,134,'DUELIST',11,GO)
        ptx(d,72,236,'FURTIVITÀ',8,SK,sh=None); ptx(d,198,236,'POSIZIONI',8,SK,sh=None)
        ptx(d,135,104,'2 NUOVE CLASSI',12,GO); ptx(d,135,281,'PUGNALI E TRAPPOLE  ·  SPADA E STANCE',8,SK)
    elif k=='tree':
        nodes=[(135,150),(95,180),(175,180),(60,214),(135,214),(210,214),(95,246),(175,246)]
        for a,b in ((0,1),(0,2),(1,3),(1,4),(2,4),(2,5),(4,6),(4,7)): d.line([nodes[a],nodes[b]],fill=BN,width=2)
        for i,(x,y) in enumerate(nodes):
            on=(int(lt*2.2)>=i); c=GO if on else (60,48,50); d.ellipse([x-8,y-8,x+8,y+8],fill=c,outline=(0,0,0),width=2)
        ptx(d,135,112,'ALBERO PASSIVO RIVISTO',11,GO); ptx(d,135,281,'RITOCCHI ALLE CLASSI E NUOVI OGGETTI',8,SK)
def scene16(d,sc,lt,kick,t,sp):
    k=sc['kind']; abyss(d,t)
    if k=='hook':
        beam(d,135,t,GO,90); hood(d,135,104,(30,22,36),1.7)
        ptx(d,135,222,'PATH OF EXILE 2',17,SK); ptx(d,135,250,'GRATIS!',26-int(kick),GO if int(lt*4)%2 else RE)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,GO); d.rectangle([135-8+a,172,135+8+a,182],fill=GO); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene16
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),BK); d=ImageDraw.Draw(img); abyss(d,1.0); d.rectangle([0,26,PW,150],fill=BK)
    d.rectangle([0,0,PW,25],fill=BK); ptx(d,8,13,'LEVELUP',15,GO,'lm')
    ptx(d,135,52,'PATH OF EXILE 2',18,SK); ptx(d,135,96,'GRATIS',38,GO); ptx(d,135,134,'DAL 11 DICEMBRE',14,RE)
    beam(d,135,1.0,GO,170); hood(d,135,190,(30,22,36),1.7)
    ptx(d,135,340,'FREE-TO-PLAY',22,GO); ptx(d,135,372,'PC · PS5 · XBOX',14,SK); ptx(d,135,402,'VERSIONE 1.0',16,SK); ptx(d,135,458,'LEVELUP',22,GO)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
