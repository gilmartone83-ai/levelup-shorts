import os, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool

W, H, FPS = 1080, 1920, 30
PW, PH = 270, 480
FP = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
_F = {}


def pf(s, path=FP):
    k = (int(s), path)
    if k not in _F: _F[k] = ImageFont.truetype(path, int(s))
    return _F[k]


def ptx(d, x, y, t, size, col, anchor='mm', sh=(8, 10, 40)):
    d.fontmode = '1'
    if sh: d.text((x + 1, y + 1), t, font=pf(size), fill=sh, anchor=anchor)
    d.text((x, y), t, font=pf(size), fill=col, anchor=anchor)


def tw(t, size): return pf(size).getlength(t)


def wrap(t, size, maxw):
    out = []; cur = ''
    for w in t.split(' '):
        c = (cur + ' ' + w).strip()
        if tw(c, size) <= maxw: cur = c
        else: out.append(cur); cur = w
    out.append(cur); return out


WH = (255, 255, 255); YE = (255, 214, 60); CY = (110, 235, 255); RE = (240, 60, 70); GR = (80, 220, 110)
NV = (16, 24, 70); SK1 = (70, 130, 250); SK2 = (150, 200, 255); GRASS = (60, 170, 70); DIRT = (140, 90, 50); GY = (120, 125, 150)


def bmp(d, x, y, rows, s, col):
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == '#': d.rectangle([x + i * s, y + j * s, x + i * s + s - 1, y + j * s + s - 1], fill=col)


COIN = ['..####..', '.#....#.', '#..##..#', '#.#..#.#', '#.#..#.#', '#..##..#', '.#....#.', '..####..']
XMARK = ['##....##', '###..###', '.######.', '..####..', '..####..', '.######.', '###..###', '##....##']
CHECK = ['.......##', '......###', '.....###.', '##..###..', '#######..', '.#####...', '..###....']
BELL = ['.....##.....', '....####....', '...######...', '..########..', '..########..', '..########..', '.##########.', '.##########.', '############', '............', '....####....', '.....##.....']
CAR = ['.....########.....', '....##........##....', '...##..........##...', '##################..', '#................#..', '#................###', '##################..']
rnd = random.Random(9)
CLOUDS = [(rnd.randint(0, 230), rnd.randint(40, 120), rnd.random() * 20) for _ in range(5)]


def coin(d, x, y, s=2, col=YE): bmp(d, x, y, COIN, s, col)


