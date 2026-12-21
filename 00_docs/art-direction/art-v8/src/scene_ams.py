import sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
from pose import figure, cast, POSES
from scene_khh import wavy, haze, capsule_wave
W, H = 1600, 900
A = dict(sky='#cfe0ea', sky2='#e3edf0', brick='#a8452f', brick_d='#6e2a22', blue='#4f78b4', mustard='#e0a82e', cream='#f1e7d0', forest='#2e6b62', char='#34373d', water='#3e7f86', water2='#5b9aa0', stone='#b9a98c', win='#566a8c', grey='#8a97a6')

def house(cv, x, w, top, base, color, seed, gable='step', far=False):
    col = haze(color, 0.45 if far else 0.12)
    ob = 40 if far else 4
    if gable == 'step': pts = [(x, base), (x, top + 50), (x + w * .12, top + 50), (x + w * .12, top + 30), (x + w * .25, top + 30), (x + w * .25, top + 12), (x + w * .38, top + 12), (x + w * .38, top), (x + w * .62, top), (x + w * .62, top + 12), (x + w * .75, top + 12), (x + w * .75, top + 30), (x + w * .88, top + 30), (x + w * .88, top + 50), (x + w, top + 50), (x + w, base)]
    elif gable == 'bell': pts = [(x, base), (x, top + 60)] + [(x + w * 0.5 + (w * 0.5) * math.cos(math.radians(a)) * (1 if True else 1), top + 60 - 58 * math.sin(math.radians(a)) ** 0.8) for a in range(180, -1, -15)] + [(x + w, base)]
    elif gable == 'spout': pts = [(x, base), (x, top + 40), (x + w * .5, top), (x + w, top + 40), (x + w, base)]
    else: pts = [(x, base), (x, top), (x + w, top), (x + w, base)]
    rows = int((base - top - 80) // (84 if not far else 80)); wins = []
    if not far:
        for r in range(max(2, min(3, rows))):
            for cx in (0.12, 0.58):
                wx = x + w * cx; wy = top + 70 + r * 84
                if wy + 54 < base - 10: wins.append(rrect_pts(wx, wy, wx + w * 0.3, wy + 54, 3, 2))
        for p in wins: sheet(cv, [p], A['win'], elev=0.4, shadow=0, rim=False, seed=seed + 40)
    sheet(cv, [cut_poly(pts, 0.8, 40, seed, 1.2)], col, elev=8 if not far else 3, holes=wins, seed=seed, shadow=0.9 if not far else 0.4)
    for p in wins:
        xs = [q[0] for q in p]; ys = [q[1] for q in p]; x0, x1, y0, y1 = min(xs) - 5, max(xs) + 5, min(ys) - 5, max(ys) + 5
        sheet(cv, [[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]], A['cream'], elev=2.4, holes=[p], seed=seed + 9, shadow=0.6)
        sheet(cv, [[((x0 + x1) / 2 - 1.5, y0 + 4), ((x0 + x1) / 2 + 1.5, y0 + 4), ((x0 + x1) / 2 + 1.5, y1 - 4), ((x0 + x1) / 2 - 1.5, y1 - 4)]], A['cream'], elev=1, seed=seed + 10, shadow=0.3)

def bike(cv, x, y, s=1.0, col='#34373d'):
    r = 40 * s
    for cx in (x, x + 100 * s):
        sheet(cv, [ellipse_pts(cx, y, r, r, n=40)], col, elev=3, holes=[ellipse_pts(cx, y, r - 5 * s, r - 5 * s, n=40)], seed=int(cx), shadow=0.7)
    ln = lambda a, b, t=4: [(a[0] - t / 2 * s, a[1]), (a[0] + t / 2 * s, a[1]), (b[0] + t / 2 * s, b[1]), (b[0] - t / 2 * s, b[1])]
    for (a, b) in (((x, y), (x + 40 * s, y - 56 * s)), ((x + 40 * s, y - 56 * s), (x + 100 * s, y)), ((x + 40 * s, y - 56 * s), (x + 78 * s, y - 60 * s)), ((x + 78 * s, y - 60 * s), (x + 96 * s, y - 70 * s))):
        sheet(cv, [[(a[0], a[1] - 2 * s), (b[0], b[1] - 2 * s), (b[0], b[1] + 2 * s), (a[0], a[1] + 2 * s)]], col, elev=2, seed=int(x + b[0]), shadow=0.6)

def build(out, avatar=True):
    cv = paper(W, H, A['sky'], 12, mott=0.02)
    sheet(cv, [wavy(-20, W + 20, 120, 16, 170, 1)], A['sky2'], elev=3, seed=2, shadow=0.3)
    for (cx, cy, s) in ((380, 90, 1.1), (1050, 60, 0.9), (1420, 150, 1.0)):
        for dx, dy, rx, ry in ((0, 0, 100, 36), (-64, 14, 64, 28), (70, 12, 70, 30)): sheet(cv, [ellipse_pts(cx + dx * s, cy + dy * s, rx * s, ry * s, n=40, wob=0.02, seed=int(cx + dx))], '#fbfaf5', elev=3, seed=int(cx) + dx, shadow=0.3, mott=0.01)
    sheet(cv, [ellipse_pts(1220, 240, 80, 80, n=60)], '#fff3cf', elev=2, seed=5, shadow=0.2, mott=0.01)
    rnd = random.Random(7)
    # 遠排（淡）
    xs = [(-20, 120, 'spout'), (95, 110, 'step'), (200, 100, 'bell'), (295, 120, 'flat'), (410, 100, 'step'), (505, 110, 'spout'), (610, 100, 'bell'), (705, 120, 'step'), (820, 100, 'flat'), (915, 110, 'spout'), (1020, 100, 'step'), (1115, 120, 'bell'), (1230, 100, 'flat'), (1325, 110, 'step'), (1430, 100, 'spout'), (1525, 120, 'bell')]
    cols = [A['grey'], A['brick'], A['stone'], A['grey'], A['brick_d'], A['stone']]
    for i, (x, w, g) in enumerate(xs): house(cv, x, w, 260 + (i * 37 % 60), 560, cols[(i + 2) % len(cols)], 200 + i, g, far=True)
    # 近排（主）
    near = [(-30, 150, 'step', 'brick'), (115, 120, 'bell', 'brick_d'), (232, 140, 'spout', 'brick'), (368, 115, 'step', 'char'), (480, 150, 'flat', 'brick_d'), (626, 120, 'bell', 'mustard'), (743, 135, 'step', 'brick'), (874, 125, 'spout', 'brick_d'), (996, 150, 'step', 'brick'), (1142, 118, 'flat', 'blue'), (1257, 140, 'bell', 'brick_d'), (1393, 130, 'spout', 'brick'), (1520, 140, 'step', 'cream')]
    tops = [290, 340, 270, 330, 300, 350, 280, 320, 290, 340, 275, 330, 300]
    for i, (x, w, g, c) in enumerate(near): house(cv, x, w, tops[i], 650, A[c], 300 + i, g)
    # 碼頭牆／人行
    sheet(cv, [[(-20, 640), (W + 20, 640), (W + 20, 690), (-20, 690)]], '#c9bb9e', elev=6, seed=400)
    def bricks(img, m):
        d = ImageDraw.Draw(img); Wd, Hd = img.size; base = img.getpixel((4, 4)); dk = tuple(int(c * 0.8) for c in base)
        for y in range(8, Hd, 18):
            d.line([(0, y), (Wd, y)], fill=dk, width=1)
            for x in range((y // 18 % 2) * 20, Wd, 40): d.line([(x, y), (x, y + 18)], fill=dk, width=1)
        return img
    sheet(cv, [[(-20, 690), (W + 20, 690), (W + 20, 728), (-20, 728)]], '#9b5a45', elev=5, seed=401, pattern=bricks)
    # 運河
    sheet(cv, [[(-20, 728), (W + 20, 728), (W + 20, H + 20), (-20, H + 20)]], A['water'], elev=3, seed=402, shadow=0.6)
    for i, (x, w, g, c) in enumerate(near):   # 倒影：寬而淡的直帶
        sheet(cv, [[(x + w * 0.1, 736), (x + w * 0.9, 736), (x + w * 0.85, 790 + (i * 13) % 50), (x + w * 0.15, 790 + (i * 13) % 50)]], tuple(int(a * 0.8 + b * 0.2) for a, b in zip(hexc(A['water']), hexc(A[c]))), elev=0.4, seed=450 + i, shadow=0.0, mott=0.0, rim=False)
    for i in range(10):
        y = 750 + i * 15; sheet(cv, [[(-20 + (i * 97) % 300, y), (360 + (i * 97) % 300, y), (360 + (i * 97) % 300, y + 4), (-20 + (i * 97) % 300, y + 4)]], A['water2'], elev=1, seed=470 + i, shadow=0.1, mott=0.0)
    # 拱橋（前景左下）
    arch = [(-20, 880)] + [(-20, 700)] + [(40 + 0, 700)] 
    sheet(cv, [[(-60, 700), (520, 700), (520, 905), (-60, 905)]], '#a8452f', elev=12, holes=[[(80 + 160 + 160 * math.cos(math.radians(a)), 905 - 170 * math.sin(math.radians(a))) for a in range(180, -1, -10)]], seed=410, pattern=bricks, shadow=1.0)
    sheet(cv, [[(-60, 676), (520, 676), (520, 700), (-60, 700)]], '#6e2a22', elev=7, seed=411)
    # 欄杆
    for i in range(8): sheet(cv, [[(-30 + i * 70, 590), (-24 + i * 70, 590), (-24 + i * 70, 678), (-30 + i * 70, 678)]], '#26504c', elev=3, seed=420 + i, shadow=0.6)
    sheet(cv, [[(-30, 592), (480, 592), (480, 600), (-30, 600)]], '#26504c', elev=3, seed=430)
    # 單車（停在碼頭邊）
    bike(cv, 1180, 690, 0.9); bike(cv, 1290, 692, 0.9, '#6e2a22')
    if avatar:
        cfg = dict(headScale=1.22, head=1, hat=1, torso=1, arm=3, leg=2, hand=1, foot=1, prop=3)
        lay = figure('/mnt/project-files/art-v8/avatar-kit-v8', 'ams', cfg, POSES['buy'](), unit=360, size=(560, 700), origin=(280, 250), U=0.92)
        cast(cv, lay, (700, 255), elev=10, strength=0.4)
    cv.save(out)
if __name__ == '__main__': build(sys.argv[1])
