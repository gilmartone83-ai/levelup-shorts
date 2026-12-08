import numpy as np, wave, sys
SR=44100; BPM=96.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(8)
def mid(n): return 440*2**((n-69)/12)
def harp(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*np.exp(-t*4)*np.minimum(1,(d-t)/.01)
def pad(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+np.sin(2*np.pi*f*1.004*t))*.5*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.15)
def pul(f,d,duty=.5,env=5):
    t=np.arange(int(d*SR))/SR; return np.where((t*f)%1<duty,1.0,-1.0)*np.exp(-t*env)*np.minimum(1,(d-t)/.01)
def kick(d=.2):
    t=np.arange(int(d*SR))/SR; f=45+90*np.exp(-t*28); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)
def noise(d,env):
    t=np.arange(int(d*SR))/SR; return rng.uniform(-1,1,len(t))*np.exp(-t*env)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
arp,pd,lead,drm,bas=[np.zeros(N) for _ in range(5)]
chords=[[62,66,69,74],[59,62,66,71],[55,59,62,67],[57,61,64,69]]   # D, Bm, G, A
roots=[38,35,31,33]
mel=[[81,None,78,None,81,83,None,81],[83,None,78,None,74,78,None,83],[79,None,83,None,86,83,None,79],[81,None,85,None,88,85,None,81]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    add(pd,t0,pad(mid(chords[c][0]),4*B),.12)
    for q in range(16):
        add(arp,t0+q*S,harp(mid(chords[c][q%4]+(12 if q%8>=4 else 0)),S*3),.12)
    for q in range(4): add(bas,t0+q*B,pul(mid(roots[c]),B*.9,.5,3),.25)
    for q in range(8):
        n=mel[c][q]
        if n and bar>=1: add(lead,t0+q*2*S,pul(mid(n),S*1.8,.25,4),.12)
    for q in range(16):
        if q%8==0: add(drm,t0+q*S,kick(),.7)
        if q%8==4: add(drm,t0+q*S,noise(.14,20),.4)
        if q%2==1: add(drm,t0+q*S,noise(.03,110),.1)
mix=arp+pd+lead+drm+bas; mix=np.tanh(mix*1.2)/np.tanh(1.2); mix*=.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
