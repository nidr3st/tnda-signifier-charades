import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
B = '/mnt/project-files/art-v8/'
SERIF = B + 'fonts/NotoSerifTC.ttf'
SANS = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'

def serif(sz, w=900):
    f = ImageFont.truetype(SERIF, sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f

def finish(im, glow=(0.8, 0.15), glow_color=(255, 214, 150), vig=0.28, grain=0.025, seed=1):
    """全局光影：左上暖光、四周暗角、紙張顆粒。皆為程式可做（疊在最後一層）。"""
    im = im.convert('RGB'); w, h = im.size
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    gx, gy = glow[0] * w * 0 + 0.12 * w, 0.08 * h
    d = np.sqrt(((xx - gx) / w) ** 2 + ((yy - gy) / h) ** 2)
    g = np.clip(1 - d / 0.9, 0, 1) ** 2 * 0.22
    a = a + g[..., None] * (np.array(glow_color, np.float32) - a) * 0.9
    cx, cy = w / 2, h / 2
    v = np.sqrt(((xx - cx) / (w / 2)) ** 2 + ((yy - cy) / (h / 2)) ** 2) / 1.41
    a = a * (1 - vig * np.clip(v, 0, 1) ** 2.2)[..., None]
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 255 * grain, (h, w, 1)).astype(np.float32)
    a = a + n
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def fit(im, w=None, h=None):
    r = (w / im.width) if w else (h / im.height)
    return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)

def framed(im, pad=14, shadow=26):
    """像貼在紙板上的作品：白邊＋落影"""
    W, H = im.width + pad * 2, im.height + pad * 2
    out = Image.new('RGBA', (W + shadow * 2, H + shadow * 2), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([shadow + 6, shadow + 12, shadow + W + 6, shadow + H + 12], fill=(20, 20, 40, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); out.alpha_composite(sh)
    ImageDraw.Draw(out).rectangle([shadow, shadow, shadow + W, shadow + H], fill=(250, 244, 230, 255))
    out.paste(im.convert('RGB'), (shadow + pad, shadow + pad)); return out

def main():
    # 1 對場景做全局光影
    k = finish(Image.open(B + 'boards/05_高雄早晨街景_v8.png'), glow_color=(255, 214, 150), seed=3)
    a = finish(Image.open(B + 'boards/06_阿姆斯特丹運河_v8.png'), glow_color=(255, 200, 150), vig=0.34, seed=4)
    os.makedirs(B + 'versions', exist_ok=True)
    k.save(B + 'versions/scene_khh_finished.png'); a.save(B + 'versions/scene_ams_finished.png')
    ar = finish(Image.open(B + 'boards/08_抵達的一刻四格_v8.png'), glow_color=(255, 224, 170), vig=0.18, seed=5)
    cd = Image.open(B + 'boards/07_片段卡_v8.png'); av = Image.open(B + 'boards/02_人偶多款組合_v8.png')
    # 2 展示板 3200 x 2400
    W, H = 3200, 3280
    bg = Image.new('RGB', (W, H), (27, 42, 90))
    # 淡淡的點點板底紋
    d = ImageDraw.Draw(bg)
    for y in range(40, H, 56):
        for x in range(40, W, 56): d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(38, 56, 112))
    bg = finish(bg, vig=0.35, grain=0.02, glow_color=(255, 214, 150), seed=7).convert('RGBA')
    d = ImageDraw.Draw(bg)
    # 標題
    d.text((120, 90), '訪客完成對方城市的一天', font=serif(120), fill=(255, 240, 214))
    d.text((124, 245), 'SIGNIFIER City to City  ·  美術 v8「紙雕光影」第一版展示板', font=ImageFont.truetype(SANS, 38), fill=(255, 198, 154))
    # 色票條
    cols = ['#ffc59a', '#12a99b', '#ff6b8e', '#ffd23f', '#1b2a5a', '#a8452f', '#e0a82e', '#2f5fa8']
    for i, c in enumerate(cols):
        x = 2300 + i * 100
        d.rounded_rectangle([x, 120, x + 84, 204], 10, fill=c, outline=(250, 244, 230), width=3)
    d.text((2300, 214), '高雄 桃·青·粉·黃·墨藍', font=ImageFont.truetype(SANS, 26), fill=(255, 240, 214))
    d.text((2300, 250), '阿姆斯特丹 磚·暗磚·芥黃·代爾夫特藍', font=ImageFont.truetype(SANS, 26), fill=(255, 240, 214))
    def put(im, x, y, cap, cw=None):
        f = framed(im); bg.alpha_composite(f, (x, y))
        d2 = ImageDraw.Draw(bg); d2.text((x + 30, y + f.height - 2), cap, font=ImageFont.truetype(SANS, 34), fill=(255, 240, 214))
        return f
    f1 = put(fit(k, w=1400), 90, 340, '① 高雄早晨街景：左上光、豆漿店亮、人偶遞傘')
    f2 = put(fit(a, w=1400), 1640, 340, '② 阿姆斯特丹運河：磚紅＋代爾夫特藍、單車與拱橋')
    y2 = 340 + f1.height + 60
    f3 = put(fit(ar, w=900), 90, y2, '③ 抵達的一刻：照片→5 層同色系紙→人偶走進畫面')
    f4 = put(fit(cd, w=1500), 1170, y2, '④ 片段卡')
    y3 = y2 + f4.height + 20
    f5 = put(fit(av, w=1500), 90, y3, '⑤ 人偶：肢段單色、上衣花紋、鉚釘關節')
    rules = ['紙雕光影 5 條規則', '1  每張紙兩層影：近的硬、遠的軟', '2  單一光源在左上，右下緣偏暗', '3  每畫面一個主色家族＋1–2 個重點色', '4  人偶最飽和，背景混 28% 紙白', '5  照片→5 層同色系紙＋飽和度重點紙', '字體：Noto Serif TC Black（SIL OFL）']
    for i, t in enumerate(rules):
        d.text((1700, y3 + 80 + i * 70), t, font=serif(46) if i == 0 else ImageFont.truetype(SANS, 38), fill=(255, 198, 154) if i == 0 else (255, 240, 214))
    d.text((120, H - 110), '全部圖形為程式自繪（可進成品）。測試照片授權未確認，僅供內部檢視；不含任何第三方素材。', font=ImageFont.truetype(SANS, 32), fill=(255, 198, 154))
    out = bg.convert('RGB'); out.save(B + 'boards/00_展示板_v1.png'); print(out.size, f1.size, f3.size, f4.size, f5.size, y2, y3)

if __name__ == '__main__': main()
