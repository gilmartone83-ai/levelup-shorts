import math, random
import numpy as np
from PIL import Image, ImageDraw
import engine7 as E7
import engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, tw, pf, wrap, FPS
from engine22 import night, house, lander, chair, ufo, VI, LM, GY, BRK, NB
W2,H2=1920,1080; LW,LH=480,270
ACC={1:VI,2:(255,90,100),3:(255,170,40),4:LM}
SEC={1:'1 · CASA UFO',2:'2 · CASA DI NATALE',3:'3 · RING SEGRETO',4:'4 · MISSIONE ALIENA'}
def mapart(d,t,a,b,r1,r2,pin=(135,176)):
    d.rectangle([14,100,256,250],fill=(30,40,60),outline=WH,width=2); d.rectangle([14,168,256,184],fill=(80,80,90)); d.rectangle([128,100,142,250],fill=(80,80,90))
    for i in range(0,240,16): d.rectangle([20+i,175,28+i,177],fill=YE)
    ptx(d,70,134,a,11,WH); ptx(d,70,148,b,8,CY); p=3+int(math.sin(t*8)*2); x,y=pin
    d.ellipse([x-8-p,y-8-p,x+8+p,y+8+p],outline=RE,width=2); d.ellipse([x-4,y-4,x+4,y+4],fill=RE); ptx(d,66,210,r1,9,WH); ptx(d,200,120,r2,9,WH)
def lights(d,t,y,x0,x1):
    for i,x in enumerate(range(x0,x1,8)): d.rectangle([x,y+(i%2)*2,x+3,y+3+(i%2)*2],fill=[RE,YE,GR,CY][(i+int(t*4))%4])
def xhouse(d,t):
    d.rectangle([70,200,200,262],fill=(60,120,90),outline=(0,0,0),width=2); d.polygon([(62,200),(208,200),(190,176),(80,176)],fill=WH,outline=(0,0,0))
    for i in range(3): d.rectangle([84+i*38,214,100+i*38,232],fill=YE,outline=(0,0,0))
    lights(d,t,203,72,198)
def sleigh(d,x,y):
    d.rectangle([x,y,x+24,y+8],fill=RE,outline=(0,0,0)); d.line([(x-2,y+10),(x+26,y+10)],fill=YE,width=2)
    for k in range(2):
        rx=x+30+k*14; d.rectangle([rx,y-2,rx+8,y+6],fill=(150,90,40)); d.rectangle([rx+6,y-6,rx+9,y-2],fill=(150,90,40)); d.rectangle([rx+9,y-8,rx+10,y-5],fill=RE if k==0 else YE)
def boat(d,x,y):
    d.polygon([(x-30,y),(x+30,y),(x+22,y+12),(x-22,y+12)],fill=(220,230,240),outline=(0,0,0)); d.rectangle([x-10,y-14,x+10,y],fill=RE,outline=(0,0,0)); d.line([(x,y-14),(x,y-26)],fill=WH,width=2)
def ring(d,t):
    d.rectangle([40,196,230,250],fill=(160,40,50),outline=WH,width=2)
    for x in (40,230): d.rectangle([x-3,150,x+3,250],fill=YE)
    for y in (160,176,192): d.line([(40,y),(230,y)],fill=WH,width=2)
def wrestler(d,x,y,col,t,ph):
    j=int(math.sin(t*8+ph)*2); d.rectangle([x-7,y-30+j,x+7,y-14+j],fill=col,outline=(0,0,0)); d.rectangle([x-5,y-14+j,x+5,y+8],fill=col,outline=(0,0,0)); d.rectangle([x-4,y+8,x-1,y+20],fill=(30,30,50)); d.rectangle([x+1,y+8,x+4,y+20],fill=(30,30,50))
def mask(d,x,y,s=1.0):
    w=int(30*s); d.ellipse([x-w,y-int(w*1.2),x+w,y+int(w*1.2)],fill=(214,40,57),outline=(0,0,0),width=2)
    for sx in (-1,1): d.ellipse([x+sx*int(w*.45)-int(w*.25),y-int(w*.4)-int(w*.18),x+sx*int(w*.45)+int(w*.25),y-int(w*.4)+int(w*.18)],fill=WH,outline=(0,0,0))
    d.rectangle([x-int(w*.4),y+int(w*.4),x+int(w*.4),y+int(w*.6)],fill=YE,outline=(0,0,0)); d.polygon([(x,y-int(w*1.1)),(x-int(w*.15),y-int(w*.7)),(x+int(w*.15),y-int(w*.7))],fill=YE); d.line([(x,y-int(w*.7)),(x,y+int(w*.35))],fill=YE,width=2)
    for sx in (-1,1): d.rectangle([x+sx*int(w*.45)-2,y-int(w*.4)-2,x+sx*int(w*.45)+2,y-int(w*.4)+2],fill=(0,0,0))
