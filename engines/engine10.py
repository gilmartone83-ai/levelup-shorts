import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H, CAR
SEA=(27,143,181); SEA2=(20,110,150); SAND=(242,212,155); INK=(26,43,60); GOLD=(255,200,61); COR=(255,107,74); SKY1=(120,214,230); SKY2=(255,226,170)
def beach(d,t):
    for k in range(6):
        c=tuple(int(SKY1[i]+(SKY2[i]-SKY1[i])*k/5) for i in range(3)); d.rectangle([0,26+k*14,PW,26+k*14+14],fill=c)
    d.ellipse([200,60,238,98],fill=(255,244,200))
    d.rectangle([0,110,PW,300],fill=SEA)
    for r in range(8):
        y=118+r*22
        for x in range(-20,PW,30):
            xx=x+int(math.sin(t*2+r)*6)+(r%2)*15; d.rectangle([xx,y,xx+12,y+2],fill=(120,200,225))
    d.rectangle([0,296,PW,PH],fill=SAND)
    for x in range(0,PW,22): d.rectangle([x,300+(x//22)%3*3,x+3,303+(x//22)%3*3],fill=(220,185,120))
def counter(d,n,lt):
    panel(d,10,32,260,62,INK,GOLD)
    ptx(d,18,42,'ARMI GRATIS CAP. 1',9,WH,'lm'); ptx(d,252,42,'%d/9'%n,10,GOLD,'rm')
    for i in range(9):
        x=18+i*26; d.rectangle([x,49,x+21,57],fill=GOLD if i<n else (60,70,90),outline=(0,0,0))
def gun(d,x,y,col=GOLD,s=1,kind=0):
    d.rectangle([x,y,x+26*s,y+5*s],fill=col,outline=(0,0,0)); d.rectangle([x+2*s,y+5*s,x+9*s,y+14*s],fill=col,outline=(0,0,0))
    if kind: d.rectangle([x+26*s,y+1*s,x+34*s,y+4*s],fill=(90,90,100))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='trunk':
        x=min(1,lt/.9); cx=-80+x*100
        d.rectangle([cx,176,cx+120,212],fill=(200,40,50),outline=(0,0,0),width=2); d.rectangle([cx+30,156,cx+90,176],fill=(150,30,40),outline=(0,0,0),width=2)
        d.rectangle([cx+90,160,cx+122,176],fill=(120,70,70),outline=(0,0,0),width=2); d.polygon([(cx+120,176),(cx+150,150),(cx+150,200),(cx+120,212)],fill=(60,20,25),outline=(0,0,0))
        for wx in (cx+16,cx+84): d.ellipse([wx,204,wx+26,230],fill=(30,30,40),outline=(0,0,0),width=2)
        if lt>1.0:
            gun(d,cx+128,168,GOLD,1.3); 
            for q in range(4): d.rectangle([cx+160+((q*7+int(lt*20))%14),150+q*10,cx+164+((q*7+int(lt*20))%14),154+q*10],fill=GOLD)
        ptx(d,135,112,'DON GONE · BLISTA ROSSA DI DONNIE',9,WH)
        if int(lt*3)%2==0: ptx(d,135,254,'AUTO IN FIAMME = ARMA PERSA',10,COR)
    elif k=='boat':
        d.ellipse([20,160,120,216],fill=SAND,outline=(0,0,0)); d.ellipse([150,128,250,174],fill=SAND,outline=(0,0,0))
        d.polygon([(52,170),(96,170),(88,188),(60,188)],fill=(120,80,50),outline=(0,0,0)); d.polygon([(176,138),(220,138),(214,154),(184,154)],fill=(110,90,60),outline=(0,0,0))
        gun(d,60,196,GOLD,1,1); gun(d,178,108,GOLD,1,1)
        ptx(d,70,226,'NIPPER .38 · SUD',9,WH); ptx(d,200,184,'GORSE · NORD',9,WH)
        bx=30+min(1,lt/2.4)*60; d.polygon([(bx,246),(bx+26,246),(bx+20,258),(bx+4,258)],fill=COR,outline=(0,0,0)); ptx(d,135,100,'PERMIT KEYS',10,WH)
    elif k=='code':
        keys=['1','2','3','4','5','6','7','8','9','*','0','#']; seq=['0','2','1','2']; step=int(max(0,lt-.4)/.5)
        for i,kk in enumerate(keys):
            x=24+(i%3)*34; y=112+(i//3)*34
            hit=any(kk==seq[j] and j<min(step,4) and abs(lt-.4-j*.5-.1)<.14 for j in range(4))
            d.rectangle([x,y,x+28,y+28],fill=GOLD if hit else (70,90,110),outline=(0,0,0),width=2); ptx(d,x+14,y+14,kk,14,INK if hit else WH,sh=None)
        panel(d,140,108,252,138,(10,20,28),CY); shown=''.join(seq[:min(4,step)]); ptx(d,196,123,shown+('_' if len(shown)<4 and int(lt*4)%2 else ''),18,CY)
        op=lt>2.8
        d.rectangle([140,150,252,238],fill=(110,80,50),outline=(0,0,0),width=2); d.rectangle([148,158,244,230],fill=(26,20,30) if op else (140,100,60))
        if op: gun(d,168,184,GOLD,2,1); ptx(d,196,168,'CRABSHACK VF5',9,GOLD)
        else: ptx(d,196,194,'RIMESSA',11,WH)
        ptx(d,135,254,'CLEAVES → 0036 x 2 = 0072 → NOTA: 0212',8,WH)
    elif k=='two':
        d.rectangle([14,150,128,236],fill=(130,100,90),outline=(0,0,0),width=2); d.rectangle([14,138,128,152],fill=(90,60,60)); d.rectangle([84,178,112,236],fill=RE,outline=(0,0,0),width=2)
        ptx(d,70,160,'HAMLET STORAGE',8,WH); ptx(d,98,200,'PORTA',7,WH); gun(d,26,200,GOLD,1.3,1); ptx(d,60,228,'HOBO',9,WH)
        d.rectangle([150,170,250,226],fill=(70,120,200),outline=(0,0,0),width=2); d.ellipse([160,148,184,170],outline=(0,0,0),fill=(220,220,230)); d.line([(172,170),(172,176)],fill=(0,0,0),width=2)
        d.rectangle([180,232,222,240],fill=(40,30,30)); ptx(d,200,248,'BOTOLA: CUCINA',8,WH)
        ay=244+int(math.sin(lt*6)*3); d.polygon([(200,ay),(192,ay-8),(208,ay-8)],fill=COR)
        ptx(d,200,140,'BALSERO · TYPE 9',8,WH)
    elif k=='locker':
        n=min(9,int(lt/.35)+1)
        d.rectangle([34,106,236,262],fill=(60,70,90),outline=(0,0,0),width=3)
        for i in range(9):
            x=44+(i%3)*62; y=114+(i//3)*48
            d.rectangle([x,y,x+56,y+42],fill=(36,44,60),outline=(0,0,0),width=2)
            if i<n: gun(d,x+10,y+14,GOLD,1.3,i%2)
        ptx(d,135,98,'ARMADIETTO AMMU-NATION',9,WH)
def scene10(d,sc,lt,kick,t,sp):
    k=sc['kind']; beach(d,t)
    if k=='hook':
        c=COR if int(lt*5)%2==0 else GOLD
        ptx(d,135,68-kick*3,'9 ARMI',34,c); ptx(d,135,118,'GRATIS',40,WH); ptx(d,135,162,'NEL CAPITOLO 1',18,GOLD)
        for i in range(9):
            x=44+(i%3)*62; y=186+(i//3)*34; d.rectangle([x,y,x+54,y+28],fill=INK,outline=(0,0,0),width=2); gun(d,x+10,y+8,GOLD,1,i%2)
    elif k=='hudart': counter(d,sc['n'],lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,GOLD); d.rectangle([135-8+a,172,135+8+a,182],fill=GOLD); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene10
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),SAND); d=ImageDraw.Draw(img); beach(d,1.0)
    d.rectangle([0,0,PW,25],fill=INK); ptx(d,8,13,'LEVELUP',15,GOLD,'lm')
    ptx(d,135,52,'GTA 6',32,WH); ptx(d,135,104,'9 ARMI',44,COR); ptx(d,135,150,'GRATIS!',40,GOLD)
    for i in range(6):
        x=44+(i%3)*62; y=184+(i//3)*48; d.rectangle([x,y,x+56,y+42],fill=INK,outline=(0,0,0),width=2); gun(d,x+10,y+14,GOLD,1.3,i%2)
    ptx(d,135,338,'DOVE TROVARLE',22,INK); ptx(d,135,366,'TUTTE E 9',22,COR)
    ptx(d,135,404,'CODICE 0212',20,INK); ptx(d,135,430,'CAPITOLO 1',18,INK); ptx(d,135,462,'LEVELUP',22,COR)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