def sky(d, t):
    for k in range(9):
        c = tuple(int(SK1[i] + (SK2[i] - SK1[i]) * k / 8) for i in range(3)); d.rectangle([0, 26 + k * 30, PW, 26 + k * 30 + 30], fill=c)
    for x, y, ph in CLOUDS:
        cx = (x + t * 6 + ph * 10) % 310 - 30
        d.rectangle([cx, y, cx + 34, y + 8], fill=WH); d.rectangle([cx + 6, y - 6, cx + 24, y], fill=WH)
    d.rectangle([0, 262, PW, 300], fill=GRASS); d.rectangle([0, 262, PW, 266], fill=(110, 220, 100))
    for x in range(0, PW, 16): d.rectangle([x, 276 + (x // 16 % 2) * 6, x + 7, 281 + (x // 16 % 2) * 6], fill=(40, 140, 60))


def panel(d, x0, y0, x1, y1, fill=NV, bd=WH):
    d.rectangle([x0, y0, x1, y1], fill=fill); d.rectangle([x0, y0, x1, y1], outline=bd, width=2)
    for xx in (x0, x1): d.rectangle([xx - 1, y0 - 1, xx + 1, y0 + 1], fill=(0, 0, 0))


def dialog(d, lines, lt, t0=.3):
    sizes = {'w': 14, 'y': 18, 'c': 13}; cols = {'w': WH, 'y': YE, 'c': CY}
    items = []
    for st, txt in lines:
        for ln in wrap(txt, sizes[st], 212): items.append((st, ln))
    hh = sum(sizes[s] + 5 for s, _ in items) + 16
    y0 = 312 + (140 - hh) // 2; panel(d, 14, y0, PW - 14, y0 + hh)
    n = int(max(0, lt - t0) * 40); y = y0 + 8
    for st, ln in items:
        shown = ln[:max(0, n)]; n -= len(ln)
        ptx(d, 24, y + sizes[st] / 2, shown, sizes[st], cols[st], 'lm'); y += sizes[st] + 5
    if int(lt * 3) % 2 and n > 0: d.polygon([(PW - 30, y0 + hh - 8), (PW - 22, y0 + hh - 8), (PW - 26, y0 + hh - 3)], fill=YE)


def button(d, x0, y0, x1, y1, col, txt, size=13, sel=False, lt=0):
    sh = tuple(max(0, c - 70) for c in col)
    d.rectangle([x0, y0 + 4, x1, y1 + 4], fill=sh); d.rectangle([x0, y0, x1, y1], fill=col, outline=WH if sel else (0, 0, 0), width=2)
    ptx(d, (x0 + x1) // 2, (y0 + y1) // 2, txt, size, WH)


def roadmap(d, node, lt):
    # level-select strip: 5 chapter nodes on a path
    pts = [(30, 70), (84, 52), (138, 74), (192, 52), (240, 70)]
    for i in range(4): d.line([pts[i], pts[i + 1]], fill=(250, 240, 200), width=3)
    for i, (x, y) in enumerate(pts):
        done = i < node; cur = i == node
        col = GR if done else (YE if cur and int(lt * 4) % 2 == 0 else (255, 160, 40) if cur else GY)
        d.rectangle([x - 12, y - 12, x + 12, y + 12], fill=col, outline=(0, 0, 0), width=2)
        ptx(d, x, y, str(i + 1), 14, (20, 20, 40) if not done else WH, sh=None)
    ptx(d, 135, 98, 'CAPITOLI', 9, (255, 255, 255), sh=(8, 10, 40))


def art(d, sc, lt, kick, t):
    k = sc['art']
    if k == 'wipe':
        rows = [('CONTANTI', 128), ('NASCONDIGLIO', 160), ('CONTO', 192)]
        for i, (nm, y) in enumerate(rows):
            panel(d, 10, y - 14, 150, y + 14, NV, (255, 255, 255))
            coin(d, 15, y - 8, 2); ptx(d, 36, y, nm, 10, WH, 'lm')
            if lt > .6 + i * .5:
                if int(lt * 8) % 2 or lt > 2.2: bmp(d, 130, y - 8, XMARK, 2, RE)
        sx, sy = 205, 168 + math.sin(t * 3) * 2
        d.rectangle([160, sy - 36, 250, sy + 36], fill=(150, 160, 190), outline=(0, 0, 0), width=2); d.rectangle([166, sy - 30, 244, sy + 30], fill=(100, 110, 150))
        d.ellipse([190, sy - 12, 220, sy + 18], fill=YE, outline=(0, 0, 0), width=2); d.rectangle([203, sy - 4, 207, sy + 10], fill=(90, 60, 10))
        if lt > 1.8: bmp(d, 232, sy - 40, CHECK, 2, GR)
        ptx(d, 205, 224, 'FAMILY SAVINGS', 10, GR); ptx(d, 205, 240, 'MAX 5.000 $', 11, YE)
    elif k == 'lock':
        cx, cy = 135, 190
        d.rectangle([cx - 54, cy - 44, cx + 54, cy + 44], fill=(150, 160, 190), outline=(0, 0, 0), width=2); d.rectangle([cx - 46, cy - 36, cx + 46, cy + 36], fill=(100, 110, 150))
        for q in range(4):
            a = (lt * .9 + q * .25) % 1
            if a < .9: coin(d, cx - 24 + q * 14, int(120 + a * 70), 2)
        if lt > 1.4:
            d.rectangle([cx - 14, cy - 4, cx + 14, cy + 18], fill=YE, outline=(0, 0, 0), width=2)
            d.arc([cx - 10, cy - 24, cx + 10, cy], 180, 360, fill=YE, width=4)
        ptx(d, 135, 250, 'NIENTE PRELIEVI', 13, RE if int(lt * 4) % 2 else WH)
    elif k == 'car':
        x = min(1, lt / 1.2); cx = -80 + x * 170
        bmp(d, cx, 150, CAR, 5, (240, 90, 60)); d.rectangle([cx + 10, 171, cx + 26, 177], fill=(0, 0, 0)); d.ellipse([cx + 10, 180, cx + 30, 200], fill=(30, 30, 40)); d.ellipse([cx + 56, 180, cx + 76, 200], fill=(30, 30, 40))
        panel(d, 196, 124, 258, 168, NV, WH); rem = max(0, 120 - int(lt / 3.6 * 120)); ptx(d, 227, 140, '%d:%02d' % (rem // 60, rem % 60), 16, YE); ptx(d, 227, 158, 'ATTESA', 9, CY)
        if lt > 1.3: ptx(d, 100, 130 - min(10, (lt - 1.3) * 12), '$', 22, GR)
        ptx(d, 135, 224, 'MOSES · PORT GELLHORN', 11, WH)
        panel(d, 30, 240, 240, 270, (60, 20, 30), YE); coin(d, 38, 247, 2); ptx(d, 140, 255, 'TIENI 15.000 $', 14, YE)
    elif k == 'phone':
        panel(d, 30, 118, 100, 262, (30, 30, 60), WH); d.rectangle([36, 130, 94, 240], fill=(60, 140, 255))
        ptx(d, 65, 142, 'BUCKME', 10, WH); ptx(d, 65, 190, '5.000 $', 12, YE)
        d.rectangle([44, 224, 86, 236], fill=GR, outline=(0, 0, 0)); ptx(d, 65, 230, 'INVIA', 9, WH, sh=None)
        p = min(1, max(0, (lt - .6) / 1.4)); x = 104 + p * 90
        if lt > .6: coin(d, x, 176, 3); ptx(d, x + 12, 164, '$', 14, YE)
        d.rectangle([200, 150, 244, 194], fill=(250, 200, 160), outline=(0, 0, 0), width=2); d.rectangle([204, 142, 240, 156], fill=(110, 50, 80))
        d.rectangle([212, 166, 216, 170], fill=(0, 0, 0)); d.rectangle([228, 166, 232, 170], fill=(0, 0, 0)); d.rectangle([214, 180, 230, 183], fill=(180, 60, 60))
        ptx(d, 222, 210, 'LORENA', 12, WH)
        if lt > 2.2: ptx(d, 222, 232, 'OBBLIGATO', 11, RE if int(lt * 5) % 2 else WH)
    elif k == 'fee':
        ptx(d, 135, 138, 'PAY ABE\'S FEE', 15, WH)
        ptx(d, 135, 178, '-75.000 $', 34, RE if int(lt * 5) % 2 or lt > 2 else YE)
        panel(d, 30, 212, 240, 238, (10, 10, 30), WH)
        fill = max(.08, 1 - min(1, lt / 2.4) * .92)
        d.rectangle([34, 216, 34 + int(202 * fill), 234], fill=GR if fill > .5 else (YE if fill > .25 else RE))
        ptx(d, 135, 252, 'SUL CONTO BUCKME', 11, CY); coin(d, 18, 216, 2); coin(d, 244, 216, 2)
    elif k == 'nft':
        panel(d, 62, 120, 208, 232, (40, 30, 70), YE)
        d.rectangle([72, 130, 198, 222], fill=(120, 100, 170)); d.rectangle([110, 160, 118, 168], fill=(0, 0, 0)); d.rectangle([152, 160, 160, 168], fill=(0, 0, 0)); d.rectangle([112, 192, 158, 196], fill=(0, 0, 0))
        ptx(d, 135, 242, 'NFT', 14, WH)
        ptx(d, 135, 262, '50.000 $ = NIENTE', 12, RE)
        if lt > .9:
            on = int(lt * 6) % 2 or lt > 2.0
            if on:
                d.line([(66, 124), (204, 228)], fill=RE, width=8); d.line([(204, 124), (66, 228)], fill=RE, width=8)


def scene(d, sc, lt, kick, t, sp):
    k = sc['kind']
    sky(d, t)
    if k == 'hook':
        col = RE if int(lt * 5) % 2 == 0 else YE
        ptx(d, 135, 80 - kick * 3, 'ATTENTO!', 38, col)
        ptx(d, 135, 140, 'GTA 6', 54, WH); ptx(d, 135, 196, 'TI SVUOTA', 30, YE); ptx(d, 135, 228 - kick * 3, 'IL CONTO', 34, RE)
        for q in range(5): coin(d, 30 + q * 46, 250 + int(math.sin(t * 5 + q) * 4), 3)
    elif k == 'map':
        roadmap(d, sc['node'], lt); art(d, sc, lt, kick, t)
    elif k == 'bell':
        a = math.sin(t * 9) * 3
        bmp(d, 135 - 54 + a, 60, BELL, 9, YE); d.rectangle([135 - 8 + a, 172, 135 + 8 + a, 182], fill=YE)
        button(d, 50, 214, 220, 262, RE, 'ISCRIVITI', 20, True, lt)
    if sc.get('lines'): dialog(d, sc['lines'], lt)


class Short7:
    def __init__(self, spec):
        self.s = spec; self.sc = spec['scenes']; self.starts = np.cumsum([0] + [x['d'] for x in self.sc])
        self.dur = float(self.starts[-1]); self.nf = int(round(self.dur * FPS)); self.beat = 60 / spec['bpm']

    def frame(self, i):
        sp = self.s; t = i / FPS; n = len(self.sc)
        si = min(int(np.searchsorted(self.starts, t, side='right') - 1), n - 1); sc = self.sc[si]; lt = t - self.starts[si]
        kick = math.exp(-((t / self.beat) % 1) * 5)
        img = Image.new('RGB', (PW, PH), (12, 8, 28)); d = ImageDraw.Draw(img)
        scene(d, sc, lt, kick, t, sp)
        d.rectangle([0, 0, PW, 25], fill=(8, 10, 40)); ptx(d, 8, 13, 'LEVELUP', 15, YE, 'lm'); bd = sc.get('badge', sp['badge'])
        panel(d, PW - 8 - tw(bd, 11) - 12, 4, PW - 8, 22, RE, (0, 0, 0)); ptx(d, PW - 14 - tw(bd, 11) / 2, 13, bd, 11, WH)
        ptx(d, 135, 13, '%d/%d' % (si + 1, n), 11, CY)
        if lt < .12: img = Image.blend(img, Image.new('RGB', (PW, PH), (255, 255, 255)), .6 * (1 - lt / .12))
        big = img.resize((W, H), Image.NEAREST); arr = np.asarray(big).astype(np.float32); arr[3::4] *= .85
        big = Image.fromarray(arr.astype(np.uint8)); d2 = ImageDraw.Draw(big)
        for yy, txt, sz, col in ((1836, sp['source'], 27, (210, 220, 250)), (1874, sp['disclaimer'], 23, (150, 160, 200))):
            d2.text((540, yy), txt, font=pf(sz, FB), fill=col, anchor='mm', stroke_width=2, stroke_fill=(8, 10, 40))
        ct = t - self.dur * .5
        if 0 <= ct < 2.6 and sc['kind'] not in ('hook', 'bell'):
            e = min(1, ct / .3) * min(1, (2.6 - ct) / .3); yc = sp.get('cta_y', 170) + (1 - e) * -90; txt = sp.get('cta', 'ISCRIVITI A LEVELUP'); fc = pf(40, FB); wd = fc.getlength(txt) + 100
            d2.rectangle([540 - wd / 2, yc - 40, 540 + wd / 2, yc + 40], fill=(235, 30, 50), outline=(255, 255, 255), width=6)
            d2.text((540, yc + 2), txt, font=fc, fill=(255, 255, 255), anchor='mm')
        return big.tobytes()


_cur = [None]
def _f(i): return _cur[0].frame(i)


def render(spec, out):
    sh = Short7(spec); _cur[0] = sh; tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    with Pool(2) as pool:
        for b in pool.imap(_f, range(sh.nf), chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.rename(tmp, out)
    return sh.dur


def thumb(spec, out):
    img = Image.new('RGB', (PW, PH), (12, 8, 28)); d = ImageDraw.Draw(img); sky(d, 1.0)
    d.rectangle([0, 262, PW, PH], fill=GRASS); d.rectangle([0, 262, PW, 266], fill=(110, 220, 100))
    d.rectangle([0, 0, PW, 25], fill=(8, 10, 40)); ptx(d, 8, 13, 'LEVELUP', 15, YE, 'lm')
    ptx(d, 135, 62, 'GTA 6', 34, WH); ptx(d, 135, 114, 'SOLDI', 50, YE); ptx(d, 135, 160, 'SPARITI!', 36, RE)
    cx, cy = 135, 236
    d.rectangle([cx - 54, cy - 44, cx + 54, cy + 44], fill=(150, 160, 190), outline=(0, 0, 0), width=2); d.rectangle([cx - 46, cy - 36, cx + 46, cy + 36], fill=(100, 110, 150))
    d.ellipse([cx - 15, cy - 14, cx + 15, cy + 16], fill=YE, outline=(0, 0, 0), width=2); d.rectangle([cx - 2, cy - 6, cx + 2, cy + 8], fill=(90, 60, 10))
    for q in range(6): coin(d, 18 + q * 42, 284 + (q % 2) * 6, 3)
    ptx(d, 135, 336, 'SALVA 5.000 $', 22, GR); ptx(d, 135, 372, 'PRIMA DEL', 18, WH); ptx(d, 135, 396, 'CAPITOLO 2', 22, YE)
    ptx(d, 135, 440, 'LEVELUP', 24, YE)
    big = img.resize((W, H), Image.NEAREST); big.save(out + '.png'); big.save(out + '.jpg', quality=92)
