import sys, math, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *

P = dict(tag='动物冷知识 · 01', name='林蛙  Lithobates sylvaticus', acc=(140, 210, 255), bgc=(14, 26, 44),
         q='还有哪种动物的“超能力”让你想不通？',
         src=['Larson 等 2014，《实验生物学杂志》217:2193', '美国国家公园管理局：Wood frog – Biological miracle', 'Costanzo 2013 研究（《Lab Animal》评述）'])
TOTAL = 31.0
BG = make_bg((14, 26, 44), (8, 14, 26))
random.seed(3)
CRY = [(random.uniform(-230, 230), random.uniform(-260, 200), random.uniform(10, 26), random.random()) for _ in range(46)]

BROWN, ICE = (156, 112, 72), (196, 228, 250)

def frog(d, cx, cy, fz, k):
    if k <= 0.01: return
    bg = P['bgc']
    base = lerp(BROWN, ICE, fz)
    c = lambda col: lerp(bg, col, k)
    # back legs
    d.ellipse([cx - 300, cy + 40, cx - 110, cy + 200], fill=c(lerp(base, (0, 0, 0), 0.15)))
    d.ellipse([cx + 110, cy + 40, cx + 300, cy + 200], fill=c(lerp(base, (0, 0, 0), 0.15)))
    # body + head
    d.ellipse([cx - 250, cy - 120, cx + 250, cy + 190], fill=c(base))
    d.ellipse([cx - 180, cy - 260, cx + 180, cy - 20], fill=c(base))
    # dark mask band (wood frog)
    d.ellipse([cx - 175, cy - 200, cx - 60, cy - 120], fill=c(lerp(base, (40, 25, 15), 0.6 * (1 - fz))))
    d.ellipse([cx + 60, cy - 200, cx + 175, cy - 120], fill=c(lerp(base, (40, 25, 15), 0.6 * (1 - fz))))
    # eyes
    for s in (-1, 1):
        ex = cx + s * 110
        d.ellipse([ex - 55, cy - 300, ex + 55, cy - 190], fill=c(lerp(base, (255, 255, 255), 0.2)))
        d.ellipse([ex - 28, cy - 272, ex + 28, cy - 216], fill=c(lerp((20, 20, 20), ICE, fz * 0.6)))
    # front feet
    d.ellipse([cx - 170, cy + 150, cx - 70, cy + 210], fill=c(base))
    d.ellipse([cx + 70, cy + 150, cx + 170, cy + 210], fill=c(base))
    # ice crystals
    n = int(len(CRY) * fz)
    for x, y, r, rot in CRY[:n]:
        col = c((255, 255, 255))
        for j in range(3):
            a = rot * math.pi + j * math.pi / 3
            dx, dy = r * math.cos(a), r * math.sin(a)
            d.line([cx + x - dx, cy + y - dy, cx + x + dx, cy + y + dy], fill=col, width=3)
    if fz > 0.05:
        d.ellipse([cx - 320, cy - 330, cx + 320, cy + 240], outline=c(lerp(bg, ICE, fz)), width=5)

def ecg(d, t, y, amp, k):
    if k <= 0.01: return
    bg = P['bgc']
    text(d, (140, y - 110), '心跳', 34, (180, 180, 180), bg, k, 'm', ha='l')
    pts = []
    for x in range(140, 941, 4):
        p = ((x - 140) / 800 * 3 - t * 1.1) % 1
        if p < 0.04: v = p / 0.04
        elif p < 0.08: v = 1 - 2.2 * (p - 0.04) / 0.04
        elif p < 0.12: v = -1.2 + 1.2 * (p - 0.08) / 0.04
        elif 0.3 < p < 0.42: v = 0.25 * math.sin((p - 0.3) / 0.12 * math.pi)
        else: v = 0
        pts.append((x, y - amp * v * 90))
    d.line(pts, fill=lerp(bg, (255, 110, 110) if amp > 0.05 else (150, 150, 150), k), width=6)

