import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
BK=(20,16,14); BR=(59,31,26); GD=(201,162,74); CR=(179,38,46); PCH=(232,220,192); VI=(120,70,190); ST=(86,78,72)
random.seed(15); EMB=[(random.randint(0,PW),random.randint(30,290),random.random()*6) for _ in range(40)]
def rome(d,t):
    for k in range(17):
        c=tuple(int(BK[i]+(BR[i]-BK[i])*k/16) for i in range(3)); d.rectangle([0,26+k*16,PW,26+k*16+16],fill=c)
    d.ellipse([190,50,236,96],fill=(150,110,90)); d.ellipse([200,46,246,92],fill=BK)
    x=0
    for i in range(7):
        d.rectangle([14+i*38,150,28+i*38,262],fill=ST,outline=(0,0,0)); d.rectangle([10+i*38,146,32+i*38,154],fill=(110,100,92))
    for ex,ey,ph in EMB:
        yy=296-int((ey+t*(14+ph*3))%260); 
        if int(t*3+ph)%2: d.rectangle([ex,yy,ex+1,yy+1],fill=(255,150,60))
    d.rectangle([0,262,PW,PH],fill=(36,28,24)); d.rectangle([0,262,PW,266],fill=GD)
    d.rectangle([0,296,PW,300],fill=GD)
def torch(d,x,y,t,lit=True):
    d.rectangle([x-2,y,x+2,y+26],fill=(110,80,50),outline=(0,0,0))
    if lit:
        h=10+int(math.sin(t*12+x)*3); d.polygon([(x,y-h),(x+7,y+2),(x-7,y+2)],fill=(255,150,40)); d.polygon([(x,y-h+6),(x+4,y+2),(x-4,y+2)],fill=(255,220,100))
def header(d,sc,lt):
    panel(d,10,32,260,62,BK,GD); ptx(d,18,47,'DARKSHAPER: CAESAR',9,PCH,'lm'); ptx(d,252,47,'ANNUNCIO',9,GD,'rm')
def figure(d,x,y,col=(30,20,50),s=1):
    d.polygon([(x-14*s,y+46*s),(x-8*s,y),(x+8*s,y),(x+14*s,y+46*s)],fill=col,outline=(0,0,0)); d.ellipse([x-9*s,y-12*s,x+9*s,y+4*s],fill=col,outline=(0,0,0)); d.rectangle([x-4*s,y-6*s,x+4*s,y-3*s],fill=(255,70,70))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='logo':
        d.arc([60,126,210,276],180,360,fill=PCH,width=6)
        for i in range(5):
            x=64+i*30; d.arc([x-10,176,x+20,216],180,360,fill=PCH,width=4); d.rectangle([x-12,196,x-8,246],fill=PCH)
        torch(d,40,206,t); torch(d,230,206,t); ptx(d,135,112,'ROMA ANTICA · DARK FANTASY',9,GD)
        ptx(d,135,281,'STORMIND GAMES · AUTORI DI REMOTHERED',8,PCH)
    elif k=='hero':
        d.polygon([(125,128),(135,116),(145,128)],fill=GD); ptx(d,135,104,'CESARE',9,GD)
        d.line([(135,132),(135,166)],fill=GD,width=2); ptx(d,175,150,'BERSAGLI',8,PCH,'lm')
        figure(d,135,176,s=1.1)
        for q in range(4):
            a=q*1.57+t*2; d.line([(135,222),(135+int(math.cos(a)*34),222+int(math.sin(a)*10)+4)],fill=VI,width=3)
        ptx(d,135,281,'ARTEMIUS · ASSASSINO DELLE OMBRE',9,PCH)
    elif k=='stealth':
        lit=int(lt*.7)%2==0
        d.rectangle([20,150,250,240],fill=(30,24,22),outline=(0,0,0),width=2); torch(d,52,170,t,lit)
        if lit: d.polygon([(150,205),(60,150),(60,240)],fill=(70,50,35))
        figure(d,176,196,col=(20,14,28) if not lit else (45,30,70),s=.7); figure(d,96,198,col=(120,50,50),s=.7)
        for i,(nm,x) in enumerate((('MOVIMENTO',50),('OMBRE',135),('NEMICI',220))):
            d.rectangle([x-36,270,x+36,288],fill=BK,outline=GD); ptx(d,x,279,nm,7,PCH,sh=None)
        ptx(d,135,112,'LUCE E OMBRA',11,GD); ptx(d,135,134,'SPEGNI LE TORCE' if True else '',9,PCH)
    elif k=='realm':
        cx,cy=190,196
        for r in range(5): d.ellipse([cx-10-r*8,cy-10-r*8,cx+10+r*8,cy+10+r*8],outline=VI,width=2)
        p=min(1,lt/2.2); gx=70+p*100; sc_=1-p*.7; figure(d,int(gx),int(190-6*p),col=(120,50,50),s=.9*sc_+.1)
        for i,y in enumerate((158,196,234)):
            d.line([(20,y),(40,y)],fill=GD,width=2); d.polygon([(40,y-4),(48,y),(40,y+4)],fill=GD)
        ptx(d,135,112,'REGNO DELLE OMBRE',11,VI if int(lt*3)%2 else PCH); ptx(d,135,281,'PIÙ STRADE PER OGNI BERSAGLIO',9,PCH)
    elif k=='date':
        d.rectangle([40,134,130,230],fill=PCH,outline=(0,0,0),width=3); d.rectangle([40,134,130,160],fill=CR); ptx(d,85,147,'EARLY ACCESS',8,WH)
        ptx(d,85,192,'Q4',26,BK,sh=None); ptx(d,85,218,'2027',14,BK,sh=None)
        d.rectangle([150,150,244,214],fill=(30,40,60),outline=GD,width=2); ptx(d,197,172,'PC',16,WH); ptx(d,197,198,'STEAM',11,PCH)
        ptx(d,135,112,'QUANDO ESCE',11,GD); ptx(d,135,281,'PIATTAFORME ALTRE: NON ANNUNCIATE',8,PCH)
def scene15(d,sc,lt,kick,t,sp):
    k=sc['kind']; rome(d,t)
    if k=='hook':
        figure(d,135,108,s=1.5); torch(d,50,190,t); torch(d,220,190,t)
        ptx(d,135,214,'ROMA ANTICA',26-int(kick),GD); ptx(d,135,246,'DARK FANTASY',22,CR if int(lt*4)%2 else PCH)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,GD); d.rectangle([135-8+a,172,135+8+a,182],fill=GD); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene15
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),BK); d=ImageDraw.Draw(img); rome(d,1.0); d.rectangle([0,26,PW,146],fill=BK)
    d.rectangle([0,0,PW,25],fill=BK); ptx(d,8,13,'LEVELUP',15,GD,'lm')
    ptx(d,135,54,'NUOVO GIOCO',20,PCH); ptx(d,135,92,'DARKSHAPER',30,GD); ptx(d,135,128,'CAESAR',30,CR)
    figure(d,135,176,s=1.5); torch(d,50,214,1.0); torch(d,220,214,1.0)
    ptx(d,135,340,'ROMA ANTICA DARK FANTASY',14,PCH); ptx(d,135,372,'ASSASSINO DELLE OMBRE',16,GD); ptx(d,135,404,'EARLY ACCESS Q4 2027',14,PCH); ptx(d,135,458,'LEVELUP',22,GD)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
