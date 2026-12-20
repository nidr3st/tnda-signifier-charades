"""手機單喇叭距離對照：同一段對方城市環境聲，以近／中／遠三種距離各播 5 秒（單聲道），用與網頁相同的對應。
用法: distance_clip.py <wav資料夾> <輸出wav>"""
import sys, os
os.environ["SOUND_PHONE"] = "1"
sys.argv_backup = sys.argv; sys.argv = [sys.argv[0], "x", "2"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.io import wavfile
import synth as S
from synth import SR, lp, reverb
sr, x = wavfile.read(os.path.join(sys.argv_backup[1], "12a_ams_morning_loop.wav")); x = x.astype(float) / 32768
m = x.mean(axis=1)
segs = []
for v in (0.0, 0.5, 1.0):
    near = 1 - v
    seg = m[int(2 * SR): int(7 * SR)].copy()
    dry = lp(seg, 700 + near ** 2 * 12000, 2)
    wet = reverb(dry, 1.6, 1.0, 3000)[: len(dry)] if v > 0 else dry * 0
    y = dry * (0.15 + 0.85 * near) + wet * 1.6 * v ** 1.2
    y *= (0.04 + 1.0 * near ** 1.6)
    segs += [y, np.zeros(int(0.5 * SR))]
y = np.concatenate(segs)
y = y / np.max(np.abs(y)) * 0.9
wavfile.write(sys.argv_backup[2], SR, (y * 32767).astype(np.int16))
print("ok")
