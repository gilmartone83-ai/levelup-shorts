import numpy as np, wave, sys
SR=44100; BPM=128.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(31)
def mid(n): return 440*2**((n-69)/12)
def pul(f,d,duty=.25,env=9):
    t=np.arange(int(d*SR))/SR; return np.where((t*f)%1<duty,1.0,-1.0)*np.exp(-t*env)*np.minimum(1,(d-t)/.01)
def tri(f,d):
    t=np.arange(int(d*SR))/SR; return (2*np.abs(2*((t*f)%1)-1)-1)*np.minimum(1,(d-t)/.02)
def conga(f,d=.12):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*t*(1+.3*np.exp(-t*40)))*np.exp(-t*30)
def noise(d,env):
    t=np.arange(int(d*SR))/SR; return rng.uniform(-1,1,len(t))*np.exp(-t*env)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
bas,arp,lead,drm=[np.zeros(N) for _ in range(4)]
roots=[45,41,40,45]; chords=[[69,72,76],[65,69,72],[64,68,71],[69,72,76]]
mel=[[81,None,80,81,84,None,81,None],[84,None,81,77,None,81,84,None],[83,None,80,76,80,83,None,80],[81,None,76,None,81,None,None,None]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    for q in range(16):
        add(arp,t0+q*S,pul(mid(chords[c][q%3]),S*.8,.25,12),.09)
        if q%4 in (0,3) or q%8==6: add(bas,t0+q*S,tri(mid(roots[c]),S*1.5),.5)
    for q in range(8):
        n=mel[c][q]
        if n and bar>=1: add(lead,t0+q*2*S,pul(mid(n),S*1.8,.125,4),.17)
    for q in range(16):
        if q%8==0: add(drm,t0+q*S,tri(55,.18)*1.0,.9)
        if q%8==4: add(drm,t0+q*S,noise(.15,20),.5)
        if q%4==2: add(drm,t0+q*S,conga(300 if q%8==2 else 220),.5)
        if q%2==1: add(drm,t0+q*S,noise(.03,110),.14)
mix=bas+arp+lead+drm; mix=np.tanh(mix*1.2)/np.tanh(1.2); mix*=.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
