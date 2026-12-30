import math
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
PA=(246,240,222); LN=(150,185,230); MG=(230,90,90); INK=(30,40,80); RD=(220,50,60); BL=(40,90,200); GN=(40,150,80); DK=(14,16,46)
def paper(d,t):
    d.rectangle([0,26,PW,300],fill=PA)
    for y in range(44,300,14): d.line([(0,y),(PW,y)],fill=LN)
    d.line([(26,26),(26,300)],fill=MG)
    for y in range(50,300,48): d.ellipse([6,y,14,y+8],fill=DK)
    d.rectangle([0,300,PW,PH],fill=DK); d.rectangle([0,300,PW,303],fill=YE)
def check(d,x,y,done,lt):
    d.rectangle([x,y,x+16,y+16],fill=WH,outline=INK,width=2)
    if done: d.line([(x+3,y+9),(x+7,y+13),(x+14,y+2)],fill=GN,width=3)
def car(d,x,y):
    d.rectangle([x,y,x+90,y+22],fill=(60,120,70),outline=(0,0,0),width=2); d.rectangle([x+20,y-16,x+70,y],fill=(70,140,80),outline=(0,0,0),width=2); d.rectangle([x+26,y-12,x+64,y-3],fill=(180,220,240))
    for cx in (x+18,x+72): d.ellipse([cx-9,y+14,cx+9,y+32],fill=(30,30,40),outline=(0,0,0),width=2)
def watch(d,x,y,t):
    d.rectangle([x-9,y-52,x+9,y-24],fill=(90,60,40),outline=(0,0,0)); d.rectangle([x-9,y+24,x+9,y+52],fill=(90,60,40),outline=(0,0,0))
    d.ellipse([x-26,y-26,x+26,y+26],fill=(240,200,60),outline=(0,0,0),width=3); d.ellipse([x-19,y-19,x+19,y+19],fill=WH,outline=(0,0,0))
    a=t*2; d.line([(x,y),(x+14*math.sin(a),y-14*math.cos(a))],fill=(0,0,0),width=2); d.line([(x,y),(x+9*math.sin(a/12),y-9*math.cos(a/12))],fill=(0,0,0),width=3)
def pistol(d,x,y):
    d.rectangle([x,y,x+62,y+14],fill=(230,190,60),outline=(0,0,0),width=2); d.rectangle([x+8,y+14,x+24,y+38],fill=(200,160,40),outline=(0,0,0),width=2); d.rectangle([x+34,y+14,x+42,y+22],fill=(0,0,0))
def safe(d,x,y,lt):
    d.rectangle([x,y,x+90,y+80],fill=(140,150,175),outline=(0,0,0),width=3); d.rectangle([x+8,y+8,x+82,y+72],fill=(105,115,145),outline=(0,0,0))
    d.ellipse([x+30,y+22,x+60,y+52],fill=(230,190,60),outline=(0,0,0),width=2); a=lt*3; d.line([(x+45,y+37),(x+45+10*math.cos(a),y+37+10*math.sin(a))],fill=(0,0,0),width=2)