def car(d,x,y,t):
    d.rectangle([x-26,y-10,x+26,y+6],fill=(70,80,120),outline=(0,0,0)); d.rectangle([x-14,y-20,x+14,y-10],fill=(90,100,150),outline=(0,0,0))
    d.rectangle([x-24,y+6,x-14,y+12],fill=(20,20,20)); d.rectangle([x+14,y+6,x+24,y+12],fill=(20,20,20))
    c=RE if int(t*6)%2 else (70,120,255); d.rectangle([x-8,y-24,x+8,y-21],fill=c)
    if int(t*6)%2: d.polygon([(x-8,y-24),(x-40,y-50),(x+40,y-50),(x+8,y-24)],fill=(120,40,50))
def art23(d,sc,lt,t):
    k=sc['art']
    if k in ('where','lander','chair','ufo','scan'): E22.art(d,sc,lt,t)
    elif k=='xwhere': mapart(d,t,'COSTA OVEST','SUNSET DRIVE','FLEECA BANK','BADGER R&D',(90,176)); ptx(d,135,281,'KEY LENTO',8,WH)
    elif k=='xhouse': xhouse(d,t); sleigh(d,92,160); ptx(d,135,120,'SLITTA E RENNE',11,YE); ptx(d,135,281,'SUL TETTO',8,WH)
    elif k=='xitems':
        xhouse(d,t)
        for i,(n,x) in enumerate((('FACCIATA',60),('CANE',135),('BARCA',210))):
            d.rectangle([x-28,106,x+28,136],fill=(10,30,40),outline=WH,width=2); ptx(d,x,121,n,9,(YE,GR,CY)[i],sh=None); ptx(d,x,100,str(i+1),9,WH)
        ptx(d,135,281,'3 VOCI DA COLLEZIONARE',8,WH)
    elif k=='xboat':
        d.rectangle([0,214,270,262],fill=(30,70,120)); boat(d,160,226); d.rectangle([20,236,70,248],fill=(90,90,100),outline=(0,0,0)); d.line([(70,242),(130,230)],fill=YE,width=2)
        ptx(d,135,120,'BARCA RUDOLPH',12,YE); ptx(d,135,281,'CHIUSA, CON ALLARME',8,WH)
    elif k=='rwhere': mapart(d,t,'HAMLET','KELLY COUNTY','RING SEGRETO','ROULOTTE',(200,176)); ptx(d,135,281,'CERCA LA ROULOTTE',8,WH)
    elif k=='rknock':
        ring(d,t); d.rectangle([80,205,150,245],fill=(230,230,220),outline=(0,0,0),width=2); d.rectangle([108,222,124,245],fill=(120,80,50),outline=(0,0,0))
        ptx(d,135,110,'TOC TOC' if int(lt*3)%2 else 'TOC!',16,YE); 
        if lt>2.5:
            for i in range(3): d.rectangle([160+i*14+int(lt*10)%6,170+i*10,164+i*14+int(lt*10)%6,178+i*10],fill=GR)
        ptx(d,135,281,'BUSSA, POI BUSSA ANCORA',8,WH)
    elif k=='rfight':
        ring(d,t); wrestler(d,100,226,(60,160,255),t,0); wrestler(d,170,226,(214,40,57),t,2); ptx(d,135,112,'THE GENTRIFIER',13,RE)
        button(d,100,126,170,150,(60,60,160),'X' if int(lt*3)%2 else 'O',14,True,lt); ptx(d,135,281,'QUICK TIME EVENT',8,WH)
    elif k=='rmask': mask(d,135,180,2.0); ptx(d,135,112,'MASCHERA LUCHADOR',12,YE); ptx(d,135,281,'NELLA ROULOTTE',8,WH)
    elif k=='acar': car(d,135,230,t); ptx(d,135,112,'DOPO LE 2 DI NOTTE',12,YE); ptx(d,135,281,'PORT GELLHORN',8,WH)
    elif k=='adream':
        d.rectangle([40,110,230,250],fill=(10,10,30),outline=WH,width=2); n=int(lt*4)
        for i in range(12): d.line([(54+i*14,124),(54+i*14,240)],fill=LM if i<n%13 else (40,60,80),width=3)
        ptx(d,135,100,'IL SOGNO: CONTA LE LINEE',10,LM); ptx(d,135,281,'RESTA CONCENTRATO',8,WH)
    elif k=='abase': mapart(d,t,'HAMLET','A SUD','SOUTH POINT','BASE ALIENA',(80,230)); ptx(d,135,281,'A SUD DI HAMLET',8,WH)
    elif k=='abonus':
        for i,(n,v) in enumerate((('FORZA',.8),('STAMINA',.6),('MIRA',.9))):
            y=130+i*34; ptx(d,40,y,n,9,WH,'lm'); d.rectangle([100,y-8,230,y+8],fill=(40,40,70),outline=WH); d.rectangle([102,y-6,102+int(126*min(1,v*min(1,lt/2.5))),y+6],fill=LM)
        ptx(d,135,104,'BONUS PERMANENTI',12,YE); ptx(d,135,281,'RESTANO PER SEMPRE',8,WH)
