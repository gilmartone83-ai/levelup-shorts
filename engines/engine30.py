import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
D0=(20,44,48); D1=(120,70,60); FG=(14,30,26); AMB=(255,170,60); BR=(150,100,60); DK=(8,16,16); SEA=(40,110,170)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(D0[i]+(D1[i]-D0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    d.ellipse([205,150,245,190],fill=(255,200,110)); 
    rnd=random.Random(3)
    for i in range(14):
        x=i*20+rnd.randint(-4,4); h=rnd.randint(40,80)
        d.polygon([(x,262),(x+10,262-h),(x+20,262)],fill=FG)
    d.rectangle([0,262,PW,PH],fill=(10,22,20)); d.rectangle([0,262,PW,265],fill=AMB)
def deer(d,x,y,s=1.0,fl=False):
    k=-1 if fl else 1
    def P(pts,fill): d.polygon([(x+k*px*s,y+py*s) for px,py in pts],fill=fill,outline=(0,0,0))
    for lx in (-15,-9,9,15): d.rectangle([x+lx*s-2*s,y+6*s,x+lx*s+2*s,y+22*s],fill=(90,55,30),outline=(0,0,0))
    d.ellipse([x-21*s,y-9*s,x+21*s,y+11*s],fill=BR,outline=(0,0,0),width=2)
    P([(12,-6),(16,-20),(28,-24),(30,-12),(22,0)],BR)
    P([(24,-28),(40,-26),(44,-19),(34,-15),(26,-17)],BR)
    P([(24,-28),(22,-34),(28,-30)],BR)
    d.rectangle([x+k*33*s,y-24*s,x+k*35*s,y-22*s],fill=(0,0,0)); d.rectangle([x+k*43*s,y-21*s,x+k*45*s,y-19*s],fill=(0,0,0))
    AC=(240,225,185); w=max(2,int(2*s))
    for pts in (((26,-28),(22,-42),(14,-56)),((22,-38),(10,-44),(2,-52)),((26,-28),(30,-44),(38,-58)),((30,-44),(42,-50),(48,-58)),((24,-36),(18,-50),(20,-62))):
        d.line([(x+k*px*s,y+py*s) for px,py in pts],fill=AC,width=w)
def finder(d,t,cx=135,cy=170,w=100,h=70):
    c=(255,255,255); L=14
    for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)):
        x=cx+sx*w; y=cy+sy*h
        d.line([(x,y),(x-sx*L,y)],fill=c,width=2); d.line([(x,y),(x,y-sy*L)],fill=c,width=2)
    d.line([(cx-6,cy),(cx+6,cy)],fill=c); d.line([(cx,cy-6),(cx,cy+6)],fill=c)
    if int(t*2)%2==0: d.ellipse([cx+w-30,cy-h+4,cx+w-22,cy-h+12],fill=RE)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        deer(d,150,218,1.7); finder(d,t,135,192,105,80); ptx(d,135,100,'CERVO LEGGENDARIO',12,AMB); ptx(d,135,281,'NIENTE ICONA SULLA MAPPA',8,WH)
    elif k=='msg':
        d.rectangle([60,120,210,220],fill=(24,30,40),outline=WH,width=2); d.rectangle([66,130,170,156],fill=(60,120,200),outline=(0,0,0)); ptx(d,118,143,'BRET VOGEL',9,WH,sh=None)
        d.rectangle([100,166,204,200],fill=(70,200,120),outline=(0,0,0)); ptx(d,152,183,'FOTO SNAPMATIC',8,(0,30,10),sh=None)
        ptx(d,135,104,'NUOVO MESSAGGIO',11,AMB); ptx(d,135,281,'UN CERVO FUORI DAL COMUNE',8,WH)
    elif k=='nomap':
        d.rectangle([50,120,220,230],fill=(30,50,60),outline=WH,width=2)
        for i in range(5): d.line([(50,130+i*22),(220,130+i*22)],fill=(40,70,80)); d.line([(70+i*36,120),(70+i*36,230)],fill=(40,70,80))
        ptx(d,135,175,'?',40,AMB if int(t*3)%2 else WH); ptx(d,135,104,'NESSUN SEGNALINO',12,AMB); ptx(d,135,281,'DEVI TROVARLO DA SOLO',8,WH)
    elif k=='where':
        d.rectangle([20,120,100,240],fill=SEA,outline=(0,0,0),width=2); ptx(d,60,180,'ACQUA',10,WH,sh=None)
        d.rectangle([100,120,180,240],fill=(60,110,60),outline=(0,0,0),width=2)
        d.rectangle([180,120,250,240],fill=(80,80,90),outline=(0,0,0),width=2); ptx(d,215,180,'AUTO-',8,WH,sh=None); ptx(d,215,192,'STRADA',8,WH,sh=None)
        d.rectangle([128,160,152,184],fill=AMB,outline=(0,0,0)); ptx(d,140,172,'?',12,(0,0,0),sh=None)
        ptx(d,135,104,'DINTORNI DI GRAYSON',11,AMB); ptx(d,135,281,'TRA ACQUA E AUTOSTRADA',8,WH)
    elif k=='shore':
        d.rectangle([0,150,270,170],fill=SEA); 
        for i in range(8): d.rectangle([i*36+int(t*20)%36,158,i*36+int(t*20)%36+18,160],fill=(120,180,230))
        deer(d,int(40+lt*50),215,1.4); d.polygon([(220,185),(250,185),(235,160)],fill=FG)
        ptx(d,135,104,'PARTI DALLA RIVA',12,AMB); ptx(d,135,248,'POI VAI VERSO L\'INTERNO',9,CY); ptx(d,135,281,'IL PUNTO PUÒ CAMBIARE',8,WH)
    elif k=='pick':
        deer(d,100,212,1.5); d.rectangle([166,176,236,210],fill=(230,230,240),outline=(0,0,0),width=2); d.rectangle([176,164,206,176],fill=(200,200,215),outline=(0,0,0))
        for wx in (182,222): d.ellipse([wx-7,206,wx+7,220],fill=(15,15,20),outline=(120,120,130))
        ptx(d,135,104,'NIENTE TRASPORTO',12,AMB); ptx(d,135,248,'BRET LO RITIRA LUI',10,CY); ptx(d,135,281,'NON CARICARLO IN AUTO',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,AMB); ptx(d,18,47,'GTA 6 CONSIGLI',9,WH,'lm')
def scene30(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell': deer(d,135,205,1.8); finder(d,t,135,180,110,85); button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene30; E7.scene=scene30
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),D0); d=ImageDraw.Draw(img); bg(d,0.3); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'CERVO',36,AMB); ptx(d,135,98,'LEGGENDARIO',24,WH); deer(d,140,222,1.9); finder(d,0,135,190,115,85)
    ptx(d,135,330,'GTA 6: DOVE TROVARLO',18,CY); ptx(d,135,366,'MISSIONE DI BRET',18,WH); ptx(d,135,410,'NIENTE ICONA',22,AMB); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
