import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
C0=(8,4,6); C1=(48,14,12); MOD=(140,140,255); RARE=(255,255,119); UNI=(200,110,45); GOLD=(190,160,90); DK=(6,3,4); BODY=(14,9,8); GREY=(150,140,130)
rnd=random.Random(21); EMB=[(rnd.randint(2,266),rnd.randint(30,298),rnd.random()*6,rnd.random()) for _ in range(40)]
def bg(d,t):
    for k in range(9):
        c=tuple(int(C0[i]+(C1[i]-C0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*30,PW,26+k*30+30],fill=c)
    for x,y,ph,sp in EMB:
        yy=(y-t*(10+sp*16))%270+28
        if int(t*3+ph)%4: d.rectangle([x,yy,x+1,yy+1],fill=(255,int(110+sp*90),40))
    d.rectangle([0,300,PW,PH],fill=DK); d.rectangle([0,300,PW,303],fill=GOLD)
def frame(d,x0,y0,x1,y1,col):
    d.rectangle([x0+4,y0+4,x1+4,y1+4],fill=(2,1,2)); d.rectangle([x0,y0,x1,y1],fill=BODY,outline=GOLD,width=2)
    d.rectangle([x0+2,y0+2,x1-2,y0+46],fill=(40,24,18),outline=col,width=1)
    for xx in (x0+6,x1-6): d.polygon([(xx,y0+24),(xx+5,y0+19),(xx+10,y0+24),(xx+5,y0+29)] if xx<135 else [(xx,y0+24),(xx-5,y0+19),(xx-10,y0+24),(xx-5,y0+29)],fill=col)
def sep(d,x0,x1,y,col=GOLD):
    d.line([(x0+10,y),(x1-10,y)],fill=col,width=1); d.rectangle([(x0+x1)//2-3,y-2,(x0+x1)//2+3,y+2],fill=col)
def chest(d,x,y,s,t):
    d.rectangle([x,y+2*s,x+14*s,y+10*s],fill=(120,70,30),outline=(0,0,0)); d.rectangle([x,y+2*s,x+14*s,y+4*s],fill=(160,100,40),outline=(0,0,0))
    d.rectangle([x+6*s,y+3*s,x+8*s,y+6*s],fill=RARE,outline=(0,0,0)); d.polygon([(x,y+2*s),(x+2*s,y-s),(x+12*s,y-s),(x+14*s,y+2*s)],fill=(140,84,34),outline=(0,0,0))
    g=int(40+abs(math.sin(t*3))*60)
    for i in range(5): d.line([(x+7*s,y+s),(x+2*s+i*2.5*s,y-5*s-g//8)],fill=(255,220,120),width=1)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        ptx(d,135,52,'PATH OF EXILE 2',14,GOLD); ptx(d,135,92,'ATTO 3',44,RARE)
        chest(d,62,150,9,t); ptx(d,135,286,'5 RICOMPENSE PERMANENTI',12,MOD)
    elif k=='item':
        e=min(1,lt/.3); dy=int((1-e)*-40); x0,x1,y0,y1=20,250,40+dy,290+dy; col=sc.get('col',RARE)
        frame(d,x0,y0,x1,y1,col); ptx(d,135,y0+16,sc['zona'],13,col); ptx(d,135,y0+34,sc['boss'],10,GREY,sh=None)
        sep(d,x0,x1,y0+58); ptx(d,135,y0+98,sc['big'][0],46,MOD if int(lt*4)%2 or lt>1.2 else WH); ptx(d,135,y0+142,sc['big'][1],15,MOD)
        sep(d,x0,x1,y0+164)
        yy=y0+180
        for ln in sc['righe']:
            for s in wrap(ln,11,206): ptx(d,135,yy,s,11,(215,205,190),sh=None); yy+=14
        ptx(d,135,y1-9,sc.get('tag','PERMANENTE'),10,UNI,sh=None)
    elif k=='choice':
        e=min(1,lt/.3); dy=int((1-e)*-40); x0,x1,y0,y1=20,250,40+dy,290+dy
        frame(d,x0,y0,x1,y1,UNI); ptx(d,135,y0+16,'THE VENOM CRYPTS',13,UNI); ptx(d,135,y0+34,'SCEGLI UN BONUS',10,GREY,sh=None); sep(d,x0,x1,y0+58)
        for i,(a,b) in enumerate((('+25%','STUN THRESHOLD'),('+30%','ELEMENTAL AILMENT THRESHOLD'),('+25%','VELOCITÀ RIGENERAZIONE MANA'))):
            y=y0+84+i*52; on=(int(lt*1.5)%3==i)
            d.rectangle([x0+12,y-20,x1-12,y+20],fill=(28,18,14),outline=UNI if on else (80,66,50),width=2); ptx(d,x0+38,y,a,16,MOD,sh=None);
            for j,s in enumerate(wrap(b,10,130)): ptx(d,x0+140,y-(len(wrap(b,10,130))-1)*6+j*12,s,10,(215,205,190),'mm',sh=None)
        ptx(d,135,y1-18,'NE PUOI TENERE SOLO UNA',10,RE,sh=None)
    elif k=='boss':
        ptx(d,135,50,'BOSS FINALE',13,RE); ptx(d,135,82,'DORYANI',30,WH); ptx(d,135,108,'THE BLACK CHAMBERS',10,GREY,sh=None)
        for i,(lab,f,col) in enumerate((('FASE 1',1.0,RE),('FASE 2',.5,(200,80,30)))):
            y=150+i*58; ptx(d,24,y-16,lab,11,WH,'lm',sh=None); d.rectangle([22,y-6,248,y+14],fill=(0,0,0),outline=GOLD,width=2)
            w=int(222*f*min(1,max(0,(lt-.2-i*.6)/.7))); d.rectangle([24,y-4,24+w,y+12],fill=col)
        ptx(d,135,262,'A METÀ VITA TORNA CON UNA MACCHINA',10,RARE,sh=None)
def scene36(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        chest(d,62,92,9,t); button(d,50,236,220,270,RE,'ISCRIVITI',16,True,lt)
    else: art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene36; E7.scene=scene36
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),C0); d=ImageDraw.Draw(img); bg(d,0.9)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,58,'PATH OF EXILE 2',18,GOLD); ptx(d,135,108,'ATTO 3',52,RARE); ptx(d,135,158,'BONUS PERMANENTI',20,MOD)
    chest(d,62,204,9,0.5)
    ptx(d,135,330,'+30 SPIRITO',26,WH); ptx(d,135,368,'+10% FUOCO',22,MOD); ptx(d,135,410,'NON PERDERLI',22,RE); ptx(d,135,458,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
