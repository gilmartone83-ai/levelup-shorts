import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
I0=(22,16,62); I1=(70,34,122); PAPER=(250,245,232); INK=(30,24,50); RED=(225,48,60); ORA=(255,150,40); DK=(10,6,30); PK=(255,90,170)
rnd=random.Random(77); CONF=[(rnd.randint(4,264),rnd.randint(32,296),rnd.random()*6,rnd.choice([YE,CY,PK,ORA])) for _ in range(34)]
MESI=['GEN','FEB','MAR','APR','MAG','GIU','LUG','AGO','SET','OTT','NOV','DIC']
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def bg(d,t):
    for k in range(9):
        c=tuple(int(I0[i]+(I1[i]-I0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*30,PW,26+k*30+30],fill=c)
    off=int(t*10)%24
    for x in range(-300,PW+40,24):
        d.line([(x+off,28),(x+off+200,300)],fill=(34,24,84),width=2)
    for x,y,ph,c in CONF:
        if int(t*2+ph)%3: d.rectangle([x,y,x+2,y+2],fill=c)
    d.rectangle([0,300,PW,PH],fill=DK); d.rectangle([0,300,PW,303],fill=YE)
def sheet(d,x0,y0,x1,y1):
    d.rectangle([x0+4,y0+5,x1+4,y1+5],fill=(8,4,24)); d.rectangle([x0,y0,x1,y1],fill=PAPER,outline=(0,0,0),width=2)
def rings(d,x0,x1,y):
    for i in range(5):
        x=x0+14+i*((x1-x0-28)//4); d.ellipse([x-5,y-8,x+5,y+4],fill=(200,200,215),outline=(0,0,0),width=2)
def calpage(d,sc,lt,t):
    e=ease(lt/.4); dy=int((1-e)*-150); x0,x1=52,218; y0,y1=72+dy,282+dy
    sheet(d,x0,y0,x1,y1); d.rectangle([x0+2,y0+2,x1-2,y0+34],fill=RED); rings(d,x0,x1,y0+2)
    ptx(d,135,y0+22,sc['mese'],16,WH)
    col=INK if int(lt*5)%2 or lt>1.4 else RED
    ptx(d,135,y0+76,sc['giorno'],66,col,sh=None)
    lines=wrap(sc['titolo'],13,150)
    for i,l in enumerate(lines): ptx(d,135,y0+122+i*17,l,13,INK,sh=None)
    yy=y0+122+len(lines)*17+4
    ptx(d,135,yy+6,sc['piat'],9,(90,80,130),sh=None)
    if lt>1.2:
        d.rectangle([x0+18,y1-20,x1-18,y1-5],outline=GR,width=2,fill=(225,250,230)); ptx(d,135,y1-12,'DATA CONFERMATA',10,(20,110,60),sh=None)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        ptx(d,135,60,'2027',44,YE)
        for i,m in enumerate(MESI):
            cx=24+(i%4)*64; cy=100+(i//4)*56; hit=i in (1,3,4)
            on=hit and (int(lt*4)%2==0 or lt>1.6)
            d.rectangle([cx,cy,cx+56,cy+46],fill=PAPER,outline=(0,0,0),width=2); d.rectangle([cx+2,cy+2,cx+54,cy+14],fill=RED if on else (120,110,150))
            ptx(d,cx+28,cy+8,m,9,WH,sh=None)
            ptx(d,cx+28,cy+32,'?' if not hit else '!',18,RED if on else INK,sh=None)
    elif k=='cal': calpage(d,sc,lt,t)
    elif k=='note':
        ptx(d,135,60,'ANCORA SENZA DATA',14,YE)
        for i,(nm,w) in enumerate((('POKÉMON VENTO E ONDA','NEL 2027'),('KINGDOM HEARTS IV','2ª METÀ 2027'))):
            y=96+i*92
            if lt>i*0.35:
                sheet(d,30,y,240,y+76); d.rectangle([32,y+2,238,y+22],fill=(120,110,150)); ptx(d,135,y+12,w,11,WH,sh=None); ptx(d,135,y+44,nm,12,INK,sh=None); ptx(d,135,y+62,'? ? ?',14,RED,sh=None)
def scene33(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        bmp(d,135-54,58,E7.BELL,9,YE); d.rectangle([135-8,170,135+8,180],fill=YE); ptx(d,135,40,'2027',20,PK)
        button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene33; E7.scene=scene33
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),I0); d=ImageDraw.Draw(img); bg(d,0.6)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,58,'GIOCHI 2027',26,WH); ptx(d,135,104,'4 DATE',44,YE); ptx(d,135,146,'CONFERMATE',24,CY)
    for i,(m,g) in enumerate((('FEB','12'),('FEB','23'),('APR','8'),('MAG','20'))):
        cx=16+i*62; cy=176; sheet(d,cx,cy,cx+54,cy+72); d.rectangle([cx+2,cy+2,cx+52,cy+18],fill=RED); ptx(d,cx+27,cy+10,m,11,WH,sh=None); ptx(d,cx+27,cy+46,g,28,INK,sh=None)
    ptx(d,135,270,'TOMB RAIDER · FABLE',16,WH); ptx(d,135,328,'FF VII · GOD OF WAR',16,WH)
    ptx(d,135,390,'SEGNALE IN AGENDA',20,ORA); ptx(d,135,428,'SALVA LO SHORT',18,CY); ptx(d,135,458,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
