"""v13：後方補強（PB4／RB3）、右耳力度（P2）、三種聽法對照（雙耳耳機／單耳／手機外放）。用法: make_v13.py <輸出資料夾>"""
import sys, os, json, subprocess
OUTD = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
os.makedirs(OUTD, exist_ok=True); tmp = '/tmp/v12'; SR = 48000; S = f'{tmp}/tex2.wav'
def traj(f, n=101): return [[round(i * 0.1, 3)] + list(f(i * 0.1)) for i in range(n)]
over = [[0, 0, 0, 1.5], [4.5, 0, 90, 1.5], [4.52, 180, 90, 1.5], [9.0, 180, 0, 1.5]]
ring = traj(lambda t: (-360 * min(t / 9.5, 1), 0, 1.5))
jobs = [dict(name='PB4_前到後_頭頂越過_後方補強_PannerNode', engine='panner', src=S, traj=over, rearEq=1.3, rearDist=1.0),
        dict(name='RB3_前到後_頭頂越過_後方補強_Resonance', engine='resonance', src=S, traj=over, rearEq=2.0, rearDist=1.0, minDist=1.0),
        dict(name='P2_繞頭_右耳加3dB_PannerNode', engine='panner', src=S, traj=ring)]
json.dump(jobs, open(f'{tmp}/jobs_d.json', 'w'))
subprocess.run(['node', f'{here}/render_webaudio.js', f'{tmp}/jobs_d.json', f'{tmp}/out_d'], check=True, cwd='/tmp/web')
def pk(a, p=0.85): return a * (p / np.max(np.abs(a)))
def w(name, a): wavfile.write(f'{OUTD}/{name}.wav', SR, (np.clip(a, -1, 1) * 32767).astype(np.int16))
for f in sorted(os.listdir(f'{tmp}/out_d')):
    sr, a = wavfile.read(f'{tmp}/out_d/{f}'); a = a / 32768
    if f.startswith('P2'): a[:, 1] *= 10 ** (3 / 20)
    w(f[:-4], pk(a))
# ---- 三種聽法 ----
sr, q5 = wavfile.read('/tmp/dt12c/Q5_繞頭_寬頻碎粒聲源_PannerNode.wav'); q5 = q5 / 32768
phone = lambda m: sosfilt(butter(4, [300, 8000], 'band', fs=SR, output='sos'), m)
mono = q5.mean(1)
w('S2_單耳_只戴右耳_繞頭', pk(np.stack([np.zeros(len(mono)), q5[:, 1]], 1)))
w('S3_單耳_兩邊混成單聲道_繞頭', pk(np.stack([mono, mono], 1)))
w('S4_手機外放_繞頭', pk(np.stack([phone(mono)] * 2, 1)))
# 外放近到遠：房間版（D/R＋變悶），單聲道＋手機頻段
import distance_test8 as D8
import textured_source as T
x = T.make2(10.0); ds = np.geomspace(0.5, 10, 13); rs = [D8.render(x, d, air=True, bright=1.0) for d in ds]
L = max(len(r) for r in rs); rs = [np.pad(r, (0, L - len(r))) for r in rs]; t = np.clip(np.linspace(0, 1, L) * (L / (len(x) + 0.5 * SR)), 0, 1) * 12
m = sum(r * np.clip(1 - np.abs(t - i), 0, 1) for i, r in enumerate(rs)); m = phone(m)
w('S5_手機外放_近到遠_房間版', pk(np.stack([m, m], 1)))
# ---- 客觀數字：三種聽法各保留什麼線索 ----
def band(x, lo, hi): X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); return 10 * np.log10(X[(f >= lo) & (f < hi)].sum() + 1e-12)
win = int(0.5 * SR); az = lambda s: -360 * min(s / SR / 9.5, 1)
rows = []
for s in range(int(0.2 * SR), int(9.2 * SR), int(0.5 * SR)):
    l, r = q5[s:s + win, 0], q5[s:s + win, 1]; mm = (l + r) / 2
    rows.append((az(s), 20 * np.log10(np.sqrt(np.mean(l ** 2)) + 1e-9), 20 * np.log10(np.sqrt(np.mean(r ** 2)) + 1e-9), 20 * np.log10(np.sqrt(np.mean(mm ** 2)) + 1e-9), band(mm, 4000, 8000) - band(mm, 200, 1500)))
rows = np.array(rows)
print('方位(°)  左耳  右耳  單聲道混音  單聲道高/低頻比(dB)')
for r in rows[::2]: print(f'{r[0]:7.0f} {r[1]:6.1f} {r[2]:6.1f} {r[3]:8.1f} {r[4]:8.1f}')
print('只戴右耳：最低', round(rows[:, 2].min(), 1), 'dBFS，最高', round(rows[:, 2].max(), 1), '→ 起伏', round(rows[:, 2].max() - rows[:, 2].min(), 1), 'dB')
print('只戴左耳：最低', round(rows[:, 1].min(), 1), 'dBFS，最高', round(rows[:, 1].max(), 1), '→ 起伏', round(rows[:, 1].max() - rows[:, 1].min(), 1), 'dB')
print('單聲道混音：響度起伏', round(rows[:, 3].max() - rows[:, 3].min(), 1), 'dB；高/低頻比起伏', round(rows[:, 4].max() - rows[:, 4].min(), 1), 'dB')
