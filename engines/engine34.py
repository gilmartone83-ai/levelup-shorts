import math
import numpy as np
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22, engine23 as E23, engine33 as E33
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, wrap
from engine33 import PA, LN, INK, BL, RD, GN, DK, paper, check, car, watch, pistol, safe
LW,LH=480,270
SEC={1:'1 · GROWLER E GARAGE',2:'2 · OROLOGIO CROWEX',3:'3 · PISTOLA DI MONTY',4:'4 · KALINGA .50 + $'}
ACC={1:(40,150,80),2:(230,170,30),3:(200,90,40),4:(60,110,220)}
def laptop(d,lt):
    d.rectangle([60,110,210,200],fill=(50,50,70),outline=(0,0,0),width=3); d.rectangle([68,118,202,192],fill=(20,30,50))
    ptx(d,135,134,'PASSWORD',10,CY,sh=None)
    for i,w in enumerate(('MUFFINS','QUEEN','15')):
        if lt>i*1.2: ptx(d,135,152+i*14,w,11,GR,sh=None)
    d.polygon([(40,200),(230,200),(250,218),(20,218)],fill=(90,90,110),outline=(0,0,0))
def garage(d,lt):
    d.rectangle([40,100,230,220],fill=(120,125,140),outline=(0,0,0),width=3)
    for y in range(110,220,14): d.line([(40,y),(230,y)],fill=(95,100,115),width=2)
    d.rectangle([236,150,258,190],fill=(30,30,50),outline=WH); ptx(d,247,170,'?',12,YE,sh=None)
    ptx(d,135,236,'DEL RIO BOULEVARD GARAGE',10,INK,sh=None); ptx(d,135,252,'CODICE 92665',12,RD,sh=None)
def stamp(d,txt,y=262):
    d.rectangle([40,y-18,230,y+16],outline=RD,width=4); ptx(d,135,y,txt,12,RD,sh=None)
def art(d,sc,lt,t):
    k=sc['art']
    if k in ('hook','growler','watch','pistol','safe'): E33.art(d,sc,lt,t)
    elif k=='laptop': laptop(d,lt)
    elif k=='garage': garage(d,lt)
    elif k=='warn': stamp(d,sc.get('stamp','ULTIMA OCCASIONE'),170); ptx(d,135,120,'ATTENZIONE',16,INK,sh=None)
    elif k=='list':
        d.rectangle([40,90,230,250],fill=WH,outline=INK,width=3)
        for i,tt in enumerate(('GROWLER + GARAGE','OROLOGIO CROWEX','PISTOLA DI MONTY','KALINGA .50 + $')):
            y=104+i*36; check(d,52,y,True,0); ptx(d,78,y+8,tt,11,INK,'lm',sh=None)
def scene(d_,sc,lt,t,dur,si,n):
    img=Image.new('RGB',(LW,LH),DK); k=sc['kind']
    v=Image.new('RGB',(270,480),DK); dv=ImageDraw.Draw(v); paper(dv,t)
    if k=='art' or k=='hook': art(dv,sc,lt,t)
    img.paste(v.crop((0,28,270,298)),(0,0)); d=ImageDraw.Draw(img)
    d.rectangle([270,0,LW,LH],fill=DK); acc=ACC.get(sc.get('sec'),YE); d.rectangle([270,0,273,LH],fill=acc)
    ptx(d,284,13,'LEVELUP',15,YE,'lm')
    if sc.get('sec'): panel(d,280,28,LW-8,46,acc,(0,0,0)); ptx(d,(280+LW)//2-4,37,SEC[sc['sec']],8,WH,sh=None)
    if k=='card':
        d.rectangle([0,0,270,LH],fill=PA); ptx(d,135,100,SEC[sc['sec']].split(' · ')[0],80,ACC[sc['sec']],sh=None); ptx(d,135,170,SEC[sc['sec']].split(' · ')[1],14,INK,sh=None)
    if k=='bell':
        a=math.sin(t*9)*3; d.rectangle([0,0,270,LH],fill=PA); bmp(d,105+a,50,E7.BELL,5,(240,190,40)); ptx(d,135,150,'LEVELUP',22,BL,sh=None)
        ptx(d,135,176,'NEWS, CURIOSITÀ E GUIDE',9,INK,sh=None); ptx(d,135,190,'SU GIOCHI E CONSOLE',9,INK,sh=None); button(d,60,208,210,246,RE,'ISCRIVITI',16,True,lt)
    sizes={'w':12,'y':15,'c':11}; cols={'w':WH,'y':YE,'c':CY}; items=[]
    for st,txt in sc.get('lines',[]):
        for ln in wrap(txt,sizes[st],186): items.append((st,ln))
    y=60 if sc.get('sec') else 40
    for st,ln in items:
        nn=int(max(0,lt-.1)*60); ptx(d,284,y+sizes[st]/2,ln[:nn],sizes[st],cols[st],'lm'); y+=sizes[st]+6
    d.rectangle([0,LH-4,LW,LH],fill=(30,30,60)); d.rectangle([0,LH-4,int(LW*t/dur),LH],fill=YE)
    return img
E23.scene23=scene
def render(spec,out): return E23.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(LW,LH),PA); d=ImageDraw.Draw(img)
    for y in range(14,LH,14): d.line([(0,y),(LW,y)],fill=LN)
    d.rectangle([0,0,LW,22],fill=DK); ptx(d,10,11,'LEVELUP',14,YE,'lm')
    ptx(d,150,58,'GTA 6',38,INK,sh=None); ptx(d,150,100,'CAPITOLO 3',30,BL,sh=None); ptx(d,150,146,'4 COSE CHE',24,RD,sh=None); ptx(d,150,180,'PERDI PER SEMPRE',22,RD,sh=None)
    d.rectangle([310,50,460,230],fill=WH,outline=INK,width=3)
    for i,tt in enumerate(('GROWLER','OROLOGIO','PISTOLA','KALINGA')): y=62+i*40; check(d,322,y,False,0); ptx(d,348,y+8,tt,12,INK,'lm',sh=None)
    ptx(d,150,226,'GUIDA COMPLETA',16,GN,sh=None)
    big=img.resize((1920,1080),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
