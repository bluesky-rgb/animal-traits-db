import sys, math, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *

P = dict(tag='动物冷知识 · 02', name='雀尾螳螂虾  Odontodactylus scyllarus', acc=(255, 128, 92), bgc=(26, 14, 38),
         q='你还想看哪种动物的“超能力”？',
         src=['Patek, Korff & Caldwell 2004，《自然》428:819', 'Patek & Caldwell 2005，《实验生物学杂志》208:3655', 'Weaver 等 2012，《科学》336:1275'])
TOTAL = 30.0
BG = make_bg((26, 14, 38), (12, 8, 22))
TEAL = (70, 220, 190)
GREEN = (70, 175, 120)

def shrimp(d, t, k, cycle_start):
    """side view facing left; returns club position, strike phase info"""
    if k <= 0.01: return
    bg = P['bgc']; c = lambda col: lerp(bg, col, k)
    cx, cy = 600, 980
    # tail fan
    d.polygon([(cx + 330, cy - 10), (cx + 430, cy - 80), (cx + 450, cy + 70)], fill=c((240, 120, 70)))
    # segments
    for i in range(6):
        x = cx + 40 + i * 52; r = 78 - i * 5
        d.ellipse([x - 40, cy - r, x + 40, cy + r], fill=c(lerp(GREEN, (40, 120, 90), (i % 2) * 0.4)), outline=c((240, 120, 70)), width=3)
    # legs
    for i in range(5):
        x = cx + 40 + i * 50
        d.line([x, cy + 60, x - 20, cy + 130], fill=c((240, 120, 70)), width=7)
    # head
    d.ellipse([cx - 90, cy - 70, cx + 60, cy + 70], fill=c((60, 150, 200)))
    # eye stalks
    for dx, col in ((-40, TEAL), (-10, (200, 120, 230))):
        d.line([cx + dx, cy - 50, cx + dx - 30, cy - 150], fill=c((60, 150, 200)), width=10)
        d.ellipse([cx + dx - 62, cy - 190, cx + dx + 2, cy - 130], fill=c(col))
    # antenna scale
    d.ellipse([cx - 170, cy - 130, cx - 70, cy - 90], fill=c((240, 120, 70)))
    # raptorial arm
    u = (t - cycle_start) % 3.0 if t >= cycle_start else 0
    cocked, struck = math.radians(-70), math.radians(180)
    if u < 1.6: th = cocked + 0.05 * math.sin(u * 6)
    elif u < 1.72: th = cocked + (struck - cocked) * ease((u - 1.6) / 0.12)
    elif u < 2.4: th = struck
    else: th = struck + (cocked - struck) * ease((u - 2.4) / 0.6)
    px, py = cx - 60, cy + 40
    L = 190
    if 1.6 <= u < 1.75:
        for g in range(1, 4):
            tg = cocked + (th - cocked) * g / 4
            gx, gy = px + L * math.cos(tg), py + L * math.sin(tg)
            d.line([px, py, gx, gy], fill=lerp(bg, (240, 120, 70), 0.3 * k), width=26)
    hx, hy = px + L * math.cos(th), py + L * math.sin(th)
    d.line([px, py, hx, hy], fill=c((240, 120, 70)), width=28)
    d.ellipse([hx - 42, hy - 42, hx + 42, hy + 42], fill=c((235, 80, 70)))
    return u

def snail(d, k, cracked):
    if k <= 0.01: return
    bg = P['bgc']; c = lambda col: lerp(bg, col, k)
    x, y = 300, 1020
    d.ellipse([x - 95, y - 95, x + 95, y + 95], fill=c((215, 190, 150)))
    pts = [(x + (8 + a * 11) * math.cos(a), y + (8 + a * 11) * math.sin(a)) for a in [i * 0.2 for i in range(40)]]
    d.line(pts, fill=c((150, 120, 90)), width=6)
    if cracked > 0:
        cc = c((40, 20, 30))
        d.line([(x + 40, y - 60), (x + 10, y - 20), (x + 30, y + 10), (x - 10, y + 60)][:2 + int(cracked * 2)], fill=cc, width=6)

def bubble(d, t, u, k):
    if k <= 0.01 or u is None: return
    bg = P['bgc']; bx, by = 345, 1020
    if 1.72 <= u < 2.0:
        r = 80 * ease((u - 1.72) / 0.18)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=lerp(bg, (200, 240, 255), k), width=6)
        d.ellipse([bx - r * 0.5, by - r * 0.7, bx - r * 0.1, by - r * 0.3], fill=lerp(bg, (220, 250, 255), 0.6 * k))
    elif 2.0 <= u < 2.12:
        r = 80 * (1 - (u - 2.0) / 0.12)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=lerp(bg, (200, 240, 255), k), width=6)
    elif 2.12 <= u < 2.5:
        q = (u - 2.12) / 0.38; r = 40 + 200 * q
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=lerp(bg, (255, 250, 200), k * (1 - q)), width=10)
    if 1.72 <= u < 2.6:
        text(d, (bx, by - 230), '第一击' if u < 2.05 else '第二击：气泡崩塌', 46, (255, 240, 200), bg, k, 'b')

