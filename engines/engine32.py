import math, random
from PIL import Image, ImageDraw
import engine7 as E7, engine22 as E22
from engine7 import ptx, panel, button, bmp, WH, YE, CY, RE, GR, PW, PH, W, H, FPS, tw, pf, wrap
# look "ufficio brevetti / server rack": verde petrolio + ambra + menta (diverso dai navy/giallo precedenti)
T0 = (4, 24, 30); T1 = (10, 56, 62); AM = (255, 176, 40); MT = (90, 255, 205); PAPER = (236, 232, 214); INK = (30, 36, 44); DK = (3, 14, 18)
rnd = random.Random(32)
LEDS = [(rnd.randint(8, 262), rnd.randint(34, 255), rnd.random() * 6) for _ in range(26)]
def bg(d, t):
    for k in range(9):
        c = tuple(int(T0[i] + (T1[i] - T0[i]) * k / 8) for i in range(3)); d.rectangle([0, 26 + k * 26, PW, 26 + k * 26 + 26], fill=c)
    off = int(t * 14) % 24
    for x in range(-24 + off, PW, 24): d.line([(x, 28), (x, 262)], fill=(14, 70, 76))
    for y in range(28 + off // 2, 262, 24): d.line([(0, y), (PW, y)], fill=(14, 70, 76))
    for x, y, ph in LEDS:
        if int(t * 3 + ph) % 3: d.rectangle([x, y, x + 2, y + 2], fill=MT if ph > 3 else AM)
    d.rectangle([0, 262, PW, PH], fill=(8, 30, 36)); d.rectangle([0, 262, PW, 265], fill=AM)
def doc(d, x0, y0, x1, y1, lines=True):
    d.rectangle([x0 + 3, y0 + 3, x1 + 3, y1 + 3], fill=(0, 0, 0)); d.rectangle([x0, y0, x1, y1], fill=PAPER, outline=(0, 0, 0), width=2)
    if lines:
        for yy in range(y1 - 40, y1 - 8, 8): d.rectangle([x0 + 12, yy, x1 - 12, yy + 2], fill=(170, 168, 150))
def header(d, txt): panel(d, 10, 32, 260, 62, DK, AM); ptx(d, 18, 47, txt, 9, WH, 'lm')
def stamp(d, cx, cy, w, h, txt, col, size=12):
    d.rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], outline=col, width=3); ptx(d, cx, cy, txt, size, col, sh=None)
