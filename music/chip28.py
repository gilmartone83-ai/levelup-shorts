import numpy as np, wave, sys
SR=44100; BPM=112.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(2812)
def mid(n): return 440*2**((n-69)/12)
def saw(f,d,env=5,cut=.5):
    t=np.arange(int(d*SR))/SR; s=2*((t*f)%1)-1; s=(s+np.sign(np.sin(2*np.pi*f*1.005*t))*.3)
    return s*np.exp(-t*env)*np.minimum(1,(d-t)/.01)
def sub(f,d):
    t=np.arange(int(d*SR))/SR; return np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*3)*np.minimum(1,(d-t)/.02)
def kick(d=.3):
    t=np.arange(int(d*SR))/SR; f=50+110*np.exp(-t*25); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def noise(d,env):
    t=np.arange(int(d*SR))/SR; return rng.uniform(-1,1,len(t))*np.exp(-t*env)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
bs,ar,dr,pd=[np.zeros(N) for _ in range(4)]
# E minor heist: Em C G D
root=[28,24,31,26]; ch=[[64,67,71,76],[60,64,67,72],[67,71,74,79],[62,66,69,74]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    for q in (0,3,6,10,12): add(bs,t0+q*S,sub(mid(root[c]),S*2.5),.55)
    for q in range(16):
        add(ar,t0+q*S,saw(mid(ch[c][(q*3)%4]),S*.9,9),.07 if bar>=1 else .0)
    for q in range(16):
        if q%4==0: add(dr,t0+q*S,kick(),.7)
        if q%8==4: add(dr,t0+q*S,noise(.18,18),.45)
        if q%2==1: add(dr,t0+q*S,noise(.04,90),.2)
    for n in ch[c][:3]: add(pd,t0,saw(mid(n-12),4*B,.8),.03)
mix=bs+ar+dr+pd; mix=np.tanh(mix*1.4)/np.tanh(1.4); mix*=0.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
