import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
B1=(10,22,120); B2=(38,70,220); GOLD=(245,215,110); CRY=(127,243,255); PNK=(255,140,200); DKB=(8,12,60)
random.seed(12); STR=[(random.randint(0,PW),random.randint(28,296),random.random()*6) for _ in range(50)]
def bg(d,t):
    for k in range(18):
        c=tuple(int(B1[i]+(B2[i]-B1[i])*k/17) for i in range(3)); d.rectangle([0,26+k*16,PW,26+k*16+16],fill=c)
    for x,y,ph in STR:
        if int(t*2+ph)%3: d.rectangle([x,y,x+1,y+1],fill=WH if ph>3 else CRY)
    d.rectangle([0,296,PW,PH],fill=DKB); d.rectangle([0,296,PW,299],fill=GOLD)
def crystal(d,cx,cy,s,t):
    w=int(16*s); h=int(30*s); bob=int(math.sin(t*3)*3)
    cy+=bob
    d.polygon([(cx,cy-h),(cx+w,cy),(cx,cy+h),(cx-w,cy)],fill=CRY,outline=WH)
    d.polygon([(cx,cy-h),(cx+w,cy),(cx,cy)],fill=(190,250,255)); d.line([(cx,cy-h),(cx,cy+h)],fill=WH)
def header(d,sc,lt):
    panel(d,10,32,260,62,DKB,GOLD); on=int(lt*2)%2==0
    ptx(d,18,47,'FINAL FANTASY XVII',9,WH,'lm'); ptx(d,252,47,'NON CONFERMATO',8,GOLD if on else WH,'rm')
def art(d,sc,lt,t):
    k=sc['art']
    if k=='date':
        d.rectangle([40,120,130,236],fill=WH,outline=(0,0,0),width=3); d.rectangle([40,120,130,146],fill=RE)
        ptx(d,85,133,'DICEMBRE',10,WH); ptx(d,85,186,'10',42,DKB,sh=None); ptx(d,85,222,'→ 11 NOTTE',8,DKB,sh=None)
        d.ellipse([160,130,236,206],fill=(255,245,200)); d.ellipse([178,126,248,196],fill=B2)
        crystal(d,198,230,.7,t); ptx(d,198,262,'PRE-SHOW 1:30',9,WH)
        ptx(d,135,104,'THE GAME AWARDS 2026',10,GOLD)
    elif k=='hero':
        x=135; y=150
        for q in range(3):
            r=34+q*10+int(math.sin(t*5+q)*3); d.arc([x-r,y+10-r//2,x+r,y+10+r//2+40],20+q*60+int(t*120)%360,200+q*60+int(t*120)%360,fill=CRY,width=2)
        d.rectangle([x-10,y+20,x+10,y+60],fill=(250,250,255),outline=(0,0,0),width=2); d.rectangle([x-8,y+60,x-2,y+92],fill=(40,60,120)); d.rectangle([x+2,y+60,x+8,y+92],fill=(40,60,120))
        d.rectangle([x-8,y,x+8,y+20],fill=(240,200,170),outline=(0,0,0),width=2); d.rectangle([x-10,y-6,x+10,y+4],fill=PNK); d.rectangle([x-12,y+4,x-8,y+30],fill=PNK)
        ang=math.sin(t*6)*.25; d.line([(x+10,y+34),(x+10+int(60*math.cos(ang)),y+34-int(60*math.sin(ang+.3)))],fill=WH,width=3)
        ptx(d,135,108,'NUOVA PROTAGONISTA',10,GOLD); ptx(d,135,262,'AGILE · STOCCO · VENTO',10,WH)
    elif k=='flower':
        cx=135; cy=206
        for q in range(8):
            a=q*math.pi/4+t*.4; d.ellipse([cx+math.cos(a)*50-20,cy+math.sin(a)*14-12,cx+math.cos(a)*50+20,cy+math.sin(a)*14+12],fill=PNK if q%2 else (255,170,210),outline=(0,0,0))
        d.ellipse([cx-24,cy-10,cx+24,cy+10],fill=GOLD,outline=(0,0,0))
        for tx,th in ((cx-22,40),(cx-4,60),(cx+14,46)): d.rectangle([tx,cy-10-th,tx+14,cy-10],fill=(230,230,245),outline=(0,0,0),width=2); d.polygon([(tx-2,cy-10-th),(tx+7,cy-22-th),(tx+16,cy-10-th)],fill=B1,outline=(0,0,0))
        ex=cx+int(math.sin(t*2)*30); d.ellipse([ex-6,126,ex+6,134],fill=WH,outline=(0,0,0)); d.ellipse([ex-2,128,ex+2,132],fill=RE)
        ptx(d,135,108,'CASTELLO SU UN FIORE GIGANTE',9,GOLD); ptx(d,135,262,'COLORATO, MA TI SENTI OSSERVATO',9,WH)
    elif k=='combat':
        for i,(c,nm) in enumerate(((PNK,'A'),(GOLD,'B'),(CY,'C'))):
            x=26+i*44; sel=int(lt*1.2)%3==i; d.rectangle([x,150,x+34,196],fill=c,outline=WH if sel else (0,0,0),width=3 if sel else 2); ptx(d,x+17,173,nm,14,DKB,sh=None)
            if sel: d.polygon([(x+17,208),(x+9,200),(x+25,200)],fill=GOLD)
        ptx(d,76,228,'PARTY GIOCABILE',9,WH)
        crystal(d,200,168,1.1,t); ptx(d,200,222,'EIKON',11,GOLD); ptx(d,200,240,'DAL CRISTALLO',8,WH)
        panel(d,20,244,150,262,DKB,CRY); d.rectangle([24,251,24+int(122*((lt/1.5)%1)),255],fill=CRY); ptx(d,135,108,'ACTION COME FF XVI',10,GOLD)
    elif k=='truth':
        d.rectangle([40,130,230,236],fill=DKB,outline=RE,width=3)
        if int(lt*3)%2==0 or lt>2: ptx(d,135,166,'NON CONFERMATO',20,RE)
        ptx(d,135,196,'FONTE ANONIMA SU REDDIT',10,WH); ptx(d,135,216,'SQUARE ENIX NON HA DETTO NULLA',9,GOLD)
        ptx(d,135,260,'POTREBBE ESSERE UN FAKE',11,WH)
def scene12(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='hook':
        crystal(d,135,96,1.6,t); ptx(d,135,176,'FINAL FANTASY',24-int(kick),WH); ptx(d,135,208,'XVII?',40,GOLD)
        if int(lt*4)%2==0: d.rectangle([70,250,200,274],fill=RE,outline=WH); ptx(d,135,262,'RUMOR',14,WH,sh=None)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,GOLD); d.rectangle([135-8+a,172,135+8+a,182],fill=GOLD); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene12
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),B1); d=ImageDraw.Draw(img); bg(d,1.0)
    d.rectangle([0,0,PW,25],fill=DKB); ptx(d,8,13,'LEVELUP',15,GOLD,'lm')
    ptx(d,135,52,'FINAL FANTASY',26,WH); ptx(d,135,98,'XVII',44,GOLD); crystal(d,135,190,1.5,0)
    d.rectangle([60,252,210,284],fill=RE,outline=WH,width=2); ptx(d,135,268,'RUMOR!',20,WH,sh=None)
    ptx(d,135,340,'AI GAME AWARDS?',20,WH); ptx(d,135,372,'PROTAGONISTA DONNA',15,GOLD); ptx(d,135,404,'TUTTO DA VERIFICARE',16,CRY); ptx(d,135,458,'LEVELUP',22,GOLD)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
