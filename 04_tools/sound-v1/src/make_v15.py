"""v15：遠距離改用真實線索而不是變悶——保留高頻細節（只輕削極高頻）、直達聲/殘響比變小、聲音寬度變窄；後方改用窄的音色缺口而不是整段變暗。
並量 Q／QX／新版的高頻能量與動態範圍。用法: make_v15.py <輸出資料夾>"""
import sys, os, json, subprocess
OUTD = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import numpy as np
from scipy.io import wavfile
os.makedirs(OUTD, exist_ok=True); tmp = '/tmp/v12'; SR = 48000; S = f'{tmp}/tex2.wav'
def traj(f, n=101): return [[round(i * 0.1, 3)] + list(f(i * 0.1)) for i in range(n)]
over = [[0, 0, 0, 1.5], [4.5, 0, 90, 1.5], [4.52, 180, 90, 1.5], [9.0, 180, 0, 1.5]]
left = traj(lambda t: (180 * min(t / 9, 1), 0, 1.5))
far = lambda az, r0, r1: traj(lambda t: (az, 0, r0 * (r1 / r0) ** min(t / 9.5, 1)))
BIG = dict(dim={'width': 30, 'height': 8, 'depth': 24}, mat={k: 'concrete-block-coarse' for k in ('left', 'right', 'front', 'back')} | {'down': 'parquet-on-concrete', 'up': 'plaster-rough'})
BANDS = [[1000, 1.2, 4], [3500, 1.5, -10], [6500, 3.0, -8]]            # 後方：1 kHz 稍亮、3.5 kHz 與 6.5 kHz 兩個窄缺口，8 kHz 以上不動
jobs = [dict(name='R1_近到遠_正前方_保留高頻細節', engine='resonance', src=S, traj=far(0, 0.25, 30), minDist=0.3, farShelf=dict(freq=7000, db=-4)),
        dict(name='R2_近到遠_偏右20度_保留高頻細節', engine='resonance', src=S, traj=far(-20, 0.25, 30), minDist=0.3, farShelf=dict(freq=7000, db=-4)),
        dict(name='R3_前到後_頭頂越過_窄音色缺口', engine='panner', src=S, traj=over, rearBands=BANDS, rearDist=1.0),
        dict(name='R4_前到後_走左側_窄音色缺口', engine='panner', src=S, traj=left, rearBands=BANDS, rearDist=1.0)]
json.dump(jobs, open(f'{tmp}/jobs_f.json', 'w'))
subprocess.run(['node', f'{here}/render_webaudio.js', f'{tmp}/jobs_f.json', f'{tmp}/out_f'], check=True, cwd='/tmp/web')
def narrow(a, t0=0.0, t1=9.5, k=0.4):
    """遠處聲音寬度變窄：M/S 的 Side 隨時間（＝距離）從 1 降到 k"""
    m, sd = (a[:, 0] + a[:, 1]) / 2, (a[:, 0] - a[:, 1]) / 2; tt = np.arange(len(a)) / SR; g = np.clip(1 - (tt - t0) / (t1 - t0), 0, 1) * (1 - k) + k
    return np.stack([m + sd * g, m - sd * g], 1)
for f in sorted(os.listdir(f'{tmp}/out_f')):
    sr, a = wavfile.read(f'{tmp}/out_f/{f}'); a = a / 32768
    if f.startswith(('R1', 'R2')): a = narrow(a)
    a = a * (0.85 / np.max(np.abs(a))); wavfile.write(f'{OUTD}/{f}', sr, (a * 32767).astype(np.int16))
