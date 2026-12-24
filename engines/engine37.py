# Video lungo 16:9 (480x270 x4): arte a sinistra, testo a destra, barra dei 5 bonus in basso
import math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import engine7 as E7, engine36 as E36
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, tw, wrap, FPS
from engine36 import snow, bellp, lute, orb, heart, altar, GD, BL, BR, DK, VI
W2,H2=1920,1080; LW,LH=480,270
OL=(0,0,0); ST=(120,120,132); WD=(110,72,40)
SKY={'day':((44,60,84),(120,130,120)),'wood':((14,30,24),(44,72,46)),'red':((52,16,14),(140,58,34)),'grave':((16,18,40),(58,60,98)),'farm':((70,48,60),(196,140,70)),'fog':((24,22,44),(92,80,120)),'manor':((20,12,20),(84,34,40))}
GROUND={'day':(58,84,48),'wood':(26,48,28),'red':(96,40,24),'grave':(36,38,56),'farm':(120,92,40),'fog':(48,44,64),'manor':(50,28,32)}
def sky(d,th,t,w=270):
    a,b=SKY[th]
    for k in range(10):
        c=tuple(int(a[i]+(b[i]-a[i])*k/9) for i in range(3)); d.rectangle([0,22+k*16,w,22+k*16+16],fill=c)
    d.rectangle([0,178,w,226],fill=GROUND[th])
    for i in range(0,w,14): d.rectangle([i+(i*7)%9,184+(i*5)%36,i+(i*7)%9+4,185+(i*5)%36],fill=tuple(min(255,c+22) for c in GROUND[th]))
def tree(d,x,y,s,c=(20,40,24)):
    d.rectangle([x-4*s,y-30*s,x+4*s,y],fill=WD,outline=OL)
    for k in range(3): d.polygon([(x-(24-k*5)*s,y-(22+k*16)*s),(x+(24-k*5)*s,y-(22+k*16)*s),(x,y-(50+k*16)*s)],fill=c,outline=OL)
def eyes(d,x,y,g,s,t,c=RE):
    if int(t*3)%7:
        for q in (-1,1): d.rectangle([x+q*g-s,y-s,x+q*g+s,y+s],fill=c)
def tomb(d,x,y,s=1):
    d.rectangle([x-12*s,y-24*s,x+12*s,y],fill=ST,outline=OL); d.ellipse([x-12*s,y-36*s,x+12*s,y-12*s],fill=ST,outline=OL); d.rectangle([x-11*s,y-24*s,x+11*s,y-10*s],fill=ST)
    d.rectangle([x-1*s,y-28*s,x+1*s,y-12*s],fill=(70,70,84)); d.rectangle([x-6*s,y-23*s,x+6*s,y-21*s],fill=(70,70,84))
def ghost(d,x,y,s,t,c=(170,200,240)):
    y+=int(math.sin(t*2.5)*4)
    d.ellipse([x-26*s,y-50*s,x+26*s,y+2*s],fill=c,outline=OL,width=2); d.rectangle([x-26*s,y-24*s,x+26*s,y+22*s],fill=c)
    for i in range(4): d.polygon([(x-26*s+i*13*s,y+22*s),(x-13*s+i*13*s,y+22*s),(x-19.5*s+i*13*s,y+34*s)],fill=c)
    d.line([(x-26*s,y-24*s),(x-26*s,y+22*s)],fill=OL,width=2); d.line([(x+26*s,y-24*s),(x+26*s,y+22*s)],fill=OL,width=2)
    for q in (-1,1): d.rectangle([x+q*10*s-4*s,y-30*s,x+q*10*s+4*s,y-20*s],fill=(20,24,60))
def wolf(d,x,y,s,t,c=(92,88,104)):
    for q in (-1,1): d.polygon([(x+q*26*s,y-22*s),(x+q*22*s,y-54*s),(x+q*6*s,y-32*s)],fill=c,outline=OL)
    d.polygon([(x-30*s,y-24*s),(x+30*s,y-24*s),(x+20*s,y+10*s),(x+9*s,y+30*s),(x-9*s,y+30*s),(x-20*s,y+10*s)],fill=c,outline=OL)
    d.rectangle([x-5*s,y+20*s,x+5*s,y+27*s],fill=OL)
    for q in (-1,1): d.polygon([(x+q*4*s,y+30*s),(x+q*8*s,y+30*s),(x+q*6*s,y+38*s)],fill=WH)
    eyes(d,x,y-6*s,13*s,3*s,t)
