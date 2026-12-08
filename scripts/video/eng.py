import math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FD = '/usr/share/fonts/opentype/noto/'
_fc = {}
def F(sz, w='r'):
    k = (sz, w)
    if k not in _fc:
        fn = {'b': 'NotoSansCJK-Black.ttc', 'r': 'NotoSansCJK-Regular.ttc', 'm': 'NotoSansCJK-Bold.ttc'}[w]
        _fc[k] = ImageFont.truetype(FD + fn, sz, index=2)
    return _fc[k]

def cl(x): return max(0.0, min(1.0, x))
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def win(t, a, b=None, f=0.35):
    v = ease((t - a) / f)
    if b is not None: v *= 1 - ease((t - (b - f)) / f)
    return v
def lerp(c1, c2, k): return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))

NOSTART = '，。、：；！？）”%'
def wrap(s, font, maxw):
    ls = _wrap(s, font, maxw)
    if len(ls) > 1 and '\n' not in s:
        tw = font.getlength(s)
        ls2 = _wrap(s, font, min(maxw, tw / len(ls) * 1.08 + font.size))
        if len(ls2) == len(ls): return ls2
    return ls

def _wrap(s, font, maxw):
    lines, cur = [], ''
    for ch in s:
        if ch == '\n':
            lines.append(cur); cur = ''; continue
        glue = cur and (cur[-1].isdigit() or cur[-1] == ' ' or (cur[-1] + ch) in ('公斤', '公里', '个月'))
        if font.getlength(cur + ch) > maxw and cur and ch not in NOSTART and not glue:
            lines.append(cur.rstrip()); cur = ch.lstrip()
        else:
            cur += ch
    lines.append(cur)
    return lines

def text(d, xy, s, sz, col, bg, k=1, w='r', ha='m', maxw=920, lh=1.38, dy=0):
    """ha: m=center x, l=left x. xy y is vertical center of block."""
    if k <= 0.01: return
    f = F(sz, w); c = lerp(bg, col, k); ls = wrap(s, f, maxw)
    x, y = xy
    y = y + dy * (1 - k) - (len(ls) - 1) * sz * lh / 2
    for i, l in enumerate(ls):
        d.text((x, y + i * sz * lh), l, font=f, fill=c, anchor=ha + 'm')

def make_bg(top, bot):
    bg = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(bg)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp(top, bot, y / H))
    return bg

def header(d, t, P, total):
    k = win(t, 3.0)
    text(d, (90, 300), P['tag'], 40, P['acc'], P['bgc'], k, 'm', ha='l')
    text(d, (90, 362), P['name'], 34, (200, 200, 200), P['bgc'], k, 'r', ha='l')
    # progress bar
    d.rectangle([90, 250, 990, 256], fill=lerp(P['bgc'], (255, 255, 255), 0.12))
    d.rectangle([90, 250, 90 + 900 * cl(t / total), 256], fill=P['acc'])

def caption(d, t, P, items):
    for a, b, s in items:
        k = win(t, a, b)
        text(d, (540, 1500), s, 50, (245, 245, 245), P['bgc'], k, 'r', maxw=900, dy=30)

def endcard(d, t, P, a):
    k = win(t, a); k2 = win(t, a + 0.5); k3 = win(t, a + 1.0)
    text(d, (540, 700), P['q'], 66, (255, 255, 255), P['bgc'], k, 'b', maxw=860, dy=40)
    text(d, (540, 880), '评论区告诉我 ↓', 44, P['acc'], P['bgc'], k, 'm')
    text(d, (540, 1110), '资料来源', 36, (170, 170, 170), P['bgc'], k2, 'm')
    y = 1180
    for s in P['src']:
        text(d, (540, y), s, 30, (200, 200, 200), P['bgc'], k2, 'r', maxw=880); y += 58
    text(d, (540, 1560), '动物特点数据库 · bluesky-rgb.github.io/animal-traits-db', 28, (150, 150, 150), P['bgc'], k3)

def render(path, total, frame_fn, preview=None):
    if preview is not None:
        for tt in preview:
            frame_fn(tt).save(f'{path[:-4]}_{tt:05.1f}.png')
        return
    tmp = path[:-4] + '.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
           '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(frame_fn(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, path)
    else: raise SystemExit('ffmpeg failed')
