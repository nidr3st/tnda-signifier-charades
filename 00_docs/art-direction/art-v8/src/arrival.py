import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
from photo import *
from pose import figure, cast, POSES
PW, PH = 700, 440
RAMP = ['#1b2a5a', '#0b6a6e', '#12a99b', '#ffb38a', '#fff0d6']

def base_panel(path):
    im = Image.open(path).convert('RGB'); r = PH / im.height; im = im.resize((int(im.width * r), PH), Image.LANCZOS)
    x = max(0, min(im.width - PW, (im.width - PW) // 2 + 20)); return im.crop((x, 0, x + PW, PH))

def hole(cx, cy, rx, ry, seed=3, n=44, wob=0.09):
    import random; r = random.Random(seed); pts = []
    ph = [r.uniform(0, 6.28) for _ in range(3)]
    for i in range(n):
        a = 2 * math.pi * i / n; k = 1 + wob * (math.sin(3 * a + ph[0]) * .6 + math.sin(5 * a + ph[1]) * .3 + math.sin(9 * a + ph[2]) * .15) + r.uniform(-.012, .012)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return pts

def panel(kind, scene_path, photo_name):
    cv = base_panel(scene_path)
    ph = load(photo_name, (PW, PH))
    col = collage_photo(ph, RAMP, smooth=1.3, open_r=2.6)
    if kind == 1: return cv
    if kind == 2:
        h = hole(350, 225, 255, 170)
        big = hole(350, 225, 255 + 13, 170 + 13, seed=3)
        place(cv, mask_from((PW, PH), [big]), paper(PW, PH, '#f6efdc', 3), elev=7, shadow=1.0)
        f = Image.new('RGB', (PW, PH)); f.paste(ph.resize((PW, PH)), (0, 0))
        place(cv, mask_from((PW, PH), [h]), grade(f, sat=1.0, lift=6), elev=2, shadow=0.9)
        return cv
    if kind == 3:
        h = hole(350, 225, 255, 170)
        big = hole(350, 225, 255 + 13, 170 + 13, seed=3)
        place(cv, mask_from((PW, PH), [big]), paper(PW, PH, '#f6efdc', 3), elev=7, shadow=1.0)
        place(cv, mask_from((PW, PH), [h]), col, elev=2, shadow=0.9)
        return cv
    if kind == 4:
        h = hole(350, 225, 255, 170)
        big = hole(350, 225, 255 + 13, 170 + 13, seed=3)
        place(cv, mask_from((PW, PH), [big]), paper(PW, PH, '#f6efdc', 3), elev=7, shadow=1.0)
        place(cv, mask_from((PW, PH), [h]), col, elev=2, shadow=0.9)
        cfg = dict(headScale=1.22, head=1, hat=1, torso=1, arm=3, leg=2, hand=1, foot=1, prop=3)
        lay = figure('/mnt/project-files/art-v8/avatar-kit-v8', 'ams', cfg, POSES['wait'](), unit=300, size=(420, 560), origin=(210, 210), U=0.66)
        # 人偶踩在洞口邊緣、半個身體在拼貼裡
        cast(cv, lay, (150, 78), elev=9, strength=0.42)
        return cv
    raise ValueError

def board(out, scene_path, photo_name='pier2.jpg'):
    GAP = 40; W = PW * 2 + GAP * 3; H = PH * 2 + GAP * 3 + 20
    cv = paper(W, H, '#efe3c8', 4, mott=0.02)
    caps = ['①  一天補滿，海報拼好', '②  紙撕開，露出即時鏡頭', '③  鏡頭先變成紙層拼貼', '④  人偶走進同一格']
    for i in range(4):
        x = GAP + (i % 2) * (PW + GAP); y = GAP + (i // 2) * (PH + GAP + 10)
        p = panel(i + 1, scene_path, photo_name)
        m = mask_from((PW, PH), [cut_poly(rrect_pts(0, 0, PW, PH), 1.0, 50, i, 2.0)])
        place(cv, m, p, elev=9, shadow=1.0, origin=(x, y))
        textline(cv, (x + 8, y + PH + 6), caps[i], 22, '#1b2a5a', 'la')
    cv.save(out)
if __name__ == '__main__': board(sys.argv[1], sys.argv[2])