def house(d,x,y,s=1,c=(130,96,60)):
    d.rectangle([x-30*s,y-34*s,x+30*s,y],fill=c,outline=OL,width=2); d.polygon([(x-38*s,y-34*s),(x+38*s,y-34*s),(x,y-66*s)],fill=(90,50,36),outline=OL)
    d.rectangle([x-7*s,y-20*s,x+7*s,y],fill=(40,24,16),outline=OL); d.rectangle([x+13*s,y-26*s,x+23*s,y-15*s],fill=YE,outline=OL)
def key(d,x,y,s,left):
    if left: d.ellipse([x-16*s,y-14*s,x+12*s,y+14*s],outline=GD,width=int(5*s)); d.rectangle([x+10*s,y-3*s,x+26*s,y+3*s],fill=GD)
    else:
        d.rectangle([x-16*s,y-3*s,x+18*s,y+3*s],fill=GD); d.rectangle([x+4*s,y+3*s,x+8*s,y+13*s],fill=GD); d.rectangle([x+13*s,y+3*s,x+18*s,y+10*s],fill=GD)
def flakes(d,t,n=18,w=270):
    for i in range(n): d.rectangle([(i*41+int(t*14))%w,22+(i*29+int(t*30))%154,(i*41+int(t*14))%w+2,24+(i*29+int(t*30))%154],fill=(220,235,255))
