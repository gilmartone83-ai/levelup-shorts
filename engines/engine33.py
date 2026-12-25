import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22, engine32 as E32
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
# Stile "CAVEAU": verde scuro + oro, porta blindata che gira
B0=(4,18,20); B1=(10,52,46); GO=(255,200,60); MG=(90,220,120); DK=(2,10,12); MT=(120,130,140); PUR=(170,90,240)
def bg(d,t):
    for k in range(9):
        c=tuple(int(B0[i]+(B1[i]-B0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    for x in range(0,PW,18): d.line([(x,26),(x,262)],fill=(8,40,38))
    for y in range(26,262,18): d.line([(0,y),(PW,y)],fill=(8,40,38))
    d.rectangle([0,262,PW,PH],fill=(6,22,22)); d.rectangle([0,262,PW,265],fill=GO)
def door(d,x,y,r,t):
    d.ellipse([x-r,y-r,x+r,y+r],fill=(70,78,88),outline=(0,0,0),width=3); d.ellipse([x-r+8,y-r+8,x+r-8,y+r-8],fill=(100,110,122),outline=(0,0,0),width=2)
    for i in range(8):
        a=i*math.pi/4; d.ellipse([x+math.cos(a)*(r-5)-3,y+math.sin(a)*(r-5)-3,x+math.cos(a)*(r-5)+3,y+math.sin(a)*(r-5)+3],fill=(40,44,52))
    a0=t*1.4
    for i in range(3):
        a=a0+i*2*math.pi/3; d.line([(x,y),(x+math.cos(a)*r*.6,y+math.sin(a)*r*.6)],fill=GO,width=5); d.ellipse([x+math.cos(a)*r*.6-5,y+math.sin(a)*r*.6-5,x+math.cos(a)*r*.6+5,y+math.sin(a)*r*.6+5],fill=GO,outline=(0,0,0))
    d.ellipse([x-9,y-9,x+9,y+9],fill=GO,outline=(0,0,0),width=2)
def truck(d,x,y,s=1.0):
    d.rectangle([x-40*s,y-20*s,x+22*s,y+14*s],fill=(70,80,96),outline=(0,0,0),width=2); d.rectangle([x+22*s,y-8*s,x+40*s,y+14*s],fill=(90,100,118),outline=(0,0,0),width=2)
    d.rectangle([x+28*s,y-4*s,x+37*s,y+4*s],fill=(130,200,240)); ptx(d,x-9*s,y-3*s,'BLINDATO',9,WH,sh=None)
    for cx in (x-26*s,x+4*s,x+30*s): d.ellipse([cx-7*s,y+8*s,cx+7*s,y+22*s],fill=(20,20,26),outline=(0,0,0))
def star(d,x,y,r,col):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.45; pts.append((x+math.cos(a)*rr,y+math.sin(a)*rr))
    d.polygon(pts,fill=col,outline=(0,0,0))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        door(d,135,164,66,t); ptx(d,135,96,'CAVEAU DI BANCA',12,GO)
    elif k=='req':
        for i,(a,b,c) in enumerate((('BANCHE PICCOLE','CAP. 3',MG),('CAVEAU','CAP. 4',GO))):
            y=140+i*52
            if lt>i*.4: d.rectangle([24,y-18,246,y+18],fill=(8,34,34),outline=c,width=2); ptx(d,34,y,a,11,WH,'lm',sh=None); ptx(d,236,y,b,14,c,'rm',sh=None)
        ptx(d,135,96,'DOVE SI SBLOCCA',12,GO); ptx(d,135,281,'SERVE IL DYE PACK JAMMER',9,WH)
    elif k=='truck':
        d.rectangle([0,214,PW,234],fill=(30,34,40))
        for x in range(0,PW,24): d.rectangle([x+int(t*40)%24,223,x+12+int(t*40)%24,225],fill=(200,200,120))
        truck(d,int(30+lt/3.4*190),204,1.3); door(d,135,150,34,t); ptx(d,135,96,'IL CAVEAU SI APRE COSÌ',11,GO)
    elif k=='tip':
        panel(d,66,112,204,252,DK,PUR); ptx(d,135,128,'YASMANI',11,PUR,sh=None); ptx(d,135,166,'10.000 $',22,GO,sh=None); ptx(d,135,198,'SOFFIATA FURGONE',9,WH,sh=None)
        if int(lt*3)%2: d.ellipse([128,214,142,228],fill=PUR,outline=WH)
        ptx(d,135,96,'RICETTATORE',11,GO)
    elif k=='stars':
        for i in range(4):
            on=lt>i*.25; col=(235,50,60) if int(lt*6)%2 else (70,110,255)
            star(d,52+i*56,172,22,col if on else (40,50,50))
        ptx(d,135,96,'RICERCATO',12,GO); ptx(d,135,281,'APPENA ENTRI NEL CAVEAU',9,WH)
    elif k=='cash':
        for i,(x,y) in enumerate(((60,206),(110,206),(160,206),(85,176),(135,176),(110,146))):
            if lt>i*.15: d.rectangle([x,y,x+44,y+24],fill=MG,outline=(0,0,0),width=2); d.rectangle([x+4,y+8,x+40,y+16],fill=(60,170,90)); ptx(d,x+22,y+12,'$',11,DK,sh=None)
        ptx(d,135,96,'BANCONOTE CONTRASSEGNATE',11,GO); ptx(d,135,281,'DA VENDERE A UN RICETTATORE',9,WH)
def header(d,sc): panel(d,10,32,260,62,DK,GO); ptx(d,18,47,'GTA 6 CONSIGLI',9,WH,'lm')
def scene33(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        door(d,135,130,54,t); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else:
        header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene33; E7.scene=scene33
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),B0); d=ImageDraw.Draw(img); bg(d,1.0)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,52,'GTA 6',30,WH); ptx(d,135,92,'CAVEAU',34,GO); door(d,135,190,64,1.0)
    ptx(d,135,316,'SI APRE SOLO',22,WH); ptx(d,135,352,'SE ARRIVA',22,WH); ptx(d,135,396,'IL FURGONE',28,GO); ptx(d,135,436,'+100.000 $',22,MG); ptx(d,135,466,'LEVELUP',16,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
