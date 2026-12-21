"""v12c：聲源換成「質感＋寬頻碎粒」（HF 平坦，耳廓線索才聽得到）；RD 近到遠修成正前方／偏右 20°（原本誤設成偏左 30°）。
用法: make_v12c.py <輸出資料夾>"""
import sys, os, json, subprocess
OUTD = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import numpy as np
from scipy.io import wavfile
import textured_source as T
os.makedirs(OUTD, exist_ok=True); tmp = '/tmp/v12'; SR = 48000
x = T.make2(10.0); wavfile.write(f'{tmp}/tex2.wav', SR, (x * 32767).astype(np.int16))
def traj(f, n=101): return [[round(i * 0.1, 3)] + list(f(i * 0.1)) for i in range(n)]
over = [[0, 0, 0, 1.5], [4.5, 0, 90, 1.5], [4.52, 180, 90, 1.5], [9.0, 180, 0, 1.5]]
left = traj(lambda t: (180 * min(t / 9, 1), 0, 1.5)); ring = traj(lambda t: (-360 * min(t / 9.5, 1), 0, 1.5))
far = lambda az: traj(lambda t: (az, 0, 0.5 * (14 / 0.5) ** min(t / 9.5, 1)))
S = f'{tmp}/tex2.wav'
jobs = [dict(name='Q1_前到後_走左側_寬頻碎粒聲源', engine='panner', src=S, traj=left),
        dict(name='Q2_前到後_頭頂越過_寬頻碎粒聲源', engine='panner', src=S, traj=over),
        dict(name='Q3_近到遠_正前方_Resonance', engine='resonance', src=S, traj=far(0), minDist=0.5),
        dict(name='Q4_近到遠_偏右20度_Resonance', engine='resonance', src=S, traj=far(-20), minDist=0.5),
        dict(name='Q5_繞頭_寬頻碎粒聲源_PannerNode', engine='panner', src=S, traj=ring)]
json.dump(jobs, open(f'{tmp}/jobs_c.json', 'w'))
subprocess.run(['node', f'{here}/render_webaudio.js', f'{tmp}/jobs_c.json', f'{tmp}/out_c'], check=True, cwd='/tmp/web')
for f in sorted(os.listdir(f'{tmp}/out_c')):
    sr, a = wavfile.read(f'{tmp}/out_c/{f}'); a = a / 32768; a = a * (0.85 / np.max(np.abs(a)))
    wavfile.write(f'{OUTD}/{f}', sr, (a * 32767).astype(np.int16))
    w = int(.4 * sr); v = np.array([[20 * np.log10(np.sqrt(np.mean(a[s:s + w, c] ** 2)) + 1e-9) for c in (0, 1)] for s in range(0, int(9.4 * sr) - w, w // 2)])
    d = v[:, 0] - v[:, 1]; print(f, '左−右 dB', round(d.min(), 1), '~', round(d.max(), 1), '平均', round(d.mean(), 1), '｜整體(兩耳較大者)首→尾', round(v.max(1)[0], 1), '→', round(v.max(1)[-1], 1))
