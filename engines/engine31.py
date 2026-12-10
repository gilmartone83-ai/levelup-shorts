import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
N0=(8,10,40); N1=(30,24,88); LY=(255,236,90); RR=(235,40,50); BLU=(70,130,255); DK=(4,4,22)
def bolt(d,x,y,h,col=LY):
    d.polygon([(x,y),(x+10,y),(x+4,y+h*0.45),(x+14,y+h*0.45),(x-4,y+h),(x+2,y+h*0.55),(x-6,y+h*0.55)],fill=col,outline=(0,0,0))
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(N0[i]+(N1[i]-N0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    if int(t*5)%3==0: bolt(d,40,30,90); 
    if int(t*5)%3==1: bolt(d,220,40,80)
    d.rectangle([0,262,PW,PH],fill=(14,12,40)); d.rectangle([0,262,PW,265],fill=LY)
def hammer(d,x,y,s=1.0):
    d.rectangle([x-3*s,y-4*s,x+3*s,y+30*s],fill=(120,80,40),outline=(0,0,0)); d.rectangle([x-20*s,y-22*s,x+20*s,y-4*s],fill=(170,175,190),outline=(0,0,0),width=2); d.rectangle([x-20*s,y-22*s,x-14*s,y-4*s],fill=(120,125,140))
def brick(d,x,y,w,h,col):
    d.rectangle([x,y,x+w,y+h],fill=col,outline=(0,0,0),width=2)
    for i in range(int(w//18)): d.ellipse([x+6+i*18,y-5,x+16+i*18,y+1],fill=col,outline=(0,0,0))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        hammer(d,135,160,2.4); bolt(d,60,120,80); bolt(d,205,130,80); ptx(d,135,100,'AVENGERS IN FORTNITE',11,LY); ptx(d,135,281,'DOOMSDAY · DAL 5 DICEMBRE',8,WH)
    elif k=='thor':
        hammer(d,100,170,2.0); d.polygon([(170,140),(230,130),(222,160),(238,162),(190,210),(200,172),(176,170)],fill=LY,outline=(0,0,0))
        ptx(d,135,104,'THOR',16,LY); ptx(d,135,244,'MJOLNIR E STORMBREAKER',9,CY); ptx(d,135,281,'ARMI DEL BATTLE ROYALE',8,WH)
    elif k=='cyc':
        d.rectangle([40,150,150,176],fill=(160,20,30),outline=(0,0,0),width=2); d.rectangle([48,158,142,168],fill=(255,70,70))
        d.polygon([(150,160),(255,150),(255,180)],fill=(255,80,80) if int(t*8)%2 else (255,170,120))
        ptx(d,135,104,'CYCLOPS',16,RR); ptx(d,135,236,'IL VISORE A RAGGI',10,CY); ptx(d,135,281,'NUOVA SKIN IN GIOCO',8,WH)
    elif k=='lego':
        for i,(x,y,w,c) in enumerate(((50,196,70,RR),(120,196,70,BLU),(85,170,70,LY),(155,170,70,(70,200,110)),(120,144,70,(255,140,30)))): 
            if lt>i*0.3: brick(d,x,y,w,22,c)
        ptx(d,135,104,'LEGO FORTNITE',13,LY); ptx(d,135,240,'ODYSSEY: DOOMED',11,CY); ptx(d,135,281,'DOCTOR DOOM INVADE IL MONDO',8,WH)
    elif k=='tools':
        for i,(nm,c) in enumerate((('STRUMENTI',BLU),('VEICOLI',RR),('ALLEATI',(70,200,110)),('MISSIONI',(255,140,30)))):
            y=134+i*30
            if lt>i*0.3: d.rectangle([40,y-12,230,y+12],fill=(20,18,50),outline=c,width=2); d.rectangle([40,y-12,50,y+12],fill=c); ptx(d,140,y,nm,11,WH,sh=None)
        ptx(d,135,104,'NELL\'UPDATE DOOMED',12,LY); ptx(d,135,281,'PER DIFENDERE IL TUO MONDO',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,LY); ptx(d,18,47,'FORTNITE ALERT',9,WH,'lm')
def scene31(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell': hammer(d,135,150,2.0); bolt(d,60,100,70); bolt(d,205,100,70); button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene31; E7.scene=scene31
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),N0); d=ImageDraw.Draw(img); bg(d,0.4); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'AVENGERS',30,LY); ptx(d,135,96,'IN FORTNITE',24,WH); hammer(d,100,190,2.2); d.rectangle([150,175,235,190],fill=(160,20,30),outline=(0,0,0),width=2); d.polygon([(235,176),(262,172),(262,192)],fill=(255,80,80))
    ptx(d,135,330,'GIÀ IN GIOCO',22,RR); ptx(d,135,366,'THOR · CYCLOPS',18,WH); ptx(d,135,410,'+ LEGO DOOMED',20,LY); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
