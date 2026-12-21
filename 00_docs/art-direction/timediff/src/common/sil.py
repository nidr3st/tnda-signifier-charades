from render2 import *
from layout import kc, ac, UN

def sil_of(city, cfg, joints, unit=UN):
    tmp = Image.new('RGB', (W, H)); lay, pos, mask = avatar(tmp, city, cfg, joints, (800, 640), unit)
    return mask   # 全畫面 L，腳底中心在 (800,640)

def shift_mask(m, dx, dy, scale=1.0, anchor=(800, 640)):
    w, h = m.size
    ax, ay = anchor
    if scale != 1.0:
        m = m.transform((w, h), Image.AFFINE, (1 / scale, 0, ax - ax / scale, 0, 1 / scale, ay - ay / scale), resample=Image.BICUBIC)
    return ImageChops.offset(m, int(dx), int(dy))

def window_cut(cv, inset, sil, rim=13, rim_col='#fbf2dc', seed=11, fill_level=None, plain=(60, 38, 56)):
    """在 cv 上把 sil（L）挖成窗：窗內放 inset（同尺寸 RGB），外圈一圈紙邊。fill_level（0-1）= 由下往上填滿，未填處是影子色。"""
    m = sil.point(lambda v: 255 if v > 110 else 0)
    bb = m.getbbox(); x0, y0, x1, y1 = bb
    body = inset.convert('RGB')
    if fill_level is not None:
        level_y = y1 - (y1 - y0) * fill_level
        # 紙波邊：填充面上緣是波浪形
        Wd, Hd = cv.size; arr = np.zeros((Hd, Wd), np.float32); yy, xx = np.mgrid[0:Hd, 0:Wd]
        edge = level_y + np.sin(xx / 17.0) * 5 + np.sin(xx / 7.0 + 1) * 2
        arr = (yy >= edge).astype(np.uint8) * 255
        fillm = Image.fromarray(arr, 'L').filter(ImageFilter.GaussianBlur(0.8))
        dark = R.paper_real(cv.size[0], cv.size[1], '#%02x%02x%02x' % plain, seed=seed, mott=0.03)
        body = Image.composite(body, dark, fillm)
        # 填充紙上緣的亮緣與投影
        up = ImageChops.offset(fillm, 0, -3); ed = ImageChops.subtract(up, fillm)
        a = np.asarray(body, np.float32); e = np.asarray(ed.filter(ImageFilter.GaussianBlur(1)), np.float32)[..., None] / 255
        a = a * (1 - e * 0.5) + np.array([250, 244, 226], np.float32) * e * 0.5
        body = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    # 窗內內陰影（牆的厚度往窗內投影，左上）
    inside = np.asarray(m, np.float32) / 255
    sh = np.asarray(ImageChops.offset(m, 7, 9).filter(ImageFilter.GaussianBlur(5)), np.float32) / 255
    lip = np.clip(inside - sh * inside, 0, 1)  # 左上邊緣內側暗
    lip = np.clip(inside * (1 - np.asarray(ImageChops.offset(m, 8, 10), np.float32) / 255), 0, 1)
    lipb = np.asarray(Image.fromarray((lip * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4)), np.float32)[..., None] / 255
    b = np.asarray(body, np.float32) * (1 - lipb * 0.38)
    body = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8))
    # 貼入窗內
    cv.paste(body, (0, 0), m.filter(ImageFilter.GaussianBlur(0.5)))
    # 外圈紙邊（比牆高一層的米色紙框）
    outer = m.filter(ImageFilter.MaxFilter(2 * rim + 1)).filter(ImageFilter.GaussianBlur(1.2))
    ring = ImageChops.subtract(outer, m)
    ringfill = R.paper_real(cv.size[0], cv.size[1], rim_col, seed=seed + 2, mott=0.03)
    R.place_real(cv, ring, ringfill, elev=7, seed=seed)
    return cv

def place_sil(base_mask, cx, feet_y, scale, canvas_size):
    bb = base_mask.getbbox(); crop = base_mask.crop(bb)
    w, h = crop.size; nw, nh = int(w * scale), int(h * scale)
    crop = crop.resize((nw, nh), Image.LANCZOS)
    out = Image.new('L', canvas_size, 0)
    # base 的腳底中心 x=800 → bbox 內的 x 位置
    fx = (800 - bb[0]) * scale
    out.paste(crop, (int(cx - fx), int(feet_y - nh)))
    return out
