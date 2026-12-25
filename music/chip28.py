import numpy as np, scipy.signal as sg, wave, sys
# Orchestrale dark / horror, 92 BPM, la minore
SR=44100; BPM=92.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(251)
def mid(n): return 440*2**((n-69)/12)
def lp(x,f,o=2):
    b,a=sg.butter(o,f/(SR/2),'low'); return sg.lfilter(b,a,x)
def strings(f,d):
    t=np.arange(int(d*SR))/SR
    s=sum(sg.sawtooth(2*np.pi*f*(1+dt)*t) for dt in (-.006,0,.007))
    return lp(s,1400)*np.minimum(1,t/.45)*np.minimum(1,(d-t)/.4)
def pluck(f,d=.5):
    t=np.arange(int(d*SR))/SR
    return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*(1-np.exp(-t/.003))*np.exp(-t/.16)
def bell(f,d=1.2):
    t=np.arange(int(d*SR))/SR
    return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.3))*np.exp(-t/.5)
def thud(d=.5,f0=48):
    t=np.arange(int(d*SR))/SR; f=f0+70*np.exp(-t*22); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
def hit(d=.9):
    t=np.arange(int(d*SR))/SR; return lp(rng.uniform(-1,1,len(t)),700)*np.exp(-t*4)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
st,pl,bl,dr=[np.zeros(N) for _ in range(4)]
chords=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]   # Am F Dm E
roots=[33,29,38,40]
mel=[[81,None,None,76,None,79,None,None],[77,None,None,72,None,76,None,None],[74,None,None,77,None,81,None,None],[80,None,83,None,80,None,76,None]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    for nn in chords[c]: add(st,t0,strings(mid(nn),4*B*1.02),.05)
    add(st,t0,strings(mid(roots[c]),4*B*1.02),.09)
    add(dr,t0,thud(),.7); add(dr,t0+.5*B,thud(.4,44),.45); add(dr,t0+2*B,thud(),.55); add(dr,t0+2.5*B,thud(.4,44),.4)
    if bar%2==1: add(dr,t0,hit(),.12)
    for q in range(8):
        n=mel[c][q]
        if n and bar>=1:
            add(bl,t0+q*2*S,bell(mid(n)),.1)
            if bar>=2: add(pl,t0+q*2*S,pluck(mid(n-12)),.12)
    if bar>=2:
        for q in (0,3,6,9,12,14): add(pl,t0+q*S,pluck(mid(chords[c][q%3]+12),.25),.04)
mix=st+pl+bl+dr; mix=np.tanh(mix*1.4)/np.tanh(1.4); mix*=.85/np.max(np.abs(mix))
f=int(.8*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
