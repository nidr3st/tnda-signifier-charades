"""遠近示範 v7：以「明亮度」為主軸，殘響與預延遲第二層，音量只當輔助（降幅縮小）。
五個距離點（d=0、.25、.5、.75、1）＋連續掃過檔。用法: distance_test7.py <輸出資料夾>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.io import wavfile
import distance_test as D
from distance_test import SR, source, tick, proc, prms, frms

def p_bright(d):      # 主軸：低通從 14 kHz 以對數方式平滑降到 2.2 kHz；近端多 6 dB 臨場感，隨距離消失
    return dict(lp_hz=14000 * (2200 / 14000) ** d, pres_db=6 * (1 - d), lv=0, maxboost=3)

def p_reverb(d):      # 第二層：加殘響與預延遲（乾濕比隨距離變），音量仍對齊
    p = p_bright(d); p.update(dry=1 - 0.4 * d, wet=0.7 * d, pre=0.004 + 0.04 * d); return p

def p_volume(d):      # 輔助：只降 6 dB（舊版遠 −14～−20），遠端再切一點低頻避免隆隆
    p = p_reverb(d); p.pop('lv'); p.pop('maxboost'); p.update(gain_db=-6 * d, hp_hz=int(250 * d ** 2)); return p

LAYERS = {"B7_brightness_main": p_bright, "H7_plus_reverb": p_reverb, "I7_plus_light_volume": p_volume}
PTS = [0, .25, .5, .75, 1]

def render(fn, d, src, ref, rf):
    return proc(src, ref=ref, rf=rf, **fn(d))

def build5(fn):
    src = source(); p0 = proc(src, **{k: v for k, v in fn(0).items() if k not in ('lv', 'fm', 'maxboost')})
    ref, rf = prms(p0), frms(p0); segs = []
    for i, d in enumerate(PTS):
        for _ in range(i + 1):
            segs.append(np.concatenate([tick(), np.zeros(int(0.22 * SR))]))
        segs += [np.zeros(int(0.35 * SR)), render(fn, d, src, ref, rf), np.zeros(int(0.8 * SR))]
    return np.concatenate(segs)

def sweep(fn, n=13):
    one = source(); gap = np.zeros(int(0.25 * SR))
    src = np.concatenate([one, gap, one, gap, one])
    ref = prms(proc(src, **{k: v for k, v in fn(0).items() if k not in ('lv', 'fm', 'maxboost')})); rf = None
    ds = np.linspace(0, 1, n); rs = [render(fn, d, src, ref, rf) for d in ds]
    L = max(len(r) for r in rs); rs = [np.pad(r, (0, L - len(r))) for r in rs]
    t = np.linspace(0, 1, L) * (n - 1)       # 時間對應到第幾個距離點，相鄰兩個線性交叉淡化
    y = np.zeros(L)
    for i, r in enumerate(rs):
        y += r * np.clip(1 - np.abs(t - i), 0, 1)
    return y

if __name__ == "__main__":
    outd = sys.argv[1]; os.makedirs(outd, exist_ok=True)
    allx = {f"dist7_{k}_5pt": build5(f) for k, f in LAYERS.items()}
    allx["dist7_sweep_I_continuous"] = sweep(p_volume)
    allx["dist7_sweep_B_continuous"] = sweep(p_bright)
    near = max(np.max(np.abs(v[: int(3.0 * SR)])) for k, v in allx.items() if '5pt' in k)
    scale = 0.8 / near; scale = min(scale, 0.98 / max(np.max(np.abs(v)) for v in allx.values()))
    for k, v in allx.items():
        wavfile.write(os.path.join(outd, k + ".wav"), SR, (np.clip(v * scale, -1, 1) * 32767).astype(np.int16))
        print(k, round(len(v) / SR, 1), "s peak", round(20 * np.log10(np.max(np.abs(v * scale))), 1))
