import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
G1=(10,52,38); G2=(18,86,62); XR=(214,40,57); XY=(255,210,63); SNW=(240,248,255)
random.seed(21); FL=[(random.randint(0,PW),random.randint(26,296),random.random()*6,random.randint(1,2)) for _ in range(70)]
def xmas(d,t):
    for k in range(17):
        c=tuple(int(G1[i]+(G2[i]-G1[i])*k/16) for i in range(3)); d.rectangle([0,26+k*16,PW,26+k*16+16],fill=c)
    for x,y,ph,s in FL:
        yy=26+int(y+t*(18+s*10)+ph*30)%270; xx=int(x+math.sin(t+ph)*6)%PW; d.rectangle([xx,yy,xx+s,yy+s],fill=SNW)
    d.rectangle([0,296,PW,PH],fill=SNW); d.rectangle([0,296,PW,299],fill=XR)
    for x in range(0,PW,18): d.ellipse([x,306,x+10,316],fill=(220,235,250))
    for x in range(8,PW,22):
        d.rectangle([x,26,x+1,34],fill=(60,60,60)); d.ellipse([x-3,34,x+4,41],fill=[XR,XY,(80,220,120),(90,170,255)][(x//22+int(t*2))%4])
def header(d,sc,lt):
    panel(d,10,44,260,70,(6,30,22),XY); ptx(d,18,53,'CASA DI NATALE · KEY LENTO',8,WH,'lm'); ptx(d,252,53,'%d/3'%sc['n'],10,XY,'rm')
    for i in range(3):
        x=18+i*78; d.rectangle([x,60,x+72,65],fill=XY if i<sc['n'] else (40,70,60),outline=(0,0,0))
def house(d,x,y,w=120,h=70):
    d.rectangle([x,y,x+w,y+h],fill=WH,outline=(0,0,0),width=2)
    for i in range(0,w,16): d.rectangle([x+i,y,x+i+7,y+h],fill=XR)
    d.polygon([(x-8,y),(x+w//2,y-34),(x+w+8,y)],fill=(30,110,70),outline=(0,0,0)); d.rectangle([x+w//2-9,y+h-26,x+w//2+9,y+h],fill=(70,40,30),outline=(0,0,0))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='where':
        d.rectangle([0,150,PW,262],fill=(40,120,190)); d.rectangle([0,200,PW,262],fill=(235,215,160)); d.line([(10,214),(260,214)],fill=(90,90,100),width=8)
        ptx(d,135,240,'SUNSET DRIVE',10,(60,40,20),sh=None)
        house(d,100,160,60,40); 
        d.rectangle([16,176,56,208],fill=(180,190,210),outline=(0,0,0),width=2); ptx(d,36,192,'FLEECA',7,(20,40,80),sh=None)
        d.rectangle([206,150,226,208],fill=(130,130,160),outline=(0,0,0),width=2); ptx(d,216,142,'BADGER',7,WH)
        ay=124+int(math.sin(lt*6)*3); d.polygon([(130,ay+14),(122,ay),(138,ay)],fill=XY)
        ptx(d,135,112,'COSTA OVEST DI KEY LENTO',9,WH)
    elif k=='scan':
        house(d,70,150,130,76)
        bx=210; d.rectangle([bx-4,198,bx+36,222],fill=(120,160,220),outline=(0,0,0),width=2); d.polygon([(bx+36,206),(bx+48,212),(bx+36,218)],fill=XR)
        for (cx,cy,sx,sy) in ((50,128,1,1),(220,128,-1,1),(50,244,1,-1),(220,244,-1,-1)): d.line([(cx,cy),(cx+sx*16,cy)],fill=CY,width=2); d.line([(cx,cy),(cx,cy+sy*16)],fill=CY,width=2)
        sy=130+int(((lt*60)%110)); d.line([(50,sy),(220,sy)],fill=CY,width=2)
        ptx(d,135,112,'APP WAiNK → CURIOSITÀ',10,XY); ptx(d,135,262,'BARCA IN MEZZO? SPOSTATI SULLA STRADA',8,WH)
    elif k=='dog':
        x=135; y=176
        d.ellipse([x-34,y,x+34,y+44],fill=WH,outline=(0,0,0),width=2); d.ellipse([x-20,y-26,x+20,y+10],fill=WH,outline=(0,0,0),width=2)
        d.polygon([(x-18,y-24),(x,y-56),(x+18,y-24)],fill=XR,outline=(0,0,0)); d.ellipse([x-5,y-64,x+5,y-54],fill=WH)
        d.rectangle([x-14,y+4,x+14,y+10],fill=XY); 
        for px in (x-26,x+16): d.rectangle([px,y+40,px+10,y+56],fill=(80,200,110),outline=(0,0,0),width=2)
        d.ellipse([x-12,y-10,x-8,y-6],fill=(0,0,0)); d.ellipse([x+8,y-10,x+12,y-6],fill=(0,0,0))
        if int(lt*3)%2==0: d.polygon([(x+44,y-30),(x+52,y-38),(x+60,y-30),(x+52,y-20)],fill=XR)
        ptx(d,135,112,'BARBONCINO FESTIVO',10,XY); ptx(d,135,262,'STUDIA → ANIMALI · ALTRO',9,WH)
    elif k=='boat':
        d.rectangle([10,214,260,262],fill=(40,120,190))
        x0=min(1,lt/3.0)*60
        d.rectangle([20+x0,196,70+x0,224],fill=(190,60,70),outline=(0,0,0),width=2); d.rectangle([70+x0,206,86+x0,214],fill=(120,120,130)); 
        for wx in (28,52): d.ellipse([wx+x0,218,wx+14+x0,232],fill=(20,20,20))
        bx=100+x0; d.polygon([(bx,200),(bx+100,200),(bx+86,222),(bx+10,222)],fill=WH,outline=(0,0,0),width=2); d.rectangle([bx+10,205,bx+80,212],fill=XR)
        d.ellipse([bx+96,196,bx+106,206],fill=XR if int(lt*4)%2 else (255,120,120),outline=(0,0,0)); d.line([(bx+88,200),(bx+80,184)],fill=(120,80,40),width=3); d.line([(bx+94,200),(bx+104,184)],fill=(120,80,40),width=3)
        ptx(d,135,112,'RUDOLPH TAO',12,XY); ptx(d,135,136,'SCANSIONALO, POI TRAINALO',9,WH)
        if int(lt*4)%2==0: d.rectangle([116,244,154,256],fill=XR); ptx(d,135,250,'ALLARME',8,WH,sh=None)
    elif k=='roof':
        house(d,70,190,130,64)
        d.line([(80,176),(190,176)],fill=(120,80,40),width=3)
        d.rectangle([110,160,150,176],fill=XR,outline=(0,0,0),width=2); d.rectangle([150,150,158,162],fill=(160,110,70))
        for rx in (166,184,202): d.rectangle([rx,160,rx+10,176],fill=(150,100,60),outline=(0,0,0)); d.line([(rx+3,160),(rx,150)],fill=(110,70,40),width=2); d.line([(rx+7,160),(rx+10,150)],fill=(110,70,40),width=2)
        ptx(d,135,112,'SUL TETTO',12,XY); ptx(d,135,132,'SLITTA E RENNE',10,WH)
def scene14(d,sc,lt,kick,t,sp):
    k=sc['kind']; xmas(d,t)
    if k=='hook':
        house(d,60,150,150,80)
        ptx(d,135,76-kick*3,'CASA DI NATALE',24,XY if int(lt*4)%2 else WH); ptx(d,135,114,'SEGRETA',30,XR if int(lt*4)%2==0 else WH)
        ptx(d,135,262,'GTA 6 · KEY LENTO',12,WH)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,XY); d.rectangle([135-8+a,172,135+8+a,182],fill=XY); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene14
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),G1); d=ImageDraw.Draw(img); xmas(d,1.0)
    d.rectangle([0,0,PW,25],fill=(6,30,22)); ptx(d,8,13,'LEVELUP',15,XY,'lm')
    ptx(d,135,60,'GTA 6',30,WH); ptx(d,135,104,'CASA DI',26,XY); ptx(d,135,138,'NATALE',34,XR)
    house(d,60,196,150,84)
    ptx(d,135,344,'SEGRETO SU KEY LENTO',16,G1); ptx(d,135,376,'3 COLLEZIONABILI',18,XR); ptx(d,135,408,'+ BARCA A RENNA',16,G1); ptx(d,135,458,'LEVELUP',22,XR)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
