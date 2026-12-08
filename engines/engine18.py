import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
AS=(30,34,46); AS2=(52,58,76); OR=(255,122,28); WT=(244,244,240); KY=(70,230,255); YL=(255,212,60); DK=(14,16,24); MG=(255,70,160)
def garage(d,t):
    d.rectangle([0,26,PW,262],fill=AS)
    for k in range(0,236,12): d.line([(0,26+k),(PW,26+k)],fill=AS2)
    for i in range(6):
        x=10+i*46; d.rectangle([x,150,x+34,262],fill=(40,46,62),outline=(0,0,0))
        for q in range(150,262,8): d.line([(x,q),(x+34,q)],fill=(34,38,52))
    for i,x in enumerate(range(0,PW,30)): d.rectangle([x,40,x+14,44],fill=OR if (int(t*2)+i)%2 else (120,60,20))
    d.rectangle([0,262,PW,PH],fill=(24,26,34)); d.rectangle([0,262,PW,266],fill=OR); d.rectangle([0,296,PW,299],fill=OR)
def header(d,sc,lt):
    panel(d,10,32,260,62,DK,OR); ptx(d,18,47,'GTA 6 · LISTA DI RANDY',9,WT,'lm'); ptx(d,252,47,sc.get('badge','GUIDA'),9,YL,'rm')
def car(d,x,y,col,s=1.0):
    w=int(46*s); h=int(10*s)
    d.rectangle([x-w//2,y-h,x+w//2,y],fill=col,outline=(0,0,0)); d.polygon([(x-w//4,y-h),(x-w//6,y-h-int(9*s)),(x+w//5,y-h-int(9*s)),(x+w//3,y-h)],fill=col,outline=(0,0,0))
    d.rectangle([x-w//8,y-h-int(7*s),x+w//8,y-h-1],fill=KY)
    for dx in (-w//3,w//3): d.ellipse([x+dx-5,y-3,x+dx+5,y+6],fill=(10,10,10),outline=(120,120,130))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='list':
        d.rectangle([62,116,208,250],fill=(150,100,50),outline=(0,0,0),width=3); d.rectangle([70,126,200,244],fill=WT)
        d.rectangle([110,110,160,122],fill=(120,125,140),outline=(0,0,0)); ptx(d,135,139,'RANDY',9,DK,sh=None)
        for i in range(6):
            y=156+i*14; d.rectangle([78,y-4,86,y+4],outline=DK); d.line([(92,y),(150,y)],fill=(170,170,180),width=2)
            if int(lt*2.5)>=i: d.line([(78,y),(82,y+4)],fill=GR,width=2); d.line([(82,y+4),(88,y-6)],fill=GR,width=2)
        car(d,176,226,OR,.9); ptx(d,135,104,'LA LISTA DI RANDY',11,YL); ptx(d,135,281,'SBLOCCATA DAL CAPITOLO 3',8,WT)
    elif k=='key':
        d.rectangle([40,128,110,232],fill=DK,outline=WT,width=3); d.rectangle([46,138,104,222],fill=(24,60,90))
        d.ellipse([60,160,80,180],outline=KY,width=3); d.line([(80,170),(98,170)],fill=KY,width=3); d.line([(92,170),(92,178)],fill=KY,width=2)
        p=min(1,lt/2); 
        for q in range(3): d.line([(116,176),(136+q*8,176)],fill=KY if q<=int(lt*3)%3 else AS2,width=2)
        car(d,196,206,MG,1.2); d.ellipse([178,164,214,172],outline=KY,width=1)
        ptx(d,135,104,'APP CLONA-CHIAVI',11,YL); ptx(d,135,281,'CLONA LA CHIAVE DELL\'AUTO',8,WT)
    elif k=='calls':
        a=int(math.sin(t*14)*2)
        d.rectangle([20+a,132,96+a,230],fill=DK,outline=WT,width=3); ptx(d,58+a,162,'RANDY',9,YL,sh=None); ptx(d,58+a,186,'CHIAMA',9,GR,sh=None)
        d.ellipse([44+a,200,72+a,222],fill=GR,outline=(0,0,0),width=2)
        car(d,168,176,(120,200,90),1.0); ptx(d,168,198,'MAMBA GT',8,WT); car(d,226,238,(230,230,240),1.0); ptx(d,226,254,'THRAX',8,WT)
        ptx(d,135,104,'2 AUTO SU CHIAMATA',11,YL); ptx(d,135,281,'LEAF LINKS · DALTON ISLAND',8,WT)
    elif k=='repair':
        car(d,100,206,OR,1.5); 
        for i in range(3):
            x=70+i*30; 
            if int(lt*3)%3==i: d.line([(x,168),(x+4,172)],fill=WT,width=2)
        d.rectangle([180,150,214,226],fill=RE,outline=(0,0,0),width=2); d.rectangle([188,160,206,180],fill=WT); d.line([(214,170),(228,184)],fill=(30,30,30),width=3)
        ptx(d,135,112,'CONSEGNALE INTATTE',11,YL); ptx(d,135,281,'RIPARALE ALLA STAZIONE DI SERVIZIO',8,WT)
    elif k=='trophy':
        car(d,100,236,(200,40,40),1.4)
        d.rectangle([170,150,226,166],fill=YL,outline=(0,0,0),width=2); d.polygon([(176,150),(220,150),(212,200),(184,200)],fill=YL,outline=(0,0,0)); d.rectangle([196,200,200,222],fill=YL); d.rectangle([180,222,216,232],fill=YL,outline=(0,0,0))
        d.ellipse([160+int(math.sin(t*8)*2),156,174,176],outline=YL,width=3); d.ellipse([222,156,236,176],outline=YL,width=3)
        ptx(d,135,112,'BANSHEE: BONUS TROFEO',11,YL); ptx(d,135,281,'NELL\'AUTOSALONE DI VICE CITY',8,WT)
def scene18(d,sc,lt,kick,t,sp):
    k=sc['kind']; garage(d,t)
    if k=='hook':
        car(d,135,150,OR,2.2); ptx(d,135,200,'LISTA DI RANDY',22-int(kick),YL); ptx(d,135,236,'COSA DEVI SAPERE',14,WT if int(lt*3)%2 else OR)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YL); d.rectangle([135-8+a,172,135+8+a,182],fill=YL); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene18
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),DK); d=ImageDraw.Draw(img); garage(d,1.0); d.rectangle([0,26,PW,146],fill=DK)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YL,'lm')
    ptx(d,135,52,'GTA 6',20,WT); ptx(d,135,92,'AUTO DI',30,YL); ptx(d,135,128,'RANDY',30,OR)
    car(d,135,214,OR,2.6)
    ptx(d,135,340,'COSA DEVI SAPERE',20,YL); ptx(d,135,372,'DAL CAPITOLO 3',14,WT); ptx(d,135,402,'2 AUTO SU CHIAMATA',14,KY); ptx(d,135,458,'LEVELUP',22,YL)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
