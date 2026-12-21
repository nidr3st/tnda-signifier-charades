import sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
from pose import figure, cast, POSES

ROOT = '/mnt/project-files/art-v8/avatar-kit-v8'
W, H = 1600, 900
C = dict(sky1='#ffc59a', sky2='#ffdcb6', sky3='#ffeccd', far1='#c9e8e0', far2='#a3d8cf', coral='#ff6b8e', cream='#f6efdc', teal='#12a99b', yellow='#ffd23f', orange='#ff9a3c',
         navy='#1b2a5a', deepteal='#0b6a6e', road='#7d8aa0', curb='#5d6a82', walk='#e3d3b4', leaf1='#0b6a6e', leaf2='#128a72', leaf3='#58b06f')

def wavy(x0, x1, y, amp, wl, seed, bottom=H + 40, step=24):
    r = random.Random(seed); ph = r.uniform(0, 6.28); pts = []
    for x in range(x0, x1 + 1, step): pts.append((x, y + math.sin(x / wl + ph) * amp + math.sin(x / (wl * 0.43) + ph * 2) * amp * 0.35))
    return pts + [(x1, bottom), (x0, bottom)]

def scalloped(x0, x1, y0, y1, n):
    w = (x1 - x0) / n; pts = [(x0, y0), (x1, y0)]
    for i in range(n, 0, -1):
        cx = x0 + (i - 0.5) * w
        for k in range(0, 9):
            a = math.pi * (1 - k / 8)
            pts.append((cx + (w / 2) * math.cos(a), y1 - 12 + 12 * math.sin(a) * -1 * -1))
    return pts

def capsule_wave(cx, y, h, r):
    pts = []
    for i in range(0, 11): pts.append((cx + math.sin(i / 10 * 6.28 * 1.2) * 7 - r / 2, y - i * h / 10))
    for i in range(10, -1, -1): pts.append((cx + math.sin(i / 10 * 6.28 * 1.2) * 7 + r / 2, y - i * h / 10))
    return pts

def awning(cv, x0, x1, y, h, c1, c2, seed):
    n = max(4, int((x1 - x0) / 26)); w = (x1 - x0) / n
    # 條紋布：每一條各自一張紙，下緣圓弧
    for i in range(n):
        xa, xb = x0 + i * w, x0 + (i + 1) * w
        poly = [(xa, y), (xb, y), (xb, y + h)] + [((xa + xb) / 2 + (w / 2) * math.cos(math.radians(a)), y + h + 8 * math.sin(math.radians(a))) for a in range(0, 181, 30)] + [(xa, y + h)]
        sheet(cv, [poly], c1 if i % 2 == 0 else c2, elev=3, seed=seed + i, shadow=0.6)

def haze(c, t=0.28):
    a = hexc(c); b = hexc('#f1e6d2'); return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))