def art(d,k,lt,t):
    if k=='river':
        sky(d,'day',t); d.polygon([(0,200),(270,188),(270,226),(0,226)],fill=(40,90,150))
        for i in range(8): x=(i*40+int(t*26))%300-20; d.rectangle([x,206+(i%3)*6,x+14,207+(i%3)*6],fill=(130,180,230))
        house(d,150,186,1.3); cx,cy=88,164
        d.ellipse([cx-32,cy-32,cx+32,cy+32],outline=WD,width=5)
        for i in range(4): a=t*1.2+i*math.pi/4; d.line([(cx-32*math.cos(a),cy-32*math.sin(a)),(cx+32*math.cos(a),cy+32*math.sin(a))],fill=WD,width=3)
        tree(d,236,186,1.1)
    elif k=='beira':
        sky(d,'wood',t); tree(d,34,190,1.3); tree(d,238,192,1.4); wolf(d,135,130,1.25,t,(150,160,180)); flakes(d,t)
    elif k=='burrow':
        sky(d,'wood',t); d.ellipse([55,70,215,250],fill=(84,58,36),outline=OL,width=2); d.ellipse([80,100,190,240],fill=(16,10,8)); d.rectangle([0,206,270,226],fill=(48,34,22))
        n=min(1,lt/1.2); y=206-int(70*n)
        for i in range(6): yy=y+i*13; d.ellipse([117+int(math.sin(t*3+i)*5),yy,153+int(math.sin(t*3+i)*5),yy+18],fill=(170,110,96),outline=OL)
        x=135+int(math.sin(t*3)*5); d.ellipse([x-9,y+3,x+9,y+15],fill=(60,10,14)); d.rectangle([0,206,270,226],fill=(48,34,22))
    elif k=='soul':
        sky(d,'wood',t); tree(d,30,190,1.2); tree(d,242,190,1.2)
        d.polygon([(110,196),(120,110),(150,110),(162,196)],fill=(70,58,66),outline=OL)
        for a,l in ((-2.6,60),(-2.1,64),(-1.57,58),(-1.0,64),(-.5,60)): d.line([(135,116),(135+math.cos(a)*l,116+math.sin(a)*l)],fill=(70,58,66),width=7)
        for i in range(3): d.ellipse([124,124+i*22,146,140+i*22],fill=VI if int(t*2)%3==i else (60,40,90),outline=OL)
    elif k=='obelisk':
        sky(d,'red',t)
        for i,x in enumerate((60,135,210)):
            on=lt>1+i*1.1; d.polygon([(x-15,196),(x-10,96),(x,80),(x+10,96),(x+15,196)],fill=(150,74,44) if on else (92,70,66),outline=OL)
            if on: d.rectangle([x-4,112,x+4,170],fill=YE if int(t*5+i)%2 else (255,140,50))
        if lt>5:
            y=150; d.rectangle([96,y-20,174,y+48],fill=(104,60,44),outline=OL,width=2); d.rectangle([113,y-58,157,y-20],fill=(130,80,56),outline=OL,width=2)
            for i in range(3): d.polygon([(113+i*15,y-58),(127+i*15,y-58),(120+i*15,y-72)],fill=GD,outline=OL)
            eyes(d,135,y-40,10,3,t,YE)
    elif k=='keys':
        sky(d,'grave',t); d.ellipse([200,34,236,70],fill=(230,230,210))
        for x in (28,240): tomb(d,x,196,1.0)
        g=max(0,18-int(lt*4)) if lt>5 else 18
        key(d,112-g,136,1.6,True); key(d,164+g,136,1.6,False); ptx(d,96-g,176,'ASINIA',11,CY); ptx(d,180+g,176,'DRAVEN',11,CY)
    elif k=='lachlann':
        sky(d,'grave',t); [tomb(d,x,200,1.0) for x in (30,72,206,244)]; ghost(d,135,132,1.5,t); flakes(d,t)
    elif k=='crowbell':
        sky(d,'farm',t); d.rectangle([78,58,86,196],fill=WD,outline=OL); d.rectangle([184,58,192,196],fill=WD,outline=OL); d.rectangle([70,52,200,62],fill=WD,outline=OL)
        d.line([(135,62),(135,82)],fill=ST,width=3); bellp(d,135+int(math.sin(t*4)*5),122,1.8)
        for i in range(3): x=(i*90+int(t*34))%300-15; y=44+i*14; f=4 if int(t*6+i)%2 else -3; d.line([(x-8,y-f),(x,y),(x+8,y-f)],fill=OL,width=3)
    elif k=='mists':
        sky(d,'fog',t)
        for i,x in enumerate((36,82,188,234)): altar(d,x,196,1.4,lt>1+i*.6)
        orb(d,135,112,1.9,t)
        for i in range(5): x=(i*70+int(t*12))%340-60; d.ellipse([x,184+i%2*10,x+70,204+i%2*10],fill=(130,124,160))
    elif k=='lute':
        sky(d,'farm',t); house(d,52,190,1.1); house(d,226,190,1.0); lute(d,137,132,1.5)
        for i in range(3): y=108-int((t*22+i*20)%60); x=176+i*10; d.ellipse([x-4,y,x+4,y+6],fill=YE); d.line([(x+4,y+3),(x+4,y-12)],fill=YE,width=2)
    elif k=='axe':
        sky(d,'red',t); house(d,36,186,1.0,(96,64,50)); house(d,238,186,1.0,(96,64,50))
        d.rectangle([128,72,140,204],fill=WD,outline=OL,width=2); c=(230,70,60) if int(lt)%4==3 else (190,196,210)
        d.polygon([(140,76),(186,60),(196,98),(186,136),(140,118)],fill=c,outline=OL); d.polygon([(128,76),(82,60),(72,98),(82,136),(128,118)],fill=c,outline=OL)
    elif k=='candle':
        sky(d,'manor',t)
        for i,(x,h) in enumerate(((56,60),(96,86),(135,110),(174,86),(214,60))):
            d.rectangle([x-11,198-h,x+11,198],fill=(226,214,180),outline=OL,width=2); f=int(math.sin(t*9+i*2)*3)
            d.polygon([(x-7,196-h),(x+f,174-h),(x+7,196-h)],fill=(255,150,40),outline=OL); d.polygon([(x-3,195-h),(x,185-h),(x+3,195-h)],fill=YE)
        eyes(d,135,122,5,2,t)
    elif k=='geonor':
        sky(d,'manor',t); d.ellipse([90,30,180,120],fill=(170,40,44))
        if lt<9:
            d.polygon([(135,50),(145,64),(145,160),(125,160),(125,64)],fill=(190,215,240),outline=OL); d.rectangle([104,160,166,170],fill=GD,outline=OL,width=2); d.rectangle([129,170,141,200],fill=WD,outline=OL,width=2); flakes(d,t,24)
        else: wolf(d,135,136,1.7,t,(76,52,60))
        if 6<lt<13:
            for i in range(9): x=(i*50+int(t*18))%360-60; d.ellipse([x,150+i%3*16,x+76,176+i%3*16],fill=(120,110,130))
    elif k=='hero':
        sky(d,'manor',t,LW); d.ellipse([186,62,294,170],fill=(170,40,44)); wolf(d,240,128,1.05,t,(60,42,50)); [tomb(d,x,200,1.2) for x in (40,100,380,440)]
