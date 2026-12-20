"""遠近示範 v8：用真的「房間」做遠近。pyroomacoustics（MIT）鏡像法模擬 26×14×5 m 的大廳（RT60≈1.0 s），
麥克風固定，聲源放在 0.5／1.5／4／10 m。房間的殘響不隨距離變，只有直達聲每加倍距離小 6 dB，
所以「直達聲與殘響比（D/R）」自然下降；殘響的前期反射與預延遲也由房間幾何自然產生。
用法: distance_test8.py <輸出資料夾>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.io import wavfile
import pyroomacoustics as pra
import distance_test as D
from distance_test import SR, source, tick, lp, hp, bp

DIM = [26.0, 14.0, 5.0]; MIC = [2.0, 7.0, 1.5]; RT60 = 1.0
DIST = [0.5, 1.5, 4, 10]

def rir(d, air=False):
    e, order = pra.inverse_sabine(RT60, DIM)
    room = pra.ShoeBox(DIM, fs=SR, materials=pra.Material(e), max_order=min(order, 14), air_absorption=air)
    room.add_source([MIC[0] + d, MIC[1], MIC[2]]); room.add_microphone(MIC)
    room.compute_rir(); return np.array(room.rir[0][0])

def drr(h, d):
    k = int(d / 343.0 * SR); w = int(0.0025 * SR)
    a = max(0, k - w); k = a + int(np.argmax(np.abs(h[a:k + w])))
    dd = np.sum(h[max(0, k - w):k + w] ** 2); rv = np.sum(h[k + w:] ** 2)
    return 10 * np.log10(dd / rv)

def render(x, d, air=False, bright=0.0):
    h = rir(d, air)
    y = np.convolve(x, h)
    if bright > 0:          # 額外的明亮度（空氣吸收被放大）：最近不處理，最遠低通約 3 kHz
        f = 14000 * (3000 / 14000) ** (np.log2(d / 0.5) / np.log2(20) * bright)
        y = lp(y, f, 3)
    return y

def build(fn):
    src = source(); segs = []
    for i, d in enumerate(DIST):
        for _ in range(i + 1):
            segs.append(np.concatenate([tick(), np.zeros(int(0.22 * SR))]))
        segs += [np.zeros(int(0.35 * SR)), fn(src, d), np.zeros(int(0.5 * SR))]
    return np.concatenate(segs)

def sweep(fn, n=13):
    one = source(); gap = np.zeros(int(0.25 * SR)); src = np.concatenate([one, gap, one, gap, one])
    ds = np.geomspace(0.5, 10, n); rs = [fn(src, d) for d in ds]
    L = max(len(r) for r in rs); rs = [np.pad(r, (0, L - len(r))) for r in rs]
    # 時間軸只走到音檔本身結束，尾巴自然接上最後一個距離
    t = np.clip(np.linspace(0, 1, L) * (L / (len(src) + 0.5 * SR)), 0, 1) * (n - 1)
    return sum(r * np.clip(1 - np.abs(t - i), 0, 1) for i, r in enumerate(rs))

FUNCS = {
 "K1_room_only":          lambda x, d: render(x, d),
 "K2_room_plus_brightness": lambda x, d: render(x, d, air=True, bright=1.0),
}

if __name__ == "__main__":
    outd = sys.argv[1]; os.makedirs(outd, exist_ok=True)
    for d in DIST:
        h = rir(d); print(f"d={d} m  D/R={drr(h, d):+.1f} dB  直達聲峰值 {20*np.log10(np.max(np.abs(h))):.1f} dB  直達延遲 {d/343*1000:.1f} ms")
    allx = {f"dist8_{k}_4pt": build(f) for k, f in FUNCS.items()}
    allx["dist8_sweep_K2_continuous"] = sweep(FUNCS["K2_room_plus_brightness"])
    allx["dist8_sweep_K1_continuous"] = sweep(FUNCS["K1_room_only"])
    near = max(np.max(np.abs(v[: int(3.0 * SR)])) for k, v in allx.items() if '4pt' in k)
    sc = 0.8 / near; sc = min(sc, 0.98 / max(np.max(np.abs(v)) for v in allx.values()))
    for k, v in allx.items():
        wavfile.write(os.path.join(outd, k + ".wav"), SR, (np.clip(v * sc, -1, 1) * 32767).astype(np.int16))
        print(k, round(len(v) / SR, 1), "s peak", round(20 * np.log10(np.max(np.abs(v * sc))), 1))
