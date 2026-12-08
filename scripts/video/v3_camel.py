import sys, math, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *

P = dict(tag='动物冷知识 · 03', name='单峰驼  Camelus dromedarius', acc=(245, 185, 70), bgc=(38, 26, 16),
         q='你以前也以为驼峰里是水吗？',
         src=['圣迭戈动物园野生动物联盟：Camel 资料页', 'Rangifer 期刊 1990：单峰驼对炎热和缺水的适应', 'Schmidt-Nielsen 1962：沙漠哺乳动物比较生理学'])
TOTAL = 30.0
BG = make_bg((44, 30, 18), (20, 14, 8))
TAN = (205, 155, 95)
FAT = (250, 215, 120)
WATER = (110, 190, 235)

def camel(d, k, shrink, cut):
    if k <= 0.01: return
    bg = P['bgc']; c = lambda col: lerp(bg, col, k)
    cx, cy = 500, 1040
    dark = lerp(TAN, (0, 0, 0), 0.18)
    # legs
    for lx in (cx - 190, cx - 120, cx + 130, cx + 200):
        col = dark if lx in (cx - 120, cx + 200) else TAN
        d.polygon([(lx - 22, cy + 40), (lx + 22, cy + 40), (lx + 12, cy + 300), (lx - 12, cy + 300)], fill=c(col))
    # body
    d.ellipse([cx - 270, cy - 110, cx + 270, cy + 130], fill=c(TAN))
    # neck + head
    d.polygon([(cx + 200, cy - 60), (cx + 270, cy + 20), (cx + 360, cy - 200), (cx + 310, cy - 250)], fill=c(TAN))
    d.ellipse([cx + 290, cy - 300, cx + 450, cy - 210], fill=c(TAN))
    d.ellipse([cx + 330, cy - 285, cx + 350, cy - 265], fill=c((40, 30, 20)))
    d.polygon([(cx + 310, cy - 300), (cx + 320, cy - 330), (cx + 335, cy - 298)], fill=c(TAN))
    # tail
    d.line([cx - 265, cy - 20, cx - 300, cy + 90], fill=c(dark), width=10)
    # hump
    hh = 190 * (1 - 0.55 * shrink); lean = 70 * shrink
    pts = []
    for i in range(41):
        q = i / 40
        x = cx - 170 + 320 * q
        s = math.sin(math.pi * q) ** 1.3
        pts.append((x + lean * s * s, cy - 90 - hh * s))
    d.polygon(pts + [(cx + 150, cy - 60), (cx - 170, cy - 60)], fill=c(TAN))
    if cut > 0.01:
        inner = [(x + (cx - 10 - x) * 0.12, y + 18) for x, y in pts]
        d.polygon(inner + [(cx + 130, cy - 70), (cx - 150, cy - 70)], fill=lerp(bg, lerp(TAN, FAT, cut), k))
        random.seed(5)
        for _ in range(26):
            q = random.uniform(0.15, 0.85); s = math.sin(math.pi * q) ** 1.3
            x = cx - 170 + 320 * q + lean * s * s; y = cy - 80 - random.uniform(0.1, 0.8) * hh * s
            r = random.uniform(10, 20)
            d.ellipse([x - r, y - r, x + r, y + r], outline=lerp(bg, lerp(TAN, (220, 170, 70), cut), k), width=3)
    return pts

