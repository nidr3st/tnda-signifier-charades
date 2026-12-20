"""v12：用成熟引擎（瀏覽器 PannerNode HRTF、Google Resonance Audio）渲染，聲源換成有質感的寬頻聲，另做 Unheard 式（左右聲像＋音量）與「誘餌」對照。
用法: make_v12.py <輸出資料夾> ；需要先有 /tmp/web（npm install resonance-audio）與 playwright。"""
import sys, os, json, subprocess, types
OUTD = sys.argv[1]
sys.modules['sounddevice'] = types.ModuleType('sounddevice')
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import numpy as np
from scipy.io import wavfile
import textured_source as T
outd = OUTD; os.makedirs(outd, exist_ok=True); tmp = '/tmp/v12'; os.makedirs(tmp, exist_ok=True)

SR = 48000
x = T.make(10.0); wavfile.write(f'{tmp}/tex.wav', SR, (x * 32767).astype(np.int16))
import binaural_test as B0
p = B0.pulses(dur=10.0); p = p / np.max(np.abs(p)) * 0.8; wavfile.write(f'{tmp}/pulse.wav', SR, (p * 32767).astype(np.int16))
def traj(f, n=101): return [[round(i * 0.1, 3)] + list(f(i * 0.1)) for i in range(n)]
ring = lambda t: (-360 * min(t / 9.5, 1), 0, 1.5); f2b = lambda t: (-180 * min(t / 9.0, 1), 0, 1.5)
far = lambda t: (30, 0, 0.5 * (14 / 0.5) ** min(t / 9.5, 1))
jobs = [
 dict(name='P_繞頭_PannerNode', engine='panner', src=f'{tmp}/tex.wav', traj=traj(ring)),
 dict(name='PB_前到後_PannerNode', engine='panner', src=f'{tmp}/tex.wav', traj=traj(f2b)),
 dict(name='R_繞頭_Resonance', engine='resonance', src=f'{tmp}/tex.wav', traj=traj(ring)),
 dict(name='RB_前到後_Resonance', engine='resonance', src=f'{tmp}/tex.wav', traj=traj(f2b)),
 dict(name='RD_近到遠_Resonance', engine='resonance', src=f'{tmp}/tex.wav', traj=traj(far), minDist=0.5),
 dict(name='X_誘餌音_繞頭_PannerNode', engine='panner', src=f'{tmp}/pulse.wav', traj=traj(ring)),
]
json.dump(jobs, open(f'{tmp}/jobs.json', 'w'))
subprocess.run(['node', f'{here}/render_webaudio.js', f'{tmp}/jobs.json', f'{tmp}/out'], check=True, cwd='/tmp/web')
# Unheard 式：只有左右聲像＋距離音量（依評論描述）
n = len(x); y = np.zeros((n, 2))
for s in range(0, n, 512):
    az = -360 * min(s / SR / 9.5, 1); pan = -np.sin(np.radians(az)); th = (pan + 1) * np.pi / 4
    y[s:s + 512, 0] = x[s:s + 512] * np.cos(th); y[s:s + 512, 1] = x[s:s + 512] * np.sin(th)
wavfile.write(f'{tmp}/out/U_繞頭_Unheard式只有左右聲像.wav', SR, (y * 32767).astype(np.int16))
for f in sorted(os.listdir(f'{tmp}/out')):
    sr, a = wavfile.read(f'{tmp}/out/{f}'); a = a / 32768; a = a * (0.85 / np.max(np.abs(a)))
    wavfile.write(f'{outd}/{f}', sr, (a * 32767).astype(np.int16)); print(f, round(20 * np.log10(np.max(np.abs(a))), 1))
