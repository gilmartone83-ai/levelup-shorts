import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
N0=(6,10,34); N1=(16,26,70); RD=(240,40,60); BL=(50,120,255); GRY=(70,78,110); DK=(4,6,22)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(N0[i]+(N1[i]-N0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    ph=int(t*6)%2
    d.polygon([(0,26),(110,26),(0,150)],fill=(60,20,40) if ph else (18,30,90)); d.polygon([(PW,26),(160,26),(PW,150)],fill=(18,30,90) if ph else (60,20,40))
    d.rectangle([0,262,PW,299],fill=(20,22,40)); d.rectangle([0,262,PW,265],fill=(240,200,60))
    for x in range(0,PW,30): d.rectangle([x+int(-t*20)%30,293,x+int(-t*20)%30+14,295],fill=(200,200,210))
def car(d,x,y,t,s=1.0,on=True):
    d.rectangle([x-34*s,y-4*s,x+34*s,y+14*s],fill=(240,240,250),outline=(0,0,0),width=2)
    d.rectangle([x-20*s,y-16*s,x+18*s,y-4*s],fill=(30,40,80),outline=(0,0,0),width=2)
    d.rectangle([x-34*s,y+4*s,x+34*s,y+9*s],fill=(20,20,30))
    ph=int(t*8)%2
    cl,cr=((RD,BL) if ph else (BL,RD)) if on else (GRY,GRY)
    d.rectangle([x-14*s,y-22*s,x-1*s,y-16*s],fill=cl,outline=(0,0,0)); d.rectangle([x+1*s,y-22*s,x+14*s,y-16*s],fill=cr,outline=(0,0,0))
    for wx in (-22,22): d.ellipse([x+wx*s-7*s,y+8*s,x+wx*s+7*s,y+22*s],fill=(15,15,20),outline=(120,120,130))
    if on and s<2.2:
        for i in range(3): d.arc([x-24*s-i*8,y-34*s-i*6,x+24*s+i*8,y+8*s+i*6],200,340,fill=(255,230,120) if (i+int(t*8))%2 else RD,width=1)
def stick(d,x,y,dr,press=False,hold=False):
    d.ellipse([x-30,y-30,x+30,y+30],fill=(30,34,60),outline=WH,width=2)
    ox,oy={'u':(0,-12),'d':(0,12),'n':(0,0)}[dr]
    d.ellipse([x-18+ox,y-18+oy+(3 if press else 0),x+18+ox,y+18+oy+(3 if press else 0)],fill=(RD if hold else (90,100,150)),outline=(0,0,0),width=2)
    if dr=='u': d.polygon([(x-6,y-38),(x+6,y-38),(x,y-48)],fill=YE)
    if dr=='d': d.polygon([(x-6,y+38),(x+6,y+38),(x,y+48)],fill=YE)
def art26(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        car(d,int(300-lt/2.6*200),190,t,2.0); ptx(d,135,112,'SIRENA',22,YE); ptx(d,135,281,'UN SOLO TASTO: L3',8,WH)
    elif k=='click':
        stick(d,135,185,'n',press=int(t*4)%2==0); car(d,135,130,t,1.0,on=int(t*2)%2==0)
        ptx(d,135,108,'CLICK',12,YE,sh=None) if False else None
        ptx(d,135,248,'CLICK L3 / LS',12,CY); ptx(d,135,281,'SIRENA + LAMPEGGIANTI ON/OFF',8,WH)
    elif k=='hold':
        stick(d,135,185,'n',press=True,hold=True); car(d,135,130,t,1.0)
        w=int(min(1,lt/1.5)*120); d.rectangle([75,236,195,244],fill=(30,30,50),outline=WH); d.rectangle([75,236,75+w,244],fill=RD)
        ptx(d,135,256,'TIENI PREMUTO L3',11,YE); ptx(d,135,281,'TONO PRIORITARIO',8,WH)
    elif k=='yelp':
        stick(d,135,190-int(abs(math.sin(t*5))*0),'u',press=True,hold=True); car(d,135,125,t,1.0)
        ptx(d,135,252,'TIENI L3 + SU',12,YE); ptx(d,135,281,'TONO YELP',8,WH)
    elif k=='horn':
        stick(d,135,180,'d'); car(d,135,125,t,1.0,on=False)
        for i in range(3): d.arc([170+i*10,100-i*6,200+i*10,140+i*6],300,60,fill=YE,width=2)
        ptx(d,135,252,'STICK IN GIÙ',12,YE); ptx(d,135,281,'CLACSON NORMALE',8,WH)
    elif k=='nolight':
        car(d,135,162,t,1.5,on=int(t*3)%2==0)
        d.rectangle([60,204,210,240],fill=(40,10,20),outline=RD,width=2); ptx(d,135,222,'SOLO LAMPEGGIANTI?',11,RD)
        ptx(d,135,100,'ANCORA NO',20,YE); ptx(d,135,281,'NESSUN COMANDO CONFERMATO',8,WH)
def header26(d,sc):
    panel(d,10,32,260,62,DK,RD); ptx(d,18,47,'GTA 6 CONSIGLI',9,WH,'lm')
def scene26(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        car(d,135,150,t,1.6); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else:
        header26(d,sc); art26(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene26; E7.scene=scene26
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),N0); d=ImageDraw.Draw(img); bg(d,0.1); d.rectangle([0,262,PW,PH],fill=(20,22,40)); d.rectangle([0,262,PW,266],fill=(240,200,60))
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'SIRENA',40,YE); ptx(d,135,100,'GTA 6',34,WH); car(d,110,190,0.1,2.4); stick(d,225,238,'n',press=True,hold=True)
    ptx(d,135,330,'POLIZIA: COME SI USA',16,CY); ptx(d,135,366,'3 SUONI + CLACSON',20,RE); ptx(d,135,414,'CON L3 / LS',22,YE); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
