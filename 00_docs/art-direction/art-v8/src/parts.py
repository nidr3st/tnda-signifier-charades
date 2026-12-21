"""v8 人偶部件產生器：與舊造型庫相同的部件名稱、尺寸、錨點（anchors.json），輸出 @2x 透明 PNG。
去背法：同一張圖畫在白底與黑底，用差值求 alpha（陰影、白邊半透明也正確）。
"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
import numpy as np

S = 2  # @2x
CREAM = '#f6f0e2'; KRAFT = '#d8b98a'; INK = '#1b2a5a'
KHH = dict(teal='#0fa89a', teal_d='#0b6a6e', coral='#ff5d8f', orange='#ff9a3c', yellow='#ffd23f', navy='#1b2a5a', sky='#ffd9b8', far='#8fd6cc', sun='#ff7a5c')
AMS = dict(brick='#a8452f', brick_d='#6e2a22', blue='#2f5fa8', mustard='#e0a82e', cream='#f1e7d0', forest='#2e6b62', char='#34373d', sky='#cfe3ee', far='#9db8c8', water='#3e7f86')

def solve_alpha(fn, size):
    """fn(canvas) 在給定底色畫面上作畫；回傳 RGBA。"""
    W, H = size
    out = []
    for bg in (255, 0):
        cv = Image.new('RGB', (W, H), (bg, bg, bg)); fn(cv); out.append(np.asarray(cv, np.float32))
    w, b = out
    a = 1 - (w - b).mean(axis=2) / 255.0
    a = np.clip(a, 0, 1)
    col = np.where(a[..., None] > 0.004, b / np.maximum(a[..., None], 0.004), 0)
    rgba = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA')

YSHIFT = 0
def sc(pts): return [(x * S, (y + YSHIFT) * S) for x, y in pts]

def lay(cv, polys, color, elev=2, holes=(), clip=None, seed=1, border=0, pattern=None, shadow=0.7, rim=True, mott=0.03, border_color=CREAM):
    W, H = cv.size
    m = mask_from((W, H), [sc(p) for p in polys], [sc(p) for p in holes])
    if clip is not None: m = ImageChops.multiply(m, clip)
    f = paper(W, H, color, seed, mott)
    if pattern: f = pattern(f, m)
    place(cv, m, f, elev=elev * S, border=border * S, shadow=shadow, rim=rim, border_color=border_color)

def capsule(cx, y0, y1, r0, r1, n=10):
    pts = []
    for k in range(n + 1):
        a = math.pi + math.pi * k / n; pts.append((cx + r0 * math.cos(a), y0 + r0 * math.sin(a)))
    for k in range(n + 1):
        a = math.pi * k / n; pts.append((cx + r1 * math.cos(a), y1 + r1 * math.sin(a)))
    return pts

# ---------- 花紋 ----------
def dots(fg, gap=12, r=2.3, off=0):
    def f(img, m):
        d = ImageDraw.Draw(img); W, H = img.size
        for y in range(int(off), H, int(gap * S)):
            for x in range(int(off) + (int(gap * S / 2) if (y // int(gap * S)) % 2 else 0), W, int(gap * S)):
                d.ellipse([x - r * S, y - r * S, x + r * S, y + r * S], fill=hexc(fg))
        return img
    return f
def stripes(fg, w=8, gap=17, ang=-40):
    def f(img, m):
        W, H = img.size; L = Image.new('L', (W * 2, H * 2), 0); d = ImageDraw.Draw(L)
        for k in range(-int(H * 2 / (gap * S)) - 4, int(W * 2 / (gap * S)) + 4):
            x = k * gap * S; d.polygon([(x, -H), (x + w * S, -H), (x + w * S + H * 3 * math.tan(math.radians(-ang - 90 + 90)), H * 3), (x + H * 3 * math.tan(math.radians(-ang - 90 + 90)), H * 3)], fill=255)
        L = L.rotate(0).crop((0, 0, W, H))
        img.paste(Image.new('RGB', img.size, hexc(fg)), (0, 0), L); return img
    return f
def hstripes(fg, w=10, gap=22):
    def f(img, m):
        d = ImageDraw.Draw(img); W, H = img.size
        for y in range(int(6 * S), H, int(gap * S)): d.rectangle([0, y, W, y + w * S], fill=hexc(fg))
        return img
    return f
def waves(fg):
    def f(img, m):
        d = ImageDraw.Draw(img); W, H = img.size
        for y in range(int(10 * S), H, int(18 * S)):
            pts = [(x, y + math.sin(x / (7.0 * S)) * 3.2 * S) for x in range(0, W, 3)]
            d.line(pts, fill=hexc(fg), width=int(2.4 * S))
        return img
    return f

# ---------- 身體部件 ----------
def torso_poly():
    return rrect_pts(30, 14, 130, 170, 16, 5)
def torso_shape():
    # 上寬下略窄、肩圓
    return [(34, 22), (44, 14), (116, 14), (126, 22), (130, 40), (122, 170), (38, 170), (30, 40)]

def draw_torso(cv, base, pat=None, trim=None, patch=None, seed=1):
    poly = cut_poly(torso_shape(), amp=1.0, step=40, seed=seed, corner=1.4)
    lay(cv, [poly], base, elev=2.2, seed=seed, border=2, pattern=pat)
    # 領口：小圓缺口露出紙白
    lay(cv, [[(66, 13), (94, 13), (80, 38)]], KRAFT, elev=0.8, seed=seed + 1, shadow=0.45, rim=False)
    if trim: lay(cv, [[(36, 152), (124, 152), (122, 170), (38, 170)]], trim, elev=1.2, seed=seed + 2, shadow=0.5)
    if patch:
        lay(cv, [rrect_pts(62, 74, 98, 112, 5, 3)], CREAM, elev=1.4, seed=seed + 3)
        textline(cv, (80 * S, 94 * S), patch, int(26 * S), INK, 'mm')

def brad(cv, x, y):
    lay(cv, [ellipse_pts(x, y, 3.6, 3.6, n=20)], '#c9c2b0', elev=0.8, shadow=0.7, rim=True, seed=3, mott=0.0)

def draw_limb(cv, cx, y0, y1, r0, r1, color, seed=1, tip=None):
    lay(cv, [capsule(cx, y0, y1, r0, r1)], color, elev=1.6, seed=seed, border=2)
    brad(cv, cx, y0 + 1); brad(cv, cx, y1 - 1)

def draw_hand(cv, color, seed=1):
    lay(cv, [ellipse_pts(25, 25, 14, 14, wob=0.02, seed=seed), ellipse_pts(35, 17, 6, 8)], color, elev=1.2, seed=seed, border=2)

def draw_shoe(cv, color, sole=CREAM, seed=1):
    upper = [(8, 10), (44, 8), (58, 26), (84, 36), (88, 52), (6, 52), (4, 28)]
    lay(cv, [cut_poly(upper, 0.8, 30, seed, 1.0)], color, elev=1.8, seed=seed, border=2)
    lay(cv, [[(4, 46), (88, 46), (88, 54), (4, 54)]], sole, elev=1.0, seed=seed + 1, shadow=0.4)

# ---------- 頭 ----------
def circ_mask(size, cx, cy, r):
    m = Image.new('L', (size[0] * 4, size[1] * 4), 0); ImageDraw.Draw(m).ellipse([(cx - r) * S * 4, (cy - r) * S * 4, (cx + r) * S * 4, (cy + r) * S * 4], fill=255)
    return m.resize(size, Image.LANCZOS)

def draw_head(cv, city, v, seed=1):
    W, H = cv.size; C = circ_mask((W, H), 60, 60, 44)
    P = KHH if city == 'khh' else AMS
    # 底：貼紙白邊圓＋天空
    lay(cv, [ellipse_pts(60, 60, 44, 44, n=64, wob=0.004, seed=seed)], P['sky'] if city == 'khh' else P['sky'], elev=2.4, border=3, seed=seed)
    def L(polys, color, elev=1.2, **k): lay(cv, polys, color, elev=elev, clip=C, seed=seed + len(str(polys)) % 50, shadow=0.55, **k)
    g = lambda y: [(10, y), (110, y), (110, 110), (10, 110)]
    if city == 'khh':
        sky2 = ['#ffd9b8', '#fff0a8', '#ffc4d4', '#bfe9e0', '#ffe3b0'][v - 1]
        lay(cv, [ellipse_pts(60, 60, 44, 44, n=64)], sky2, elev=0.1, shadow=0, rim=False, seed=seed + 40)
        if v == 1:
            L([ellipse_pts(36, 44, 12, 12)], P['sun'])
            L([[(20, 80), (20, 62), (30, 62), (30, 70), (40, 70), (40, 58), (50, 58), (50, 110), (20, 110)], [(78, 78), (78, 64), (92, 64), (92, 56), (104, 56), (104, 110), (78, 110)]], P['far'])
            L([[(47, 12), (51, 12), (59, 46), (61, 46), (69, 12), (73, 12), (65, 50), (64, 56), (74, 60), (70, 72), (64, 74), (66, 104), (54, 104), (56, 74), (50, 72), (46, 60), (56, 56), (55, 50)]], P['navy'], elev=2)
            L([g(96)], P['teal_d'], elev=2)
        elif v == 2:
            L([[(10, 84), (110, 84), (110, 110), (10, 110)]], P['far'])
            L([[(78, 34), (84, 34), (84, 92), (78, 92)], [(30, 34), (96, 34), (96, 41), (30, 41)], [(28, 41), (30, 41), (30, 66), (28, 66)]], P['navy'], elev=2)
            L([[(20, 88), (46, 88), (46, 106), (20, 106)]], P['coral'], elev=2); L([[(48, 82), (74, 82), (74, 106), (48, 106)]], P['teal'], elev=2); L([[(76, 90), (100, 90), (100, 106), (76, 106)]], P['orange'], elev=2)
        elif v == 3:
            L([ellipse_pts(86, 36, 9, 9)], P['sun'])
            L([[(24, 92), (24, 60), (36, 54), (60, 40), (84, 54), (96, 60), (96, 92)]], P['coral'], elev=2)
            L([[(14, 60), (30, 62), (60, 36), (90, 62), (106, 60), (84, 50), (60, 28), (36, 50)]], P['navy'], elev=2.4)
            L([[(30, 92), (90, 92), (90, 110), (30, 110)]], P['yellow'], elev=2)
        elif v == 4:
            L([[(10, 86), (110, 86), (110, 110), (10, 110)]], P['far'])
            L([[(14, 62), (106, 62), (106, 82), (14, 82)]], '#f6f0e2', elev=2); L([[(14, 74), (106, 74), (106, 80), (14, 80)]], P['teal'], elev=1)
            L([[(26 + 20 * i, 66), (36 + 20 * i, 66), (36 + 20 * i, 72), (26 + 20 * i, 72)] for i in range(4)], P['navy'], elev=0.6)
            L([[(20, 82), (26, 82), (26, 110), (20, 110)], [(90, 82), (96, 82), (96, 110), (90, 110)]], P['navy'], elev=2)
        else:
            L([[(10, 84), (110, 84), (110, 110), (10, 110)]], P['far'])
            L([ellipse_pts(60, 50, 30, 22), ellipse_pts(42, 58, 20, 16), ellipse_pts(80, 58, 20, 16)], '#2f8a5a', elev=2)
            L([ellipse_pts(56, 44, 18, 12), ellipse_pts(72, 52, 14, 10)], '#58b06f', elev=1.4)
            L([[(55, 62), (65, 62), (68, 108), (52, 108)]], '#6b4a34', elev=2)
    else:
        sky2 = ['#cfe3ee', '#e9e1cf', '#d5e4ec', '#f0d9a0', '#7fb2d6'][v - 1]
        lay(cv, [ellipse_pts(60, 60, 44, 44, n=64)], sky2, elev=0.1, shadow=0, rim=False, seed=seed + 40)
        if v == 1:
            hs = [(14, 34, '#a8452f'), (34, 44, '#2f5fa8'), (52, 30, '#e0a82e'), (70, 42, '#a8452f'), (88, 36, '#2e6b62')]
            for k, (x, top, c) in enumerate(hs):
                L([[(x, 100), (x, top + 8), (x + 4, top + 8), (x + 8, top), (x + 12, top + 8), (x + 16, top + 8), (x + 16, 100)]], c, elev=2)
                L([[(x + 4, top + 24), (x + 12, top + 24), (x + 12, top + 34), (x + 4, top + 34)]], '#f1e7d0', elev=0.6)
            L([[(10, 92), (110, 92), (110, 110), (10, 110)]], P['water'], elev=2)
        elif v == 2:
            L([[(10, 70), (110, 70), (110, 110), (10, 110)]], P['brick'], elev=2)
            L([[(60 - 30, 110), (60 - 30, 90)] + [(60 + 30 * math.cos(math.radians(a)), 90 - 26 * math.sin(math.radians(a))) for a in range(180, -1, -15)] + [(90, 110)]], P['water'], elev=2.4)
            L([[(10, 62), (110, 62), (110, 70), (10, 70)]], P['brick_d'], elev=2)
            L([ellipse_pts(86, 34, 9, 9)], '#fff4c8', elev=0.5)
        elif v == 3:
            L([[(10, 88), (110, 88), (110, 110), (10, 110)]], P['far'])
            L([rrect_pts(16, 52, 104, 86, 8, 3)], '#f1e7d0', elev=2); L([[(16, 66), (104, 66), (104, 74), (16, 74)]], P['blue'], elev=1)
            L([[(26 + 18 * i, 56), (38 + 18 * i, 56), (38 + 18 * i, 64), (26 + 18 * i, 64)] for i in range(4)], P['char'], elev=0.5)
            L([[(10, 40), (110, 40), (110, 42), (10, 42)]], P['char'], elev=0.5)
        elif v == 4:
            L([ellipse_pts(60, 62, 34, 34)], '#e0a82e', elev=1)
            L([ellipse_pts(60, 62, 34, 34, n=40)], P['char'], elev=1.5, holes=[ellipse_pts(60, 62, 29, 29, n=40)])
            L([[(59, 28), (61, 28), (61, 96), (59, 96)], [(26, 61), (94, 61), (94, 63), (26, 63)], [(36, 38), (38, 36), (84, 86), (82, 88)], [(82, 36), (84, 38), (38, 88), (36, 86)]], P['char'], elev=0.8)
        else:
            L([ellipse_pts(34, 78, 26, 16), ellipse_pts(58, 72, 26, 20), ellipse_pts(82, 78, 24, 14)], '#ffffff', elev=2)
            L([ellipse_pts(70, 40, 18, 11), ellipse_pts(86, 46, 12, 8)], '#f6f0e2', elev=1.6)
            L([[(30, 44), (42, 38), (52, 44), (42, 42)], [(52, 44), (62, 38), (74, 44), (62, 42)]], P['char'], elev=1)

# ---------- 帽 ----------
def draw_hat(cv, city, v, seed=1):
    global YSHIFT
    YSHIFT = -22
    try: _hat(cv, city, v, seed)
    finally: YSHIFT = 0

def _hat(cv, city, v, seed=1):
    if city == 'khh':
        if v == 1:   # 鴨舌帽
            lay(cv, [[(34, 68), (40, 40), (110, 40), (116, 68)]], KHH['coral'], elev=2.4, border=2, seed=seed)
            lay(cv, [[(30, 64), (92, 64), (118, 76), (30, 76)]], '#c93a72', elev=2, seed=seed + 1)
        elif v == 2:  # 漁夫帽
            lay(cv, [[(44, 56), (50, 34), (100, 34), (106, 56)]], '#fff0a8', elev=2.4, border=2, seed=seed)
            lay(cv, [[(26, 56), (124, 56), (116, 68), (34, 68)]], KHH['teal'], elev=2, border=2, seed=seed + 1)
        elif v == 3:  # 機車安全帽
            lay(cv, [ellipse_pts(75, 72, 42, 26, wob=0.004)], KHH['yellow'], elev=2.6, border=2, seed=seed)
            lay(cv, [[(44, 74), (106, 74), (110, 82), (40, 82)]], KHH['navy'], elev=1.4, seed=seed + 1)
        else:        # 棒球帽反戴／簡單平頂
            lay(cv, [[(32, 78), (38, 44), (112, 44), (118, 78)]], KHH['orange'], elev=2.4, border=2, seed=seed)
    else:
        if v == 1:   # 針織帽
            lay(cv, [[(36, 80), (36, 52), (50, 34), (100, 34), (114, 52), (114, 80)]], AMS['blue'], elev=2.4, border=2, seed=seed, pattern=hstripes('#f1e7d0', 6, 16))
            lay(cv, [ellipse_pts(75, 30, 9, 9)], '#f1e7d0', elev=2, seed=seed + 1)
        elif v == 2:  # 單車安全帽
            lay(cv, [ellipse_pts(75, 72, 42, 24, wob=0.004)], AMS['forest'], elev=2.6, border=2, seed=seed)
            lay(cv, [[(44, 70), (106, 70), (108, 77), (42, 77)]], '#f1e7d0', elev=1.0, seed=seed + 1)
        elif v == 3:  # 貝雷帽
            lay(cv, [ellipse_pts(78, 58, 40, 20, wob=0.006)], AMS['brick'], elev=2.4, border=2, seed=seed)
        else:         # 漁夫帽
            lay(cv, [[(46, 56), (50, 34), (100, 34), (104, 56)]], AMS['mustard'], elev=2.4, border=2, seed=seed)
            lay(cv, [[(26, 56), (124, 56), (116, 68), (34, 68)]], AMS['char'], elev=2, border=2, seed=seed + 1)

# ---------- 道具（兩城共用） ----------
def draw_prop(cv, v, seed=1):
    if v == 1:  # 傘（粉色弧面＋柄）
        arc = [(75 + 62 * math.cos(math.radians(a)), 70 - 46 * math.sin(math.radians(a))) for a in range(180, -1, -10)]
        lay(cv, [arc + [(75, 70)]], KHH['coral'], elev=2.4, border=2, seed=seed, pattern=hstripes('#fff0f4', 5, 14))
        lay(cv, [[(73, 64), (77, 64), (77, 150), (66, 156), (60, 150), (64, 148), (71, 148)]], '#2b2b2b', elev=1.2, seed=seed + 1)
    elif v == 2:  # 早餐紙袋
        lay(cv, [[(38, 60), (112, 60), (108, 150), (42, 150)]], KRAFT, elev=2.4, border=2, seed=seed)
        lay(cv, [[(38, 60), (112, 60), (108, 74), (42, 74)]], '#c49a64', elev=1.2, seed=seed + 1)
    elif v == 3:  # 咖啡杯
        lay(cv, [[(52, 56), (100, 56), (94, 112), (58, 112)]], '#f6f0e2', elev=2.4, border=2, seed=seed)
        lay(cv, [[(52, 56), (100, 56), (99, 70), (53, 70)]], '#6b4a34', elev=1.2, seed=seed + 1)
        lay(cv, [[(99, 72), (110, 76), (108, 94), (96, 94), (98, 88), (103, 86), (104, 80), (98, 78)]], '#f6f0e2', elev=1.2, seed=seed + 2)
    elif v == 4:  # 手機
        lay(cv, [rrect_pts(52, 36, 98, 118, 6, 3)], '#2b2b2b', elev=2.4, border=2, seed=seed)
        lay(cv, [rrect_pts(56, 42, 94, 108, 3, 2)], '#8fd0f0', elev=0.8, seed=seed + 1, shadow=0.3)
    elif v == 5:  # 背包
        lay(cv, [rrect_pts(40, 40, 110, 140, 16, 4)], '#2e6b62', elev=2.6, border=2, seed=seed)
        lay(cv, [rrect_pts(52, 84, 98, 128, 6, 3)], '#255a52', elev=1.4, seed=seed + 1)
    else:        # 便條
        lay(cv, [cut_poly([(30, 50), (122, 46), (124, 128), (28, 130)], 1.2, 30, seed, 1.6)], '#fbf3c8', elev=2.2, border=2, seed=seed)
        for i in range(4): lay(cv, [[(44, 70 + i * 16), (108, 70 + i * 16), (108, 74 + i * 16), (44, 74 + i * 16)]], '#8a7a5a', elev=0.2, shadow=0, rim=False, seed=seed + 5)

# ---------- 組裝並輸出 ----------
def build_all(out):
    A = json.load(open('/mnt/project-files/collage-style/avatar-kit/anchors.json'))
    SZ = {k: tuple(v['size']) for k, v in A['slots'].items()}
    def save(city, slot, v, fn):
        d = os.path.join(out, 'parts', city); os.makedirs(d, exist_ok=True)
        w, h = SZ[slot]; im = solve_alpha(fn, (w * S, h * S)); im.save(os.path.join(d, f'{slot}_{v}.png'))
    for city, P in (('khh', KHH), ('ams', AMS)):
        for v in range(1, 6): save(city, 'head', v, lambda cv, v=v, city=city: draw_head(cv, city, v, seed=v))
        for v in range(1, 5): save(city, 'hat', v, lambda cv, v=v, city=city: draw_hat(cv, city, v, seed=v))
        if city == 'khh':
            T = [(P['teal'], dots('#ffd9e6'), None, None), (P['yellow'], stripes(P['teal']), None, None), (P['orange'], None, P['navy'], '8'), (P['coral'], None, None, None), ('#f6f0e2', stripes(P['navy'], 7, 15), None, None)]
            arm = [P['coral'], P['teal'], P['orange'], P['yellow']]; leg = [P['navy'], '#34373d', '#c9b48a', '#f6f0e2']; shoe = [P['yellow'], '#3d7be0', P['coral'], '#f6f0e2']
            hand = [KRAFT, '#f6f0e2', KRAFT, '#f6f0e2']
        else:
            T = [('#f6f0e2', waves(P['blue']), None, None), (P['brick'], None, '#f1e7d0', None), (P['mustard'], None, None, None), (P['forest'], hstripes('#f1e7d0', 4, 18), None, None), ('#f1e7d0', hstripes(P['blue'], 6, 16), None, None)]
            arm = [P['blue'], P['brick'], P['mustard'], P['forest']]; leg = [P['char'], P['blue'], '#c9b48a', P['brick_d']]; shoe = [P['blue'], P['brick'], '#f6f0e2', P['mustard']]
            hand = [KRAFT, '#f6f0e2', KRAFT, '#f6f0e2']
        for i, (base, pat, trim, patch) in enumerate(T, 1): save(city, 'torso', i, lambda cv, b=base, p=pat, t=trim, pc=patch, i=i: draw_torso(cv, b, p, t, pc, seed=i))
        for i in range(1, 5):
            save(city, 'upperarm', i, lambda cv, i=i: draw_limb(cv, 30, 22, 78, 14, 12, arm[i - 1], seed=i))
            save(city, 'forearm', i, lambda cv, i=i: draw_limb(cv, 28, 22, 74, 12, 10, arm[i - 1], seed=i + 10))
            save(city, 'hand', i, lambda cv, i=i: draw_hand(cv, hand[i - 1], seed=i))
            save(city, 'thigh', i, lambda cv, i=i: draw_limb(cv, 35, 22, 96, 19, 15, leg[i - 1], seed=i + 20))
            save(city, 'shin', i, lambda cv, i=i: draw_limb(cv, 32, 20, 96, 15, 12, leg[i - 1], seed=i + 30))
            save(city, 'foot', i, lambda cv, i=i: draw_shoe(cv, shoe[i - 1], seed=i))
    for v in range(1, 7):
        d = os.path.join(out, 'parts', 'shared'); os.makedirs(d, exist_ok=True)
        w, h = SZ['prop']; solve_alpha(lambda cv, v=v: draw_prop(cv, v, seed=v), (w * S, h * S)).save(os.path.join(d, f'prop_{v}.png'))

if __name__ == '__main__':
    build_all(sys.argv[1])
