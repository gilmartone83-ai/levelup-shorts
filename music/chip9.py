import numpy as np, wave, sys
SR=44100; BPM=84.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(14)
def mid(n): return 440*2**((n-69)/12)
def ep(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*6)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*1.8)*np.minimum(1,(d-t)/.02)
def bass(f,d):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*t)*np.exp(-t*2.2)*np.minimum(1,(d-t)/.02)
def bell(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*5)
def kick(d=.22):
    t=np.arange(int(d*SR))/SR; f=40+70*np.exp(-t*25); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*12)
def noise(d,env):
    t=np.arange(int(d*SR))/SR; return rng.uniform(-1,1,len(t))*np.exp(-t*env)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
pad,bas,lead,drm=[np.zeros(N) for _ in range(4)]
chords=[[65,69,72,76],[62,65,69,72],[58,62,65,69],[60,64,67,70]]   # Fmaj7, Dm7, Bbmaj7, C7
roots=[41,38,34,36]
mel=[[84,None,81,None,79,None,81,None],[81,None,77,None,74,None,77,None],[79,None,81,None,84,None,81,None],[79,None,76,None,79,None,None,None]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    for i,n in enumerate(chords[c]): add(pad,t0+i*S*.5,ep(mid(n),4*B*.9),.14)
    add(bas,t0,bass(mid(roots[c]),2*B),.5); add(bas,t0+2.5*B,bass(mid(roots[c]),1.2*B),.4)
    for q in range(8):
        n=mel[c][q]
        if n and bar>=1: add(lead,t0+q*2*S,bell(mid(n),S*2),.1)
    for q in range(16):
        if q in (0,10): add(drm,t0+q*S,kick(),.6)
        if q%8==4: add(drm,t0+q*S,noise(.16,22),.3)
        if q%2==0: add(drm,t0+q*S,noise(.03,120),.07)
mix=pad+bas+lead+drm; mix=np.tanh(mix*1.1)/np.tanh(1.1); mix*=.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
