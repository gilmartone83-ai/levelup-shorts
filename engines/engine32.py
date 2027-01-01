import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
T0=(3,20,28); T1=(8,46,56); GRID=(14,70,80); AM=(255,176,32); DK=(2,10,16); RD=(235,50,60); TL=(40,230,200)
rnd=random.Random(39); PINGS=[(rnd.randint(14,256),rnd.randint(70,250),rnd.random()*6) for _ in range(39)]
def bg(d,t):
    for k in range(9):
        c=tuple(int(T0[i]+(T1[i]-T0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*30,PW,26+k*30+30],fill=c)
    for x in range(0,PW,27): d.line([(x,28),(x,300)],fill=GRID)
    for y in range(28,300,27): d.line([(0,y),(PW,y)],fill=GRID)
    a=t*1.6; cx,cy=135,165
    for q in range(6):
        aa=a-q*0.08; d.line([(cx,cy),(cx+math.cos(aa)*190,cy+math.sin(aa)*190)],fill=(10+q*6,90-q*10,90-q*10),width=1)
    d.rectangle([0,300,PW,PH],fill=(6,14,22)); d.rectangle([0,300,PW,303],fill=AM)
def pings(d,t,n=39,col=AM):
    for i,(x,y,ph) in enumerate(PINGS[:n]):
        if int(t*2+ph)%3: d.rectangle([x-1,y-1,x+2,y+2],fill=col)
def cross(d,x,y,r,col=RD,t=0):
    r=r+int(math.sin(t*6)*2); d.ellipse([x-r,y-r,x+r,y+r],outline=col,width=2)
    d.line([(x-r-6,y),(x-r+6,y)],fill=col,width=2); d.line([(x+r-6,y),(x+r+6,y)],fill=col,width=2)
    d.line([(x,y-r-6),(x,y-r+6)],fill=col,width=2); d.line([(x,y+r-6),(x,y+r+6)],fill=col,width=2)
def R(d,x0,y0,x1,y1,c,o=(0,0,0)): d.rectangle([x0,y0,x1,y1],fill=c,outline=o)
def sniper(d,x,y):
    R(d,x,y,x+110,y+7,(70,74,86)); R(d,x+110,y+2,x+132,y+5,(40,42,50)); R(d,x-34,y-2,x,y+16,(110,70,40))
    R(d,x+30,y-12,x+64,y-4,(30,34,44)); R(d,x+32,y-10,x+36,y-6,CY); R(d,x+10,y+7,x+18,y+26,(50,54,64)); R(d,x+88,y+7,x+92,y+22,(60,64,76))
def shotgun(d,x,y):
    R(d,x,y,x+112,y+6,(86,86,98)); R(d,x+30,y+6,x+76,y+14,(120,80,40)); R(d,x-34,y-2,x,y+16,(140,90,50)); R(d,x+16,y+6,x+28,y+20,(50,54,64))
    R(d,x+112,y-1,x+116,y+7,(30,30,40))
def muscle(d,x,y,col=(250,110,20)):
    R(d,x,y+16,x+110,y+36,col); R(d,x+26,y,x+82,y+18,col); R(d,x+32,y+3,x+50,y+16,(150,220,255)); R(d,x+56,y+3,x+76,y+16,(150,220,255))
    R(d,x+88,y+8,x+100,y+17,(40,40,50)); R(d,x,y+26,x+6,y+30,(255,240,120))
    for cxx in (x+22,x+88): d.ellipse([cxx-11,y+28,cxx+11,y+50],fill=(20,20,26),outline=(0,0,0)); d.ellipse([cxx-4,y+35,cxx+4,y+43],fill=(180,180,190))
    for i in range(4): d.polygon([(x+10+i*18,y+36),(x+18+i*18,y+36),(x+14+i*18,y+24)],fill=YE)
def supercar(d,x,y):
    d.polygon([(x,y+30),(x+14,y+16),(x+44,y+6),(x+84,y+6),(x+112,y+20),(x+122,y+30)],fill=(200,20,60),outline=(0,0,0))
    d.polygon([(x+46,y+9),(x+82,y+9),(x+100,y+20),(x+46,y+20)],fill=(150,220,255),outline=(0,0,0))
    R(d,x,y+28,x+122,y+36,(160,10,44))
    for cxx in (x+26,x+98): d.ellipse([cxx-11,y+26,cxx+11,y+48],fill=(20,20,26),outline=(0,0,0)); d.ellipse([cxx-4,y+33,cxx+4,y+41],fill=(200,200,210))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        pings(d,t); cross(d,135,165,46,RD,t); ptx(d,135,270,'39 COVI IN TUTTA LEONIDA',8,WH)
    elif k=='sniper':
        sniper(d,84,150); cross(d,160,160,36,RD,t); ptx(d,135,104,'KINGFISHERS',13,AM); ptx(d,135,236,'LAIRD 350',12,CY); ptx(d,135,281,'CECCHINO UNICO',8,WH)
    elif k=='shotgun':
        shotgun(d,90,150); cross(d,150,157,34,RD,t); ptx(d,135,104,'KINGPIN BOWLING',13,AM); ptx(d,135,236,'GUTTERBALL 850',12,CY); ptx(d,135,281,'FUCILE A POMPA UNICO',8,WH)
    elif k=='muscle':
        muscle(d,70,150); ptx(d,135,104,'LA CASCARA MOTEL',13,AM); ptx(d,135,236,'VAPID FIREBUG DOMINATOR',10,CY); ptx(d,135,281,'AUTO UNICA NEL COVO',8,WH)
    elif k=='super':
        supercar(d,64,152); ptx(d,135,104,'VESPUCCI MANSION',13,AM); ptx(d,135,236,'ROYAL RUBY EMERUS',11,CY); ptx(d,135,281,'SUPERCAR UNICA',8,WH)
    elif k=='note':
        for i,(nm,c) in enumerate((('CAPITOLO 1',GR),('CAPITOLO 2',AM),('CAPITOLO 3+',CY))):
            y=138+i*34
            if lt>i*0.3: d.rectangle([40,y-12,230,y+12],fill=(8,26,34),outline=c,width=2); d.rectangle([40,y-12,50,y+12],fill=c); ptx(d,140,y,nm,11,WH,sh=None)
        ptx(d,135,104,'QUANDO SI APRONO',12,AM); ptx(d,135,281,'CAMBIA DA COVO A COVO',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,AM); ptx(d,18,47,'COVI DI GANG',9,WH,'lm')
def scene32(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        pings(d,t,39,CY); cross(d,135,140,34,RD,t); button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene32; E7.scene=scene32
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),T0); d=ImageDraw.Draw(img); bg(d,0.6); pings(d,1.0); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,62,'GTA 6',30,WH); ptx(d,135,118,'39 COVI',44,AM); ptx(d,135,162,'ARMI E AUTO',22,CY)
    sniper(d,84,206); muscle(d,70,246,(250,110,20)); cross(d,160,214,34,RD,0.3)
    ptx(d,135,356,'TUTTE UNICHE',24,RD); ptx(d,135,396,'DOVE TROVARLE',20,WH); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