BON=[('snow','+10%','FREDDO'),('bell','+2','PASSIVE'),('orb','+30','SPIRITO'),('lute','+2','PASSIVE'),('heart','+20','VITA')]
def icon(d,k,x,y,t,s=1.0):
    if k=='snow': snow(d,x,y,.42*s)
    elif k=='bell': bellp(d,x,y-1,.42*s)
    elif k=='orb': orb(d,x,y,.5*s,t)
    elif k=='lute': lute(d,x,y,.28*s)
    else: heart(d,x,y,.42*s)
def bar(d,sc,lt,t):
    d.rectangle([0,226,LW,LH],fill=DK); d.rectangle([0,226,LW,227],fill=GD); got=sc.get('got',0); new=sc.get('new') and lt>sc.get('at',4)
    for i,(k,v,n) in enumerate(BON):
        x0=6+i*95; on=i<got or (i==got and new); hot=i==got and new and int(t*5)%2 and lt<sc.get('at',4)+3
        d.rectangle([x0,231,x0+88,261],fill=(70,50,24) if on else (24,20,18),outline=YE if hot else GD if on else (70,64,58),width=2)
        if on: icon(d,k,x0+15,246,t); ptx(d,x0+58,240,v,12,YE); ptx(d,x0+58,254,n,9,WH)
        else: ptx(d,x0+44,246,'BONUS %d'%(i+1),10,(120,112,104),sh=None)
