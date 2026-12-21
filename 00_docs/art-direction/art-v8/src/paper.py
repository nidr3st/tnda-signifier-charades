"""v8 紙雕光影 繪製函式庫（PIL + numpy，只供評估與產生造型庫素材）。
規則（來自參考對應）：單一光源左上；每張紙＝接觸陰影＋遠投陰影；邊緣有亮緣與暗緣；紙面有大尺度斑駁＋細纖維；
切口以直線為主、轉角略不規則（不是整圈波浪）。
"""
import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

FONT = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
def font(sz): return ImageFont.truetype(FONT, sz)

def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

# ---------- 紙面 ----------
_rng_cache = {}
def _noise(w, h, cell, seed):
    r = np.random.RandomState(seed)
    gw, gh = max(2, w // cell + 2), max(2, h // cell + 2)
    g = r.rand(gh, gw).astype(np.float32)
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((gw * cell, gh * cell), Image.BICUBIC)
    return np.asarray(im.crop((0, 0, w, h)), dtype=np.float32) / 255 - 0.5

def paper(w, h, color, seed=1, mott=0.028, fiber=0.03):
    """回傳 RGB 紙面。mott＝大塊斑駁；fiber＝細纖維。"""
    base = np.zeros((h, w, 3), np.float32) + np.array(hexc(color) if isinstance(color, str) else color, np.float32)
    n = _noise(w, h, 90, seed) * 0.6 + _noise(w, h, 28, seed + 7) * 0.4
    r = np.random.RandomState(seed + 3)
    f = r.randn(h, w).astype(np.float32)
    fim = Image.fromarray(np.clip(f * 40 + 128, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
    f = (np.asarray(fim, np.float32) - 128) / 40
    # 少量橫向纖維線
    streak = _noise(w, h, 3, seed + 11)
    streak = np.asarray(Image.fromarray(np.clip(streak * 255 + 128, 0, 255).astype(np.uint8)).resize((w, max(2, h // 9)), Image.BILINEAR).resize((w, h), Image.BILINEAR), np.float32) / 255 - 0.5
    t = 1 + n * mott * 2 + f * fiber + streak * 0.02
    return Image.fromarray(np.clip(base * t[..., None], 0, 255).astype(np.uint8), 'RGB')

# ---------- 切口 ----------
def cut_poly(pts, amp=1.6, step=34, seed=1, corner=2.2):
    """直線為主，沿邊每 step px 以小幅位移；轉角額外位移。回傳新點列。"""
    rnd = random.Random(seed)
    out = []
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        a = (a[0] + rnd.uniform(-corner, corner), a[1] + rnd.uniform(-corner, corner))
        L = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, int(L // step))
        nx, ny = (-(b[1] - a[1]) / (L or 1), (b[0] - a[0]) / (L or 1))
        for j in range(k):
            t = j / k
            d = 0 if j == 0 else rnd.uniform(-amp, amp)
            out.append((a[0] + (b[0] - a[0]) * t + nx * d, a[1] + (b[1] - a[1]) * t + ny * d))
    return out

def rrect_pts(x0, y0, x1, y1, r=0, n=5):
    if r <= 0: return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    pts = []
    for (cx, cy, a0) in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def ellipse_pts(cx, cy, rx, ry, n=48, wob=0.0, seed=1):
    rnd = random.Random(seed)
    return [(cx + rx * (1 + rnd.uniform(-wob, wob)) * math.cos(2 * math.pi * i / n), cy + ry * (1 + rnd.uniform(-wob, wob)) * math.sin(2 * math.pi * i / n)) for i in range(n)]

def mask_from(size, polys, holes=(), ss=1):
    """polys: 多邊形列表（填滿）；holes：挖空。回傳 L 遮罩（size×ss 再縮回）。"""
    W, H = size
    m = Image.new('L', (W * 4, H * 4), 0)
    d = ImageDraw.Draw(m)
    for p in polys: d.polygon([(x * 4, y * 4) for x, y in p], fill=255)
    for p in holes: d.polygon([(x * 4, y * 4) for x, y in p], fill=0)
    return m.resize((W, H), Image.LANCZOS)

# ---------- 貼紙合成 ----------
def _shift(img, dx, dy):
    out = Image.new(img.mode, img.size, 0)
    out.paste(img, (int(round(dx)), int(round(dy))))
    return out

def place(canvas, mask, fill, elev=6, border=0, border_color='#f6f0e2', light=(-1, -1), rim=True, shadow=1.0, origin=(0, 0)):
    """把 fill（RGB，與 mask 同尺寸）貼到 canvas（RGB）的 origin。elev＝紙離底面的高度 px。
    border＞0 時外加紙白邊（貼紙）。回傳 canvas（原地修改）。"""
    W, H = mask.size
    pad = int(elev * 3 + border + 12)
    bb = mask.getbbox()
    if not bb: return canvas
    x0, y0, x1, y1 = bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    m = mask.crop((x0, y0, x1, y1)); f = fill.crop((x0, y0, x1, y1))
    cx0, cy0 = x0 + origin[0], y0 + origin[1]
    # 與畫布邊界裁切
    cw, ch = canvas.size
    if cx0 < 0 or cy0 < 0 or cx0 + m.width > cw or cy0 + m.height > ch:
        nx0, ny0 = max(0, cx0), max(0, cy0); nx1, ny1 = min(cw, cx0 + m.width), min(ch, cy0 + m.height)
        if nx1 <= nx0 or ny1 <= ny0: return canvas
        m = m.crop((nx0 - cx0, ny0 - cy0, nx1 - cx0, ny1 - cy0)); f = f.crop((nx0 - cx0, ny0 - cy0, nx1 - cx0, ny1 - cy0)); cx0, cy0 = nx0, ny0
    region = canvas.crop((cx0, cy0, cx0 + m.width, cy0 + m.height)).convert('RGBA')
    sx, sy = -light[0], -light[1]  # 陰影方向（光從左上 → 影往右下）
    full = m
    if border > 0:
        full = m.filter(ImageFilter.MaxFilter(1 + 2 * border)) if border <= 3 else m.filter(ImageFilter.GaussianBlur(border * 0.7)).point(lambda v: 255 if v > 40 else 0)
    # 遠投陰影
    if shadow > 0 and elev > 0:
        far = _shift(full, sx * elev * 1.1, sy * elev * 1.6).filter(ImageFilter.GaussianBlur(elev * 1.1 + 1))
        far = far.point(lambda v: int(v * 0.38 * shadow))
        region = Image.alpha_composite(region, Image.merge('RGBA', (Image.new('L', far.size, 20), Image.new('L', far.size, 14), Image.new('L', far.size, 40), far)))
        near = _shift(full, sx * 1.2, sy * 2.0).filter(ImageFilter.GaussianBlur(1.3)).point(lambda v: int(v * 0.42 * shadow))
        region = Image.alpha_composite(region, Image.merge('RGBA', (Image.new('L', near.size, 20), Image.new('L', near.size, 14), Image.new('L', near.size, 40), near)))
    # 白邊
    if border > 0:
        wb = Image.new('RGB', m.size, hexc(border_color) if isinstance(border_color, str) else border_color)
        region = Image.alpha_composite(region, Image.merge('RGBA', (*wb.split(), full)))
    # 本體
    body = Image.merge('RGBA', (*f.split(), m))
    region = Image.alpha_composite(region, body)
    # 亮緣（朝光的邊）與暗緣（背光邊）
    if rim:
        lt = ImageChops.subtract(m, _shift(m, -sx * 1.6, -sy * 1.6))   # 朝光邊（左上緣）
        lt = ImageChops.multiply(lt, m).point(lambda v: int(v * 0.55))
        dk = ImageChops.subtract(m, _shift(m, sx * 1.6, sy * 1.6))     # 背光邊（右下緣）
        dk = ImageChops.multiply(dk, m).point(lambda v: int(v * 0.30))
        region = Image.alpha_composite(region, Image.merge('RGBA', (Image.new('L', m.size, 255), Image.new('L', m.size, 250), Image.new('L', m.size, 238), lt)))
        region = Image.alpha_composite(region, Image.merge('RGBA', (Image.new('L', m.size, 30), Image.new('L', m.size, 20), Image.new('L', m.size, 20), dk)))
    canvas.paste(region.convert('RGB'), (cx0, cy0))
    return canvas

def sheet(canvas, polys, color, elev=6, holes=(), seed=1, border=0, mott=0.06, pattern=None, rim=True, border_color='#f6f0e2', shadow=1.0):
    """畫一張紙（多邊形）。只在該紙的包圍盒內運算。pattern(fill_img, mask)->fill_img 可疊花紋。"""
    xs = [x for p in polys for x, y in p]; ys = [y for p in polys for x, y in p]
    pad = int(elev * 3 + border + 14)
    x0, y0 = int(min(xs)) - pad, int(min(ys)) - pad
    x1, y1 = int(max(xs)) + pad, int(max(ys)) + pad
    w, h = x1 - x0, y1 - y0
    sh = lambda P: [(x - x0, y - y0) for x, y in P]
    m = mask_from((w, h), [sh(p) for p in polys], [sh(p) for p in holes])
    f = paper(w, h, color, seed, mott)
    if pattern: f = pattern(f, m)
    return place(canvas, m, f, elev=elev, border=border, rim=rim, border_color=border_color, shadow=shadow, origin=(x0, y0))

def textline(canvas, xy, s, size, color='#1b2a5a', anchor='la'):
    d = ImageDraw.Draw(canvas); d.text(xy, s, font=font(size), fill=hexc(color) if isinstance(color, str) else color, anchor=anchor)
