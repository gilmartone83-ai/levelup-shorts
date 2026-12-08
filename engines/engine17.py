import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
IN=(40,30,90); PE=(255,170,130); TE=(61,214,192); CR=(255,242,216); PU=(123,79,168); DK=(24,18,56); GO=(255,214,60)
random.seed(17); STARS=[(random.randint(0,PW),random.randint(28,150),random.random()*6) for _ in range(30)]
def dawn(d,t):
    for k in range(17):
        c=tuple(int(IN[i]+(PE[i]-IN[i])*k/16) for i in range(3)); d.rectangle([0,26+k*16,PW,26+k*16+16],fill=c)
    for x,y,p in STARS:
        if int(t*2+p)%2: d.rectangle([x,y,x+1,y+1],fill=CR)
    d.ellipse([95,176,175,256],fill=(255,222,160))
    d.polygon([(0,262),(0,214),(40,186),(80,222),(120,200),(170,230),(215,190),(270,226),(270,262)],fill=PU)
    d.polygon([(0,262),(0,236),(60,214),(130,240),(200,220),(270,244),(270,262)],fill=(70,48,120))
    d.rectangle([0,262,PW,PH],fill=(22,60,66)); d.rectangle([0,262,PW,266],fill=TE); d.rectangle([0,296,PW,299],fill=TE)
    for i,x in enumerate(range(6,270,24)): d.rectangle([x,276+(i%2)*6,x+3,280+(i%2)*6],fill=(40,110,110))
def header(d,sc,lt):
    panel(d,10,32,260,62,DK,TE); ptx(d,18,47,'GTA 6 · KELLY COUNTY',9,CR,'lm'); ptx(d,252,47,sc.get('badge','GUIDA'),9,PE,'rm')
def safe(d,x,y,code,name,on):
    d.rectangle([x-36,y,x+36,y+56],fill=(120,128,150),outline=(0,0,0),width=2); d.rectangle([x-30,y+6,x+30,y+50],fill=(86,94,120))
    d.ellipse([x-12,y+14,x+12,y+38],fill=(200,205,220),outline=(0,0,0),width=2); d.line([(x,y+26),(x+7,y+19)],fill=(0,0,0),width=2)
    d.rectangle([x-24,y+60,x+24,y+78],fill=DK,outline=GO if on else TE); ptx(d,x,y+69,code,10,GO if on else CR,sh=None)
    ptx(d,x,y-8,name,7,CR,sh=None)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='map':
        d.rectangle([40,128,230,240],fill=CR,outline=(0,0,0),width=3)
        for q in range(8): d.line([(48+q*22,134),(48+q*22,234)],fill=(220,205,175))
        for q in range(5): d.line([(46,138+q*22),(224,138+q*22)],fill=(220,205,175))
        for i,(x,y) in enumerate(((80,170),(140,200),(190,160))):
            r=4+int(math.sin(t*6+i)*1.5); d.ellipse([x-r,y-r,x+r,y+r],fill=(220,50,60),outline=(0,0,0))
        button(d,100,248,170,260,GR,'L2 / LT',8,True,lt)
        ptx(d,135,104,'MAPPA AL PIANO SU',11,GO); ptx(d,135,281,'BROOKS BOATWORKS · PORT GELLHORN',8,CR)
    elif k=='safes':
        for i,(x,nm,c) in enumerate(((50,'BROOKS','6823'),(135,'CASCARA','6969'),(220,'BOWLING','0300'))): safe(d,x,146,c,nm,int(lt*1.6)%3==i)
        ptx(d,135,104,'3 CODICI CASSAFORTE',11,GO); ptx(d,135,281,'BOATWORKS · LA CASCARA · KINGPIN',8,CR)
    elif k=='spots':
        d.polygon([(10,236),(24,170),(40,170),(54,236)],fill=(190,80,60),outline=(0,0,0)); ptx(d,32,248,'RED ROCKS',7,CR,sh=None)
        d.rectangle([100,200,170,206],fill=(130,90,50),outline=(0,0,0)); d.rectangle([108,206,112,226],fill=(90,60,30)); d.rectangle([158,206,162,226],fill=(90,60,30)); d.rectangle([90,216,180,236],fill=(60,150,130)); ptx(d,135,248,'PALUDE',7,CR,sh=None)
        d.ellipse([214,196,244,226],fill=(120,120,130),outline=(0,0,0),width=2); d.rectangle([200,232,260,242],fill=(60,120,220)); ptx(d,230,248,'WORN STONE',7,CR,sh=None)
        for x in (32,135,230): d.ellipse([x-5,150+int(math.sin(t*4+x)*3),x+5,160+int(math.sin(t*4+x)*3)],fill=GO)
        ptx(d,135,112,'3 PUNTI DI MEDITAZIONE',11,GO)
        ptx(d,135,281,'POTENZIA IL FOCUS',8,CR)
    elif k=='count':
        for i in range(18):
            x=34+(i%9)*25; y=160+(i//9)*34; on=i<15
            d.ellipse([x-9,y-9,x+9,y+9],fill=GO if on else DK,outline=TE if on else GO,width=2)
            if i in (15,16,17) and int(lt*3)%2: d.ellipse([x-4,y-4,x+4,y+4],fill=GO)
        ptx(d,135,112,'18 MEDITAZIONI',12,GO); ptx(d,135,236,'15 PER IL 100%',10,CR); ptx(d,135,256,'18 PER IL TROFEO',10,PE)
        ptx(d,135,281,'UNA PER JASON, UNA PER LUCIA',8,CR)
def scene17(d,sc,lt,kick,t,sp):
    k=sc['kind']; dawn(d,t)
    if k=='hook':
        safe(d,135,96,'6823','BROOKS',int(lt*4)%2); ptx(d,135,214,'3 CODICI',26-int(kick),GO); ptx(d,135,244,'TUTTI INSIEME',16,CR)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,GO); d.rectangle([135-8+a,172,135+8+a,182],fill=GO); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene17
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),DK); d=ImageDraw.Draw(img); dawn(d,1.0); d.rectangle([0,26,PW,150],fill=DK)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,GO,'lm')
    ptx(d,135,52,'GTA 6',20,CR); ptx(d,135,94,'3 CODICI',34,GO); ptx(d,135,130,'+ 3 PUNTI ZEN',16,TE)
    safe(d,100,176,'6823','',True); safe(d,180,196,'0300','',False)
    ptx(d,135,340,'KELLY COUNTY',22,GO); ptx(d,135,372,'CASSAFORTE E MEDITAZIONE',12,CR); ptx(d,135,402,'TUTTI INSIEME',16,PE); ptx(d,135,458,'LEVELUP',22,GO)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