PLY = None
def plywood(d, t, a, k):
    global PLY
    if k <= 0.01: return
    bg = P['bgc']
    x0, y0, w, h = 190, 640, 700, 62
    for i in range(9):
        ang = math.radians(i * 22.5)
        y = y0 + i * (h + 10)
        d.rectangle([x0, y, x0 + w, y + h], fill=lerp(bg, (70, 50, 90), k))
        col = lerp(bg, (200, 170, 240), k)
        for s in range(-30, 30):
            ox = x0 + w / 2 + s * 26
            dx, dy = math.cos(ang) * 400, math.sin(ang) * 400
            # clip line to rect by sampling
            pts = []
            for j in range(-20, 21):
                px, py = ox + dx * j / 20, y + h / 2 + dy * j / 20
                if x0 <= px <= x0 + w and y <= py <= y + h: pts.append((px, py))
            if len(pts) > 1: d.line([pts[0], pts[-1]], fill=col, width=2)
    # crack path
    prog = ease((t - a - 1.0) / 3.5)
    path = [(540, y0 - 40)]
    x = 540
    for i in range(9):
        y = y0 + i * (h + 10)
        x += (60 if i % 2 == 0 else -60) * (1 - i / 12)
        path.append((x, y + h * 0.5))
    n = 1 + prog * (len(path) - 1)
    seg = path[:int(n) + 1]
    if int(n) < len(path) - 1:
        f = n - int(n); p0, p1 = path[int(n)], path[int(n) + 1]
        seg = path[:int(n) + 1] + [(p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f)]
    if len(seg) > 1: d.line(seg, fill=lerp(bg, (255, 90, 90), k), width=8)
    text(d, (540, 570), '内部纤维层层旋转排列', 44, (230, 210, 255), bg, k, 'm')
    text(d, (540, 1340), '裂纹被迫拐弯，打不穿', 44, (255, 140, 140), bg, win(t, a + 3.0), 'm')

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); bg = P['bgc']
    header(d, t, P, TOTAL)
    text(d, (540, 760), '这一拳', 120, (255, 255, 255), bg, win(t, 0.1, 3.2), 'b', dy=40)
    text(d, (540, 930), '快到把海水', 100, (255, 255, 255), bg, win(t, 0.5, 3.2), 'b', dy=40)
    text(d, (540, 1090), '打出气泡', 130, P['acc'], bg, win(t, 1.0, 3.2), 'b', dy=40)
    ks = win(t, 3.1, 14.2)
    u = shrimp(d, t, ks, 8.0) if ks > 0.01 else None
    snail(d, win(t, 8.0, 14.2), 1 if (t > 9.72) else 0)
    if t >= 8.0 and ks > 0.01: bubble(d, t, u, ks)
    # speed counter
    kv = win(t, 3.6, 8.0)
    v = 23 * ease((t - 3.8) / 2.0)
    text(d, (540, 560), f'{v:.0f} 米/秒', 130, P['acc'], bg, kv, 'b')
    text(d, (540, 690), '≈ 83 公里/小时', 56, (230, 230, 230), bg, win(t, 5.8, 8.0), 'm')
    text(d, (540, 560), '一拳 = 两击', 110, P['acc'], bg, win(t, 8.3, 14.2), 'b')
    # comparison
    kc = win(t, 14.2, 18.6)
    text(d, (540, 760), '拳击手', 70, (255, 255, 255), bg, kc, 'b')
    text(d, (540, 850), '在空气里出拳', 52, (200, 200, 200), bg, kc, 'r')
    text(d, (540, 1010), '螳螂虾', 70, P['acc'], bg, win(t, 14.8, 18.6), 'b')
    text(d, (540, 1100), '在阻力大得多的水里出拳', 52, (200, 200, 200), bg, win(t, 14.8, 18.6), 'r')
    plywood(d, t, 18.6, win(t, 18.6, 25.6))
    caption(d, t, P, [
        (3.6, 8.0, '它的前肢末端像一把锤子，出拳速度可达每秒 23 米，属于动物界最快的肢体动作'),
        (8.0, 14.2, '出拳太快，周围的水被打出气泡；气泡随即崩塌，再给猎物来一下'),
        (14.2, 18.6, '而且它是在水里出拳，阻力比空气大得多'),
        (18.6, 25.6, '这只“拳头”反复猛击上万次也不碎，这种结构启发了防弹材料的设计'),
    ])
    endcard(d, t, P, 25.6)
    return img

if __name__ == '__main__':
    pv = [float(x) for x in sys.argv[1:]] or None
    render('trials/videos/02_螳螂虾.mp4', TOTAL, frame, pv)