def shop(cv, x0, x1, ytop, ybase, color, seed, label, open_=False, aw=None, win=True):
    color = haze(color)
    w = x1 - x0
    wins = []
    if win:
        for wx in (x0 + w * 0.12, x0 + w * 0.56):
            wins.append(rrect_pts(wx, ytop + 28, wx + w * 0.32, ytop + 104, 6, 3))
        for p in wins: sheet(cv, [p], '#3b4b7e', elev=0.5, shadow=0, rim=False, seed=seed + 40)
    body = cut_poly([(x0, ytop), (x1, ytop), (x1, ybase), (x0, ybase)], amp=1.0, step=44, seed=seed, corner=1.8)
    sheet(cv, [body], color, elev=9, holes=wins, seed=seed, shadow=0.9)
    # 窗內的反光小紙片＆窗台
    for p in wins:
        x = min(q[0] for q in p); y = max(q[1] for q in p)
        sheet(cv, [[(x - 5, y - 2), (x + w * 0.32 + 5, y - 2), (x + w * 0.32 + 5, y + 8), (x - 5, y + 8)]], C['cream'], elev=3, seed=seed + 8, shadow=0.7)
    # 招牌
    sx0, sx1 = x0 + w * 0.12, x1 - w * 0.12; sy = ytop + 154
    sheet(cv, [rrect_pts(sx0, sy - 40, sx1, sy - 4, 4, 2)], C['cream'], elev=4, seed=seed + 5, shadow=0.8)
    textline(cv, ((sx0 + sx1) / 2, sy - 22), label, 28, C['navy'], 'mm')
    # 店門／鐵捲門
    dy0 = ytop + 198
    if open_:
        sheet(cv, [[(x0 + w * 0.1, dy0), (x1 - w * 0.1, dy0), (x1 - w * 0.1, ybase), (x0 + w * 0.1, ybase)]], '#5a3b2e', elev=0.5, shadow=0, rim=False, seed=seed + 2)
        sheet(cv, [[(x0 + w * 0.1, dy0 + 6), (x1 - w * 0.1, dy0 + 6), (x1 - w * 0.1, ybase - 44), (x0 + w * 0.1, ybase - 44)]], '#ffcf8a', elev=1, shadow=0.3, rim=False, seed=seed + 3)
        sheet(cv, [[(x0 + w * 0.05, ybase - 70), (x1 - w * 0.05, ybase - 70), (x1 - w * 0.05, ybase), (x0 + w * 0.05, ybase)]], '#c49a64', elev=6, seed=seed + 4)   # 櫃檯
        for k in range(2):   # 蒸籠
            bx = x0 + w * (0.28 + 0.34 * k)
            for j in range(3): sheet(cv, [rrect_pts(bx - 34, ybase - 112 - j * 18, bx + 34, ybase - 96 - j * 18, 5, 2)], '#d9b27a' if j % 2 else '#e8c892', elev=3, seed=seed + 20 + j + k * 3, shadow=0.6)
            for t in range(2): sheet(cv, [capsule_wave(bx - 10 + 20 * t, ybase - 150, 46, 9 + t * 2)], '#ffffff', elev=2, seed=seed + 30 + t, shadow=0.3, mott=0.0)
    else:
        def lines(img, m):
            d = ImageDraw.Draw(img); Wd, Hd = img.size
            for y in range(6, Hd, 14): d.line([(0, y), (Wd, y)], fill=(0, 0, 0, 0) if False else tuple(int(c * 0.82) for c in img.getpixel((5, 5))), width=2)
            return img
        sheet(cv, [[(x0 + w * 0.1, dy0), (x1 - w * 0.1, dy0), (x1 - w * 0.1, ybase), (x0 + w * 0.1, ybase)]], '#d9d2c0', elev=3, seed=seed + 6, pattern=lines, shadow=0.7)
    if aw: awning(cv, x0 + 6, x1 - 6, ytop + 160, 26, aw[0], aw[1], seed + 70)

