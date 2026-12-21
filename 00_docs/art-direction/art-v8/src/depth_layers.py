"""單張照片 → MiDaS v2.1 small（MIT，ONNX）估深度 → 依深度分帶切成 N 層紙片 → 被前層遮住處 inpaint 補底。
用法：python depth_layers.py photo.jpg model-small.onnx outdir [N]"""
import sys, json, numpy as np, cv2, onnxruntime as ort
from PIL import Image
SRC, MODEL, OUT = sys.argv[1:4]; N = int(sys.argv[4]) if len(sys.argv) > 4 else 7
img = cv2.imread(SRC); H, W = img.shape[:2]
s = ort.InferenceSession(MODEL); inp = s.get_inputs()[0]
x = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
x = cv2.resize(x, (256, 256), interpolation=cv2.INTER_CUBIC)
x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
d = s.run(None, {inp.name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC)
d = (d - d.min()) / (d.max() - d.min() + 1e-6)             # 1＝近，0＝遠
d = cv2.bilateralFilter(d.astype(np.float32), 9, 0.08, 9)
cv2.imwrite(f'{OUT}/depth.png', (d * 255).astype(np.uint8))
qs = np.quantile(d, np.linspace(0, 1, N + 1)); band = np.clip(np.digitize(d, qs[1:-1]), 0, N - 1)   # 0 最遠
masks = []
for k in range(N):
    m = (band == k).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    masks.append(m)
layers = []
for k in range(N):
    above = np.zeros((H, W), np.uint8)
    for j in range(k + 1, N): above = cv2.bitwise_or(above, masks[j])
    hole = cv2.dilate(above, np.ones((5, 5), np.uint8))
    fill = cv2.inpaint(img, hole, 5, cv2.INPAINT_TELEA) if k < N - 1 else img
    alpha = cv2.bitwise_or(masks[k], cv2.bitwise_and(cv2.dilate(masks[k], np.ones((31, 31), np.uint8)), hole)) if k < N - 1 else masks[k]
    if k == 0: alpha = np.full((H, W), 255, np.uint8)
    a = cv2.GaussianBlur(alpha, (0, 0), 0.7)
    rgba = np.dstack([cv2.cvtColor(fill, cv2.COLOR_BGR2RGB), a])
    fn = f'{OUT}/d{k:02d}.png'; Image.fromarray(rgba, 'RGBA').save(fn)
    depth = 900 - k * (1000 / (N - 1))       # k=0 最遠 900，最近 -100
    layers.append(dict(file=fn, depth=depth, name=f'band{k}', **({'full': False}))) 
json.dump(dict(W=W, H=H, layers=layers), open(f'{OUT}/layers.json', 'w'))
# 診斷
vis = cv2.applyColorMap((d * 255).astype(np.uint8), cv2.COLORMAP_TURBO); cv2.imwrite(f'{OUT}/depth_color.jpg', vis)
print('ok', N, [int(100 * (band == k).mean()) for k in range(N)])
