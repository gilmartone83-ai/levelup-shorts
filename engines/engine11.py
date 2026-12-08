import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
R1=(214,40,57); R2=(176,28,46); YEL=(255,210,63); GRN=(0,166,118); DK=(27,27,47); CRM=(255,243,214)
def rays(d,t):
    d.rectangle([0,26,PW,PH],fill=R1)
    cx,cy=135,210; n=14
    for i in range(n):
        a0=(i/n)*2*math.pi+t*.25; a1=a0+math.pi/n
        d.polygon([(cx,cy),(cx+400*math.cos(a0),cy+400*math.sin(a0)),(cx+400*math.cos(a1),cy+400*math.sin(a1))],fill=R2)
    for y in range(26,PH,8):
        for x in range((y//8%2)*4,PW,8): d.point((x,y),fill=(190,34,50))
    d.rectangle([0,296,PW,PH],fill=DK)
    for x in range(0,PW,16): d.rectangle([x,296,x+7,300],fill=YEL if (x//16)%2 else GRN)
def mask(d,cx,cy,s=1,t=0):
    w=34*s; h=44*s
    d.polygon([(cx-w,cy-h*.5),(cx-w*.7,cy-h),(cx+w*.7,cy-h),(cx+w,cy-h*.5),(cx+w*.8,cy+h*.7),(cx,cy+h),(cx-w*.8,cy+h*.7)],fill=GRN,outline=(0,0,0))
    d.polygon([(cx-w*.8,cy-h*.35),(cx-w*.15,cy-h*.1),(cx-w*.2,cy+h*.2),(cx-w*.85,cy+h*.05)],fill=CRM,outline=(0,0,0))
    d.polygon([(cx+w*.8,cy-h*.35),(cx+w*.15,cy-h*.1),(cx+w*.2,cy+h*.2),(cx+w*.85,cy+h*.05)],fill=CRM,outline=(0,0,0))
    d.polygon([(cx,cy-h*.95),(cx+w*.25,cy-h*.6),(cx,cy-h*.3),(cx-w*.25,cy-h*.6)],fill=YEL,outline=(0,0,0))
    d.rectangle([cx-w*.3,cy+h*.45,cx+w*.3,cy+h*.65],fill=(60,0,10),outline=(0,0,0))
def header(d,sc,lt):
    panel(d,10,32,260,62,DK,YEL); ptx(d,18,42,'SEGRETO DI HAMLET',9,WH,'lm'); ptx(d,252,42,'LUCHA LIBRE',10,YEL,'rm')
    n=sc['n']
    for i in range(5):
        x=18+i*47; d.rectangle([x,49,x+42,57],fill=YEL if i<n else (70,70,90),outline=(0,0,0))
def ring(d,x0,x1,y):
    d.rectangle([x0,y,x1,y+8],fill=CRM,outline=(0,0,0)); 
    for px in (x0,x1): d.rectangle([px-3,y-34,px+3,y+8],fill=YEL,outline=(0,0,0))
    for k,c in enumerate((R2,WH,CY)): d.line([(x0,y-28+k*10),(x1,y-28+k*10)],fill=c,width=2)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='where':
        d.rectangle([14,150,92,236],fill=(240,240,250),outline=(0,0,0),width=2); d.rectangle([14,138,92,152],fill=GRN); ptx(d,53,194,'CASA',9,DK)
        ring(d,104,196,220); d.rectangle([206,176,262,226],fill=(200,200,210),outline=(0,0,0),width=2); d.rectangle([214,190,232,226],fill=DK); ptx(d,234,166,'ROULOTTE',8,WH)
        ptx(d,135,112,'HAMLET · CORTILE CON RING',10,WH)
        ay=124+int(math.sin(lt*6)*3); d.polygon([(150,ay+10),(142,ay),(158,ay)],fill=YEL)
    elif k=='knock':
        d.rectangle([60,130,210,250],fill=(200,200,210),outline=(0,0,0),width=3); door=lt>3.4
        d.rectangle([100,150,160,250],fill=DK if door else (120,110,120),outline=(0,0,0),width=2)
        if door: d.rectangle([108,158,152,250],fill=(20,10,10)); ptx(d,130,190,'!',30,YEL)
        steps=['TOC TOC: NIENTE','LANCIA BOTTIGLIE','TOC TOC: ESCE!']; idx=0 if lt<1.4 else (1 if lt<2.8 else 2)
        if idx==1:
            bx=20+((lt-1.4)/1.4)*100; by=200-math.sin(((lt-1.4)/1.4)*math.pi)*50
            d.rectangle([bx,by,bx+6,by+16],fill=GRN,outline=(0,0,0)); d.rectangle([bx+2,by-6,bx+4,by],fill=GRN)
        if idx!=1 and int(lt*5)%2==0: ptx(d,40,170,'TOC!',14,YEL); ptx(d,230,170,'TOC!',14,YEL) if idx==2 else None
        ptx(d,135,112,'PASSO %d: %s'%(idx+1,steps[idx]),11,WH)
    elif k=='prep':
        panel(d,20,118,250,150,DK,GRN); ptx(d,30,128,'STAMINA',9,WH,'lm'); fill=min(1,.3+lt/2.4*.7)
        d.rectangle([30,136,240,144],fill=(0,0,0)); d.rectangle([31,137,31+int(208*fill),143],fill=GRN)
        for i,(c,nm) in enumerate(((YEL,'BARRETTA'),(CY,'BIBITA'))):
            x=50+i*100; d.rectangle([x,176,x+60,216],fill=c,outline=(0,0,0),width=2); ptx(d,x+30,196,nm,9,DK,sh=None)
            if lt>.6+i*.6: d.polygon([(x+30,236),(x+20,226),(x+40,226)],fill=YEL)
        ptx(d,135,260,'MANGIA E BEVI PRIMA',11,WH)
    elif k=='fight':
        ring(d,26,244,226)
        d.rectangle([60,172,92,226],fill=(80,150,255),outline=(0,0,0),width=2); d.rectangle([60,152,92,172],fill=(230,190,150),outline=(0,0,0),width=2)
        d.rectangle([168,160,214,226],fill=(120,70,60),outline=(0,0,0),width=2); d.rectangle([172,140,210,160],fill=(230,190,150),outline=(0,0,0),width=2)
        ptx(d,76,246,'TU',8,WH); ptx(d,191,246,'GENTRIFIER',8,WH)
        ph=(lt%1.2)/1.2; r=8+int((1-ph)*22); d.ellipse([123-r,112-r,123+r,112+r],outline=YEL,width=2); d.ellipse([123-9,112-9,123+9,112+9],fill=YEL,outline=(0,0,0)); ptx(d,123,112,'X',10,DK,sh=None)
        ptx(d,135,262,'PREMI A TEMPO', 11,WH)
    elif k=='reward':
        d.rectangle([50,126,220,256],fill=(200,200,210),outline=(0,0,0),width=3); d.rectangle([60,136,210,246],fill=(26,16,24))
        sc2=1+.08*math.sin(t*6); mask(d,135,190,1.1*sc2,t)
        for q in range(6):
            a=q*1.05+t*2; d.rectangle([135+math.cos(a)*56,190+math.sin(a)*46,135+math.cos(a)*56+3,190+math.sin(a)*46+3],fill=YEL)
        ptx(d,135,112,'LA ROULOTTE È TUA',10,WH)
def scene11(d,sc,lt,kick,t,sp):
    k=sc['kind']; rays(d,t)
    if k=='hook':
        mask(d,135,110,1.5,t); ptx(d,135,206,'MASCHERA',28-int(kick*2),YEL); ptx(d,135,242,'DA LUCHADOR',24,WH)
        ptx(d,135,274,'GRATIS A HAMLET',14,CRM)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,YEL); d.rectangle([135-8+a,172,135+8+a,182],fill=YEL); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene11
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),R1); d=ImageDraw.Draw(img); rays(d,1.0)
    d.rectangle([0,296,PW,PH],fill=DK)
    d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YEL,'lm')
    ptx(d,135,52,'GTA 6',32,WH); mask(d,135,158,1.8); ptx(d,135,268,'SEGRETO!',34,YEL)
    ptx(d,135,350,'MASCHERA',26,YEL); ptx(d,135,384,'DA LUCHADOR',24,WH); ptx(d,135,424,'DOVE SI PRENDE',16,CRM); ptx(d,135,458,'LEVELUP',22,YEL)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
