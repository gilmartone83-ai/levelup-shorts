import math, random
from PIL import Image, ImageDraw
import engine7 as E7
from engine7 import ptx, panel, button, bmp, dialog, tw, coin, WH, YE, CY, RE, GR, NV, CAR, BELL, XMARK, CHECK, PW, PH, W, H

PINK = (255, 79, 163); TEAL = (59, 240, 224); VIO = (150, 90, 255); NIGHT1 = (22, 8, 56); NIGHT2 = (96, 28, 110)
random.seed(4)
STARS = [(random.randint(0, PW - 1), random.randint(28, 170), random.random() * 6) for _ in range(46)]
SKY = [(random.randint(0, 11), random.randint(26, 78)) for _ in range(14)]


def night(d, t):
    for k in range(9):
        c = tuple(int(NIGHT1[i] + (NIGHT2[i] - NIGHT1[i]) * k / 8) for i in range(3)); d.rectangle([0, 26 + k * 30, PW, 26 + k * 30 + 30], fill=c)
    for x, y, ph in STARS:
        if int(t * 2 + ph) % 3: d.rectangle([x, y, x + 1, y + 1], fill=WH if ph > 3 else (190, 170, 255))
    d.ellipse([196, 56, 236, 96], fill=(255, 150, 200)); d.ellipse([206, 52, 246, 92], fill=(60, 18, 90))
    # skyline
    x = 0; r = random.Random(7)
    while x < PW:
        w = r.randint(18, 34); h = r.randint(36, 96)
        d.rectangle([x, 262 - h, x + w, 264], fill=(40, 14, 84))
        for wy in range(262 - h + 6, 258, 10):
            for wx in range(x + 4, x + w - 3, 8):
                if (wx * 7 + wy * 3) % 5 < 2: d.rectangle([wx, wy, wx + 2, wy + 3], fill=PINK if (wx + wy) % 3 else TEAL)
        x += w + 2
    d.rectangle([0, 262, PW, 300], fill=(26, 8, 56)); d.rectangle([0, 262, PW, 265], fill=PINK)
    for xx in range(0, PW, 20): d.rectangle([xx, 286, xx + 9, 288], fill=(120, 60, 170))
    # palms
    for px in (14, 252):
        d.rectangle([px, 214, px + 4, 264], fill=(20, 6, 40))
        for ang in (-50, -20, 20, 50): d.line([(px + 2, 214), (px + 2 + ang * .7, 204 + abs(ang) * .35)], fill=(20, 6, 40), width=3)


def hud(d, amt0, amt, lt):
    p = min(1, lt / .9); v = amt0 + (amt - amt0) * (1 - (1 - p) ** 3)
    panel(d, 10, 32, 260, 62, (14, 6, 40), PINK)
    ptx(d, 18, 40, 'BUCKME', 9, TEAL, 'lm'); ptx(d, 252, 40, '$%s / 15.000' % ('{:,}'.format(int(v)).replace(',', '.')), 10, YE, 'rm')
    d.rectangle([18, 48, 252, 57], fill=(0, 0, 0)); d.rectangle([19, 49, 19 + int(232 * v / 15000), 56], fill=GR if v >= 15000 else YE)