def art(d,sc,lt,t):
    k=sc['art']
    if k=='hook':
        d.rectangle([40,80,230,240],fill=WH,outline=INK,width=3)
        for i,tt in enumerate(('GROWLER','OROLOGIO','PISTOLA','KALINGA')):
            y=94+i*36; check(d,52,y,False,0); ptx(d,80,y+8,tt,13,INK,'lm',sh=None)
        if lt>.5: d.rectangle([54,252,216,284],outline=RD,width=4); ptx(d,135,268,'ULTIMA CHIAMATA',12,RD,sh=None)
    elif k=='growler':
        car(d,36,150); d.rectangle([140,90,238,150],fill=(50,50,70),outline=(0,0,0),width=2); d.rectangle([146,96,232,140],fill=(60,200,120)); ptx(d,189,112,'MUFFINS',9,INK,sh=None); ptx(d,189,124,'QUEEN · 15',9,INK,sh=None)
        d.rectangle([160,160,218,196],fill=(30,30,50),outline=(0,0,0),width=2); ptx(d,189,178,'92665',12,GR,sh=None)
        check(d,36,214,False,0); ptx(d,60,222,'POI NON SI PUÒ PIÙ',10,RD,'lm',sh=None); ptx(d,135,78,'APPARTAMENTO DI BAYSIDE',9,INK,sh=None)
    elif k=='watch':
        watch(d,92,160,t); d.rectangle([160,126,230,200],fill=(180,170,150),outline=(0,0,0),width=2); d.ellipse([182,110,208,136],fill=(190,180,160),outline=(0,0,0),width=2)
        ptx(d,195,214,'STATUA',10,INK,sh=None); d.polygon([(130,164),(152,164),(152,156),(164,168),(152,180),(152,172),(130,172)],fill=GN)
        ptx(d,135,78,'DUBIOUS PROVENANCE',10,INK,sh=None)
    elif k=='pistol':
        d.rectangle([30,96,240,230],fill=(150,120,90),outline=(0,0,0),width=2)
        for i in range(0,210,26): d.line([(30+i,230),(30+i+20,96)],fill=(135,105,78))
        pistol(d,100,190+int(math.sin(t*4)*2)); ptx(d,135,120,'STANZA DELLE FOTO',11,WH); ptx(d,135,78,'THE MISSING LINK',10,INK,sh=None)
        d.polygon([(131,150),(139,150),(139,176),(146,176),(135,188),(124,176),(131,176)],fill=RD if int(t*4)%2 else (255,140,140))
    elif k=='safe':
        safe(d,30,120,lt); ptx(d,200,148,'+ 1.500 $',16,GN,sh=None); pistol(d,160,176); ptx(d,135,78,'SAFE WORD · CASSAFORTE DI PROVA',9,INK,sh=None)
def header(d,sc):
    panel(d,10,32,260,62,DK,YE); ptx(d,18,47,'GTA 6 GUIDA',9,WH,'lm'); ptx(d,252,47,sc.get('badge','#59'),9,YE,'rm')
def scene33(d,sc,lt,kick,t,sp):
    k=sc['kind']; paper(d,t)
    if k=='bell':
        ptx(d,135,100,'LEVELUP',26,BL,sh=None); ptx(d,135,134,'NEWS, CURIOSITÀ E GUIDE',9,INK,sh=None); ptx(d,135,150,'SU GIOCHI E CONSOLE',9,INK,sh=None)
        a=math.sin(t*9)*3; bmp(d,135-30+a,170,E7.BELL,5,(240,190,40))
        button(d,50,232,220,276,RE,'ISCRIVITI',18,True,lt)
    else: header(d,sc); art(d,sc,lt,t)
    if sc.get('lines'): E22.dialog2(d,sc['lines'],lt)
E22.scene22=scene33; E7.scene=scene33
def render(spec,out): return E7.render(spec,out)
def thumb(spec,out):
    img=Image.new('RGB',(PW,PH),PA); d=ImageDraw.Draw(img); paper(d,0); d.rectangle([0,0,PW,25],fill=DK); ptx(d,8,13,'LEVELUP',15,YE,'lm')
    ptx(d,135,60,'GTA 6',34,INK,sh=None); ptx(d,135,104,'CAPITOLO 3',30,BL,sh=None); ptx(d,135,146,'4 COSE',34,RD,sh=None)
    d.rectangle([50,180,220,276],fill=WH,outline=INK,width=3)
    for i,tt in enumerate(('GROWLER','OROLOGIO','PISTOLA')): y=190+i*28; check(d,60,y,i<2,0); ptx(d,88,y+8,tt,12,INK,'lm',sh=None)
    ptx(d,135,336,'CHE PERDI',34,YE); ptx(d,135,380,'PER SEMPRE',28,WH); ptx(d,135,426,'SE NON LE PRENDI',16,CY); ptx(d,135,458,'LEVELUP',24,YE)
    big=img.resize((W,H),Image.NEAREST); big.save(out+'.png'); big.save(out+'.jpg',quality=92)
