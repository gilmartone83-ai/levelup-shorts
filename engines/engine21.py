import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
WB=(0,85,170); OR=(255,136,0); BKK=(0,0,0); LG=(170,170,170); CRM=(238,230,200); DKB=(0,40,100)
def desk(d,t):
    d.rectangle([0,26,PW,262],fill=WB)
    for i in range(6):
        x=(i*52+int(t*6))%320-30; d.rectangle([x,230+(i%2)*10,x+20,238+(i%2)*10],fill=(0,70,150))
    d.rectangle([0,262,PW,PH],fill=BKK); d.rectangle([0,262,PW,266],fill=OR); d.rectangle([0,296,PW,299],fill=OR)
def window(d,x,y,w,h,title):
    d.rectangle([x,y,x+w,y+h],fill=WH,outline=BKK,width=2); d.rectangle([x,y,x+w,y+12],fill=OR); d.rectangle([x+2,y+2,x+10,y+10],fill=WH,outline=BKK)
    d.rectangle([x+w-12,y+2,x+w-3,y+10],fill=WH,outline=BKK); ptx(d,x+w//2,y+7,title,7,BKK,sh=None)
def header(d,sc,lt):
    panel(d,10,32,260,62,BKK,OR); ptx(d,18,47,'RETROGAMING · AMIGA',9,WH,'lm'); ptx(d,252,47,sc.get('badge','NEWS'),9,OR,'rm')
def floppy(d,x,y,s=1.0,col=(40,40,50)):
    w=int(30*s); d.rectangle([x-w//2,y,x+w//2,y+w],fill=col,outline=BKK,width=2); d.rectangle([x-w//3,y,x+w//3,y+int(w*0.4)],fill=LG,outline=BKK); d.rectangle([x-w//4,y+int(w*0.6),x+w//4,y+w-2],fill=WH,outline=BKK); d.rectangle([x+w//5,y+2,x+w//5+3,y+int(w*0.3)],fill=BKK)
def keyboard(d,x,y,w,t):
    d.rectangle([x,y,x+w,y+34],fill=CRM,outline=BKK,width=2)
    for r in range(3):
        for c in range(int(w/9)-1): d.rectangle([x+5+c*9,y+4+r*9,x+11+c*9,y+9+r*9],fill=LG if (c+r+int(t*3))%7 else OR,outline=BKK)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='replica':
        keyboard(d,40,176,190,lt); d.rectangle([60,140,210,176],fill=CRM,outline=BKK,width=2); d.rectangle([70,146,150,170],fill=DKB); ptx(d,110,158,'THEA1200',9,WH,sh=None)
        d.rectangle([170,150,200,162],fill=BKK); ptx(d,135,104,'RICREATA DA RETRO GAMES',10,OR); ptx(d,135,236,'REPLICA DELL\'AMIGA 1200',10,WH); ptx(d,135,281,'A GRANDEZZA REALE',8,WH)
    elif k=='date':
        window(d,50,122,170,100,'DATA'); ptx(d,135,162,'15',34,WB,sh=None); ptx(d,135,198,'DICEMBRE 2026',10,BKK,sh=None)
        ptx(d,135,246,'PRIMA ERA IL 4 DICEMBRE',9,WH); ptx(d,135,281,'USCITA IN TUTTO IL MONDO',8,WH); ptx(d,135,104,'SLITTA ANCORA',12,OR)
    elif k=='games':
        window(d,36,122,198,114,'GIOCHI'); 
        for i,n in enumerate(('TURRICAN','DEFENDER OF THE CROWN','25 GIOCHI PRECARICATI')): ptx(d,135,144+i*22,n,9 if i<2 else 10,WB if i==2 else BKK,sh=None)
        floppy(d,70,206,.7); floppy(d,200,206,.7,(120,40,40)); ptx(d,135,104,'GIOCHI GIÀ DENTRO',11,OR); ptx(d,135,281,'CON TURRICAN E ALTRI CLASSICI',8,WH)
    elif k=='gift':
        floppy(d,135,124,2.2,(40,40,60)); ptx(d,135,206,'DAMOCLES',14,OR); ptx(d,135,226,'MERCENARY II',11,WH)
        d.rectangle([80,240,190,256],fill=OR,outline=BKK,width=2); ptx(d,135,248,'GRATIS',10,BKK,sh=None)
        ptx(d,135,112,'REGALO AL LANCIO',11,OR); ptx(d,135,281,'DOWNLOAD PER CHI LO COMPRA',8,WH)
def scene21(d,sc,lt,kick,t,sp):
    k=sc['kind']; desk(d,t)
    if k=='hook':
        window(d,50,100,170,110,'AMIGA'); ptx(d,135,150,'1200',32-int(kick),WB,sh=None); ptx(d,135,184,'TORNA!',16,RE if int(lt*4)%2 else BKK,sh=None)
        ptx(d,135,236,'SLITTA ANCORA',14,WH)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,OR); d.rectangle([135-8+a,172,135+8+a,182],fill=OR); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene21
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),BKK); d=ImageDraw.Draw(img); desk(d,1.0); d.rectangle([0,26,PW,150],fill=BKK)
    d.rectangle([0,0,PW,25],fill=BKK); ptx(d,8,13,'LEVELUP',15,OR,'lm')
    ptx(d,135,52,'RETROGAMING',16,WH); ptx(d,135,94,'AMIGA 1200',26,OR); ptx(d,135,130,'TORNA!',20,WH)
    keyboard(d,40,196,190,1); d.rectangle([60,160,210,196],fill=CRM,outline=BKK,width=2); d.rectangle([70,166,150,190],fill=DKB); ptx(d,110,178,'THEA1200',9,WH,sh=None)
    ptx(d,135,340,'USCITA 15 DICEMBRE',18,OR); ptx(d,135,372,'25 GIOCHI INCLUSI',14,WH); ptx(d,135,402,'DAMOCLES GRATIS',14,(120,200,255)); ptx(d,135,458,'LEVELUP',22,OR)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