def art(d, sc, lt, t):
    k = sc['art']
    if k == 'hook':
        ptx(d, 135, 100, 'TAKE-TWO HA REGISTRATO', 10, AM)
        doc(d, 55, 114, 215, 250); ptx(d, 135, 130, 'MARCHIO', 9, INK, sh=None); ptx(d, 135, 170, 'SIXM', 38, INK, sh=None)
        if lt > .5: stamp(d, 135, 212, 120, 22, 'DEPOSITATO', RE, 11)
        ptx(d, 135, 281, 'IL DOCUMENTO NON SPIEGA A COSA SERVE', 9, WH)
    elif k == 'date':
        ptx(d, 135, 100, 'QUANDO', 12, AM)
        for i, (x0, nm, dd) in enumerate(((28, 'REGNO UNITO', '21'), (146, 'STATI UNITI', '23'))):
            if lt > .2 + i * .5:
                d.rectangle([x0, 118, x0 + 96, 236], fill=PAPER, outline=(0, 0, 0), width=2); d.rectangle([x0, 118, x0 + 96, 142], fill=RE, outline=(0, 0, 0), width=2)
                ptx(d, x0 + 48, 130, nm, 9, WH, sh=None); ptx(d, x0 + 48, 184, dd, 40, INK, sh=None); ptx(d, x0 + 48, 220, 'DICEMBRE', 10, INK, sh=None)
        ptx(d, 135, 281, 'DEPOSITI DI TAKE-TWO INTERACTIVE', 9, WH)
    elif k == 'serv':
        ptx(d, 135, 100, 'COSA COPRE LA DOMANDA', 11, AM)
        for i, (nm, c) in enumerate((('SOFTWARE PER MOD', MT), ('SERVER DEDICATI', AM), ('CONTENUTI IN VENDITA', (255, 110, 120)), ('PUBBLICARE MOD', (150, 160, 255)))):
            y = 132 + i * 34
            if lt > i * .35:
                d.rectangle([30, y - 13, 240, y + 13], fill=(8, 36, 42), outline=c, width=2); d.rectangle([30, y - 13, 42, y + 13], fill=c); ptx(d, 140, y, nm, 11, WH, sh=None)
        ptx(d, 135, 281, 'DAI DOCUMENTI USA E UK', 9, WH)
    elif k == 'nolink':
        ptx(d, 135, 100, 'NEL DOCUMENTO', 12, AM)
        doc(d, 45, 118, 225, 236, False); ptx(d, 135, 152, 'GTA 6', 36, INK, sh=None)
        if lt > .5: d.rectangle([62, 148, 208, 155], fill=RE)
        if lt > .9: ptx(d, 135, 200, 'NON COMPARE', 14, RE, sh=None)
        ptx(d, 135, 281, 'NÉ GTA 6 NÉ FIVEM NELLE DOMANDE', 9, WH)
    elif k == 'noconf':
        ptx(d, 135, 100, 'STATO DELLA PRATICA', 11, AM)
        ptx(d, 135, 170 + math.sin(t * 4) * 3, '?', 80, MT)
        stamp(d, 135, 238, 130, 24, 'IN ESAME', AM, 13)
        ptx(d, 135, 281, 'NON ANCORA REGISTRATO', 9, WH)
    elif k == 'debate':
        ptx(d, 135, 100, 'LE IPOTESI DEI FAN', 12, AM)
        button(d, 14, 128, 128, 196, (20, 140, 120), 'È IL FIVEM\nDI GTA 6?', 11, int(lt * 1.4) % 2 == 0, lt)
        button(d, 142, 128, 256, 196, (190, 110, 20), 'SOLO IL NOME\nDA PROTEGGERE?', 9, int(lt * 1.4) % 2 == 1, lt)
        ptx(d, 135, 281, 'IPOTESI: NESSUNA CONFERMA', 9, WH)
def scene32(d, sc, lt, kick, t, sp):
    k = sc['kind']; bg(d, t)
    if k == 'bell':
        d.rectangle([40, 84, 230, 148], fill=DK, outline=YE, width=3); ptx(d, 135, 116, 'LEVELUP', 34, YE)
        button(d, 50, 186, 220, 232, RE, 'ISCRIVITI', 18, True, lt)
    else:
        header(d, 'GTA 6 · NEWS'); art(d, sc, lt, t)
    if sc.get('lines'): E22.dialog2(d, sc['lines'], lt)
E22.scene22 = scene32; E7.scene = scene32
def render(spec, out): return E7.render(spec, out)
def thumb(spec, out):
    img = Image.new('RGB', (PW, PH), T0); d = ImageDraw.Draw(img); bg(d, 0.4); d.rectangle([0, 0, PW, 25], fill=DK); ptx(d, 8, 13, 'LEVELUP', 15, YE, 'lm')
    ptx(d, 135, 52, 'GTA 6', 30, WH); doc(d, 45, 80, 225, 210, False); ptx(d, 135, 112, 'MARCHIO', 12, INK, sh=None); ptx(d, 135, 160, 'SIXM', 52, INK, sh=None)
    stamp(d, 135, 194, 130, 20, 'DEPOSITATO', RE, 11)
    ptx(d, 135, 238, 'TAKE-TWO', 20, AM); ptx(d, 135, 330, 'COSA', 30, WH); ptx(d, 135, 372, 'NASCONDE?', 30, MT); ptx(d, 135, 420, 'NESSUNA CONFERMA', 14, WH); ptx(d, 135, 456, 'LEVELUP', 24, YE)
    big = img.resize((W, H), Image.NEAREST); big.save(out + '.png'); big.save(out + '.jpg', quality=92)
