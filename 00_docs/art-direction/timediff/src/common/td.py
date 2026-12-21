"""兩地時差 v3 舞台引擎：紙劇場（站立紙片＋地面長影子）。只用自畫素材，授權無虞。"""
import sys, os, math, random
sys.path.insert(0, '/mnt/project-files/art-v8/src')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
import paper as P
import paper_real as R
from pose import figure, POSES, body

KIT = '/mnt/project-files/art-v8/avatar-kit-v9'
WORK = '/tmp/td3/work'
W, H = 1600, 900
FONT_TC = '/mnt/project-files/art-v8/fonts/NotoSerifTC.ttf'
SANS = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'

def sheet(cv, polys, color, elev=5, holes=(), seed=1, shadow=1.0, **kw):
    return R.sheet_real(cv, polys, color, elev=elev, holes=holes, seed=seed, shadow=shadow, **kw)

# ---------- 調色 ----------
def grade(im, mul=(1, 1, 1), add=(0, 0, 0), sat=1.0):
    a = np.asarray(im.convert('RGB'), np.float32)
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * sat
    a = a * np.array(mul, np.float32) + np.array(add, np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def radial(w, h, cx, cy, r, power=1.6):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    return np.clip(1 - d, 0, 1) ** power

def wash(im, cx, cy, r, color, amt):
    a = np.asarray(im.convert('RGB'), np.float32)
    m = radial(im.width, im.height, cx, cy, r)[..., None] * amt
    a = a * (1 - m) + np.array(color, np.float32) * m
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------- 背景 ----------
def backdrop(city, w=800, h=450):
    im = Image.open(f'{WORK}/bg_{city}.png').convert('RGB').resize((w, h), Image.LANCZOS)
    return im

# ---------- 地板 ----------
def terrazzo(img, m):
    r = np.random.RandomState(5); d = ImageDraw.Draw(img); w, h = img.size
    for _ in range(int(w * h / 900)):
        x, y = r.uniform(0, w), r.uniform(0, h); s = r.uniform(1.5, 4.5)
        c = [(255, 233, 200), (214, 150, 120), (250, 190, 140), (190, 120, 100)][r.randint(0, 4)]
        d.polygon([(x, y), (x + s, y + s * 0.3), (x + s * 0.6, y + s), (x - s * 0.3, y + s * 0.6)], fill=c)
    base = img.getpixel((3, 3)); dk = tuple(int(c * 0.78) for c in base)
    for x in range(0, w, 160): d.line([(x, 0), (x, h)], fill=dk, width=2)
    for y in range(0, h, 120): d.line([(0, y), (w, y)], fill=dk, width=2)
    return img

def herringbone(img, m):
    r = np.random.RandomState(9); d = ImageDraw.Draw(img); w, h = img.size
    base = img.getpixel((3, 3)); dk = tuple(int(c * 0.72) for c in base)
    bw, bh = 46, 16
    for row in range(-2, h // bh + 2):
        for col in range(-2, w // bw + 2):
            x = col * bw + (bh if row % 2 else 0) - 0; y = row * bh
            sh = r.uniform(0.92, 1.08)
            c = tuple(int(min(255, v * sh)) for v in base)
            d.rectangle([x, y, x + bw - 2, y + bh - 2], fill=c, outline=dk)
    return img

def floor_poly(x0, x1, y0, y1): return [[(x0, y0), (x1, y0), (x1, y1), (x1 - 0, y1), (x0, y1)]]

# ---------- 地面長影子 ----------
def alpha_of(layer): return layer.split()[3] if layer.mode == 'RGBA' else layer

def ground_shadow(mask, by, lx, ly, far_blur=3.5, near_blur=0.8):
    """mask: 全畫面大小 L；物件底線在 y=by。回傳 L（地面影）。越遠越軟（接觸硬化）。"""
    w, h = mask.size
    a, b, c = 1.0, -lx / ly, lx * by / ly
    d, e, f = 0.0, -1.0 / ly, by * (1 + 1.0 / ly)
    sh = mask.transform((w, h), Image.AFFINE, (a, b, c, d, e, f), resample=Image.BICUBIC)
    # 只保留 by 以下（地面側）
    sh = ImageChops.multiply(sh, Image.fromarray(np.where(np.arange(h)[:, None] >= by - 1, 255, 0).astype(np.uint8).repeat(w, 1), 'L'))
    soft = sh.filter(ImageFilter.GaussianBlur(far_blur)); hard = sh.filter(ImageFilter.GaussianBlur(near_blur))
    # 軟硬混合：離底線越遠越軟（以 x 距離與 y 距離合成）
    bb = mask.getbbox()
    cx = (bb[0] + bb[2]) / 2 if bb else 0
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dist = np.sqrt(((xx - cx) * 0.45) ** 2 + ((yy - by) * 1.6) ** 2)
    t = np.clip(dist / (abs(lx) * (bb[3] - bb[1]) * 0.55 if bb else 1), 0, 1)
    out = np.asarray(hard, np.float32) * (1 - t) + np.asarray(soft, np.float32) * t
    out = np.clip(out * 1.25, 0, 255)
    return Image.fromarray(out.astype(np.uint8))

def apply_shadow(cv, sh_mask, tint, strength=0.6, vellum=True, seed=1):
    """以乘法疊暗；tint 是影子色（0-255）。加入紙纖維調變，像一張描圖紙剪出來鋪在地上。"""
    a = np.asarray(cv.convert('RGB'), np.float32)
    s = np.asarray(sh_mask, np.float32) / 255
    if vellum:
        nz = R.fibers(cv.width, cv.height, seed + 3, n_per_mpx=3500, length=(8, 26), strength=0.05)
        s = s * (1 + nz * 0.16)
    s = np.clip(s * strength, 0, 1)[..., None]
    t = np.array(tint, np.float32) / 255
    a = a * (1 - s + s * t)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def rim_of(sh_mask, cv, color=(255, 246, 228), amt=0.35):
    """影子紙邊緣的亮緣（左上受光側），讓影子像一片有厚度的紙而不是塗色。"""
    m = sh_mask.point(lambda v: 255 if v > 90 else 0)
    ed = ImageChops.subtract(m, m.filter(ImageFilter.MinFilter(3)))
    ed = ImageChops.subtract(ed, ImageChops.offset(ed, 1, 1).point(lambda v: v)) if False else ed
    a = np.asarray(cv, np.float32); e = np.asarray(ed.filter(ImageFilter.GaussianBlur(0.6)), np.float32)[..., None] / 255 * amt
    a = a * (1 - e) + np.array(color, np.float32) * e
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------- 物件（以多邊形畫在畫布上並回傳遮罩）----------
class Obj:
    def __init__(self, size): self.mask = Image.new('L', size, 0); self.size = size
    def part(self, cv, polys, color, elev=4, holes=(), seed=1, **kw):
        m = P.mask_from(self.size, polys, holes)
        self.mask = ImageChops.lighter(self.mask, m)
        sheet(cv, polys, color, elev=elev, holes=holes, seed=seed, **kw)

def scooter(cv, x, by, s=1.0, col='#ff6b8e', navy='#1b2a5a'):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    # 前擋＋腳踏板＋車身
    o.part(cv, [[(X(0), Y(-52)), (X(20), Y(-56)), (X(48), Y(-96)), (X(70), Y(-96)), (X(64), Y(-56)), (X(150), Y(-56)), (X(150), Y(-36)), (X(10), Y(-36))]], col, elev=5, seed=3)
    o.part(cv, [[(X(84), Y(-88)), (X(146), Y(-88)), (X(154), Y(-66)), (X(84), Y(-66))]], navy, elev=3, seed=4)
    o.part(cv, [[(X(44), Y(-140)), (X(54), Y(-140)), (X(76), Y(-94)), (X(64), Y(-94))], [(X(26), Y(-146)), (X(72), Y(-146)), (X(72), Y(-138)), (X(26), Y(-138))]], navy, elev=3, seed=5)
    o.part(cv, [P.ellipse_pts(X(16), Y(-132), 9 * s, 9 * s, n=24)], '#fff2c2', elev=2, seed=6)
    for wx in (24, 134):
        o.part(cv, [P.ellipse_pts(X(wx), Y(-24), 24 * s, 24 * s, n=40)], navy, elev=4, holes=[P.ellipse_pts(X(wx), Y(-24), 10 * s, 10 * s, n=24)], seed=7 + wx)
    return o

def soy_cup(cv, x, by, s=1.0):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    o.part(cv, [[(X(-26), Y(-150)), (X(26), Y(-150)), (X(18), Y(0)), (X(-18), Y(0))]], '#fff6e4', elev=5, seed=11)
    o.part(cv, [[(X(-24), Y(-112)), (X(24), Y(-112)), (X(21), Y(-58)), (X(-21), Y(-58))]], '#12a99b', elev=2, seed=12, shadow=0.4)
    o.part(cv, [[(X(-30), Y(-158)), (X(30), Y(-158)), (X(28), Y(-146)), (X(-28), Y(-146))]], '#ffd23f', elev=3, seed=13)
    o.part(cv, [[(X(6), Y(-232)), (X(13), Y(-232)), (X(5), Y(-156)), (X(-2), Y(-156))]], '#ff6b8e', elev=2, seed=14)
    return o

def parasol(cv, x, by, s=1.0):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    o.part(cv, [[(X(-4), Y(-250)), (X(4), Y(-250)), (X(5), Y(0)), (X(-5), Y(0))]], '#1b2a5a', elev=3, seed=21)
    o.part(cv, [[(X(-26), Y(0)), (X(26), Y(0)), (X(20), Y(-10)), (X(-20), Y(-10))]], '#1b2a5a', elev=3, seed=22)
    pts = [(X(-100 * math.cos(t)), Y(-250 - 56 * math.sin(t))) for t in np.linspace(0, math.pi, 28)]
    cano = [(X(-100), Y(-250))] + pts[1:-1] + [(X(100), Y(-250))]
    o.part(cv, [cano], '#ff6b8e', elev=5, seed=23)
    for i in range(-2, 3):
        cx0 = X(i * 36 - 14); cx1 = X(i * 36 + 14)
        sub = [(cx0, Y(-250)), (cx1, Y(-250)), (cx1 - 2, Y(-283)), (cx0 + 2, Y(-283))]
        if i % 2 == 0: o.part(cv, [sub], '#fff6e4', elev=1.5, seed=24 + i, shadow=0.2)
    return o

def bike(cv, x, by, s=1.0, col='#2e3340', basket=True):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    r = 46 * s
    for cx in (0, 118):
        o.part(cv, [P.ellipse_pts(X(cx), Y(-46), r, r, n=48)], col, elev=3, holes=[P.ellipse_pts(X(cx), Y(-46), r - 6 * s, r - 6 * s, n=48)], seed=31 + cx, shadow=0.7)
    def ln(a, b, t=5):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * t / 2 * s, dx / L * t / 2 * s
        return [(X(a[0]) + nx, Y(a[1]) + ny), (X(b[0]) + nx, Y(b[1]) + ny), (X(b[0]) - nx, Y(b[1]) - ny), (X(a[0]) - nx, Y(a[1]) - ny)]
    pts = dict(rw=(0, -46), fw=(118, -46), bb=(50, -46), st=(44, -108), ht=(100, -112), sd=(46, -122))
    for a, b in (('rw', 'bb'), ('bb', 'st'), ('st', 'ht'), ('rw', 'st'), ('bb', 'ht'), ('fw', 'ht')):
        o.part(cv, [ln(pts[a], pts[b])], col, elev=2, seed=41, shadow=0.6)
    o.part(cv, [ln((26, -126), (68, -126), 8)], col, elev=2, seed=42)
    o.part(cv, [ln((94, -112), (96, -136), 5), ln((84, -138), (112, -138), 5)], col, elev=2, seed=43)
    if basket:
        o.part(cv, [[(X(106), Y(-130)), (X(150), Y(-130)), (X(144), Y(-98)), (X(112), Y(-98))]], '#c08a4e', elev=4, seed=44)
        for i, c in enumerate(('#e0392d', '#ffd23f', '#ff6b8e')):
            o.part(cv, [P.ellipse_pts(X(116 + i * 14), Y(-146 - (i % 2) * 8), 9 * s, 12 * s, n=20)], c, elev=2, seed=45 + i, shadow=0.4)
    return o

def tulip_bucket(cv, x, by, s=1.0):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    for i, (dx, hh, c) in enumerate(((-18, 150, '#e0392d'), (0, 176, '#ffd23f'), (18, 140, '#ff6b8e'), (-4, 128, '#e0392d'))):
        o.part(cv, [[(X(dx - 2), Y(-hh)), (X(dx + 2), Y(-hh)), (X(dx + 2), Y(-52)), (X(dx - 2), Y(-52))]], '#2f7d4f', elev=2, seed=51 + i, shadow=0.5)
        hd = [(X(dx - 12), Y(-hh - 4)), (X(dx - 7), Y(-hh - 30)), (X(dx), Y(-hh - 14)), (X(dx + 7), Y(-hh - 30)), (X(dx + 12), Y(-hh - 4)), (X(dx), Y(-hh + 14))]
        o.part(cv, [hd], c, elev=3, seed=60 + i, shadow=0.6)
    o.part(cv, [[(X(-34), Y(-62)), (X(34), Y(-62)), (X(26), Y(0)), (X(-26), Y(0))]], '#8aa4b8', elev=5, seed=70)
    o.part(cv, [[(X(-31), Y(-52)), (X(31), Y(-52)), (X(29), Y(-44)), (X(-29), Y(-44))]], '#fff6e4', elev=1.5, seed=71, shadow=0.2)
    return o

def lamp(cv, x, by, s=1.0):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    o.part(cv, [[(X(-4), Y(-300)), (X(4), Y(-300)), (X(6), Y(0)), (X(-6), Y(0))]], '#2e3340', elev=3, seed=81)
    o.part(cv, [[(X(-16), Y(0)), (X(16), Y(0)), (X(10), Y(-18)), (X(-10), Y(-18))]], '#2e3340', elev=3, seed=82)
    o.part(cv, [[(X(-20), Y(-340)), (X(20), Y(-340)), (X(26), Y(-300)), (X(-26), Y(-300))]], '#2e3340', elev=4, seed=83, holes=[[(X(-13), Y(-332)), (X(13), Y(-332)), (X(17), Y(-308)), (X(-17), Y(-308))]])
    o.part(cv, [[(X(-12), Y(-328)), (X(12), Y(-328)), (X(15), Y(-310)), (X(-15), Y(-310))]], '#ffe9a8', elev=1, seed=84, shadow=0.1)
    return o

# ---------- 人偶 ----------
def pose(arms_L, arms_R, lean=0, legs=None):
    legs = legs or dict(L=[-5, -1, 0], R=[5, 1, 0])
    return body(dict(lean=lean, arms=dict(L=arms_L, R=arms_R), legs=legs))

def avatar(cv, city, cfg, joints, foot_xy, unit=300):
    """人偶放在畫布；腳底中心對 foot_xy。回傳遮罩（全畫面）與腳底 y。"""
    size = (900, 900); origin = (450, 360)
    lay = figure(KIT, city, dict(cfg, headScale=1.22), joints, unit=unit, size=size, origin=origin, U=unit / 400.0)
    al = lay.split()[3]; bb = al.getbbox()
    fx = (bb[0] + bb[2]) / 2; fy = bb[3] - 4
    pos = (int(foot_xy[0] - fx), int(foot_xy[1] - fy))
    full = Image.new('L', cv.size, 0); full.paste(al, pos)
    return lay, pos, full

def paste_avatar(cv, lay, pos, elev=7):
    from pose import cast
    cast(cv, lay, pos, elev=elev, strength=0.34)

# ---------- 小標籤 ----------
def chip(cv, xy, text, col, size=26):
    d = ImageDraw.Draw(cv, 'RGBA'); f = ImageFont.truetype(SANS, size)
    tw = d.textlength(text, font=f); x, y = xy; pad = 16
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + size + 16], radius=(size + 16) // 2, fill=(255, 250, 238, 235), outline=col, width=3)
    d.text((x + pad, y + 7), text, font=f, fill=col)

def title(cv, text, y=26, size=34, col=(60, 44, 40)):
    d = ImageDraw.Draw(cv); f = ImageFont.truetype(FONT_TC, size)
    tw = d.textlength(text, font=f); d.text(((cv.width - tw) / 2, y), text, font=f, fill=col)

def frame_out(cv, path, vignette=0.22, grain=0.02):
    a = np.asarray(cv.convert('RGB'), np.float32)
    h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a *= (1 - vignette * np.clip(d - 0.55, 0, 1)[..., None])
    a += np.random.RandomState(3).randn(h, w, 1).astype(np.float32) * 255 * grain * 0.5
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path)

def stool(cv, x, by, s=1.0):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    o.part(cv, [[(X(-34), Y(-78)), (X(34), Y(-78)), (X(34), Y(-62)), (X(-34), Y(-62))]], '#e0392d', elev=4, seed=91)
    for dx in (-28, 22): o.part(cv, [[(X(dx), Y(-62)), (X(dx + 9), Y(-62)), (X(dx + 9), Y(0)), (X(dx), Y(0))]], '#c22d22', elev=2, seed=92 + dx)
    o.part(cv, [[(X(-34), Y(-110)), (X(34), Y(-110)), (X(34), Y(-80)), (X(-34), Y(-80))]], '#e0392d', elev=4, seed=95)
    return o

def bench(cv, x, by, s=1.0):
    o = Obj(cv.size); X = lambda dx: x + dx * s; Y = lambda dy: by + dy * s
    o.part(cv, [[(X(-70), Y(-62)), (X(70), Y(-62)), (X(70), Y(-50)), (X(-70), Y(-50))]], '#6b8a5a', elev=4, seed=96)
    o.part(cv, [[(X(-70), Y(-112)), (X(70), Y(-112)), (X(70), Y(-72)), (X(-70), Y(-72))]], '#6b8a5a', elev=4, seed=97, holes=[[(X(-62), Y(-106)), (X(62), Y(-106)), (X(62), Y(-98)), (X(-62), Y(-98))], [(X(-62), Y(-90)), (X(62), Y(-90)), (X(62), Y(-82)), (X(-62), Y(-82))]])
    for dx in (-58, 50): o.part(cv, [[(X(dx), Y(-50)), (X(dx + 9), Y(-50)), (X(dx + 9), Y(0)), (X(dx), Y(0))]], '#2e3340', elev=2, seed=98 + dx)
    return o
