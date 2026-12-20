"""v16：前後交替（正前 ↔ 正後）靜態對照，逐步加強後方：①基準 ②後方／前方早期反射（HRTF 方位）③反射＋去相關＋窄音色缺口 ④再加轉頭模擬；另 R2b 偏右 40°。
用法: make_v16.py <輸出資料夾>"""
import sys, os, json, subprocess
OUTD = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import numpy as np
from scipy.io import wavfile
os.makedirs(OUTD, exist_ok=True); tmp = '/tmp/v12'; SR = 48000; S = f'{tmp}/tex2.wav'
def traj(f, n=101): return [[round(i * 0.1, 3)] + list(f(i * 0.1)) for i in range(n)]
alt = []; 
for k, az in enumerate([0, 180, 0, 180, 0, 180]):
    alt += [[k * 1.6, az, 0, 1.5], [k * 1.6 + 1.5, az, 0, 1.5]] if k == 0 else [[k * 1.6 + 0.001, az, 0, 1.5], [k * 1.6 + 1.5, az, 0, 1.5]]
alt.append([10.0, 180, 0, 1.5])
left = traj(lambda t: (180 * min(t / 9, 1), 0, 1.5))
far = lambda az: traj(lambda t: (az, 0, 0.25 * (30 / 0.25) ** min(t / 9.5, 1)))
REFL = [[0.006, 0, 0, -7], [0.011, 50, 10, -9], [0.016, -50, 10, -9], [0.023, 25, 20, -12]]
BANDS = [[1000, 1.2, 4], [3500, 1.5, -10], [6500, 3.0, -8]]
jobs = [dict(name='T1_前後交替_基準', engine='panner', src=S, traj=alt),
        dict(name='T2_前後交替_加早期反射', engine='panner', src=S, traj=alt, reflections=REFL),
        dict(name='T3_前後交替_反射加窄缺口加去相關', engine='panner', src=S, traj=alt, reflections=REFL, rearBands=BANDS, rearDist=0.6),
        dict(name='T4_前後交替_再加轉頭模擬', engine='panner', src=S, traj=alt, reflections=REFL, rearBands=BANDS, rearDist=0.6, sway=15, swayHz=0.4),
        dict(name='T5_前到後_走左側_後方全補強', engine='panner', src=S, traj=left, reflections=REFL, rearBands=BANDS, rearDist=0.6, sway=10, swayHz=0.4),
        dict(name='R2b_近到遠_偏右40度', engine='resonance', src=S, traj=far(-40), minDist=0.3, farShelf=dict(freq=7000, db=-4))]
json.dump(jobs, open(f'{tmp}/jobs_g.json', 'w'))
subprocess.run(['node', f'{here}/render_webaudio.js', f'{tmp}/jobs_g.json', f'{tmp}/out_g'], check=True, cwd='/tmp/web')
def backness(name, t):
    if name.startswith('T5'): return max(0.0, -np.cos(np.radians(180 * min(t / 9, 1))))
    if name.startswith('T'): return 1.0 if int(t / 1.6) % 2 == 1 else 0.0
    return 0.0
rg = np.random.default_rng(3)
def decorr(m, seed):   # 隨機相位的全通（FFT 小段），產生與原訊號無相關的副本
    r = np.random.default_rng(seed); n = 1024; ph = np.exp(1j * r.uniform(-np.pi, np.pi, n // 2 + 1)); ph[0] = 1; h = np.fft.irfft(ph, n) * np.hanning(n) ** 0.2
    return np.convolve(m, h)[: len(m)]
def narrow(a, k=0.4):
    m, sd = (a[:, 0] + a[:, 1]) / 2, (a[:, 0] - a[:, 1]) / 2; tt = np.arange(len(a)) / SR; g = np.clip(1 - tt / 9.5, 0, 1) * (1 - k) + k
    return np.stack([m + sd * g, m - sd * g], 1)
def coh(a, w):
    l, r = a[w[0]:w[1], 0], a[w[0]:w[1], 1]; return float(np.sum(l * r) / np.sqrt(np.sum(l * l) * np.sum(r * r) + 1e-12))
for f in sorted(os.listdir(f'{tmp}/out_g')):
    sr, a = wavfile.read(f'{tmp}/out_g/{f}'); a = a / 32768; nm = f[:-4]
    if nm.startswith(('T3', 'T4', 'T5')):
        tt = np.arange(len(a)) / SR; w = np.array([backness(nm, t) for t in tt[::480]]); w = np.interp(tt, tt[::480], w) * 0.4; m = a.mean(1)
        a = a + np.stack([decorr(m, 1) * w, decorr(m, 2) * w], 1)
    if nm.startswith('R2b'): a = narrow(a)
    a = a * (0.85 / np.max(np.abs(a))); wavfile.write(f'{OUTD}/{f}', sr, (a * 32767).astype(np.int16))
    if nm.startswith('T') and not nm.startswith('T5'):
        fr, bk = (int(0.3 * SR), int(1.3 * SR)), (int(1.9 * SR), int(2.9 * SR))
        print(nm, '｜雙耳相關度 前', round(coh(a, fr), 2), '後', round(coh(a, bk), 2))
