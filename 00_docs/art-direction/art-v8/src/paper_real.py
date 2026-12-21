"""v9 擬真紙材：纖維筆畫、厚度斜面（高度場打光）、毛邊、接觸陰影。供 paper.sheet 替換使用。"""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
import paper as P

def fibers(w, h, seed, n_per_mpx=7000, length=(10, 40), strength=0.07):
    """隨機短彎纖維（亮、暗各半），畫在 4x 以上取樣的灰階圖上。回傳 -1..1 的 float 圖。"""
    r = np.random.RandomState(seed)
    S = 2
    im = Image.new('L', (w * S, h * S), 128); d = ImageDraw.Draw(im)
    n = int(w * h / 1e6 * n_per_mpx) + 40
    for _ in range(n):
        x, y = r.uniform(0, w * S), r.uniform(0, h * S)
        a = r.uniform(0, math.pi); L = r.uniform(*length) * S; curv = r.uniform(-0.05, 0.05)
        pts = []
        for k in range(6):
            pts.append((x, y)); x += math.cos(a) * L / 6; y += math.sin(a) * L / 6; a += curv * 3
        d.line(pts, fill=int(128 + r.choice([-1, 1]) * r.uniform(30, 90)), width=1)
    im = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.4))
    return (np.asarray(im, np.float32) - 128) / 128

def paper_real(w, h, color, seed=1, mott=0.05, fiber=1.0, tooth=0.025):
    base = np.zeros((h, w, 3), np.float32) + np.array(P.hexc(color) if isinstance(color, str) else color, np.float32)
    big = P._noise(w, h, 140, seed) * 0.5 + P._noise(w, h, 40, seed + 7) * 0.35 + P._noise(w, h, 12, seed + 5) * 0.15
    fb = fibers(w, h, seed + 21) * fiber * 0.14
    r = np.random.RandomState(seed + 4)
    g = r.randn(h, w).astype(np.float32)
    g = np.asarray(Image.fromarray(np.clip(g * 40 + 128, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32)
    g = (g - 128) / 40 * tooth
    t = 1 + big * mott * 2 + fb + g
    # 纖維稍微帶暖色（白纖維），暗處帶冷：用亮度差微調色相
    rgb = base * t[..., None]
    rgb[..., 0] += fb * 8; rgb[..., 2] -= fb * 5
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), 'RGB')

