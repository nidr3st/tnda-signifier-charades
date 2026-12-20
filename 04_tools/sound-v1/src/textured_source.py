"""v12 測試聲源：不是單一誘餌音，而是寬頻、有質感的「一個人在走動、說話、衣服摩擦」。
成分：石板路腳步（synth2.cobble_steps）、衣物摩擦（紙／布纖維噪音）、類人聲低語（母音共振峰＋氣音＋「嘶」音節）。
全部自製合成，無授權問題。"""
import os, sys
os.environ["SOUND_PHONE"] = "0"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], "/tmp/_x", "2"]
import numpy as np
from scipy.signal import butter, sosfilt, lfilter
import synth as S, synth2 as S2
SR = S.SR

def formant(x, f, bw):
    w = 2 * np.pi * f / SR; r = np.exp(-np.pi * bw / SR)
    return lfilter([1 - r], [1, -2 * r * np.cos(w), r * r], x)

def vowel_babble(sec, seed=4):
    rg = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    f0 = 118 + 14 * np.sin(2 * np.pi * 0.35 * t) + np.cumsum(rg.standard_normal(n)) * 0.002
    ph = np.cumsum(f0 / SR); glottal = (ph % 1.0); src = (1 - glottal) ** 2 - 0.3          # 鋸齒狀聲門脈衝
    VOW = [(730, 1090, 2440), (270, 2290, 3010), (570, 840, 2410), (300, 870, 2240), (660, 1720, 2410)]
    out = np.zeros(n); seg = int(0.19 * SR); k = 0
    for s in range(0, n, seg):
        v = VOW[rg.integers(len(VOW))]; chunk = src[s:s + seg]
        y = sum(formant(chunk, f, bw) * g for f, bw, g in zip(v, (90, 110, 160), (1.0, 0.6, 0.35)))
        env = np.hanning(len(chunk)) ** 0.8 * (0.2 if rg.random() < 0.18 else 1.0)       # 音節起伏，偶爾停頓
        out[s:s + len(chunk)] += y * env
    breath = sosfilt(butter(2, [1500, 7000], 'band', fs=SR, output='sos'), rg.standard_normal(n)) * 0.08
    sib = np.zeros(n)
    for s in rg.uniform(0.3, sec - 0.3, int(sec * 1.6)):                                      # 「嘶」「ㄙ」類高頻音節
        L = int(0.09 * SR); j = int(s * SR); b = sosfilt(butter(2, [4500, 12000], 'band', fs=SR, output='sos'), rg.standard_normal(L)) * np.hanning(L)
        sib[j:j + L] += b[: n - j] * 0.35
    o = out / (np.max(np.abs(out)) + 1e-9) * 0.5 + breath + sib
    return o

def cloth(sec, seed=7):
    rg = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros(n)
    for s in rg.uniform(0.2, sec - 0.5, int(sec * 1.1)):
        L = int(rg.uniform(0.12, 0.35) * SR); j = int(s * SR)
        b = sosfilt(butter(2, [800, 9000], 'band', fs=SR, output='sos'), rg.standard_normal(L)) * np.hanning(L) ** 1.5 * (rg.random(L) ** 3 * 4)
        y[j:j + L] += b[: n - j] * 0.12
    return y

def grains(sec, seed=11, rate=9.0):
    """寬頻碎粒（像腳下碎石、衣物纖維的小爆點）：平均頻譜接近平坦，耳廓造成的頻譜起伏才聽得出來。"""
    rg = np.random.default_rng(seed); n = int(sec * SR); y = np.zeros(n)
    for s0 in rg.uniform(0.05, sec - 0.1, int(sec * rate)):
        L = int(rg.uniform(0.012, 0.05) * SR); j = int(s0 * SR)
        b = sosfilt(butter(2, [1800, 15000], 'band', fs=SR, output='sos'), rg.standard_normal(L)) * np.exp(-np.arange(L) / (0.3 * L)) * rg.uniform(0.3, 1.0)
        y[j:j + L] += b[: n - j]
    return y

def make2(sec=10.0):
    x = make(sec) * 0.8 + grains(sec) * 0.45
    return x / (np.max(np.abs(x)) + 1e-9) * 0.8

def make(sec=10.0):
    n = int(sec * SR); x = np.zeros(n)
    x += vowel_babble(sec) * 0.55
    steps = S2.cobble_steps(sec, 0.62); x[: len(steps)] += steps[:n] * 0.7
    x += cloth(sec)
    return x / (np.max(np.abs(x)) + 1e-9) * 0.8

if __name__ == "__main__":
    from scipy.io import wavfile
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/src.wav"
    x = make(); wavfile.write(out, SR, (x * 32767).astype(np.int16)); print("ok", len(x) / SR, "s")
