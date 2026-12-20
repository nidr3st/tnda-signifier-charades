"""耳機版 3D 方位測試（v9）：MIT KEMAR 頭部傳遞函數（HRTF，slab 套件內建、MIT 授權的程式＋KEMAR 公開資料）
＋大廳殘響（pyroomacoustics 雙耳，兩個耳朵位置不同→殘響左右耳不同）。
用法: binaural_test.py <輸出資料夾>"""
import sys, os, types
sys.modules['sounddevice'] = types.ModuleType('sounddevice')   # slab 需要，但我們不播放
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, resample_poly, butter, sosfilt
import slab, pyroomacoustics as pra

SR = 48000
H = slab.HRTF.kemar()
HR = np.stack([np.asarray(f.data) for f in H.data])           # (710, 512, 2)
HR = resample_poly(HR, 160, 147, axis=1)                        # 44.1k → 48k
V = H.sources.vertical_polar; az_, el_ = np.radians(V[:, 0]), np.radians(V[:, 1])
VEC = np.stack([np.cos(el_) * np.cos(az_), np.cos(el_) * np.sin(az_), np.sin(el_)], 1)   # x 前、y 左、z 上

def hrir(az, el):
    a, e = np.radians(az), np.radians(el)
    v = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    return HR[int(np.argmax(VEC @ v))]                          # (n, 2)

def lpf(x, f):
    return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x, axis=0)

def pulses(dur=7.0, seed=1):
    r = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n); t = np.arange(int(0.1 * SR)) / SR
    burst = r.standard_normal(len(t)) * np.exp(-t / 0.022)
    k = np.sin(2 * np.pi * 520 * t) * np.exp(-t / 0.03)
    for i, s in enumerate(np.arange(0.1, dur - 0.2, 0.3)):
        b = burst + (1.2 * k if i % 4 == 0 else 0); j = int(s * SR); x[j:j + len(b)] += b[: n - j]
    sos = butter(2, [250, 14000], 'band', fs=SR, output='sos'); return sosfilt(sos, x) * 0.25

def reverb_stereo(rt60=1.0, d=3.0):
    dim = [26.0, 14.0, 5.0]; e, order = pra.inverse_sabine(rt60, dim)
    room = pra.ShoeBox(dim, fs=SR, materials=pra.Material(e), max_order=min(order, 14))
    room.add_source([2.0 + d, 7.0, 1.5]); room.add_microphone(np.array([[2.0, 2.0], [7.09, 6.91], [1.5, 1.5]]))
    room.compute_rir(); L = max(len(room.rir[0][0]), len(room.rir[1][0]))
    R = np.stack([np.pad(room.rir[i][0], (0, L - len(room.rir[i][0]))) for i in (0, 1)], 1)
    R[: int((d / 343 + 0.003) * SR)] = 0                         # 去掉直達聲，只留前期反射＋後段殘響
    return R

REV = reverb_stereo()

def peak(x, f0, gain_db, q=1.2):
    A = 10 ** (gain_db / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q)
    b = [1 + al * A, -2 * np.cos(w), 1 - al * A]; a = [1 + al / A, -2 * np.cos(w), 1 - al / A]
    from scipy.signal import lfilter; return lfilter(b, a, x)

def pinna_back(seg, bk, g):
    """耳廓前後差（Blauert 方向頻帶：後方偏 1 kHz，前方偏 500 Hz 與 3–4 kHz，上方偏 8 kHz）：
    往後時 1 kHz 加亮、3.5 kHz 與 8 kHz 變暗，但不把整個高頻削掉（避免像被包住）。"""
    y = peak(seg, 1000, 6 * g * bk, 1.2); y = peak(y, 3500, -7 * g * bk, 1.0); y = peak(y, 8000, -3 * g * bk, 0.8); return y