def stamp(img, t, a):
    k = ease((t - a) / 0.25)
    if k <= 0.01: return
    sc = 1.8 - 0.8 * k
    lay = Image.new('RGBA', (420, 420), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    dd.ellipse([20, 20, 400, 400], outline=(230, 60, 50, int(255 * k)), width=18)
    dd.text((210, 205), '错', font=F(250, 'b'), fill=(230, 60, 50, int(255 * k)), anchor='mm')
    lay = lay.rotate(-14, resample=Image.BICUBIC).resize((int(420 * sc), int(420 * sc)))
    img.paste(lay, (540 - lay.width // 2, 1300 - lay.height // 2), lay)

def tank(d, t, a, k):
    if k <= 0.01: return
    bg = P['bgc']
    x0, y0, w, h = 380, 700, 320, 520
    lv = ease((t - a - 0.8) / 4.0)
    d.rectangle([x0, y0 + h * (1 - lv), x0 + w, y0 + h], fill=lerp(bg, WATER, k))
    for i in range(1, 4):
        yy = y0 + h * i / 4
        d.line([x0 + w, yy, x0 + w + 30, yy], fill=lerp(bg, (200, 200, 200), k), width=3)
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=lerp(bg, (235, 235, 235), k), width=6)
    text(d, (540, 590), f'{200 * lv:.0f} 升', 120, WATER, bg, k, 'b')
    sec = 180 * lv
    text(d, (540, 1300), f'用时 {int(sec // 60)}:{int(sec % 60):02d}', 56, (230, 230, 230), bg, k, 'm')

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); bg = P['bgc']
    header(d, t, P, TOTAL)
    kh = win(t, 0.1, 3.4)
    text(d, (540, 800), '驼峰里', 130, (255, 255, 255), bg, kh, 'b', dy=40)
    text(d, (540, 980), '装的是水？', 130, (255, 255, 255), bg, win(t, 0.5, 3.4), 'b', dy=40)
    if t < 3.4: stamp(img, t, 1.8); d = ImageDraw.Draw(img)
    kc = win(t, 3.3, 13.6)
    shrink = ease((t - 9.6) / 2.4)
    cut = ease((t - 4.4) / 1.2)
    camel(d, kc, shrink, cut)
    text(d, (540, 560), '是脂肪', 120, P['acc'], bg, win(t, 3.6, 9.4), 'b')
    text(d, (540, 690), '最多约 36 公斤', 60, (240, 230, 210), bg, win(t, 4.6, 9.4), 'm')
    text(d, (540, 560), '饿了就“吃”驼峰', 100, P['acc'], bg, win(t, 9.4, 13.6), 'b')
    # water: days then tank
    text(d, (540, 760), '10–15 天', 150, WATER, bg, win(t, 13.6, 16.8), 'b', dy=30)
    text(d, (540, 920), '不喝水', 80, (255, 255, 255), bg, win(t, 13.9, 16.8), 'b')
    text(d, (540, 1050), '（气温 30–35°C 时）', 44, (200, 200, 200), bg, win(t, 14.2, 16.8), 'r')
    tank(d, t, 16.8, win(t, 16.8, 22.2))
    # human
    kh2 = win(t, 22.2, 25.8)
    text(d, (540, 760), '换成人：', 70, (255, 255, 255), bg, kh2, 'b')
    text(d, (540, 930), '失水约 18%', 120, (255, 110, 100), bg, win(t, 22.6, 25.8), 'b')
    text(d, (540, 1080), '（按体重计）就会致命', 52, (220, 220, 220), bg, win(t, 22.9, 25.8), 'r')
    caption(d, t, P, [
        (3.6, 9.4, '驼峰里存的是脂肪，最多约 36 公斤。\n别的哺乳动物脂肪分布全身，\n骆驼把它集中在背上'),
        (9.4, 13.6, '食物不够时，骆驼分解驼峰里的脂肪，驼峰会变软、倒向一边'),
        (13.6, 16.8, '真正的耐渴本事在别处：肾脏会减少水分流失'),
        (16.8, 22.2, '等到有水喝，它能在 3 分钟内喝下约 200 升'),
        (22.2, 25.8, '相比之下，人在高温下靠大量出汗散热，失水很快'),
    ])
    endcard(d, t, P, 25.8)
    return img

if __name__ == '__main__':
    pv = [float(x) for x in sys.argv[1:]] or None
    render('trials/videos/03_单峰驼.mp4', TOTAL, frame, pv)
