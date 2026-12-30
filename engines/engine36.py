import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS
B0=(8,6,6); B1=(44,14,12); RUST=(170,70,30); TOX=(120,255,80); BL=(230,30,30); DK=(10,6,8); GY=(90,90,96)
def bg(d,t,red=False):
    for k in range(9):
        c=tuple(int(B0[i]+(B1[i]-B0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*30,PW,26+k*30+30],fill=c)
    r=random.Random(int(t*10)%7)
    for _ in range(50): x=r.randint(0,PW); y=r.randint(30,296); d.rectangle([x,y,x+1,y],fill=(60,40,40))
    if red and int(t*3)%2: d.rectangle([0,26,PW,300],fill=(60,8,8))
    d.rectangle([0,300,PW,PH],fill=DK); d.rectangle([0,300,PW,303],fill=BL)
def collar(d,x,y,t,s=1.0):
    d.ellipse([x-34*s,y-12*s,x+34*s,y+16*s],outline=GY,width=int(6*s)); d.rectangle([x-14*s,y+8*s,x+14*s,y+24*s],fill=(40,40,46),outline=(0,0,0),width=2)
    d.ellipse([x-4*s,y+13*s,x+4*s,y+21*s],fill=BL if int(t*4)%2 else (80,10,10))
def tv(d,x,y,t,w=90,h=70):
    d.rectangle([x,y,x+w,y+h],fill=(40,40,46),outline=(0,0,0),width=3); r=random.Random(int(t*12))
    for yy in range(y+6,y+h-6,3):
        for xx in range(x+6,x+w-6,4):
            if r.random()<.5: d.rectangle([xx,yy,xx+3,yy+2],fill=(200,200,210) if r.random()<.6 else (90,90,100))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        tv(d,28,110,t); collar(d,190,160,t,1.4); ptx(d,135,100,'TRAPPOLA DI SAW',12,TOX); ptx(d,135,264,'GTA 6 · HYDE ISLAND',9,WH)
    elif k=='where':
        d.rectangle([0,200,PW,262],fill=(14,34,60)); 
        for x in range(0,PW,22): d.line([(x,214+int(math.sin(t*3+x)*2)),(x+12,214+int(math.sin(t*3+x)*2))],fill=(60,100,150),width=2)
        d.polygon([(60,200),(100,160),(150,150),(200,162),(230,200)],fill=(20,40,24),outline=(0,0,0)); ptx(d,145,176,'HYDE ISLAND',10,TOX)
        bx=30+int(lt*30)%200; d.polygon([(bx,226),(bx+36,226),(bx+28,238),(bx+8,238)],fill=(150,150,160),outline=(0,0,0)); d.rectangle([bx+14,214,bx+18,226],fill=WH)
        ptx(d,135,110,'SOLO IN BARCA',13,WH); ptx(d,135,281,'IL PERSONAGGIO È DA SOLO',8,WH)
    elif k=='trap':
        d.rectangle([30,110,240,240],fill=(60,30,24),outline=(0,0,0),width=3)
        for x in range(38,240,14): d.line([(x,114),(x,236)],fill=(48,22,18),width=2)
        d.ellipse([120,116,150,136],fill=BL if int(t*3)%2 else (90,10,10)); collar(d,135,200,t,1.6); ptx(d,135,98,'CONTAINER',11,WH); ptx(d,135,281,'SE LASCI L\'ISOLA: BOOM',9,BL)
    elif k=='gear':
        d.line([(135,120),(135,190)],fill=(90,90,96),width=4); d.polygon([(110,120),(160,120),(150,142),(120,142)],fill=YE if int(t*3)%2 else (200,170,40),outline=(0,0,0))
        d.rectangle([60,210,120,222],fill=(80,80,90),outline=(0,0,0),width=2); d.rectangle([70,222,82,242],fill=(60,60,70),outline=(0,0,0)); ptx(d,90,200,'PISTOLA',9,WH)
        d.rectangle([150,210,240,220],fill=(110,80,50),outline=(0,0,0),width=2); d.rectangle([150,216,200,224],fill=(70,70,80),outline=(0,0,0)); ptx(d,195,200,'FUCILE',9,WH)
        ptx(d,135,100,'PUNTI ILLUMINATI',11,YE)
    elif k=='hunt':
        d.rectangle([160,150,190,230],fill=(30,36,34),outline=(0,0,0),width=2); d.ellipse([162,126,188,152],fill=(36,42,40),outline=(0,0,0),width=2); d.rectangle([164,136,186,142],fill=TOX)
        d.rectangle([50,200,110,226],fill=(70,50,40),outline=(0,0,0),width=2); d.polygon([(110,200),(130,190),(130,208),(110,212)],fill=(70,50,40),outline=(0,0,0)); d.ellipse([122,194,126,198],fill=BL if int(t*4)%2 else (80,10,10))
        for x in (56,100): d.rectangle([x,226,x+6,244],fill=(70,50,40))
        ptx(d,80,184,'CANE',9,WH); ptx(d,175,244,'BRACCONIERE',9,TOX); d.ellipse([110,150,124,164],outline=RE,width=2); ptx(d,135,100,'MIRA ALLA TESTA',11,YE)
    elif k=='reward':
        d.rectangle([40,214,200,222],fill=(60,60,70),outline=(0,0,0),width=2); d.rectangle([200,208,248,214],fill=(60,60,70)); d.rectangle([60,200,100,216],fill=(110,80,50),outline=(0,0,0),width=2); d.rectangle([120,198,160,208],fill=(30,30,40),outline=TOX)
        ptx(d,135,150,'FF-50',22,YE); ptx(d,135,100,'ISLAND POACHER',12,TOX)
        d.polygon([(40,250),(70,236),(100,250)],fill=RUST,outline=(0,0,0)); d.rectangle([48,250,92,262],fill=RUST,outline=(0,0,0)); ptx(d,200,250,'BOATHOUSE',9,WH)
def header(d,sc):
    panel(d,10,32,260,62,DK,BL); ptx(d,18,47,'GTA 6 SEGRETI',9,WH,'lm'); ptx(d,252,47,sc.get('badge','#61'),9,TOX,'rm')
def scene36(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t,red=(sc.get('art')=='trap'))
    if k=='bell':
        d.rectangle([36,70,234,210],fill=DK,outline=BL,width=3); ptx(d,135,100,'LEVELUP',26,YE); ptx(d,135,134,'NEWS, CURIOSITÀ E GUIDE',9,WH); ptx(d,135,150,'SU GIOCHI E CONSOLE',9,WH)
        a=math.sin(t*9)*3; bmp(d,135-30+a,166,E7.BELL,5,YE); button(d,50,230,220,274,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene36; E7.scene=scene36
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),B0); d=ImageDraw.Draw(img); bg(d,0.4); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GTA 6',30,WH); ptx(d,135,98,'TRAPPOLA',30,BL); ptx(d,135,134,'DI SAW',30,TOX)
    tv(d,24,170,0.3,100,80); collar(d,196,210,0.3,1.5)
    ptx(d,135,330,'COLLARE',26,YE); ptx(d,135,366,'ESPLOSIVO',26,BL); ptx(d,135,408,'COME USCIRNE',20,WH); ptx(d,135,452,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
