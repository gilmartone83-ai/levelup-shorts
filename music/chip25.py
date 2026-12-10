import numpy as np, wave, sys
SR=44100; BPM=100.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(171)
def mid(n): return 440*2**((n-69)/12)
def pul(f,d,duty=.25,env=6):
    t=np.arange(int(d*SR))/SR; return np.where((t*f)%1<duty,1.0,-1.0)*np.exp(-t*env)*np.minimum(1,(d-t)/.01)
def drone(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.005*t))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def drum(d=.35):
    t=np.arange(int(d*SR))/SR; f=55+60*np.exp(-t*18); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
def noise(d,env):
    t=np.arange(int(d*SR))/SR; return rng.uniform(-1,1,len(t))*np.exp(-t*env)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
dr_,ar,ld,dm=[np.zeros(N) for _ in range(4)]
# D phrygian: D Eb F G A Bb C
root=[33,29,31,28]; notes=[[57,60,64,69],[53,57,60,65],[55,59,62,67],[52,56,59,64]]
mel=[[76,None,None,72,None,76,None,69],[77,None,None,72,None,77,None,69],[79,None,None,74,None,79,None,71],[76,None,None,71,None,76,None,68]]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4
    add(dm,t0,drone(mid(root[c]),4*B),.08)
    for q in range(16): add(ar,t0+q*S,pul(mid(notes[c][q%4]),S*.8,.125,10),.07)
    for q in range(8):
        n=mel[c][q]
        if n and bar>=1: add(ld,t0+q*2*S,pul(mid(n),S*2,.5,6),.1)
    for q in range(16):
        if q%4==0: add(dr_,t0+q*S,drum(),.55)
        if q%8==6: add(dr_,t0+q*S,drum(.25),.5)
        if q%8==4: add(dr_,t0+q*S,noise(.12,25),.35)
mix=dr_+ar+ld+dm; mix=np.tanh(mix*1.2)/np.tanh(1.2); mix*=.85/np.max(np.abs(mix))
f=int(.6*SR); mix[-f:]*=np.linspace(1,0,f)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