def place_real(canvas, mask, fill, elev=6, light=(-1, -1), shadow=1.0, origin=(0, 0), thick=2.2, fuzz=0.9, seed=1, **kw):
    W, H = mask.size
    bb = mask.getbbox()
    if not bb: return canvas
    pad = int(elev * 3 + 14)
    x0, y0 = max(0, bb[0] - pad), max(0, bb[1] - pad); x1, y1 = min(W, bb[2] + pad), min(H, bb[3] + pad)
    m = mask.crop((x0, y0, x1, y1)); f = fill.crop((x0, y0, x1, y1)).convert('RGB')
    cx0, cy0 = x0 + origin[0], y0 + origin[1]
    cw, ch = canvas.size
    if cx0 < 0 or cy0 < 0 or cx0 + m.width > cw or cy0 + m.height > ch:
        nx0, ny0 = max(0, cx0), max(0, cy0); nx1, ny1 = min(cw, cx0 + m.width), min(ch, cy0 + m.height)
        if nx1 <= nx0 or ny1 <= ny0: return canvas
        m = m.crop((nx0 - cx0, ny0 - cy0, nx1 - cx0, ny1 - cy0)); f = f.crop((nx0 - cx0, ny0 - cy0, nx1 - cx0, ny1 - cy0)); cx0, cy0 = nx0, ny0
    w, h = m.size
    A = np.asarray(m, np.float32) / 255
    # 毛邊：沿邊緣用高頻噪聲侵蝕 alpha（切口不是理想直線，纖維會翹起）
    r = np.random.RandomState(seed + 9)
    nz = (P._noise(w, h, 2, seed + 13) * 0.6 + P._noise(w, h, 6, seed + 17) * 1.0) * 2
    edge = np.clip(1 - np.abs(np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255 - 0.5) * 2, 0, 1)
    A = np.clip(A + nz * edge * fuzz * 0.55, 0, 1)
    m = Image.fromarray((A * 255).astype(np.uint8))
    sx, sy = -light[0], -light[1]
    # 陰影：寬柔遠影 + 中距影 + 極窄接觸暗線（紙貼底面處最暗）
    def sh(dx, dy, blur, a):
        s = P._shift(m, dx, dy).filter(ImageFilter.GaussianBlur(blur)); return np.asarray(s, np.float32) / 255 * a * shadow
    S = 1 - (1 - sh(sx * elev * 1.3, sy * elev * 1.9, elev * 1.4 + 1, 0.30)) * (1 - sh(sx * elev * 0.5, sy * elev * 0.8, elev * 0.5 + 0.6, 0.30)) * (1 - sh(sx * 0.8, sy * 1.0, 0.7, 0.45))
    reg = np.asarray(canvas.crop((cx0, cy0, cx0 + w, cy0 + h)).convert('RGB'), np.float32)
    shade = np.array([22, 16, 38], np.float32)
    reg = reg * (1 - S[..., None]) + shade * S[..., None] * 0.9 * 0 + reg * 0  # placeholder replaced below
    reg = np.asarray(canvas.crop((cx0, cy0, cx0 + w, cy0 + h)).convert('RGB'), np.float32)
    reg = reg * (1 - 0.82 * S[..., None]) + shade * 0.82 * S[..., None] * 0.35 * 0 + reg * 0
    reg = np.asarray(canvas.crop((cx0, cy0, cx0 + w, cy0 + h)).convert('RGB'), np.float32) * (1 - S[..., None] * 0.85)
    # 高度場打光：高度＝alpha 模糊；斜面（厚度）在朝光側變亮、背光側變暗
    Hf = np.asarray(m.filter(ImageFilter.GaussianBlur(thick)), np.float32) / 255
    gy, gx = np.gradient(Hf)
    lit = -(gx * light[0] + gy * light[1]) / math.hypot(*light)   # 朝光斜面 >0
    bevel = np.clip(lit * 3.2, -1, 1)
    body = np.asarray(f, np.float32)
    inner = np.clip(A, 0, 1)[..., None]
    body = body * (1 + bevel[..., None] * 0.30)
    # 切口側面：邊緣一圈淺色紙芯（紙的剖面比表面更白、更粗糙）
    core = np.clip(1 - np.asarray(m.filter(ImageFilter.MinFilter(3)), np.float32) / 255, 0, 1) * A  # 最外 1px
    body = body * (1 - core[..., None] * 0.55) + np.array([248, 242, 228], np.float32) * core[..., None] * 0.55
    # 內側微暗：紙靠近邊緣處略微下沉的環境遮蔽
    ao = np.clip(1 - np.asarray(m.filter(ImageFilter.GaussianBlur(5)), np.float32) / 255, 0, 1) * 0.10
    body = body * (1 - ao[..., None])
    out = reg * (1 - inner) + np.clip(body, 0, 255) * inner
    canvas.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), (cx0, cy0))
    return canvas

def sheet_real(canvas, polys, color, elev=6, holes=(), seed=1, border=0, mott=0.05, pattern=None, shadow=1.0, **kw):
    xs = [x for p in polys for x, y in p]; ys = [y for p in polys for x, y in p]
    pad = int(elev * 3 + 14)
    x0, y0 = int(min(xs)) - pad, int(min(ys)) - pad; x1, y1 = int(max(xs)) + pad, int(max(ys)) + pad
    w, h = x1 - x0, y1 - y0
    s = lambda Q: [(x - x0, y - y0) for x, y in Q]
    m = P.mask_from((w, h), [s(p) for p in polys], [s(p) for p in holes])
    f = paper_real(w, h, color, seed, mott)
    if pattern: f = pattern(f, m)
    return place_real(canvas, m, f, elev=elev, shadow=shadow, origin=(x0, y0), seed=seed)
