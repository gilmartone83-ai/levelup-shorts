import os, math, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import engine37 as E
from engine7 import ptx, panel, button, WH, YE, CY, RE, GR, wrap
LW,LH,W2,H2,FPS=480,270,1920,1080,30
PK=(255,80,170); TE=(60,230,220); DKP=(16,6,34); PUR=(90,24,90); GRID=(200,60,160)
rnd=random.Random(5); STARS=[(rnd.randint(0,479),rnd.randint(24,120),rnd.random()*6) for _ in range(50)]
BARS=(('HP','SALUTE',(235,70,80)),('ST','RESISTENZA',(250,200,60)),('FC','CONCENTRAZIONE',(80,170,255)))
def bg(d,t):
    for k in range(16):
        f=k/15; c=tuple(int(DKP[i]+(PUR[i]-DKP[i])*f) for i in range(3)); d.rectangle([0,23+k*8,LW,23+k*8+8],fill=c)
    for x,y,ph in STARS:
        if int(t*2+ph)%3: d.rectangle([x,y,x+1,y+1],fill=(255,255,255))
    d.ellipse([190,70,290,170],fill=(255,130,80)); d.rectangle([0,152,LW,252],fill=(20,6,34))
    for i in range(0,13):
        y=152+int((i**2)*0.62+((t*14)%12)*(i/12)*0.5)
        if y<252: d.line([(0,y),(LW,y)],fill=GRID,width=1)
    for i in range(-10,11): d.line([(240+i*6,152),(240+i*60,252)],fill=GRID,width=1)
def bars(d,x0,y0,w,boost,lt):
    for i,(k,n,col) in enumerate(BARS):
        y=y0+i*16; ptx(d,x0,y+4,n,9,WH,'lm',sh=None)
        d.rectangle([x0+98,y,x0+w,y+9],fill=(0,0,0),outline=(120,110,140)); base=0.45
        v=base+(0.5*E.ease(lt/1.2) if k in boost else 0)
        d.rectangle([x0+100,y+2,x0+100+int((w-102)*v),y+7],fill=col)
def card(d,sc,lt,t):
    e=E.ease(lt/.3); dy=int((1-e)*-40); x0,x1,y0,y1=14,226,28+dy,214+dy
    E.frame(d,x0,y0,x1,y1,PK); ptx(d,120,y0+10,sc['tag'],11,PK); ptx(d,120,y0+23,sc['nome'],9,(200,195,220),sh=None)
    y=y0+44
    for i,r in enumerate(sc['righe']):
        if lt>.4+i*.6:
            ls=wrap(r,9,180); ptx(d,x0+10,y+5,str(i+1),9,TE,'lm',sh=None)
            for j,s in enumerate(ls): ptx(d,x0+24,y+5+j*10,s,9,WH,'lm',sh=None)
            y+=len(ls)*10+8
        else: y+=18
    if sc.get('note'): ptx(d,120,y1-54,sc['note'],9,TE,sh=None)
    bars(d,x0+8,y1-46,x1-x0-16,sc['boost'],max(0,lt-1.8))
def title(d,sc,lt,t):
    ptx(d,240,50,'GTA 6',30,PK); ptx(d,240,92,'STATISTICHE',34,YE); ptx(d,240,126,'AL MASSIMO PER SEMPRE',16,TE)
def textsc(d,sc,lt,t): bars(d,24,60,190,sc.get('boost',[]),lt)
def summary(d,sc,lt,t):
    ptx(d,240,34,'COME ALZARE LE BARRE',13,PK)
    rows=(('SALUTE','CIRCLES OF HELL'),('RESISTENZA','KYLE E LA FRAGOLA / FINAL FLUSH'),('CONCENTRAZIONE','BRAINWASHED / RUM DI SHIRLEY'),('TUTTE E TRE','RAPIMENTO ALIENO'))
    for i,(a,b) in enumerate(rows):
        y=64+i*34
        if lt>i*.6:
            d.rectangle([30,y-13,450,y+13],fill=(22,8,40),outline=PK if i%2 else TE,width=1); ptx(d,42,y,a,11,YE,'lm',sh=None); ptx(d,438,y,b,9,WH,'rm',sh=None)
def bell(d,sc,lt,t):
    ptx(d,240,70,'TI È PIACIUTA?',22,YE); ptx(d,240,100,'ISCRIVITI A LEVELUP',14,WH); button(d,170,122,310,154,RE,'ISCRIVITI',16,True,lt)
class Long(E.Long):
    def frame(self,i):
        sp=self.s; t=i/FPS; n=len(self.sc); si=min(int(np.searchsorted(self.starts,t,side='right')-1),n-1); sc=self.sc[si]; lt=t-self.starts[si]
        img=Image.new('RGB',(LW,LH),DKP); d=ImageDraw.Draw(img); bg(d,t); k=sc['kind']
        d.rectangle([0,0,LW,21],fill=(10,3,20)); ptx(d,8,11,'LEVELUP',14,YE,'lm'); ptx(d,240,11,sp['head'],11,PK)
        d.rectangle([0,21,LW,23],fill=(50,20,60)); d.rectangle([0,21,int(LW*t/self.dur),23],fill=TE)
        {'title':title,'card':card,'text':textsc,'sum':summary,'bell':bell}[k](d,sc,lt,t)
        if k in ('card','text') and sc.get('lines'): E.side(d,sc['lines'],lt)
        elif sc.get('lines'): E.caption(d,sc['lines'],lt)
        d.rectangle([0,252,LW,LH],fill=(10,3,20)); d.rectangle([0,252,LW,253],fill=PK)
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
    img=Image.new('RGB',(LW,LH),DKP); d=ImageDraw.Draw(img); bg(d,0.5)
    ptx(d,240,48,'GTA 6',36,PK); ptx(d,240,100,'STATISTICHE',36,YE); ptx(d,240,140,'AL MASSIMO',24,TE); ptx(d,240,168,'GUIDA COMPLETA',14,WH)
    bars(d,110,184,270,['HP','ST','FC'],9); ptx(d,240,245,'LEVELUP',14,YE)
    big=img.resize((W2,H2),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
