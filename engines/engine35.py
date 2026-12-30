import math
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS
PK=(255,70,160); OR=(255,150,60); TL=(40,230,220); VI=(70,20,110); DK=(14,6,34)
def sky(d,t):
    c0=(40,8,90); c1=(255,120,90)
    for k in range(12):
        c=tuple(int(c0[i]+(c1[i]-c0[i])*k/11) for i in range(3)); d.rectangle([0,26+k*20,PW,26+k*20+20],fill=c)
    d.ellipse([85,150,185,250],fill=(255,210,90))
    for y in range(176,250,10): d.rectangle([85,y,185,y+int((y-170)/12)+1],fill=(255,130,90))
    d.rectangle([0,250,PW,300],fill=(30,8,60)); d.rectangle([0,250,PW,253],fill=PK)
    for x in range(0,PW,18): d.line([(x,254),(135+(x-135)*3,300)],fill=VI)
    for px in (22,248):
        d.rectangle([px,196,px+4,252],fill=(14,4,30))
        for a in (-60,-30,0,30,60): d.line([(px+2,196),(px+2+a*.8,184+abs(a)*.3)],fill=(14,4,30),width=3)
    d.rectangle([0,300,PW,PH],fill=DK); d.rectangle([0,300,PW,303],fill=PK)
def redcar(d,x,y,t=0):
    d.rectangle([x,y,x+92,y+20],fill=(210,30,50),outline=(0,0,0),width=2); d.rectangle([x+22,y-15,x+68,y],fill=(225,45,65),outline=(0,0,0),width=2); d.rectangle([x+28,y-11,x+62,y-3],fill=(170,220,240))
    for cx in (x+18,x+74): d.ellipse([cx-9,y+12,cx+9,y+30],fill=(20,20,30),outline=WH,width=1)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        redcar(d,90,205,t); ptx(d,135,104,'SCARFACE',22,WH); ptx(d,135,134,'IN GTA 6',16,YE)
    elif k=='where':
        d.rectangle([20,110,150,250],fill=(70,40,110),outline=(0,0,0),width=2); ptx(d,85,126,'MOTEL',13,PK if int(t*3)%2 else WH)
        for r in range(2):
            for c in range(4): d.rectangle([32+c*28,148+r*50,48+c*28,172+r*50],fill=YE if (r+c)%2 else (40,30,70),outline=(0,0,0))
        d.rectangle([170,150,252,250],fill=(30,60,90),outline=(0,0,0),width=2); ptx(d,211,164,'GYM',12,TL)
        d.ellipse([186,86,236,136],fill=WH,outline=(0,0,0),width=3); a=lt*.3; d.line([(211,111),(211,111-18)],fill=(0,0,0),width=3); d.line([(211,111),(211+10*math.sin(a),111-10*math.cos(a))],fill=RE,width=2)
        ptx(d,211,146,'12:00-13:00',9,WH); ptx(d,85,100,'OCEAN BEACH',10,YE)
    elif k=='door':
        for i in range(5): d.rectangle([30+i*16,236-i*14,46+i*16,250],fill=(110,80,130),outline=(0,0,0))
        d.rectangle([110,110,190,180],fill=(150,60,70),outline=(0,0,0),width=3); ptx(d,150,126,'1',14,WH); d.ellipse([172,148,180,156],fill=YE)
        d.rectangle([110,180,250,190],fill=(100,70,120)); ptx(d,150,100,'PRIMA PORTA A DESTRA',9,WH)
        if lt>1.8: redcar(d,100+int((lt-1.8)*60),214,t); ptx(d,150,262,'AUTO ROSSA CHE PARTE',9,YE)
    elif k=='loot':
        d.rectangle([30,104,240,250],fill=(70,40,90),outline=(0,0,0),width=2)
        d.rectangle([50,200,110,224],fill=(250,245,220)); ptx(d,80,212,'$$$',12,GR,sh=None)
        d.rectangle([150,186,210,200],fill=(80,80,90),outline=(0,0,0),width=2); d.rectangle([158,200,170,222],fill=(60,60,70),outline=(0,0,0)); ptx(d,180,176,'W-10',10,YE)
        if int(t*4)%2: d.rectangle([30,104,130,110],fill=RE)
        else: d.rectangle([140,104,240,110],fill=(70,120,255))
        ptx(d,135,126,'POLIZIA IN ARRIVO',11,WH)
    elif k=='car':
        d.rectangle([0,214,PW,262],fill=(30,70,130)); d.rectangle([20,206,250,218],fill=(110,90,100),outline=(0,0,0))
        redcar(d,90,184,t); ptx(d,135,110,'WAXMAN ISLAND',14,YE); ptx(d,135,150,'NESSUN TRACKER',10,CY)
    elif k=='shirt':
        d.rectangle([60,150,210,230],fill=(30,20,50),outline=(0,0,0),width=3); d.polygon([(70,150),(135,126),(200,150)],fill=(60,30,60),outline=(0,0,0))
        d.polygon([(100,160),(120,154),(135,170),(150,154),(170,160),(180,215),(90,215)],fill=(220,40,50),outline=(0,0,0))
        for i in range(6): d.ellipse([104+i*11,176+(i%2)*14,110+i*11,182+(i%2)*14],fill=YE)
        ptx(d,135,112,'IL BAGAGLIAIO',12,WH)
def header(d,sc):
    panel(d,10,32,260,62,DK,PK); ptx(d,18,47,'GTA 6 SEGRETI',9,WH,'lm'); ptx(d,252,47,sc.get('badge','#60'),9,OR,'rm')
def scene35(d,sc,lt,kick,t,sp):
    k=sc['kind']; sky(d,t)
    if k=='bell':
        d.rectangle([36,70,234,210],fill=DK,outline=PK,width=3); ptx(d,135,100,'LEVELUP',26,YE); ptx(d,135,134,'NEWS, CURIOSITÀ E GUIDE',9,WH); ptx(d,135,150,'SU GIOCHI E CONSOLE',9,WH)
        a=math.sin(t*9)*3; bmp(d,135-30+a,166,E7.BELL,5,YE); button(d,50,230,220,274,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene35; E7.scene=scene35
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),DK); d=ImageDraw.Draw(img); sky(d,0.4); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GTA 6',30,WH); ptx(d,135,96,'SCARFACE',32,PK); redcar(d,90,226,0)
    ptx(d,135,330,'ARMA + AUTO',24,YE); ptx(d,135,366,'+ CAMICIA',22,WH); ptx(d,135,408,'DI TONY',26,CY); ptx(d,135,452,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
