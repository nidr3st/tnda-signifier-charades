# 第二輪管線：照片 → 深度 → 空間感加強（大氣透視＋接觸陰影）→ 切層補洞
# 執行目錄：04_tools/photo-to-model/；模型檔 models/da2s.onnx 取得方式見 00_docs/research/photo-to-model/美術組員照做流程_重建版v1.md 第 7 節
# 用法：python pipeline_run2.py <照片> <輸出資料夾>
import sys, os, json, time
import numpy as np, cv2, onnxruntime as ort
from PIL import Image

photo, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
im = np.asarray(Image.open(photo).convert('RGB'))
H0, W0 = im.shape[:2]
# 統一縮到寬 1400，算得快也方便網頁
s = 1400 / W0
im = cv2.resize(im, (1400, int(H0 * s)), interpolation=cv2.INTER_AREA)
H, W = im.shape[:2]
Image.fromarray(im).save(f'{out}/photo.png')

# 1) 深度（Depth Anything V2 Small, Apache-2.0）
a = im.astype(np.float32) / 255
long = 770
sc = long / max(H, W); nh, nw = int(H * sc) // 14 * 14, int(W * sc) // 14 * 14
x = cv2.resize(a, (nw, nh), interpolation=cv2.INTER_CUBIC)
x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype(np.float32)
t = time.time()
o = ort.InferenceSession('models/da2s.onnx').run(None, {'pixel_values': x})[0][0]
print('depth sec', round(time.time() - t, 2))
d = cv2.resize(o, (W, H), interpolation=cv2.INTER_CUBIC)
lo, hi = np.percentile(d, 1), np.percentile(d, 99)
d = np.clip((d - lo) / (hi - lo), 0, 1).astype(np.float32)
np.save(f'{out}/depth.npy', d)
Image.fromarray((d * 255).astype(np.uint8)).save(f'{out}/depth_gray.png')
Image.fromarray(cv2.applyColorMap((d * 255).astype(np.uint8), cv2.COLORMAP_TURBO)[:, :, ::-1]).save(f'{out}/depth_color.png')

# 2) 空間感加強（在切層前，對整張圖逐像素做）
d8 = cv2.medianBlur((d * 255).astype(np.uint8), 7).astype(np.float32) / 255
far = (1 - d8)  # 1=最遠
# 大氣透視：越遠越淡、偏冷藍
haze = np.array([0.80, 0.85, 0.92], np.float32)
t_h = np.clip(far ** 1.8 * 0.12, 0, 0.12)[..., None]
lum = a.mean(2, keepdims=True)
desat = a * (1 - 0.2 * far[..., None] ** 1.2) + lum * (0.2 * far[..., None] ** 1.2)
b = desat * (1 - t_h) + haze * t_h
# 接觸陰影（類似螢幕空間 AO）：比周圍更靠後的凹處壓暗
blur = cv2.GaussianBlur(d8, (0, 0), 14)
ao = np.clip((blur - d8) * 2.2, 0, 0.6)
ao = cv2.GaussianBlur(ao, (0, 0), 2.0)
b = b * (1 - 0.55 * ao[..., None])
# 還原對比（避免整體變灰）：輕微 S 曲線
b = np.clip(b, 0, 1); b = b + 0.35 * (b - 0.5) * (1 - np.abs(2 * b - 1)) * 1.0
# 輕微暗角
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
b = b * (1 - 0.18 * np.clip(r - 0.5, 0, 1)[..., None])
enh = (np.clip(b, 0, 1) * 255).astype(np.uint8)
Image.fromarray(enh).save(f'{out}/photo_enh.png')

# 3) 切層：用深度分位數決定邊界（天空獨立）
sky_t = 0.12
rest = d8[d8 > sky_t]
qs = np.quantile(rest, [0.30, 0.55, 0.75, 0.90])
T = [sky_t] + [float(v) for v in qs]
band = np.digitize(d8, T); N = len(T) + 1
M = 70; meta = []
for k in range(N):
    own = (band == k)
    if own.sum() < 500: continue
    nearer = (band > k)
    own_d = cv2.dilate(own.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * M + 1, 2 * M + 1))) > 0
    hole = (nearer & own_d) if k > 0 else nearer
    unknown = cv2.dilate(nearer.astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
    region = own_d if k > 0 else np.ones((H, W), bool)
    ys, xs = np.where(region)
    y0, y1, x0, x1 = max(ys.min() - 2, 0), min(ys.max() + 3, H), max(xs.min() - 2, 0), min(xs.max() + 3, W)
    filled = cv2.inpaint(enh[y0:y1, x0:x1], unknown[y0:y1, x0:x1], 5, cv2.INPAINT_TELEA)
    o2 = enh.copy(); o2[y0:y1, x0:x1] = filled
    alpha = (own | hole).astype(np.float32) if k > 0 else np.ones((H, W), np.float32)
    alpha = cv2.GaussianBlur(alpha, (0, 0), 1.2)
    Image.fromarray(np.dstack([o2, (alpha * 255).astype(np.uint8)]), 'RGBA').save(f'{out}/layer_{k}.png')
    meta.append(dict(k=k, depth=float(np.median(d8[own])), cover=float(own.mean())))
json.dump(dict(W=W, H=H, layers=meta, T=T), open(f'{out}/layers.json', 'w'))
print('layers', [(m['k'], round(m['depth'], 2), round(m['cover'], 2)) for m in meta])
