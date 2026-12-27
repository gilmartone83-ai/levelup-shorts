import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
O0=(26,36,22); O1=(76,88,44); SAND=(196,170,104); OLV=(96,112,56); OLD=(58,70,36); ORG=(255,140,30); DK=(10,14,8); STEEL=(120,128,120)
def bg(d,t):
    for k in range(9):
        c=tuple(int(O0[i]+(O1[i]-O0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(3)
    for i in range(14):
        x=rnd.randint(-20,PW); y=rnd.randint(34,250); w=rnd.randint(30,70)
        d.rectangle([x,y,x+w,y+rnd.randint(8,16)],fill=(OLD if i%2 else (84,98,50)))
    d.rectangle([0,262,PW,299],fill=SAND)
    off=int(t*20)%24
    for x in range(-24,PW+24,24):
        d.polygon([(x+off,262),(x+off+12,262),(x+off+6,270),(x+off-6,270)],fill=ORG)
        d.polygon([(x+off+12,262),(x+off+24,262),(x+off+18,270),(x+off+6,270)],fill=DK)
def tank(d,x,y,s=1.0,col=OLV,t=0,paint=None):
    c=paint or col
    for i in range(7): d.ellipse([x-34*s+i*10*s,y+6*s,x-34*s+i*10*s+12*s,y+18*s],fill=DK,outline=(0,0,0))
    d.rectangle([x-36*s,y-4*s,x+36*s,y+12*s],fill=(40,44,36),outline=(0,0,0),width=2)
    d.rectangle([x-28*s,y-16*s,x+28*s,y-4*s],fill=c,outline=(0,0,0),width=2)
    d.rectangle([x-14*s,y-30*s,x+16*s,y-16*s],fill=c,outline=(0,0,0),width=2)
    d.rectangle([x+16*s,y-26*s,x+54*s,y-21*s],fill=STEEL,outline=(0,0,0))
    d.rectangle([x-6*s,y-36*s,x+6*s,y-30*s],fill=c,outline=(0,0,0))
def garage(d,x,y,open_=0.5,tires=False):
    d.rectangle([x-62,y-70,x+62,y],fill=(110,100,92),outline=(0,0,0),width=2)
    d.rectangle([x-50,y-60,x+50,y],fill=(30,26,24),outline=(0,0,0),width=2)
    h=int(60*(1-open_))
    d.rectangle([x-50,y-60,x+50,y-60+h],fill=(150,155,165),outline=(0,0,0),width=2)
    for k in range(0,h,8): d.line([(x-50,y-60+k),(x+50,y-60+k)],fill=(110,115,125))
    if tires:
        for i in range(3): d.ellipse([x-22+i*16,y-14,x-6+i*16,y],fill=(30,30,34),outline=(0,0,0),width=2); d.ellipse([x-18+i*16,y-10,x-10+i*16,y-4],fill=(90,90,96))
        d.ellipse([x-14+8,y-26,x+2+8,y-12],fill=(30,30,34),outline=(0,0,0),width=2)
def header(d,sc):
    panel(d,10,32,260,62,DK,ORG); ptx(d,18,47,'GTA 6 SEGRETI',9,WH,'lm'); ptx(d,252,47,sc.get('badge','#58'),9,ORG,'rm')
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        tank(d,120,190,1.7,t=t); ptx(d,135,100,'NEL GARAGE DI MOSES',11,ORG); ptx(d,135,281,'IL GLITCH DEL MOMENTO',8,DK)
        a=int(math.sin(t*8)*2); d.polygon([(215,138+a),(207,128+a),(223,128+a)],fill=RE)
    elif k=='need':
        ptx(d,135,104,'COSA SERVE',13,ORG)
        for i,(nm,c) in enumerate((('CAPITOLO 2',YE),('VEICOLI PER MOSES',CY),('CARRO ARMATO',GR))):
            y=140+i*36
            if lt>i*0.3: d.rectangle([30,y-13,240,y+13],fill=DK,outline=c,width=2); d.rectangle([30,y-13,42,y+13],fill=c); ptx(d,140,y,nm,12,WH,sh=None)
        ptx(d,135,281,'CARRO ARMATO DAL BUNKER SEGRETO',8,DK)
    elif k=='tires':
        garage(d,135,250,0.5,tires=lt>0.6); ptx(d,135,104,'PNEUMATICI SOTTO LA PORTA',10,ORG)
        cx=-30+min(1,lt/1.0)*70; d.rectangle([cx,226,cx+44,242],fill=(70,110,160),outline=(0,0,0),width=2); d.rectangle([cx+10,216,cx+32,226],fill=(120,170,220),outline=(0,0,0),width=2)
        d.ellipse([cx+4,238,cx+16,250],fill=DK); d.ellipse([cx+28,238,cx+40,250],fill=DK)
        ptx(d,135,281,'LA SARACINESCA RESTA SEMIAPERTA',8,DK)
    elif k=='push':
        garage(d,175,250,0.45,tires=True); x=20+min(1,lt/1.6)*60; tank(d,x+20,238,0.9,t=t)
        ptx(d,135,104,'SPINGI IL CARRO ARMATO',11,ORG); ptx(d,135,281,'CONTRO LA PORTA SEMIAPERTA',8,DK)
    elif k=='paint':
        tank(d,135,170,1.5,paint=[(230,60,60),(70,130,255),(255,214,60),(80,220,110)][int(lt*3)%4])
        for i,c in enumerate([(230,60,60),(70,130,255),(255,214,60),(80,220,110)]):
            d.rectangle([60+i*40,224,86+i*40,246],fill=c,outline=WH if int(lt*3)%4==i else (0,0,0),width=2)
        ptx(d,135,104,'REGISTRA E PERSONALIZZA',11,ORG); ptx(d,135,281,'COME UNA NORMALE AUTO',8,DK)
    elif k=='warn':
        d.polygon([(135,110),(195,214),(75,214)],fill=ORG if int(lt*4)%2 else YE,outline=(0,0,0)); ptx(d,135,192,'!',44,DK,sh=None)
        ptx(d,135,236,'POTREBBE ESSERE CORRETTO',10,WH); ptx(d,135,281,'ROCKSTAR NON HA COMMENTATO',8,DK)
def scene32(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YE); d.rectangle([135-8+a,172,135+8+a,182],fill=YE); button(d,50,214,220,256,RE,'ISCRIVITI',18,True,lt)
    else:
        header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene32; E7.scene=scene32
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),O0); d=ImageDraw.Draw(img); bg(d,0.4); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GTA 6',30,WH); ptx(d,135,100,'CARRO ARMATO',24,ORG); tank(d,125,200,2.0)
    ptx(d,135,300,'GLITCH',34,YE); ptx(d,135,350,'DA MOSES',26,WH); ptx(d,135,396,'LO REGISTRI E',17,CY); ptx(d,135,418,'LO PERSONALIZZI',17,CY); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
