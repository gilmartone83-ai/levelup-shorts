import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
# look "time loop": nero/cremisi con anelli rotanti e verde acqua
N0=(14,4,12); N1=(66,12,34); TE=(40,230,200); OR=(255,150,40); DK=(6,2,10); PK=(255,70,120)
def bg(d,t):
    for k in range(9):
        c=tuple(int(N0[i]+(N1[i]-N0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    for r,sp in ((120,.6),(86,-.9),(54,1.3)):
        a0=(t*sp*60)%360
        for s in range(0,360,90): d.arc([135-r,170-r,135+r,170+r],a0+s,a0+s+50,fill=(120,26,60),width=2)
    d.rectangle([0,262,PW,299],fill=(16,6,16)); d.rectangle([0,262,PW,265],fill=TE)
    for x in range(0,PW,18): d.rectangle([x,272+(x//18%2)*8,x+8,276+(x//18%2)*8],fill=(36,14,34))
def ring(d,cx,cy,r,t,col=TE,w=4):
    a0=(t*140)%360
    for s in (0,180): d.arc([cx-r,cy-r,cx+r,cy+r],a0+s,a0+s+140,fill=col,width=w)
    for s in (0,180):
        a=math.radians(a0+s+140); px=cx+r*math.cos(a); py=cy+r*math.sin(a)
        d.polygon([(px+7*math.cos(a+1.9),py+7*math.sin(a+1.9)),(px+7*math.cos(a-1.9),py+7*math.sin(a-1.9)),(px+9*math.cos(a+math.pi/2),py+9*math.sin(a+math.pi/2))],fill=col)
def gift(d,x,y,s=1.0,t=0):
    w=44*s; h=36*s; by=y+math.sin(t*5)*2
    d.rectangle([x-w,by-h,x+w,by+h],fill=(200,30,60),outline=(0,0,0),width=2)
    d.rectangle([x-w-4*s,by-h-12*s,x+w+4*s,by-h+6*s],fill=(230,50,80),outline=(0,0,0),width=2)
    d.rectangle([x-6*s,by-h-12*s,x+6*s,by+h],fill=YE,outline=(0,0,0))
    d.ellipse([x-24*s,by-h-34*s,x-2*s,by-h-12*s],outline=YE,width=3); d.ellipse([x+2*s,by-h-34*s,x+24*s,by-h-12*s],outline=YE,width=3)
def clock(d,cx,cy,r,t,hour=17,rot=True):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(20,8,24),outline=TE,width=4)
    for k in range(12):
        a=math.radians(k*30-90); d.line([(cx+(r-9)*math.cos(a),cy+(r-9)*math.sin(a)),(cx+(r-3)*math.cos(a),cy+(r-3)*math.sin(a))],fill=WH,width=2)
    ah=math.radians((hour%12)*30-90); d.line([(cx,cy),(cx+r*.5*math.cos(ah),cy+r*.5*math.sin(ah))],fill=YE,width=5)
    am=math.radians((t*90 if rot else 0)-90); d.line([(cx,cy),(cx+r*.8*math.cos(am),cy+r*.8*math.sin(am))],fill=PK,width=3)
    d.ellipse([cx-4,cy-4,cx+4,cy+4],fill=WH)
def cross(d,cx,cy,r,col=PK):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=col,width=3)
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        d.line([(cx+dx*(r-8),cy+dy*(r-8)),(cx+dx*(r+14),cy+dy*(r+14))],fill=col,width=3)
    d.rectangle([cx-2,cy-2,cx+2,cy+2],fill=col)
def man(d,x,y,col,lt=0):
    d.ellipse([x-9,y-40,x+9,y-22],fill=(30,20,30),outline=col,width=2); d.rectangle([x-12,y-20,x+12,y+14],fill=(30,20,30),outline=col,width=2)
    d.rectangle([x-12,y+14,x-3,y+40],fill=(30,20,30),outline=col); d.rectangle([x+3,y+14,x+12,y+40],fill=(30,20,30),outline=col)
def header(d,sc): panel(d,10,32,260,62,DK,TE); ptx(d,18,47,'NEWS GIOCHI #24',10,WH,'lm',sh=(0,0,0))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        ring(d,135,196,66,t,TE,3); gift(d,135,196,1.3,t); ptx(d,135,82,'GIOCO GRATIS',16,OR); ptx(d,135,284,'SOLO OGGI SU EPIC',9,WH)
    elif k=='game':
        cross(d,135,170,56); d.rectangle([40,100,230,124],fill=DK,outline=TE,width=2); ptx(d,135,112,'DEATHLOOP',14,WH,sh=None)
        ptx(d,135,246,'SPARATUTTO IN PRIMA PERSONA',9,CY); ptx(d,135,282,'DI ARKANE LYON · BETHESDA',9,WH)
    elif k=='loop':
        ring(d,135,176,58,t,PK,4); ring(d,135,176,40,-t,TE,3)
        man(d,108,178,TE); man(d,162,178,PK); ptx(d,135,98,'ISOLA DI BLACKREEF',11,OR); ptx(d,135,284,'DUE ASSASSINI RIVALI',10,WH)
    elif k=='epic':
        d.rectangle([40,100,230,214],fill=(10,10,24),outline=WH,width=3); d.rectangle([48,108,222,206],fill=(24,10,34))
        d.rectangle([115,214,155,230],fill=(70,70,90),outline=(0,0,0)); d.rectangle([90,230,180,238],fill=(70,70,90),outline=(0,0,0))
        ptx(d,135,134,'EPIC GAMES STORE',11,WH); ptx(d,135,158,'PER PC',12,CY)
        if int(lt*3)%2==0 or lt>1.5: button(d,78,172,192,198,(30,150,90),'OTTIENI · 0 €',11,True,lt)
        ptx(d,135,284,'GRATIS PER 24 ORE',10,YE)
    elif k=='clock':
        clock(d,135,168,56,t); ptx(d,135,88,'SCADE ALLE',11,WH); ptx(d,135,244,'17:00 DI OGGI',16,PK if int(lt*4)%2 else YE); ptx(d,135,278,'26 DICEMBRE · ORA ITALIANA',9,CY)
def scene32(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell': ring(d,135,150,70,t,TE,3); clock(d,135,150,44,t); button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene32; E7.scene=scene32
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),N0); d=ImageDraw.Draw(img); bg(d,0.4); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,58,'GRATIS',40,OR); ptx(d,135,100,'FINO ALLE 17',22,WH); ring(d,135,196,64,0.6,TE,4); gift(d,135,204,1.3,0.2)
    ptx(d,135,330,'DEATHLOOP',32,PK); ptx(d,135,372,'SU EPIC · OGGI',20,WH); ptx(d,135,414,'CORRI!',24,YE); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
