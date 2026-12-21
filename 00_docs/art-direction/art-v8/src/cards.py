import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
from photo import *
from parts import solve_alpha

def card_rgba(photo, time_s, cap, accent, tape, seed=1, size=(380, 470)):
    W, H = size
    def draw(cv):
        # 卡片本體：米白紙，底緣微撕
        body = cut_poly([(10, 10), (W - 10, 10), (W - 10, H - 14), (10, H - 14)], amp=1.2, step=36, seed=seed, corner=1.6)
        bot = [(10, H - 40), (W - 10, H - 40)] + [(W - 10 - i * (W - 20) / 14, H - 14 + (3 if i % 2 else -3) * ((seed + i) % 3 - 1)) for i in range(15)]
        sheet(cv, [body], '#f4ecd9', elev=3, seed=seed, shadow=0.7)
        # 照片：貼在卡片上的另一張紙（保留原照片）
        px0, py0, px1, py1 = 28, 28, W - 28, 28 + int((W - 56) * 0.72)
        m = mask_from((W, H), [cut_poly(rrect_pts(px0, py0, px1, py1), 0.9, 40, seed + 3, 1.4)])
        f = Image.new('RGB', (W, H), (240, 232, 215)); f.paste(photo.resize((px1 - px0, py1 - py0), Image.LANCZOS), (px0, py0))
        place(cv, m, f, elev=2.5, shadow=0.8)
        # 文字
        textline(cv, (30, py1 + 22), time_s, 64, '#1b2a5a', 'la')
        textline(cv, (32, py1 + 96), cap, 24, '#4a557a', 'la')
        sheet(cv, [[(30, H - 52), (W - 30, H - 52), (W - 30, H - 44), (30, H - 44)]], accent, elev=1, seed=seed + 5, shadow=0.4)
        # 膠帶
        tp = [(W / 2 - 52, -2), (W / 2 + 52, 6), (W / 2 + 48, 40), (W / 2 - 56, 32)]
        sheet(cv, [tp], tape, elev=1.5, seed=seed + 8, shadow=0.5, mott=0.0, rim=False)
    return solve_alpha(draw, size)

def board(out, sizes=(1500, 620)):
    W, H = sizes
    cv = paper(W, H, '#1f4663', 5, mott=0.03)
    d = ImageDraw.Draw(cv)
    for yy in range(14, H, 28):
        for xx in range(14 + (yy // 28 % 2) * 14, W, 28): d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=(44, 82, 110))
    cards = [('pier2.jpg', '07:50', '組員拍的早晨', '#ff9a3c', '#ffd23f', -3.0, 40), ('harbor.jpg', '08:12', '港邊的貨輪', '#12a99b', '#ff9aa8', 1.6, 540), ('tuntex.jpg', '09:05', '路口的紅燈', '#ff6b8e', '#9bd6cf', -1.2, 1030)]
    for i, (fn, t, cap, ac, tape, rot, x) in enumerate(cards):
        ph = grade(load(fn, (324, 234)))
        c = card_rgba(ph, t, cap, ac, tape + 'cc' if False else tape, seed=10 + i)
        c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
        m = c.split()[3]; f = Image.new('RGB', c.size, (0, 0, 0)); f.paste(c.convert('RGB'))
        # 已含接觸陰影；再加整張卡的遠投陰影
        P = 50; cw, ch = c.width + 2 * P, c.height + 2 * P
        reg = cv.crop((x - P, 60 - P, x - P + cw, 60 - P + ch)).convert('RGBA')
        big = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); big.paste(c, (P, P))
        sh = Image.new('L', (cw, ch), 0); sh.paste(m, (P + 9, P + 15)); sh = sh.filter(ImageFilter.GaussianBlur(11)).point(lambda v: int(v * 0.42))
        reg = Image.alpha_composite(reg, Image.merge('RGBA', (Image.new('L', (cw, ch), 6), Image.new('L', (cw, ch), 10), Image.new('L', (cw, ch), 26), sh)))
        reg = Image.alpha_composite(reg, big)
        cv.paste(reg.convert('RGB'), (x - P, 60 - P))
    cv.save(out)
if __name__ == '__main__': board(sys.argv[1])
