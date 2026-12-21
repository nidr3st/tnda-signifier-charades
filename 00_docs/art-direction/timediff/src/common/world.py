from stage import *
import numpy as np

SEAM = 800

def stitches(cv, x=SEAM, y0=0, y1=900, dash=26, gap=16, col=(250, 240, 214)):
    d = ImageDraw.Draw(cv, 'RGBA')
    y = y0 + 6
    while y < y1:
        d.line([(x + 2, y + 2), (x + 2, y + dash + 2)], fill=(30, 20, 30, 110), width=5)
        d.line([(x, y), (x, y + dash)], fill=col + (255,), width=4)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(60, 40, 40, 200)); d.ellipse([x - 3, y + dash - 3, x + 3, y + dash + 3], fill=(60, 40, 40, 200))
        y += dash + gap
    return cv

def crease(cv, x=SEAM):
    a = np.asarray(cv, np.float32); w = 14
    ramp = np.zeros(cv.width, np.float32)
    for i in range(w): ramp[x + i] = (1 - i / w) ** 2 * 0.22
    for i in range(w): ramp[x - 1 - i] = (1 - i / w) ** 2 * 0.10
    a *= (1 - ramp[None, :, None]); return Image.fromarray(a.astype(np.uint8))

def outline_dashes(mask, cv, col=(252, 246, 228), dash=11):
    m = mask.point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.MaxFilter(15))
    ed = ImageChops.subtract(m, m.filter(ImageFilter.MinFilter(7)))
    e = np.asarray(ed, np.float32) / 255
    h, w = e.shape; yy, xx = np.mgrid[0:h, 0:w]
    dm = (((xx + yy) // dash) % 2 == 0).astype(np.float32)
    e = e * dm
    e = np.asarray(Image.fromarray((e * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)), np.float32)[..., None] / 255
    a = np.asarray(cv, np.float32)
    a = a * (1 - e * 0.35)  # 暗縫線陰影
    sh = np.roll(e, (1, 1), axis=(0, 1))
    a = a * (1 - sh * 0.25) * 1.0
    a = a * (1 - e) + np.array(col, np.float32) * e
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def open_patch(cv, inter, cream=(252, 240, 208)):
    m = inter.point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.0))
    a = np.asarray(cv, np.float32); mm = np.asarray(m, np.float32)[..., None] / 255
    # 切開露出的亮紙（保留一點地板紋理）
    out = a * (1 - mm * 0.8) + np.array(cream, np.float32) * mm * 0.8
    # 內陰影：切口厚度（左上受光，右下內壁受陰）
    off = ImageChops.offset(m, 4, 5); rim = np.asarray(ImageChops.subtract(m, off), np.float32)[..., None] / 255
    out = out * (1 - rim * 0.28)
    hi = np.asarray(ImageChops.subtract(off, m), np.float32)[..., None] / 255
    out = out * (1 - hi * 0.10)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), m

def render(objs, avatars, LK, LA, mode='tape', k_mul=(1.06, 0.93, 0.80), a_mul=(0.90, 0.97, 1.08), strength=0.82, extra=None, chips=True, stitch_overlap=False, base=None, shadow_tints=((80, 38, 62), (34, 52, 100))):
    """objs: [(side, fn, x, by, s)]; avatars: [(side, city, cfg, joints, foot_xy, unit)]."""
    if base is None: base = make_base(k_mul, a_mul); base = light_wash(base)
    tmp = base.copy(); items = []
    for side, fn, x, by, s in objs:
        o = fn(tmp, x, by, s); items.append((side, o, by))
    avs = []
    for side, city, cfg, joints, foot, unit in avatars:
        lay, pos, mask = avatar(tmp, city, cfg, joints, foot, unit); avs.append((side, lay, pos, mask, foot[1]))
    cv = base
    if mode == 'tape': cv = tape(cv)
    sK = Image.new('L', cv.size, 0); sA = Image.new('L', cv.size, 0)
    def clip(side, s):
        if mode == 'tape': return clip_half(s, 0, 800) if side == 'K' else clip_half(s, 800, 1600)
        return s
    for side, o, by in items:
        L = LK if side == 'K' else LA
        s = clip(side, ground_shadow(o.mask, by, L[0], L[1]))
        if side == 'K': sK = ImageChops.lighter(sK, s)
        else: sA = ImageChops.lighter(sA, s)
    for side, lay, pos, mask, by in avs:
        L = LK if side == 'K' else LA
        s = clip(side, ground_shadow(mask, by, L[0], L[1]))
        if side == 'K': sK = ImageChops.lighter(sK, s)
        else: sA = ImageChops.lighter(sA, s)
    cv = apply_shadow(cv, sK, shadow_tints[0], strength, seed=1)
    cv = apply_shadow(cv, sA, shadow_tints[1], strength, seed=2)
    cv = rim_of(sK, cv, amt=0.16); cv = rim_of(sA, cv, amt=0.16)
    if stitch_overlap:
        inter = ImageChops.darker(sK, sA)
        cv, pm = open_patch(cv, inter)
        cv = outline_dashes(pm, cv, dash=11)
    # 物件／人偶 依 by 排序貼上
    order = []
    for (side, fn, x, by, s) in objs: order.append((by, 'o', (fn, x, by, s)))
    for (side, lay, pos, mask, by) in avs: order.append((by, 'a', (lay, pos)))
    order.sort(key=lambda t: t[0])
    for by, kind, d in order:
        if kind == 'o': d[0](cv, d[1], d[2], d[3])
        else: paste_avatar(cv, d[0], d[1])
    if mode != 'tape':
        cv = crease(cv); cv = stitches(cv)
    if extra: cv = extra(cv)
    if chips and chips != 'none':
        chip(cv, (28, 24), '高雄  15:30', (47, 95, 168))
        chip(cv, (1600 - 28 - 230, 24), '阿姆斯特丹  08:30', (184, 79, 22))
    return cv, sK, sA, avs
