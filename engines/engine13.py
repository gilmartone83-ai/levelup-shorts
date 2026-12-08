import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
CRM=(255,241,222); PINK=(255,181,194); MINT=(168,230,207); LAV=(205,180,219); INK=(91,75,107); SUN=(255,214,120); GRS=(120,200,120); SKY=(190,225,245)
random.seed(3); CL=[(random.randint(0,PW),random.randint(70,150),random.randint(20,40)) for _ in range(5)]
def cozy(d,t):
    d.rectangle([0,26,PW,PH],fill=CRM)
    for y in range(26,296,2):
        if (y//2)%2==0: d.line([(0,y),(PW,y)],fill=(255,236,212))
    for x,y,w in CL:
        xx=int(x+t*6)%(PW+60)-30; d.ellipse([xx,y,xx+w*2,y+w//1.5],fill=WH); d.ellipse([xx+w//2,y-10,xx+w*1.5,y+w//2],fill=WH)
    d.rectangle([0,296,PW,PH],fill=LAV); d.rectangle([0,296,PW,300],fill=PINK)
    for x in range(0,PW,24): d.ellipse([x+4,304,x+12,312],fill=(225,205,235))
def header(d,sc,lt):
    panel(d,10,32,260,62,WH,PINK); ptx(d,18,42,'GIOCHI SPORTIVI COZY',9,INK,'lm'); ptx(d,252,42,'%d/4'%sc['n'],10,INK,'rm')
    for i in range(4):
        x=18+i*58; d.rounded_rectangle([x,49,x+52,57],radius=3,fill=PINK if i<sc['n'] else (235,225,240),outline=INK)
def ball(d,x,y,r=6,col=WH):
    d.ellipse([x-r,y-r,x+r,y+r],fill=col,outline=INK,width=2)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='soccer':
        d.rectangle([14,150,256,236],fill=GRS,outline=INK,width=2)
        for x in range(14,256,40): d.rectangle([x,150,x+19,236],fill=(130,210,130))
        d.rectangle([110,196,130,236],fill=(150,110,80),outline=INK,width=2); d.rectangle([120,176,160,196],fill=(180,140,100),outline=INK,width=2)
        d.rectangle([40,184,60,206],fill=(90,150,255),outline=INK,width=2); d.rectangle([42,172,58,184],fill=(240,200,170),outline=INK,width=2)
        bx=70+int(((lt*30)%100)); by=214-int(abs(math.sin(lt*5))*30); ball(d,min(bx,150),by,7,SUN)
        for q in range(4): d.rectangle([90+q*18+int(math.sin(t*4+q)*3),160+q*6,93+q*18,163+q*6],fill=SUN)
        d.rectangle([200,186,224,210],fill=SUN,outline=INK,width=2); ptx(d,212,198,'?',12,INK,sh=None)
        ptx(d,135,112,'SOCCER STORY',12,INK); ptx(d,135,256,'LA PALLA RISOLVE GLI ENIGMI',9,INK)
    elif k=='golf':
        d.rectangle([14,140,256,240],fill=GRS,outline=INK,width=2); d.ellipse([196,196,216,208],fill=(40,60,40)); d.line([(206,202),(206,160)],fill=INK,width=2); d.polygon([(206,160),(228,168),(206,176)],fill=RE)
        d.rectangle([100,160,116,210],fill=(180,140,100),outline=INK,width=2)
        a=t*3; d.line([(108,185),(108+int(math.cos(a)*26),185+int(math.sin(a)*26))],fill=WH,width=4); d.line([(108,185),(108-int(math.cos(a)*26),185-int(math.sin(a)*26))],fill=WH,width=4)
        p=min(1,lt/2.4); ball(d,int(34+p*166),int(220-math.sin(p*math.pi)*30),6)
        for i in range(6): d.ellipse([20+i*18,252,32+i*18,264],fill=[PINK,MINT,LAV,SUN,SKY,PINK][i],outline=INK)
        ptx(d,200,258,'FINO A 12',9,INK,'lm'); ptx(d,135,112,'GOLF WITH YOUR FRIENDS',11,INK)
    elif k=='vac':
        d.ellipse([40,128,230,250],fill=SKY,outline=INK,width=2)
        for i,(c,nm,x,y) in enumerate(((SKY,'MARE',80,170),(GRS,'CITTÀ',160,170),(LAV,'MONTAGNA',80,214),(WH,'NEVE',160,214))):
            d.rounded_rectangle([x-36,y-18,x+36,y+18],radius=6,fill=c,outline=INK,width=2); ptx(d,x,y,nm,8,INK,sh=None)
        d.ellipse([192,214,214,234],fill=(190,140,90),outline=INK,width=2); d.ellipse([200,208,214,220],fill=(190,140,90),outline=INK)
        ptx(d,135,112,'GO VACATION · 4 ZONE',11,INK); ptx(d,135,262,'50+ MINIGIOCHI · VILLA · CAGNOLINO',9,INK)
    elif k=='tennis':
        d.rectangle([20,140,250,240],fill=(80,150,210),outline=INK,width=2); d.rectangle([30,148,240,232],outline=WH,width=2); d.line([(135,140),(135,240)],fill=WH,width=2)
        x=60+int((math.sin(lt*3)+1)/2*150); ball(d,x,190-int(abs(math.sin(lt*6))*24),5,SUN)
        d.rectangle([128,136,142,244],fill=(235,235,245)); 
        for sx in (50,220):
            d.ellipse([sx-14,184,sx+14,212],outline=INK,width=3,fill=None); d.line([(sx,212),(sx,230)],fill=INK,width=3)
        ptx(d,135,112,'MARIO TENNIS FEVER',11,INK); ptx(d,135,260,'SWITCH 2 · 12/02/2026',10,INK)
def scene13(d,sc,lt,kick,t,sp):
    k=sc['kind']; cozy(d,t)
    if k=='hook':
        ptx(d,135,70-kick*3,'STACCA',30,(214,84,126) if int(lt*4)%2 else INK); ptx(d,135,112,'LA TESTA',26,INK); ptx(d,135,152,'4 GIOCHI',24,INK); ptx(d,135,186,'SPORTIVI COZY',20,(214,84,126))
        for i,c in enumerate((PINK,MINT,LAV,SUN)): ball(d,50+i*57,244+int(math.sin(t*4+i)*4),11,c)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,SUN); d.rectangle([135-8+a,172,135+8+a,182],fill=SUN); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene13
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),CRM); d=ImageDraw.Draw(img); cozy(d,1.0)
    d.rectangle([0,0,PW,25],fill=INK); ptx(d,8,13,'LEVELUP',15,SUN,'lm')
    ptx(d,135,56,'4 GIOCHI',34,INK); ptx(d,135,100,'SPORTIVI',30,(214,84,126)); ptx(d,135,140,'COZY',44,INK)
    for i,c in enumerate((PINK,MINT,LAV,SUN)): ball(d,48+i*58,214,18,c)
    ptx(d,135,262,'RELAX TOTALE',16,INK)
    ptx(d,135,348,'PER STACCARE',22,INK); ptx(d,135,378,'DA TUTTO',22,(255,120,160)); ptx(d,135,420,'CALCIO · GOLF · TENNIS',12,INK); ptx(d,135,458,'LEVELUP',22,INK)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
