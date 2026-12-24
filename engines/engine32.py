import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
B0=(8,34,78); B1=(16,62,118); GL=(36,96,160); OR=(255,150,40); DK=(6,20,50); LT=(225,238,255)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(B0[i]+(B1[i]-B0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    for x in range(0,PW,18): d.line([(x,28),(x,262)],fill=GL)
    for y in range(28,262,18): d.line([(0,y),(PW,y)],fill=GL)
    d.rectangle([0,262,PW,PH],fill=(6,24,56)); d.rectangle([0,262,PW,265],fill=OR)
def giant(d,x,y,s=1.0,col=LT,eye=RE):
    # generic original pixel giant (not a game character)
    d.rectangle([x-14*s,y-60*s,x+14*s,y-36*s],fill=col,outline=(0,0,0),width=2)
    d.rectangle([x-8*s,y-52*s,x-3*s,y-47*s],fill=eye); d.rectangle([x+3*s,y-52*s,x+8*s,y-47*s],fill=eye)
    d.rectangle([x-30*s,y-34*s,x+30*s,y-2*s],fill=col,outline=(0,0,0),width=2)
    d.rectangle([x-42*s,y-34*s,x-30*s,y+14*s],fill=col,outline=(0,0,0),width=2); d.rectangle([x+30*s,y-34*s,x+42*s,y+14*s],fill=col,outline=(0,0,0),width=2)
    d.rectangle([x-22*s,y-2*s,x-4*s,y+36*s],fill=col,outline=(0,0,0),width=2); d.rectangle([x+4*s,y-2*s,x+22*s,y+36*s],fill=col,outline=(0,0,0),width=2)
    d.rectangle([x-8*s,y-24*s,x+8*s,y-12*s],fill=OR,outline=(0,0,0))
def pause(d,x,y,s=1.0,col=YE):
    d.rectangle([x-14*s,y-18*s,x-4*s,y+18*s],fill=col,outline=(0,0,0),width=2); d.rectangle([x+4*s,y-18*s,x+14*s,y+18*s],fill=col,outline=(0,0,0),width=2)
def brick(d,x,y,w,h,col):
    d.rectangle([x,y,x+w,y+h],fill=col,outline=(0,0,0),width=2)
    for i in range(int(w//18)): d.ellipse([x+6+i*18,y-5,x+16+i*18,y+1],fill=col,outline=(0,0,0))
def person(d,x,y,col):
    d.ellipse([x-6,y-22,x+6,y-10],fill=(240,200,160),outline=(0,0,0)); d.rectangle([x-8,y-9,x+8,y+14],fill=col,outline=(0,0,0),width=2)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        giant(d,120,214,1.4)
        if int(lt*3)%2==0: pause(d,215,175,1.6)
        ptx(d,135,98,'PROJECT G.G.',20,YE); ptx(d,135,281,'PLATINUMGAMES · 23 DICEMBRE',8,WH)
    elif k=='table':
        d.ellipse([60,190,210,240],fill=(120,80,50),outline=(0,0,0),width=2); d.ellipse([70,196,200,230],fill=(150,105,70))
        for i,(x,c) in enumerate(((70,(230,70,70)),(135,(70,170,255)),(200,(90,200,120)))):
            person(d,x,176,c)
            if lt>0.3+i*0.35: panel(d,x-22,130,x+22,152,DK,WH); ptx(d,x,141,('...','OK','..!')[i],10,WH)
        ptx(d,135,104,'TAVOLA ROTONDA',13,YE); ptx(d,135,251,'SUL SITO UFFICIALE',9,CY); ptx(d,135,281,'CEO: ATSUSHI INABA',8,WH)
    elif k=='crack':
        wob=int(math.sin(lt*14)*2) if lt>0.8 else 0
        for i in range(5): brick(d,95+(i%2)*4,222-i*24+(wob if i>2 else 0),80,20,[(80,130,200),(90,150,220),(70,120,190),(100,160,230),(255,150,40)][i])
        pts=[(135,224),(129,234),(141,240),(131,250),(139,258)]; d.line(pts,fill=RE,width=3)
        ptx(d,135,104,'BASI FRAGILI',14,RE); ptx(d,135,281,'PROGETTO TROPPO GRANDE',8,WH)
    elif k=='time':
        d.line([(30,200),(240,200)],fill=LT,width=3)
        for i,(x,yr,lb,c) in enumerate(((50,'2020','ANNUNCIO',CY),(135,'2023','KAMIYA LASCIA',YE),(220,'2026','STOP',RE))):
            if lt>i*0.5:
                d.ellipse([x-8,192,x+8,208],fill=c,outline=(0,0,0),width=2); ptx(d,x,170,yr,13,c); ptx(d,x,226,lb,9,WH)
        ptx(d,135,104,'DAL 2020 A OGGI',13,YE); ptx(d,135,281,'KAMIYA ERA IL REGISTA',8,WH)
    elif k=='pause':
        s=1.0+0.08*math.sin(t*6); pause(d,135,180,3.0*s,YE if int(lt*3)%2==0 else OR)
        ptx(d,135,104,'SOSPESO, NON CHIUSO',13,YE); ptx(d,135,250,'RITORNO NON ESCLUSO',10,CY); ptx(d,135,281,'DICE LO STUDIO',8,WH)
    elif k=='next':
        panel(d,26,126,244,178,DK,OR); ptx(d,135,144,'ALTRO PROGETTO',13,OR); ptx(d,135,164,'PASSA IN PRIORITÀ',10,WH)
        if lt>0.6: panel(d,26,192,244,244,DK,CY); ptx(d,135,210,'TMNT: THE LAST RONIN',11,CY); ptx(d,135,230,'IN SVILUPPO',10,WH)
        ptx(d,135,104,'COSA ARRIVA DOPO',13,YE); ptx(d,135,281,'DETTAGLI NON ANNUNCIATI',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,OR); ptx(d,18,47,'NEWS GIOCHI',9,WH,'lm'); ptx(d,252,47,sc.get('tag','#24'),9,YE,'rm')
def scene32(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YE); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene32; E7.scene=scene32
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),B0); d=ImageDraw.Draw(img); bg(d,0.2)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'PROJECT G.G.',26,YE); ptx(d,135,100,'SI FERMA',34,WH); giant(d,105,235,1.6); pause(d,215,190,2.0)
    ptx(d,135,330,'PLATINUMGAMES',20,OR); ptx(d,135,366,'SVILUPPO SOSPESO',16,WH); ptx(d,135,410,'CANCELLATO?',24,RE); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
