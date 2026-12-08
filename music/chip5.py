import numpy as np, wave, sys
SR=44100; BPM=110.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(5)
def mid(n): return 440*2**((n-69)/12)
def saw(f,d,env=5):
    t=np.arange(int(d*SR))/SR; return (2*((t*f)%1)-1)*np.exp(-t*env)*np.minimum(1,(d-t)/.01)
def pul(f,d,duty=.25,env=9):
    t=np.arange(int(d*SR))/SR; return np.where((t*f)%1<duty,1.0,-1.0)*np.exp(-t*env)*np.minimum(1,(d-t)/.01)
def kick(d=.22):
    t=np.arange(int(d*SR))/SR; f=40+110*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)
def noise(d,env):
    t=np.arange(int(d*SR))/SR; return rng.uniform(-1,1,len(t))*np.exp(-t*env)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
bas,arp,lead,drm=[np.zeros(N) for _ in range(4)]
roots=[40,36,43,38]            # E, C, G, D
chords=[[64,67,71],[60,64,67],[67,71,74],[62,66,69]]
mel=[[None,76,None,79,None,83,79,None],[None,72,None,76,None,79,76,None],[None,79,None,83,None,86,83,None],[None,74,None,78,None,81,78,None]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    for q in range(16):
        add(arp,t0+q*S,pul(mid(chords[c][q%3]+12),S*.9,.5,10),.09)
        if q%2==1 or q in (0,6,10): add(bas,t0+q*S,saw(mid(roots[c]),S*1.6,4),.38)
    for q in range(8):
        n=mel[c][q]
        if n and bar>=1: add(lead,t0+q*2*S,pul(mid(n),S*1.8,.125,3),.16)
    for q in range(16):
        if q%4==0: add(drm,t0+q*S,kick(),.9)
        if q%8==4: add(drm,t0+q*S,noise(.16,18),.5)
        if q%2==1: add(drm,t0+q*S,noise(.04,100),.16)
mix=bas+arp+lead+drm; mix=np.tanh(mix*1.2)/np.tanh(1.2); mix*=.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
