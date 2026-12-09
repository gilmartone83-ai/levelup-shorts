import numpy as np, wave, sys
SR=44100
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float64)/32768; return a.reshape(-1,2)
m=rd(sys.argv[1]); starts=[float(x) for x in sys.argv[3].split(',')]
rng=np.random.default_rng(5); N=len(m); sf=np.zeros(N)
def add(t,s,g):
    i=int(t*SR)
    if i<N: j=min(N,i+len(s)); sf[i:j]+=g*s[:j-i]
def blip(d=.12,f0=500,f1=1500):
    t=np.arange(int(d*SR))/SR; f=f0+(f1-f0)*t/d; return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*14)
def whoosh(d=.5):
    t=np.arange(int(d*SR))/SR; n=rng.uniform(-1,1,len(t)); k=np.convolve(n,np.ones(40)/40,'same'); return k*np.sin(np.pi*t/d)
def thump(d=.3):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*np.cumsum(60+80*np.exp(-t*20))/SR)*np.exp(-t*9)
def chime(d=.8):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*880*t)+.5*np.sin(2*np.pi*1320*t))*np.exp(-t*5)
for i,t in enumerate(starts):
    if i==0: add(t,thump(),.5)
    add(t,blip(),.25)
ufo=float(sys.argv[4]); add(ufo,whoosh(1.2),.4); add(starts[-1]+.3,chime(),.35)
sf=np.stack([sf,sf],1); out=m+sf[:,None][:,0,:] if False else m+np.stack([sf[:,0],sf[:,0]],1)
out/=max(1,np.max(np.abs(out))/.95)
pcm=(out*32767).astype('<i2'); w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
