import math, random
import numpy as np
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
NB=(10,12,40); NB2=(28,22,70); GRN=(18,48,40); BRK=(150,70,60); GY=(150,160,190); VI=(160,110,255); LM=(120,255,150)
def night(d,t,dark=0):
    for k in range(9):
        c=tuple(int(NB[i]+(NB2[i]-NB[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(7)
    for i in range(46):
        x=rnd.randint(0,PW); y=rnd.randint(30,240)
        if (i+int(t*3))%5: d.rectangle([x,y,x+1,y+1],fill=WH if i%3 else YE)
    d.rectangle([0,262,PW,299],fill=GRN); d.rectangle([0,262,PW,265],fill=(40,110,80))
def house(d,t,x=135,light=True):
    d.rectangle([x-62,200,x+62,262],fill=BRK,outline=(0,0,0),width=2)
    for i in range(3): d.rectangle([x-50+i*38,214,x-34+i*38,232],fill=YE if light and (i+int(t*2))%3 else (60,40,40),outline=(0,0,0))
    d.rectangle([x-68,192,x+68,200],fill=(70,50,60),outline=(0,0,0),width=2)
def lander(d,x,y,t):
    d.polygon([(x-22,y),(x+22,y),(x+16,y-24),(x-16,y-24)],fill=GY,outline=(0,0,0)); d.rectangle([x-8,y-18,x+8,y-8],fill=(60,80,140),outline=(0,0,0))
    d.line([(x-22,y),(x-30,y+8)],fill=GY,width=3); d.line([(x+22,y),(x+30,y+8)],fill=GY,width=3)
    d.line([(x,y-24),(x,y-34)],fill=GY,width=2); d.ellipse([x-8,y-40,x+8,y-32],outline=GY,width=2)
def chair(d,x,y):
    d.rectangle([x-8,y-14,x-5,y],fill=RE); d.rectangle([x-8,y-14,x+8,y-11],fill=RE); d.rectangle([x-8,y-4,x+8,y-1],fill=RE); d.rectangle([x+5,y-4,x+8,y+8],fill=RE)
def ufo(d,x,y,t):
    d.ellipse([x-22,y-6,x+22,y+8],fill=GY,outline=(0,0,0),width=2); d.ellipse([x-10,y-16,x+10,y-2],fill=(120,230,255),outline=(0,0,0),width=2)
    for i in range(5): d.rectangle([x-16+i*8,y+1,x-14+i*8,y+3],fill=YE if (i+int(t*8))%2 else RE)
    d.polygon([(x-8,y+8),(x+8,y+8),(x+20,y+50),(x-20,y+50)],fill=(60,70,120))
def header(d,sc):
    panel(d,10,32,260,62,(8,10,40),VI); ptx(d,18,47,'GTA 6 CONSIGLI',9,WH,'lm'); ptx(d,252,47,sc.get('badge','#24'),9,YE,'rm')
def art(d,sc,lt,t):
    k=sc['art']
    if k=='ufo_hook':
        house(d,t); lander(d,135,192,t); chair(d,168,184)
        ux=250-(lt/2.6)*280; ufo(d,ux,110+math.sin(t*6)*3,t)
    elif k=='where':
        d.rectangle([14,100,256,250],fill=(30,40,60),outline=WH,width=2)
        d.rectangle([14,168,256,184],fill=(80,80,90)); d.rectangle([128,100,142,250],fill=(80,80,90))
        for i in range(0,240,16): d.rectangle([20+i,175,28+i,177],fill=YE)
        ptx(d,70,134,'AMBROSIA',11,WH); ptx(d,70,148,'OVEST',8,CY)
        pulse=3+int(math.sin(t*8)*2); d.ellipse([135-8-pulse,176-8-pulse,135+8+pulse,176+8+pulse],outline=RE,width=2); d.ellipse([131,172,139,180],fill=RE)
        ptx(d,66,210,'MAPLE LANE',9,WH); ptx(d,200,120,'CEDAR ST.',9,WH)
        ptx(d,135,281,'KELLY COUNTY',8,WH)
    elif k=='lander':
        house(d,t); lander(d,135,192,t); d.rectangle([108,160,162,168],fill=(0,0,0),outline=None)
        d.polygon([(135-24,148),(135+24,148),(135,138)],fill=(0,0,0)) if False else None
        a=int(math.sin(t*10)*2); ptx(d,135,106,'LANDER SUL TETTO',11,YE); d.polygon([(135,118+a),(129,110+a),(141,110+a)],fill=RE)
        ptx(d,135,281,'NON PUOI SBAGLIARE',8,WH)
    elif k=='chair':
        house(d,t); lander(d,100,192,t); chair(d,168,184)
        a=int(math.sin(t*8)*2); d.polygon([(168,150+a),(162,142+a),(174,142+a)],fill=YE); ptx(d,168,128,'SEDIA',10,YE)
        pr=min(1,lt/3.0); d.rectangle([60,268,210,272],fill=(40,40,70)); d.rectangle([60,268,60+int(150*pr),272],fill=LM)
        ptx(d,135,288,'ASPETTA QUALCHE SECONDO',8,WH)
    elif k=='ufo':
        house(d,t,light=lt<1.0); lander(d,100,192,t); chair(d,168,184)
        ux=-20+(lt/3.0)*320; ufo(d,ux,100+math.sin(t*5)*4,t)
        if 0.6<lt<2.4: ptx(d,135,150,'ECCOLO!',16,RE if int(lt*6)%2 else YE)
        ptx(d,135,281,'GUARDA IL CIELO',8,WH)
    elif k=='scan':
        house(d,t); lander(d,135,192,t)
        x0,y0,x1,y1=70,128,200,222; c=LM if int(lt*4)%2 else WH
        for (a,b,dx,dy) in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
            d.line([(a,b),(a+10*dx,b)],fill=c,width=3); d.line([(a,b),(a,b+10*dy)],fill=c,width=3)
        sy=y0+int((lt*1.3%1)*(y1-y0)); d.rectangle([x0,sy,x1,sy+1],fill=LM)
        ptx(d,135,106,'WAiNK',12,LM); ptx(d,135,281,'DALLA STRADA',8,WH)
def scene22(d,sc,lt,kick,t,sp):
    k=sc['kind']; night(d,t)
    if k=='bell':
        house(d,t); lander(d,135,192,t); chair(d,168,184)
        a=math.sin(t*9)*3; bmp(d,135-54+a,52,E7.BELL,9,YE); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else:
        if k=='hudart' or k=='hook': header(d,sc)
        art(d,sc,lt,t)
    if sc.get('lines'): dialog2(d,sc['lines'],lt)
def dialog2(d,lines,lt):
    sizes={'w':14,'y':18,'c':13}; cols={'w':WH,'y':YE,'c':CY}; items=[]
    for st,txt in lines:
        for ln in wrap(txt,sizes[st],212): items.append((st,ln))
    hh=sum(sizes[s]+5 for s,_ in items)+16; y0=312+(140-hh)//2; panel(d,14,y0,PW-14,y0+hh)
    n=int(lt*110)+60; y=y0+8
    for st,ln in items:
        ptx(d,24,y+sizes[st]/2,ln[:max(0,n)],sizes[st],cols[st],'lm'); n-=len(ln); y+=sizes[st]+5
E7.scene=scene22
class Short22(E7.Short7):
    def frame(self,i):
        sp=self.s; t=i/FPS; n=len(self.sc)
        si=min(int(np.searchsorted(self.starts,t,side='right')-1),n-1); sc=self.sc[si]; lt=t-self.starts[si]
        kick=math.exp(-((t/self.beat)%1)*5)
        img=Image.new('RGB',(PW,PH),(12,8,28)); d=ImageDraw.Draw(img)
        scene22(d,sc,lt,kick,t,sp)
        d.rectangle([0,0,PW,25],fill=(8,10,40)); ptx(d,8,13,'LEVELUP',15,YE,'lm'); bd=sc.get('badge',sp['badge'])
        panel(d,PW-8-tw(bd,11)-12,4,PW-8,22,RE,(0,0,0)); ptx(d,PW-14-tw(bd,11)/2,13,bd,11,WH)
        d.rectangle([0,25,PW,28],fill=(30,30,60)); d.rectangle([0,25,int(PW*t/self.dur),28],fill=YE)
        if lt<.08 and si>0: img=Image.blend(img,Image.new('RGB',(PW,PH),(255,255,255)),.5*(1-lt/.08))
        big=img.resize((W,H),Image.NEAREST); arr=np.asarray(big).astype(np.float32); arr[3::4]*=.85
        big=Image.fromarray(arr.astype(np.uint8)); d2=ImageDraw.Draw(big)
        for yy,txt,sz,col in ((1836,sp['source'],27,(210,220,250)),(1874,sp['disclaimer'],23,(150,160,200))):
            d2.text((540,yy),txt,font=pf(sz,E7.FB),fill=col,anchor='mm',stroke_width=2,stroke_fill=(8,10,40))
        return big.tobytes()
E7.Short7=Short22
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),(12,8,28)); d=ImageDraw.Draw(img); night(d,1.0)
    d.rectangle([0,262,PW,PH],fill=GRN); d.rectangle([0,262,PW,266],fill=(40,110,80))
    d.rectangle([0,0,PW,25],fill=(8,10,40)); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,54,'GTA 6',30,WH); ptx(d,135,98,'UFO SUL',34,YE); ptx(d,135,134,'TETTO',34,RE)
    house(d,1.0,135); lander(d,135,192,1.0); chair(d,168,184); ufo(d,205,168,1.0)
    ptx(d,135,330,'SEDIA + NOTTE',20,LM); ptx(d,135,366,'= ASTRONAVE',22,WH); ptx(d,135,404,'AMBROSIA',18,CY); ptx(d,135,448,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
