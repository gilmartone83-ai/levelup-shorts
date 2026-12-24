import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
import engine33 as E33
S0=(40,10,80); S1=(255,110,120); S2=(255,190,80); PK=(255,70,170); TL=(40,230,220); DK=(20,6,40)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(S0[i]+(S1[i]-S0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    if not dark:
        d.ellipse([85,150,185,250],fill=S2)
        for y in range(176,250,10): d.rectangle([85,y,185,y+2+(y-176)//20],fill=tuple(int(S1[i]) for i in range(3)))
    for x,h in ((20,70),(250,80)):
        d.rectangle([x-2,262-h,x+2,262],fill=(15,5,30))
        for a in range(5): ang=-1.9+a*0.9; d.line([(x,262-h),(x+math.cos(ang)*22,262-h+math.sin(ang)*-12+8)],fill=(15,5,30),width=3)
    d.rectangle([0,262,PW,PH],fill=(15,5,30)); d.rectangle([0,262,PW,265],fill=TL)
def truck(d,x,y,s=1.0):
    E33.van(d,x,y,s,(190,200,210)); d.rectangle([x-24*s,y-4*s,x+8*s,y+2*s],fill=(255,200,50)); 
def sticky(d,x,y,s=1.0,on=True):
    d.rectangle([x-10*s,y-6*s,x+10*s,y+6*s],fill=(40,60,160),outline=(0,0,0),width=2); d.ellipse([x-3*s,y-3*s,x+3*s,y+3*s],fill=RE if on else (90,20,20))
def boom(d,x,y,s,t):
    pts=[]
    for i in range(16):
        r=(26 if i%2==0 else 12)*s; a=i*math.pi/8; pts.append((x+math.cos(a)*r,y+math.sin(a)*r))
    d.polygon(pts,fill=(255,200,50),outline=(0,0,0)); d.ellipse([x-8*s,y-8*s,x+8*s,y+8*s],fill=WH)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        truck(d,135+int(math.sin(lt*3)*4),210,2.0); ptx(d,135,100,'FURGONE BLINDATO',16,YE); ptx(d,135,281,'GTA 6 · A CLASSIC BLITZ PLAY',8,WH)
    elif k=='where':
        d.rectangle([60,130,210,230],fill=(30,10,60),outline=PK,width=3)
        for i in range(3): d.rectangle([76+i*44,150,100+i*44,226],fill=(70,50,110),outline=(0,0,0),width=2)
        ptx(d,135,140,'VICE CITY',10,TL); ptx(d,135,104,'LIBERA ESPLORAZIONE',12,YE); ptx(d,135,246,'DAL CAPITOLO 3',10,CY); ptx(d,135,281,'NON È UNA MISSIONE',8,WH)
    elif k=='shop':
        d.rectangle([40,150,230,226],fill=(60,30,50),outline=(0,0,0),width=3); d.rectangle([40,150,230,170],fill=PK,outline=(0,0,0),width=2); ptx(d,135,160,'AMMU-NATION',10,WH)
        for i in range(3): sticky(d,80+i*55,200,1.5)
        ptx(d,135,104,'COMPRA STICKY BOMB',13,YE); ptx(d,135,281,'SI TROVANO DA AMMU-NATION',8,WH)
    elif k=='plant':
        truck(d,135,210,2.0)
        if lt<1.6: sticky(d,86,208,1.1,int(lt*6)%2==0)
        else: boom(d,86,208,1.6,t)
        d.rectangle([188,222,216,226],fill=CY); ptx(d,200,246,'DISTANZA',8,CY)
        ptx(d,135,104,'PORTE POSTERIORI',13,YE); ptx(d,135,281,'POI ALLONTANATI E FAI ESPLODERE',8,WH)
    elif k=='billy':
        d.rectangle([60,140,210,220],fill=(30,10,60),outline=RE,width=3); d.line([(60,140),(210,220)],fill=RE,width=3); d.line([(210,140),(60,220)],fill=RE,width=3)
        ptx(d,135,170,'MISSIONE',14,WH); ptx(d,135,196,'DI BILLY',14,WH)
        ptx(d,135,104,'ATTENZIONE',13,RE); ptx(d,135,246,'NON VALE PER IL TROFEO',9,CY); ptx(d,135,281,'SERVE LA RAPINA IN LIBERA ESPLORAZIONE',8,WH)
    elif k=='trophy':
        E33.vault  # keep import used
        d.rectangle([105,150,165,190],fill=(255,200,50),outline=(0,0,0),width=3); d.rectangle([128,190,142,214],fill=(255,200,50),outline=(0,0,0)); d.rectangle([108,214,162,226],fill=(200,150,30),outline=(0,0,0),width=2)
        d.ellipse([84,156,106,184],outline=(255,200,50),width=4); d.ellipse([164,156,186,184],outline=(255,200,50),width=4)
        ptx(d,135,104,'IL TROFEO ARRIVA',13,YE); ptx(d,135,246,'SOLO SE SPARISCI DALLA POLIZIA',9,CY); ptx(d,135,281,'BRONZO SU PS5 · 10G SU XBOX',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,PK); ptx(d,18,47,'GTA 6 GUIDA',9,WH,'lm'); ptx(d,252,47,sc.get('tag','#59'),9,YE,'rm')
def scene35(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t,1 if k=='bell' else 0)
    if k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YE); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene35; E7.scene=scene35
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),S0); d=ImageDraw.Draw(img); bg(d,0.3)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,54,'GTA 6',28,WH); ptx(d,135,92,'FURGONE',32,YE); ptx(d,135,126,'BLINDATO',30,PK)
    truck(d,95,225,1.6); boom(d,205,215,1.4,0)
    ptx(d,135,330,'COME SBLOCCARE',20,WH); ptx(d,135,366,'IL TROFEO',28,YE); ptx(d,135,410,'CLASSIC BLITZ',20,CY); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
