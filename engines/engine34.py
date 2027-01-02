import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
B0=(5,12,18); B1=(26,52,58); PALE=(225,236,222); GL=(150,255,200); DKG=(8,26,24); MID=(16,46,42); DK=(4,8,12); BL=(255,120,80)
rnd=random.Random(13); STALKS=[(x,rnd.randint(14,44),rnd.random()) for x in range(0,PW,5)]
GHOST=['....######....','..##########..','.############.','.##..####..##.','.##..####..##.','.############.','.############.','.############.','##############','##.##.##.##.##','#...#....#...#']
def bg(d,t,fog=0.5):
    for k in range(9):
        c=tuple(int(B0[i]+(B1[i]-B0[i])*k/8) for i in range(3)); d.rectangle([0,26+k*30,PW,26+k*30+30],fill=c)
    for x,h,ph in STALKS:
        sw=int(math.sin(t*2+ph*6)*2); d.rectangle([x+sw//2,296-h-26,x+1+sw//2,296],fill=MID if ph>.4 else DKG)
    d.rectangle([0,270,PW,300],fill=DKG)
    n=int(5+fog*9)
    for i in range(n):
        y=120+i*(150//max(1,n)); off=int(t*14+i*37)%(PW+80)-80; col=(60,96,98) if i%2 else (84,120,120)
        d.rectangle([off,y,off+110,y+5],fill=col); d.rectangle([off-PW,y+8,off-PW+140,y+12],fill=col)
    d.rectangle([0,300,PW,PH],fill=DK); d.rectangle([0,300,PW,303],fill=GL)
def ghost(d,x,y,s,t,col=PALE):
    yy=y+int(math.sin(t*3)*4); bmp(d,x,yy,GHOST,s,col)
    d.rectangle([x+3*s,yy+3*s,x+4*s-1,yy+5*s-1],fill=(8,14,20)); d.rectangle([x+9*s,yy+3*s,x+10*s-1,yy+5*s-1],fill=(8,14,20))
def rings(d,cx,cy,t,n=3):
    for i in range(n):
        r=int(((t*1.4+i/n)%1)*62)+6; d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=WH,width=2)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        ptx(d,135,50,'GTA 6',22,GL); ghost(d,79,104,8,t); ptx(d,135,262,'"AIUTO..."',12,PALE)
        for i in range(3):
            r=40+i*14+int(lt*20)%14; d.arc([135-r-60,170-r,135+r-60,170+r],-50,50,fill=(150,255,200),width=1)
    elif k=='where':
        ptx(d,135,50,'CAMPI A NORD DI BELVILLE',12,GL)
        for nm,x,y in (('LAGO LEONIDA',135,84),('AMBROSIA',50,160),('WANING SANDS',220,160),('BELVILLE',135,254)):
            d.rectangle([x-46,y-11,x+46,y+11],fill=(10,28,34),outline=(110,160,150),width=1); ptx(d,x,y,nm,10,PALE,sh=None)
        d.rectangle([100,128,170,196],fill=(22,70,48),outline=GL,width=2)
        for xx in range(106,168,8): d.line([(xx,196),(xx+3,132)],fill=(60,130,80),width=1)
        r=12+int(math.sin(t*6)*3); d.ellipse([135-r,162-r,135+r,162+r],outline=RE,width=2); ptx(d,135,162,'X',13,RE)
    elif k=='night':
        d.ellipse([85,80,185,180],fill=(60,90,90)); d.ellipse([92,87,178,173],fill=(232,236,210)); d.ellipse([118,84,190,170],fill=(34,62,66))
        d.rectangle([70,222,200,246],fill=(90,70,120),outline=(0,0,0),width=2); d.rectangle([70,210,92,222],fill=PALE); d.rectangle([70,246,76,262],fill=(60,50,80)); d.rectangle([194,246,200,262],fill=(60,50,80))
        for i in range(3): ptx(d,168+i*14,204-i*13-int(lt*8)%6,'Z',10+i*3,GL)
        ptx(d,135,48,'DA SOLO, DI NOTTE',13,PALE); ptx(d,135,282,'USA IL LETTO PER FAR PASSARE IL TEMPO',9,PALE)
    elif k=='walk':
        fg=min(1,lt/2.4)
        d.rectangle([0,200,PW,232],fill=(60,48,34)); d.rectangle([0,200,PW,203],fill=(92,74,50))
        d.rectangle([14,180,74,206],fill=(90,110,150),outline=(0,0,0),width=2); d.rectangle([22,168,58,182],fill=(120,150,190),outline=(0,0,0)); d.ellipse([20,200,36,216],fill=(20,20,26)); d.ellipse([54,200,70,216],fill=(20,20,26))
        for i in range(6):
            if lt>.3+i*.3: d.rectangle([90+i*26,214+(i%2)*8,96+i*26,219+(i%2)*8],fill=(30,22,14))
        ptx(d,44,158,'PARCHEGGIA',10,PALE); ptx(d,170,178,'VAI A PIEDI',11,GL); ptx(d,135,262,'ASPETTA LA NEBBIA FITTA',11,PALE)
        for i in range(int(fg*10)): d.rectangle([(i*31+int(t*10))%PW-30,110+i*13,(i*31+int(t*10))%PW+60,118+i*13],fill=(110,140,140))
    elif k=='focus':
        cx,cy=135,150; rings(d,cx,cy,t); ptx(d,cx,cy,'?',30,WH)
        for (x,lab) in ((62,'L3'),(208,'R3')):
            on=int(lt*4)%2==0
            d.ellipse([x-22,218,x+22,262],fill=(30,34,44),outline=WH if on else (110,120,140),width=3); d.ellipse([x-13,227,x+13,253],fill=(70,76,96)); ptx(d,x,240,lab,12,GL,sh=None)
        ptx(d,135,240,'+',24,WH); ptx(d,135,282,'FOCUS: SEGUI GLI ANELLI',10,PALE); ptx(d,135,50,'LA VOCE SI SPOSTA',13,GL)
    elif k=='end':
        panel(d,34,80,236,140,(20,10,16),RE); ptx(d,135,110,'È TROPPO TARDI!',18,RE if int(lt*4)%2 else WH)
        d.polygon([(100,140),(124,140),(96,158)],fill=(20,10,16),outline=RE)
        for i,(tx,col) in enumerate((('NON LA VEDI MAI',PALE),('NESSUNA RICOMPENSA',YE))):
            y=186+i*40
            if lt>.4+i*.5: d.rectangle([40,y-14,230,y+14],fill=(10,28,34),outline=col,width=2); ptx(d,135,y,tx,13,col,sh=None)
def scene34(d,sc,lt,kick,t,sp):
    k=sc['kind']; fog={'hook':.7,'walk':.4+min(1,lt/2.4)*.6,'end':max(0,1-lt/3)}.get(sc.get('art'),.5)
    bg(d,t,fog)
    if k=='bell':
        ghost(d,79,58,8,t); button(d,50,226,220,262,RE,'ISCRIVITI',18,True,lt)
    else: art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene34; E7.scene=scene34
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),B0); d=ImageDraw.Draw(img); bg(d,0.8,.9)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,58,'GTA 6',30,WH); ptx(d,135,104,'LA VOCE',38,GL); ptx(d,135,146,'NEI CAMPI',30,PALE)
    ghost(d,79,170,8,0.4); rings(d,135,220,0.3,2)
    ptx(d,135,330,'SOLO DI NOTTE',22,RE); ptx(d,135,372,'NON LA VEDI MAI',20,WH); ptx(d,135,414,'DOVE SI TROVA',18,CY); ptx(d,135,458,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
