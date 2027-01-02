import os, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import engine7 as E7
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, tw, pf, wrap
LW,LH=480,270; W2,H2=1920,1080; FPS=30
C0=(8,4,6); C1=(48,14,12); MOD=(140,140,255); RARE=(255,255,119); UNI=(200,110,45); GOLD=(190,160,90); DK=(6,3,4); BODY=(14,9,8); GREY=(150,140,130); ORA=(255,150,40)
rnd=random.Random(21); EMB=[(rnd.randint(2,478),rnd.randint(22,200),rnd.random()*6,rnd.random()) for _ in range(60)]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def bg(d,t):
    for k in range(9):
        c=tuple(int(C0[i]+(C1[i]-C0[i])*k/8) for i in range(3)); d.rectangle([0,22+k*20,LW,22+k*20+20],fill=c)
    for x,y,ph,sp in EMB:
        yy=(y-t*(8+sp*14))%176+22
        if int(t*3+ph)%4: d.rectangle([x,yy,x+1,yy+1],fill=(255,int(110+sp*90),40))
def chest(d,x,y,s,t):
    d.rectangle([x,y+2*s,x+14*s,y+10*s],fill=(120,70,30),outline=(0,0,0)); d.rectangle([x,y+2*s,x+14*s,y+4*s],fill=(160,100,40),outline=(0,0,0))
    d.rectangle([x+6*s,y+3*s,x+8*s,y+6*s],fill=RARE,outline=(0,0,0)); d.polygon([(x,y+2*s),(x+2*s,y-s),(x+12*s,y-s),(x+14*s,y+2*s)],fill=(140,84,34),outline=(0,0,0))
    g=int(40+abs(math.sin(t*3))*60)
    for i in range(5): d.line([(x+7*s,y+s),(x+2*s+i*2.5*s,y-5*s-g//8)],fill=(255,220,120),width=1)
def frame(d,x0,y0,x1,y1,col):
    d.rectangle([x0+3,y0+3,x1+3,y1+3],fill=(2,1,2)); d.rectangle([x0,y0,x1,y1],fill=BODY,outline=GOLD,width=2)
    d.rectangle([x0+2,y0+2,x1-2,y0+30],fill=(40,24,18),outline=col,width=1)
def sep(d,x0,x1,y):
    d.line([(x0+8,y),(x1-8,y)],fill=GOLD,width=1); d.rectangle([(x0+x1)//2-3,y-2,(x0+x1)//2+3,y+2],fill=GOLD)
def caption(d,lines,lt,x0=14,x1=466,y0=204,y1=250):
    sizes={'w':12,'y':15,'c':11}; cols={'w':WH,'y':YE,'c':CY}; items=[]
    for st,txt in lines:
        for ln in wrap(txt,sizes[st],x1-x0-20): items.append((st,ln))
    hh=sum(sizes[s]+3 for s,_ in items)+10; yy0=y0+(y1-y0-hh)//2; panel(d,x0,yy0,x1,yy0+hh)
    n=int(lt*120)+40; y=yy0+6
    for st,ln in items:
        ptx(d,x0+10,y+sizes[st]/2,ln[:max(0,n)],sizes[st],cols[st],'lm'); n-=len(ln); y+=sizes[st]+3
def side(d,lines,lt):
    sizes={'w':13,'y':17,'c':12}; cols={'w':WH,'y':YE,'c':CY}; items=[]
    for st,txt in lines:
        for ln in wrap(txt,sizes[st],212): items.append((st,ln))
    hh=sum(sizes[s]+5 for s,_ in items)+14; y0=24+(176-hh)//2; panel(d,236,y0,472,y0+hh)
    n=int(lt*120)+40; y=y0+8
    for st,ln in items:
        ptx(d,246,y+sizes[st]/2,ln[:max(0,n)],sizes[st],cols[st],'lm'); n-=len(ln); y+=sizes[st]+5
def route(d,sc,lt,t):
    nodes=sc['nodes']; n=len(nodes); xs=[int(46+i*(388/(n-1))) if n>1 else 240 for i in range(n)]; ys=[120+int(math.sin(i*1.6)*22) for i in range(n)]
    for i in range(n-1):
        p=min(1,max(0,(lt*1.6-i*.5)))
        x0,y0,x1,y1=xs[i],ys[i],xs[i+1],ys[i+1]
        d.line([(x0,y0),(x0+(x1-x0)*p,y0+(y1-y0)*p)],fill=GOLD,width=3)
    for i,nd in enumerate(nodes):
        x,y=xs[i],ys[i]; on=lt*1.6>=i*.5-.2
        if not on: continue
        kind=nd.get('k','z'); col={'z':(120,110,100),'b':RE,'r':RARE}[kind]
        if kind=='b': d.polygon([(x,y-11),(x+11,y),(x,y+11),(x-11,y)],fill=(120,20,24),outline=col,width=2)
        elif kind=='r': d.polygon([(x,y-12),(x+4,y-4),(x+12,y-4),(x+6,y+2),(x+8,y+11),(x,y+6),(x-8,y+11),(x-6,y+2),(x-12,y-4),(x-4,y-4)],fill=RARE,outline=(0,0,0))
        else: d.ellipse([x-8,y-8,x+8,y+8],fill=(50,40,34),outline=col,width=2)
        up=(i%2==0); ly=y-34 if up else y+20
        lines=wrap(nd['n'],10,84)
        if up: ly=y-18-len(lines)*11
        for j,s in enumerate(lines): ptx(d,x,ly+j*11,s,10,WH,sh=(0,0,0))
        if nd.get('lv'): ptx(d,x,y+1,str(nd['lv']),9,WH,sh=None)
        sub=nd.get('s')
        if sub:
            sy=(ly-11 if up else ly+len(lines)*11+2)
            ptx(d,x,sy,sub,9,RARE if kind=='r' else (255,120,110),sh=(0,0,0))
    ptx(d,240,34,sc.get('head',''),13,GOLD)
def item(d,sc,lt,t):
    e=ease(lt/.3); dy=int((1-e)*-40); x0,x1,y0,y1=20,220,28+dy,196+dy; col=sc.get('col',RARE)
    frame(d,x0,y0,x1,y1,col); ptx(d,120,y0+10,sc['zona'],11,col); ptx(d,120,y0+23,sc['boss'],9,GREY,sh=None)
    sep(d,x0,x1,y0+38); ptx(d,120,y0+78,sc['big'][0],40,MOD if int(lt*4)%2 or lt>1.2 else WH); ptx(d,120,y0+112,sc['big'][1],13,MOD)
    sep(d,x0,x1,y0+130); ptx(d,120,y1-16,'PERMANENTE',9,UNI,sh=None)
def choice(d,sc,lt,t):
    e=ease(lt/.3); dy=int((1-e)*-40); x0,x1,y0,y1=14,226,28+dy,196+dy
    frame(d,x0,y0,x1,y1,UNI); ptx(d,120,y0+10,'THE VENOM CRYPTS',11,UNI); ptx(d,120,y0+23,'SCEGLI UN BONUS',9,GREY,sh=None)
    for i,(a,b) in enumerate((('+25%','STUN THRESHOLD'),('+30%','ELEMENTAL AILMENT THRESHOLD'),('+25%','VELOCITÀ RIGENERAZIONE MANA'))):
        y=y0+58+i*42; on=(int(lt*1.2)%3==i)
        d.rectangle([x0+8,y-17,x1-8,y+17],fill=(28,18,14),outline=UNI if on else (80,66,50),width=2); ptx(d,x0+34,y,a,14,MOD,sh=None)
        ls=wrap(b,9,118)
        for j,s in enumerate(ls): ptx(d,x0+128,y-(len(ls)-1)*5+j*10,s,9,(215,205,190),'mm',sh=None)
def boss(d,sc,lt,t):
    ptx(d,120,40,'DORYANI',30,WH); ptx(d,120,66,'THE BLACK CHAMBERS',9,GREY,sh=None)
    for i,(lab,f,col) in enumerate((('FASE 1',1.0,RE),('FASE 2',.5,(200,80,30)))):
        y=104+i*44; ptx(d,18,y-14,lab,10,WH,'lm',sh=None); d.rectangle([16,y-6,224,y+10],fill=(0,0,0),outline=GOLD,width=2)
        w=int(204*f*min(1,max(0,(lt-.3-i*.8)/.8))); d.rectangle([18,y-4,18+w,y+8],fill=col)
def summary(d,sc,lt,t):
    ptx(d,240,34,'I 5 BONUS PERMANENTI',13,GOLD)
    rows=(('JUNGLE RUINS','+2 PUNTI PASSIVI'),('VENOM CRYPTS','1 BONUS A SCELTA'),('JIQUANI\'S MACHINARIUM','+10% RES. FUOCO'),('THE AZAK BOG','+30 SPIRITO'),('AGGORAT','+2 PUNTI PASSIVI'))
    for i,(a,b) in enumerate(rows):
        y=58+i*28
        if lt>i*.5:
            d.rectangle([40,y-11,440,y+11],fill=(22,14,12),outline=GOLD if i%2 else UNI,width=1); ptx(d,52,y,a,11,WH,'lm',sh=None); ptx(d,428,y,b,11,MOD,'rm',sh=None)
def title(d,sc,lt,t):
    ptx(d,240,56,'PATH OF EXILE 2',24,GOLD); ptx(d,240,98,'ATTO 3',54,RARE); ptx(d,240,142,'ZONE, BOSS E BONUS',16,MOD)
    chest(d,150,215,5,t); chest(d,330,215,5,t+1)
def bell(d,sc,lt,t):
    chest(d,60,70,9,t); ptx(d,300,70,'TI È PIACIUTA?',20,YE); ptx(d,300,100,'ISCRIVITI A LEVELUP',14,WH); button(d,230,122,370,154,RE,'ISCRIVITI',16,True,lt)
class Long:
    def __init__(self,spec):
        self.s=spec; self.sc=spec['scenes']; self.starts=np.cumsum([0]+[x['d'] for x in self.sc]); self.dur=float(self.starts[-1]); self.nf=int(round(self.dur*FPS))
    def frame(self,i):
        sp=self.s; t=i/FPS; n=len(self.sc); si=min(int(np.searchsorted(self.starts,t,side='right')-1),n-1); sc=self.sc[si]; lt=t-self.starts[si]
        img=Image.new('RGB',(LW,LH),C0); d=ImageDraw.Draw(img); bg(d,t); k=sc['kind']
        d.rectangle([0,0,LW,21],fill=DK); ptx(d,8,11,'LEVELUP',14,YE,'lm'); ptx(d,240,11,sp.get('head','PATH OF EXILE 2 · ATTO 3'),11,GOLD)
        d.rectangle([0,21,LW,23],fill=(40,30,20)); d.rectangle([0,21,int(LW*t/self.dur),23],fill=YE)
        if k=='title': title(d,sc,lt,t)
        elif k=='route': route(d,sc,lt,t)
        elif k=='item': item(d,sc,lt,t)
        elif k=='choice': choice(d,sc,lt,t)
        elif k=='boss': boss(d,sc,lt,t)
        elif k=='sum': summary(d,sc,lt,t)
        elif k=='bell': bell(d,sc,lt,t)
        elif k=='text': chest(d,60,80,6,t)
        if k in ('item','choice','boss','text') and sc.get('lines'): side(d,sc['lines'],lt)
        elif sc.get('lines'): caption(d,sc['lines'],lt)
        d.rectangle([0,252,LW,LH],fill=DK); d.rectangle([0,252,LW,253],fill=GOLD)
        ptx(d,240,264,sp['source'],9,(170,175,210),sh=None)
        if lt<.1 and si>0: img=Image.blend(img,Image.new('RGB',(LW,LH),(255,255,255)),.4*(1-lt/.1))
        big=img.resize((W2,H2),Image.NEAREST); arr=np.asarray(big).astype(np.float32); arr[3::4]*=.88
        return arr.astype(np.uint8).tobytes()
_cur=[None]
def _f(i): return _cur[0].frame(i)
def render(spec,out):
    sh=Long(spec); _cur[0]=sh; tmp=out+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W2}x{H2}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    with Pool(3) as pool:
        for b in pool.imap(_f,range(sh.nf),chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait()
    if p.returncode==0: os.rename(tmp,out)
    return sh.dur
def thumb(spec,out):
    img=Image.new('RGB',(LW,LH),C0); d=ImageDraw.Draw(img); bg(d,0.9)
    ptx(d,240,46,'PATH OF EXILE 2',24,GOLD); ptx(d,240,100,'ATTO 3',60,RARE); ptx(d,240,150,'GUIDA COMPLETA',24,MOD)
    chest(d,8,110,5,0.5); chest(d,392,110,5,0.5); ptx(d,240,196,'ZONE · BOSS · BONUS PERMANENTI',14,WH); ptx(d,240,230,'LEVELUP',22,YE)
    big=img.resize((W2,H2),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
