import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
R0=(24,4,10); R1=(70,10,24); OR=(255,130,30); FL=(255,200,60); DK=(14,2,6); MG=(255,60,160)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(R0[i]+(R1[i]-R0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    off=int(t*40)%16
    for y in range(28-16+off,262,16): d.rectangle([2,y,8,y+8],fill=(10,2,4)); d.rectangle([PW-9,y,PW-3,y+8],fill=(10,2,4))
    d.rectangle([0,262,PW,PH],fill=(10,2,4)); d.rectangle([0,262,PW,265],fill=MG)
def play(d,x,y,s=1.0,col=RE):
    d.rectangle([x-46*s,y-30*s,x+46*s,y+30*s],fill=(20,20,26),outline=(0,0,0),width=3); d.polygon([(x-12*s,y-16*s),(x-12*s,y+16*s),(x+18*s,y)],fill=col,outline=(0,0,0))
def flame(d,x,y,s=1.0,t=0):
    h=1+0.12*math.sin(t*10)
    d.polygon([(x-18*s,y),(x-12*s,y-28*s*h),(x-4*s,y-12*s),(x,y-44*s*h),(x+6*s,y-16*s),(x+14*s,y-30*s*h),(x+18*s,y)],fill=OR,outline=(0,0,0))
    d.polygon([(x-9*s,y),(x-3*s,y-18*s*h),(x+2*s,y-8*s),(x+9*s,y)],fill=FL)
def phone(d,x,y,s=1.0):
    d.rectangle([x-24*s,y-44*s,x+24*s,y+44*s],fill=(30,30,40),outline=(0,0,0),width=3); d.rectangle([x-19*s,y-36*s,x+19*s,y+30*s],fill=(60,20,50)); d.polygon([(x-6*s,y-12*s),(x-6*s,y+8*s),(x+10*s,y-2*s)],fill=WH)
def trophy(d,x,y,s=1.0):
    d.rectangle([x-18*s,y-30*s,x+18*s,y+4*s],fill=FL,outline=(0,0,0),width=2); d.rectangle([x-4*s,y+4*s,x+4*s,y+20*s],fill=FL,outline=(0,0,0)); d.rectangle([x-16*s,y+20*s,x+16*s,y+28*s],fill=(200,150,30),outline=(0,0,0),width=2)
    d.ellipse([x-30*s,y-24*s,x-14*s,y-4*s],outline=FL,width=3); d.ellipse([x+14*s,y-24*s,x+30*s,y-4*s],outline=FL,width=3)
def star(d,x,y,s=1.0):
    d.ellipse([x-18*s,y-34*s,x+18*s,y-4*s],fill=(240,200,160),outline=(0,0,0),width=2); d.rectangle([x-24*s,y-2*s,x+24*s,y+40*s],fill=(200,150,30),outline=(0,0,0),width=2)
    d.rectangle([x-10*s,y-24*s,x-4*s,y-18*s],fill=(30,20,20)); d.rectangle([x+4*s,y-24*s,x+10*s,y-18*s],fill=(30,20,20))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        play(d,135,185,1.8,RE if int(lt*3)%2==0 else OR); flame(d,60,244,1.0,t); flame(d,210,244,1.0,t+1); ptx(d,135,100,'TRAVIS SCOTT',18,FL); ptx(d,135,281,'BURN THIS SH*T DOWN',8,WH)
    elif k=='out':
        d.rectangle([70,126,200,226],fill=(36,8,18),outline=MG,width=3); ptx(d,135,150,'23',44,FL); ptx(d,135,196,'DICEMBRE',14,WH)
        ptx(d,135,104,'IL VIDEO È USCITO',13,FL); ptx(d,135,246,'CON LA CANZONE DI GTA 6',8,CY); ptx(d,135,281,'BURN THIS SH*T DOWN',8,WH)
    elif k=='teaser':
        phone(d,135,178,1.6); ptx(d,135,104,'PRIMA, IL TEASER',13,FL); ptx(d,135,246,'70 SECONDI SU INSTAGRAM',9,CY); ptx(d,135,281,'PUBBLICATO IL 22 DICEMBRE',8,WH)
    elif k=='actress':
        d.rectangle([90,130,180,236],fill=(40,10,24),outline=MG,width=3); star(d,135,170,1.2); ptx(d,135,104,'LA PROTAGONISTA',13,FL); ptx(d,135,246,'MANNI L. PEREZ',10,CY); ptx(d,135,281,'L\'ATTRICE CHE INTERPRETA LUCIA',8,WH)
    elif k=='award':
        trophy(d,135,172,2.0); ptx(d,135,104,'GAME AWARDS 2026',13,FL); ptx(d,135,246,'MIGLIOR INTERPRETAZIONE',9,CY); ptx(d,135,281,'PER IL RUOLO DI LUCIA',8,WH)
    elif k=='song':
        d.rectangle([90,176,180,246],fill=(120,60,50),outline=(0,0,0),width=3); d.polygon([(82,176),(188,176),(135,140)],fill=(90,40,40),outline=(0,0,0))
        flame(d,110,176,1.0,t); flame(d,160,176,1.1,t+.6); ptx(d,135,104,'LA CANZONE È NEL GIOCO',12,FL); ptx(d,135,281,'IN UN MOMENTO CHIAVE DELLA STORIA',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,MG); ptx(d,18,47,'NEWS GIOCHI',9,WH,'lm'); ptx(d,252,47,sc.get('tag','#25'),9,FL,'rm')
def scene34(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YE); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene34; E7.scene=scene34
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),R0); d=ImageDraw.Draw(img); bg(d,0.3)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,54,'GTA 6',28,WH); ptx(d,135,90,'LUCIA',32,MG); ptx(d,135,122,'NEL VIDEO DI',16,WH); ptx(d,135,148,'TRAVIS SCOTT',22,FL)
    play(d,135,226,1.3); flame(d,48,258,0.9,0.3); flame(d,222,258,0.9,0.9)
    ptx(d,135,330,'È USCITO',22,WH); ptx(d,135,366,'BURN THIS',26,OR); ptx(d,135,402,'SH*T DOWN',26,OR); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
