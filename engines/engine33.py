import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
G0=(5,14,12); G1=(10,40,30); EM=(40,220,120); GD=(255,200,50); PUR=(170,90,255); DK=(4,12,10); SL=(120,135,130)
def bg(d,t,dark=0):
    for k in range(9):
        c=tuple(int(G0[i]+(G1[i]-G0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*26,PW,26+k*26+26],fill=c)
    rnd=random.Random(3)
    for i in range(30):
        x=rnd.randint(0,PW); y=rnd.randint(30,250)
        if (i+int(t*2))%4: d.rectangle([x,y,x+1,y+1],fill=(60,140,100))
    d.rectangle([0,262,PW,PH],fill=(3,8,7)); d.rectangle([0,262,PW,265],fill=EM)
def bank(d,x,y,s=1.0,col=(150,160,150)):
    d.rectangle([x-50*s,y-40*s,x+50*s,y],fill=col,outline=(0,0,0),width=2)
    d.polygon([(x-56*s,y-40*s),(x+56*s,y-40*s),(x,y-64*s)],fill=(110,120,112),outline=(0,0,0))
    for i in range(4): d.rectangle([x-38*s+i*24*s,y-34*s,x-30*s+i*24*s,y-4*s],fill=(210,215,205),outline=(0,0,0))
    ptx(d,x,y-47*s,'$',int(14*s),GD)
def van(d,x,y,s=1.0,col=(230,230,235)):
    d.rectangle([x-30*s,y-22*s,x+18*s,y+8*s],fill=col,outline=(0,0,0),width=2); d.rectangle([x+18*s,y-12*s,x+32*s,y+8*s],fill=(200,205,215),outline=(0,0,0),width=2)
    d.rectangle([x+22*s,y-9*s,x+30*s,y-2*s],fill=(60,90,140)); d.rectangle([x-24*s,y-16*s,x+10*s,y-6*s],fill=(70,80,90))
    for wx in (x-18*s,x+16*s): d.ellipse([wx-6*s,y+3*s,wx+6*s,y+15*s],fill=(20,20,20),outline=(80,80,80),width=2)
def pin(d,x,y,col=PUR,s=1.0):
    d.ellipse([x-9*s,y-26*s,x+9*s,y-8*s],fill=col,outline=(0,0,0),width=2); d.polygon([(x-7*s,y-14*s),(x+7*s,y-14*s),(x,y)],fill=col,outline=(0,0,0)); d.ellipse([x-3*s,y-20*s,x+3*s,y-14*s],fill=WH)
def vault(d,x,y,s=1.0,open_=0.0):
    d.rectangle([x-46*s,y-46*s,x+46*s,y+46*s],fill=(90,100,96),outline=(0,0,0),width=3)
    r=34*s; d.ellipse([x-r,y-r,x+r,y+r],fill=(150,160,155),outline=(0,0,0),width=3); d.ellipse([x-r+8*s,y-r+8*s,x+r-8*s,y+r-8*s],outline=(70,78,75),width=2)
    a=open_*math.pi/2+0.3
    for i in range(4):
        ang=a+i*math.pi/2; d.line([(x,y),(x+math.cos(ang)*24*s,y+math.sin(ang)*24*s)],fill=GD,width=3)
    d.ellipse([x-6*s,y-6*s,x+6*s,y+6*s],fill=GD,outline=(0,0,0),width=2)
def bag(d,x,y,s=1.0):
    d.ellipse([x-16*s,y-14*s,x+16*s,y+14*s],fill=(120,80,40),outline=(0,0,0),width=2); d.rectangle([x-8*s,y-18*s,x+8*s,y-12*s],fill=(90,60,30),outline=(0,0,0)); ptx(d,x,y+1*s,'$',int(14*s),GD)
def bill(d,x,y,s=1.0,col=EM):
    d.rectangle([x-14*s,y-8*s,x+14*s,y+8*s],fill=col,outline=(0,0,0),width=2); d.ellipse([x-4*s,y-4*s,x+4*s,y+4*s],outline=(0,0,0),width=1)
def siren(d,x,y,on):
    d.rectangle([x-12,y-4,x+12,y+8],fill=(30,30,50),outline=(0,0,0),width=2); d.rectangle([x-12,y-12,x-1,y-4],fill=RE if on else (90,20,20)); d.rectangle([x+1,y-12,x+12,y-4],fill=(60,120,255) if not on else (20,40,100))
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        vault(d,135,190,1.5,min(1,lt/2.0)); ptx(d,135,100,'RAPINA IN BANCA',16,GD); ptx(d,135,281,'GTA 6 · GUIDA AI CAVEAU',8,WH)
    elif k=='chap':
        d.rectangle([80,126,190,226],fill=(20,40,34),outline=EM,width=3); ptx(d,135,160,'CAP.',16,WH); ptx(d,135,200,'4',48,GD)
        ptx(d,135,104,'DA QUANDO SI PUÒ',13,GD); ptx(d,135,246,'CAVEAU DELLE BANCHE GRANDI',8,CY); ptx(d,135,281,'SERVE IL DYE PACK JAMMER',8,WH)
    elif k=='tip':
        d.rectangle([20,130,110,236],fill=(14,30,26),outline=PUR,width=2); ptx(d,65,146,'MAPPA',9,WH)
        for gx in range(26,106,16): d.line([(gx,154),(gx,230)],fill=(30,70,60))
        for gy in range(154,232,16): d.line([(26,gy),(104,gy)],fill=(30,70,60))
        pin(d,70+int(math.sin(t*4)*3),216,PUR,1.4)
        d.rectangle([140,150,250,222],fill=(50,40,30),outline=(0,0,0),width=2); ptx(d,195,168,'YASMANI',10,GD); ptx(d,195,190,'SOFFIATA',10,WH); ptx(d,195,208,'A PAGAMENTO',9,CY)
        ptx(d,135,104,'COMPRA LA SOFFIATA',13,GD); ptx(d,135,281,'IL RICETTATORE TI MOSTRA IL FURGONE',8,WH)
    elif k=='follow':
        x=int(20+min(1,lt/2.8)*150); d.rectangle([0,236,PW,252],fill=(24,28,28)); 
        for rx in range(0,PW,24): d.rectangle([rx+int(-t*30)%24,243,rx+int(-t*30)%24+10,245],fill=(200,200,120))
        van(d,x,226,1.2); bank(d,215,236,0.9); ptx(d,135,104,'SEGUI IL FURGONE',13,GD); ptx(d,135,281,'FINO ALLA BANCA, SENZA FARTI NOTARE',8,WH)
    elif k=='open':
        vault(d,135,186,1.3,min(1,lt/1.8)); 
        if lt>1.4: bill(d,70,236,1.2); bill(d,200,236,1.2)
        ptx(d,135,104,'IL CAVEAU SI APRE',13,GD); ptx(d,135,281,'SOLO DOPO LA CONSEGNA DEL FURGONE',8,WH)
    elif k=='loot':
        for i,(x,y) in enumerate(((70,210),(135,216),(200,210))):
            if lt>i*0.3: bag(d,x,y,1.5)
        for i,(x,y) in enumerate(((95,156),(175,150),(135,140))):
            if lt>0.6+i*0.2: bill(d,x,y,1.3)
        ptx(d,135,104,'BANCONOTE CONTRASSEGNATE',11,GD); ptx(d,135,246,'SERVONO PIÙ BORSE',9,CY); ptx(d,135,281,'POI SI VENDONO AL RICETTATORE',8,WH)
    elif k=='police':
        on=int(lt*5)%2==0; siren(d,80,190,on); siren(d,190,190,not on)
        d.rectangle([60,226,210,244],fill=(60,60,70),outline=(0,0,0),width=2)
        for bx in range(66,206,28): d.rectangle([bx,226,bx+14,244],fill=(240,200,40))
        ptx(d,135,104,'POLIZIA SUBITO',14,RE); ptx(d,135,281,'PREPARA LA FUGA PRIMA DI ENTRARE',8,WH)
def header(d,sc): panel(d,10,32,260,62,DK,EM); ptx(d,18,47,'GTA 6 GUIDA',9,WH,'lm'); ptx(d,252,47,sc.get('tag','#58'),9,GD,'rm')
def scene33(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YE); button(d,50,222,220,262,RE,'ISCRIVITI',20,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene33; E7.scene=scene33
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),G0); d=ImageDraw.Draw(img); bg(d,0.3)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,56,'GTA 6',30,WH); ptx(d,135,96,'RAPINA',34,GD); ptx(d,135,132,'IN BANCA',26,EM)
    vault(d,95,215,1.1,0.4); van(d,205,235,0.9); pin(d,205,205,PUR,1.2)
    ptx(d,135,330,'COME APRIRE',22,WH); ptx(d,135,366,'IL CAVEAU',28,GD); ptx(d,135,410,'DAL CAP. 4',20,CY); ptx(d,135,456,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
