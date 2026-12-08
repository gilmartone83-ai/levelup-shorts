import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
BK=(10,10,16); GL=(232,190,80); GL2=(150,110,40); CM=(160,24,44); SP=(60,60,80)
random.seed(20); SPARK=[(random.randint(0,PW),random.randint(30,250),random.random()*6) for _ in range(34)]
def stage(d,t):
    d.rectangle([0,26,PW,262],fill=BK)
    for i,x in enumerate((50,135,220)):
        sh=int(math.sin(t*1.6+i*2)*22)
        d.polygon([(x-3,26),(x+3,26),(x+36+sh,262),(x-36+sh,262)],fill=(26,26,38))
    for x,y,p in SPARK:
        if int(t*3+p)%2: d.rectangle([x,y,x+1,y+1],fill=GL)
    d.rectangle([0,262,PW,PH],fill=CM); d.rectangle([0,262,PW,266],fill=GL); d.rectangle([0,296,PW,299],fill=GL)
def header(d,sc,lt):
    panel(d,10,32,260,62,BK,GL); ptx(d,18,47,'GTA 6 · GAME AWARDS',9,WH,'lm'); ptx(d,252,47,sc.get('badge','NEWS'),9,GL,'rm')
def trophy(d,x,y,s=1.0,glint=0):
    w=lambda v:int(v*s)
    d.polygon([(x-w(16),y),(x+w(16),y),(x+w(10),y+w(34)),(x-w(10),y+w(34))],fill=GL,outline=(0,0,0)); d.rectangle([x-w(3),y+w(34),x+w(3),y+w(52)],fill=GL,outline=(0,0,0)); d.rectangle([x-w(14),y+w(52),x+w(14),y+w(60)],fill=GL2,outline=(0,0,0))
    d.ellipse([x-w(26),y+w(4),x-w(12),y+w(24)],outline=GL,width=2); d.ellipse([x+w(12),y+w(4),x+w(26),y+w(24)],outline=GL,width=2)
    if glint: d.rectangle([x-w(8),y+w(6),x-w(6),y+w(22)],fill=WH)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='date':
        trophy(d,135,124,1.2,int(lt*3)%2); ptx(d,135,104,'THE GAME AWARDS 2026',10,GL)
        d.rectangle([40,206,230,246],fill=(24,24,34),outline=GL,width=2); ptx(d,135,218,'NOTTE TRA 10 E 11 DICEMBRE',9,WH,sh=None); ptx(d,135,236,'ORE ITALIANE',9,GL,sh=None)
        ptx(d,135,281,'CERIMONIA DEL 10 DICEMBRE (USA)',8,WH)
    elif k=='nom':
        ptx(d,135,150,'8',64,GL); ptx(d,135,204,'NOMINATION',16,WH)
        d.rectangle([54,222,216,246],fill=CM,outline=GL,width=2); ptx(d,135,234,'GTA 6',13,WH)
        ptx(d,135,104,'GTA 6 CANDIDATO A',11,GL); ptx(d,135,281,'TRA CUI IL GIOCO DELL\'ANNO',8,WH)
    elif k=='goty':
        names=['007 FIRST LIGHT','CONTROL RESONANT','GRAND THEFT AUTO 6','PHANTOM BLADE ZERO','RESIDENT EVIL REQUIEM','ZELDA: OCARINA OF TIME']
        for i,n in enumerate(names):
            y=118+i*22; hi=(i==2); d.rectangle([22,y,248,y+18],fill=CM if hi else (24,24,34),outline=GL if hi else SP,width=2)
            ptx(d,34,y+9,n,9,WH if hi else (200,200,215),'lm',sh=None)
            if hi and int(lt*3)%2: d.rectangle([232,y+5,240,y+13],fill=GL)
        ptx(d,135,104,'I 6 CANDIDATI',11,GL); ptx(d,135,281,'GIOCO DELL\'ANNO',8,WH)
def scene20(d,sc,lt,kick,t,sp):
    k=sc['kind']; stage(d,t)
    if k=='hook':
        trophy(d,135,92,1.9,int(lt*4)%2); ptx(d,135,224,'GTA 6',24-int(kick),GL); ptx(d,135,252,'AI GAME AWARDS',14,WH)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,GL); d.rectangle([135-8+a,172,135+8+a,182],fill=GL); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene20
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),BK); d=ImageDraw.Draw(img); stage(d,1.0); d.rectangle([0,26,PW,150],fill=BK)
    d.rectangle([0,0,PW,25],fill=BK); ptx(d,8,13,'LEVELUP',15,GL,'lm')
    ptx(d,135,52,'GTA 6',20,WH); ptx(d,135,94,'8 NOMINATION',24,GL); ptx(d,135,130,'GAME AWARDS',16,WH)
    trophy(d,135,160,2.2,1)
    ptx(d,135,340,'CANDIDATO A',16,WH); ptx(d,135,372,'GIOCO DELL\'ANNO',18,GL); ptx(d,135,402,'NOTTE 10-11 DICEMBRE',13,WH); ptx(d,135,458,'LEVELUP',22,GL)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