def art(d, sc, lt, kick, t):
    k = sc['art']
    if k == 'coffee':
        d.rectangle([50, 150, 112, 222], fill=(250, 245, 235), outline=(0, 0, 0), width=2); d.rectangle([54, 154, 108, 176], fill=(120, 70, 40))
        d.rectangle([112, 166, 132, 204], outline=(250, 245, 235), width=5); d.rectangle([40, 222, 122, 230], fill=(200, 190, 210))
        for q in range(3):
            y = 138 - ((lt * 14 + q * 9) % 36)
            d.line([(66 + q * 16, y + 12), (62 + q * 16 + (3 if int(lt * 4 + q) % 2 else -3), y), (66 + q * 16, y - 10)], fill=(240, 240, 255), width=2)
        d.ellipse([34, 116, 70, 152], fill=YE, outline=(0, 0, 0), width=2); ptx(d, 52, 134, '$2', 14, (60, 30, 0), sh=None)
        panel(d, 144, 120, 258, 214, (40, 14, 80), YE)
        ptx(d, 201, 138, 'PREPARE FOR', 11, WH); ptx(d, 201, 154, 'VICE CITY', 15, TEAL)
        ptx(d, 201, 184, '$15.000', 22, YE if int(lt * 4) % 2 else WH)
        if lt > 1.2: d.polygon([(132, 168), (142, 168), (142, 160), (152, 172), (142, 184), (142, 176), (132, 176)], fill=YE)
    elif k == 'switch':
        cx, cy = 64, 176
        d.rectangle([cx - 8, cy - 28, cx + 8, cy + 28], fill=(70, 70, 100)); d.rectangle([cx - 28, cy - 8, cx + 28, cy + 8], fill=(70, 70, 100))
        on = int(lt * 4) % 2 == 0
        d.rectangle([cx + 10, cy - 8, cx + 28, cy + 8], fill=YE if on else (140, 120, 40))
        ptx(d, cx, cy + 44, 'DESTRA', 10, WH)
        ptx(d, 106, 176, '+', 22, WH)
        d.rounded_rectangle([122, 156, 168, 196], radius=10, fill=YE if on else (140, 120, 40), outline=(0, 0, 0), width=2); ptx(d, 145, 176, 'R1', 18, (40, 20, 60), sh=None)
        ptx(d, 145, 212, 'RB su Xbox', 10, WH)
        sw = (math.sin(t * 3) + 1) / 2
        ax = 196 + sw * 40; bx = 236 - sw * 40
        d.rectangle([ax - 12, 150, ax + 12, 174], fill=(80, 150, 255), outline=(0, 0, 0), width=2); d.rectangle([ax - 12, 174, ax + 12, 198], fill=(40, 80, 180))
        d.rectangle([bx - 12, 150, bx + 12, 174], fill=PINK, outline=(0, 0, 0), width=2); d.rectangle([bx - 12, 174, bx + 12, 198], fill=(170, 40, 100))
        ptx(d, 216, 224, 'JASON ↔ LUCIA', 10, CY)
    elif k == 'keypad':
        keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '*', '0', '#']
        seq = ['2', '0', '0', '8']; step = int(max(0, lt - .4) / .45)
        for i, kk in enumerate(keys):
            x = 24 + (i % 3) * 34; y = 112 + (i // 3) * 34
            hit = step >= 1 and any(kk == seq[j] and j < min(step, 4) and abs(lt - .4 - j * .45 - .1) < .12 for j in range(4))
            d.rectangle([x, y, x + 28, y + 28], fill=YE if hit else (60, 50, 100), outline=(0, 0, 0), width=2); ptx(d, x + 14, y + 14, kk, 14, (30, 20, 50) if hit else WH, sh=None)
        panel(d, 140, 108, 252, 138, (10, 20, 20), TEAL); shown = ''.join(seq[:min(4, step)]); ptx(d, 196, 123, shown + ('_' if len(shown) < 4 and int(lt * 4) % 2 else ''), 18, TEAL)
        opened = lt > 2.4
        d.rectangle([140, 150, 252, 238], fill=(150, 160, 190), outline=(0, 0, 0), width=2)
        d.rectangle([148, 158, 244, 230], fill=(30, 20, 50) if opened else (100, 110, 150))
        if opened:
            for q in range(3): coin(d, 160 + q * 28, 196, 3)
            ptx(d, 196, 174, '+$10.000', 14, YE)
        else: d.ellipse([184, 180, 208, 204], fill=YE, outline=(0, 0, 0), width=2)
        ptx(d, 196, 252, 'DOMANI VIA BUCKME', 10, CY)
    elif k == 'race':
        for i in range(3):
            y = 130 + i * 38; d.rectangle([14, y, 256, y + 4], fill=(120, 60, 170))
        for x in range(236, 256, 8):
            for yy in range(124, 250, 8): d.rectangle([x, yy, x + 7, yy + 7], fill=WH if ((x // 8) + (yy // 8)) % 2 else (0, 0, 0))
        for i, (col, sp) in enumerate(((YE, 1.0), (PINK, .82), (TEAL, .7))):
            x = 20 + min(1, lt / 2.4) * sp * 170; y = 132 + i * 38
            d.rectangle([x, y - 12, x + 28, y - 6], fill=col); d.ellipse([x - 2, y - 8, x + 12, y + 6], fill=(30, 30, 40)); d.ellipse([x + 18, y - 8, x + 32, y + 6], fill=(30, 30, 40))
        if lt > 2.2: ptx(d, 135, 100, '1° POSTO  +$2.500', 14, YE if int(lt * 5) % 2 else WH)
        else: ptx(d, 135, 100, 'MOTO DA CROSS', 12, WH)
    elif k == 'van':
        x = min(1, lt / 1.0); vx = -140 + x * 170
        d.rectangle([vx, 150, vx + 130, 210], fill=(110, 120, 140), outline=(0, 0, 0), width=2); d.rectangle([vx + 100, 160, vx + 134, 190], fill=(60, 130, 200))
        for wx in (vx + 18, vx + 90): d.ellipse([wx, 202, wx + 24, 226], fill=(30, 30, 40))
        if lt > 1.4:
            ex = vx - 4
            for q in range(10):
                a = q * .63 + lt * 3; d.rectangle([ex - 8 + math.cos(a) * 18, 180 + math.sin(a) * 18, ex - 4 + math.cos(a) * 18, 184 + math.sin(a) * 18], fill=YE if q % 2 else (255, 130, 40))
            for q in range(4): coin(d, ex - 30 - q * 6 + int(lt * 20) % 6, 190 + (q % 2) * 14, 2)
        ptx(d, 135, 110, 'FURGONE BLINDATO', 13, WH); ptx(d, 200, 246, '+$2.000', 20, YE)
    elif k == 'sum':
        segs = [(10000, YE, 'AFTERNOON DELIGHT', '10.000'), (2500, CY, 'THRILLBILLIES', '2.500'), (2000, PINK, 'TWIST WRIST', '2.000'), (500, GR, 'VETERAN HUNTED', '500')]
        x = 20; tot = 15000
        for i, (v, col, nm, lab) in enumerate(segs):
            vis = min(1, max(0, (lt - .2 - i * .5) / .4)); w = 230 * v / tot
            d.rectangle([x, 104, x + int(w * vis), 130], fill=col, outline=(0, 0, 0)); x += w
            y = 146 + i * 22
            if vis > 0:
                d.rectangle([20, y - 5, 30, y + 5], fill=col); ptx(d, 38, y, nm, 11, WH, 'lm'); ptx(d, 250, y, '$' + lab, 12, col, 'rm')
        if lt > 2.4: ptx(d, 135, 248, '= $15.000', 22, YE if int(lt * 5) % 2 else WH)
    elif k == 'moses':
        x = min(1, lt / 1.0); cx = -70 + x * 110
        bmp(d, cx, 140, CAR, 4, PINK); d.ellipse([cx + 8, 164, cx + 24, 180], fill=(30, 30, 40)); d.ellipse([cx + 48, 164, cx + 64, 180], fill=(30, 30, 40))
        ptx(d, 200, 138, '~$1.000', 20, YE); ptx(d, 200, 160, 'ad auto', 11, WH); ptx(d, 200, 182, 'x ~5 AUTO', 13, TEAL)
        ptx(d, 135, 118, 'MOSES · AUTO SENZA TRACCIATORE', 10, WH)
        panel(d, 30, 206, 240, 236, (60, 14, 30), RE); ptx(d, 128, 221, 'AFFITTO $900', 15, WH)
        if int(lt * 4) % 2 or lt > 2: bmp(d, 206, 213, XMARK, 2, RE)
        ptx(d, 135, 250, 'NON CONTA NEI 15.000', 11, RE)


def scene8(d, sc, lt, kick, t, sp):
    k = sc['kind']
    night(d, t)
    if k == 'hook':
        col = PINK if int(lt * 5) % 2 == 0 else YE
        ptx(d, 135, 74 - kick * 3, 'VICE CITY?', 28, col)
        ptx(d, 135, 140, '$15.000', 52, YE); ptx(d, 135, 196, 'SUBITO!', 40 - int(kick * 2), WH)
        for q in range(5): coin(d, 30 + q * 46, 236 + int(math.sin(t * 5 + q) * 4), 3)
    elif k == 'hudart':
        hud(d, sc['amt0'], sc['amt'], lt); art(d, sc, lt, kick, t)
    elif k == 'bell':
        a = math.sin(t * 9) * 3
        bmp(d, 135 - 54 + a, 60, BELL, 9, YE); d.rectangle([135 - 8 + a, 172, 135 + 8 + a, 182], fill=YE)
        button(d, 50, 214, 220, 262, RE, 'ISCRIVITI', 20, True, lt)
    if sc.get('lines'): dialog(d, sc['lines'], lt)


E7.scene = scene8


def render(spec, out): return E7.render(spec, out)


def thumb(spec, out):
    img = Image.new('RGB', (PW, PH), (12, 8, 28)); d = ImageDraw.Draw(img); night(d, 1.0)
    d.rectangle([0, 300, PW, PH], fill=(26, 8, 56)); d.rectangle([0, 300, PW, 304], fill=PINK)
    d.rectangle([0, 0, PW, 25], fill=(8, 4, 30)); ptx(d, 8, 13, 'LEVELUP', 15, YE, 'lm')
    ptx(d, 135, 56, 'GTA 6', 34, WH); ptx(d, 135, 112, '$15.000', 50, YE); ptx(d, 135, 158, 'PRESTO!', 34, PINK)
    d.rectangle([62, 190, 208, 290], fill=(150, 160, 190), outline=(0, 0, 0), width=3); d.rectangle([70, 198, 200, 282], fill=(30, 20, 50))
    ptx(d, 135, 218, 'CODICE', 13, WH); ptx(d, 135, 252, '2008', 42, TEAL)
    for q in range(6): coin(d, 18 + q * 42, 322 + (q % 2) * 6, 3)
    ptx(d, 135, 380, 'COSA FARE', 20, WH); ptx(d, 135, 408, 'AL CAPITOLO 2', 20, YE)
    ptx(d, 135, 452, 'LEVELUP', 24, YE)
    big = img.resize((W, H), Image.NEAREST); big.save(out + '.png'); big.save(out + '.jpg', quality=92)
