import numpy as np, wave, sys
import scipy.signal as sg
# electro/house 124 BPM, seed 281: kick a 4/4, clap su 2 e 4, hat in controtempo, basso saw, arpeggio pluck
SR = 44100; BPM = 124.0; B = 60 / BPM; S = B / 4
dur = float(sys.argv[2]); N = int(SR * dur); rng = np.random.default_rng(281)
def mid(n): return 440 * 2 ** ((n - 69) / 12)
def saw(f, d, env=3, cut=.3):
    t = np.arange(int(d * SR)) / SR; x = ((2 * ((t * f) % 1) - 1) + (2 * ((t * f * 1.007) % 1) - 1)) * .5
    y = sg.lfilter([cut], [1, -(1 - cut)], x)
    return y * np.exp(-t * env) * np.minimum(1, (d - t) / .01)
def pluck(f, d):
    t = np.arange(int(d * SR)) / SR; return (np.where((t * f) % 1 < .3, 1.0, -1.0) + .5 * np.sin(2 * np.pi * f * 2 * t)) * np.exp(-t * 14) * np.minimum(1, (d - t) / .005)
def kick(d=.3):
    t = np.arange(int(d * SR)) / SR; f = 48 + 110 * np.exp(-t * 28); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def noise(d, env, hp=0):
    t = np.arange(int(d * SR)) / SR; x = rng.uniform(-1, 1, len(t))
    if hp: x = np.concatenate([[0], np.diff(x)])
    return x * np.exp(-t * env)
def add(b, t, s, g=1):
    i = int(t * SR)
    if i >= N or i < 0: return
    j = min(N, i + len(s)); b[i:j] += g * s[:j - i]
k_, c_, h_, b_, a_, p_ = [np.zeros(N) for _ in range(6)]
# F# minor: F#m  D  A  E
roots = [30, 26, 33, 28]; arp = [[66, 69, 73, 78], [62, 66, 69, 74], [69, 73, 76, 81], [68, 71, 76, 80]]
nb = int(dur / (4 * B)) + 1
for bar in range(nb):
    t0 = bar * 4 * B; c = bar % 4
    for q in range(4): add(k_, t0 + q * B, kick(), .9)
    for q in (1, 3): add(c_, t0 + q * B, noise(.16, 22), .45)
    for q in range(8): add(h_, t0 + q * B / 2 + B / 4, noise(.05, 90, 1), .25)
    for q in range(16):
        if q % 4 != 0: add(b_, t0 + q * S, saw(mid(roots[c]), S * .9, 7, .15), .5)
    if bar >= 1:
        for q in range(16): add(a_, t0 + q * S, pluck(mid(arp[c][(q * 3) % 4]), S * .8), .11)
    for n in arp[c][:3]: add(p_, t0, saw(mid(n - 12), 4 * B, .6, .06), .07)
sc = np.ones(N)
for bar in range(nb):
    for q in range(4):
        s0 = int((bar * 4 * B + q * B) * SR); m = min(int(.22 * SR), N - s0)
        if m > 0: sc[s0:s0 + m] = np.minimum(sc[s0:s0 + m], 1 - .5 * np.exp(-np.arange(m) / SR / .07))
mix = k_ + c_ + h_ + (b_ + a_ + p_) * sc
mix = np.tanh(mix * 1.3) / np.tanh(1.3); mix *= .85 / np.max(np.abs(mix))
f = int(.6 * SR); mix[-f:] *= np.linspace(1, 0, f)
pcm = (np.stack([mix, mix], 1) * 32767).astype('<i2')
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
