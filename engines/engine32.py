import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
# Stile "NEVE E ROVINE": notte horror rosso/nero con neve che cade
B0=(10,6,14); B1=(46,10,22); BL=(230,226,214); CR=(214,36,48); GL=(120,230,255); DK=(8,4,12); ST=(60,56,70)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(B0[i]+(B1[i]-B0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(7)
    for q in range(46):
        x0=rnd.randint(0,PW); sp=rnd.uniform(14,40); ph=rnd.random()*300; y=26+(ph+t*sp)%236; x=(x0+math.sin(t*1.3+q)*6)%PW
        s=2 if q%4==0 else 1; d.rectangle([x,y,x+s,y+s],fill=BL)
    d.rectangle([0,262,PW,PH],fill=(18,8,14)); d.rectangle([0,262,PW,265],fill=CR)
def soldier(d,x,y,s=1.0,glow=True,lt=0):
    # sagoma originale di soldato con elmo e visore (nessun personaggio reale)
    d.rectangle([x-22*s,y+14*s,x+22*s,y+70*s],fill=(24,26,34),outline=(0,0,0),width=2)
    d.rectangle([x-6*s,y+8*s,x+6*s,y+16*s],fill=(30,32,40))
    d.rectangle([x-16*s,y-24*s,x+16*s,y+12*s],fill=(36,40,52),outline=(0,0,0),width=2)
    d.rectangle([x-16*s,y-24*s,x+16*s,y-16*s],fill=(52,58,74))
    c=GL if (not glow or int(lt*4)%2==0) else (70,170,200)
    d.rectangle([x-12*s,y-8*s,x+12*s,y+2*s],fill=c)
    d.rectangle([x-8*s,y+4*s,x+8*s,y+12*s],fill=(20,22,28))
    d.rectangle([x-24*s,y+16*s,x-18*s,y+40*s],fill=(36,40,52)); d.rectangle([x+18*s,y+16*s,x+24*s,y+40*s],fill=(36,40,52))
def ruins(d,t):
    rnd=random.Random(3); x=0
    while x<PW:
        w=rnd.randint(18,34); h=rnd.randint(40,96); y=262-h
        d.rectangle([x,y,x+w,262],fill=(20,14,24),outline=(0,0,0))
        for j in range(0,w-4,8):
            if rnd.random()<.5:
                yy=y+8+rnd.randint(0,max(1,h-30)); d.rectangle([x+3+j,yy,x+6+j,yy+4],fill=(70,30,34))
        d.polygon([(x,y),(x+w*0.3,y-8),(x+w*0.55,y+2),(x+w*0.8,y-6),(x+w,y)],fill=(20,14,24))
        x+=w+rnd.randint(0,6)
    d.ellipse([200,52,226,78],fill=(235,228,210)); d.ellipse([208,50,232,74],fill=B0)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        soldier(d,135,150,2.0,True,lt); ptx(d,135,104,'RE REQUIEM · NUOVO DLC',11,CR)
        ptx(d,135,262-4,'CHRIS',26,BL); d.line([(84,258),(186,258)],fill=CR,width=5)
    elif k=='cal':
        d.rectangle([62,118,208,232],fill=BL,outline=(0,0,0),width=3); d.rectangle([62,118,208,146],fill=CR,outline=(0,0,0),width=3)
        for x in (84,186): d.rectangle([x-3,108,x+3,126],fill=(30,30,40),outline=(0,0,0))
        ptx(d,135,132,'MARZO 2027',11,WH,sh=None); ptx(d,135,184,'19',44,(20,12,18),sh=None); ptx(d,135,220,'ECHOES OF SPENCER',9,(90,20,28),sh=None)
        ptx(d,135,96,'DATA DI USCITA',11,CR); ptx(d,135,281,'STESSO GIORNO: ANNIVERSARY EDITION',9,BL)
    elif k=='mask':
        soldier(d,135,148,2.4,True,lt); panel(d,86,236,184,258,DK,CR); ptx(d,135,247,'CANINE',13,BL,sh=None)
        ptx(d,135,100,'HOUND WOLF SQUAD',11,CR)
    elif k=='ruins':
        ruins(d,t); soldier(d,135,196,0.8,True,lt); ptx(d,135,100,'RACCOON CITY',13,CR); ptx(d,135,281,'SEPARATO DALLA SQUADRA',9,BL)
    elif k=='mix':
        for i,(nm,col,v) in enumerate((('HORROR',CR,.9),('AZIONE',(255,150,40),.6))):
            y=146+i*54; ptx(d,24,y,nm,12,BL,'lm'); d.rectangle([24,y+12,246,y+30],fill=(0,0,0),outline=BL)
            f=min(1,max(0,(lt-.2-i*.3)/.8))*v; d.rectangle([26,y+14,26+int(218*f),y+28],fill=col)
        ptx(d,135,100,'COME SI GIOCA',12,CR); ptx(d,135,281,'PAROLA DEL PRODUTTORE KUMAZAWA',9,BL)
    elif k=='warn':
        d.rectangle([84,126,186,226],fill=(30,30,42),outline=BL,width=3); d.rectangle([84,126,186,148],fill=CR)
        ptx(d,135,137,'RE REQUIEM',10,WH,sh=None); ptx(d,135,184,'GIOCO BASE',11,BL,sh=None)
        if lt>.5:
            d.line([(150,206),(160,218)],fill=GR,width=6); d.line([(160,218),(180,196)],fill=GR,width=6)
        ptx(d,135,100,'IL CONSIGLIO DI CAPCOM',11,CR); ptx(d,135,281,'POI ARRIVA ECHOES OF SPENCER',9,BL)
def header(d,sc): panel(d,10,32,260,62,DK,CR); ptx(d,18,47,'NEWS GIOCHI',9,WH,'lm')
def scene32(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        soldier(d,135,130,1.5,True,lt); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else:
        header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene32; E7.scene=scene32
class Short32(E22.Short22):
    # aggiunge il banner rosso ISCRIVITI a metà video (come engine7)
    def frame(self,i):
        raw=super().frame(i); t=i/FPS; sp=self.s; ct=t-self.dur*.5
        n=len(self.sc); si=min(int(sum(1 for s in self.starts if s<=t))-1,n-1)
        if 0<=ct<2.6 and self.sc[si]['kind'] not in ('hook','bell'):
            big=Image.frombytes('RGB',(W,H),raw); d2=ImageDraw.Draw(big)
            e=min(1,ct/.3)*min(1,(2.6-ct)/.3); yc=sp.get('cta_y',170)+(1-e)*-90; txt=sp.get('cta','ISCRIVITI A LEVELUP'); fc=pf(40,E7.FB); wd=fc.getlength(txt)+100
            d2.rectangle([540-wd/2,yc-40,540+wd/2,yc+40],fill=(235,30,50),outline=(255,255,255),width=6)
            d2.text((540,yc+2),txt,font=fc,fill=(255,255,255),anchor='mm'); raw=big.tobytes()
        return raw
E7.Short7=Short32
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),B0); d=ImageDraw.Draw(img); bg(d,1.3)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,52,'RE REQUIEM',28,BL); ptx(d,135,92,'NUOVO DLC',24,CR); soldier(d,135,178,2.2,True,0)
    ptx(d,135,306,'CHRIS',34,BL); d.line([(62,306),(208,306)],fill=CR,width=7)
    ptx(d,135,350,'NON SI GIOCA',24,YE); ptx(d,135,388,'SOLO CANINE',22,GL); ptx(d,135,426,'19 MARZO 2027',16,BL); ptx(d,135,458,'LEVELUP',22,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
