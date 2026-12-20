"""v14：以 Q 系列為基準「對比加大」：近到遠（更近、更遠、更多殘響、更強空氣吸收）、前到後（後方音色缺口與距離加深）。左右維持。
用法: make_v14.py <輸出資料夾>"""
import sys, os, json, subprocess
OUTD = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import numpy as np
from scipy.io import wavfile
os.makedirs(OUTD, exist_ok=True); tmp = '/tmp/v12'; SR = 48000; S = f'{tmp}/tex2.wav'
def traj(f, n=101): return [[round(i * 0.1, 3)] + list(f(i * 0.1)) for i in range(n)]
over = [[0, 0, 0, 1.5], [4.5, 0, 90, 1.5], [4.52, 180, 90, 1.5], [9.0, 180, 0, 1.5]]
left = traj(lambda t: (180 * min(t / 9, 1), 0, 1.5))
far = lambda az: traj(lambda t: (az, 0, 0.25 * (30 / 0.25) ** min(t / 9.5, 1)))      # Q：0.5→14 m；這裡 0.25→30 m
BIG = dict(dim={'width': 30, 'height': 8, 'depth': 24}, mat={k: 'concrete-block-coarse' for k in ('left', 'right', 'front', 'back')} | {'down': 'parquet-on-concrete', 'up': 'plaster-rough'})
jobs = [dict(name='QX1_近到遠_正前方_對比加大', engine='resonance', src=S, traj=far(0), minDist=0.3, room=BIG, farLp=2500),
        dict(name='QX2_近到遠_偏右20度_對比加大', engine='resonance', src=S, traj=far(-20), minDist=0.3, room=BIG, farLp=2500),
        dict(name='QX3_前到後_頭頂越過_對比加大', engine='panner', src=S, traj=over, rearEq=2.0, rearDist=2.0),
        dict(name='QX4_前到後_走左側_對比加大', engine='panner', src=S, traj=left, rearEq=2.0, rearDist=2.0)]
json.dump(jobs, open(f'{tmp}/jobs_e.json', 'w'))
subprocess.run(['node', f'{here}/render_webaudio.js', f'{tmp}/jobs_e.json', f'{tmp}/out_e'], check=True, cwd='/tmp/web')
def band(x, lo, hi): X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); return 10 * np.log10(X[(f >= lo) & (f < hi)].sum() + 1e-12)
for f in sorted(os.listdir(f'{tmp}/out_e')):
    sr, a = wavfile.read(f'{tmp}/out_e/{f}'); a = a / 32768; a = a * (0.85 / np.max(np.abs(a)))
    wavfile.write(f'{OUTD}/{f}', sr, (a * 32767).astype(np.int16)); m = a.mean(1)
    w = int(.4 * sr); v = np.array([[20 * np.log10(np.sqrt(np.mean(a[s:s + w, c] ** 2)) + 1e-9) for c in (0, 1)] for s in range(0, int(9.4 * sr) - w, w // 2)])
    fr, bk = m[int(.3 * sr):int(1.5 * sr)], m[int(7.6 * sr):int(8.8 * sr)]
    print(f[:-4], '｜左−右', round((v[:, 0] - v[:, 1]).min(), 1), '~', round((v[:, 0] - v[:, 1]).max(), 1), '｜首→尾 響度', round(v.max(1)[0], 1), '→', round(v.max(1)[-1], 1), '｜後−前 1k', round(band(bk, 800, 1250) - band(fr, 800, 1250), 1), '3.5k', round(band(bk, 3000, 4200) - band(fr, 3000, 4200), 1), '8k', round(band(bk, 7000, 9500) - band(fr, 7000, 9500), 1))
