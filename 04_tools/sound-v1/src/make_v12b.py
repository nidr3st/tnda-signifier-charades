"""v12b：修「前到後」偏右耳——改成頭頂越過（左右完全對稱）與走左側版。用法: make_v12b.py <輸出資料夾>"""
import sys, os, json, subprocess
OUTD = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import numpy as np
from scipy.io import wavfile
os.makedirs(OUTD, exist_ok=True); tmp = '/tmp/v12'
over = [[0, 0, 0, 1.5], [4.5, 0, 90, 1.5], [4.52, 180, 90, 1.5], [9.0, 180, 0, 1.5]]       # 正前 → 頭頂 → 正後
left = [[i * 0.1, 180 * min(i * 0.1 / 9, 1), 0, 1.5] for i in range(101)]      # 方位 0→180（+方向＝經左側）
jobs = [dict(name='PB2_前到後_頭頂越過_PannerNode', engine='panner', src=f'{tmp}/tex.wav', traj=over),
        dict(name='RB2_前到後_頭頂越過_Resonance', engine='resonance', src=f'{tmp}/tex.wav', traj=over),
        dict(name='PB3_前到後_走左側_PannerNode', engine='panner', src=f'{tmp}/tex.wav', traj=left)]
json.dump(jobs, open(f'{tmp}/jobs_b.json', 'w'))
subprocess.run(['node', f'{here}/render_webaudio.js', f'{tmp}/jobs_b.json', f'{tmp}/out_b'], check=True, cwd='/tmp/web')
for f in sorted(os.listdir(f'{tmp}/out_b')):
    sr, a = wavfile.read(f'{tmp}/out_b/{f}'); a = a / 32768; a = a * (0.85 / np.max(np.abs(a)))
    wavfile.write(f'{OUTD}/{f}', sr, (a * 32767).astype(np.int16))
    w = int(.4 * sr); v = np.array([[20 * np.log10(np.sqrt(np.mean(a[s:s + w, c] ** 2)) + 1e-9) for c in (0, 1)] for s in range(0, int(9.4 * sr) - w, w // 2)])
    print(f, '左−右 dB 範圍', round((v[:, 0] - v[:, 1]).min(), 1), '~', round((v[:, 0] - v[:, 1]).max(), 1), '｜最安靜耳', round(v.min(), 1))
