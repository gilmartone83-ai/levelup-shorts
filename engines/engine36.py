import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
P0=(30,22,14); P1=(66,48,30); GD=(236,190,70); BL=(120,200,255); BR=(190,40,40); DK=(14,9,5); VI=(170,120,255)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(P0[i]+(P1[i]-P0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(11)
    for i in range(26):
        x=rnd.randint(0,PW); y=rnd.randint(30,255); r=rnd.randint(1,3)
        if (i+int(t*2))%3: d.rectangle([x,y,x+r,y+r],fill=(84,62,40))
    for x in (6,PW-10): d.rectangle([x,30,x+4,258],fill=(40,28,18))
    d.rectangle([0,262,PW,PH],fill=(10,6,3)); d.rectangle([0,262,PW,265],fill=GD)
def snow(d,x,y,s=1.0,col=BL):
    for a in range(3):
        ang=a*math.pi/3; dx=math.cos(ang)*24*s; dy=math.sin(ang)*24*s; d.line([(x-dx,y-dy),(x+dx,y+dy)],fill=col,width=4)
    d.ellipse([x-5*s,y-5*s,x+5*s,y+5*s],fill=WH)
def bellp(d,x,y,s=1.0):
    d.polygon([(x-22*s,y+16*s),(x-14*s,y-14*s),(x,y-24*s),(x+14*s,y-14*s),(x+22*s,y+16*s)],fill=GD,outline=(0,0,0)); d.rectangle([x-24*s,y+14*s,x+24*s,y+20*s],fill=(190,140,40),outline=(0,0,0)); d.ellipse([x-5*s,y+18*s,x+5*s,y+28*s],fill=(120,80,20),outline=(0,0,0))
def lute(d,x,y,s=1.0):
    d.ellipse([x-20*s,y-4*s,x+20*s,y+36*s],fill=(150,90,40),outline=(0,0,0),width=2); d.ellipse([x-6*s,y+10*s,x+6*s,y+22*s],fill=(20,10,5)); d.rectangle([x-3*s,y-36*s,x+3*s,y-4*s],fill=(110,70,30),outline=(0,0,0)); d.rectangle([x-8*s,y-44*s,x+8*s,y-34*s],fill=(90,55,25),outline=(0,0,0))
    for i in (-1,0,1): d.line([(x+i*3*s,y-34*s),(x+i*3*s,y+28*s)],fill=(230,220,190),width=1)
def orb(d,x,y,s=1.0,t=0):
    r=20*s*(1+0.06*math.sin(t*5)); d.ellipse([x-r,y-r,x+r,y+r],fill=VI,outline=(0,0,0),width=3); d.ellipse([x-r*0.5,y-r*0.6,x-r*0.1,y-r*0.2],fill=(230,210,255))
def heart(d,x,y,s=1.0):
    HR=['.##.##.','#######','#######','.#####.','..###..','...#...']; bmp(d,x-int(3.5*5*s),y-int(3*5*s),HR,int(5*s),BR)
def altar(d,x,y,s=1.0,lit=False):
    d.rectangle([x-8*s,y-14*s,x+8*s,y],fill=(90,90,100),outline=(0,0,0),width=2)
    if lit: d.polygon([(x-4*s,y-14*s),(x,y-28*s),(x+4*s,y-14*s)],fill=VI)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        snow(d,70,186,1.1); bellp(d,135,180,1.1); orb(d,200,186,0.9,t); lute(d,100,236,0.5); heart(d,175,238,0.8)
        ptx(d,135,100,'PATH OF EXILE 2',16,GD); ptx(d,135,281,'ATTO 1 · I BONUS CHE RESTANO',8,WH)
    elif k=='ice':
        snow(d,135,184,2.4); ptx(d,135,104,'CLEARFELL',13,GD); ptx(d,135,246,'BEIRA OF THE ROTTEN PACK',9,CY); ptx(d,135,281,'BOSS DELL\'ATTO 1',8,WH)
    elif k=='bell':
        bellp(d,135,168,1.9); ptx(d,135,104,'THE HUNTING GROUNDS',12,GD); ptx(d,135,246,'THE CROWBELL',10,CY); ptx(d,135,281,'VALGONO PER I SET DI ARMI',8,WH)
    elif k=='lute':
        lute(d,135,180,1.35); ptx(d,135,104,'OGHAM FARMLANDS',13,GD); ptx(d,135,246,'IL LIUTO DI UNA',10,CY); ptx(d,135,281,'RIPORTALO A UNA IN CITTÀ',8,WH)
    elif k=='spirit':
        for i,x in enumerate((60,100,170,210)): altar(d,x,226,1.0 if i in (0,1,3) else 1.5,lt>0.4+i*0.3)
        orb(d,135,170,1.6,t); ptx(d,135,104,'FREYTHORN',13,GD); ptx(d,135,246,'THE KING IN THE MISTS',9,CY); ptx(d,135,281,'SI EVOCA CON GLI ALTARI RITUALI',8,WH)
    elif k=='life':
        heart(d,135,184,3.2); ptx(d,135,104,'OGHAM MANOR',13,GD); ptx(d,135,246,'CANDLEMASS, THE LIVING RITE',9,CY); ptx(d,135,281,'BOSS DELL\'ATTO 1',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,GD); ptx(d,18,47,'POE 2 GUIDA',9,WH,'lm'); ptx(d,252,47,sc.get('tag','#1'),9,GD,'rm')
def scene36(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YE); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene36; E7.scene=scene36
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),P0); d=ImageDraw.Draw(img); bg(d,0.3)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,52,'PATH OF EXILE 2',20,GD); ptx(d,135,92,'ATTO 1',34,WH); ptx(d,135,128,'5 BONUS',28,RE)
    snow(d,55,205,0.9); bellp(d,115,200,0.9); orb(d,175,205,0.8,0); heart(d,225,208,0.8);
    ptx(d,135,330,'DA NON PERDERE',22,WH); ptx(d,135,366,'RESTANO PER',20,GD); ptx(d,135,402,'SEMPRE',30,CY); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
