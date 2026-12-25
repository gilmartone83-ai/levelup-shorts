import numpy as np, scipy.signal as sg, wave, sys
# Funk da colpo grosso, 104 BPM, mi minore
SR=44100; BPM=104.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(301)
def mid(n): return 440*2**((n-69)/12)
def lp(x,f,o=2):
    b,a=sg.butter(o,f/(SR/2),'low'); return sg.lfilter(b,a,x)
def hp(x,f,o=2):
    b,a=sg.butter(o,f/(SR/2),'high'); return sg.lfilter(b,a,x)
def bass(f,d=.22):
    t=np.arange(int(d*SR))/SR; return np.tanh(2*(np.sin(2*np.pi*f*t)+.4*sg.sawtooth(2*np.pi*f*t)))*np.exp(-t/.14)*np.minimum(1,(d-t)/.01)
def stab(f,d=.14):
    t=np.arange(int(d*SR))/SR; s=sum(sg.square(2*np.pi*f*r*t,.4) for r in (1,1.5,2)); return lp(s,2600)*np.exp(-t/.07)
def kick():
    t=np.arange(int(.3*SR))/SR; return np.sin(2*np.pi*np.cumsum(50+110*np.exp(-t*30))/SR)*np.exp(-t*9)
def snare():
    t=np.arange(int(.2*SR))/SR; return hp(rng.uniform(-1,1,len(t)),1200)*np.exp(-t*22)+.4*np.sin(2*np.pi*190*t)*np.exp(-t*30)
def hat(o=False):
    t=np.arange(int((.18 if o else .04)*SR))/SR; return hp(rng.uniform(-1,1,len(t)),7000)*np.exp(-t*(18 if o else 80))
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
ba,st,dr=[np.zeros(N) for _ in range(3)]
roots=[40,40,43,38]; line=[0,None,0,12,None,7,None,10,0,None,0,12,None,15,12,10]
chords=[[64,67,71],[64,67,71],[67,71,74],[62,66,69]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    for q in range(16):
        o=line[q]
        if o is not None: add(ba,t0+q*S,bass(mid(roots[c]+o)),.5)
        if q in (2,5,10,13) and bar>=1:
            for nn in chords[c]: add(st,t0+q*S,stab(mid(nn)),.05)
        if q%4==0: add(dr,t0+q*S,kick(),.8)
        if q in (4,12): add(dr,t0+q*S,snare(),.5)
        add(dr,t0+q*S,hat(q in (6,14)),.14 if q%2 else .2)
mix=ba+st+dr; mix=np.tanh(mix*1.3)/np.tanh(1.3); mix*=.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
