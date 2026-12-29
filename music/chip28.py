import numpy as np, wave, sys
# Synthwave 104 BPM (Miami): basso a 8vi, pad, lead dolce, kick 4/4, snare 2-4
SR = 44100; BPM = 104.0; B = 60 / BPM; S = B / 4
dur = float(sys.argv[2]); N = int(SR * dur); rng = np.random.default_rng(2829)
def mid(n): return 440 * 2 ** ((n - 69) / 12)
def saw(f, d, env=3.0, det=.006):
    t = np.arange(int(d * SR)) / SR
    s = ((t * f) % 1) * 2 - 1 + ((t * f * (1 + det)) % 1) * 2 - 1
    s = s / 2
    n = 6; s = np.convolve(s, np.ones(n) / n, mode='same')
    return s * np.exp(-t * env) * np.minimum(1, (d - t) / .02) * np.minimum(1, t / .004)
def padn(f, d):
    t = np.arange(int(d * SR)) / SR
    s = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.003 * t) + .3 * ((t * f * .997) % 1 * 2 - 1))
    return s * np.minimum(1, t / .4) * np.minimum(1, (d - t) / .4)
def kick(d=.3):
    t = np.arange(int(d * SR)) / SR; f = 48 + 90 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def snare(d=.25):
    t = np.arange(int(d * SR)) / SR; return (rng.uniform(-1, 1, len(t)) * .8 + np.sin(2 * np.pi * 190 * t) * .5) * np.exp(-t * 18)
def hat(d=.05):
    t = np.arange(int(d * SR)) / SR; x = rng.uniform(-1, 1, len(t)); return np.diff(x, prepend=0) * np.exp(-t * 70)
def add(b, t, s, g=1):
    i = int(t * SR)
    if i >= N or i < 0: return
    j = min(N, i + len(s)); b[i:j] += g * s[:j - i]
bs, pd, ld, dr_, hh = [np.zeros(N) for _ in range(5)]
root = [33, 29, 36, 31]; chord = [[57, 60, 64], [53, 57, 60], [60, 64, 67], [55, 59, 62]]
mel = [[81, None, 76, None, 79, 76, None, 72], [77, None, 72, None, 76, 72, None, 69], [79, None, 84, None, 79, 76, None, 72], [74, None, 79, None, 83, 79, None, 74]]
for bar in range(int(dur / (4 * B)) + 1):
    t0 = bar * 4 * B; c = bar % 4
    for n_ in chord[c]: add(pd, t0, padn(mid(n_), 4 * B), .05)
    for q in range(8): add(bs, t0 + q * 2 * S, saw(mid(root[c] + (12 if q % 4 == 3 else 0)), 2 * S * .9, 5), .33)
    for q in range(8):
        n_ = mel[c][q]
        if n_ and bar >= 1: add(ld, t0 + q * 2 * S, saw(mid(n_), 2 * S * 1.8, 2.2, .01), .13)
    for q in range(16):
        if q % 4 == 0: add(dr_, t0 + q * S, kick(), .7)
        if q % 8 == 4: add(dr_, t0 + q * S, snare(), .5)
        if q % 2 == 1: add(hh, t0 + q * S, hat(), .22)
mix = bs + pd + ld + dr_ + hh
mix = np.tanh(mix * 1.3) / np.tanh(1.3); mix *= .85 / np.max(np.abs(mix))
f = int(.8 * SR); mix[-f:] *= np.linspace(1, 0, f)
pcm = (np.stack([mix, mix], 1) * 32767).astype('<i2')
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
