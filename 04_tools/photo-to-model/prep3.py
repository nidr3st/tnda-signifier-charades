# 第三輪前處理：高解析貼圖 + 平滑深度 + 背景補洞貼圖（前景邊緣帶用 inpaint）
import numpy as np, cv2, sys, os
from PIL import Image
src, d_npy, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
TW = 2400
im = Image.open(src).convert('RGB'); im = im.resize((TW, int(im.height*TW/im.width)), Image.LANCZOS)
rgb = np.array(im); H, W = rgb.shape[:2]
d = np.load(d_npy).astype(np.float32)
d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC)
# 以彩色圖當導引做簡易雙邊平滑（保邊緣、去階梯）
d = cv2.resize(d, (W//2, H//2), interpolation=cv2.INTER_AREA)
for _ in range(3): d = cv2.bilateralFilter(d, 9, 0.06, 7)
dsm = cv2.GaussianBlur(d, (0, 0), 6)               # 平坦處（水面、地面）用強平滑去掉階梯
gg = np.hypot(cv2.Sobel(d, cv2.CV_32F, 1, 0), cv2.Sobel(d, cv2.CV_32F, 0, 1))
wgt = np.clip(1 - cv2.GaussianBlur(gg, (0, 0), 3)*12, 0, 1)
d = d*(1-wgt) + dsm*wgt
d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC)
# 前景邊緣：深度梯度大處
g = np.hypot(cv2.Sobel(d, cv2.CV_32F, 1, 0), cv2.Sobel(d, cv2.CV_32F, 0, 1))
edge = (g > 0.10).astype(np.uint8)
band = cv2.dilate(edge, np.ones((13, 13), np.uint8))   # 邊緣帶，背景貼圖在此補洞
# 背景深度：取附近「較遠」的值（灰階侵蝕＝取最小視差）
bgd = cv2.erode(d, np.ones((21, 21), np.uint8))
bg_rgb = cv2.inpaint(rgb, band*255, 6, cv2.INPAINT_TELEA)
np.save(f'{out}/depth_hi.npy', d); np.save(f'{out}/bgdepth_hi.npy', bgd)
Image.fromarray(rgb).save(f'{out}/tex.png'); Image.fromarray(bg_rgb).save(f'{out}/bgtex.png')
Image.fromarray((band*255).astype(np.uint8)).save(f'{out}/band.png')
print(W, H, 'edge px', int(edge.sum()))
