import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
A0=(22,20,30); A1=(44,34,50); OR=(255,150,40); DK=(8,6,14); HP=(235,60,80); ST=(70,220,120); FC=(80,170,255); PANEL=(16,14,26)
STATS={'HP':('SALUTE',HP),'ST':('RESISTENZA',ST),'FC':('CONCENTRAZIONE',FC)}
HEART=['.##.##.','#######','#######','.#####.','..###..','...#...']
BOLT=['..##','.##.','###.','.###','..##','.##.','##..']
EYE=['..#####..','.#######.','####.####','####.####','.#######.','..#####..']
rnd=random.Random(5); SPARK=[(rnd.randint(4,264),rnd.randint(32,296),rnd.random()*6) for _ in range(24)]
def bg(d,t):
    for k in range(9):
        c=tuple(int(A0[i]+(A1[i]-A0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*30,PW,26+k*30+30],fill=c)
    off=int(t*12)%20
    for x in range(-40,PW+40,20): d.line([(x+off,28),(x+off-36,300)],fill=(36,30,46),width=1)
    for x,y,ph in SPARK:
        if int(t*2+ph)%3: d.rectangle([x,y,x+1,y+1],fill=OR)
    d.rectangle([0,300,PW,PH],fill=DK); d.rectangle([0,300,PW,303],fill=OR)
def bars(d,fill,hi=None,lt=0):
    panel(d,10,32,260,92,PANEL,OR)
    for i,(k,lab) in enumerate((('HP','SALUTE'),('ST','RESISTENZA'),('FC','CONCENTRAZIONE'))):
        y=42+i*16; col=STATS[k][1]; f=fill.get(k,0.4)
        ptx(d,16,y+3,lab,9,WH if hi is None or hi==k else (110,110,130),'lm',sh=None)
        d.rectangle([122,y-2,252,y+8],fill=(0,0,0),outline=(90,90,110)); w=int(128*min(1,f)); d.rectangle([123,y-1,123+w,y+7],fill=col)
        if hi==k and int(lt*5)%2: d.rectangle([123+w-4,y-1,123+w,y+7],fill=WH)
def card(d,sc,lt,t):
    k=sc['stat']; col=STATS[k][1] if k in STATS else OR; e=min(1,lt/.35); dx=int((1-e)**2*-260)
    x0,x1=16+dx,254+dx; d.rectangle([x0+4,104+4,x1+4,286+4],fill=(4,2,10)); d.rectangle([x0,104,x1,286],fill=PANEL,outline=col,width=3)
    d.rectangle([x0+3,107,x1-3,130],fill=col); ptx(d,(x0+x1)//2,119,sc['tag'],11,DK if k!='HP' else WH,sh=None)
    ptx(d,(x0+x1)//2,152,sc['nome'],15,WH)
    ys=172
    for ln in sc['righe']:
        for s in wrap(ln,11,212):
            ptx(d,(x0+x1)//2,ys,s,11,(210,215,235),sh=None); ys+=16
    if sc.get('note'): d.rectangle([x0+14,262,x1-14,280],fill=(40,30,10),outline=OR,width=1); ptx(d,(x0+x1)//2,271,sc['note'],9,OR,sh=None)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        bars(d,{'HP':min(1,lt/1.6),'ST':min(1,max(0,lt-.3)/1.6),'FC':min(1,max(0,lt-.6)/1.6)},None,lt)
        ptx(d,135,122,'MAX',52,OR if int(lt*4)%2 else YE); ptx(d,135,178,'PER SEMPRE',22,WH)
        bmp(d,40,214,HEART,6,HP); bmp(d,110,214,BOLT,8,ST); bmp(d,188,218,EYE,6,FC)
        ptx(d,135,282,'I BONUS PERMANENTI DI GTA 6',10,(200,205,230),sh=None)
    elif k=='card':
        st=sc['stat']; base={'HP':.35,'ST':.35,'FC':.35}
        fl=dict(base)
        for kk in sc.get('boost',[]): fl[kk]=min(1,.35+.6*min(1,max(0,(lt-.5)/1.2)))
        bars(d,fl,st if st in base else None,lt); card(d,sc,lt,t)
    elif k=='gym':
        bars(d,{'HP':.4+.15*min(1,lt/2),'ST':.4+.15*min(1,lt/2),'FC':.35},None,lt)
        panel(d,16,104,254,286,PANEL,OR); ptx(d,135,124,'PALESTRA DI CASA',13,OR)
        x=135+int(math.sin(t*5)*6); y=186-abs(int(math.sin(t*5)*10))
        d.rectangle([x-50,y,x+50,y+5],fill=(170,170,190)); d.rectangle([x-56,y-12,x-46,y+17],fill=(60,60,80)); d.rectangle([x+46,y-12,x+56,y+17],fill=(60,60,80))
        d.rectangle([x-8,y+5,x+8,y+40],fill=(60,80,120))
        ptx(d,135,246,'SALUTE + RESISTENZA',11,WH); ptx(d,135,266,'UN PO\' OGNI GIORNO',10,(200,205,230),sh=None)
def scene35(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        bars(d,{'HP':1,'ST':1,'FC':1},None,lt); bmp(d,135-54,112,E7.BELL,9,YE); button(d,50,238,220,270,RE,'ISCRIVITI',16,True,lt)
    else: art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene35; E7.scene=scene35
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),A0); d=ImageDraw.Draw(img); bg(d,0.7)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    bars(d,{'HP':1,'ST':1,'FC':1},None,0)
    ptx(d,135,122,'GTA 6',28,WH); ptx(d,135,170,'MAX',56,OR); ptx(d,135,220,'PER SEMPRE',26,YE)
    bmp(d,40,244,HEART,6,HP); bmp(d,112,240,BOLT,8,ST); bmp(d,188,248,EYE,6,FC)
    ptx(d,135,330,'SALUTE · RESISTENZA',18,WH); ptx(d,135,362,'CONCENTRAZIONE',20,CY); ptx(d,135,410,'COME SBLOCCARLI',20,RE); ptx(d,135,458,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
