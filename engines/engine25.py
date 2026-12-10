import math, random
import numpy as np
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
P0=(22,10,58); P1=(80,34,140); PU=(140,82,255); GD=(255,212,60); OR=(255,130,40); TE=(46,242,193); DKP=(14,6,38)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(P0[i]+(P1[i]-P0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(11)
    for i in range(40):
        x=rnd.randint(0,PW); y=rnd.randint(30,250)
        if (i+int(t*3))%4: d.rectangle([x,y,x+1,y+1],fill=WH if i%3 else GD)
    d.rectangle([0,262,PW,299],fill=(30,16,70)); d.rectangle([0,262,PW,265],fill=(110,70,200))
def dragon(d,x,y,t,s=1.0,col=PU,fire=False):
    f=math.sin(t*8)*5*s; K=(0,0,0); LT=(210,170,255); WG=(170,70,200); WG2=(110,40,150)
    def P(pts,fill,w=1): d.polygon([(x+px*s,y+py*s) for px,py in pts],fill=fill,outline=K)
    # far wing
    P([(-2,-6),(-22,-40-f/s),(-34,-26-f/s*.6),(-26,-16),(-16,-10)],WG2)
    # tail with spade
    P([(-16,-2),(-34,6),(-48,2+f/s*.3),(-56,10+f/s*.3),(-50,16+f/s*.3),(-40,12),(-24,12),(-14,8)],col)
    P([(-56,10+f/s*.3),(-66,4+f/s*.3),(-62,16+f/s*.3),(-66,24+f/s*.3),(-54,18+f/s*.3)],GD)
    # back spikes
    for i in range(6):
        bx=-14+i*7; by=-9-(2 if i<3 else 0)+(i>3)*(i-3)*(-1)
        P([(bx,by),(bx+3,by-6),(bx+6,by)],GD)
    # body
    P([(-20,-2),(-12,-10),(6,-12),(14,-6),(16,6),(8,12),(-8,12),(-18,8)],col)
    P([(-14,4),(10,4),(8,11),(-8,11)],LT)
    # legs
    P([(-12,10),(-8,10),(-6,20),(-14,20)],col); P([(4,10),(9,10),(11,20),(3,20)],col)
    for lx in (-14,3): P([(lx,20),(lx+9,20),(lx+10,23),(lx,23)],GD)
    # neck + head
    P([(8,-8),(16,-26),(24,-34),(31,-30),(24,-14),(14,2)],col)
    P([(24,-38),(38,-40),(50,-33),(49,-28),(38,-26),(28,-26),(24,-30)],col)
    P([(30,-26),(48,-27),(46,-23),(32,-23)],LT)
    P([(26,-38),(16,-52),(32,-41)],GD); P([(31,-39),(26,-54),(38,-41)],GD)
    P([(22,-36),(12,-38),(18,-31)],GD)
    d.rectangle([x+34*s,y-35*s,x+38*s,y-31*s],fill=(255,240,90),outline=K); d.rectangle([x+36*s,y-34*s,x+37*s,y-32*s],fill=K)
    d.rectangle([x+46*s,y-32*s,x+48*s,y-30*s],fill=K)
    if fire:
        P([(50,-31),(66,-38),(60,-30),(76,-30),(62,-26),(68,-18),(52,-26)],OR); P([(52,-30),(62,-32),(58,-28),(66,-27),(56,-25)],(255,235,90))
    # near wing
    P([(2,-8),(-6,-44-f/s),(-22,-58-f/s),(-18,-40-f/s*.7),(-38,-48-f/s*.6),(-28,-30-f/s*.4),(-44,-30),(-28,-18),(-16,-10)],WG)
    for ex,ey in ((-22,-58),(-38,-48),(-44,-30)):
        d.line([(x+0*s,y-8*s),(x+ex*s,y+(ey-(f/s if ey<-40 else 0))*s)],fill=(70,20,100),width=1)
def island(d,x,y,w):
    d.polygon([(x-w,y),(x+w,y),(x+w//2,y+18),(x-w//2,y+26)],fill=(90,60,40),outline=(0,0,0)); d.rectangle([x-w,y-5,x+w,y],fill=(60,170,90),outline=(0,0,0))
def gem(d,x,y,c=TE): d.polygon([(x,y-7),(x+6,y),(x,y+7),(x-6,y)],fill=c,outline=(0,0,0))
def box(d,x,y,name,col):
    d.rectangle([x-30,y-22,x+30,y+22],fill=col,outline=WH,width=2); ptx(d,x,y,name,10,WH,sh=None)
def art25(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        dragon(d,int(60+lt/2.6*150),185+int(math.sin(t*4)*8),t,1.4,fire=lt>1.2); gem(d,60,130); gem(d,210,215,GD)
        ptx(d,135,100,'SPYRO',22,GD)
    elif k=='title':
        island(d,60,200,34); island(d,200,230,30); island(d,135,170,26)
        d.rectangle([128,128,142,170],fill=(150,100,200),outline=(0,0,0)); d.polygon([(124,128),(146,128),(135,108)],fill=(190,60,90),outline=(0,0,0))
        gem(d,60,185); gem(d,200,215,GD); ptx(d,135,100,'A REALM BEYOND',12,TE); ptx(d,135,281,'TOYS FOR BOB',8,WH)
    elif k=='fly':
        for i in range(6): d.rectangle([int(30+i*30-(lt*50)%30),210+int(math.sin(i)*20),int(54+i*30-(lt*50)%30),213+int(math.sin(i)*20)],fill=(120,90,200))
        dragon(d,135,204+int(math.sin(t*5)*6),t,1.55); ptx(d,135,100,'VOLO VERO',13,GD); ptx(d,135,281,'NON SOLO PLANATE',8,WH)
    elif k=='plat':
        for i,(n,c,x,y) in enumerate((('PS5',(30,70,180),70,170),('XBOX',(30,140,60),200,170),('SWITCH 2',(200,40,50),70,230),('PC',(70,70,90),200,230))):
            if lt>i*0.25: box(d,x,y,n,c)
        ptx(d,135,118,'PIATTAFORME',12,YE); ptx(d,135,281,'4 PIATTAFORME',8,WH)
    elif k=='spring':
        d.rectangle([40,130,230,244],fill=(240,235,250),outline=(0,0,0),width=3); d.rectangle([40,130,230,152],fill=(180,60,120),outline=(0,0,0),width=3)
        ptx(d,135,141,'2027',12,WH,sh=None); ptx(d,135,195,'PRIMAVERA',22,(60,40,110),sh=None)
        for i,x in enumerate((70,110,160,200)): d.ellipse([x-8,222-int(math.sin(t*4+i)*2),x+8,238],fill=(255,150,190),outline=(0,0,0)); d.rectangle([x-1,232,x+1,246],fill=(60,150,70))
        ptx(d,135,112,'USCITA',12,GD); ptx(d,135,281,'DATA E PREZZO: NON UFFICIALI',8,WH)
    elif k=='tga':
        d.rectangle([60,226,210,248],fill=(40,20,60),outline=GD,width=2)
        d.polygon([(110,226),(160,226),(152,180),(118,180)],fill=GD,outline=(0,0,0)); d.ellipse([100,150,170,196],fill=GD,outline=(0,0,0)); ptx(d,135,173,'TGA',12,(80,40,20),sh=None)
        for i in range(8): a=t*3+i*.8; d.rectangle([int(135+math.cos(a)*70),int(185+math.sin(a)*34),int(135+math.cos(a)*70)+3,int(185+math.sin(a)*34)+3],fill=WH if i%2 else GD)
        ptx(d,135,112,'GAME AWARDS',12,GD); ptx(d,135,281,'NOTTE 10-11 DICEMBRE',8,WH)
def header25(d,sc):
    panel(d,10,32,260,62,DKP,PU); ptx(d,18,47,'NEWS GIOCHI',9,WH,'lm')
def scene25(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        dragon(d,135,172,t,1.5,fire=int(t*3)%2==0); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else:
        header25(d,sc); art25(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene25; E7.scene=scene25
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),P0); d=ImageDraw.Draw(img); bg(d,1.0); d.rectangle([0,262,PW,PH],fill=(30,16,70)); d.rectangle([0,262,PW,266],fill=(110,70,200))
    d.rectangle([0,0,PW,25],fill=DKP); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'SPYRO',40,GD); ptx(d,135,100,'TORNA!',34,WH); island(d,50,252,36); island(d,225,256,30); gem(d,215,120)
    dragon(d,120,226,1.0,1.6,fire=True); ptx(d,135,330,'NUOVO GIOCO',18,TE); ptx(d,135,362,'DOPO QUASI 18 ANNI',16,WH); ptx(d,135,410,'PRIMAVERA 2027',22,GD); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
