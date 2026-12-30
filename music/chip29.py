import numpy as np, wave, sys
SR=44100; BPM=118.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(2933)
def mid(n): return 440*2**((n-69)/12)
def sq(f,d,duty=.5,env=8):
    t=np.arange(int(d*SR))/SR; s=np.where((t*f)%1<duty,1.0,-1.0)
    return s*np.exp(-t*env)*np.minimum(1,(d-t)/.01)
def tri(f,d):
    t=np.arange(int(d*SR))/SR; return (2*np.abs(2*((t*f)%1)-1)-1)*np.minimum(1,(d-t)/.02)
def noise(d,env):
    t=np.arange(int(d*SR))/SR; return rng.choice([-1.0,1.0],len(t))*np.exp(-t*env)
buf=lambda:np.zeros(N)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
lead,arp,bas,drm=buf(),buf(),buf(),buf()
chords=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]   # C G Am F (overworld)
roots=[36,31,33,29]
mel=[[84,None,79,None,76,79,None,84],[83,None,79,None,74,None,79,83],[81,None,76,None,72,76,None,81],[77,None,81,None,84,None,81,77]]
nbar=int(dur/(4*B))+1
for bar in range(nbar):
    t0=bar*4*B; c=bar%4
    for q in range(16):
        add(arp,t0+q*S,sq(mid(chords[c][(q*2)%3]+12),S*.8,.125,12),.14)
    for q in range(8):
        add(bas,t0+q*2*S,tri(mid(roots[c]+(12 if q%2 else 0)),S*1.7),.55)
        nn=mel[c][q]
        if nn and bar>=1: add(lead,t0+q*2*S,sq(mid(nn),S*1.8,.25,4),.2)
    for q in range(16):
        if q%8==0 or q==10: add(drm,t0+q*S,noise(.1,40)*.7+tri(60,.1)*.9,.7)
        if q%8==4: add(drm,t0+q*S,noise(.14,22),.55)
        if q%2==0: add(drm,t0+q*S,noise(.03,130),.2)
mix=lead+arp+bas+drm; mix=np.tanh(mix*1.3)/np.tanh(1.3); mix*=0.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
