import math, random
import numpy as np
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
G0=(6,34,26); G1=(18,70,50); GD=(255,196,40); GB=(60,200,110); DK=(8,24,20)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(G0[i]+(G1[i]-G0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(3)
    for i in range(22):
        x=rnd.randint(8,PW-8); sp=20+rnd.randint(0,30); y=(30+rnd.randint(0,230)+t*sp)%240+30
        d.rectangle([x,int(y),x+3,int(y)+3],fill=GD)
    d.rectangle([0,262,PW,299],fill=(10,40,30)); d.rectangle([0,262,PW,265],fill=(40,130,90))
def bill(d,x,y,w=34,h=18):
    d.rectangle([x,y,x+w,y+h],fill=GB,outline=(0,0,0),width=2); ptx(d,x+w/2,y+h/2,'$',h-6,(10,60,30),sh=None)
def bag(d,x,y,r,t):
    d.ellipse([x-r,y-r+6,x+r,y+r],fill=(150,100,50),outline=(0,0,0),width=2); d.polygon([(x-r//2,y-r+8),(x+r//2,y-r+8),(x+4,y-r-6),(x-4,y-r-6)],fill=(150,100,50),outline=(0,0,0))
    ptx(d,x,y+4,'$',int(r*1.1),GD)
def vcar(d,x,y,col):
    d.rectangle([x-24,y-9,x+24,y+6],fill=col,outline=(0,0,0)); d.rectangle([x-12,y-18,x+12,y-9],fill=tuple(min(255,c+40) for c in col),outline=(0,0,0))
    d.rectangle([x-22,y+6,x-12,y+12],fill=(20,20,20)); d.rectangle([x+12,y+6,x+22,y+12],fill=(20,20,20))
def vault(d,x,y,r,op):
    d.ellipse([x-r,y-r,x+r,y+r],fill=(110,120,135),outline=(0,0,0),width=3); d.ellipse([x-r+8,y-r+8,x+r-8,y+r-8],fill=(80,90,105),outline=(0,0,0),width=2)
    for k in range(6):
        a=op*2+k*math.pi/3; d.line([(x,y),(x+int((r-10)*math.cos(a)),y+int((r-10)*math.sin(a)))],fill=GD,width=3)
    d.ellipse([x-8,y-8,x+8,y+8],fill=GD,outline=(0,0,0))
def art24(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        bag(d,135,176,42,t)
        for i in range(5):
            a=t*2+i*1.256; bill(d,int(135+math.cos(a)*86)-17,int(170+math.sin(a)*36)-9)
        ptx(d,135,112,'SOLDI VELOCI',14,GD)
    elif k=='ch1':
        d.rectangle([90,170,180,230],fill=(120,70,40),outline=(0,0,0),width=3)
        for i in range(4):
            xo=int(lt*60)+i*18; yo=int(lt*30)*(i%2*2-1)
            bill(d,100+xo,160-int(lt*20)+(i%3)*10)
        if int(lt*4)%2: ptx(d,135,120,'X',40,RE)
        ptx(d,135,281,'A FINE CAPITOLO 1',8,WH)
    elif k=='derby':
        sh=int(math.sin(t*30)*2) if lt>1.2 else 0
        vcar(d,int(60+min(lt,1.2)*55)+sh,220,(220,60,60)); vcar(d,int(210-min(lt,1.2)*55)-sh,220,(60,120,230))
        if lt>1.2:
            for i in range(8): a=i*.8+t*9; d.rectangle([int(135+math.cos(a)*18),int(205+math.sin(a)*14),int(135+math.cos(a)*18)+3,int(205+math.sin(a)*14)+3],fill=YE)
        ptx(d,135,125,'AMBROSIA RACEWAY',11,WH); ptx(d,135,281,'ZERO POLIZIA',8,WH)
    elif k=='boar':
        d.ellipse([95,200,175,240],fill=(110,70,45),outline=(0,0,0),width=2); d.ellipse([160,205,190,232],fill=(130,85,55),outline=(0,0,0),width=2)
        d.rectangle([183,222,192,226],fill=WH); d.rectangle([170,208,174,212],fill=(0,0,0))
        for x in (105,150): d.rectangle([x,238,x+6,252],fill=(70,45,30))
        cx,cy=175,215; d.ellipse([cx-26,cy-26,cx+26,cy+26],outline=RE,width=2); d.line([(cx-34,cy),(cx+34,cy)],fill=RE,width=2); d.line([(cx,cy-34),(cx,cy+34)],fill=RE,width=2)
        if lt>1.4: ptx(d,175,170-int((lt-1.4)*20),'2.500 $',13,GD)
        ptx(d,135,120,'CACCIA DI BRET',11,WH); ptx(d,135,281,'SOLO JASON',8,WH)
    elif k=='bank':
        d.rectangle([60,196,210,262],fill=(210,205,190),outline=(0,0,0),width=2); d.polygon([(52,196),(218,196),(135,160)],fill=(170,165,150),outline=(0,0,0))
        for x in (76,106,146,176): d.rectangle([x,204,x+8,258],fill=(240,235,220),outline=(0,0,0))
        ptx(d,135,184,'BANK',11,(60,50,30),sh=None)
        d.rectangle([118,226,152,262],fill=(80,60,40),outline=(0,0,0))
        bill(d,218,206+int(math.sin(t*6)*3)); d.rectangle([224,212,230,218],fill=(60,120,255)) if int(t*4)%2 else None
        ptx(d,135,120,'DYE PACK JAMMER',11,CY); ptx(d,135,281,'BANCHE PICCOLE',8,WH)
    elif k=='vault':
        if lt<1.6:
            x=int(-40+lt/1.6*170); d.rectangle([x-34,214,x+34,244],fill=(235,235,240),outline=(0,0,0),width=2); d.rectangle([x+20,206,x+38,230],fill=(200,205,215),outline=(0,0,0))
            for wx in (x-22,x+18): d.ellipse([wx-7,238,wx+7,252],fill=(20,20,20))
            ptx(d,135,125,'FURGONE BLINDATO',11,WH)
        else:
            op=(lt-1.6)*3; vault(d,135,190,50,op)
            if lt>2.2:
                for i in range(4): bill(d,60+i*40,150-int(math.sin(t*5+i)*4))
            ptx(d,135,115,'IL CAVEAU SI APRE',11,GD)
        ptx(d,135,281,'4 STELLE SUBITO',8,RE)
    elif k=='atm':
        d.rectangle([90,126,180,252],fill=(70,80,100),outline=(0,0,0),width=3); d.rectangle([100,138,170,176],fill=(10,30,40),outline=CY,width=2)
        pr=min(1,lt/1.6); d.rectangle([106,160,106+int(58*pr),168],fill=GB if pr<1 else RE); ptx(d,135,148,'20.000 $',9,WH,sh=None)
        d.rectangle([108,196,162,206],fill=(20,20,30)); bill(d,118,193+int(math.sin(t*6)*2),34,14)
        ptx(d,135,110,'BUCKME',12,GD); ptx(d,135,281,'VERSA AL BANCOMAT',8,WH)
def header24(d,sc):
    panel(d,10,32,260,62,(8,24,20),GD); ptx(d,18,47,'GTA 6 CONSIGLI',9,WH,'lm')
def scene24(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        bag(d,135,150,38,t); a=math.sin(t*9)*3; bmp(d,135-54+a,52,E7.BELL,9,YE) if False else None
        button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else:
        header24(d,sc); art24(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene24; E7.scene=scene24
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),G0); d=ImageDraw.Draw(img); bg(d,1.0); d.rectangle([0,262,PW,PH],fill=(10,40,30)); d.rectangle([0,262,PW,266],fill=(40,130,90))
    d.rectangle([0,0,PW,25],fill=(8,24,20)); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,52,'GTA 6',30,WH); ptx(d,135,96,'SOLDI',34,GD); ptx(d,135,134,'VELOCI',34,GB)
    bag(d,135,206,50,1.0)
    for i,(x,y) in enumerate(((60,170),(196,180),(70,236),(200,244))): bill(d,x-17,y-9)
    ptx(d,135,330,'CAPITOLO PER CAPITOLO',14,WH); ptx(d,135,372,'FINO A 205.000 $',20,GD); ptx(d,135,412,'A COLPO',20,GD); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
