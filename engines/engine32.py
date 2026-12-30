import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
G0=(2,14,10); G1=(8,40,30); GL=(70,255,150); GD=(20,90,60); AM=(255,190,40); DK=(2,10,8)
def crt(d,t):
    for k in range(9):
        c=tuple(int(G0[i]+(G1[i]-G0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*30,PW,26+k*30+30],fill=c)
    for y in range(30,300,6): d.line([(0,y),(PW,y)],fill=(6,26,20))
    d.rectangle([0,262,PW,PH],fill=(6,22,18)); d.rectangle([0,262,PW,265],fill=GL)
def rec(d,t,x=232,y=76):
    if int(t*2)%2: d.ellipse([x-12,y-4,x-4,y+4],fill=RE)
    ptx(d,x,y,'REC',9,WH,'lm')
def frame(d,x0,y0,x1,y1,col=GL):
    d.rectangle([x0,y0,x1,y1],outline=col,width=2)
    for (a,b) in ((x0,y0),(x1,y0),(x0,y1),(x1,y1)): d.rectangle([a-2,b-2,a+2,b+2],fill=col)
def desk(d,x,y,lt=0,i=0):
    d.rectangle([x,y,x+56,y+8],fill=(90,70,50),outline=(0,0,0)); d.rectangle([x+4,y+8,x+8,y+34],fill=(60,45,30)); d.rectangle([x+48,y+8,x+52,y+34],fill=(60,45,30))
    d.rectangle([x+14,y-26,x+42,y-4],fill=(30,40,60),outline=(0,0,0),width=2); d.rectangle([x+17,y-23,x+39,y-8],fill=(50,200,140) if int(lt*3+i)%3 else (30,120,90))
    d.rectangle([x+24,y-4,x+32,y],fill=(60,60,70))
    d.arc([x+2,y-24,x+16,y-6],180,360,fill=AM,width=2); d.rectangle([x,y-12,x+4,y-6],fill=AM)
def phone(d,x,y,on):
    d.rectangle([x,y,x+9,y+16],fill=(40,44,60),outline=(0,0,0)); d.rectangle([x+1,y+2,x+8,y+13],fill=GL if on else GD)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        frame(d,16,84,254,250); rec(d,t)
        desk(d,40,200,lt,0); desk(d,110,200,lt,1); desk(d,180,184,lt,2)
        ptx(d,135,104,'UFFICIO SEGRETO',13,GL); ptx(d,135,281,'GTA 6 · CAMERA 01',8,WH)
        if int(t*3)%2: ptx(d,135,136,'? ? ?',16,AM)
    elif k=='found':
        d.rectangle([34,110,236,222],fill=(10,16,22),outline=GL,width=3); d.rectangle([42,118,228,214],fill=(14,30,34))
        for i in range(6):
            d.rectangle([60+i*24,170-i*5,76+i*24,214],fill=(30,70,70))
        d.ellipse([112,140,158,186],fill=(255,255,255),outline=(0,0,0),width=2); d.polygon([(128,150),(128,176),(150,163)],fill=RE)
        ptx(d,135,98,'VIDEO DEL 27/12',12,GL); ptx(d,135,240,'CONDIVISO DAI FAN',10,CY); ptx(d,135,281,'DI GTA VI CENTRE',9,WH)
    elif k=='desks':
        for i in range(3):
            if lt>i*.35: desk(d,26+i*78,196,lt,i)
        ptx(d,135,104,'POSTAZIONI',14,GL); ptx(d,135,248,'COMPUTER E CUFFIE',10,CY); ptx(d,135,281,'NELLA STANZA VUOTA',8,WH)
    elif k=='phones':
        d.rectangle([24,120,246,250],fill=(30,34,52),outline=(0,0,0),width=2)
        for r in range(4):
            d.rectangle([24,146+r*26,246,148+r*26],fill=(90,80,70))
            for c in range(16):
                if lt>(c+r*16)*.02: phone(d,30+c*13,128+r*26,(c*3+r*5+int(lt*4))%4>0)
        ptx(d,135,104,'DECINE DI TELEFONI',12,GL); ptx(d,135,281,'COLLEGATI TRA LORO',9,WH)
    elif k=='wall':
        d.rectangle([22,108,248,250],fill=(24,26,30),outline=WH,width=2); ptx(d,135,100,'TOP TARGETS',13,RE)
        n=0
        for r in range(3):
            for c in range(5):
                x=32+c*42; y=118+r*42; n+=1
                if lt>n*.12:
                    d.rectangle([x,y,x+32,y+36],fill=(200,200,205),outline=(0,0,0),width=2); d.ellipse([x+9,y+5,x+23,y+19],fill=(120,120,125)); d.rectangle([x+5,y+21,x+27,y+33],fill=(120,120,125))
                    if r==1 and c==2: d.rectangle([x,y,x+32,y+36],outline=RE,width=3)
        ptx(d,135,281,'PIÙ DI 10 FOTO · QUASI TUTTI ANZIANI',9,WH)
    elif k=='empty':
        frame(d,16,84,254,250,GD); rec(d,t)
        d.rectangle([60,130,210,236],fill=(14,34,30),outline=GD,width=2); d.rectangle([115,170,155,236],fill=(40,50,60),outline=(0,0,0),width=2)
        d.rectangle([160,190,172,212],fill=(30,30,40),outline=GL); 
        for i in range(6): d.rectangle([162+(i%2)*5,192+(i//2)*6,164+(i%2)*5,194+(i//2)*6],fill=GL)
        ptx(d,135,104,'UFFICIO VUOTO',13,GL); ptx(d,135,281,'PORTA CON TASTIERINO',8,WH)
        if int(t*2)%2: ptx(d,135,150,'NESSUNA MISSIONE',9,AM)
def header(d,sc):
    panel(d,10,32,260,62,DK,GL); ptx(d,18,47,'GTA 6 SEGRETI',9,WH,'lm'); ptx(d,252,47,sc.get('badge','#58'),9,AM,'rm')
def scene32(d,sc,lt,kick,t,sp):
    k=sc['kind']; crt(d,t)
    if k=='bell':
        d.rectangle([40,70,230,200],fill=(10,16,22),outline=GL,width=3); ptx(d,135,92,'LEVELUP',24,YE); ptx(d,135,122,'NEWS, CURIOSITÀ E GUIDE',9,WH); ptx(d,135,138,'SU GIOCHI E CONSOLE',9,WH)
        a=math.sin(t*9)*3; bmp(d,135-30+a,150,E7.BELL,5,YE)
        button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene32; E7.scene=scene32
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),G0); d=ImageDraw.Draw(img); crt(d,0.4); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GTA 6',30,WH); ptx(d,135,100,'UFFICIO',34,GL); ptx(d,135,140,'SEGRETO',34,RE)
    frame(d,16,164,254,262); desk(d,40,240,0,0); desk(d,110,240,0,1); desk(d,180,240,0,2)
    rec(d,0.0,232,176)
    ptx(d,135,330,'TRUFFATORI',24,AM); ptx(d,135,366,'MURO DI VITTIME',18,WH); ptx(d,135,404,'TROVATO!',26,GL); ptx(d,135,452,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