def frame_img(sc,lt,t,dur):
    img=Image.new('RGB',(LW,LH),DK); d=ImageDraw.Draw(img); k=sc['kind']
    if k=='art':
        art(d,sc['art'],lt,t); d.rectangle([270,22,LW,226],fill=(22,16,12)); d.rectangle([270,22,272,226],fill=GD)
        y=34
        if sc.get('tag'):
            c=RE if sc['tag'].startswith('BOSS') else (60,120,70) if sc['tag'].startswith('BONUS') else (70,70,96); w=tw(sc['tag'],10)+12; d.rectangle([280,y-8,280+w,y+8],fill=c,outline=OL); ptx(d,286,y,sc['tag'],10,WH,'lm'); y+=20
        items=[]
        for st,tx in sc['lines']:
            sz={'y':17,'w':13,'c':13}[st]
            for j,ln in enumerate(wrap(tx,sz,186)): items.append((st,ln,sz,j==0))
        for i,(st,ln,sz,first) in enumerate(items):
            if lt<.15+i*.18: break
            if first and i: y+=6
            ptx(d,282,y+sz/2,ln,sz,{'y':YE,'w':WH,'c':CY}[st],'lm'); y+=sz+4
        bar(d,sc,lt,t)
    elif k=='title':
        art(d,'hero',lt,t); d.rectangle([0,226,LW,LH],fill=DK); ptx(d,240,44,'PATH OF EXILE 2',34,GD); ptx(d,240,200,'ATTO 1',42,WH); ptx(d,240,246,'PERCORSO, BOSS E 5 BONUS PERMANENTI',14,CY)
    elif k=='recap':
        sky(d,'grave',t,LW); ptx(d,240,42,'I 5 BONUS DELL\'ATTO 1',20,YE)
        R=[('BEIRA','CLEARFELL'),('THE CROWBELL','HUNTING GROUNDS'),('THE KING IN THE MISTS','FREYTHORN'),('IL LIUTO DI UNA','OGHAM FARMLANDS'),('CANDLEMASS','OGHAM MANOR')]
        for i,(a,b) in enumerate(R):
            if lt<.4+i*.9: break
            y=62+i*38; d.rectangle([24,y,456,y+33],fill=(22,16,12),outline=GD,width=2); icon(d,BON[i][0],46,y+16,t); ptx(d,72,y+11,a,13,WH,'lm'); ptx(d,72,y+25,b,10,CY,'lm'); ptx(d,446,y+17,BON[i][1]+' '+('PASSIVE ARMI' if i in (1,3) else BON[i][2]),13,YE,'rm')
    elif k=='bell':
        sky(d,'grave',t,LW); a=math.sin(t*9)*3; bmp(d,int(56+a),56,E7.BELL,7,YE); ptx(d,310,56,'QUALE BOSS TI HA',17,WH); ptx(d,310,78,'FATTO PENARE DI PIÙ?',17,WH); ptx(d,310,104,'SCRIVILO NEI COMMENTI',13,CY)
        button(d,225,122,395,162,RE,'ISCRIVITI',22,True,lt); ptx(d,240,196,'NEWS, CURIOSITÀ E GUIDE SU GIOCHI E CONSOLE',13,YE)
        d.rectangle([0,226,LW,LH],fill=DK); ptx(d,240,239,'FONTI: METABOT, OVERGEAR, CONQUESTCAPPED, GAMECLUBZ',10,WH); ptx(d,240,254,'GUIDA DA FAN. NON AFFILIATO A GRINDING GEAR GAMES',9,(170,165,160))
    d.rectangle([0,0,LW,21],fill=DK); ptx(d,8,11,'LEVELUP',15,YE,'lm')
    if sc.get('zone'): ptx(d,472,11,sc['zone'],11,WH,'rm')
    d.rectangle([0,LH-4,LW,LH],fill=(50,40,30)); d.rectangle([0,LH-4,int(LW*t/dur),LH],fill=YE)
    return img
class Long:
    def __init__(s,spec): s.sc=spec['scenes']; s.starts=np.cumsum([0]+[x['d'] for x in s.sc]); s.dur=float(s.starts[-1]); s.nf=int(round(s.dur*FPS))
    def frame(s,i):
        t=i/FPS; si=min(int(np.searchsorted(s.starts,t+1e-6,side='right')-1),len(s.sc)-1); lt=t-s.starts[si]; img=frame_img(s.sc[si],lt,t,s.dur)
        if si and lt<.27: # tendina a blocchi
            pv=frame_img(s.sc[si-1],s.sc[si-1]['d']-.01,t,s.dur); c=int(LW*lt/.27)//24*24
            if c<LW: img.paste(pv.crop((c,0,LW,LH)),(c,0))
        return img.resize((W2,H2),Image.NEAREST).tobytes()
_cur=[None]
def _f(i): return _cur[0].frame(i)
def render(spec,out):
    sh=Long(spec); _cur[0]=sh; tmp=out+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W2}x{H2}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for b in pool.imap(_f,range(sh.nf),chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait()
    if p.returncode==0: os.rename(tmp,out)
    return sh.dur
def thumb(spec,out):
    img=Image.new('RGB',(LW,LH),DK); d=ImageDraw.Draw(img); sky(d,'manor',1,LW); d.rectangle([0,190,LW,LH],fill=(50,28,32)); d.ellipse([290,20,470,200],fill=(190,44,46)); wolf(d,380,130,2.5,1,(60,42,50))
    ptx(d,14,40,'PATH OF EXILE 2',26,GD,'lm'); ptx(d,14,92,'ATTO 1',58,WH,'lm'); ptx(d,14,148,'5 BONUS',42,YE,'lm'); ptx(d,14,188,'PER SEMPRE',28,CY,'lm')
    for i,(k,_,_) in enumerate(BON): x=36+i*52; d.rectangle([x-22,214,x+22,258],fill=(70,50,24),outline=GD,width=2); icon(d,k,x,236,0,1.7)
    img.resize((1280,720),Image.NEAREST).save(out+'.jpg',quality=93)
