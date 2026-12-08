import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageChops, ImageFilter, ImageFont, ImageEnhance
from multiprocessing import Pool

FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
W, H, FPS = 1080, 1920, 30
GOLD = (255, 208, 0); WHT = (255, 255, 255); CYA = (90, 255, 255); MAG = (255, 80, 200); RED = (235, 25, 45)
GRN = (60, 200, 110); ORG = (255, 140, 40)
DK = (18, 4, 40, 235)
_F = {}


def F(s):
    s = max(8, int(s))
    if s not in _F:
        _F[s] = ImageFont.truetype(FONT, s)
    return _F[s]


PAL = [((38, 70, 215), (255, 215, 40)), ((205, 35, 125), (60, 235, 225)), ((20, 150, 170), (255, 120, 190)),
       ((235, 95, 35), (255, 240, 90)), ((110, 45, 200), (90, 255, 220)), ((200, 30, 60), (255, 230, 80)),
       ((30, 110, 210), (255, 130, 200)), ((15, 140, 110), (255, 220, 70))]


def mk_dots():
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); sp = 44
    for gy in range(-1, H // sp + 2):
        for gx in range(-1, W // sp + 2):
            x = gx * sp + (sp / 2 if gy % 2 else 0); y = gy * sp
            u = math.hypot(x / W, y / H * (H / W)) / 1.4
            r = 3 + 15 * min(1, u) ** 1.2
            d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return im


DOTS = mk_dots()


def bg(t, kick, base, lite):
    img = Image.new('RGB', (W, H), base)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    cx, cy = W * 0.5, H * 0.42
    n = 24; rot = t * 0.12
    for i in range(0, n, 2):
        a0 = rot + i * 2 * math.pi / n; a1 = a0 + 2 * math.pi / n
        d.polygon([(cx, cy), (cx + 2800 * math.cos(a0), cy + 2800 * math.sin(a0)), (cx + 2800 * math.cos(a1), cy + 2800 * math.sin(a1))], fill=lite + (46,))
    r = 360 * (1 + 0.04 * kick)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=lite + (40,))
    img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')
    sh = int(t * 14) % 44
    dm = ImageChops.offset(DOTS, sh, sh // 2).point(lambda v: int(v * 0.22))
    img.paste(tuple(min(255, c + 70) for c in lite), (0, 0), dm)
    ImageDraw.Draw(img).rectangle([0, 0, W - 1, H - 1], outline=(20, 5, 40), width=14)
    return img


def glow(im, rad=6, k=0.35):
    s = im.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(rad))
    return s.resize((W, H), Image.BILINEAR).point(lambda v: int(min(255, v * k)))


def wrap(txt, size, maxw):
    words = txt.split(' '); lines = []; cur = ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if F(size).getlength(test) <= maxw: cur = test
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines


def tt(rgba, neon, x, y, txt, size, fill, alpha=255, stroke=None, anchor='mm', glitch=0):
    dr = ImageDraw.Draw(rgba); f = F(size)
    sw = stroke if stroke is not None else max(3, int(size) // 12)
    dr.text((x, y), txt, font=f, fill=fill + (alpha,), anchor=anchor, stroke_width=sw, stroke_fill=(22, 0, 44, alpha))
    if glitch:
        dr.text((x - glitch, y), txt, font=f, fill=CYA + (alpha,), anchor=anchor)
        dr.text((x + glitch, y + 1), txt, font=f, fill=MAG + (alpha,), anchor=anchor)
        dr.text((x, y), txt, font=f, fill=fill + (alpha,), anchor=anchor)


class Ctx:
    def __init__(self, rgba, neon, cx, cy, S, c):
        self.rgba, self.neon, self.cx, self.cy, self.S, self.c = rgba, neon, cx, cy, S, c
        self.d = ImageDraw.Draw(rgba); self.n = ImageDraw.Draw(neon)

    def P(self, x, y): return (self.cx + x * self.S / 2, self.cy + y * self.S / 2)

    def line(self, pts, col, w=6):
        pp = [self.P(*p) for p in pts]
        self.d.line(pp, fill=col + (255,), width=w, joint='curve'); self.n.line(pp, fill=col, width=w)

    def ell(self, x0, y0, x1, y1, fill=None, outline=None, w=6):
        a, b = self.P(x0, y0), self.P(x1, y1)
        self.d.ellipse([*a, *b], fill=fill, outline=outline, width=w)
        if outline: self.n.ellipse([*a, *b], outline=outline[:3], width=w)

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=6, r=24):
        a, b = self.P(x0, y0), self.P(x1, y1)
        self.d.rounded_rectangle([*a, *b], radius=r, fill=fill, outline=outline, width=w)
        if outline: self.n.rounded_rectangle([*a, *b], radius=r, outline=outline[:3], width=w)

    def poly(self, pts, fill, outline=None):
        pp = [self.P(*p) for p in pts]
        self.d.polygon(pp, fill=fill, outline=outline)
        if outline: self.n.polygon(pp, outline=outline[:3])

    def text(self, x, y, s, size, col, **k):
        tt(self.rgba, self.neon, *self.P(x, y), s, size * self.S / 690, col, **k)

    def panel(self):
        self.rect(-1, -1, 1, 1, fill=DK, outline=self.c + (255,), w=8, r=40)


def arrow(cx, x, y, s, dirn, col):
    base = [(0, -1), (.85, 0), (.38, 0), (.38, 1), (-.38, 1), (-.38, 0), (-.85, 0)]
    a = dirn * math.pi / 2; ca, sa = math.cos(a), math.sin(a)
    pts = [(x + s * (px * ca - py * sa), y + s * (px * sa + py * ca)) for px, py in base]
    cx.poly(pts, col + (255,), (255, 255, 255, 255))


def car(cx, x, y, s, col, flip=1):
    body = [(-1, .2), (-.9, -.1), (-.4, -.1), (-.15, -.45), (.45, -.45), (.7, -.1), (1, 0), (1, .25), (-1, .25)]
    cx.poly([(x + flip * s * px, y + s * py) for px, py in body], col + (255,), (255, 255, 255, 255))
    for wx in (-.55, .55):
        cx.ell(x + flip * s * wx - s * .2, y + s * .28 - s * .2, x + flip * s * wx + s * .2, y + s * .28 + s * .2, fill=(25, 10, 50, 255), outline=(255, 255, 255, 255), w=4)


def bell(cx, x, y, s, col=GOLD):
    cx.d.pieslice([*cx.P(x - s, y - s), *cx.P(x + s, y + s)], 180, 360, fill=col + (255,))
    cx.poly([(x - s, y), (x + s, y), (x + s * 1.3, y + s * .9), (x - s * 1.3, y + s * .9)], col + (255,))
    cx.ell(x - s * .25, y + s * .9, x + s * .25, y + s * 1.4, fill=col + (255,), w=0)


def icon(name, lt, kick, cx, data, c):
    cx.panel()
    p = 1 + 0.05 * kick
    if name == 'moneybag':
        cx.ell(-.5, -.15, .5, .75, fill=GRN + (255,), outline=(255, 255, 255, 255), w=7)
        cx.poly([(-.18, -.2), (-.3, -.55), (.3, -.55), (.18, -.2)], GRN + (255,), (255, 255, 255, 255))
        cx.rect(-.3, -.62, .3, -.5, fill=GOLD + (255,), r=10)
        cx.text(0, .3, '$', 330, WHT)
        for k in range(3):
            y = .7 - k * .1
            cx.ell(.45, y - .06, .85, y + .06, fill=GOLD + (255,), outline=(255, 255, 255, 255), w=3)
        cx.rect(-.88, .35, -.5, .72, fill=RED + (255,), outline=(255, 255, 255, 255), w=5, r=12)
        cx.d.arc([*cx.P(-.8, .05), *cx.P(-.58, .45)], 180, 360, fill=(255, 255, 255, 255), width=9)
    elif name == 'progress':
        pr = min(1, lt / 2.3)
        cx.text(0, -.45, f'{int(91 * pr)}/91', 220, GOLD, glitch=3)
        cx.text(0, -.1, 'MISSIONI DELLA STORIA', 52, WHT)
        cx.rect(-.8, .15, .8, .4, fill=(15, 0, 40, 255), outline=(255, 255, 255, 255), w=5, r=20)
        cx.rect(-.8, .15, -.8 + 1.6 * pr, .4, fill=GOLD + (255,), r=20)
        for k in range(6):
            x = -.75 + k * .3
            on = pr > (k + 1) / 6
            cx.ell(x - .09, .6 - .09, x + .09, .6 + .09, fill=(GRN if on else (80, 60, 110)) + (255,), outline=(255, 255, 255, 255), w=3)
    elif name == 'cards':
        for k, (a, b) in enumerate(data):
            y0 = -.78 + k * .52
            a_ = min(1, max(0, (lt - .3 - k * .5) / .25))
            if a_ <= 0: continue
            off = (1 - a_) * .3
            cx.rect(-.9 + off, y0, .9 + off, y0 + .42, fill=(45, 30, 90, 255), outline=c + (255,), w=5, r=20)
            cx.text(-.78 + off, y0 + .12, a, 50, WHT, anchor='lm')
            cx.text(-.78 + off, y0 + .31, b, 36, GOLD, anchor='lm')
    elif name == 'phonedpad':
        cx.rect(-.85, -.8, -.15, .8, fill=(20, 12, 50, 255), outline=(255, 255, 255, 255), w=7, r=30)
        cx.rect(-.78, -.6, -.22, .5, fill=(60, 140, 255, 255) if lt % 1 > .5 else (40, 110, 220, 255), r=12)
        cx.text(-.5, -.1, 'TEL', 56, WHT)
        for k, (dx, dy) in enumerate([(0, -1), (1, 0), (0, 1), (-1, 0)]):
            on = (k == 0)
            cx.rect(.5 + dx * .32 - .14, dy * .32 - .14, .5 + dx * .32 + .14, dy * .32 + .14, fill=(GOLD if on and (lt % .8 < .5) else (90, 70, 140)) + (255,), outline=(255, 255, 255, 255), w=4, r=8)
        cx.rect(.42, -.08, .58, .08, fill=(90, 70, 140, 255), r=6)
        cx.text(.5, -.72, 'SU', 70, GOLD)
    elif name == 'r1l1':
        on = lt % .9 < .6
        cx.rect(-.85, -.1, .85, .7, fill=(40, 30, 85, 255), outline=(255, 255, 255, 255), w=7, r=80)
        for sx, lab in ((-.55, 'L1'), (.55, 'R1')):
            cx.rect(sx - .3, -.5, sx + .3, -.2, fill=(GOLD if on else (150, 110, 20)) + (255,), outline=(255, 255, 255, 255), w=6, r=22)
            cx.text(sx, -.35, lab, 76, (30, 10, 60), stroke=0)
        cx.text(0, .3, 'TIENI PREMUTI', 52, WHT)
        cx.text(0, .85, '(RB + LB su Xbox)', 36, (230, 220, 255), stroke=2)
    elif name == 'arrows':
        seq = [0, 1, 2, 3, 0, 3, 2, 1]
        cur = int(lt / 0.42)
        for k, dn in enumerate(seq):
            x = -.66 + (k % 4) * .44; y = -.3 + (k // 4) * .55
            on = k <= cur
            cx.rect(x - .19, y - .21, x + .19, y + .21, fill=(GOLD if on else (60, 40, 100)) + (255,), outline=(255, 255, 255, 255), w=5, r=16)
            arrow(cx, x, y, .12, dn, (30, 10, 60) if on else (140, 120, 190))
        cx.text(0, -.75, '$250.000', 110, GRN, glitch=3)
        cx.text(0, .78, 'sequenza del cheat', 42, WHT, stroke=3)
    elif name == 'warning':
        cx.poly([(0, -.85), (.75, .45), (-.75, .45)], GOLD + (255,), (255, 255, 255, 255))
        cx.text(0, .05, '!', 330, (40, 10, 70), stroke=0)
        cx.rect(-.3, .52, .3, .92, fill=(60, 140, 255, 255), outline=(255, 255, 255, 255), w=5, r=8)
        cx.rect(-.15, .52, .15, .66, fill=(220, 230, 255, 255), r=3)
        cx.line([(-.38, .96), (.38, .48)], RED, 14)
    elif name == 'bell':
        by = -.35 + .04 * math.sin(lt * 8)
        bell(cx, 0, by, .28)
        cx.rect(-.7, .3, .7, .75, fill=RED + (255,), outline=(255, 255, 255, 255), w=8, r=40)
        cx.text(0, .52, 'ISCRIVITI', 100, WHT, stroke=5)
    elif name == 'countdown':
        cx.rect(-.7, -.8, .7, .8, fill=(250, 245, 255, 255), outline=(255, 255, 255, 255), w=6, r=30)
        cx.rect(-.7, -.8, .7, -.4, fill=RED + (255,), outline=(255, 255, 255, 255), w=6, r=30)
        top, big, bot = data
        cx.text(0, -.6, top, 56 if len(top) > 6 else 60, WHT)
        cx.text(0, .05, big, 360 if len(str(big)) <= 2 else 250, (40, 10, 70), stroke=0)
        cx.text(0, .6, bot, 76, RED, stroke=0)
    elif name == 'trophy':
        cx.poly([(-.45, -.6), (.45, -.6), (.38, -.05), (.15, .2), (-.15, .2), (-.38, -.05)], GOLD + (255,), (255, 255, 255, 255))
        cx.d.arc([*cx.P(-.78, -.55), *cx.P(-.3, -.05)], 90, 270, fill=GOLD + (255,), width=16)
        cx.d.arc([*cx.P(.3, -.55), *cx.P(.78, -.05)], 270, 90, fill=GOLD + (255,), width=16)
        cx.rect(-.1, .2, .1, .5, fill=GOLD + (255,), r=4)
        cx.rect(-.4, .5, .4, .72, fill=(255, 160, 20, 255), outline=(255, 255, 255, 255), w=5, r=10)
        cx.text(0, -.25, '14', 170, (150, 70, 0), stroke=0)
        for k in range(4):
            a = lt * 2 + k * 1.57
            cx.text(.62 * math.cos(a), -.2 + .5 * math.sin(a), '+', 70, WHT, stroke=2)
    elif name == 'cargift':
        car(cx, 0, .05, .65, c)
        for k in range(5):
            a = (lt * .9 + k * .2) % 1
            cx.text(-.7 + k * .35, -.35 - a * .35, '*', 110, GOLD, alpha=int(255 * (1 - a)), stroke=2)
        cx.text(0, -.75, 'PREMI NOVA', 80, GOLD, glitch=3)
        cx.text(0, .72, 'auto - esplosioni - decal', 44, WHT, stroke=3)
    elif name == 'medal':
        cx.poly([(-.35, -.85), (-.1, -.85), (.2, -.2), (-.05, -.2)], (60, 140, 255, 255), (255, 255, 255, 255))
        cx.poly([(.35, -.85), (.1, -.85), (-.2, -.2), (.05, -.2)], RED + (255,), (255, 255, 255, 255))
        cx.ell(-.45, -.25, .45, .65, fill=GOLD + (255,), outline=(255, 255, 255, 255), w=8)
        cx.ell(-.33, -.13, .33, .53, outline=(200, 140, 0, 255), w=5)
        cx.text(0, .2, 'MVP', 130, (150, 70, 0), stroke=0)
    elif name == 'versus':
        car(cx, -.45, .45, .38, (60, 140, 255))
        car(cx, .45, .45, .38, RED, flip=-1)
        s = 1 + .08 * kick
        cx.text(0, -.05, '1v1', int(230 * s), GOLD, glitch=4)
        cx.text(0, -.62, 'HONOR DUEL', 66, WHT)
    elif name == 'camera':
        cx.rect(-.8, -.35, .8, .6, fill=(45, 30, 90, 255), outline=(255, 255, 255, 255), w=7, r=30)
        cx.rect(-.3, -.55, .3, -.3, fill=(45, 30, 90, 255), outline=(255, 255, 255, 255), w=6, r=12)
        a = lt * 1.5
        cx.ell(-.38, -.3, .38, .46, fill=(15, 0, 40, 255), outline=c + (255,), w=8)
        cx.ell(-.2 + .06 * math.cos(a), -.12 + .06 * math.sin(a), .2 + .06 * math.cos(a), .28 + .06 * math.sin(a), fill=(60, 140, 255, 255))
        cx.text(0, .82, 'FREE LOOK', 70, GOLD)
    elif name == 'pricetag':
        cx.poly([(-.8, -.2), (-.35, -.75), (.8, -.75), (.8, .75), (-.35, .75), (-.8, .2)], RED + (255,), (255, 255, 255, 255))
        cx.ell(-.55, -.07, -.4, .08, fill=(255, 255, 255, 255), w=0)
        s = 1 + .05 * kick
        cx.text(.1, 0, '-80%', int(190 * s), WHT, glitch=3)
        cx.text(.12, .5, 'FINO A', 50, GOLD)
    elif name == 'cases':
        cols = [(60, 140, 255), RED, GRN, GOLD, MAG]
        for k, col in enumerate(cols):
            x = -.7 + k * .35
            cx.rect(x - .15, -.7 + (k % 2) * .08, x + .15, .15 + (k % 2) * .08, fill=col + (255,), outline=(255, 255, 255, 255), w=5, r=8)
        cx.text(0, .5, '2.000+', 170, GOLD, glitch=3)
        cx.text(0, .85, 'GIOCHI IN SCONTO', 52, WHT)
    elif name == 'gamepad':
        cx.rect(-.85, -.35, .85, .55, fill=(45, 30, 90, 255), outline=(255, 255, 255, 255), w=7, r=90)
        cx.rect(-.55, .02, -.35, .18, fill=WHT + (255,), r=4); cx.rect(-.5, -.04, -.4, .24, fill=WHT + (255,), r=4)
        for (bx, by, col) in ((.45, -.05, GRN), (.6, .1, RED), (.45, .25, (60, 140, 255)), (.3, .1, MAG)):
            cx.ell(bx - .08, by - .08, bx + .08, by + .08, fill=col + (255,), outline=(255, 255, 255, 255), w=3)
        cx.text(0, -.7, 'ACCESSORI', 72, GOLD)
        cx.text(0, .85, data, 44, WHT, stroke=3)
    elif name == 'plus':
        s = 1 + .05 * kick
        cx.rect(-.5 * s, -.7 * s, .5 * s, .3 * s, fill=(30, 110, 210, 255), outline=(255, 255, 255, 255), w=8, r=40)
        cx.text(0, -.2, '+', 420, WHT)
        cx.text(0, .6, 'PS PLUS', 100, GOLD)
        cx.text(0, .9, '12 mesi', 46, WHT, stroke=3)
    elif name == 'info':
        cx.ell(-.6, -.75, .6, .45, fill=(60, 140, 255, 255), outline=(255, 255, 255, 255), w=8)
        cx.text(0, -.15, 'i', 360, WHT, stroke=0)
        cx.text(0, .75, 'PREZZI AL 18/11', 70, GOLD)
    elif name == 'prices':
        for k, (a, b, pct) in enumerate(data):
            y0 = -.8 + k * .55
            a_ = min(1, max(0, (lt - .3 - k * .5) / .25))
            if a_ <= 0: continue
            off = (1 - a_) * .3
            cx.rect(-.92 + off, y0, .92 + off, y0 + .45, fill=(45, 30, 90, 255), outline=c + (255,), w=5, r=20)
            cx.text(-.82 + off, y0 + .15, a, 38, WHT, anchor='lm')
            cx.text(-.82 + off, y0 + .34, pct, 32, GOLD, anchor='lm')
            cx.text(.84 + off, y0 + .23, b, 52, GRN, anchor='rm')


STYLES = {'w': (58, WHT), 'y': (124, GOLD), 'c': (68, CYA), 'g': (96, GRN)}


def layout(lines, maxw=960):
    out = []; y = 0
    for st, txt in lines:
        size, col = STYLES[st]
        ls = wrap(txt, size, maxw)
        while st == 'y' and (len(ls) > 2 or max(F(size).getlength(l) for l in ls) > maxw):
            size -= 6; ls = wrap(txt, size, maxw)
        for l in ls:
            lh = size * 1.14
            words = l.split(' ')
            total = sum(F(size).getlength(w) for w in words) + F(size).getlength(' ') * (len(words) - 1)
            x = W / 2 - total / 2; items = []
            for w in words:
                wl = F(size).getlength(w)
                items.append((w, x + wl / 2, size, col)); x += wl + F(size).getlength(' ')
            out.append((y + lh / 2, items)); y += lh
    return out, y


def eob(x):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


class Short:
    def __init__(self, spec):
        self.s = spec; self.sc = spec['scenes']
        self.starts = np.cumsum([0] + [x['d'] for x in self.sc])
        self.dur = float(self.starts[-1]); self.nf = int(round(self.dur * FPS))
        self.beat = 60 / spec['bpm']

    def frame(self, i):
        t = i / FPS; sp = self.s
        si = min(int(np.searchsorted(self.starts, t, side='right') - 1), len(self.sc) - 1)
        sc = self.sc[si]; lt = t - self.starts[si]
        base, lite = PAL[(si + sp.get('pal', 0)) % len(PAL)]
        kick = math.exp(-((t / self.beat) % 1) * 5)
        img = bg(t, kick, base, lite)
        rgba = Image.new('RGBA', (W, H), (0, 0, 0, 0)); neon = Image.new('RGB', (W, H), (0, 0, 0))
        d = ImageDraw.Draw(rgba)
        intro = min(1, lt / .3); ease = 1 - (1 - intro) ** 3
        # chip + badge
        cw = F(38).getlength(sp['chip']) + 70
        d.rounded_rectangle([40, 70, 40 + cw, 150], radius=40, fill=(20, 0, 40, 255), outline=GOLD + (255,), width=5)
        d.text((40 + cw / 2, 110), sp['chip'], font=F(38), fill=GOLD + (255,), anchor='mm')
        bd = sc.get('badge', sp['badge'])
        bw = F(38).getlength(bd) + 60
        d.rounded_rectangle([W - 40 - bw, 70, W - 40, 150], radius=40, fill=ORG + (255,), outline=WHT + (255,), width=5)
        d.text((W - 40 - bw / 2, 110), bd, font=F(38), fill=WHT + (255,), anchor='mm', stroke_width=2, stroke_fill=(110, 40, 0, 255))
        if si == 0 and .3 < lt < 3.4:
            d.rounded_rectangle([140, 200, 940, 285], radius=43, fill=RED + (255,), outline=WHT + (255,), width=6)
            bell(Ctx(rgba, neon, 0, 0, 2, GOLD), 0, 0, 0.001)
            tt(rgba, neon, 560, 243, 'ISCRIVITI A LEVELUP', 50, WHT)
            c0 = Ctx(rgba, neon, 235, 243, 120, GOLD); bell(c0, 0, -.1, .22)
        # icon
        ic = Ctx(rgba, neon, W // 2, 760 + int((1 - ease) * 80), 690, lite)
        icon(sc['icon'], lt, kick, ic, sc.get('data'), lite if sc['icon'] not in () else lite)
        # caption (word pop)
        lay, hgt = layout(sc['lines'])
        y0 = 1130 + (560 - hgt) / 2
        nw = sum(len(it) for _, it in lay); dt = min(.2, 2.3 / max(1, nw)); k = 0
        for ly, items in lay:
            for (w, x, size, col) in items:
                ti = .3 + k * dt; k += 1
                if lt < ti: continue
                e = min(1, (lt - ti) / .2); s = .45 + .55 * eob(e)
                tt(rgba, neon, x, y0 + ly, w, size * s, col, alpha=int(255 * min(1, (lt - ti) / .08)))
        # footer
        tt(rgba, neon, W / 2, 1738, sp['source'], 30, (235, 225, 255), stroke=3)
        tt(rgba, neon, W / 2, 1786, sp['disclaimer'], 25, (210, 195, 245), stroke=2)
        x0, x1 = 70, 1010
        d.rounded_rectangle([x0, 1852, x1, 1866], radius=7, fill=(40, 20, 70, 255))
        d.rounded_rectangle([x0, 1852, x0 + (x1 - x0) * t / self.dur, 1866], radius=7, fill=GOLD + (255,))
        img = Image.alpha_composite(img.convert('RGBA'), rgba).convert('RGB')
        img = ImageChops.add(img, glow(neon, 6, .35))
        if lt < .1: img = ImageChops.add(img, Image.new('RGB', (W, H), (int(60 * (1 - lt / .1)),) * 3))
        return img.tobytes()


_cur = [None]


def _f(i): return _cur[0].frame(i)


def render(spec, out):
    sh = Short(spec); _cur[0] = sh
    tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    with Pool(2) as pool:
        for b in pool.imap(_f, range(sh.nf), chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.rename(tmp, out)
    return sh.dur


def thumb(spec, out):
    th = spec['thumb']; base, lite = PAL[th.get('pal', 0)]
    img = bg(1.0, 0, base, lite)
    rgba = Image.new('RGBA', (W, H), (0, 0, 0, 0)); neon = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(rgba)
    # headline
    y0 = 120
    for st, txt, size, col in th['head']:
        tt(rgba, neon, W // 2, y0 + size / 2, txt, size, col, glitch=5 if size > 140 else 0)
        y0 += size * 1.02
    ic = Ctx(rgba, neon, W // 2, 1030, 900, lite)
    icon(th['icon'], th.get('t', 2.5), 0, ic, th.get('data'), lite)
    # burst badge
    pts = []
    for k in range(36):
        a = 2 * math.pi * k / 36; r = 190 if k % 2 == 0 else 155
        pts.append((860 + r * math.cos(a), 1560 + r * 0.8 * math.sin(a)))
    d.polygon(pts, fill=RED + (255,), outline=WHT + (255,)); d.line(pts + [pts[0]], fill=WHT + (255,), width=8)
    for j, wd in enumerate(th['burst']):
        tt(rgba, neon, 860, 1560 + (j - (len(th['burst']) - 1) / 2) * 62, wd, 58, (255, 245, 90))
    d.rounded_rectangle([60, 1700, 520, 1810], radius=55, fill=(20, 0, 40, 255), outline=GOLD + (255,), width=7)
    tt(rgba, neon, 290, 1755, 'LEVELUP', 74, GOLD)
    bd = th.get('badge')
    if bd:
        bw = F(46).getlength(bd) + 70
        d.rounded_rectangle([60, 1560, 60 + bw, 1650], radius=45, fill=ORG + (255,), outline=WHT + (255,), width=6)
        d.text((60 + bw / 2, 1605), bd, font=F(46), fill=WHT + (255,), anchor='mm', stroke_width=3, stroke_fill=(110, 40, 0, 255))
    o = Image.alpha_composite(img.convert('RGBA'), rgba).convert('RGB')
    o = ImageChops.add(o, glow(neon, 6, .35))
    o = ImageEnhance.Color(o).enhance(1.15); o = ImageEnhance.Contrast(o).enhance(1.06)
    o.save(out + '.png'); o.save(out + '.jpg', quality=90)
