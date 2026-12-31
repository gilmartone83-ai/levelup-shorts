import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
S0=(12,34,30); S1=(38,86,70); STL=(150,165,170); STD=(80,92,98); GLD=(255,206,70); DK=(6,18,16); MINT=(110,255,190)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(S0[i]+(S1[i]-S0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    for x in range(0,PW,30): d.line([(x,26),(x,262)],fill=(24,60,52))
    d.rectangle([0,262,PW,PH],fill=(10,24,22)); d.rectangle([0,262,PW,265],fill=GLD)
def vault(d,x,y,r=48,open_=0.0):
    d.ellipse([x-r-8,y-r-8,x+r+8,y+r+8],fill=STD,outline=(0,0,0),width=2)
    if open_>0:
        d.ellipse([x-r+6,y-r,x+r+6-int(r*open_*1.6),y+r],fill=(10,10,14))
    d.ellipse([x-r+int(r*open_*1.0),y-r,x+r+int(r*open_*1.0)-int(r*open_*0.0),y+r],fill=STL,outline=(0,0,0),width=2) if open_<=0 else None
    if open_>0:
        w=int(r*(1-open_*0.9)); d.polygon([(x-w+int(r*open_*1.2),y-r),(x+w+int(r*open_*1.2),y-r+6),(x+w+int(r*open_*1.2),y+r-6),(x-w+int(r*open_*1.2),y+r)],fill=STL,outline=(0,0,0))
    else:
        d.ellipse([x-r+10,y-r+10,x+r-10,y+r-10],outline=STD,width=3)
        for a in range(0,360,60): d.line([(x,y),(x+int(math.cos(math.radians(a))*(r-14)),y+int(math.sin(math.radians(a))*(r-14)))],fill=STD,width=3)
        d.ellipse([x-8,y-8,x+8,y+8],fill=GLD,outline=(0,0,0))
def handle(d,x,y):
    d.rectangle([x-4,y-30,x+4,y+30],fill=GLD,outline=(0,0,0),width=2); d.rectangle([x-12,y-34,x+4,y-28],fill=GLD,outline=(0,0,0)); d.rectangle([x-12,y+28,x+4,y+34],fill=GLD,outline=(0,0,0))
def bullets(d,t,x0,y,n=5):
    for i in range(n):
        xx=(x0+((t*140+i*34)%190)); d.rectangle([xx,y+i%2*3-3,xx+7,y+i%2*3-1],fill=YE if i%2 else (255,150,40))
def cash(d,x,y,s=1.0):
    d.rectangle([x,y,x+int(34*s),y+int(18*s)],fill=(70,190,110),outline=(0,0,0),width=2); d.ellipse([x+int(10*s),y+int(4*s),x+int(24*s),y+int(14*s)],outline=(20,90,50),width=2)
def siren(d,x,y,t):
    c=RE if int(t*6)%2 else (60,110,255); d.rectangle([x-12,y,x+12,y+10],fill=(40,40,50),outline=(0,0,0)); d.ellipse([x-10,y-16,x+10,y+2],fill=c,outline=(0,0,0),width=2)
    for k in range(3): d.line([(x-22-k*6,y-8-k*3),(x-30-k*6,y-12-k*4)],fill=c,width=2); d.line([(x+22+k*6,y-8-k*3),(x+30+k*6,y-12-k*4)],fill=c,width=2)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        vault(d,135,190,52,0.0); ptx(d,135,100,'CAVEAU FLEECA BANK',12,GLD); ptx(d,135,281,'OCEAN BEACH · GTA 6',8,WH)
    elif k=='bank':
        d.rectangle([50,150,220,250],fill=(70,80,95),outline=(0,0,0),width=2); d.polygon([(40,150),(135,110),(230,150)],fill=(110,120,140),outline=(0,0,0))
        for i in range(4): d.rectangle([62+i*38,164,76+i*38,236],fill=(190,195,205),outline=(0,0,0))
        d.rectangle([108,212,162,250],fill=(30,40,50),outline=(0,0,0)); ptx(d,135,134,'FLEECA',12,GLD)
        ptx(d,135,104,'FILIALE OCEAN BEACH',11,MINT); ptx(d,135,281,'L\'UNICA TROVATA FINORA',8,WH)
    elif k=='handle':
        vault(d,120,190,52,0.0); handle(d,175,190)
        d.ellipse([165,184,185,196],outline=RE,width=2) if int(t*4)%2 else None
        bullets(d,t,30,190,3); ptx(d,135,104,'SPARA ALLA MANIGLIA',12,GLD); ptx(d,135,281,'DA UN LATO DELLA PORTA',8,WH)
    elif k=='door':
        o=min(1.0,lt/2.2); vault(d,110,190,52,o*0.9); bullets(d,t,190,190,2)
        d.rectangle([60,252,210,256],fill=(30,60,50)); d.rectangle([60,252,60+int(150*o),256],fill=MINT)
        ptx(d,135,104,'OGNI COLPO',13,GLD); ptx(d,135,281,'SPINGE LA PORTA UN PO\' PIÙ IN LÀ',8,WH)
    elif k=='cash':
        d.rectangle([30,170,240,250],fill=(14,14,20),outline=STD,width=2)
        n=int(min(1,lt/1.8)*14)
        for i in range(n): cash(d,40+(i%5)*38,176+(i//5)*24,1.0)
        ptx(d,135,104,'BOTTINO RIPORTATO',12,GLD); ptx(d,135,150,'80.000 - 100.000 $',14,MINT); ptx(d,135,281,'SEGNALATO DAI GIOCATORI',8,WH)
    elif k=='police':
        siren(d,135,160,t); cash(d,100,200,1.6); d.rectangle([60,252,210,256],fill=(30,30,60))
        ptx(d,135,104,'L\'ALLARME RESTA ATTIVO',11,RE); ptx(d,135,281,'ARRIVA LA POLIZIA',8,WH)
    elif k=='patch':
        d.rectangle([60,130,210,230],fill=(14,18,30),outline=WH,width=2); ptx(d,135,150,'PATCH?',20,YE if int(t*3)%2 else WH)
        d.rectangle([80,180,190,194],fill=(30,40,70),outline=WH); d.rectangle([82,182,82+int(min(1,lt/2.2)*40),192],fill=MINT)
        ptx(d,135,104,'NON ANCORA CORRETTO',11,GLD); ptx(d,135,281,'SITUAZIONE AL 30 DICEMBRE',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,GLD); ptx(d,18,47,'GTA 6 SEGRETI',9,WH,'lm'); ptx(d,252,47,sc.get('badge','#58'),9,YE,'rm')
def scene32(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell': vault(d,135,150,44,0.0); button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene32; E7.scene=scene32
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),S0); d=ImageDraw.Draw(img); bg(d,0.3); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GTA 6',34,WH); ptx(d,135,98,'CAVEAU',34,GLD); vault(d,120,190,56,0.0); handle(d,182,190); bullets(d,0.3,40,190,3)
    ptx(d,135,330,'GLITCH BANCA',24,RE); ptx(d,135,368,'SPARA ALLA MANIGLIA',16,WH); ptx(d,135,410,'FINO A 100.000 $',19,MINT); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
