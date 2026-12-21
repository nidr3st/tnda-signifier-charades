import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
REFS = '/mnt/project-files/collage-style/avatar-kit/style-refs/'

def load(name, size):
    im = Image.open(REFS + name).convert('RGB'); w, h = size
    r = max(w / im.width, h / im.height); im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def grade(im, warm=0.10, sat=0.85, lift=14, grain=0.03, seed=3):
    """片段卡用：保留照片，只把色調拉向紙調（略降飽和、暖、提暗部）＋紙纖維。"""
    a = np.asarray(im, np.float32)
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * sat
    a = a + lift * (1 - a / 255.0)
    a[..., 0] *= 1 + warm; a[..., 2] *= 1 - warm * 0.8
    r = np.random.RandomState(seed).randn(*a.shape[:2]).astype(np.float32)
    a *= (1 + r * grain)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def paper_layers(im, ramp, cuts=(0.16, 0.36, 0.58, 0.80), smooth=2.2, open_r=5, min_area=0):
    """照片轉紙層：亮度分 5 層，每層是一張色紙（前一層疊在後一層上）。
    回傳 [(mask, color)]，由暗到亮；第一層為整張底紙。"""
    g = im.convert('L'); g = ImageOps.autocontrast(g, cutoff=1) if 'ImageOps' in globals() else g
    g = g.filter(ImageFilter.GaussianBlur(smooth))
    arr = np.asarray(g, np.float32)
    ths = [np.quantile(arr, c) for c in cuts]
    out = [(Image.new('L', im.size, 255), ramp[0])]
    for t, c in zip(ths, ramp[1:]):
        m = Image.fromarray(((arr >= t) * 255).astype(np.uint8))
        m = m.filter(ImageFilter.GaussianBlur(open_r)).point(lambda v: 255 if v > 128 else 0)   # 平滑輪廓
        m = m.filter(ImageFilter.MedianFilter(5))
        out.append((m, c))
    return out
from PIL import ImageOps

def accent_mask(im, smin=0.42, vmin=0.45, blur=3.0, hue_lo=-1, hue_hi=2):
    hsv = np.asarray(im.convert('HSV'), np.float32) / 255
    m = ((hsv[..., 1] > smin) & (hsv[..., 2] > vmin)).astype(np.uint8) * 255
    m = Image.fromarray(m).filter(ImageFilter.GaussianBlur(blur)).point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.MedianFilter(5))
    return m

def collage_photo(im, ramp, accent=('#ff6b8e', '#ffd23f'), cuts=(0.14, 0.32, 0.52, 0.74), smooth=1.8, open_r=3.6, elev=4, seed=1):
    """整套：亮度紙層＋飽和度點綴紙（保留畫面中真正有顏色的東西）。回傳 RGB。"""
    W, H = im.size
    cv = Image.new('RGB', (W, H), (0, 0, 0))
    for i, (m, c) in enumerate(paper_layers(im, ramp, cuts, smooth, open_r)):
        place(cv, m, paper(W, H, c, seed + i), elev=elev if i else 0, shadow=1.0)
    hsv = np.asarray(im.convert('HSV'), np.float32)
    am = accent_mask(im)
    # 依色相分兩種點綴紙：暖色（紅橘）→ accent[0]，黃綠→ accent[1]
    hue = hsv[..., 0] / 255 * 360
    warm = Image.fromarray((np.asarray(am) > 0) & ((hue < 30) | (hue > 330)) * 255 if False else (((np.asarray(am) > 0) & ((hue < 32) | (hue > 330))) * 255).astype(np.uint8))
    yel = Image.fromarray((((np.asarray(am) > 0) & (hue >= 32) & (hue < 80)) * 255).astype(np.uint8))
    for m, c, s in ((warm, accent[0], 50), (yel, accent[1], 60)):
        m = m.filter(ImageFilter.MaxFilter(3))
        if m.getbbox(): place(cv, m, paper(W, H, c, seed + s), elev=elev + 1, shadow=1.0)
    return cv
