"""手機喇叭頻段測試：11 段 1/3 八度粉紅噪音，等音量，由低到高。
用來確認「使用者的手機從哪個頻率開始聽得到」。用法: phone_test_tones.py <輸出wav>"""
import sys, os
sys.argv_b = sys.argv; sys.argv = [sys.argv[0], "x", "2"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.io import wavfile
import synth as S
from synth import SR, bp
freqs = [100, 160, 250, 400, 630, 1000, 1600, 2500, 4000, 6300, 10000]
out = []
for f in freqs:
    n = S.pink(1.0)
    b = bp(n, f / 2 ** (1 / 6), f * 2 ** (1 / 6), 3)
    b = b / np.sqrt(np.mean(b ** 2)) * 0.2
    b *= np.minimum(np.arange(len(b)) / (0.03 * SR), 1) * np.minimum((len(b) - np.arange(len(b))) / (0.03 * SR), 1)
    out += [b, np.zeros(int(0.5 * SR))]
y = np.concatenate(out); y = y / np.max(np.abs(y)) * 0.8
wavfile.write(sys.argv_b[1], SR, (y * 32767).astype(np.int16))
print("ok", len(y) / SR, "s")
