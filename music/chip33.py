import numpy as np, scipy.signal as sg, wave, sys
SR=44100; BPM=84.0; B=60/BPM; S=B/4
dur=float(sys.argv[2]); N=int(SR*dur); rng=np.random.default_rng(8443)
def mid(n): return 440*2**((n-69)/12)
def lp(x,f,o=2):
    b,a=sg.butter(o,f/(SR/2),'low'); return sg.lfilter(b,a,x)
def hp(x,f,o=2):
    b,a=sg.butter(o,f/(SR/2),'high'); return sg.lfilter(b,a,x)
def add(b,t,s,g=1):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
def padn(f,d):
    t=np.arange(int(d*SR))/SR
    return lp(sg.sawtooth(2*np.pi*f*t)+sg.sawtooth(2*np.pi*f*1.006*t),1400)*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.3)
def bassn(f,d):
    t=np.arange(int(d*SR))/SR
    return lp(sg.sawtooth(2*np.pi*f*t),500)*np.exp(-t*2.2)*np.minimum(1,(d-t)/.05)
def arpn(f,d=.3):
    t=np.arange(int(d*SR))/SR
    return np.where((t*f)%1<.3,1.0,-1.0)*np.exp(-t*9)
kick=lambda: (lambda t: np.sin(2*np.pi*np.cumsum(50+120*np.exp(-t/.03))/SR)*np.exp(-t/.16))(np.arange(int(.35*SR))/SR)
def clap():
    n=int(.2*SR); t=np.arange(n)/SR; return lp(hp(rng.standard_normal(n),1200),7000)*np.exp(-t/.07)
def hat():
    n=int(.05*SR); return hp(rng.standard_normal(n),8000)*np.exp(-np.arange(n)/SR/.012)
K=kick(); C=clap(); H=hat()
pad,bs,ar,dr=[np.zeros(N) for _ in range(4)]
# F minor feel: Fm Db Ab Eb
PR=[([[50,53,57],[46,50,53],[53,57,60],[48,52,55]],[26,22,29,24]),([[55,58,62],[50,53,57],[51,55,58],[57,61,64]],[31,26,27,33])]
for bar in range(int(dur/(4*B))+1):
    t0=bar*4*B; c=bar%4; sec=(bar//8)%4
    chords,roots=PR[sec%2]; full=sec!=2 and bar>=2
    for n in chords[c]: add(pad,t0,padn(mid(n),4*B),.07)
    for q in (0,3,6,8,11,14): add(bs,t0+q*S,bassn(mid(roots[c]),S*2.5),.5)
    for q in range(16): add(ar,t0+q*S,arpn(mid(chords[c][q%3]+12)),.05 if sec!=3 else .075)
    for q in ((0,6,10) if full else (0,)): add(dr,t0+q*S,K,.9)
    for q in ((4,12) if full else ()): add(dr,t0+q*S,C,.6)
    for q in range(16): add(dr,t0+q*S,H,.16 if q%2 else .24)
mix=pad+bs+ar+dr; mix=np.tanh(mix*1.3)/np.tanh(1.3); mix*=.85/np.max(np.abs(mix))
f=int(.8*SR); mix[-f:]*=np.linspace(1,0,f); m=int(.02*SR); mix[:m]*=np.linspace(0,1,m)
pcm=(np.stack([mix,mix],1)*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