def panel_text(d,sc,lt,acc):
    x0=276; 
    d.rectangle([x0,0,LW,LH],fill=(8,10,40)); d.rectangle([x0,0,x0+2,LH],fill=acc)
    ptx(d,x0+10,13,'LEVELUP',15,YE,'lm')
    if sc.get('sec'):
        panel(d,x0+8,28,LW-8,46,acc,(0,0,0)); ptx(d,(x0+LW)//2,37,SEC[sc['sec']],9,WH,sh=None)
    sizes={'w':12,'y':15,'c':11}; cols={'w':WH,'y':YE,'c':CY}; items=[]
    for st,txt in sc.get('lines',[]):
        for ln in wrap(txt,sizes[st],186): items.append((st,ln))
    y=62
    for st,ln in items:
        n=int(max(0,lt-.1)*70); ptx(d,x0+10,y+sizes[st]/2,ln[:n] if True else ln,sizes[st],cols[st],'lm'); y+=sizes[st]+6
def scene23(d,sc,lt,t,dur,si,n):
    kind=sc['kind']; img=Image.new('RGB',(LW,LH),(12,8,28))
    if kind=='art':
        v=Image.new('RGB',(270,480),(12,8,28)); dv=ImageDraw.Draw(v); night(dv,t); art23(dv,sc,lt,t); img.paste(v.crop((0,28,270,298)),(0,0))
        panel_text(ImageDraw.Draw(img),sc,lt,ACC[sc['sec']])
    else:
        d=ImageDraw.Draw(img); v=Image.new('RGB',(270,480),(12,8,28)); dv=ImageDraw.Draw(v); night(dv,t)
        big=v.crop((0,28,270,298)).resize((480,480),Image.NEAREST).crop((0,105,480,375)); img.paste(big,(0,0)); d.rectangle([0,0,LW,LH],fill=None)
        ov=Image.new('RGB',(LW,LH),(8,10,40)); img=Image.blend(img,ov,.62); d=ImageDraw.Draw(img)
        if kind=='title':
            ptx(d,240,70,'GTA 6',46,WH); ptx(d,240,118,'4 EASTER EGG',28,YE); ptx(d,240,150,'SEGRETI',28,RE); ptx(d,240,196,'DOVE SI TROVANO E COSA FARE',12,CY)
            ufo(d,int(60+((t*40)%360)),24,t)
        elif kind=='card':
            a=ACC[sc['sec']]; ptx(d,240,80,SEC[sc['sec']].split(' · ')[0],70,a); ptx(d,240,160,SEC[sc['sec']].split(' · ')[1],26,WH); ptx(d,240,200,sc.get('sub',''),12,CY)
        elif kind=='bell':
            a=math.sin(t*9)*3; bmp(d,60+a,60,E7.BELL,7,YE); 
            for i,(st,ln) in enumerate(sc['lines']): ptx(d,300,60+i*40,ln,{'w':14,'y':18,'c':13}[st],{'w':WH,'y':YE,'c':CY}[st],'mm')
            button(d,230,196,390,232,RE,'ISCRIVITI',18,True,lt)
        ptx(d,12,13,'LEVELUP',15,YE,'lm')
    d=ImageDraw.Draw(img); d.rectangle([0,LH-4,LW,LH],fill=(30,30,60)); d.rectangle([0,LH-4,int(LW*t/dur),LH],fill=YE)
    return img
class Long(E7.Short7):
    def frame(self,i):
        sp=self.s; t=i/FPS; n=len(self.sc)
        si=min(int(np.searchsorted(self.starts,t,side='right')-1),n-1); sc=self.sc[si]; lt=t-self.starts[si]
        img=scene23(None,sc,lt,t,self.dur,si,n)
        if lt<.08 and si>0: img=Image.blend(img,Image.new('RGB',(LW,LH),(255,255,255)),.5*(1-lt/.08))
        big=img.resize((W2,H2),Image.NEAREST); arr=np.asarray(big).astype(np.float32); arr[3::4]*=.87; big=Image.fromarray(arr.astype(np.uint8)); d2=ImageDraw.Draw(big)
        d2.text((960,1048),sp['source'],font=pf(22,E7.FB),fill=(210,220,250),anchor='mm',stroke_width=2,stroke_fill=(8,10,40))
        return big.tobytes()
import subprocess, os
from multiprocessing import Pool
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
    img=Image.new('RGB',(LW,LH),(12,8,28)); d=ImageDraw.Draw(img); v=Image.new('RGB',(270,480),(12,8,28)); dv=ImageDraw.Draw(v); night(dv,1.0)
    img.paste(v.crop((0,28,270,298)).resize((480,480),Image.NEAREST).crop((0,105,480,375)),(0,0))
    ov=Image.new('RGB',(LW,LH),(8,10,40)); img=Image.blend(img,ov,.35); d=ImageDraw.Draw(img)
    ptx(d,12,12,'LEVELUP',15,YE,'lm'); ptx(d,150,62,'GTA 6',40,WH); ptx(d,150,112,'4 SEGRETI',32,YE); ptx(d,150,152,'NASCOSTI',32,RE)
    ufo(d,390,70,1.0); house(dv:=d,1.0,380) if False else None
    mask(d,400,190,1.6); ptx(d,150,214,'DOVE TROVARLI',16,CY)
    big=img.resize((W2,H2),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
