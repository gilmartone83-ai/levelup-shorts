import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
T0=(2,10,6); T1=(4,22,12); PG=(70,255,120); PD=(30,120,60); AM=(255,190,40); DK=(0,6,3)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(T0[i]+(T1[i]-T0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    for y in range(28,262,4): d.line([(0,y),(PW,y)],fill=(2,16,8))
    y=int((t*40)%240)+28; d.rectangle([0,y,PW,y+6],fill=(4,28,14))
    d.rectangle([0,262,PW,PH],fill=(2,8,5)); d.rectangle([0,262,PW,265],fill=PG)
def term(d,lines,hl=-1,x=18,y0=118,step=22,t=0):
    for i,l in enumerate(lines):
        y=y0+i*step
        if i==hl:
            d.rectangle([x-6,y-10,PW-x+6,y+10],fill=PG); ptx(d,x,y,l,9,DK,'lm',sh=None)
        else: ptx(d,x,y,l,9,PG,'lm',sh=None)
    if int(t*3)%2==0: d.rectangle([x,y0+len(lines)*step-8,x+8,y0+len(lines)*step],fill=PG)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        d.rectangle([40,120,230,200],fill=DK,outline=PG,width=2)
        ptx(d,135,150,'FPS',22,PG if int(t*6)%2 else AM); ptx(d,135,182,'SCATTI E CALI',10,AM)
        ptx(d,135,100,'GTA 6 SU PS5',14,PG); ptx(d,135,281,'3 TRUCCHI DAI GIOCATORI',8,WH)
    elif k=='safe':
        ptx(d,135,100,'MODALITÀ PROVVISORIA',11,PG)
        term(d,['> PS5 SPENTA DEL TUTTO','> TIENI PREMUTO ACCENSIONE','> FINO AL 2° BIP','> COLLEGA IL PAD CON USB'],hl=int(lt/0.75)%4 if lt<3 else 3,t=t)
        ptx(d,135,281,'SPENTA, NON IN RIPOSO',8,WH)
    elif k=='cache':
        ptx(d,135,100,'MENU PROVVISORIO',11,PG)
        term(d,['1 RIAVVIA PS5','2 SVUOTA CACHE E','  RICOSTRUISCI DATABASE','3 SVUOTA CACHE DEL','  SOFTWARE DI SISTEMA'],hl=2 if lt<1.6 else 4,y0=125,step=24,t=t)
        ptx(d,135,281,'POI RIAVVIA E GIOCA',8,WH)
    elif k=='hdcp':
        ptx(d,135,100,'IMPOSTAZIONI',11,PG)
        term(d,['> SISTEMA','> HDMI','> HDCP: ATTIVO'] if lt<1.4 else ['> SISTEMA','> HDMI','> HDCP: DISATTIVATO'],hl=2,y0=140,step=26,t=t)
        ptx(d,135,236,'POI RIAVVIA LA CONSOLE',9,AM); ptx(d,135,281,'AIUTA SCATTI E STABILITÀ',8,WH)
    elif k=='blur':
        ptx(d,135,100,'IMPOSTAZIONI > SCHERMO',11,PG)
        v=max(0,int(8-lt*2.2)); d.rectangle([30,160,240,176],outline=PG,width=2); d.rectangle([32,162,32+int(v*25),174],fill=PG)
        ptx(d,135,146,'INTENSITÀ MOTION BLUR',9,PG); ptx(d,135,206,'ABBASSALO GRADUALMENTE',10,AM); ptx(d,135,232,'NON TOGLIERLO DEL TUTTO',9,WH); ptx(d,135,281,'A ZERO LA CAMERA SCATTA DI PIÙ',8,WH)
    elif k=='limit':
        d.rectangle([40,130,230,210],fill=DK,outline=AM,width=2); ptx(d,135,152,'PS5 BASE',14,PG); ptx(d,135,184,'QUALCHE CALO RESTA',10,AM); ptx(d,135,100,'ATTENZIONE',12,AM); ptx(d,135,281,'NON È UNA SOLUZIONE TOTALE',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,PG); ptx(d,18,47,'GTA 6 CONSIGLI',9,PG,'lm')
def scene29(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        ptx(d,135,120,'SYSTEM: OK',14,PG); ptx(d,135,150,'PROSSIMO: GAME AWARDS',9,AM); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene29; E7.scene=scene29
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),T0); d=ImageDraw.Draw(img); bg(d,0.4); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GTA 6',36,PG); ptx(d,135,98,'SCATTA SU PS5?',22,WH)
    d.rectangle([30,130,240,236],fill=DK,outline=PG,width=2); term(d,['> CACHE: SVUOTATA','> HDCP: OFF','> MOTION BLUR: -'],hl=1,x=40,y0=152,step=26)
    ptx(d,135,330,'3 SOLUZIONI',22,AM); ptx(d,135,366,'DAI GIOCATORI',18,WH); ptx(d,135,410,'FPS PIÙ STABILI',20,PG); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
