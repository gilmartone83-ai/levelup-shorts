import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
A0=(34,36,44); A1=(58,60,72); OR=(255,140,30); YL=(255,214,40); RD=(230,40,50); GN=(70,200,110); DK=(14,14,20)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(A0[i]+(A1[i]-A0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    off=int(t*60)%24
    for y in range(26-24+off,262,24): d.rectangle([4,y,10,y+11],fill=(230,230,235)); d.rectangle([PW-11,y,PW-5,y+11],fill=(230,230,235))
    for y in range(26-24+off,262,24):
        d.rectangle([0,y,3,y+11],fill=RD); d.rectangle([PW-4,y,PW,y+11],fill=RD)
    d.rectangle([0,262,PW,PH],fill=(22,22,30)); d.rectangle([0,262,PW,265],fill=OR)
def car(d,x,y,col=OR,s=1.0,flip=False):
    d.rectangle([x-9*s,y-18*s,x+9*s,y+18*s],fill=col,outline=(0,0,0),width=2)
    d.rectangle([x-6*s,y-8*s,x+6*s,y+4*s],fill=(30,40,70),outline=(0,0,0)); d.rectangle([x-12*s,y-14*s,x-9*s,y-6*s],fill=(10,10,10)); d.rectangle([x+9*s,y-14*s,x+12*s,y-6*s],fill=(10,10,10))
    d.rectangle([x-12*s,y+6*s,x-9*s,y+14*s],fill=(10,10,10)); d.rectangle([x+9*s,y+6*s,x+12*s,y+14*s],fill=(10,10,10)); d.rectangle([x-5*s,y-18*s,x+5*s,y-15*s],fill=YL)
def flag(d,x,y,w=60,h=36):
    n=6; c=w//n
    for i in range(n):
        for j in range(4): d.rectangle([x+i*c,y+j*h//4,x+i*c+c-1,y+j*h//4+h//4-1],fill=WH if (i+j)%2 else (0,0,0))
    d.rectangle([x-3,y,x,y+h+30],fill=(190,190,200))
def listart(d,sc,lt,t):
    items=sc['items']
    for i,(nm,col) in enumerate(items):
        y=130+i*30
        if lt>i*0.35:
            d.rectangle([20,y-12,250,y+12],fill=(24,26,36),outline=col,width=2); d.rectangle([20,y-12,28,y+12],fill=col); ptx(d,139,y,nm,10,WH,sh=None)
    ptx(d,135,104,sc['title'],13,YL)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        car(d,int(60+lt/2.6*150),150+int(math.sin(t*6)*4),OR,2.2); ptx(d,135,100,'GT7',24,YL); ptx(d,135,281,'UPDATE GRATIS · 10 DICEMBRE',8,WH)
    elif k=='list': listart(d,sc,lt,t); ptx(d,135,281,sc['foot'],8,WH)
    elif k=='family':
        for i,x in enumerate((60,135,210)):
            d.ellipse([x-18,150,x+18,186],outline=(GN,YL,OR)[i],width=4)
        car(d,int(30+lt*60)%240+15,168,GN,1.0)
        d.rectangle([108,206,162,240],fill=(230,230,240),outline=(0,0,0),width=2); d.rectangle([111,214,159,237],fill=OR); d.rectangle([108,206,162,212],fill=(255,255,255))
        ptx(d,135,104,'MODALITÀ FAMIGLIA',13,YL); ptx(d,135,254,'ANELLI E SUCCO',10,CY); ptx(d,135,281,'SFIDE PER TUTTI',8,WH)
    elif k=='ring':
        d.ellipse([40,128,230,236],outline=(90,92,105),width=14); d.ellipse([40,128,230,236],outline=(230,230,235),width=1)
        a=t*3; cx=int(135+math.cos(a)*90); cy=int(182+math.sin(a)*48); d.ellipse([cx-5,cy-5,cx+5,cy+5],fill=OR,outline=(0,0,0))
        for i,(x,y) in enumerate(((60,150),(215,160),(150,226),(70,215))): d.polygon([(x,y-8),(x+6,y+4),(x-6,y+4)],fill=(220,110,30),outline=(0,0,0))
        flag(d,126,170,28,16); ptx(d,135,104,'AUTUMN RING',13,YL); ptx(d,135,254,'TORNA, NUOVO TRACCIATO',9,CY); ptx(d,135,281,'PIÙ GRANDE',8,WH)
    elif k=='free':
        flag(d,95,130,80,48); ptx(d,135,104,'GRATIS',16,YL); ptx(d,135,214,'PER CHI HA GT7',11,WH); ptx(d,135,236,'SU PS5',14,CY); ptx(d,135,281,'AGGIORNAMENTO DI FINE 2026',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,OR); ptx(d,18,47,'NEWS GIOCHI',9,WH,'lm')
def scene28(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell': car(d,135,160,OR,2.4); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene28; E7.scene=scene28
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),A0); d=ImageDraw.Draw(img); bg(d,0.2)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GT7',40,YL); ptx(d,135,100,'7 AUTO NUOVE',26,WH); car(d,135,190,OR,3.2); flag(d,205,150,40,24)
    ptx(d,135,330,'UPDATE GRATIS',20,OR); ptx(d,135,366,'MODALITÀ FAMIGLIA',16,WH); ptx(d,135,410,'AUTUMN RING',22,YL); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
