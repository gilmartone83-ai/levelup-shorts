import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
# Look: Miami isometrica al tramonto (viola -> rosa -> arancio), sole a strisce, palme, grattacieli isometrici
DK = (22, 6, 48); PK = (255, 70, 150); OR = (255, 170, 70); TE = (40, 210, 200); VI = (90, 40, 150)
rr = random.Random(32); WIN = [(rr.randint(0, 9), rr.randint(0, 9), rr.random()) for _ in range(60)]
def lerp(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def cube(d, cx, cy, w, z, top, left, right, ol=(10, 4, 30)):
    h = w // 2
    d.polygon([(cx - w, cy), (cx, cy + h), (cx, cy + h + z), (cx - w, cy + z)], fill=left, outline=ol)
    d.polygon([(cx + w, cy), (cx, cy + h), (cx, cy + h + z), (cx + w, cy + z)], fill=right, outline=ol)
    d.polygon([(cx, cy - h), (cx + w, cy), (cx, cy + h), (cx - w, cy)], fill=top, outline=ol)
def palm(d, x, y, s=1.0, t=0):
    sw = math.sin(t * 2 + x) * 2
    d.line([(x, y), (x + 4 * s + sw, y - 40 * s)], fill=(30, 10, 40), width=3)
    tx, ty = x + 4 * s + sw, y - 40 * s
    for a in (-2.6, -2.0, -1.2, -0.5, 0.2):
        ex = tx + math.cos(a + math.pi * 0.0) * 22 * s * (1 if a > -1.57 else -1) * 0 + math.cos(a) * 22 * s
        ey = ty + math.sin(a) * -10 * s + 6 * s
        d.polygon([(tx, ty), (ex, ey), (tx + (ex - tx) * .5, ty + (ey - ty) * .5 + 5 * s)], fill=(30, 10, 40))
def bg(d, t, ocean=True):
    for k in range(9):
        a = k / 8; c = lerp(VI, PK, a * 2) if a < .5 else lerp(PK, OR, (a - .5) * 2)
        d.rectangle([0, 26 + k * 27, PW, 26 + k * 27 + 27], fill=c)
    cx, cy, r = 135, 215, 50
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 225, 120))
    for i, yy in enumerate(range(cy - 4, cy + r, 9)):
        d.rectangle([cx - r - 2, yy, cx + r + 2, yy + 2 + i], fill=lerp(PK, OR, .5))
    if ocean:
        d.rectangle([0, 246, PW, 262], fill=TE)
        for x in range(0, PW, 20):
            xx = (x + int(t * 14)) % PW; d.rectangle([xx, 250, xx + 8, 251], fill=(180, 255, 245))
    d.rectangle([0, 262, PW, 300], fill=DK); d.rectangle([0, 262, PW, 264], fill=PK)
    for x in range(0, PW, 18): d.line([(x, 264), (x - 40 + (x - 135) // 2, 300)], fill=(70, 20, 110))
def skyline(d, t, y0=252, lit=1.0):
    spec = [(22, 40, 70), (56, 60, 110), (92, 80, 90), (178, 70, 120), (214, 50, 80), (246, 36, 60)]
    for i, (x, z, w) in enumerate(spec):
        ww = 18 + (i % 3) * 4
        top = (70, 40, 130); left = (45, 22, 95); right = (30, 14, 70)
        cube(d, x, y0 - z, ww, z, top, left, right)
        for j in range(int(z // 9)):
            if (j * 7 + i * 3 + int(t * 1.5)) % 5:
                d.rectangle([x - ww + 4, y0 - z + ww // 2 + 3 + j * 9, x - ww + 6, y0 - z + ww // 2 + 5 + j * 9], fill=(255, 220, 120))
    palm(d, 10, 262, 1.2, t); palm(d, 258, 262, 1.1, t)
def neon(d, x, y, txt, size, col, t=0, flick=False):
    on = not flick or int(t * 6) % 7 != 0
    ptx(d, x, y, txt, size, col if on else lerp(col, DK, .6), sh=DK)
def art(d, sc, lt, t):
    k = sc['art']
    if k == 'hook':
        skyline(d, t); neon(d, 135, 98, 'GTA 2.5', 46, YE, t, True); neon(d, 135, 142, 'MIAMI', 24, CY, t)
        if int(lt * 3) % 2: ptx(d, 135, 176, '?', 26, WH)
    elif k == 'who':
        panel(d, 24, 78, 246, 232, DK, PK)
        d.rectangle([40, 96, 80, 140], fill=(240, 195, 160), outline=(0, 0, 0), width=2); d.rectangle([40, 92, 80, 104], fill=(200, 200, 215)); d.rectangle([48, 114, 52, 118], fill=(0, 0, 0)); d.rectangle([68, 114, 72, 118], fill=(0, 0, 0)); d.rectangle([52, 128, 68, 130], fill=(150, 60, 60))
        d.rectangle([44, 142, 76, 164], fill=(40, 90, 150), outline=(0, 0, 0), width=2)
        ptx(d, 96, 104, 'OBBE VERMEIJ', 13, WH, 'lm'); ptx(d, 96, 124, 'EX DIRETTORE TECNICO', 9, CY, 'lm'); ptx(d, 96, 140, 'ROCKSTAR · 1995-2009', 9, YE, 'lm')
        d.rectangle([160, 168, 170, 196], fill=(60, 60, 80), outline=(0, 0, 0)); d.ellipse([156, 154, 174, 174], fill=(120, 120, 150), outline=(0, 0, 0), width=2); d.line([(165, 196), (165, 210)], fill=(60, 60, 80), width=3)
        for q in range(3):
            a = (lt * 1.2 + q * .33) % 1; d.arc([176 - a * 0, 160 - a * 12, 186 + a * 22, 182 + a * 12], -60, 60, fill=lerp(CY, DK, a), width=2)
        ptx(d, 135, 218, 'INTERVISTA · DIGITAL FOUNDRY', 9, WH)
    elif k == 'miami':
        skyline(d, t); neon(d, 135, 100, 'MIAMI', 40, PK if False else CY, t, True)
        ptx(d, 135, 140, 'DOPO GTA 2', 16, YE)
    elif k == 'timeline':
        boxes = [(14, 'GTA 2', WH), (100, 'GTA 2.5', YE), (186, 'GTA III', WH)]
        for i, (x, nm, col) in enumerate(boxes):
            show = lt > i * .45
            if not show: continue
            on = i != 1 or int(lt * 4) % 2 or lt > 1.8
            d.rectangle([x, 126, x + 70, 168], fill=DK, outline=col if on else VI, width=2); ptx(d, x + 35, 147, nm, 12 if i == 1 else 11, col, sh=None)
        for xa in (84, 172): d.polygon([(xa, 140), (xa + 12, 147), (xa, 154)], fill=PK)
        if lt > 1.3:
            d.line([(104, 128), (166, 166)], fill=RE, width=4); d.line([(166, 128), (104, 166)], fill=RE, width=4)
            ptx(d, 135, 190, 'CANCELLATO', 20, RE if int(lt * 5) % 2 else WH)
        ptx(d, 135, 96, 'LA STORIA DI GTA', 11, CY); ptx(d, 135, 232, 'GTA III È USCITO NEL 2001', 10, WH)
    elif k == 'iso':
        d.rectangle([22, 104, 118, 214], fill=DK, outline=WH, width=2); d.rectangle([48, 136, 92, 180], fill=(110, 90, 190), outline=(0, 0, 0), width=2)
        ptx(d, 70, 120, 'DALL\'ALTO', 11, WH); ptx(d, 70, 198, 'GTA 1 E 2', 10, CY)
        d.rectangle([152, 104, 248, 214], fill=DK, outline=YE, width=3); cube(d, 200, 148, 30, 30, (255, 130, 190), (190, 70, 140), (130, 40, 100))
        ptx(d, 200, 120, 'ISOMETRICA', 11, YE); ptx(d, 200, 198, 'GTA 2.5', 10, CY)
        d.polygon([(124, 150), (144, 160), (124, 170)], fill=PK)
        if lt > .8 and int(lt * 4) % 2: ptx(d, 235, 112, '!', 16, YE)
    elif k == 'studio':
        d.rectangle([18, 104, 108, 170], fill=DK, outline=RE, width=2); ptx(d, 63, 124, 'DUNDEE', 14, WH); ptx(d, 63, 146, 'STUDIO', 9, CY)
        if lt > .7: d.line([(22, 108), (104, 166)], fill=RE, width=4); d.line([(104, 108), (22, 166)], fill=RE, width=4)
        d.polygon([(114, 128), (134, 137), (114, 146)], fill=PK)
        d.rectangle([140, 104, 252, 170], fill=DK, outline=GR, width=2); ptx(d, 196, 124, 'EDIMBURGO', 13, WH); ptx(d, 196, 146, 'STAFF', 9, CY)
        if lt > 1.5:
            panel(d, 40, 190, 230, 232, (40, 14, 70), YE); ptx(d, 135, 204, 'ROCKSTAR NORTH', 15, YE); ptx(d, 135, 222, 'NASCE NEL 2001', 10, WH)
    elif k == 'proof':
        d.rectangle([60, 84, 210, 192], fill=(30, 20, 60), outline=WH, width=3); d.rectangle([68, 92, 202, 184], fill=(10, 6, 30))
        ptx(d, 135, 138, '?', 60, YE if int(lt * 3) % 2 else CY)
        d.rectangle([30, 206, 240, 236], fill=RE, outline=(0, 0, 0), width=2)
        ptx(d, 135, 221, 'MAI VISTO IN FUNZIONE', 12, WH, sh=(60, 0, 10))
def header(d, sc): panel(d, 10, 32, 260, 62, DK, PK); ptx(d, 18, 47, 'GTA 2.5 · MIAMI', 9, WH, 'lm'); ptx(d, 252, 47, 'NEWS', 9, YE, 'rm')
def scene32(d, sc, lt, kick, t, sp):
    k = sc['kind']; bg(d, t, ocean=sc.get('art') != 'timeline')
    if k == 'bell':
        skyline(d, t); neon(d, 135, 96, 'GTA 6', 30, CY, t); ptx(d, 135, 136, 'LEONIDA, ISPIRATA A MIAMI', 11, YE); button(d, 50, 226, 220, 262, RE, 'ISCRIVITI', 18, True, lt)
    else:
        if sc['art'] != 'hook': header(d, sc)
        art(d, sc, lt, t)
    if sc.get('lines'): E22.dialog2(d, sc['lines'], lt)
E22.scene22 = scene32; E7.scene = scene32
def render(spec, out): return E7.render(spec, out)
def thumb(spec, out):
    img = Image.new('RGB', (PW, PH), DK); d = ImageDraw.Draw(img); bg(d, 0.6); skyline(d, 0.6)
    d.rectangle([0, 0, PW, 25], fill=DK); ptx(d, 8, 13, 'LEVELUP', 15, YE, 'lm')
    ptx(d, 135, 72, 'GTA 2.5', 50, YE, sh=DK); ptx(d, 135, 118, 'A MIAMI', 28, CY, sh=DK)
    d.polygon([(30, 360), (240, 300), (250, 340), (40, 400)], fill=RE, outline=(0, 0, 0))
    ptx(d, 138, 352, 'MAI USCITO', 28, WH, sh=(60, 0, 10))
    ptx(d, 135, 430, 'IL GTA CANCELLATO', 14, YE); ptx(d, 135, 456, 'LEVELUP', 22, YE)
    big = img.resize((W, H), Image.NEAREST); big.save(out + '.png'); big.save(out + '.jpg', quality=92)
