import numpy as np, wave, sys
SR=44100; BPM=112.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(77)
def mid(n): return 440*2**((n-69)/12)
def cel(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*3*t)*np.exp(-t*8)+.25*np.sin(2*np.pi*f*5.1*t)*np.exp(-t*12))*np.exp(-t*4)
def bass(f,d):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*t)*np.exp(-t*3)*np.minimum(1,(d-t)/.02)
def pad(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+np.sin(2*np.pi*f*1.003*t))*.5*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.1)
def jingle(d=.06):
    t=np.arange(int(d*SR))/SR; return (rng.uniform(-1,1,len(t))*(np.sin(2*np.pi*7500*t)+np.sin(2*np.pi*9300*t)))*np.exp(-t*60)
def kick(d=.2):
    t=np.arange(int(d*SR))/SR; f=42+80*np.exp(-t*26); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*13)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
ld,pd,bs,dr=[np.zeros(N) for _ in range(4)]
chords=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]  # C Am F G
roots=[36,33,29,31]
mel=[[79,None,84,None,83,81,79,None],[81,None,84,None,88,86,84,None],[77,None,81,None,84,81,77,None],[79,None,83,None,86,83,79,None]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    for n in chords[c]: add(pd,t0,pad(mid(n),4*B*.95),.1)
    for q in range(4): add(bs,t0+q*B,bass(mid(roots[c]),B*.8),.4)
    for q in range(8):
        n=mel[c][q]
        if n and bar>=1: add(ld,t0+q*2*S,cel(mid(n),S*3),.16)
    for q in range(16):
        if q%4==0: add(dr,t0+q*S,kick(),.5)
        if q%2==1: add(dr,t0+q*S,jingle(),.22)
        if q%4==2: add(dr,t0+q*S,jingle(),.12)
mix=ld+pd+bs+dr; mix=np.tanh(mix*1.1)/np.tanh(1.1); mix*=.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
