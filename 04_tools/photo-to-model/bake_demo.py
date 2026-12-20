# 把各層依「離對焦面的距離」預先模糊（景深烘焙），轉 WebP，產出網頁示範用資料
import sys, json, numpy as np, cv2, os
from PIL import Image
D, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
meta = json.load(open(f'{D}/layers.json')); NEAR, FAR = 3.0, 40.0
Zof = lambda d: 1.0 / (1.0 / FAR + d * (1.0 / NEAR - 1.0 / FAR))
fk = max([m for m in meta['layers'] if m['k'] > 0], key=lambda m: m['cover'])['k']
ZF = Zof([m for m in meta['layers'] if m['k'] == fk][0]['depth'])
info = []
for m in meta['layers']:
    k = m['k']; Z = Zof(m['depth']) if k > 0 else FAR
    im = np.asarray(Image.open(f'{D}/layer_{k}.png').convert('RGBA')).astype(np.float32) / 255
    sig = 38 * abs(1 / Z - 1 / ZF)
    pm = im[..., :3] * im[..., 3:]
    if sig > 0.6:
        pm = cv2.GaussianBlur(pm, (0, 0), sig); a = cv2.GaussianBlur(im[..., 3], (0, 0), sig)
    else: a = im[..., 3]
    rgb = np.where(a[..., None] > 1e-4, pm / np.maximum(a[..., None], 1e-4), 0)
    rgba = (np.clip(np.dstack([rgb, a]), 0, 1) * 255).astype(np.uint8)
    PAD = int(0.08 * meta['W']); rgba = cv2.copyMakeBorder(rgba, PAD, PAD, PAD, PAD, cv2.BORDER_REPLICATE)  # 邊緣外推，避免相機轉動時露出邊界
    Image.fromarray(rgba, 'RGBA').save(f'{out}/layer_{k}.webp', quality=88, method=4)
    info.append(dict(k=k, Z=Z, sigma=round(sig, 1)))
json.dump(dict(W=meta['W'], H=meta['H'], PAD=PAD, ZF=ZF, layers=info), open(f'{out}/scene.json', 'w'))
print(info, sum(os.path.getsize(f'{out}/layer_{i["k"]}.webp') for i in info) // 1024, 'KB')
