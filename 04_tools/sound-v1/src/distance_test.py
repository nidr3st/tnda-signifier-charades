"""遠近示範 v5：一次只改一個變因，找出手機單喇叭下哪個最聽得出遠近。
每個檔案：「1 下木魚＝近、2 下＝中、3 下＝遠」當錨點，後面接同一段來源聲（腳踏車鈴＋三步石板路腳步＋一下敲木）。
用法: distance_test.py <輸出資料夾>"""
import sys, os
outd = sys.argv[1]
sys.argv = [sys.argv[0], outd, "2"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["SOUND_PHONE"] = "0"   # 示範來源不做手機調音，避免混淆變因
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import synth as S
import synth2 as S2
from synth import SR, lp, bp, hp, reverb, place

np.random.seed(3)
S.rng = np.random.default_rng(5); S2.R = np.random.default_rng(5)

def source():
    n = int(2.6 * SR); x = np.zeros(n)
    place(x, S.bike_bell(2480) * 0.5, 0.0)
    place(x, S2.cobble_steps(1.6, 0.5) * 1.5, 0.9)
    k = bp(S.white(0.08), 600, 3000) * S.adsr(int(0.08 * SR), 0.0004, 0.01) + np.sin(2 * np.pi * 420 * S.t_(0.08)) * S.adsr(int(0.08 * SR), 0.001, 0.02)
    place(x, k * 0.6, 2.35 - 0.0)
    return x

def tick():
    return S.mallet(880.0, 0.35, 0.5) * 0.35

def phone(x):
    return lp(hp(x, 800, 3), 8000, 3)


def prms(x):
    return 20 * np.log10(np.sqrt(np.mean(phone(x) ** 2)) + 1e-12)


def frms(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def proc(x, lp_hz=14000, pres_db=0, wet=0.0, dry=1.0, pre=0.0, tshape=0.0, rt=1.4, lv=None, ref=None, fm=False, rf=None):
    """lv：手機模擬（單聲道、800 Hz–8 kHz）下相對「近」的音量 dB；ref：近的手機模擬音量"""
    y = x.copy()
    if tshape > 0:         # 柔化起音：遠處的聲音沒有尖銳的起音（壓低瞬間突出的部分）
        env_f = lp(np.abs(y), 250, 2); env_s = lp(np.abs(y), 12, 2)
        tr = np.clip(env_f - env_s, 0, None) / (env_f + 1e-6)
        y = y * np.clip(1 - tshape * tr * 1.6, 0.05, 1)
    if lp_hz < 13000:
        y = lp(y, lp_hz, 3)
    if pres_db:            # 手機喇叭 4–5 kHz 本來就突出，近的聲音多給一點臨場感
        y = y + bp(y, 3000, 6000, 2) * (10 ** (pres_db / 20) - 1)
    out = y * dry
    if wet > 0:
        w = reverb(lp(y, 3500, 2), rt, 1.0, 3000, pre=max(pre, 0.001))[: len(x) + int(rt * SR)]
        out = np.concatenate([out, np.zeros(len(w) - len(out))]); out += w * wet
    if fm and rf is not None:   # B、C：整體音量對齊「近」（全頻段），只留音色差異
        out = out * 10 ** ((rf - frms(out)) / 20)
    if lv is not None and ref is not None:
        out = out * 10 ** ((ref + lv - prms(out)) / 20)
    return out


CONFIGS = {   # lv＝手機模擬下相對「近」的音量；只有 A、D、E 改音量
 "A_volume_only":      [dict(lv=0), dict(lv=-7), dict(lv=-14)],
 "B_brightness_only":  [dict(lp_hz=14000, pres_db=4, fm=True), dict(lp_hz=3500, fm=True), dict(lp_hz=1600, fm=True)],
 "C_reverb_only":      [dict(dry=1.0, wet=0.0, fm=True), dict(dry=0.8, wet=0.5, pre=0.015, fm=True), dict(dry=0.5, wet=1.1, pre=0.045, fm=True)],
 "D_combined":         [dict(lp_hz=14000, pres_db=3, lv=0), dict(lp_hz=4000, dry=0.85, wet=0.35, pre=0.012, lv=-6), dict(lp_hz=2200, dry=0.6, wet=0.8, pre=0.035, lv=-12)],
 "E_combined_plus_softer_attack": [dict(lp_hz=14000, pres_db=3, lv=0), dict(lp_hz=4000, dry=0.85, wet=0.35, pre=0.012, tshape=0.5, lv=-6), dict(lp_hz=2200, dry=0.6, wet=0.8, pre=0.035, tshape=0.9, lv=-12)],
}


def build(cfg):
    src = source(); segs = []
    p0 = proc(src, **{k: v for k, v in cfg[0].items() if k not in ('lv', 'fm')})
    ref = prms(p0); rf = frms(p0)
    for i, p in enumerate(cfg):
        for k in range(i + 1):
            t = tick(); segs.append(np.concatenate([t, np.zeros(int(0.22 * SR) - 0)]))
        segs.append(np.zeros(int(0.35 * SR)))
        segs.append(proc(src, ref=ref, rf=rf, **p)); segs.append(np.zeros(int(0.9 * SR)))
    return np.concatenate(segs)

if __name__ == "__main__":
    os.makedirs(outd, exist_ok=True)
    allx = {k: build(v) for k, v in CONFIGS.items()}
    scale = 0.85 / max(np.max(np.abs(v)) for v in allx.values())  # 各檔共用同一個音量尺度，整體不爆音
    for k, v in allx.items():
        y = np.clip(v * scale, -1, 1); wavfile.write(os.path.join(outd, f"dist_{k}.wav"), SR, (y * 32767).astype(np.int16))
    print("ok")