def build(out, avatar=True, v=1):
    cv = paper(W, H, C['sky1'], 11, mott=0.02)
    sheet(cv, [wavy(-20, W + 20, 210, 22, 160, 1)], C['sky2'], elev=3, seed=2, shadow=0.35)
    sheet(cv, [wavy(-20, W + 20, 360, 18, 120, 2)], C['sky3'], elev=3, seed=3, shadow=0.35)
    for r, c, e in ((190, '#ffd7a0', 2), (132, '#ffbd7a', 3), (74, '#ff8f5c', 4)):
        sheet(cv, [ellipse_pts(300, 300, r, r, n=72, wob=0.003, seed=r)], c, elev=e, seed=r, shadow=0.35, mott=0.01)
    for (cx, cy, s) in ((760, 110, 1.0), (1180, 70, 0.7), (1440, 180, 0.9)):
        for dx, dy, rx, ry in ((0, 0, 90, 34), (-60, 14, 60, 26), (64, 12, 66, 28)): sheet(cv, [ellipse_pts(cx + dx * s, cy + dy * s, rx * s, ry * s, n=40, wob=0.02, seed=int(cx + dx))], '#fff6e6', elev=3, seed=int(cx) + dx, shadow=0.35, mott=0.01)
    # 遠景（大氣感：更淡）
    far = [(-20, 470), (60, 470), (60, 430), (130, 430), (130, 380), (190, 380), (190, 440), (250, 440), (250, 410), (330, 410), (330, 470), (-20, 470)]
    sheet(cv, [wavy(-20, W + 20, 470, 0, 100, 5, bottom=H)], C['far1'], elev=2, seed=5, shadow=0.3)
    blocks = [(40, 90, 380), (150, 70, 330), (250, 100, 400), (380, 80, 350), (480, 90, 300), (780, 100, 360), (900, 80, 320), (1000, 90, 390), (1110, 100, 340), (1230, 80, 300), (1330, 110, 370), (1470, 90, 330)]
    for i, (x, w, top) in enumerate(blocks): sheet(cv, [cut_poly([(x, top + 40), (x + w, top + 40), (x + w, 600), (x, 600)], 1, 40, i, 1.5)], C['far2'], elev=3, seed=20 + i, shadow=0.4)
    # 85 大樓（簡化的 Y 形塔）
    tx = 1180
    sheet(cv, [[(tx - 28, 140), (tx - 18, 140), (tx + 2, 290), (tx + 6, 290), (tx + 26, 140), (tx + 36, 140), (tx + 14, 300), (tx + 18, 330), (tx + 52, 350), (tx + 44, 400), (tx + 20, 410), (tx + 24, 620), (tx - 18, 620), (tx - 14, 410), (tx - 40, 400), (tx - 46, 350), (tx - 12, 330), (tx - 8, 300)]], '#7cc7bd', elev=5, seed=33, shadow=0.45)
    # 店面
    yb = 760
    shop(cv, 40, 330, 400, yb, C['coral'], 41, '早餐', open_=True, aw=(C['cream'], C['teal']))
    shop(cv, 345, 600, 440, yb, C['cream'], 51, '豆漿', aw=None)
    shop(cv, 615, 910, 390, yb, C['yellow'], 61, '蛋餅', open_=True, aw=(C['coral'], C['cream']))
    shop(cv, 925, 1190, 430, yb, C['teal'], 71, '便利')
    shop(cv, 1205, 1560, 400, yb, C['orange'], 81, '麵店', aw=(C['teal'], C['cream']))
    # 人行道／馬路
    sheet(cv, [[(-20, 742), (W + 20, 742), (W + 20, 800), (-20, 800)]], C['walk'], elev=5, seed=90, shadow=0.7)
    sheet(cv, [[(-20, 800), (W + 20, 800), (W + 20, 818), (-20, 818)]], C['curb'], elev=4, seed=91)
    sheet(cv, [[(-20, 818), (W + 20, 818), (W + 20, H + 20), (-20, H + 20)]], C['road'], elev=4, seed=92, shadow=0.6)
    for i in range(0, 14): sheet(cv, [[(30 + i * 120, 862), (100 + i * 120, 862), (100 + i * 120, 872), (30 + i * 120, 872)]], C['cream'], elev=1.5, seed=100 + i, shadow=0.5)
    # 機車（簡化：腳踏板＋車身＋座墊＋把手＋兩輪）
    sx, sy = 1290, 800
    sheet(cv, [[(sx, sy - 50), (sx + 20, sy - 54), (sx + 46, sy - 90), (sx + 66, sy - 90), (sx + 60, sy - 54), (sx + 150, sy - 54), (sx + 150, sy - 36), (sx + 10, sy - 36)]], C['coral'], elev=5, seed=120)
    sheet(cv, [[(sx + 80, sy - 82), (sx + 140, sy - 82), (sx + 146, sy - 64), (sx + 80, sy - 64)]], C['navy'], elev=3, seed=125)
    sheet(cv, [[(sx + 42, sy - 130), (sx + 52, sy - 130), (sx + 74, sy - 88), (sx + 62, sy - 88)], [(sx + 26, sy - 134), (sx + 70, sy - 134), (sx + 70, sy - 126), (sx + 26, sy - 126)]], C['navy'], elev=3, seed=126)
    for wx in (sx + 24, sx + 134): sheet(cv, [ellipse_pts(wx, sy - 22, 24, 24, n=40)], C['navy'], elev=5, seed=121 + wx, shadow=0.8, holes=[ellipse_pts(wx, sy - 22, 10, 10, n=24)])
    # 前景遮擋（景深）：左側榕樹、右下盆栽
    sheet(cv, [[(-10, 150), (60, 150), (70, 820), (-10, 820)]], '#6b4a34', elev=9, seed=130)
    for (cx, cy, rx, ry, col, e, sd) in ((60, 120, 250, 160, C['leaf1'], 12, 131), (150, 170, 200, 120, C['leaf2'], 8, 132), (-30, 260, 170, 110, C['leaf1'], 8, 133), (240, 100, 120, 70, C['leaf3'], 5, 134)):
        sheet(cv, [ellipse_pts(cx, cy, rx, ry, n=56, wob=0.05, seed=sd)], col, elev=e, seed=sd, shadow=0.7)
    # 紅綠燈桿
    sheet(cv, [[(1500, 320), (1512, 320), (1514, 800), (1498, 800)]], '#2b3350', elev=6, seed=140)
    sheet(cv, [rrect_pts(1478, 250, 1534, 330, 8, 3)], '#2b3350', elev=7, seed=141)
    sheet(cv, [ellipse_pts(1506, 270, 11, 11)], '#ff5757', elev=2, seed=142, shadow=0.3)
    sheet(cv, [ellipse_pts(1506, 300, 11, 11)], '#3a4568', elev=1, seed=143, shadow=0.2)
    if avatar:
        root = ROOT
        cfg = dict(headScale=1.22, head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=1)
        lay = figure(root, 'khh', cfg, POSES['umb'](), unit=400, size=(620, 760), origin=(310, 300), U=1.0)
        cast(cv, lay, (740, 660 - 300 - 38), elev=12, strength=0.42)
    cv.save(out)
    return cv

if __name__ == '__main__':
    build(sys.argv[1])
