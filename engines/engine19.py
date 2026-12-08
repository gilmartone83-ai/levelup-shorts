import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, WH, YE, CY, RE, GR, PW, PH, W, H
LB=(232,238,250); BL=(40,110,240); NV=(18,28,64); GRN=(40,190,110); CO=(255,100,90); GY=(150,160,185); LY=(255,214,60)
def bg(d,t):
    d.rectangle([0,26,PW,262],fill=LB)
    for k in range(0,240,16): d.line([(0,26+k),(PW,26+k)],fill=(222,229,244))
    for i in range(8):
        x=(i*40+int(t*10))%300-20; d.rectangle([x,50+(i%3)*20,x+6,56+(i%3)*20],fill=(190,205,235))
    d.rectangle([0,262,PW,PH],fill=NV); d.rectangle([0,262,PW,266],fill=BL); d.rectangle([0,296,PW,299],fill=BL)
def header(d,sc,lt):
    panel(d,10,32,260,62,NV,BL); ptx(d,18,47,'GTA 6 · PATCH',9,WH,'lm'); ptx(d,252,47,sc.get('badge','NEWS'),9,LY,'rm')
def card(d,x,y,w,h,title,state,t,col=BL):
    d.rectangle([x,y,x+w,y+h],fill=WH,outline=NV,width=2); d.rectangle([x,y,x+5,y+h],fill=col)
    ptx(d,x+14,y+h//2,title,9,NV,'lm',sh=None)
    if state: d.ellipse([x+w-22,y+h//2-8,x+w-6,y+h//2+8],fill=GRN,outline=NV); d.line([(x+w-18,y+h//2),(x+w-14,y+h//2+4)],fill=WH,width=2); d.line([(x+w-14,y+h//2+4),(x+w-9,y+h//2-4)],fill=WH,width=2)
    else: d.ellipse([x+w-22,y+h//2-8,x+w-6,y+h//2+8],fill=CO,outline=NV)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='update':
        d.rectangle([40,122,230,246],fill=WH,outline=NV,width=3); d.rectangle([40,122,230,146],fill=BL); ptx(d,135,134,'AGGIORNAMENTO',10,WH)
        ptx(d,135,166,'8 DICEMBRE 2026',12,NV,sh=None)
        p=min(1,lt/3); d.rectangle([60,188,210,204],fill=(210,216,232),outline=NV,width=2); d.rectangle([62,190,62+int(146*p),202],fill=GRN)
        for i,(nm,x) in enumerate((('PS5',100),('XBOX',170))): d.rectangle([x-26,214,x+26,234],fill=NV); ptx(d,x,224,nm,10,WH,sh=None)
        ptx(d,135,104,'NUOVA PATCH',12,NV,sh=None); ptx(d,135,281,'ARRIVA GRADUALMENTE A TUTTI',8,WH)
    elif k=='missions':
        card(d,28,122,214,34,'FULLY CATERED',int(lt*1.2)>=0 and lt>1.2,t); card(d,28,166,214,34,'POWER PLAY',lt>2.4,t); card(d,28,210,214,34,'THE CARTEL HEIST',lt>3.6,t)
        ptx(d,135,104,'3 MISSIONI SISTEMATE',11,NV,sh=None); ptx(d,135,281,'PROGRESSI SBLOCCATI',8,WH)
    elif k=='general':
        for i,(nm,y) in enumerate((('LIVELLO DI RICERCATO',122),('MODELLI CHE SPARIVANO',166),('AUTOSALVATAGGI',210))): card(d,28,y,214,34,nm,lt>0.9*(i+1)-0.5,t,GRN)
        ptx(d,135,104,'ALTRI FIX',12,NV,sh=None); ptx(d,135,281,'E ALTRI PROBLEMI GENERALI',8,WH)
    elif k=='wait':
        d.ellipse([88,134,182,228],fill=WH,outline=NV,width=4); a=lt*2
        d.line([(135,181),(135+int(math.sin(a)*34),181-int(math.cos(a)*34))],fill=BL,width=4); d.line([(135,181),(135+int(math.sin(a/12)*22),181-int(math.cos(a/12)*22))],fill=NV,width=4)
        for q in range(12): ang=q*math.pi/6; d.rectangle([135+int(math.sin(ang)*40)-1,181-int(math.cos(ang)*40)-1,135+int(math.sin(ang)*40)+1,181-int(math.cos(ang)*40)+1],fill=NV)
        ptx(d,135,104,'NON PARTE?',12,NV,sh=None); ptx(d,135,246,'ASPETTA QUALCHE ORA',10,BL,sh=None); ptx(d,135,281,'LA DISTRIBUZIONE È GRADUALE',8,WH)
def scene19(d,sc,lt,kick,t,sp):
    k=sc['kind']; bg(d,t)
    if k=='hook':
        d.rectangle([60,100,210,200],fill=WH,outline=NV,width=3); d.rectangle([60,100,210,124],fill=BL); ptx(d,135,112,'UPDATE',10,WH)
        ptx(d,135,152,'GTA 6',24,NV,sh=None); d.rectangle([80,172,190,184],fill=(210,216,232),outline=NV,width=2); d.rectangle([82,174,82+int(min(1,lt/2.4)*106),182],fill=GRN)
        ptx(d,135,226,'NUOVA PATCH!',20-int(kick),CO if int(lt*4)%2 else BL,sh=None)
    elif k=='hudart': header(d,sc,lt); art(d,sc,lt,t)
    elif k=='bell':
        a=math.sin(t*9)*3; bmp(d,135-54+a,60,E7.BELL,9,LY); d.rectangle([135-8+a,172,135+8+a,182],fill=LY); button(d,50,214,220,262,RE,'ISCRIVITI',20,True,lt)
    if sc.get('lines'): dialog(d,sc['lines'],lt)
E7.scene=scene19
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),NV); d=ImageDraw.Draw(img); bg(d,1.0); d.rectangle([0,26,PW,146],fill=NV)
    d.rectangle([0,0,PW,25],fill=NV); ptx(d,8,13,'LEVELUP',15,LY,'lm')
    ptx(d,135,52,'GTA 6',20,WH); ptx(d,135,92,'NUOVA',30,LY); ptx(d,135,128,'PATCH',30,CO)
    card(d,28,166,214,34,'FULLY CATERED',True,1); card(d,28,208,214,34,'POWER PLAY',True,1)
    ptx(d,135,340,'8 DICEMBRE',22,LY); ptx(d,135,372,'3 MISSIONI SISTEMATE',14,WH); ptx(d,135,402,'PS5 E XBOX SERIES',14,(120,200,255)); ptx(d,135,458,'LEVELUP',22,LY)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