def glucose(d, t, a, k):
    if k <= 0.01: return
    bg = P['bgc']
    cx, cy = 540, 900
    cells = [(cx + 360 * math.cos(q), cy + 330 * math.sin(q)) for q in [i * math.pi / 3 + math.pi / 6 for i in range(6)]]
    fill = ease((t - a - 1.2) / 3)
    for (x, y) in cells:
        d.ellipse([x - 78, y - 78, x + 78, y + 78], fill=lerp(bg, lerp(bg, (255, 205, 90), 0.35 * fill), k), outline=lerp(bg, (220, 220, 220), k), width=4)
    text(d, (cells[1][0], cells[1][1] + 120), '细胞', 34, (200, 200, 200), bg, k, 'r')
    random.seed(7)
    for i in range(48):
        tx, ty = cells[i % 6]; off = random.random() * 1.6
        u = ((t - a - off) % 1.6) / 1.6 if t - a > off else 0
        if u <= 0: continue
        x = cx + (tx - cx) * u; y = cy + (ty - cy) * u
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=lerp(bg, (255, 210, 90), k))
    d.ellipse([cx - 150, cy - 90, cx + 150, cy + 90], fill=lerp(bg, (150, 60, 50), k))
    text(d, (cx, cy), '肝脏', 44, (255, 255, 255), (150, 60, 50), k, 'm')
    d.ellipse([140, 600, 164, 624], fill=lerp(bg, (255, 210, 90), k))
    text(d, (180, 612), '葡萄糖', 34, (255, 210, 90), bg, k, 'm', ha='l')

def human(d, t, a, k):
    if k <= 0.01: return
    bg = P['bgc']
    text(d, (540, 640), '换成人呢？', 84, (255, 255, 255), bg, k, 'b', dy=30)
    k2 = win(t, a + 0.6)
    cx, cy = 540, 980
    d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], fill=lerp(bg, (210, 90, 90), k2 * 0.8))
    text(d, (cx, cy), '细胞', 44, (255, 255, 255), lerp(bg, (210, 90, 90), 0.8), k2, 'm')
    k3 = win(t, a + 1.2)
    for ang in (20, 75, 140, 200, 250, 320):
        r = math.radians(ang)
        x1, y1 = cx + 110 * math.cos(r), cy + 110 * math.sin(r)
        x2, y2 = cx + 240 * math.cos(r), cy + 240 * math.sin(r)
        px, py = -math.sin(r) * 18, math.cos(r) * 18
        d.polygon([(x1, y1), (x2 + px, y2 + py), (x2 - px, y2 - py)], fill=lerp(bg, ICE, k3))

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); bg = P['bgc']
    header(d, t, P, TOTAL)
    # hook
    kh = win(t, 0.1, 3.2)
    text(d, (540, 760), '这只蛙', 120, (255, 255, 255), bg, kh, 'b', dy=40)
    text(d, (540, 930), '冬天会把自己', 100, (255, 255, 255), bg, win(t, 0.5, 3.2), 'b', dy=40)
    text(d, (540, 1090), '冻成冰块', 130, P['acc'], bg, win(t, 1.0, 3.2), 'b', dy=40)
    # frog: 3-14.2 frozen ; 23.4-27.6 thaw
    kf = max(win(t, 3.1, 14.2), win(t, 23.4, 27.8))
    if t < 18: fz = ease((t - 3.8) / 4.5)
    else: fz = 1 - ease((t - 24.2) / 2.2)
    frog(d, 540, 960, fz, kf)
    k23 = win(t, 4.2, 9.0)
    text(d, (540, 560), '2/3', 150, P['acc'], bg, k23, 'b')
    # ECG
    amp = (1 - ease((t - 9.6) / 1.6)) if t < 18 else ease((t - 25.0) / 1.2)
    ecg(d, t, 1300, amp, max(win(t, 9.0, 14.2), win(t, 24.4, 27.8)))
    text(d, (540, 560), '最长约 7 个月', 96, P['acc'], bg, win(t, 11.0, 14.2), 'b')
    glucose(d, t, 14.2, win(t, 14.2, 19.4))
    human(d, t, 19.4, win(t, 19.4, 23.4))
    text(d, (540, 560), '春天，解冻', 96, (150, 230, 150), bg, win(t, 24.0, 27.8), 'b')
    caption(d, t, P, [
        (3.6, 9.0, '入冬后，它身体里最多约三分之二的水会结成冰'),
        (9.0, 14.2, '心跳、呼吸全部停止。在阿拉斯加，最长能这样冻上约 7 个月'),
        (14.2, 19.4, '秘诀是糖：结冰前，肝脏大量产生葡萄糖送进全身细胞，防止细胞内部结冰和脱水'),
        (19.4, 23.4, '人体组织一旦结冰，冰晶会刺破血管和细胞，造成冻伤坏死'),
        (23.4, 27.8, '可林蛙一解冻，心跳重新开始，又活了过来'),
    ])
    endcard(d, t, P, 27.8)
    return img

if __name__ == '__main__':
    pv = [float(x) for x in sys.argv[1:]] or None
    render('trials/videos/01_林蛙.mp4', TOTAL, frame, pv)
