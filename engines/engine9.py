import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
BG=(14,14,22); RED=(240,60,70); GRY=(90,90,104); DK=(30,30,44)
random.seed(9)
def cctv(d,t):
    d.rectangle([0,26,PW,PH],fill=BG)
    for y in range(26,PH,12): d.line([(0,y),(PW,y)],fill=(22,22,34))
    for x in range(0,PW,18): d.line([(x,26),(x,PH)],fill=(20,20,30))
    for q in range(40):
        y=26+(q*37+int(t*60)*13)%(PH-26); d.rectangle([(q*53)%PW,y,(q*53)%PW+random.randint(4,18),y],fill=(40,40,56))
    for (x,y,sx,sy) in ((6,30,1,1),(PW-6,30,-1,1),(6,296,1,-1),(PW-6,296,-1,-1)):
        d.line([(x,y),(x+sx*16,y)],fill=RED,width=2); d.line([(x,y),(x,y+sy*16)],fill=RED,width=2)
    if int(t*2)%2==0: d.ellipse([200,68,208,76],fill=RED)
    ptx(d,236,72,'REC',9,WH,'mm')
    ptx(d,14,300,'CAM 03 · PORT GELLHORN',8,(150,150,170),'lm')
    for x in range(0,PW,16): d.polygon([(x,306),(x+8,306),(x+4,312),(x-4,312)],fill=YE if (x//16)%2 else (20,20,28))
def alert(d,lt):
    on=int(lt*3)%2==0
    panel(d,10,32,260,62,(40,10,16) if on else (20,6,10),RED)
    ptx(d,135,47,'! BUG CRITICO · SOFT-LOCK',11,YE if on else WH)
def person(d,x,y,col,grey=False,s=1):
    c=GRY if grey else col; c2=DK if grey else tuple(int(v*.55) for v in col)
    d.rectangle([x-12*s,y,x+12*s,y+24*s],fill=c,outline=(0,0,0),width=2); d.rectangle([x-12*s,y+24*s,x+12*s,y+48*s],fill=c2)
    d.rectangle([x-8*s,y-20*s,x+8*s,y],fill=(230,190,150) if not grey else (120,120,130),outline=(0,0,0),width=2)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='warehouse':
        d.rectangle([40,150,230,236],fill=(60,64,84),outline=(0,0,0),width=2); d.polygon([(34,150),(135,118),(236,150)],fill=(90,94,116),outline=(0,0,0))
        d.rectangle([110,180,160,236],fill=(24,24,34),outline=YE,width=2)
        ptx(d,135,166,'MAGAZZINO',10,YE)
        for i in range(3):
            if lt>.5+i*.6:
                x=64+i*70 if False else 62+i*72; d.polygon([(x,196),(x+8,206),(x,224),(x-8,206)],fill=RED if int(lt*4+i)%2 else (150,30,40))
        ptx(d,135,104,'DOPO L\'OFFICINA DI MOSES',10,WH)
        ptx(d,135,252,'FINALE: KELLY COUNTY MISSING PERSONS',9,CY)
    elif k=='flow':
        sw=lt>2.2
        person(d,60,160,(80,150,255)); ptx(d,60,134,'JASON',10,CY)
        d.rectangle([110,176,160,184],fill=YE); d.polygon([(160,166),(178,180),(160,194)],fill=YE)
        person(d,216,160,(255,79,163)); ptx(d,216,134,'LUCIA',10,(255,150,200))
        ptx(d,135,110,'CAP. 3: LA STORIA VUOLE JASON',10,WH)
        if sw and int(lt*6)%2==0: d.rectangle([20,250,250,268],fill=RED); ptx(d,135,259,'TU SEI BLOCCATO SU LUCIA',10,WH)
        elif not sw: ptx(d,135,259,'CHIUDI IL FINALE AL MAGAZZINO…',10,WH)
    elif k=='wheel':
        d.ellipse([60,110,210,260],outline=GRY,width=4)
        person(d,100,160,(80,150,255),grey=True,s=1); person(d,170,160,(255,79,163))
        ptx(d,100,222,'JASON',10,(160,160,175)); ptx(d,170,222,'LUCIA',10,(255,150,200))
        d.rectangle([92,176,108,194],fill=YE,outline=(0,0,0),width=2); d.arc([94,166,106,182],180,360,fill=YE,width=2)
        d.line([(76,126),(124,196)],fill=RED,width=2) if int(lt*4)%2 else None
        ptx(d,135,98,'RUOTA DEI PERSONAGGI',10,WH); ptx(d,135,252,'JASON GRIGIO: NON SELEZIONABILE',10,RE)
    elif k=='order':
        rows=['COFFEE BREAK FATTO: CAMBIO LIBERO','SALVA A MANO PRIMA DEL FINALE','POI IL MAGAZZINO, PRIMA DI CHECKING OUT']
        for i,r in enumerate(rows):
            y=112+i*46; vis=lt>.3+i*1.2
            panel(d,14,y,256,y+36,(20,40,28) if vis else (30,30,44),GR if vis else GRY)
            ptx(d,26,y+18,str(i+1),16,YE,'lm'); ptx(d,44,y+18,r,8,WH,'lm')
            if vis: d.line([(236,y+18),(241,y+25),(250,y+10)],fill=GR,width=3)
    elif k=='fix':
        panel(d,14,112,256,170,(24,30,56),CY); ptx(d,24,124,'AGGIORNA IL GIOCO',10,CY,'lm'); ptx(d,24,142,'PS5 01.003.000 · XBOX 1.0.3.0',9,WH,'lm')
        d.rectangle([24,154,246,162],fill=(0,0,0)); d.rectangle([25,155,25+int(220*min(1,lt/3)),161],fill=YE)
        panel(d,14,182,256,240,(30,24,40),YE); ptx(d,24,194,'RIAVVIO COMPLETO (NO RIPOSO)',9,WH,'lm'); ptx(d,24,214,'O CARICA IL SALVATAGGIO PRIMA DEL',9,WH,'lm'); ptx(d,24,228,'MAGAZZINO: NON È GARANTITO',9,RE,'lm')
def scene9(d,sc,lt,kick,t,sp):
    k=sc['kind']; cctv(d,t)
    if k=='hook':
        c=RED if int(lt*5)%2==0 else YE
        ptx(d,135,70-kick*3,'ATTENTO!',30,c); ptx(d,135,122,'KELLY COUNTY',26,WH); ptx(d,135,158,'MISSING PERSONS',22,YE)
        ptx(d,135,206,'PUÒ BLOCCARE',26,RED); ptx(d,135,240,'IL TUO SALVATAGGIO',20,WH)
    elif k=='hudart': alert(d,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YE); d.rectangle([135-8+a,172,135+8+a,182],fill=YE); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene9
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),BG); d=ImageDraw.Draw(img); cctv(d,1.0)
    d.rectangle([0,0,PW,25],fill=(8,4,16)); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,52,'GTA 6',34,WH); ptx(d,135,100,'BUG',46,RED); ptx(d,135,144,'JASON GRIGIO!',22,YE)
    person(d,90,200,(80,150,255),grey=True,s=1.4); person(d,180,200,(255,79,163),s=1.4)
    d.rectangle([80,214,100,238],fill=YE,outline=(0,0,0),width=2)
    ptx(d,135,336,'NON FINIRE QUESTA',16,WH); ptx(d,135,358,'MISSIONE COSÌ',16,RED)
    ptx(d,135,404,'KELLY COUNTY',20,YE); ptx(d,135,428,'MISSING PERSONS',18,WH)
    ptx(d,135,458,'LEVELUP',22,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
