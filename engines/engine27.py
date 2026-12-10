import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
S0=(8,28,52); S1=(14,70,100); MG=(255,80,170); TL=(60,235,225); GL=(255,210,60); DK=(4,14,30)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(S0[i]+(S1[i]-S0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(5)
    for i in range(50):
        x=rnd.randint(0,PW); y=rnd.randint(30,255)
        if (i+int(t*4))%5: d.rectangle([x,y,x+1,y+1],fill=WH if i%3 else TL)
    d.ellipse([-30,236,120,330],fill=(30,120,150),outline=(10,50,70)); d.ellipse([190,248,320,340],fill=(120,50,120),outline=(60,20,60))
    d.rectangle([0,262,PW,PH],fill=(10,24,50)); d.rectangle([0,262,PW,265],fill=TL)
def robot(d,x,y,t,s=1.0):
    f=int(math.sin(t*6)*3*s)
    d.rectangle([x-14*s,y-12*s+f,x+14*s,y+14*s+f],fill=(235,240,250),outline=(0,0,0),width=2)
    d.rectangle([x-10*s,y-6*s+f,x+10*s,y+4*s+f],fill=(20,40,80)); d.rectangle([x-6*s,y-3*s+f,x-3*s,y+f],fill=TL); d.rectangle([x+3*s,y-3*s+f,x+6*s,y+f],fill=TL)
    d.rectangle([x-1*s,y-20*s+f,x+1*s,y-12*s+f],fill=(0,0,0)); d.ellipse([x-4*s,y-25*s+f,x+4*s,y-18*s+f],fill=MG,outline=(0,0,0))
    d.rectangle([x-20*s,y-4*s+f,x-14*s,y+8*s+f],fill=(200,205,225),outline=(0,0,0)); d.rectangle([x+14*s,y-4*s+f,x+20*s,y+8*s+f],fill=(200,205,225),outline=(0,0,0))
    d.rectangle([x-10*s,y+14*s+f,x-3*s,y+22*s],fill=(200,205,225),outline=(0,0,0)); d.rectangle([x+3*s,y+14*s+f,x+10*s,y+22*s],fill=(200,205,225),outline=(0,0,0))
def trophy(d,x,y,s=1.0):
    d.polygon([(x-14*s,y-14*s),(x+14*s,y-14*s),(x+9*s,y+4*s),(x-9*s,y+4*s)],fill=GL,outline=(0,0,0)); d.rectangle([x-3*s,y+4*s,x+3*s,y+14*s],fill=GL,outline=(0,0,0)); d.rectangle([x-12*s,y+14*s,x+12*s,y+19*s],fill=(150,100,30),outline=(0,0,0))
def card(d,x,y,w,h,col,txt,sz=9,tc=WH):
    d.rectangle([x-w//2,y-h//2,x+w//2,y+h//2],fill=col,outline=WH,width=2); ptx(d,x,y,txt,sz,tc,sh=None)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        robot(d,int(300-lt/2.6*165),180,t,1.8); trophy(d,60,150,1.4); ptx(d,135,108,'GIOCO DELL\'ANNO',12,GL); ptx(d,135,281,'TGA 2024',8,WH)
    elif k=='astro':
        robot(d,135,185,t,2.0); ptx(d,135,104,'15 DICEMBRE',16,GL); card(d,135,244,150,22,MG,'PS5 · EXTRA E PREMIUM',9); ptx(d,135,281,'CATALOGO PS PLUS',8,WH)
    elif k=='mass':
        for i,x in enumerate((60,135,210)):
            d.ellipse([x-26,150,x+26,202],fill=((60,140,230),(200,90,60),(90,200,120))[i],outline=(0,0,0),width=2); ptx(d,x,176,str(i+1),16,WH)
        ptx(d,135,112,'3 CAMPAGNE',14,TL); ptx(d,135,230,'TRILOGIA DI SHEPARD',10,WH); ptx(d,135,281,'VERSIONE PS4 · 15 DICEMBRE',8,WH)
    elif k=='dyn':
        d.rectangle([128,125,142,225],fill=(160,120,70),outline=(0,0,0)); d.polygon([(124,125),(146,125),(135,92)],fill=(220,225,235),outline=(0,0,0))
        d.rectangle([70,150,128,190],fill=(200,40,50),outline=(0,0,0),width=2); ptx(d,99,170,'三',16,GL) if False else None
        ptx(d,135,246,'CINA DEI TRE REGNI',10,GL); ptx(d,135,281,'PS5 · 15 DICEMBRE',8,WH)
    elif k=='prem':
        d.rectangle([40,130,230,150],fill=GL,outline=(0,0,0),width=2); ptx(d,135,140,'SOLO PREMIUM',11,(60,30,10),sh=None)
        card(d,80,200,76,70,(50,80,200),'PS2',16); card(d,190,200,76,70,(200,70,60),'TETRIS',12)
        ptx(d,80,246,'RATCHET',8,WH); ptx(d,190,246,'FOREVER',8,WH); ptx(d,135,281,'CLASSICI · 15 DICEMBRE',8,WH)
    elif k=='marvel':
        d.rectangle([50,130,220,244],fill=(240,240,250),outline=(0,0,0),width=3); d.rectangle([50,130,220,156],fill=MG,outline=(0,0,0),width=3)
        ptx(d,135,143,'DICEMBRE',11,WH,sh=None); ptx(d,135,200,'22',40,(40,20,70),sh=None)
        ptx(d,135,108,'POI ARRIVA',12,GL); ptx(d,135,281,'MARVEL COSMIC INVASION',8,WH)
def header(d,sc):
    panel(d,10,32,260,62,DK,TL); ptx(d,18,47,'NEWS GIOCHI',9,WH,'lm')
def scene27(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        robot(d,135,150,t,1.8); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else:
        header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene27; E7.scene=scene27
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),S0); d=ImageDraw.Draw(img); bg(d,0.3); d.rectangle([0,262,PW,PH],fill=(10,24,50)); d.rectangle([0,262,PW,266],fill=TL)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GOTY',40,GL); ptx(d,135,100,'NEL PS PLUS',28,WH); robot(d,135,195,0.5,2.6); trophy(d,45,235,1.3)
    ptx(d,135,330,'DAL 15 DICEMBRE',20,TL); ptx(d,135,366,'EXTRA E PREMIUM',18,MG); ptx(d,135,410,'+ MASS EFFECT',16,WH); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
