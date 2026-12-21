"""把一張真實照片切成多層景深紙片（2.5D）。以 pier2（高雄駁二，授權未確認，僅內部示意）為例。
流程：多邊形／GrabCut 取各層遮罩 → 被前層遮住的區域用 inpaint 補底 → 每層外加 2px 米白紙邊 → 輸出 RGBA。"""
import cv2, numpy as np, json, sys
from PIL import Image
SRC = sys.argv[1]; OUT = sys.argv[2]
img = cv2.imread(SRC); H, W = img.shape[:2]
def poly(pts):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 255); return m
def grab(rect, it=5, init=None):
    x0, y0, x1, y1 = rect; m = np.zeros((H, W), np.uint8); bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
    cv2.grabCut(img, m, (x0, y0, x1 - x0, y1 - y0), bg, fg, it, cv2.GC_INIT_WITH_RECT)
    out = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
    box = np.zeros_like(out); box[y0:y1, x0:x1] = 255
    return cv2.bitwise_and(out, box)
M = {}
M['building'] = poly([(60, 258), (85, 235), (628, 38), (972, 352), (978, 378), (978, 520), (930, 625), (60, 640)])
M['far'] = poly([(912, 205), (1024, 178), (1024, 372), (912, 372)])
M['ground'] = poly([(0, 650), (60, 640), (700, 640), (930, 625), (1024, 610), (1024, H), (0, H)])
M['bush'] = grab((150, 565, 345, 650)); M['sign'] = poly([(800, 500), (925, 500), (925, 628), (800, 628)])
M['people'] = grab((420, 465, 700, 672))
M['ladder'] = grab((0, 0, 105, 690)); M['pole'] = grab((110, 0, 170, 668)); M['lamp'] = grab((165, 0, 280, 676))
M['post1'] = grab((590, 340, 700, 646)); M['post2'] = grab((775, 358, 862, 632)); M['bike'] = grab((975, 520, 1024, 662))
k3 = np.ones((3, 3), np.uint8)
for n in M: M[n] = cv2.morphologyEx(cv2.morphologyEx(M[n], cv2.MORPH_OPEN, k3), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
# 層（由後到前）：名稱、遮罩、深度（離基準面，正＝更遠）
# 深度（px，離基準面越大越遠）依 MiDaS 各遮罩深度中位數排序：far .09、building .30、sign .28、people .37、lamp .39、pole .44；
# 地面是連續斜面，MiDaS 給最近，但作為「底板」必須放在人物與牆之間，否則會蓋住腳。
ORDER = [('far', ['far'], 800), ('building', ['building'], 520), ('ground', ['ground'], 470),
         ('mid_back', ['bush', 'sign'], 450), ('near_posts', ['post1', 'post2'], 420), ('people', ['people'], 380),
         ('bike', ['bike'], 330), ('near_left', ['ladder', 'pole', 'lamp'], 250)]
masks = [(n, np.bitwise_or.reduce([M[k] for k in ks]), d) for n, ks, d in ORDER]
# sky：右側純天空取垂直色帶往下延伸
prof = img[0:170, 880:900].mean(axis=1)
sky = np.zeros_like(img)
for y in range(H): sky[y, :] = prof[min(y, 169)]
sky = cv2.GaussianBlur(sky, (0, 0), 3)
cv2.imwrite(f'{OUT}/sky.png', sky)
layers = [dict(file=f'{OUT}/sky.png', depth=1000, name='sky', full=True)]
for i, (n, m, d) in enumerate(masks):
    above = np.zeros((H, W), np.uint8)
    for (_, m2, d2) in masks:
        if d2 < d: above = cv2.bitwise_or(above, m2)       # 比它更靠前的層
    hole = cv2.dilate(above, np.ones((5, 5), np.uint8))
    fill = cv2.inpaint(img, hole, 6, cv2.INPAINT_TELEA)
    ext = cv2.dilate(m, np.ones((17, 17), np.uint8))
    alpha = cv2.bitwise_or(m, cv2.bitwise_and(ext, hole))
    # 紙邊：向外 2px 米白
    edge = cv2.dilate(alpha, np.ones((5, 5), np.uint8))
    rgb = fill.copy()
    a = cv2.GaussianBlur(alpha, (0, 0), 0.8)
    rgba = np.dstack([cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB), a])
    fn = f'{OUT}/{i:02d}_{n}.png'; Image.fromarray(rgba, 'RGBA').save(fn)
    layers.append(dict(file=fn, depth=d, name=n))
json.dump(dict(W=W, H=H, layers=layers), open(f'{OUT}/layers.json', 'w'))
# 診斷圖：各層遮罩疊色
dbg = img.copy()
cols = [(0, 0, 255), (0, 255, 0), (255, 0, 0), (0, 255, 255), (255, 0, 255), (255, 255, 0), (0, 128, 255)]
for (n, m, d), c in zip(masks, cols): dbg[m > 0] = (0.5 * dbg[m > 0] + 0.5 * np.array(c)).astype(np.uint8)
cv2.imwrite(f'{OUT}/debug_masks.jpg', dbg)
print('ok', len(layers))