def render(x, pos, rev_gain=0.5, air=True, hop=1024, shade_db=0.0, shade_lp=None, rear_rev=0.0, rear_dir=0.0, sway=0.0, pinna=0.0, rear_dist=0.0, xfeed=0.0):
    """pos(t)->(方位°, 仰角°, 距離 m)；方位 0＝正前、+90＝左、−90＝右。直達聲＝HRTF×(1/距離)；殘響固定，不隨距離變。"""
    win = np.hanning(2 * hop + 1)[:-1]; n = len(x); out = np.zeros((n + 4096, 2)); dry = np.zeros((n + 4096, 2))
    for s in range(-hop, n, hop):
        seg = np.zeros(2 * hop); a, b = max(s, 0), min(s + 2 * hop, n); seg[a - s:b - s] = x[a:b]
        if not seg.any(): continue
        tt = min(max(s + hop, 0), n) / SR
        az, el, r = pos(tt)
        if sway: az = az - sway * np.sin(2 * np.pi * 0.35 * tt)           # 模擬聽者緩慢左右轉頭（±sway 度）
        bk = max(0.0, -np.cos(np.radians(az)))                              # 0＝前或側邊，1＝正後方
        if pinna and bk > 0: seg = pinna_back(seg, bk, pinna)
        if rear_dist: r = r * (1 + rear_dist * bk)                       # 後方「更遠」：直達聲更小、空氣吸收更多
        if shade_db and bk > 0:                                              # 後方耳廓／頭部遮蔽：高頻衰減
            lo = lpf(seg, 3500); seg = lo + (seg - lo) * (10 ** (-shade_db * bk / 20))
            if shade_lp: seg = seg * (1 - bk) + lpf(seg, shade_lp) * bk
        g = (1.0 / max(r, 0.25)) * (10 ** (-rear_dir * bk / 20)); h = hrir(az, el)
        y = np.stack([fftconvolve(seg * win, h[:, c]) for c in (0, 1)], 1) * g
        if air and r > 3:               # 空氣吸收：遠處高頻減少
            y = lpf(y, 14000 * (3500 / 14000) ** min(1, (r - 3) / 9))
        st = max(s, 0); y = y[st - s:]; dry[st:st + len(y)] += y[: len(dry) - st]
    if xfeed:                                                              # 補遠耳：耳機交叉餵送（低通 3 kHz、延遲 0.25 ms），遠耳不會完全沒聲音
        d_ = int(0.00025 * SR); cl = np.zeros_like(dry); cr = np.zeros_like(dry)
        cl[d_:, 0] = lpf(dry[:-d_, 1], 3000); cr[d_:, 1] = lpf(dry[:-d_, 0], 3000)
        dry = dry + xfeed * (cl + cr)
    xin = x
    if shade_db or rear_rev:                                                             # 後方：殘響比例變大（直達聲被頭擋、反射牆在背後）
        tgrid = np.arange(n) / SR; azs = np.array([pos(t)[0] - (sway * np.sin(2 * np.pi * 0.35 * t) if sway else 0) for t in tgrid[::480]])
        bkk = np.interp(tgrid, tgrid[::480], np.maximum(0, -np.cos(np.radians(azs))))
        lo = lpf(x, 3500); xd = lo + (x - lo) * (10 ** (-shade_db / 20)) if shade_db else x
        if shade_lp: xd = lpf(xd, shade_lp)
        xin = (x * (1 - bkk) + xd * bkk) * (1 + rear_rev * bkk)              # 殘響也跟著「被擋住」：從背後來的反射比較暗
    wet = np.stack([fftconvolve(xin, REV[:, c]) for c in (0, 1)], 1) * rev_gain
    m = max(len(dry), len(wet)); y = np.zeros((m, 2)); y[: len(dry)] += dry; y[: len(wet)] += wet
    return y

def pan_only(x, pos):
    """舊做法對照：只有左右音量差（equal-power pan），沒有 HRTF。"""
    n = len(x); y = np.zeros((n, 2)); hop = 1024
    for s in range(0, n, hop):
        az, el, r = pos(s / SR); p = -np.sin(np.radians(az)); th = (p + 1) * np.pi / 4
        y[s:s + hop, 0] = x[s:s + hop] * np.cos(th); y[s:s + hop, 1] = x[s:s + hop] * np.sin(th)
    return y

R_ = 1.5
F2B = lambda t: (-180 * min(t / 8.5, 1), 0, R_)
RING = lambda t: (-360 * min(t / 9.0, 1), 0, R_)
BASE = dict(rev_gain=0.9, xfeed=0.25)                         # 新基準：補遠耳（殘響加大、交叉餵送）
FILES = {   # v11
 "A2_基準_補了遠耳":            lambda x: render(x, F2B, **BASE),
 "G_耳廓前後差":                lambda x: render(x, F2B, pinna=1.0, **BASE),
 "H_G再拉大後方距離":           lambda x: render(x, F2B, pinna=1.0, rear_dist=0.8, rear_dir=3, rear_rev=1.2, shade_db=4, **BASE),
 "I_H再加大幅轉頭模擬":         lambda x: render(x, F2B, pinna=1.0, rear_dist=0.8, rear_dir=3, rear_rev=1.2, shade_db=4, sway=14, **BASE),
 "J_I的繞頭一圈":               lambda x: render(x, RING, pinna=1.0, rear_dist=0.8, rear_dir=3, rear_rev=1.2, shade_db=4, sway=14, **BASE),
}

if __name__ == "__main__":
    outd = sys.argv[1]; os.makedirs(outd, exist_ok=True); x = pulses(dur=9.5)
    ys = {k: f(x) for k, f in FILES.items()}
    sc = 0.85 / np.max(np.abs(ys["A2_基準_補了遠耳"]))
    for k, y in ys.items():
        s = sc
        s = min(s, 0.98 / np.max(np.abs(y)))
        wavfile.write(os.path.join(outd, k + ".wav"), SR, (y * s * 32767).astype(np.int16))
        L, Rr = np.sqrt(np.mean(y[:, 0] ** 2)), np.sqrt(np.mean(y[:, 1] ** 2)); print(k, round(len(y) / SR, 1), "s peak", round(20 * np.log10(np.max(np.abs(y * s))), 1), "dB  L/R", round(20 * np.log10(L / Rr), 1))
